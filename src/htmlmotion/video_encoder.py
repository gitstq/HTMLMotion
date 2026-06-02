"""
HTMLMotion - Video Encoder Module
Encodes captured frames into video files using FFmpeg.
"""

import os
import subprocess
import shutil
from pathlib import Path
from typing import Callable, Optional, Dict

from .config import RenderConfig


class VideoEncoder:
    """Encodes frame sequences into video files."""

    def __init__(self, config: RenderConfig):
        """Initialize video encoder.

        Args:
            config: Rendering configuration.
        """
        self.config = config
        self._ffmpeg_path = self._find_ffmpeg()

    def _find_ffmpeg(self) -> str:
        """Find FFmpeg executable."""
        # Check common locations
        candidates = [
            shutil.which("ffmpeg"),
            "/usr/bin/ffmpeg",
            "/usr/local/bin/ffmpeg",
            "/opt/homebrew/bin/ffmpeg",
        ]

        for candidate in candidates:
            if candidate and os.path.isfile(candidate):
                return candidate

        return "ffmpeg"  # Fall back, will error if not found

    def _check_ffmpeg(self) -> bool:
        """Check if FFmpeg is available."""
        try:
            result = subprocess.run(
                [self._ffmpeg_path, "-version"],
                capture_output=True,
                timeout=10,
            )
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
            return False

    def encode(
        self,
        frames_dir: str,
        output_path: str,
        fps: int,
        format: str,
        quality: int,
        width: int,
        height: int,
        progress_callback: Optional[Callable[[float], None]] = None,
    ) -> Dict:
        """Encode frames to video.

        Args:
            frames_dir: Directory containing frame PNG images.
            output_path: Output video file path.
            fps: Frames per second.
            format: Output format (mp4, webm, gif).
            quality: Quality (1-100).
            width: Video width.
            height: Video height.
            progress_callback: Optional progress callback.

        Returns:
            Dict with encoding metadata.
        """
        if not self._check_ffmpeg():
            raise RuntimeError(
                "FFmpeg not found. Please install FFmpeg:\n"
                "  Ubuntu/Debian: sudo apt install ffmpeg\n"
                "  macOS: brew install ffmpeg\n"
                "  Windows: choco install ffmpeg"
            )

        # Ensure output directory exists
        output_dir = os.path.dirname(output_path)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        # Select encoding method based on format
        if format == "gif":
            return self._encode_gif(frames_dir, output_path, fps, quality, width, height)
        elif format == "webm":
            return self._encode_webm(frames_dir, output_path, fps, quality, width, height)
        else:
            return self._encode_mp4(frames_dir, output_path, fps, quality, width, height)

    def _encode_mp4(
        self,
        frames_dir: str,
        output_path: str,
        fps: int,
        quality: int,
        width: int,
        height: int,
    ) -> Dict:
        """Encode frames to MP4 using H.264."""
        # Map quality (1-100) to CRF (51-0)
        crf = max(0, min(51, 51 - int(quality * 0.51)))

        cmd = [
            self._ffmpeg_path,
            "-y",  # Overwrite output
            "-framerate", str(fps),
            "-i", os.path.join(frames_dir, "frame_%06d.png"),
            "-c:v", self.config.video_codec,
            "-crf", str(crf),
            "-preset", self.config.preset,
            "-pix_fmt", self.config.pixel_format,
            "-vf", f"scale={width}:{height}",
            "-movflags", "+faststart",  # Web-friendly
            "-loglevel", "error",
            output_path,
        ]

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)

        if result.returncode != 0:
            raise RuntimeError(f"FFmpeg encoding failed: {result.stderr}")

        return {
            "format": "mp4",
            "codec": self.config.video_codec,
            "crf": crf,
            "file_size": os.path.getsize(output_path),
        }

    def _encode_webm(
        self,
        frames_dir: str,
        output_path: str,
        fps: int,
        quality: int,
        width: int,
        height: int,
    ) -> Dict:
        """Encode frames to WebM using VP9."""
        # Map quality to CRF for VP9 (0-63, lower = better)
        crf = max(0, min(63, 63 - int(quality * 0.63)))

        cmd = [
            self._ffmpeg_path,
            "-y",
            "-framerate", str(fps),
            "-i", os.path.join(frames_dir, "frame_%06d.png"),
            "-c:v", "libvpx-vp9",
            "-crf", str(crf),
            "-b:v", "0",  # Use CRF mode
            "-pix_fmt", "yuv420p",
            "-vf", f"scale={width}:{height}",
            "-loglevel", "error",
            output_path,
        ]

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)

        if result.returncode != 0:
            raise RuntimeError(f"FFmpeg WebM encoding failed: {result.stderr}")

        return {
            "format": "webm",
            "codec": "libvpx-vp9",
            "crf": crf,
            "file_size": os.path.getsize(output_path),
        }

    def _encode_gif(
        self,
        frames_dir: str,
        output_path: str,
        fps: int,
        quality: int,
        width: int,
        height: int,
    ) -> Dict:
        """Encode frames to GIF with optimized palette."""
        # Generate optimized palette first
        palette_path = os.path.join(frames_dir, "palette.png")

        # Step 1: Generate palette
        palette_cmd = [
            self._ffmpeg_path,
            "-y",
            "-framerate", str(fps),
            "-i", os.path.join(frames_dir, "frame_%06d.png"),
            "-vf", f"scale={width}:{height}:flags=lanczos,palettegen=stats_mode=diff",
            "-loglevel", "error",
            palette_path,
        ]

        subprocess.run(palette_cmd, capture_output=True, text=True, timeout=300)

        # Step 2: Create GIF using palette
        gif_cmd = [
            self._ffmpeg_path,
            "-y",
            "-framerate", str(fps),
            "-i", os.path.join(frames_dir, "frame_%06d.png"),
            "-i", palette_path,
            "-lavfi", f"scale={width}:{height}:flags=lanczos [x]; [x][1:v] paletteuse=dither={self.config.gif_dither}",
            "-loglevel", "error",
            output_path,
        ]

        result = subprocess.run(gif_cmd, capture_output=True, text=True, timeout=300)

        # Clean up palette
        if os.path.exists(palette_path):
            os.remove(palette_path)

        if result.returncode != 0:
            raise RuntimeError(f"FFmpeg GIF encoding failed: {result.stderr}")

        return {
            "format": "gif",
            "codec": "gif",
            "file_size": os.path.getsize(output_path),
        }

    def get_video_info(self, video_path: str) -> Dict:
        """Get metadata about an encoded video file.

        Args:
            video_path: Path to video file.

        Returns:
            Dict with video metadata.
        """
        if not os.path.exists(video_path):
            return {"error": "File not found"}

        cmd = [
            self._ffmpeg_path,
            "-i", video_path,
            "-hide_banner",
            "-loglevel", "error",
            "-show_format",
            "-show_streams",
            "-print_format", "json",
        ]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                import json
                return json.loads(result.stdout)
        except (subprocess.TimeoutExpired, json.JSONDecodeError):
            pass

        return {
            "file_size": os.path.getsize(video_path),
            "format": Path(video_path).suffix.lstrip("."),
        }

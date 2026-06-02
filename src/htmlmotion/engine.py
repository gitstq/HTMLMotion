"""
HTMLMotion - Core Engine
Handles browser automation, frame capture, and video encoding pipeline.
"""

import asyncio
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .config import RenderConfig
from .frame_capture import FrameCapture
from .video_encoder import VideoEncoder
from .progress import RenderProgress
from .css_analyzer import CSSAnimationAnalyzer
from .template_manager import TemplateManager


class HTMLMotionEngine:
    """Core rendering engine for HTML-to-Video conversion."""

    def __init__(self, config: Optional[RenderConfig] = None):
        """Initialize the rendering engine.

        Args:
            config: Rendering configuration. Uses defaults if not provided.
        """
        self.config = config or RenderConfig()
        self.progress = RenderProgress()
        self.frame_capture = FrameCapture(self.config)
        self.video_encoder = VideoEncoder(self.config)
        self.css_analyzer = CSSAnimationAnalyzer()
        self.template_manager = TemplateManager()
        self._temp_dir: Optional[str] = None

    async def render_file(
        self,
        html_path: str,
        output_path: str,
        duration: Optional[float] = None,
        fps: Optional[int] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        format: str = "mp4",
        quality: int = 85,
    ) -> Dict:
        """Render an HTML file to video.

        Args:
            html_path: Path to the HTML file.
            output_path: Output video file path.
            duration: Video duration in seconds. Auto-detected if None.
            fps: Frames per second. Uses config default if None.
            width: Video width in pixels. Uses config default if None.
            height: Video height in pixels. Uses config default if None.
            format: Output format (mp4, webm, gif).
            quality: Output quality (1-100).

        Returns:
            Dict with render metadata (duration, frames, file_size, etc.)
        """
        # Override config with provided params
        render_config = RenderConfig(
            width=width or self.config.width,
            height=height or self.config.height,
            fps=fps or self.config.fps,
            duration=duration or self.config.duration,
            quality=quality,
            format=format,
        )

        self._temp_dir = tempfile.mkdtemp(prefix="htmlmotion_")
        frames_dir = os.path.join(self._temp_dir, "frames")
        os.makedirs(frames_dir, exist_ok=True)

        try:
            # Phase 1: Analyze CSS animations
            self.progress.start_phase("Analyzing CSS animations")
            html_content = Path(html_path).read_text(encoding="utf-8")
            animation_info = self.css_analyzer.analyze(html_content, html_path)

            # Determine optimal duration
            effective_duration = duration or animation_info.get("suggested_duration", render_config.duration)

            # Phase 2: Capture frames
            self.progress.start_phase("Capturing frames")
            total_frames = int(effective_duration * render_config.fps)
            self.progress.set_total_frames(total_frames)

            await self.frame_capture.capture(
                html_path=html_path,
                frames_dir=frames_dir,
                duration=effective_duration,
                fps=render_config.fps,
                width=render_config.width,
                height=render_config.height,
                progress_callback=self.progress.update_frame,
            )

            # Phase 3: Encode video
            self.progress.start_phase("Encoding video")
            result = self.video_encoder.encode(
                frames_dir=frames_dir,
                output_path=output_path,
                fps=render_config.fps,
                format=format,
                quality=quality,
                width=render_config.width,
                height=render_config.height,
                progress_callback=self.progress.update_encoding,
            )

            # Phase 4: Complete
            self.progress.complete()

            return {
                "success": True,
                "output_path": output_path,
                "duration": effective_duration,
                "total_frames": total_frames,
                "fps": render_config.fps,
                "format": format,
                "width": render_config.width,
                "height": render_config.height,
                "file_size": os.path.getsize(output_path) if os.path.exists(output_path) else 0,
                "animation_info": animation_info,
            }

        except Exception as e:
            self.progress.error(str(e))
            return {
                "success": False,
                "error": str(e),
                "output_path": output_path,
            }
        finally:
            self._cleanup()

    async def render_html(
        self,
        html_content: str,
        output_path: str,
        duration: float = 5.0,
        fps: int = 30,
        width: int = 1920,
        height: int = 1080,
        format: str = "mp4",
        quality: int = 85,
    ) -> Dict:
        """Render HTML content string to video.

        Args:
            html_content: Raw HTML content string.
            output_path: Output video file path.
            duration: Video duration in seconds.
            fps: Frames per second.
            width: Video width in pixels.
            height: Video height in pixels.
            format: Output format (mp4, webm, gif).
            quality: Output quality (1-100).

        Returns:
            Dict with render metadata.
        """
        # Write HTML to temp file
        self._temp_dir = tempfile.mkdtemp(prefix="htmlmotion_")
        temp_html = os.path.join(self._temp_dir, "input.html")
        Path(temp_html).write_text(html_content, encoding="utf-8")

        return await self.render_file(
            html_path=temp_html,
            output_path=output_path,
            duration=duration,
            fps=fps,
            width=width,
            height=height,
            format=format,
            quality=quality,
        )

    async def render_template(
        self,
        template_name: str,
        output_path: str,
        data: Dict,
        duration: float = 5.0,
        fps: int = 30,
        width: int = 1920,
        height: int = 1080,
        format: str = "mp4",
        quality: int = 85,
    ) -> Dict:
        """Render a built-in template with custom data to video.

        Args:
            template_name: Name of the built-in template.
            output_path: Output video file path.
            data: Template data variables.
            duration: Video duration in seconds.
            fps: Frames per second.
            width: Video width in pixels.
            height: Video height in pixels.
            format: Output format (mp4, webm, gif).
            quality: Output quality (1-100).

        Returns:
            Dict with render metadata.
        """
        html_content = self.template_manager.render(template_name, data)
        return await self.render_html(
            html_content=html_content,
            output_path=output_path,
            duration=duration,
            fps=fps,
            width=width,
            height=height,
            format=format,
            quality=quality,
        )

    async def render_batch(
        self,
        tasks: List[Dict],
        output_dir: str = ".",
        format: str = "mp4",
        fps: int = 30,
        width: int = 1920,
        height: int = 1080,
        quality: int = 85,
    ) -> List[Dict]:
        """Render multiple HTML files in batch.

        Args:
            tasks: List of dicts with 'html_path' and optional 'output_name', 'duration'.
            output_dir: Directory for output files.
            format: Output format.
            fps: Frames per second.
            width: Video width.
            height: Video height.
            quality: Output quality.

        Returns:
            List of render result dicts.
        """
        results = []
        total = len(tasks)

        for i, task in enumerate(tasks, 1):
            html_path = task["html_path"]
            output_name = task.get(
                "output_name",
                f"{Path(html_path).stem}.{format}"
            )
            output_path = os.path.join(output_dir, output_name)
            duration = task.get("duration", 5.0)

            print(f"\n🎬 [{i}/{total}] Rendering: {Path(html_path).name}")

            result = await self.render_file(
                html_path=html_path,
                output_path=output_path,
                duration=duration,
                fps=fps,
                width=width,
                height=height,
                format=format,
                quality=quality,
            )
            results.append(result)

        return results

    def list_templates(self) -> List[Dict]:
        """List available built-in templates.

        Returns:
            List of template info dicts.
        """
        return self.template_manager.list_templates()

    def _cleanup(self):
        """Clean up temporary files."""
        if self._temp_dir and os.path.exists(self._temp_dir):
            shutil.rmtree(self._temp_dir, ignore_errors=True)
            self._temp_dir = None

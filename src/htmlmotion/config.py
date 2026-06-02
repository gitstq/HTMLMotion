"""
HTMLMotion - Configuration Module
Centralized configuration for rendering parameters.
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class RenderConfig:
    """Rendering configuration with sensible defaults."""

    # Video dimensions
    width: int = 1920
    height: int = 1080

    # Frame rate
    fps: int = 30

    # Duration in seconds
    duration: float = 5.0

    # Output format: mp4, webm, gif
    format: str = "mp4"

    # Quality (1-100)
    quality: int = 85

    # Browser settings
    headless: bool = True
    browser_timeout: int = 30

    # Frame capture settings
    wait_for_load: float = 1.0  # seconds to wait after page load
    capture_delay: float = 0.0  # delay between frames (auto-calculated)

    # Encoding settings
    video_codec: str = "libx264"  # for mp4
    audio_codec: str = "aac"
    pixel_format: str = "yuv420p"
    crf: int = 23  # Constant Rate Factor (lower = better quality)
    preset: str = "medium"  # encoding speed preset

    # GIF settings
    gif_colors: int = 256
    gif_dither: str = "sierra2_4a"

    # Cache settings
    enable_cache: bool = True
    cache_dir: Optional[str] = None

    # Device pixel ratio for HiDPI
    device_scale_factor: float = 1.0

    # Viewport settings
    full_page: bool = False  # capture full scrollable page
    clip: Optional[dict] = None  # viewport clipping {x, y, width, height}

    # Output settings
    overwrite: bool = True
    output_dir: str = "."

    @property
    def aspect_ratio(self) -> float:
        """Calculate aspect ratio."""
        return self.width / self.height

    @property
    def total_frames(self) -> int:
        """Calculate total frames for given duration and fps."""
        return int(self.duration * self.fps)

    @property
    def frame_interval(self) -> float:
        """Calculate interval between frames in milliseconds."""
        return 1000.0 / self.fps

    def to_dict(self) -> dict:
        """Convert config to dictionary."""
        return {
            "width": self.width,
            "height": self.height,
            "fps": self.fps,
            "duration": self.duration,
            "format": self.format,
            "quality": self.quality,
            "headless": self.headless,
            "video_codec": self.video_codec,
            "crf": self.crf,
            "preset": self.preset,
            "device_scale_factor": self.device_scale_factor,
            "total_frames": self.total_frames,
            "frame_interval_ms": self.frame_interval,
        }

    # Preset configurations for common use cases
    @classmethod
    def hd_1080p(cls) -> "RenderConfig":
        """1080p HD preset."""
        return cls(width=1920, height=1080, fps=30)

    @classmethod
    def hd_720p(cls) -> "RenderConfig":
        """720p HD preset."""
        return cls(width=1280, height=720, fps=30)

    @classmethod
    def square(cls) -> "RenderConfig":
        """Square video preset (for social media)."""
        return cls(width=1080, height=1080, fps=30)

    @classmethod
    def vertical(cls) -> "RenderConfig":
        """Vertical video preset (for stories/reels)."""
        return cls(width=1080, height=1920, fps=30)

    @classmethod
    def gif_optimized(cls) -> "RenderConfig":
        """Optimized GIF preset."""
        return cls(
            width=800,
            height=600,
            fps=15,
            format="gif",
            quality=80,
            gif_colors=128,
        )

    @classmethod
    def high_quality(cls) -> "RenderConfig":
        """High quality preset."""
        return cls(
            width=1920,
            height=1080,
            fps=60,
            quality=95,
            crf=18,
            preset="slow",
        )

    @classmethod
    def fast_render(cls) -> "RenderConfig":
        """Fast rendering preset."""
        return cls(
            width=1280,
            height=720,
            fps=24,
            quality=75,
            crf=28,
            preset="fast",
        )

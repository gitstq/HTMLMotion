"""
HTMLMotion - Progress Display Module
Rich terminal UI for rendering progress.
"""

import sys
import time
from typing import Optional


class RenderProgress:
    """Terminal progress display for rendering operations."""

    PHASES = [
        ("🔍", "Analyzing CSS animations"),
        ("📸", "Capturing frames"),
        ("🎬", "Encoding video"),
        ("✅", "Complete"),
    ]

    def __init__(self, quiet: bool = False):
        """Initialize progress display.

        Args:
            quiet: If True, suppress output.
        """
        self.quiet = quiet
        self._current_phase = 0
        self._current_frame = 0
        self._total_frames = 0
        self._start_time = time.time()
        self._phase_start_time = time.time()

    def start_phase(self, phase_name: str):
        """Start a new rendering phase.

        Args:
            phase_name: Name of the phase.
        """
        if self.quiet:
            return

        if self._current_phase < len(self.PHASES):
            icon, default_name = self.PHASES[self._current_phase]
            display_name = phase_name or default_name
            self._print(f"\n{icon} {display_name}...")
        else:
            self._print(f"\n⚡ {phase_name}...")

        self._phase_start_time = time.time()
        self._current_phase += 1

    def set_total_frames(self, total: int):
        """Set total frame count.

        Args:
            total: Total number of frames.
        """
        self._total_frames = total

    def update_frame(self, current: int, total: int):
        """Update frame capture progress.

        Args:
            current: Current frame number.
            total: Total frame count.
        """
        if self.quiet:
            return

        self._current_frame = current
        self._total_frames = total

        if total > 0:
            pct = current / total * 100
            elapsed = time.time() - self._phase_start_time
            fps = current / max(elapsed, 0.001)

            if current < total:
                eta = (total - current) / max(fps, 0.001)
                eta_str = self._format_time(eta)
                bar = self._make_bar(pct, 30)
                self._print(
                    f"\r  {bar} {pct:.1f}% | "
                    f"Frame {current}/{total} | "
                    f"{fps:.1f} fps | "
                    f"ETA: {eta_str}  ",
                    end=True,
                )
            else:
                elapsed_total = self._format_time(elapsed)
                self._print(
                    f"\r  {'█' * 30} 100% | "
                    f"Frame {current}/{total} | "
                    f"Time: {elapsed_total}  "
                )

    def update_encoding(self, progress: float):
        """Update encoding progress.

        Args:
            progress: Encoding progress (0.0 - 1.0).
        """
        if self.quiet:
            return

        pct = progress * 100
        bar = self._make_bar(pct, 30)
        self._print(
            f"\r  {bar} {pct:.1f}%  ",
            end=True,
        )

    def complete(self):
        """Mark rendering as complete."""
        if self.quiet:
            return

        total_time = time.time() - self._start_time
        self._print(f"\n\n✨ Rendering complete! Total time: {self._format_time(total_time)}")

    def error(self, message: str):
        """Display an error message.

        Args:
            message: Error message.
        """
        self._print(f"\n❌ Error: {message}")

    def summary(self, result: dict):
        """Display render result summary.

        Args:
            result: Render result dict.
        """
        if self.quiet:
            return

        if result.get("success"):
            file_size = result.get("file_size", 0)
            size_str = self._format_size(file_size)
            self._print(f"\n📊 Render Summary:")
            self._print(f"   Output: {result.get('output_path', 'N/A')}")
            self._print(f"   Format: {result.get('format', 'N/A')}")
            self._print(f"   Resolution: {result.get('width', 0)}x{result.get('height', 0)}")
            self._print(f"   Duration: {result.get('duration', 0):.1f}s")
            self._print(f"   Frames: {result.get('total_frames', 0)}")
            self._print(f"   FPS: {result.get('fps', 0)}")
            self._print(f"   File Size: {size_str}")
        else:
            self._print(f"\n❌ Rendering failed: {result.get('error', 'Unknown error')}")

    @staticmethod
    def _make_bar(pct: float, width: int) -> str:
        """Create a progress bar string."""
        filled = int(pct / 100 * width)
        empty = width - filled
        return f"{'█' * filled}{'░' * empty}"

    @staticmethod
    def _format_time(seconds: float) -> str:
        """Format seconds to human-readable string."""
        if seconds < 60:
            return f"{seconds:.1f}s"
        elif seconds < 3600:
            minutes = int(seconds // 60)
            secs = int(seconds % 60)
            return f"{minutes}m {secs}s"
        else:
            hours = int(seconds // 3600)
            minutes = int((seconds % 3600) // 60)
            return f"{hours}h {minutes}m"

    @staticmethod
    def _format_size(size_bytes: int) -> str:
        """Format bytes to human-readable size."""
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        elif size_bytes < 1024 * 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.1f} MB"
        else:
            return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"

    def _print(self, msg: str, end: bool = False):
        """Print message to stderr (to not interfere with pipes)."""
        if end:
            print(msg, end="", file=sys.stderr, flush=True)
        else:
            print(msg, file=sys.stderr, flush=True)

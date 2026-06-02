"""
HTMLMotion - Frame Capture Module
Captures individual frames from HTML animations using Playwright.
"""

import asyncio
import os
from pathlib import Path
from typing import Callable, Optional

try:
    from playwright.async_api import async_playwright, Browser, Page
    HAS_PLAYWRIGHT = True
except ImportError:
    HAS_PLAYWRIGHT = False

from .config import RenderConfig


class FrameCapture:
    """Captures frames from HTML content using headless browser."""

    def __init__(self, config: RenderConfig):
        """Initialize frame capture.

        Args:
            config: Rendering configuration.
        """
        self.config = config
        self._browser: Optional[Browser] = None
        self._playwright = None

    async def _ensure_browser(self):
        """Ensure Playwright browser is launched."""
        if not HAS_PLAYWRIGHT:
            raise ImportError(
                "Playwright is required for frame capture. "
                "Install it with: pip install playwright && playwright install chromium"
            )
        if self._browser is None or not self._browser.is_connected():
            self._playwright = await async_playwright().start()
            self._browser = await self._playwright.chromium.launch(
                headless=self.config.headless,
                args=[
                    "--no-sandbox",
                    "--disable-setuid-sandbox",
                    "--disable-gpu",
                    "--disable-dev-shm-usage",
                    "--font-render-hinting=none",
                ],
            )

    async def capture(
        self,
        html_path: str,
        frames_dir: str,
        duration: float,
        fps: int,
        width: int,
        height: int,
        progress_callback: Optional[Callable[[int, int], None]] = None,
    ):
        """Capture frames from HTML file.

        Args:
            html_path: Path to HTML file.
            frames_dir: Directory to save frame images.
            duration: Total duration in seconds.
            fps: Frames per second.
            width: Viewport width.
            height: Viewport height.
            progress_callback: Optional callback(frame_num, total_frames).
        """
        await self._ensure_browser()

        total_frames = int(duration * fps)
        frame_interval = 1000.0 / fps  # milliseconds

        # Resolve file path for browser
        abs_path = str(Path(html_path).resolve())
        file_url = f"file://{abs_path}" if not abs_path.startswith("http") else abs_path

        context = await self._browser.new_context(
            viewport={"width": width, "height": height},
            device_scale_factor=self.config.device_scale_factor,
        )

        page = await context.new_page()

        try:
            # Navigate to HTML file
            await page.goto(file_url, wait_until="networkidle", timeout=self.config.browser_timeout * 1000)

            # Wait for initial load and animations to start
            await page.wait_for_timeout(int(self.config.wait_for_load * 1000))

            # Inject animation tracking script
            await page.evaluate(self._get_animation_helper_script())

            # Capture frames
            for frame_num in range(total_frames):
                # Calculate the time position for this frame
                elapsed_ms = frame_num * frame_interval

                # Seek animation to the correct time position
                await page.evaluate(f"window.__htmlmotion_seek({elapsed_ms})")

                # Small delay to ensure rendering is complete
                await asyncio.sleep(max(0.001, frame_interval / 1000 * 0.1))

                # Capture screenshot
                frame_path = os.path.join(frames_dir, f"frame_{frame_num:06d}.png")
                await page.screenshot(
                    path=frame_path,
                    type="png",
                    full_page=self.config.full_page,
                    clip=self.config.clip,
                )

                # Report progress
                if progress_callback:
                    progress_callback(frame_num + 1, total_frames)

        finally:
            await context.close()

    def _get_animation_helper_script(self) -> str:
        """Get JavaScript helper for animation time control."""
        return """
        (function() {
            // Track all CSS animations and transitions
            window.__htmlmotion_animations = [];
            window.__htmlmotion_start_time = performance.now();

            // Observe all animations
            const observer = new MutationObserver(function(mutations) {
                document.querySelectorAll('*').forEach(function(el) {
                    const computed = getComputedStyle(el);
                    const anims = el.getAnimations();
                    anims.forEach(function(anim) {
                        if (window.__htmlmotion_animations.indexOf(anim) === -1) {
                            window.__htmlmotion_animations.push(anim);
                        }
                    });
                });
            });

            observer.observe(document.body, {
                childList: true,
                subtree: true,
                attributes: true,
                attributeFilter: ['class', 'style']
            });

            // Initial scan
            document.querySelectorAll('*').forEach(function(el) {
                el.getAnimations().forEach(function(anim) {
                    window.__htmlmotion_animations.push(anim);
                });
            });

            // Seek function - advances all animations to a specific time
            window.__htmlmotion_seek = function(elapsedMs) {
                var currentTime = elapsedMs;

                // Control CSS animations
                window.__htmlmotion_animations.forEach(function(anim) {
                    try {
                        if (anim instanceof CSSAnimation || anim instanceof CSSTransition) {
                            anim.currentTime = currentTime;
                        }
                    } catch(e) {}
                });

                // Control requestAnimationFrame-based animations
                // by manipulating performance.now
                window.__htmlmotion_time_offset = elapsedMs;
            };

            // Override performance.now for JS animations
            var _originalNow = performance.now.bind(performance);
            var _startOverride = performance.now();
            Object.defineProperty(performance, 'now', {
                value: function() {
                    if (window.__htmlmotion_time_offset !== undefined) {
                        return _startOverride + window.__htmlmotion_time_offset;
                    }
                    return _originalNow();
                },
                writable: true,
                configurable: true
            });
        })();
        """

    async def close(self):
        """Close browser and cleanup resources."""
        if self._browser:
            await self._browser.close()
            self._browser = None
        if self._playwright:
            await self._playwright.stop()
            self._playwright = None

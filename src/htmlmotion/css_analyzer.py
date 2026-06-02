"""
HTMLMotion - CSS Animation Analyzer
Analyzes CSS animations and transitions to determine optimal capture parameters.
"""

import re
from typing import Dict, List, Optional


class CSSAnimationAnalyzer:
    """Analyzes CSS animations to determine optimal rendering parameters."""

    # Common animation properties to detect
    ANIMATION_PROPS = [
        "animation", "animation-name", "animation-duration",
        "animation-delay", "animation-iteration-count",
        "animation-timing-function", "animation-fill-mode",
        "animation-direction", "animation-play-state",
    ]

    TRANSITION_PROPS = [
        "transition", "transition-property", "transition-duration",
        "transition-delay", "transition-timing-function",
    ]

    KEYFRAME_PATTERN = re.compile(
        r"@keyframes\s+([\w-]+)\s*\{([^}]+(?:\{[^}]*\}[^}]*)*)\}",
        re.DOTALL,
    )

    ANIMATION_DURATION_PATTERN = re.compile(
        r"(?:animation-duration|animation):\s*[^;]*?(\d+(?:\.\d+)?)s",
        re.IGNORECASE,
    )

    TRANSITION_DURATION_PATTERN = re.compile(
        r"(?:transition-duration|transition):\s*[^;]*?(\d+(?:\.\d+)?)s",
        re.IGNORECASE,
    )

    def analyze(self, html_content: str, source_path: str = "") -> Dict:
        """Analyze HTML content for CSS animations.

        Args:
            html_content: Raw HTML content.
            source_path: Source file path for reference.

        Returns:
            Dict with animation analysis results.
        """
        # Extract CSS from style tags
        css_content = self._extract_css(html_content)

        # Extract linked CSS files (just note them, can't fetch)
        linked_css = self._find_linked_css(html_content)

        # Analyze animations
        keyframes = self._find_keyframes(css_content)
        animation_durations = self._find_animation_durations(css_content)
        transition_durations = self._find_transition_durations(css_content)

        # Calculate suggested duration
        max_anim_duration = max(animation_durations) if animation_durations else 0
        max_trans_duration = max(transition_durations) if transition_durations else 0
        suggested_duration = max(max_anim_duration, max_trans_duration, 3.0)

        # Add buffer for delays and iterations
        suggested_duration = min(suggested_duration * 1.5, 30.0)
        suggested_duration = max(suggested_duration, 2.0)

        # Detect animation complexity
        complexity = self._assess_complexity(
            len(keyframes),
            len(animation_durations),
            len(transition_durations),
            len(css_content),
        )

        return {
            "source": source_path,
            "keyframes": list(keyframes.keys()),
            "keyframe_count": len(keyframes),
            "animation_durations": animation_durations,
            "transition_durations": transition_durations,
            "max_animation_duration": max_anim_duration,
            "max_transition_duration": max_trans_duration,
            "suggested_duration": round(suggested_duration, 2),
            "complexity": complexity,
            "linked_css_count": len(linked_css),
            "has_animations": bool(keyframes or animation_durations),
            "has_transitions": bool(transition_durations),
        }

    def _extract_css(self, html_content: str) -> str:
        """Extract CSS from <style> tags in HTML."""
        style_pattern = re.compile(r"<style[^>]*>(.*?)</style>", re.DOTALL | re.IGNORECASE)
        styles = style_pattern.findall(html_content)
        return "\n".join(styles)

    def _find_linked_css(self, html_content: str) -> List[str]:
        """Find linked CSS file references."""
        link_pattern = re.compile(
            r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\']([^"\']+)["\']',
            re.IGNORECASE,
        )
        return link_pattern.findall(html_content)

    def _find_keyframes(self, css_content: str) -> Dict[str, List[str]]:
        """Find all @keyframes definitions."""
        keyframes = {}
        for match in self.KEYFRAME_PATTERN.finditer(css_content):
            name = match.group(1)
            body = match.group(2)
            # Extract keyframe stops
            stops = re.findall(r"(\d+(?:\.\d+)?%|from|to)", body)
            keyframes[name] = stops
        return keyframes

    def _find_animation_durations(self, css_content: str) -> List[float]:
        """Find all animation durations."""
        durations = []
        for match in self.ANIMATION_DURATION_PATTERN.finditer(css_content):
            try:
                durations.append(float(match.group(1)))
            except ValueError:
                continue
        return durations

    def _find_transition_durations(self, css_content: str) -> List[float]:
        """Find all transition durations."""
        durations = []
        for match in self.TRANSITION_DURATION_PATTERN.finditer(css_content):
            try:
                durations.append(float(match.group(1)))
            except ValueError:
                continue
        return durations

    def _assess_complexity(
        self,
        keyframe_count: int,
        anim_count: int,
        trans_count: int,
        css_length: int,
    ) -> str:
        """Assess animation complexity level."""
        score = keyframe_count * 3 + anim_count * 2 + trans_count

        if score <= 3:
            return "low"
        elif score <= 10:
            return "medium"
        elif score <= 25:
            return "high"
        else:
            return "very_high"

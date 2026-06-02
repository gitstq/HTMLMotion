"""Tests for HTMLMotion core modules."""

import os
import tempfile
import pytest
from pathlib import Path

from htmlmotion.config import RenderConfig
from htmlmotion.css_analyzer import CSSAnimationAnalyzer
from htmlmotion.template_manager import TemplateManager
from htmlmotion.video_encoder import VideoEncoder
from htmlmotion.progress import RenderProgress


class TestRenderConfig:
    """Test RenderConfig class."""

    def test_default_config(self):
        config = RenderConfig()
        assert config.width == 1920
        assert config.height == 1080
        assert config.fps == 30
        assert config.duration == 5.0
        assert config.format == "mp4"

    def test_hd_1080p_preset(self):
        config = RenderConfig.hd_1080p()
        assert config.width == 1920
        assert config.height == 1080

    def test_hd_720p_preset(self):
        config = RenderConfig.hd_720p()
        assert config.width == 1280
        assert config.height == 720

    def test_square_preset(self):
        config = RenderConfig.square()
        assert config.width == 1080
        assert config.height == 1080

    def test_vertical_preset(self):
        config = RenderConfig.vertical()
        assert config.width == 1080
        assert config.height == 1920

    def test_gif_optimized_preset(self):
        config = RenderConfig.gif_optimized()
        assert config.format == "gif"
        assert config.fps == 15

    def test_total_frames(self):
        config = RenderConfig(fps=30, duration=5.0)
        assert config.total_frames == 150

    def test_aspect_ratio(self):
        config = RenderConfig(width=1920, height=1080)
        assert abs(config.aspect_ratio - 16/9) < 0.01

    def test_frame_interval(self):
        config = RenderConfig(fps=30)
        assert abs(config.frame_interval - 33.33) < 0.1

    def test_to_dict(self):
        config = RenderConfig()
        d = config.to_dict()
        assert "width" in d
        assert "fps" in d
        assert "total_frames" in d


class TestCSSAnimationAnalyzer:
    """Test CSS animation analyzer."""

    def setup_method(self):
        self.analyzer = CSSAnimationAnalyzer()

    def test_analyze_keyframes(self):
        html = """
        <html><head><style>
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        @keyframes slideUp {
            0% { transform: translateY(20px); }
            100% { transform: translateY(0); }
        }
        .element { animation: fadeIn 2s ease; }
        </style></head><body></body></html>
        """
        result = self.analyzer.analyze(html)
        assert result["keyframe_count"] == 2
        assert "fadeIn" in result["keyframes"]
        assert "slideUp" in result["keyframes"]
        assert result["has_animations"] is True

    def test_analyze_transitions(self):
        html = """
        <html><head><style>
        .button { transition: all 0.3s ease; }
        .card { transition-duration: 0.5s; }
        </style></head><body></body></html>
        """
        result = self.analyzer.analyze(html)
        assert result["has_transitions"] is True
        assert len(result["transition_durations"]) == 2

    def test_analyze_no_animations(self):
        html = "<html><body><h1>Hello</h1></body></html>"
        result = self.analyzer.analyze(html)
        assert result["has_animations"] is False
        assert result["has_transitions"] is False
        assert result["complexity"] == "low"

    def test_suggested_duration(self):
        html = """
        <html><head><style>
        @keyframes long { from {} to {} }
        .el { animation: long 10s ease; }
        </style></head><body></body></html>
        """
        result = self.analyzer.analyze(html)
        assert result["suggested_duration"] >= 10.0

    def test_complexity_assessment(self):
        html = """
        <html><head><style>
        @keyframes a { from {} to {} }
        @keyframes b { from {} to {} }
        @keyframes c { from {} to {} }
        @keyframes d { from {} to {} }
        @keyframes e { from {} to {} }
        .el { animation: a 1s, b 2s, c 3s; transition: all 0.5s; }
        </style></head><body></body></html>
        """
        result = self.analyzer.analyze(html)
        assert result["complexity"] in ["high", "very_high"]


class TestTemplateManager:
    """Test template manager."""

    def setup_method(self):
        self.tm = TemplateManager()

    def test_list_templates(self):
        templates = self.tm.list_templates()
        assert len(templates) >= 6
        names = [t["name"] for t in templates]
        assert "social-card" in names
        assert "code-demo" in names
        assert "data-report" in names

    def test_render_social_card(self):
        html = self.tm.render("social-card", {
            "title": "Test",
            "subtitle": "Subtitle",
            "author": "@test",
        })
        assert "Test" in html
        assert "Subtitle" in html
        assert "@test" in html
        assert "<!DOCTYPE html>" in html

    def test_render_code_demo(self):
        html = self.tm.render("code-demo", {
            "code": "print('hello')",
            "language": "python",
        })
        assert "print" in html
        assert "python" in html

    def test_render_quote_card(self):
        html = self.tm.render("quote-card", {
            "quote": "Be yourself",
            "author": "Everyone",
        })
        assert "Be yourself" in html

    def test_render_announcement(self):
        html = self.tm.render("announcement", {
            "title": "Launch Day",
            "description": "We are live!",
            "cta": "Join Now",
        })
        assert "Launch Day" in html
        assert "Join Now" in html

    def test_render_countdown(self):
        html = self.tm.render("countdown", {
            "days": 5,
            "hours": 12,
            "minutes": 30,
            "seconds": 0,
        })
        assert "05" in html
        assert "12" in html

    def test_render_data_report(self):
        html = self.tm.render("data-report", {
            "title": "Q2 Report",
            "stats": [
                {"label": "Revenue", "value": "$50K", "change": "+20%"},
            ],
        })
        assert "Q2 Report" in html
        assert "$50K" in html

    def test_unknown_template(self):
        with pytest.raises(ValueError):
            self.tm.render("nonexistent", {})


class TestVideoEncoder:
    """Test video encoder."""

    def setup_method(self):
        self.encoder = VideoEncoder(RenderConfig())

    def test_find_ffmpeg(self):
        # FFmpeg may or may not be installed in test env
        path = self.encoder._ffmpeg_path
        assert path is not None

    def test_check_ffmpeg(self):
        # Just verify it doesn't crash
        result = self.encoder._check_ffmpeg()
        assert isinstance(result, bool)


class TestRenderProgress:
    """Test progress display."""

    def test_initialization(self):
        progress = RenderProgress(quiet=True)
        assert progress._current_phase == 0

    def test_format_time(self):
        assert RenderProgress._format_time(0.5) == "0.5s"
        assert RenderProgress._format_time(90) == "1m 30s"
        assert RenderProgress._format_time(3700) == "1h 1m"

    def test_format_size(self):
        assert RenderProgress._format_size(500) == "500 B"
        assert RenderProgress._format_size(2048) == "2.0 KB"
        assert RenderProgress._format_size(1048576) == "1.0 MB"

    def test_make_bar(self):
        bar = RenderProgress._make_bar(50, 10)
        assert len(bar) == 10
        assert "█" in bar
        assert "░" in bar


class TestEngineBasic:
    """Test engine basic functionality (without browser)."""

    def test_list_templates(self):
        from htmlmotion.engine import HTMLMotionEngine
        engine = HTMLMotionEngine()
        templates = engine.list_templates()
        assert len(templates) >= 6

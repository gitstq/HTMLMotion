"""
HTMLMotion - Template Manager
Built-in templates for common video types.
"""

import os
import re
from typing import Dict, List


class TemplateManager:
    """Manages built-in HTML video templates."""

    TEMPLATES = {
        "social-card": {
            "name": "Social Media Card",
            "description": "Animated social media card with text and gradient background",
            "category": "social",
            "default_duration": 5.0,
        },
        "code-demo": {
            "name": "Code Demo",
            "description": "Animated code typing demonstration",
            "category": "developer",
            "default_duration": 8.0,
        },
        "data-report": {
            "name": "Data Report",
            "description": "Animated data/statistics report card",
            "category": "business",
            "default_duration": 6.0,
        },
        "quote-card": {
            "name": "Quote Card",
            "description": "Animated inspirational quote card",
            "category": "social",
            "default_duration": 5.0,
        },
        "announcement": {
            "name": "Announcement",
            "description": "Product/event announcement with animations",
            "category": "marketing",
            "default_duration": 6.0,
        },
        "countdown": {
            "name": "Countdown",
            "description": "Animated countdown timer",
            "category": "utility",
            "default_duration": 10.0,
        },
    }

    def list_templates(self) -> List[Dict]:
        """List all available templates.

        Returns:
            List of template info dicts.
        """
        return [
            {
                "name": key,
                "display_name": info["name"],
                "description": info["description"],
                "category": info["category"],
                "default_duration": info["default_duration"],
            }
            for key, info in self.TEMPLATES.items()
        ]

    def render(self, template_name: str, data: Dict) -> str:
        """Render a template with provided data.

        Args:
            template_name: Name of the template.
            data: Template variables.

        Returns:
            Complete HTML string.
        """
        if template_name not in self.TEMPLATES:
            available = ", ".join(self.TEMPLATES.keys())
            raise ValueError(
                f"Unknown template '{template_name}'. "
                f"Available: {available}"
            )

        renderer = getattr(self, f"_render_{template_name.replace('-', '_')}", None)
        if renderer:
            return renderer(data)

        raise ValueError(f"Template renderer for '{template_name}' not implemented")

    def _render_social_card(self, data: Dict) -> str:
        """Render social media card template."""
        title = data.get("title", "Hello World")
        subtitle = data.get("subtitle", "Your amazing content here")
        author = data.get("author", "@username")
        gradient_start = data.get("gradient_start", "#667eea")
        gradient_end = data.get("gradient_end", "#764ba2")
        bg_color = data.get("bg_color", "#0f0f23")

        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
    width: 1080px;
    height: 1080px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: {bg_color};
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    overflow: hidden;
}}
.card {{
    width: 900px;
    padding: 80px;
    border-radius: 30px;
    background: linear-gradient(135deg, {gradient_start}, {gradient_end});
    position: relative;
    overflow: hidden;
    animation: cardEntry 1s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    opacity: 0;
    transform: scale(0.8) translateY(40px);
}}
@keyframes cardEntry {{
    to {{ opacity: 1; transform: scale(1) translateY(0); }}
}}
.card::before {{
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
    animation: shimmer 3s ease-in-out infinite;
}}
@keyframes shimmer {{
    0%, 100% {{ transform: translate(-20%, -20%); }}
    50% {{ transform: translate(20%, 20%); }}
}}
h1 {{
    font-size: 64px;
    font-weight: 800;
    color: white;
    margin-bottom: 24px;
    line-height: 1.2;
    animation: textEntry 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.3s forwards;
    opacity: 0;
    transform: translateY(20px);
}}
@keyframes textEntry {{
    to {{ opacity: 1; transform: translateY(0); }}
}}
p {{
    font-size: 32px;
    color: rgba(255,255,255,0.85);
    line-height: 1.5;
    animation: textEntry 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.6s forwards;
    opacity: 0;
    transform: translateY(20px);
}}
.author {{
    margin-top: 60px;
    font-size: 24px;
    color: rgba(255,255,255,0.7);
    font-weight: 600;
    animation: textEntry 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.9s forwards;
    opacity: 0;
    transform: translateY(20px);
}}
.decoration {{
    position: absolute;
    border-radius: 50%;
    background: rgba(255,255,255,0.08);
}}
.decoration:nth-child(1) {{ width: 200px; height: 200px; top: -60px; right: -60px; animation: float 4s ease-in-out infinite; }}
.decoration:nth-child(2) {{ width: 120px; height: 120px; bottom: -40px; left: -40px; animation: float 3s ease-in-out infinite 1s; }}
@keyframes float {{
    0%, 100% {{ transform: translateY(0); }}
    50% {{ transform: translateY(-20px); }}
}}
</style>
</head>
<body>
<div class="card">
    <div class="decoration"></div>
    <div class="decoration"></div>
    <h1>{title}</h1>
    <p>{subtitle}</p>
    <div class="author">{author}</div>
</div>
</body>
</html>"""

    def _render_code_demo(self, data: Dict) -> str:
        """Render code demo template."""
        code_text = data.get("code", "console.log('Hello, World!');")
        language = data.get("language", "javascript")
        title = data.get("title", "Code Demo")
        theme = data.get("theme", "dark")

        bg = "#1e1e2e" if theme == "dark" else "#f8f8f8"
        text_color = "#cdd6f4" if theme == "dark" else "#333"
        accent = "#89b4fa" if theme == "dark" else "#0066cc"
        keyword_color = "#cba6f7" if theme == "dark" else "#795da3"
        string_color = "#a6e3a1" if theme == "dark" else "#183691"
        comment_color = "#6c7086" if theme == "dark" else "#969896"

        # Escape HTML in code
        escaped_code = (
            code_text
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )

        lines = escaped_code.split("\n")
        total_chars = sum(len(line) for line in lines)
        newline = "\\n"
        line_nums = "".join(f"{i+1}{newline}" for i in range(len(lines)))

        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
    width: 1920px;
    height: 1080px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: {bg};
    font-family: 'SF Mono', 'Fira Code', 'Cascadia Code', monospace;
}}
.window {{
    width: 1600px;
    background: {bg};
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 25px 60px rgba(0,0,0,0.4);
    animation: windowEntry 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    opacity: 0;
    transform: scale(0.9);
}}
@keyframes windowEntry {{
    to {{ opacity: 1; transform: scale(1); }}
}}
.titlebar {{
    padding: 16px 24px;
    display: flex;
    align-items: center;
    gap: 10px;
    background: rgba(255,255,255,0.05);
    border-bottom: 1px solid rgba(255,255,255,0.1);
}}
.dot {{ width: 14px; height: 14px; border-radius: 50%; }}
.dot.red {{ background: #ff5f57; }}
.dot.yellow {{ background: #febc2e; }}
.dot.green {{ background: #28c840; }}
.titlebar-text {{
    margin-left: 16px;
    color: {text_color};
    font-size: 16px;
    opacity: 0.6;
}}
.content {{
    padding: 40px;
    display: flex;
}}
.line-numbers {{
    color: rgba(255,255,255,0.2);
    text-align: right;
    padding-right: 24px;
    font-size: 22px;
    line-height: 1.8;
    user-select: none;
    min-width: 60px;
}}
.code {{
    font-size: 22px;
    line-height: 1.8;
    color: {text_color};
    white-space: pre;
    overflow: hidden;
}}
.code .keyword {{ color: {keyword_color}; }}
.code .string {{ color: {string_color}; }}
.code .comment {{ color: {comment_color}; }}
.code .function {{ color: {accent}; }}
.code .cursor {{
    display: inline-block;
    width: 2px;
    height: 1.2em;
    background: {accent};
    animation: blink 1s step-end infinite;
    vertical-align: text-bottom;
    margin-left: 2px;
}}
@keyframes blink {{
    0%, 100% {{ opacity: 1; }}
    50% {{ opacity: 0; }}
}}
.file-label {{
    position: absolute;
    top: 20px;
    right: 30px;
    color: {text_color};
    font-size: 18px;
    opacity: 0.4;
}}
</style>
</head>
<body>
<div class="window">
    <div class="titlebar">
        <div class="dot red"></div>
        <div class="dot yellow"></div>
        <div class="dot green"></div>
        <div class="titlebar-text">{title} — {language}</div>
    </div>
    <div class="content">
        <div class="line-numbers">{line_nums}</div>
        <div class="code">{escaped_code}<span class="cursor"></span></div>
    </div>
</div>
</body>
</html>"""

    def _render_data_report(self, data: Dict) -> str:
        """Render data report template."""
        title = data.get("title", "Monthly Report")
        stats = data.get("stats", [
            {"label": "Revenue", "value": "$12,345", "change": "+15%"},
            {"label": "Users", "value": "8,421", "change": "+23%"},
            {"label": "Growth", "value": "45.2%", "change": "+8%"},
        ])
        bg_color = data.get("bg_color", "#0a0a1a")
        accent = data.get("accent", "#00d4aa")

        stats_html = ""
        for i, stat in enumerate(stats):
            delay = 0.3 + i * 0.2
            stats_html += f"""
        <div class="stat" style="animation-delay: {delay}s">
            <div class="stat-value">{stat.get('value', '0')}</div>
            <div class="stat-label">{stat.get('label', 'Metric')}</div>
            <div class="stat-change positive">{stat.get('change', '+0%')}</div>
        </div>"""

        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
    width: 1920px;
    height: 1080px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background: {bg_color};
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: white;
}}
.header {{
    text-align: center;
    margin-bottom: 80px;
    animation: fadeUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    opacity: 0;
}}
@keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(30px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}
.header h1 {{
    font-size: 56px;
    font-weight: 800;
    margin-bottom: 16px;
    background: linear-gradient(135deg, {accent}, #00a8ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}}
.header p {{
    font-size: 24px;
    color: rgba(255,255,255,0.5);
}}
.stats-grid {{
    display: flex;
    gap: 60px;
}}
.stat {{
    text-align: center;
    padding: 50px 60px;
    background: rgba(255,255,255,0.05);
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,0.08);
    animation: fadeUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    opacity: 0;
    min-width: 300px;
}}
.stat:hover {{
    background: rgba(255,255,255,0.08);
    border-color: {accent};
}}
.stat-value {{
    font-size: 72px;
    font-weight: 800;
    color: {accent};
    margin-bottom: 12px;
}}
.stat-label {{
    font-size: 24px;
    color: rgba(255,255,255,0.6);
    margin-bottom: 16px;
}}
.stat-change {{
    display: inline-block;
    padding: 8px 20px;
    border-radius: 100px;
    font-size: 18px;
    font-weight: 600;
}}
.stat-change.positive {{
    background: rgba(0, 212, 170, 0.15);
    color: {accent};
}}
.stat-change.negative {{
    background: rgba(255, 82, 82, 0.15);
    color: #ff5252;
}}
.bg-glow {{
    position: absolute;
    width: 600px;
    height: 600px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(0,212,170,0.08) 0%, transparent 70%);
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    animation: pulse 4s ease-in-out infinite;
}}
@keyframes pulse {{
    0%, 100% {{ transform: translate(-50%, -50%) scale(1); opacity: 0.5; }}
    50% {{ transform: translate(-50%, -50%) scale(1.2); opacity: 1; }}
}}
</style>
</head>
<body>
<div class="bg-glow"></div>
<div class="header">
    <h1>{title}</h1>
    <p>Performance Overview</p>
</div>
<div class="stats-grid">
    {stats_html}
</div>
</body>
</html>"""

    def _render_quote_card(self, data: Dict) -> str:
        """Render quote card template."""
        quote = data.get("quote", "The only way to do great work is to love what you do.")
        author = data.get("author", "Steve Jobs")
        bg_color = data.get("bg_color", "#1a1a2e")
        accent = data.get("accent", "#e94560")

        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
    width: 1080px;
    height: 1080px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: {bg_color};
    font-family: Georgia, 'Times New Roman', serif;
    color: white;
    padding: 80px;
}}
.quote-container {{
    position: relative;
    animation: fadeIn 1.5s ease forwards;
    opacity: 0;
}}
@keyframes fadeIn {{
    to {{ opacity: 1; }}
}}
.quote-mark {{
    font-size: 180px;
    color: {accent};
    opacity: 0.3;
    position: absolute;
    top: -80px;
    left: -40px;
    font-family: Georgia, serif;
    line-height: 1;
}}
.quote-text {{
    font-size: 48px;
    line-height: 1.6;
    font-style: italic;
    margin-bottom: 60px;
    position: relative;
    z-index: 1;
    animation: slideUp 1s cubic-bezier(0.16, 1, 0.3, 1) 0.5s forwards;
    opacity: 0;
    transform: translateY(30px);
}}
@keyframes slideUp {{
    to {{ opacity: 1; transform: translateY(0); }}
}}
.divider {{
    width: 80px;
    height: 3px;
    background: {accent};
    margin-bottom: 30px;
    animation: expandWidth 0.8s cubic-bezier(0.16, 1, 0.3, 1) 1s forwards;
    width: 0;
}}
@keyframes expandWidth {{
    to {{ width: 80px; }}
}}
.author {{
    font-size: 28px;
    font-family: -apple-system, BlinkMacSystemFont, sans-serif;
    color: rgba(255,255,255,0.6);
    font-weight: 600;
    animation: slideUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) 1.2s forwards;
    opacity: 0;
    transform: translateY(20px);
}}
</style>
</head>
<body>
<div class="quote-container">
    <div class="quote-mark">"</div>
    <div class="quote-text">{quote}</div>
    <div class="divider"></div>
    <div class="author">— {author}</div>
</div>
</body>
</html>"""

    def _render_announcement(self, data: Dict) -> str:
        """Render announcement template."""
        title = data.get("title", "Big News!")
        description = data.get("description", "Something amazing is coming.")
        cta = data.get("cta", "Learn More")
        date = data.get("date", "June 2026")
        bg_color = data.get("bg_color", "#0d1117")
        accent = data.get("accent", "#58a6ff")

        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
    width: 1920px;
    height: 1080px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: {bg_color};
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: white;
    overflow: hidden;
}}
.container {{
    text-align: center;
    position: relative;
}}
.badge {{
    display: inline-block;
    padding: 10px 28px;
    background: rgba(88, 166, 255, 0.15);
    border: 1px solid rgba(88, 166, 255, 0.3);
    border-radius: 100px;
    font-size: 20px;
    color: {accent};
    font-weight: 600;
    margin-bottom: 40px;
    animation: fadeDown 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    opacity: 0;
    transform: translateY(-20px);
}}
@keyframes fadeDown {{
    to {{ opacity: 1; transform: translateY(0); }}
}}
h1 {{
    font-size: 96px;
    font-weight: 900;
    line-height: 1.1;
    margin-bottom: 32px;
    animation: scaleIn 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.2s forwards;
    opacity: 0;
    transform: scale(0.8);
}}
@keyframes scaleIn {{
    to {{ opacity: 1; transform: scale(1); }}
}}
.description {{
    font-size: 32px;
    color: rgba(255,255,255,0.6);
    max-width: 800px;
    margin: 0 auto 60px;
    line-height: 1.6;
    animation: fadeUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.5s forwards;
    opacity: 0;
    transform: translateY(20px);
}}
@keyframes fadeUp {{
    to {{ opacity: 1; transform: translateY(0); }}
}}
.cta-button {{
    display: inline-block;
    padding: 20px 60px;
    background: {accent};
    color: white;
    font-size: 24px;
    font-weight: 700;
    border-radius: 16px;
    text-decoration: none;
    animation: fadeUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.8s forwards;
    opacity: 0;
    transform: translateY(20px);
    box-shadow: 0 8px 30px rgba(88, 166, 255, 0.3);
}}
.date {{
    margin-top: 40px;
    font-size: 22px;
    color: rgba(255,255,255,0.3);
    animation: fadeUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) 1s forwards;
    opacity: 0;
    transform: translateY(20px);
}}
.particles {{
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    overflow: hidden;
    pointer-events: none;
}}
.particle {{
    position: absolute;
    width: 4px;
    height: 4px;
    background: {accent};
    border-radius: 50%;
    opacity: 0;
    animation: particleFloat 3s ease-in-out infinite;
}}
.particle:nth-child(1) {{ left: 10%; animation-delay: 0s; }}
.particle:nth-child(2) {{ left: 20%; animation-delay: 0.5s; }}
.particle:nth-child(3) {{ left: 30%; animation-delay: 1s; }}
.particle:nth-child(4) {{ left: 50%; animation-delay: 1.5s; }}
.particle:nth-child(5) {{ left: 70%; animation-delay: 0.3s; }}
.particle:nth-child(6) {{ left: 80%; animation-delay: 0.8s; }}
.particle:nth-child(7) {{ left: 90%; animation-delay: 1.2s; }}
@keyframes particleFloat {{
    0% {{ opacity: 0; transform: translateY(100vh); }}
    20% {{ opacity: 0.8; }}
    80% {{ opacity: 0.8; }}
    100% {{ opacity: 0; transform: translateY(-100px); }}
}}
</style>
</head>
<body>
<div class="particles">
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
</div>
<div class="container">
    <div class="badge">{date}</div>
    <h1>{title}</h1>
    <p class="description">{description}</p>
    <div class="cta-button">{cta}</div>
    <div class="date">{date}</div>
</div>
</body>
</html>"""

    def _render_countdown(self, data: Dict) -> str:
        """Render countdown template."""
        title = data.get("title", "Countdown")
        days = data.get("days", 3)
        hours = data.get("hours", 12)
        minutes = data.get("minutes", 45)
        seconds = data.get("seconds", 30)
        bg_color = data.get("bg_color", "#0f0c29")
        accent = data.get("accent", "#f093fb")

        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
    width: 1920px;
    height: 1080px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, {bg_color}, #302b63, #24243e);
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: white;
}}
h1 {{
    font-size: 48px;
    font-weight: 300;
    margin-bottom: 80px;
    letter-spacing: 8px;
    text-transform: uppercase;
    animation: fadeDown 0.6s ease forwards;
    opacity: 0;
}}
@keyframes fadeDown {{
    to {{ opacity: 1; }}
}}
.countdown {{
    display: flex;
    gap: 40px;
}}
.time-unit {{
    text-align: center;
    animation: popIn 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    opacity: 0;
    transform: scale(0.5);
}}
.time-unit:nth-child(1) {{ animation-delay: 0.2s; }}
.time-unit:nth-child(2) {{ animation-delay: 0.35s; }}
.time-unit:nth-child(3) {{ animation-delay: 0.5s; }}
.time-unit:nth-child(4) {{ animation-delay: 0.65s; }}
@keyframes popIn {{
    to {{ opacity: 1; transform: scale(1); }}
}}
.time-value {{
    font-size: 120px;
    font-weight: 900;
    background: linear-gradient(135deg, {accent}, #f5576c);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1;
    margin-bottom: 16px;
}}
.time-label {{
    font-size: 24px;
    color: rgba(255,255,255,0.4);
    text-transform: uppercase;
    letter-spacing: 4px;
}}
.separator {{
    font-size: 100px;
    font-weight: 200;
    color: rgba(255,255,255,0.2);
    align-self: flex-start;
    margin-top: 20px;
    animation: pulse 1s ease-in-out infinite;
}}
@keyframes pulse {{
    0%, 100% {{ opacity: 0.2; }}
    50% {{ opacity: 0.6; }}
}}
</style>
</head>
<body>
<h1>{title}</h1>
<div class="countdown">
    <div class="time-unit">
        <div class="time-value">{days:02d}</div>
        <div class="time-label">Days</div>
    </div>
    <div class="separator">:</div>
    <div class="time-unit">
        <div class="time-value">{hours:02d}</div>
        <div class="time-label">Hours</div>
    </div>
    <div class="separator">:</div>
    <div class="time-unit">
        <div class="time-value">{minutes:02d}</div>
        <div class="time-label">Minutes</div>
    </div>
    <div class="separator">:</div>
    <div class="time-unit">
        <div class="time-value">{seconds:02d}</div>
        <div class="time-label">Seconds</div>
    </div>
</div>
</body>
</html>"""

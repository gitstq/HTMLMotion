# HTMLMotion - Lightweight HTML Animation Video Rendering Engine

> 🎬 Turn HTML/CSS animations into stunning videos — zero config, lightweight, Python-powered.

## Quick Start

```bash
# Install
pip install -e .

# Install browser (first time only)
playwright install chromium

# Render HTML to video
htmlmotion render examples/demo.html -o output.mp4

# Use built-in templates
htmlmotion template social-card --title "Hello World" --subtitle "Amazing!" -o card.mp4
```

## Development

```bash
# Setup
pip install -e ".[dev]"

# Run tests
pytest

# Lint
python -m py_compile src/htmlmotion/*.py
```

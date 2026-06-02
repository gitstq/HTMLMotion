"""
HTMLMotion - CLI Entry Point
Command-line interface for HTML-to-Video rendering.
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path


def create_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="htmlmotion",
        description="🎬 HTMLMotion - Lightweight HTML Animation Video Rendering Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Render HTML file to MP4
  htmlmotion render input.html -o output.mp4

  # Render with custom settings
  htmlmotion render input.html -o output.mp4 --duration 10 --fps 60 --width 1280 --height 720

  # Render to GIF
  htmlmotion render input.html -o output.gif --format gif

  # Use a built-in template
  htmlmotion template social-card --title "Hello World" --subtitle "Amazing!" -o card.mp4

  # Batch render multiple files
  htmlmotion batch file1.html file2.html file3.html -o ./output/

  # List available templates
  htmlmotion templates

  # Analyze HTML animations
  htmlmotion analyze input.html
""",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Render command
    render_parser = subparsers.add_parser("render", help="Render HTML file to video")
    render_parser.add_argument("input", help="Input HTML file path")
    render_parser.add_argument("-o", "--output", help="Output video file path", default=None)
    render_parser.add_argument("--duration", type=float, help="Video duration in seconds", default=None)
    render_parser.add_argument("--fps", type=int, help="Frames per second (default: 30)", default=30)
    render_parser.add_argument("--width", type=int, help="Video width in pixels (default: 1920)", default=1920)
    render_parser.add_argument("--height", type=int, help="Video height in pixels (default: 1080)", default=1080)
    render_parser.add_argument("--format", choices=["mp4", "webm", "gif"], help="Output format (default: mp4)", default="mp4")
    render_parser.add_argument("--quality", type=int, help="Output quality 1-100 (default: 85)", default=85)
    render_parser.add_argument("--scale", type=float, help="Device scale factor (default: 1.0)", default=1.0)
    render_parser.add_argument("--preset", choices=["hd_1080p", "hd_720p", "square", "vertical", "gif_optimized", "high_quality", "fast_render"], help="Quality preset")
    render_parser.add_argument("-q", "--quiet", action="store_true", help="Suppress progress output")
    render_parser.add_argument("--json", action="store_true", help="Output result as JSON")

    # Template command
    template_parser = subparsers.add_parser("template", help="Render using a built-in template")
    template_parser.add_argument("name", help="Template name")
    template_parser.add_argument("-o", "--output", help="Output video file path", default=None)
    template_parser.add_argument("--duration", type=float, help="Video duration in seconds", default=5.0)
    template_parser.add_argument("--fps", type=int, help="Frames per second", default=30)
    template_parser.add_argument("--width", type=int, help="Video width", default=1920)
    template_parser.add_argument("--height", type=int, help="Video height", default=1080)
    template_parser.add_argument("--format", choices=["mp4", "webm", "gif"], help="Output format", default="mp4")
    template_parser.add_argument("--quality", type=int, help="Output quality", default=85)
    template_parser.add_argument("--title", help="Title text for template")
    template_parser.add_argument("--subtitle", help="Subtitle text for template")
    template_parser.add_argument("--author", help="Author text for template")
    template_parser.add_argument("--code", help="Code text for code-demo template")
    template_parser.add_argument("--language", help="Programming language for code-demo template")
    template_parser.add_argument("--quote", help="Quote text for quote-card template")
    template_parser.add_argument("--description", help="Description text")
    template_parser.add_argument("--cta", help="Call-to-action text")
    template_parser.add_argument("--date", help="Date text")
    template_parser.add_argument("--days", type=int, help="Days for countdown template")
    template_parser.add_argument("--hours", type=int, help="Hours for countdown template")
    template_parser.add_argument("--minutes", type=int, help="Minutes for countdown template")
    template_parser.add_argument("--seconds", type=int, help="Seconds for countdown template")
    template_parser.add_argument("--stats", help="JSON string of stats for data-report template")
    template_parser.add_argument("-q", "--quiet", action="store_true", help="Suppress progress output")
    template_parser.add_argument("--json", action="store_true", help="Output result as JSON")

    # Batch command
    batch_parser = subparsers.add_parser("batch", help="Batch render multiple HTML files")
    batch_parser.add_argument("inputs", nargs="+", help="Input HTML file paths")
    batch_parser.add_argument("-o", "--output-dir", help="Output directory", default=".")
    batch_parser.add_argument("--duration", type=float, help="Video duration in seconds", default=5.0)
    batch_parser.add_argument("--fps", type=int, help="Frames per second", default=30)
    batch_parser.add_argument("--width", type=int, help="Video width", default=1920)
    batch_parser.add_argument("--height", type=int, help="Video height", default=1080)
    batch_parser.add_argument("--format", choices=["mp4", "webm", "gif"], help="Output format", default="mp4")
    batch_parser.add_argument("--quality", type=int, help="Output quality", default=85)
    batch_parser.add_argument("-q", "--quiet", action="store_true", help="Suppress progress output")

    # Templates list command
    subparsers.add_parser("templates", help="List available templates")

    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze HTML animations")
    analyze_parser.add_argument("input", help="Input HTML file path")
    analyze_parser.add_argument("--json", action="store_true", help="Output as JSON")

    # Version command
    subparsers.add_parser("version", help="Show version info")

    return parser


async def cmd_render(args):
    """Execute render command."""
    from htmlmotion import __version__
    from htmlmotion.engine import HTMLMotionEngine
    from htmlmotion.config import RenderConfig

    # Build config
    config = RenderConfig()
    if args.preset:
        preset_map = {
            "hd_1080p": RenderConfig.hd_1080p,
            "hd_720p": RenderConfig.hd_720p,
            "square": RenderConfig.square,
            "vertical": RenderConfig.vertical,
            "gif_optimized": RenderConfig.gif_optimized,
            "high_quality": RenderConfig.high_quality,
            "fast_render": RenderConfig.fast_render,
        }
        if args.preset in preset_map:
            config = preset_map[args.preset]()

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        stem = Path(args.input).stem
        output_path = f"{stem}.{args.format}"

    engine = HTMLMotionEngine(config)
    result = await engine.render_file(
        html_path=args.input,
        output_path=output_path,
        duration=args.duration,
        fps=args.fps,
        width=args.width,
        height=args.height,
        format=args.format,
        quality=args.quality,
    )

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        engine.progress.summary(result)

    return 0 if result["success"] else 1


async def cmd_template(args):
    """Execute template command."""
    from htmlmotion.engine import HTMLMotionEngine

    # Build template data
    data = {}
    for key in ["title", "subtitle", "author", "code", "language", "quote",
                "description", "cta", "date"]:
        val = getattr(args, key, None)
        if val is not None:
            data[key] = val

    for key in ["days", "hours", "minutes", "seconds"]:
        val = getattr(args, key, None)
        if val is not None:
            data[key] = val

    if getattr(args, "stats", None):
        try:
            data["stats"] = json.loads(args.stats)
        except json.JSONDecodeError:
            print(f"Warning: Could not parse stats JSON: {args.stats}", file=sys.stderr)

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        output_path = f"{args.name}.{args.format}"

    engine = HTMLMotionEngine()
    result = await engine.render_template(
        template_name=args.name,
        output_path=output_path,
        data=data,
        duration=args.duration,
        fps=args.fps,
        width=args.width,
        height=args.height,
        format=args.format,
        quality=args.quality,
    )

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        engine.progress.summary(result)

    return 0 if result["success"] else 1


async def cmd_batch(args):
    """Execute batch render command."""
    from htmlmotion.engine import HTMLMotionEngine

    tasks = [{"html_path": path} for path in args.inputs]
    engine = HTMLMotionEngine()
    results = await engine.render_batch(
        tasks=tasks,
        output_dir=args.output_dir,
        format=args.format,
        fps=args.fps,
        width=args.width,
        height=args.height,
        quality=args.quality,
    )

    success = sum(1 for r in results if r.get("success"))
    total = len(results)
    print(f"\n📊 Batch complete: {success}/{total} succeeded")

    return 0 if success == total else 1


def cmd_templates(args):
    """List available templates."""
    from htmlmotion.engine import HTMLMotionEngine

    engine = HTMLMotionEngine()
    templates = engine.list_templates()

    print("\n🎨 Available Templates:\n")
    print(f"  {'Name':<20} {'Category':<12} {'Duration':<10} Description")
    print(f"  {'─' * 20} {'─' * 12} {'─' * 10} {'─' * 40}")

    for t in templates:
        print(
            f"  {t['name']:<20} {t['category']:<12} "
            f"{t['default_duration']:.1f}s     {t['description']}"
        )

    print(f"\n  Use: htmlmotion template <name> --title \"Your Title\" -o output.mp4")
    print()


def cmd_analyze(args):
    """Analyze HTML animations."""
    from htmlmotion.css_analyzer import CSSAnimationAnalyzer

    html_content = Path(args.input).read_text(encoding="utf-8")
    analyzer = CSSAnimationAnalyzer()
    result = analyzer.analyze(html_content, args.input)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"\n🔍 Animation Analysis: {result['source']}")
        print(f"   Keyframes found: {result['keyframe_count']}")
        print(f"   Animation durations: {result['animation_durations']}")
        print(f"   Transition durations: {result['transition_durations']}")
        print(f"   Max animation duration: {result['max_animation_duration']:.2f}s")
        print(f"   Max transition duration: {result['max_transition_duration']:.2f}s")
        print(f"   Suggested capture duration: {result['suggested_duration']:.2f}s")
        print(f"   Complexity: {result['complexity']}")
        print(f"   Has animations: {result['has_animations']}")
        print(f"   Has transitions: {result['has_transitions']}")
        if result['keyframes']:
            print(f"   Keyframe names: {', '.join(result['keyframes'])}")
        print()


def cmd_version(args):
    """Show version info."""
    from htmlmotion import __version__
    print(f"HTMLMotion v{__version__}")
    print("Lightweight HTML Animation Video Rendering Engine")
    print()


def main():
    """Main CLI entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    if args.command == "version":
        return cmd_version(args)
    elif args.command == "templates":
        return cmd_templates(args)
    elif args.command == "analyze":
        return cmd_analyze(args)
    elif args.command == "render":
        return asyncio.run(cmd_render(args))
    elif args.command == "template":
        return asyncio.run(cmd_template(args))
    elif args.command == "batch":
        return asyncio.run(cmd_batch(args))
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())

<div align="center">

# 🎬 HTMLMotion

**Lightweight HTML Animation Video Rendering Engine**
轻量级HTML动画视频渲染引擎

[English](#english) · [简体中文](#简体中文) · [繁體中文](#繁體中文)

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/badge/Install-pip%20install%20htmlmotion-orange.svg)]()

Turn HTML/CSS animations into stunning videos — zero config, lightweight, Python-powered.

</div>

---

<a id="简体中文"></a>

## 🎉 项目介绍 | 简体中文

### 项目定位

**HTMLMotion** 是一款轻量级的 HTML/CSS 动画视频渲染引擎，能够将任意 HTML 页面中的动画效果自动捕获并编码为高质量视频文件。灵感来源于 HTML-to-Video 这一新兴创作范式，独立自研开发，专注于**零配置、轻量化、易用性**。

### 核心价值

- 🎯 **解决痛点**：开发者需要将精美的 HTML/CSS 动画转化为可分享的视频，传统方案复杂且依赖重
- 🔥 **零配置开箱即用**：安装即可使用，无需复杂配置
- 🪶 **极致轻量**：纯 Python 实现，核心依赖仅 Playwright + FFmpeg
- 🎨 **内置模板系统**：6 款精心设计的视频模板，覆盖社交媒体、代码演示、数据报告等场景

### 自研差异化亮点

| 特性 | HTMLMotion | 其他方案 |
|------|-----------|---------|
| 安装复杂度 | ⭐ 零配置 | 需要Node.js/复杂依赖 |
| 核心依赖 | Python + Playwright + FFmpeg | Node.js + Lambda + Studio |
| 模板系统 | ✅ 6款内置模板 | ❌ 无 |
| CSS动画智能检测 | ✅ 自动分析 | ❌ 手动配置 |
| 批量渲染 | ✅ 支持 | ❌ 不支持 |
| 多格式输出 | ✅ MP4/WebM/GIF | 部分支持 |

---

## ✨ 核心特性

- 📸 **智能帧捕获**：基于 Playwright 的精确帧捕获引擎，支持 CSS 动画时序控制
- 🎬 **多格式输出**：支持 **MP4**（H.264）、**WebM**（VP9）、**GIF**（优化调色板）
- 🎨 **6款内置模板**：社交媒体卡片、代码演示、数据报告、名言卡片、公告、倒计时
- 🔍 **CSS动画分析**：自动检测 `@keyframes`、`animation`、`transition`，智能推荐捕获时长
- 📊 **实时进度显示**：终端进度条、帧率显示、ETA 预估
- 🔄 **批量渲染**：一次命令渲染多个 HTML 文件
- ⚙️ **7种质量预设**：HD 1080p、720p、方形、竖屏、GIF优化、高质量、快速渲染
- 📐 **灵活配置**：自定义分辨率、帧率、时长、编码质量等参数
- 🧪 **完善测试**：30+ 单元测试，覆盖核心模块

---

## 🚀 快速开始

### 环境要求

- **Python** 3.8 或更高版本
- **FFmpeg**（系统级安装）
- **Chromium**（通过 Playwright 安装）

### 安装

```bash
# 1. 克隆仓库
git clone https://github.com/gitstq/HTMLMotion.git
cd HTMLMotion

# 2. 安装 Python 依赖
pip install -e .

# 3. 安装浏览器（首次使用）
playwright install chromium

# 4. 安装 FFmpeg（如未安装）
# Ubuntu/Debian:
sudo apt install ffmpeg
# macOS:
brew install ffmpeg
# Windows:
choco install ffmpeg
```

### 基本使用

```bash
# 渲染 HTML 文件为 MP4 视频
htmlmotion render examples/demo.html -o output.mp4

# 自定义参数
htmlmotion render input.html -o output.mp4 --duration 10 --fps 60 --width 1280 --height 720

# 渲染为 GIF
htmlmotion render input.html -o output.gif --format gif

# 使用内置模板
htmlmotion template social-card --title "Hello World" --subtitle "Amazing!" -o card.mp4

# 使用代码演示模板
htmlmotion template code-demo --code "print('Hello!')" --language python -o demo.mp4

# 批量渲染
htmlmotion batch file1.html file2.html file3.html -o ./output/
```

---

## 📖 详细使用指南

### 渲染命令

```bash
htmlmotion render <input.html> [选项]
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `-o, --output` | 输出文件路径 | 输入文件名.mp4 |
| `--duration` | 视频时长（秒） | 自动检测/5.0 |
| `--fps` | 帧率 | 30 |
| `--width` | 视频宽度（像素） | 1920 |
| `--height` | 视频高度（像素） | 1080 |
| `--format` | 输出格式（mp4/webm/gif） | mp4 |
| `--quality` | 输出质量（1-100） | 85 |
| `--scale` | 设备缩放因子 | 1.0 |
| `--preset` | 质量预设 | - |

### 质量预设

```bash
# 高清 1080p
htmlmotion render input.html -o output.mp4 --preset hd_1080p

# 720p
htmlmotion render input.html -o output.mp4 --preset hd_720p

# 方形视频（社交媒体）
htmlmotion render input.html -o output.mp4 --preset square

# 竖屏视频（故事/短视频）
htmlmotion render input.html -o output.mp4 --preset vertical

# GIF 优化
htmlmotion render input.html -o output.gif --preset gif_optimized

# 高质量
htmlmotion render input.html -o output.mp4 --preset high_quality

# 快速渲染
htmlmotion render input.html -o output.mp4 --preset fast_render
```

### 内置模板

```bash
# 查看所有可用模板
htmlmotion templates

# 社交媒体卡片
htmlmotion template social-card \
  --title "你的标题" \
  --subtitle "你的副标题" \
  --author "@你的用户名" \
  -o card.mp4

# 代码演示
htmlmotion template code-demo \
  --code "const x = 42;" \
  --language "javascript" \
  -o code.mp4

# 数据报告
htmlmotion template data-report \
  --title "月度报告" \
  --stats '[{"label":"收入","value":"$12K","change":"+15%"}]' \
  -o report.mp4

# 名言卡片
htmlmotion template quote-card \
  --quote "代码是写给人看的" \
  --author "Harold Abelson" \
  -o quote.mp4

# 公告
htmlmotion template announcement \
  --title "新产品发布" \
  --description "我们很高兴地宣布..." \
  --cta "了解更多" \
  -o announce.mp4

# 倒计时
htmlmotion template countdown \
  --title "活动倒计时" \
  --days 3 --hours 12 --minutes 30 --seconds 0 \
  -o countdown.mp4
```

### 分析 HTML 动画

```bash
htmlmotion analyze input.html
htmlmotion analyze input.html --json
```

### Python API 使用

```python
import asyncio
from htmlmotion.engine import HTMLMotionEngine
from htmlmotion.config import RenderConfig

async def main():
    engine = HTMLMotionEngine()

    # 从文件渲染
    result = await engine.render_file(
        html_path="input.html",
        output_path="output.mp4",
        duration=5.0,
        fps=30,
        format="mp4",
    )
    print(result)

    # 从 HTML 字符串渲染
    html = "<html><body><h1>Hello!</h1></body></html>"
    result = await engine.render_html(
        html_content=html,
        output_path="hello.mp4",
        duration=3.0,
    )

    # 使用模板渲染
    result = await engine.render_template(
        template_name="social-card",
        output_path="card.mp4",
        data={"title": "Hello", "subtitle": "World", "author": "@me"},
    )

    # 批量渲染
    results = await engine.render_batch([
        {"html_path": "a.html", "duration": 5.0},
        {"html_path": "b.html", "duration": 8.0},
    ], output_dir="./videos/")

asyncio.run(main())
```

---

## 💡 设计思路与迭代规划

### 设计理念

HTMLMotion 的核心设计理念是**"写 HTML，出视频"**——让前端开发者用最熟悉的方式（HTML/CSS）创作视频内容，无需学习 After Effects、Premiere 等专业工具。

### 技术选型

| 技术 | 选型原因 |
|------|---------|
| **Python** | 生态成熟、开发者基数大、AI/自动化集成方便 |
| **Playwright** | 跨浏览器、API 现代化、动画控制精确 |
| **FFmpeg** | 业界标准视频编码器、格式支持全面、性能卓越 |

### 后续迭代计划

- [ ] 🎥 **视频拼接**：多段视频合并、转场效果
- [ ] 🖼️ **图片序列输入**：支持从图片序列生成视频
- [ ] 📊 **动态数据模板**：接入 API 实时生成数据可视化视频
- [ ] 🌐 **Web UI**：浏览器端可视化编辑与预览
- [ ] 🔌 **插件系统**：支持自定义编码后端、滤镜、水印
- [ ] 📱 **移动端适配**：竖屏视频优化、平台特定模板
- [ ] 🤖 **AI 集成**：自动生成 HTML 动画内容

---

## 📦 打包与部署指南

### 作为 Python 包安装

```bash
pip install git+https://github.com/gitstq/HTMLMotion.git
```

### 从源码安装

```bash
git clone https://github.com/gitstq/HTMLMotion.git
cd HTMLMotion
pip install -e .
playwright install chromium
```

### 系统要求

| 组件 | 最低要求 | 推荐配置 |
|------|---------|---------|
| Python | 3.8+ | 3.10+ |
| FFmpeg | 4.0+ | 5.0+ |
| 内存 | 512MB | 2GB+ |
| 磁盘空间 | 500MB | 2GB+（用于帧缓存） |

### 兼容环境

- ✅ Linux（Ubuntu 20.04+、Debian 11+、CentOS 8+）
- ✅ macOS（11+）
- ✅ Windows（10+）

---

## 🤝 贡献指南

欢迎贡献代码！请遵循以下规范：

1. **Fork** 本仓库
2. 创建功能分支：`git checkout -b feat/your-feature`
3. 提交更改：`git commit -m 'feat: 添加新功能'`
4. 推送分支：`git push origin feat/your-feature`
5. 提交 **Pull Request**

### 提交规范

遵循 Angular 提交规范：
- `feat:` 新增功能
- `fix:` 修复问题
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具链

### Issue 反馈

请通过 [GitHub Issues](https://github.com/gitstq/HTMLMotion/issues) 提交 Bug 报告或功能建议。

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

<a id="english"></a>

## 🎉 About | English

### What is HTMLMotion?

**HTMLMotion** is a lightweight HTML/CSS animation video rendering engine that automatically captures animations from any HTML page and encodes them into high-quality video files. Inspired by the emerging HTML-to-Video creation paradigm, it's independently developed with a focus on **zero-config, lightweight design, and ease of use**.

### Core Value

- 🎯 **Solves Real Pain Points**: Developers need to convert beautiful HTML/CSS animations into shareable videos — traditional solutions are complex and heavy
- 🔥 **Zero-Config Out of the Box**: Install and use immediately, no complex setup needed
- 🪶 **Ultra Lightweight**: Pure Python implementation, core dependencies are only Playwright + FFmpeg
- 🎨 **Built-in Template System**: 6 carefully designed video templates covering social media, code demos, data reports, and more

### Differentiation

| Feature | HTMLMotion | Other Solutions |
|---------|-----------|----------------|
| Setup Complexity | ⭐ Zero-config | Requires Node.js/complex deps |
| Core Dependencies | Python + Playwright + FFmpeg | Node.js + Lambda + Studio |
| Template System | ✅ 6 built-in templates | ❌ None |
| CSS Animation Detection | ✅ Auto-analysis | ❌ Manual config |
| Batch Rendering | ✅ Supported | ❌ Not supported |
| Multi-format Output | ✅ MP4/WebM/GIF | Partial support |

---

## ✨ Key Features

- 📸 **Smart Frame Capture**: Playwright-powered precise frame capture with CSS animation timing control
- 🎬 **Multi-Format Output**: **MP4** (H.264), **WebM** (VP9), **GIF** (optimized palette)
- 🎨 **6 Built-in Templates**: Social card, code demo, data report, quote card, announcement, countdown
- 🔍 **CSS Animation Analysis**: Auto-detect `@keyframes`, `animation`, `transition` with smart duration suggestion
- 📊 **Real-time Progress**: Terminal progress bar, FPS display, ETA estimation
- 🔄 **Batch Rendering**: Render multiple HTML files in one command
- ⚙️ **7 Quality Presets**: HD 1080p, 720p, Square, Vertical, GIF Optimized, High Quality, Fast Render
- 📐 **Flexible Configuration**: Custom resolution, FPS, duration, encoding quality
- 🧪 **Well Tested**: 30+ unit tests covering core modules

---

## 🚀 Quick Start

### Requirements

- **Python** 3.8+
- **FFmpeg** (system-level install)
- **Chromium** (via Playwright)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/gitstq/HTMLMotion.git
cd HTMLMotion

# 2. Install Python dependencies
pip install -e .

# 3. Install browser (first time only)
playwright install chromium

# 4. Install FFmpeg (if not installed)
# Ubuntu/Debian:
sudo apt install ffmpeg
# macOS:
brew install ffmpeg
# Windows:
choco install ffmpeg
```

### Basic Usage

```bash
# Render HTML file to MP4 video
htmlmotion render examples/demo.html -o output.mp4

# Custom parameters
htmlmotion render input.html -o output.mp4 --duration 10 --fps 60 --width 1280 --height 720

# Render to GIF
htmlmotion render input.html -o output.gif --format gif

# Use built-in template
htmlmotion template social-card --title "Hello World" --subtitle "Amazing!" -o card.mp4

# Code demo template
htmlmotion template code-demo --code "print('Hello!')" --language python -o demo.mp4

# Batch render
htmlmotion batch file1.html file2.html file3.html -o ./output/
```

---

## 📖 Detailed Usage Guide

### Render Command

```bash
htmlmotion render <input.html> [options]
```

| Option | Description | Default |
|--------|-------------|---------|
| `-o, --output` | Output file path | input_filename.mp4 |
| `--duration` | Video duration (seconds) | Auto-detect/5.0 |
| `--fps` | Frames per second | 30 |
| `--width` | Video width (pixels) | 1920 |
| `--height` | Video height (pixels) | 1080 |
| `--format` | Output format (mp4/webm/gif) | mp4 |
| `--quality` | Output quality (1-100) | 85 |
| `--scale` | Device scale factor | 1.0 |
| `--preset` | Quality preset | - |

### Quality Presets

```bash
htmlmotion render input.html -o output.mp4 --preset hd_1080p      # 1080p HD
htmlmotion render input.html -o output.mp4 --preset hd_720p       # 720p HD
htmlmotion render input.html -o output.mp4 --preset square        # Square (social media)
htmlmotion render input.html -o output.mp4 --preset vertical      # Vertical (stories)
htmlmotion render input.html -o output.gif --preset gif_optimized  # Optimized GIF
htmlmotion render input.html -o output.mp4 --preset high_quality   # High quality
htmlmotion render input.html -o output.mp4 --preset fast_render    # Fast rendering
```

### Built-in Templates

```bash
# List all available templates
htmlmotion templates

# Social media card
htmlmotion template social-card --title "Your Title" --subtitle "Subtitle" --author "@user" -o card.mp4

# Code demo
htmlmotion template code-demo --code "const x = 42;" --language "javascript" -o code.mp4

# Data report
htmlmotion template data-report --title "Monthly Report" --stats '[{"label":"Revenue","value":"$12K","change":"+15%"}]' -o report.mp4

# Quote card
htmlmotion template quote-card --quote "Code is poetry" --author "Unknown" -o quote.mp4

# Announcement
htmlmotion template announcement --title "New Launch" --description "We're excited..." --cta "Learn More" -o announce.mp4

# Countdown
htmlmotion template countdown --title "Event Countdown" --days 3 --hours 12 --minutes 30 --seconds 0 -o countdown.mp4
```

### Analyze HTML Animations

```bash
htmlmotion analyze input.html
htmlmotion analyze input.html --json
```

### Python API

```python
import asyncio
from htmlmotion.engine import HTMLMotionEngine

async def main():
    engine = HTMLMotionEngine()

    # Render from file
    result = await engine.render_file(
        html_path="input.html",
        output_path="output.mp4",
        duration=5.0,
        fps=30,
        format="mp4",
    )

    # Render from HTML string
    html = "<html><body><h1>Hello!</h1></body></html>"
    result = await engine.render_html(html_content=html, output_path="hello.mp4", duration=3.0)

    # Render with template
    result = await engine.render_template(
        template_name="social-card",
        output_path="card.mp4",
        data={"title": "Hello", "subtitle": "World", "author": "@me"},
    )

    # Batch render
    results = await engine.render_batch([
        {"html_path": "a.html", "duration": 5.0},
        {"html_path": "b.html", "duration": 8.0},
    ], output_dir="./videos/")

asyncio.run(main())
```

---

## 💡 Design Philosophy & Roadmap

### Design Philosophy

HTMLMotion's core philosophy is **"Write HTML, Get Video"** — letting frontend developers create video content using their most familiar tools (HTML/CSS) without needing to learn After Effects, Premiere, or other professional video tools.

### Tech Stack Choices

| Technology | Why |
|-----------|-----|
| **Python** | Mature ecosystem, large developer base, easy AI/automation integration |
| **Playwright** | Cross-browser, modern API, precise animation control |
| **FFmpeg** | Industry-standard video encoder, comprehensive format support, excellent performance |

### Roadmap

- [ ] 🎥 **Video Concatenation**: Merge multiple clips with transitions
- [ ] 🖼️ **Image Sequence Input**: Generate videos from image sequences
- [ ] 📊 **Dynamic Data Templates**: Real-time data visualization videos via API
- [ ] 🌐 **Web UI**: Browser-based visual editor and preview
- [ ] 🔌 **Plugin System**: Custom encoding backends, filters, watermarks
- [ ] 📱 **Mobile Optimization**: Vertical video optimization, platform-specific templates
- [ ] 🤖 **AI Integration**: Auto-generate HTML animation content

---

## 📦 Installation & Deployment

### Install as Python Package

```bash
pip install git+https://github.com/gitstq/HTMLMotion.git
```

### Install from Source

```bash
git clone https://github.com/gitstq/HTMLMotion.git
cd HTMLMotion
pip install -e .
playwright install chromium
```

### System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| Python | 3.8+ | 3.10+ |
| FFmpeg | 4.0+ | 5.0+ |
| RAM | 512MB | 2GB+ |
| Disk Space | 500MB | 2GB+ (for frame cache) |

### Compatible Platforms

- ✅ Linux (Ubuntu 20.04+, Debian 11+, CentOS 8+)
- ✅ macOS (11+)
- ✅ Windows (10+)

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feat/your-feature`
3. Commit changes: `git commit -m 'feat: add new feature'`
4. Push branch: `git push origin feat/your-feature`
5. Submit a **Pull Request**

### Commit Convention

Follow Angular commit convention:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test-related
- `chore:` Build/toolchain

### Issue Reporting

Please submit bug reports or feature requests via [GitHub Issues](https://github.com/gitstq/HTMLMotion/issues).

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<a id="繁體中文"></a>

## 🎉 專案介紹 | 繁體中文

### 專案定位

**HTMLMotion** 是一款輕量級的 HTML/CSS 動畫影片渲染引擎，能夠將任意 HTML 頁面中的動畫效果自動擷取並編碼為高品質影片檔案。靈感來源於 HTML-to-Video 這一新興創作範式，獨立自研開發，專注於**零配置、輕量化、易用性**。

### 核心價值

- 🎯 **解決痛點**：開發者需要將精美的 HTML/CSS 動畫轉化為可分享的影片，傳統方案複雜且依賴重
- 🔥 **零配置開箱即用**：安裝即可使用，無需複雜配置
- 🪶 **極致輕量**：純 Python 實現，核心依賴僅 Playwright + FFmpeg
- 🎨 **內建模板系統**：6 款精心設計的影片模板，覆蓋社交媒體、程式碼演示、數據報告等場景

### 自研差異化亮點

| 特性 | HTMLMotion | 其他方案 |
|------|-----------|---------|
| 安裝複雜度 | ⭐ 零配置 | 需要 Node.js/複雜依賴 |
| 核心依賴 | Python + Playwright + FFmpeg | Node.js + Lambda + Studio |
| 模板系統 | ✅ 6 款內建模板 | ❌ 無 |
| CSS 動畫智慧檢測 | ✅ 自動分析 | ❌ 手動配置 |
| 批量渲染 | ✅ 支援 | ❌ 不支援 |
| 多格式輸出 | ✅ MP4/WebM/GIF | 部分支援 |

---

## ✨ 核心特性

- 📸 **智慧幀擷取**：基於 Playwright 的精確幀擷取引擎，支援 CSS 動畫時序控制
- 🎬 **多格式輸出**：支援 **MP4**（H.264）、**WebM**（VP9）、**GIF**（優化調色板）
- 🎨 **6 款內建模板**：社交媒體卡片、程式碼演示、數據報告、名言卡片、公告、倒計時
- 🔍 **CSS 動畫分析**：自動偵測 `@keyframes`、`animation`、`transition`，智慧推薦擷取時長
- 📊 **即時進度顯示**：終端進度條、幀率顯示、ETA 預估
- 🔄 **批量渲染**：一次指令渲染多個 HTML 檔案
- ⚙️ **7 種品質預設**：HD 1080p、720p、方形、直立、GIF 優化、高品質、快速渲染
- 📐 **靈活配置**：自訂解析度、幀率、時長、編碼品質等參數
- 🧪 **完善測試**：30+ 單元測試，覆蓋核心模組

---

## 🚀 快速開始

### 環境需求

- **Python** 3.8 或更高版本
- **FFmpeg**（系統級安裝）
- **Chromium**（透過 Playwright 安裝）

### 安裝

```bash
# 1. 克隆倉庫
git clone https://github.com/gitstq/HTMLMotion.git
cd HTMLMotion

# 2. 安裝 Python 依賴
pip install -e .

# 3. 安裝瀏覽器（首次使用）
playwright install chromium

# 4. 安裝 FFmpeg（如未安裝）
# Ubuntu/Debian:
sudo apt install ffmpeg
# macOS:
brew install ffmpeg
# Windows:
choco install ffmpeg
```

### 基本使用

```bash
# 渲染 HTML 檔案為 MP4 影片
htmlmotion render examples/demo.html -o output.mp4

# 自訂參數
htmlmotion render input.html -o output.mp4 --duration 10 --fps 60 --width 1280 --height 720

# 渲染為 GIF
htmlmotion render input.html -o output.gif --format gif

# 使用內建模板
htmlmotion template social-card --title "Hello World" --subtitle "Amazing!" -o card.mp4

# 批量渲染
htmlmotion batch file1.html file2.html file3.html -o ./output/
```

---

## 📖 詳細使用指南

### 渲染指令

```bash
htmlmotion render <input.html> [選項]
```

| 參數 | 說明 | 預設值 |
|------|------|--------|
| `-o, --output` | 輸出檔案路徑 | 輸入檔案名.mp4 |
| `--duration` | 影片時長（秒） | 自動偵測/5.0 |
| `--fps` | 幀率 | 30 |
| `--width` | 影片寬度（像素） | 1920 |
| `--height` | 影片高度（像素） | 1080 |
| `--format` | 輸出格式（mp4/webm/gif） | mp4 |
| `--quality` | 輸出品質（1-100） | 85 |

### 內建模板

```bash
# 查看所有可用模板
htmlmotion templates

# 社交媒體卡片
htmlmotion template social-card --title "你的標題" --subtitle "你的副標題" --author "@使用者名稱" -o card.mp4

# 程式碼演示
htmlmotion template code-demo --code "print('Hello!')" --language python -o demo.mp4

# 數據報告
htmlmotion template data-report --title "月度報告" --stats '[{"label":"收入","value":"$12K","change":"+15%"}]' -o report.mp4

# 名言卡片
htmlmotion template quote-card --quote "程式碼是寫給人看的" --author "Harold Abelson" -o quote.mp4

# 公告
htmlmotion template announcement --title "新產品發布" --description "我們很高興地宣布..." --cta "了解更多" -o announce.mp4

# 倒計時
htmlmotion template countdown --title "活動倒計時" --days 3 --hours 12 --minutes 30 --seconds 0 -o countdown.mp4
```

### Python API 使用

```python
import asyncio
from htmlmotion.engine import HTMLMotionEngine

async def main():
    engine = HTMLMotionEngine()

    # 從檔案渲染
    result = await engine.render_file(
        html_path="input.html",
        output_path="output.mp4",
        duration=5.0,
        fps=30,
    )

    # 從 HTML 字串渲染
    html = "<html><body><h1>Hello!</h1></body></html>"
    result = await engine.render_html(html_content=html, output_path="hello.mp4", duration=3.0)

    # 使用模板渲染
    result = await engine.render_template(
        template_name="social-card",
        output_path="card.mp4",
        data={"title": "Hello", "subtitle": "World", "author": "@me"},
    )

asyncio.run(main())
```

---

## 💡 設計思路與迭代規劃

### 設計理念

HTMLMotion 的核心設計理念是**「寫 HTML，出影片」**——讓前端開發者用最熟悉的方式（HTML/CSS）創作影片內容，無需學習 After Effects、Premiere 等專業工具。

### 後續迭代計劃

- [ ] 🎥 **影片拼接**：多段影片合併、轉場效果
- [ ] 🖼️ **圖片序列輸入**：支援從圖片序列生成影片
- [ ] 📊 **動態數據模板**：接入 API 即時生成數據可視化影片
- [ ] 🌐 **Web UI**：瀏覽器端可視化編輯與預覽
- [ ] 🔌 **外掛系統**：支援自訂編碼後端、濾鏡、浮水印
- [ ] 📱 **行動端適配**：直立影片優化、平台特定模板
- [ ] 🤖 **AI 整合**：自動生成 HTML 動畫內容

---

## 📦 打包與部署指南

### 作為 Python 套件安裝

```bash
pip install git+https://github.com/gitstq/HTMLMotion.git
```

### 系統需求

| 元件 | 最低需求 | 推薦配置 |
|------|---------|---------|
| Python | 3.8+ | 3.10+ |
| FFmpeg | 4.0+ | 5.0+ |
| 記憶體 | 512MB | 2GB+ |
| 磁碟空間 | 500MB | 2GB+（用於幀快取） |

### 相容環境

- ✅ Linux（Ubuntu 20.04+、Debian 11+、CentOS 8+）
- ✅ macOS（11+）
- ✅ Windows（10+）

---

## 🤝 貢獻指南

歡迎貢獻程式碼！請遵循以下規範：

1. **Fork** 本倉庫
2. 建立功能分支：`git checkout -b feat/your-feature`
3. 提交變更：`git commit -m 'feat: 新增功能'`
4. 推送分支：`git push origin feat/your-feature`
5. 提交 **Pull Request**

### 提交規範

遵循 Angular 提交規範：
- `feat:` 新增功能
- `fix:` 修復問題
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建構/工具鏈

### Issue 回饋

請透過 [GitHub Issues](https://github.com/gitstq/HTMLMotion/issues) 提交 Bug 回報或功能建議。

---

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

<div align="center">

**Made with ❤️ by [gitstq](https://github.com/gitstq)**

</div>

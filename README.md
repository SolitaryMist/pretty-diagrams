# Pretty Diagrams

[English](#english) | [中文](#中文)

![6 Curated Visual Themes Showcase](./assets/pretty_diagrams_themes_demo.png)

---

<a name="english"></a>

## English

**Pretty Diagrams** is an Agent Skill that generates clean, publication-grade technical diagrams—architecture charts, sequence diagrams, state machines, and flowcharts—using hand-crafted SVG instead of cramped raw Mermaid output.

### How To Use

```bash
npx skills add https://github.com/SolitaryMist/pretty-diagrams
```

### Features

- **Custom SVG Geometry**: Clean typography, semantic color hierarchy, rounded pill labels, and dedicated side channels so connector lines never cross over text.
- **6 Curated Visual Themes**: Switch styles on demand via theme ID.
- **3x HD PNG + Lossless SVG**: Renders via `weasyprint` + `pdftoppm` at 288 DPI (~2700px–3000px wide) with full CJK font support, avoiding blurry chat-compressed exports.

### Visual Themes

| Theme ID | Style | Best For |
| :--- | :--- | :--- |
| `tech-clean` (default) | Light slate canvas, crisp white cards, low-saturation blue/violet/emerald accents | Engineering blogs, RFCs, architecture docs |
| `dark-slate` | Deep `#0B1120` dark canvas, subtle elevated cards, bright cyan/violet/emerald borders | Dark-mode docs, keynote slides, showcases |
| `warm-editorial` | Warm `#FAF8F5` paper canvas, terracotta/sage/ochre palette | Product memos, essays, executive decks |
| `blueprint` | Classic `#0F2942` CAD navy canvas, fine grid overlay, ice-blue technical lines | Infrastructure, network topology, hardware |
| `mono-minimal` | Pure white canvas, high-contrast black ink, subtle grayscale fills | Academic papers, whitepapers, print PDFs |
| `pastel-soft` | Soft macaron fills (sky/lavender/mint/peach), generous rounded pills | Onboarding guides, cross-team sharing |

### Repository Structure

```text
pretty-diagrams/
├── SKILL.md                              # Agent skill definition & workflow
├── README.md                             # Bilingual documentation
├── LICENSE                               # MIT License
├── references/
│   └── themes.md                         # Exact hex color tokens for all 6 themes
├── scripts/
│   └── render_svg.py                     # 3x HD PNG (288 DPI) & ZIP exporter
└── assets/
    └── pretty_diagrams_themes_demo.png   # 6-theme side-by-side showcase
```

### Quick Start

1. **Install dependencies** (for local Python rendering):
   ```bash
   pip install weasyprint pillow
   # macOS
   brew install poppler
   # Ubuntu / Debian
   sudo apt-get install poppler-utils
   ```
2. **Use in your AI Agent**: Add this repository to your agent's skills directory, then prompt:
   > "Draw a microservices architecture diagram using the `dark-slate` theme."
   > "Replace the Mermaid flowcharts in this RFC with `tech-clean` SVG diagrams and export 3x PNGs."

---

<a name="中文"></a>

## 中文

**Pretty Diagrams** 是一个用于生成高颜值技术图的 Agent Skill。它通过手写语义化 SVG 替代粗糙拥挤的原生 Mermaid，支持架构图、时序图、状态机和流程图，并内置 6 套精选视觉风格与 3 倍超清导出流水线。

### 如何使用

```bash
npx skills add https://github.com/SolitaryMist/pretty-diagrams
```

### 核心特性

- **告别原生 Mermaid 的拥挤与穿线**：支持分层架构外绕通道、带底色胶囊的箭头标签、规范的留白与中英文混排字体栈。
- **内置 6 套精选配色风格**：一句提示词即可切换清爽技术风、深空暗黑风、暖纸杂志风、工程蓝图风、极简黑白风和柔和马卡龙风。
- **3 倍超清 PNG + 无损 SVG**：基于 `weasyprint` + `pdftoppm`（288 DPI）输出约 2700px–3000px 宽的高清大图，完美保留中文字体，避免聊天窗口压缩导致的糊图问题。

### 风格一览

| 风格 ID | 视觉特点 | 适用场景 |
| :--- | :--- | :--- |
| `tech-clean`（默认） | 浅灰白底 + 低饱和蓝/紫/绿/琥珀语义色 | 技术博客、RFC、系统架构文档 |
| `dark-slate` | 深空暗色画布 + 青/紫/绿高亮描边 | 暗黑风文档、PPT 汇报、技术分享 |
| `warm-editorial` | 暖米纸质底色 + 陶土/鼠尾草绿/赭石色 | 产品方案、深度长文、管理层汇报 |
| `blueprint` | 经典深蓝工程蓝图 + 细网格线 + 等宽字体 | 基础设施、网络拓扑、硬件架构 |
| `mono-minimal` | 极简黑白灰瑞士印刷风，高对比度无杂色 | 学术论文、行业白皮书、黑白打印 |
| `pastel-soft` | 柔和马卡龙色块 + 大圆角胶囊 | 新人上手指南、跨团队协作宣讲 |

### 本地渲染依赖

```bash
pip install weasyprint pillow
# macOS
brew install poppler
# Ubuntu / Debian
sudo apt-get install poppler-utils
```

### 使用示例

将本仓库安装到你的 Agent Skill 目录后，直接对话触发：

- 「帮我把文章里的 Mermaid 流程图全部重画成 `tech-clean` 风格，导出 3 倍高清 PNG。」
- 「用 `blueprint` 风格画一张 Kubernetes 集群网络拓扑图。」
- 「用 `dark-slate` 风格画一个 OAuth 2.0 授权时序图。」

## License

MIT

---
name: pretty-diagrams
description: Generate clean, publication-grade technical diagrams, architecture charts, sequence diagrams, state machines, and flowcharts using custom SVG instead of raw Mermaid. Supports 6 curated visual themes (Tech Clean, Dark Slate, Warm Editorial, Blueprint, Monochrome Minimal, Pastel Soft) and exports 3x HD PNG plus lossless SVG. Use whenever the user asks to draw, redesign, or beautify a flowchart, architecture diagram, sequence diagram, state machine, system topology, or replace ugly Mermaid diagrams.
---

# Pretty Diagrams

Design and render crisp, publication-grade technical diagrams using hand-crafted SVG and a 3x HD rasterization pipeline, replacing cramped raw Mermaid output.

## When to Use

- The user asks to draw a flowchart, architecture diagram, sequence diagram, state machine, or data pipeline.
- The user wants to replace or beautify existing Mermaid code blocks in an article, RFC, or design doc.
- The user asks for high-resolution PNG or lossless SVG diagrams in a specific visual style (e.g., dark mode, warm editorial, blueprint, minimal).

## Visual Themes

Default to `tech-clean` unless the user asks for a specific style. Read `references/themes.md` for exact hex palettes, card treatments, and `<defs>` templates before writing SVG.

| Theme ID | Visual Style | Best For |
| :--- | :--- | :--- |
| `tech-clean` (default) | Light slate canvas, crisp white cards, low-saturation blue/violet/emerald accents | Engineering blogs, RFCs, architecture docs |
| `dark-slate` | Deep `#0B1120` dark canvas, subtle elevated cards, crisp cyan/violet/emerald borders | Dark-mode docs, keynote slides, dev showcases |
| `warm-editorial` | Warm `#FAF8F5` paper canvas, terracotta/sage/ochre accents, refined serif/sans feel | Product memos, essays, executive decks |
| `blueprint` | Classic `#0F2942` CAD navy canvas, fine grid pattern, ice-blue/white technical lines | Infrastructure, network topology, hardware |
| `mono-minimal` | Pure white canvas, high-contrast black ink, subtle grayscale fills, zero clutter | Academic papers, whitepapers, print PDFs |
| `pastel-soft` | Soft macaron fills (sky/lavender/mint/peach), generous rounded pills | Cross-functional sharing, onboarding guides |

## Workflow

1. **Choose the right layout archetype.** Map the user's diagram to a clean geometric structure before writing coordinates:

   - **Layered Architecture**: Horizontal tier bands with a colored left accent bar; route cross-tier bypass arrows through dedicated outer side channels so lines never cross over text.
   - **Sequence Diagram**: Top actor cards, dashed vertical lifelines, numbered step badges, and grouped `alt` scenario boxes with pill headers.
   - **State Machine**: Left-to-right happy path with the core active state highlighted by a thicker border; place error/idle branches below and terminal states on the right.
   - **Pipeline / Flowchart**: Left-to-right step cards with `STEP 01` headers, or a 2-row snake flow when there are 6+ steps; drop fallback/retry branches cleanly beneath decision nodes.
   - **Dual-Track / Routing**: Entry node on the left, central gateway/router, parallel upper/lower tracks, converging into shared storage on the right.

2. **Load theme tokens.** Open `references/themes.md` and copy the exact canvas, card, border, text, and marker colors for the chosen theme.

3. **Author self-contained SVG.** Follow these rules to keep every diagram clean and readable:

   - Set explicit `width`, `height`, and matching `viewBox="0 0 W H"`.
   - Use installed CJK-capable sans and monospace font stacks (e.g., `'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', sans-serif` and `'Noto Sans Mono CJK SC', 'JetBrains Mono', monospace`) so Chinese and English align cleanly.
   - Define reusable `<marker>` arrowheads in `<defs>` matching each semantic arrow color.
   - Place arrow labels inside small rounded pill `<rect>` backgrounds when a label sits on top of a connector line.
   - Leave at least 36px outer padding and 24px-32px gaps between cards so nothing feels cramped.

4. **Render to 3x HD PNG and package lossless SVG.** Run `scripts/render_svg.py` (using WeasyPrint + `pdftoppm` at 288 DPI, which produces ~2700px-3000px wide crisp PNGs).

   - For a single diagram, export the 3x PNG directly (and offer the SVG if helpful).
   - For multiple diagrams (3+), package both `png_3x/` and `svg/` into a single `.zip` archive so the user gets full-resolution files without chat compression.

5. **Visually inspect before delivering.** View the rendered PNGs and verify:

   - Zero text clipping or overflow outside cards.
   - Zero connector lines passing through titles or node labels.
   - Consistent alignment, font weights, and visual hierarchy across all diagrams in the set.
   - If any line crosses a label, adjust coordinates and re-render before finishing.

## Gotchas

- **Chat previews compress images**: Always render at 288 DPI (3x scale) and provide a `.zip` containing both `png_3x/` and lossless `.svg` files when generating a set of diagrams, so downloads stay razor-sharp.
- **Avoid missing SVG rasterizers**: Sandboxes often lack `cairosvg`, `rsvg-convert`, or `inkscape`. Rendering an exact-sized HTML wrapper via `weasyprint` to PDF and rasterizing with `pdftoppm -png -r 288 -singlefile` is reliable and preserves CJK fonts cleanly.
- **Keep diagrams focused**: If a single diagram has more than 12-14 nodes, split it into an overview diagram plus detail diagrams rather than shrinking fonts below 10.5px.

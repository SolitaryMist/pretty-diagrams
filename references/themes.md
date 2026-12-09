# Pretty Diagrams - Theme Reference

Use these exact color tokens when authoring SVGs for each theme. Keep stroke widths between `1.5` and `2.2`, border radii at `10`-`14` for cards and `16` for the outer canvas.

## 1. Tech Clean (`tech-clean`, Default)

Modern light SaaS and technical blog look. High readability, subtle tint hierarchy.

- **Outer / Inner Canvas**: `#FFFFFF` / `#F8FAFC`, border `#E2E8F0`
- **Typography**: Title `#0F172A`, Subtitle `#475569`, Muted `#64748B`
- **Default Card**: Fill `#FFFFFF`, Stroke `#CBD5E1`
- **Semantic Accents**:
  - Blue (User / Entry): Fill `#EFF6FF`, Stroke `#3B82F6` (or `#93C5FD`), Text `#1D4ED8`, Bar `#2563EB`
  - Violet (Platform / API): Fill `#F5F3FF`, Stroke `#8B5CF6` (or `#C4B5FD`), Text `#5B21B6`, Bar `#7C3AED`
  - Emerald (Runtime / Success): Fill `#ECFDF5`, Stroke `#059669` (or `#6EE7B7`), Text `#065F46`, Bar `#059669`
  - Amber (Storage / Decision): Fill `#FFFBEB`, Stroke `#F59E0B` (or `#FCD34D`), Text `#B45309`, Bar `#D97706`
  - Rose (Error / Conflict): Fill `#FFF1F2`, Stroke `#E11D48`, Text `#BE123C`, Bar `#DC2626`
- **Neutral Connector**: `#475569`, Lifeline `#CBD5E1`

## 2. Dark Slate (`dark-slate`)

Sleek developer dark mode for presentations, dark docs, and engineering showcases.

- **Outer / Inner Canvas**: `#090D16` / `#0F172A`, border `#1E293B`
- **Typography**: Title `#F8FAFC`, Subtitle `#CBD5E1`, Muted `#94A3B8`
- **Default Card**: Fill `#1E293B`, Stroke `#334155`
- **Semantic Accents**:
  - Cyan (User / Entry): Fill `#0C2233`, Stroke `#38BDF8`, Text `#7DD3FC`, Bar `#0EA5E9`
  - Violet (Platform / API): Fill `#1E1636`, Stroke `#A78BFA`, Text `#DDD6FE`, Bar `#8B5CF6`
  - Emerald (Runtime / Success): Fill `#0B2922`, Stroke `#34D399`, Text `#6EE7B7`, Bar `#10B981`
  - Amber (Storage / Decision): Fill `#2B200B`, Stroke `#FBBF24`, Text `#FDE68A`, Bar `#F59E0B`
  - Rose (Error / Conflict): Fill `#2D121B`, Stroke `#FB7185`, Text `#FECDD3`, Bar `#F43F5E`
- **Neutral Connector**: `#94A3B8`, Lifeline `#334155`

## 3. Warm Editorial (`warm-editorial`)

Calm, human, paper-like editorial palette suited for product specs, essays, and leadership reviews.

- **Outer / Inner Canvas**: `#F7F4EF` / `#FAF8F5`, border `#E6DFD5`
- **Typography**: Title `#1F1D1A`, Subtitle `#57534E`, Muted `#78716C`
- **Default Card**: Fill `#FFFFFF`, Stroke `#D6CEC2`
- **Semantic Accents**:
  - Terracotta (Primary / Highlight): Fill `#FDF2EE`, Stroke `#D97757`, Text `#9A3412`, Bar `#C25938`
  - Sage (Runtime / Success): Fill `#F2F7F4`, Stroke `#6B9080`, Text `#2D5A47`, Bar `#4D7C6A`
  - Ochre (Storage / Decision): Fill `#FDF8EC`, Stroke `#D4A34A`, Text `#855B15`, Bar `#B8862D`
  - Slate Ink (Platform / Neutral): Fill `#F4F3F1`, Stroke `#78716C`, Text `#292524`, Bar `#57534E`
  - Brick (Error / Conflict): Fill `#FDF0F0`, Stroke `#C24141`, Text `#881313`, Bar `#B91C1C`
- **Neutral Connector**: `#57534E`, Lifeline `#D6CEC2`

## 4. Blueprint (`blueprint`)

Technical CAD blueprint aesthetic with subtle grid overlay and crisp monospace labels.

- **Outer / Inner Canvas**: `#0B1F3A` / `#0F2942`, border `#1E4976`
- **Optional Grid Pattern in `<defs>`**:
  ```xml
  <pattern id="bp-grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#1B3B5C" stroke-width="0.7"/>
  </pattern>
  ```
- **Typography**: Title `#F0F9FF`, Subtitle `#BAE6FD`, Muted `#7DD3FC`
- **Default Card**: Fill `#133454`, Stroke `#38BDF8` (stroke-width `1.4`)
- **Semantic Accents**:
  - Primary Node: Fill `#163E66`, Stroke `#7DD3FC`, Text `#FFFFFF`
  - Highlight / Active: Fill `#164E63`, Stroke `#22D3EE`, Text `#ECFEFF`
  - Warning / Note: Fill `#2C2A1E`, Stroke `#FCD34D`, Text `#FEF08A`
  - Dashed Sub-Container: Fill `none`, Stroke `#38BDF8`, `stroke-dasharray="6,4"`
- **Neutral Connector**: `#7DD3FC`, Lifeline `#1E4976`

## 5. Monochrome Minimal (`mono-minimal`)

Swiss editorial black-and-white style for academic papers, formal specs, and print-ready PDFs.

- **Outer / Inner Canvas**: `#FFFFFF` / `#FFFFFF`, border `#111827` (or `#E5E7EB`)
- **Typography**: Title `#09090B`, Subtitle `#3F3F46`, Muted `#71717A`
- **Default Card**: Fill `#FFFFFF`, Stroke `#18181B` (stroke-width `1.5`)
- **Hierarchy via Tone and Stroke**:
  - Primary / Active Node: Fill `#18181B`, Stroke `#18181B`, Text `#FFFFFF`
  - Secondary Node: Fill `#F4F4F5`, Stroke `#27272A`, Text `#18181B`
  - Group Container: Fill `#FAFAFA`, Stroke `#A1A1AA`, `stroke-dasharray="5,4"`
  - Decision / Alert: Fill `#FFFFFF`, Stroke `#18181B`, double border or thicker `2.2` stroke
- **Neutral Connector**: `#18181B`, Lifeline `#D4D4D8`

## 6. Pastel Soft (`pastel-soft`)

Approachable, friendly macaron style for onboarding docs, workshops, and product/design sharing.

- **Outer / Inner Canvas**: `#FFFDFB` / `#FFF9F5`, border `#F3E8DF`
- **Typography**: Title `#2E294E`, Subtitle `#5C5470`, Muted `#8B82A1`
- **Default Card**: Fill `#FFFFFF`, Stroke `#E5DCEB`, `rx="14"`
- **Semantic Accents**:
  - Sky: Fill `#E8F4FD`, Stroke `#7CC0F5`, Text `#1E5B8A`
  - Lavender: Fill `#F3ECFF`, Stroke `#B594F5`, Text `#543399`
  - Mint: Fill `#E7FAF3`, Stroke `#6ED4B0`, Text `#186A50`
  - Peach: Fill `#FFF1E6`, Stroke `#F7AE7E`, Text `#9A4718`
  - Coral (Alert): Fill `#FFEBF0`, Stroke `#F48BA9`, Text `#9E2549`
- **Neutral Connector**: `#7E7498`, Lifeline `#DFD6E8`

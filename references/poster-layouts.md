# Poster Layout Library — v3.0 (10 Exhibition-Grade Poster Archetypes)

Core shift from v2 to v3: **Stop designing "PowerPoint slides with nice fonts." Start designing 16:9 International Graphic Design Posters.**

Distilled from **Josef Müller-Brockmann** (*Grid Systems in Graphic Design*, Tonhalle Zurich concert posters), **Russian Constructivism** (Rodchenko / El Lissitzky dynamic diagonal geometry), **Swiss Concrete Art** (Max Bill mathematical progressions), and **Tokyo–Zurich Modern Exhibition Posters** (Kenya Hara / Ikko Tanaka negative space & vertical CJK typography).

> **Hard Anti-Monotony & Pure-Canvas Rules:**
> - Never place a uniform top-left header + neat bulleted body on more than **2 consecutive slides**. Shift spatial gravity across every section by combining at least **4–6 archetypes** from `P01`–`P10` below.
> - **Zero bottom-right page numbers or slide footers (`02`, `02 / 12`, `02/12`):** Keep the poster canvas completely pure — never stamp slide counters onto corners (`ppt_engine.py --validate` automatically warns on bottom-right page numbers).

---

## The 10 Poster Composition Archetypes (`P01`–`P10`)

### P01 · Edge-Bleed Monumental Cropping (全出血巨字裁切海报)
- **Poster Logic:** Scale a key numeral, symbol, or word so massive (`220–340pt`) that it **deliberately bleeds past 1–2 canvas edges** (`x = -0.35`, `y = -0.60`, or cropped past `13.333 in`). The viewer's brain completes the cropped form off-canvas, creating colossal scale and instant visual shock.
- **Pairing:** Counterbalance the cropped colossus with ultra-crisp `10–14pt` micro-typography locked tightly into the opposite golden-ratio corner (`x ≈ 8.24` or bottom-left).
- **Best for:** Covers, dramatic KPI shocks (`38.58`, `$30K`, `24H`), chapter turning points.

### P02 · Four-Corner Perimeter Lock (四角压边 · 中央留空剧场)
- **Poster Logic:** Pin quiet metadata, dates, index codes, and concise editorial lines flush to the **four outer corners (`TL / TR / BL / BR`)**, squeezing the frame to create a **high-tension central void** occupied by ONE sculptural geometric protagonist (e.g., a concentric `blockArc` aperture, a rotated square, or a single stark assertion).
- **Best for:** Covers, conceptual pivots, visual-metaphor showcases, closing posters.

### P03 · Constructivist Diagonal Slash (构成主义对角斜切海报)
- **Poster Logic:** Abandon horizontal stasis. Cut across the 16:9 canvas with an **angled architectural beam, wedge, or diagonal typographic axis** (`rot_deg = -15°` to `-32°` or `+15°` to `+30°` using `add_rect` / `add_gradient_rect` / `add_shape("parallelogram")`). Lock text cleanly along the calm triangle pocket created by the slash.
- **Best for:** Paradigm shifts, tension/conflict slides, technological breakthroughs, before-vs-after disruption.

### P04 · Vertical CJK Exhibition Spine (纵排东方汉字书脊海报)
- **Poster Logic:** Use native East Asian vertical typography (`add_text(..., vertical=True)` → `vert="eaVert"`) to run a monumental `44–72pt` Chinese title or conceptual word vertically down the right or left architectural channel, contrasted against crisp horizontal technical annotations and `Consolas` metadata.
- **Best for:** Cultural, sociological, historical, architectural, and high-taste Chinese keynotes.

### P05 · Concrete Art Mathematical Protagonist (布罗克曼数学构成几何图腾)
- **Poster Logic:** Replace dry text explanations with **mathematically exact, iconic native-OOXML visual diagrams** built from pure geometry:
  - **Concentric `blockArc` Sweeps** (inspired by Müller-Brockmann's *Beethoven* poster): e.g., optical aperture jump `0.33 NA → 0.55 NA`, wave propagation, acoustic/temporal rhythm.
  - **Proportional Area Mosaic / Die Grid:** e.g., `1×` vs `3.3×` vs `5.5×` physical silicon reticle squares laid out to true geometric area scale!
  - **Nested Golden-Ratio Squares / Target Rings (`donut`):** e.g., concentric market tiers, multi-layer security/policy shells.
  - **Architectural Cross-Section Stack:** e.g., 3D FinFET vs GAA nanosheet channels + Backside Power layers drawn in razor-sharp monochrome + crimson geometry.
- **Rule:** Every geometric diagram MUST be **meaningful data or structural metaphor**, never random wallpaper decoration.

### P06 · Break-the-Grid Modular Swiss Matrix (严苛网格 + 单点破格)
- **Poster Logic:** Establish an austere 3- or 4-column Swiss modular grid using whisper `0.012 in` horizontal hairlines (zero cell borders, zero card boxes) to compare scholars, architectures, or specifications — then deliberately **break one grid boundary** with an oversized red index, overlapping accent band, or cropped focal ring so the table feels like an art poster rather than Excel.

### P07 · Staggered Typographic Staircase (阶梯错落动势排版)
- **Poster Logic:** Arrange 3–4 progressive milestones, eras, or causal steps **diagonally descending (or ascending)** across the full canvas (`Step 1` upper-left → `Step 2` mid-center → `Step 3` lower-right), each anchored by an oversized `Impact` numeral and a razor horizontal hairline. Creates unstoppable left-to-right, top-to-bottom kinetic eye momentum.

### P08 · Constructivist Polarity Cut (高反差全出血切割 — 水平 / 非对称 / 斜切)
- **Poster Logic:** Reserve at most **1–2 per deck** for the sharpest conceptual clash. Go beyond cliché 50/50 vertical boxes:
  - **Horizontal Horizon Cut (`60/40` top dark / bottom light)** — e.g., macro surface above vs hidden reality underneath.
  - **Asymmetric `32/68` Vertical Cut** — narrow dark baseline spine vs broad light causal analysis.
  - **Angled Diagonal Polarity Cut** — `rtTriangle` or rotated full-bleed plane slicing dark against light.

### P09 · Blueprint Exploded Anatomy (工业蓝图爆炸拆解构图)
- **Poster Logic:** Show a system as a **compact assembled geometric stack** on Slide A, then **explode its layers apart across the full 16:9 canvas** on Slide B (separated along vertical, horizontal, or diagonal axes) with precision `0.014 in` leader hairlines and `Consolas` technical callouts pointing to each layer's role.

### P10 · Stark Gallery Exhibition Pause (极简画廊留白定格)
- **Poster Logic:** `≥68%` stark monochrome void (dark obsidian OR warm gallery paper), zero boxes, zero clutter. Place ONE off-center golden-ratio focal assertion (`x ≈ 5.09` or `1.10`) pairing `22pt Light` lead with `48–56pt Black` white/crimson punchline and a quiet colophon footer.

---

## Native OOXML Shape Recipes for Posters (`ppt_engine.py` v3.0)

| Visual Element | Exact `ppt_engine.py` Call |
|---|---|
| **Sweeping Swiss Arc** (`Beethoven` style) | `s.add_shape("blockArc", x, y, d, d, fill=RED, adj={"adj1": 0, "adj2": 5400000, "adj3": 14000}, rot_deg=deg, name="!!arc_1")` |
| **Precision Optical Ring** (`donut`) | `s.add_shape("donut", x, y, d, d, fill=WHITE, alpha=0.22, adj={"adj": 6500}, name="!!ring_1")` |
| **Architectural Hollow Frame** (`frame`) | `s.add_shape("frame", x, y, w, h, fill=WHITE, alpha=0.18, adj={"adj1": 4500}, rot_deg=deg, name="!!frm_1")` |
| **Constructivist Diagonal Wedge** | `s.add_shape("parallelogram", x, y, w, h, fill=RED, adj={"adj": 22000}, rot_deg=deg, name="!!slash")` |
| **Vertical CJK Poster Title** | `s.add_text(x, y, 1.2, 5.8, "纵排大标题", size_pt=48, color=WHITE, font_cn=FONT_DISPLAY_CN, bold=True, vertical=True, name="!!vtitle")` |
| **Rotated Constructivist Label** | `s.add_text(x, y, w, h, "AXIS 01", size_pt=12, color=RED_BRIGHT, font_en=FONT_MONO, rot_deg=-18, name="!!ax_lbl")` |

---
name: delicious-ppt
description: >-
  Creates or redesigns jaw-dropping graphic-design-poster PowerPoint (.pptx) presentations rooted
  in International Typographic Style (Swiss grid), Russian Constructivism, Tokyo-Zurich exhibition
  posters, chiaroscuro monochrome lighting, surgical signal-red accents, cinema-grade multi-plane
  PowerPoint Morph (平滑移动) choreography, and humanized non-AI-sounding copywriting. Use whenever
  the user asks to make, redesign, or polish a PPT/deck/slides in poster style, industrial
  minimalist style, monochrome+red style, or with smooth Keynote-grade Morph transitions.
---

# Delicious PPT (`delicious-ppt` · v3.0 Poster & Cinema-Morph System)

A zero-dependency presentation design system built on **real exhibition-poster graphic design** (Josef Müller-Brockmann Swiss Grid, Constructivist geometry, edge-bleed cropping, vertical CJK spines) and **Keynote/cinema-grade PowerPoint Morph choreography**.

> **Anti-Boring-Slide Law (拒绝平庸 PPT，把每一页做成展览级海报):**
> 1. **Break "Header-Top + Bullets-Below" Monotony:** Never repeat the same top-left header + neat list layout on more than 2 consecutive slides. Build every deck from at least **4 distinct Poster Archetypes** in [references/poster-layouts.md](./references/poster-layouts.md) (Edge-Bleed Cropped Type, Four-Corner Perimeter Lock, Constructivist Diagonal Slash, Vertical CJK Spine, Concrete Art Geometric Protagonist, Staggered Staircase, Exploded Blueprint Anatomy).
> 2. **Geometric Visual Protagonists, Not Pure Text Walls:** At least **40% of slides** must feature a bold, mathematically crisp native-OOXML visual protagonist (`blockArc` arcs, `donut` optical rings, `parallelogram`/`rtTriangle` slashes, exploded 3D/layer schematics, die mosaics, proportional columns) built via `add_shape` / `add_rect` / `add_ellipse`.
> 3. **Cinema-Grade Kinetic Morph, Not Tiny Label Nudges:** Target **75–85% Morph transitions** with **6–18 coordinated `!!` actors** — multi-plane parallax dollies (`1050–1450 ms`), rotational blueprint deconstructions (`rot_deg` + explode), persistent visual protagonists evolving across 3–5 consecutive slides, and edge-bleed entrances/exits.
> 4. **Zero Template-Cloning:** Keep the visual DNA constant; **never clone** `examples/reference_deck_v25.py`'s slide order or fixed coordinates.

## Visual DNA (Fixed Across Every Deck)

| Dimension | Standard |
|---|---|
| **Canvas & Lighting** | 16:9 widescreen (`13.333 × 7.500 in`), `0px` sharp corners · Native `<p:bg>` `135°` studio chiaroscuro wash + 4-stop Gaussian `add_spotlight` (`alpha 7–14%`) · Selective floating slabs (`blur 38–42pt`, `dist 14–15pt`) |
| **Palette (60-30-10)** | Dark `#2E2E36 → #151518 → #070709` (crimson mood `#361C21 → #141216 → #070709`) / Light `#FFFFFF → #F1F1ED → #DCDCD5` (60%) · Ink `#1F1F22`, `#FFFFFF`, WCAG grays `#5C5C62` / `#9A9AA0` / `#C8C8CC` (30%) · **Signal Red `#C8232C` / `#E53935` (≤10–14% clipped)** |
| **Poster Typography** | **Extreme `8:1–25:1` micro-macro contrast** · Edge-bleed cropped display type: `200–340pt` `Impact` / `Noto Sans SC Black` · Vertical CJK spines (`vertical=True`, `vert="eaVert"`) · Headlines: `38–68pt` `Noto Sans SC Black` · Airy contrast lines: `18–24pt` `Noto Sans SC Light` · Body: `13.5–15pt` `Noto Sans SC` (`1.58–1.66` line height) · Colophon/Meta: `9–10.5pt` `Consolas` |
| **Native Poster Geometry** | `add_shape(prst="blockArc"|"donut"|"pie"|"frame"|"rtTriangle"|"parallelogram", adj=..., rot_deg=...)`, `add_ellipse(..., rot_deg=...)`, `add_text(..., vertical=True, rot_deg=...)`, `add_gradient_rect(..., rot_deg=...)` |
| **Hard Bans** | No neon/cyber gradients · No card boxes wrapping cover/question/divider/closing headlines · **No bottom-right page numbers or slide footers (`02`, `02 / 12`)** · No web UI chrome/tabs/emojis · **No trailing periods (`。`, `.`, `，`, `；`) at the end of slide text blocks** · **Never mutate `adj` handles on a `!!` `blockArc`/`donut`/`frame` across Morph slides** · Ban `STXinwei`, `STZhongsong`, `SimSun`, `KaiTi`, `FangSong` |
| **Motion Grammar** | **75–85% Cinema Morph (6–18 `!!` actors/slide):** K1 Parallax Dolly (`1050–1450 ms`), K2 Rotational Deconstruction (`rot_deg` + explode), K3 Persistent Visual Protagonist Arc (3–5 slides), K4 Edge-Bleed Sweeps, K5 Live Column/Dot/Arc Growth · Crisp `push`/`split` only for dramatic resets |

## 5-Step Agent Workflow

1. **Plan narrative & strip AI-slop copy.**
   Read [references/copywriting-humanizer.md](./references/copywriting-humanizer.md). Keep only the 10% core thesis and 30% concrete proof on slides; put deeper evidence and citations in speaker notes (`slide.set_notes(...)`). Enforce anti-widow line breaks and **zero trailing periods**.

2. **Design a Poster-First Storyboard + Visual Protagonist (BEFORE coding).**
   Read [references/design-system.md](./references/design-system.md) and [references/poster-layouts.md](./references/poster-layouts.md):
   - Invent **1–2 topic-native Geometric Visual Protagonists** made of native shapes (e.g., concentric `blockArc` optical rings, an explodable multi-layer architectural stack, a reticle die mosaic, a Constructivist diagonal tension beam, or a vertical CJK exhibition spine).
   - Map each slide to a **distinct Poster Archetype (`P01`–`P10`)** so consecutive slides shift spatial gravity (center void → diagonal slash → edge-bleed crop → exploded blueprint → vertical spine → stark gallery pause) instead of repeating "top-left header + list".

3. **Choreograph Cinema-Grade Multi-Actor Morphs.**
   Read [references/motion-choreography.md](./references/motion-choreography.md). Plan **6–18 coordinated `!!` actors** per Morph using **K1–K5**:
   - Let your Geometric Visual Protagonist **physically scale, rotate (`rot_deg`), split open, and reassemble** across 3–5 slides.
   - Use differential travel speeds (slow background cropped type + medium midground protagonist + fast foreground sweeps) to create genuine **2.5D parallax depth** (`1050–1400 ms`).
   - Pair key Morph landings with staggered `add_fade_in(spid, dur_ms=360, delay_ms=160)` on secondary micro-labels when extra rhythm helps.

4. **Generate the `.pptx` with the zero-dependency OOXML engine (`scripts/ppt_engine.py`).**
   ```python
   import os, sys
   SKILL_DIR = "<path-to-this-skill-folder>"
   sys.path.insert(0, os.path.join(SKILL_DIR, "scripts"))
   from ppt_engine import (
       Deck, BG_DARK, BG_LIGHT, WHITE, INK_DARK, MUTED_DARK, MUTED_LIGHT,
       SUBTLE_LIGHT, RULE_DARK, RULE_LIGHT, RED, RED_BRIGHT,
       FONT_DISPLAY_EN, FONT_CONDENSED_EN, FONT_DISPLAY_CN,
       FONT_BODY_CN, FONT_LIGHT_CN, FONT_LIGHT_EN, FONT_MONO,
   )

   deck = Deck(title="Deck Title", author="delicious-ppt v3.0")
   s = deck.add_slide(bg_color=BG_DARK)
   s.set_ambient_bg(dark=True, angle_deg=135)
   s.set_morph(dur_ms=1150, option="byObject")
   # Native Swiss/Constructivist poster geometry:
   s.add_shape("blockArc", 6.2, -1.2, 8.8, 8.8, fill=RED, adj={"adj1": 0, "adj2": 5400000, "adj3": 16000}, rot_deg=25, name="!!arc_1")
   s.add_shape("donut", 7.4, 1.4, 4.6, 4.6, fill=WHITE, alpha=0.14, adj={"adj": 9000}, name="!!ring_1")
   s.add_text(11.6, 0.8, 1.1, 5.8, "纵排汉字海报脊", size_pt=38, color=WHITE, font_cn=FONT_DISPLAY_CN, bold=True, vertical=True, name="!!vspine")
   s.set_notes("Speaker notes here")
   deck.save("output.pptx")
   ```
   > **Note on `add_rich_text`:** Never put `\n` inside a single `run` string; use separate paragraph dicts.

5. **Validate and run the 5-check Poster & Motion QA audit.**
   ```bash
   python <skill-dir>/scripts/ppt_engine.py --validate <output.pptx>
   ```
   Must report **`Summary: 0 error(s), 0 warning(s)`**, plus run a bounding-box overlap & widow check on all foreground text boxes.

## Reference Library

- [references/poster-layouts.md](./references/poster-layouts.md) — **10 International Poster Composition Archetypes (`P01`–`P10`)** distilled from Swiss Style (Josef Müller-Brockmann), Constructivism, Edge-Bleed Cropping, Four-Corner Framing, and Vertical CJK Exhibition Posters.
- [references/motion-choreography.md](./references/motion-choreography.md) — **Cinema-Grade Kinetic Morph System (`K1`–`K5`)**: multi-plane parallax dollies, rotational blueprint deconstruction, persistent visual protagonist arcs, duration physics, and anti-cloning bans.
- [references/design-system.md](./references/design-system.md) — Chiaroscuro lighting, 60-30-10 tokens, WCAG contrast, `8:1–25:1` typography.
- [references/copywriting-humanizer.md](./references/copywriting-humanizer.md) — Density budgets, `humanizer-zh` + `@tutuMochi` anti-AI-slop rules, no-trailing-period standard.
- [scripts/ppt_engine.py](./scripts/ppt_engine.py) — Zero-dependency OOXML generator + validator with `add_shape`, `vertical=True`, and `rot_deg` on all primitives.
- [examples/minimal_demo_spec.py](./examples/minimal_demo_spec.py) & [examples/reference_deck_v25.py](./examples/reference_deck_v25.py) — Optional OOXML/Morph syntax cookbooks only (never clone slide sequences).

## Pre-Delivery 5-Check Poster & Motion Audit

- [ ] **Poster Tension Check (海报张力自检):** Does the deck deploy ≥4 distinct Poster Archetypes (`P01`–`P10`) with ≥40% iconic geometric visual protagonists and zero monotonous "top-left header + bullets" streaks?
- [ ] **Cinema Morph Check (电影级动效自检):** Are 75–85% of transitions Morph with **6–18 coordinated `!!` actors** (parallax speeds, `rot_deg` rotations, zooms, exploded anatomy, edge-bleed sweeps), with **frozen identical `adj` handles** on all `blockArc`/`donut`/`frame` Morphs (zero duplicate ghost shapes)?
- [ ] **Squint & Whitespace Check (眯眼与负空间):** `45–65%` stark negative space, 1 unmistakable protagonist within 2 seconds, zero enclosing card boxes behind headlines, **zero bottom-right page numbers (`02`, `02 / 12`)**.
- [ ] **Contrast & No-Widow Check (对比度与断行):** WCAG `≥4.5:1` body contrast, zero 1–2 char widow lines, **文本块末尾无句号**, zero banned fonts, zero foreground text overlaps.
- [ ] **Engine QA Check:** `ppt_engine.py --validate` reports **`0 error(s), 0 warning(s)`**.

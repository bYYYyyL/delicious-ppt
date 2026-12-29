---
name: delicious-ppt
description: >-
  Creates or redesigns minimalist industrial, Swiss-grid editorial/poster-style PowerPoint (.pptx)
  presentations with calm chiaroscuro monochrome lighting, surgical signal-red accents, rich
  semantically purposeful PowerPoint Morph (平滑移动) choreography, and natural non-AI-sounding
  copywriting. Use whenever the user asks to make, redesign, or polish a PPT/deck/slides in their
  personal style, industrial minimalist poster style, monochrome+red style, or with smooth Morph transitions.
---

# Delicious PPT (`delicious-ppt` · v2.5 Gold Standard)

A self-contained, zero-dependency personal presentation design system grounded in **information denoising (`设计 = 信息降噪`)**, borderless Swiss poster composition, and purposeful Morph choreography:

- **Borderless Poster First (无框海报基底)** — `45–60%` open canvas, Gestalt spacing (`组间距离 ≥ 2× 组内距离`), and extreme **`6:1–15:1` typographic scale & `Light`/`Black` weight contrast**. Never wrap Cover, Question, Chapter Divider, Chart, or Closing headlines in rectangular color boxes.
- **Chiaroscuro Monochrome Depth + ≤10% Signal Red** — High-relief directional native `<p:bg>` studio lighting (`135°`), smooth 4-stop Gaussian radial spotlights (`alpha 7–13%`), and selective floating proof cards with deeper diffused contact shadows (`blur 38–42pt`, `dist 14–15pt`).
- **Purposeful Multi-Actor Morph Choreography** — Every Morph obeys **"same thing, new focus"**: giant `265pt` `01 / 02 / 03 / 04` numerals strictly on chapter-transition posters (shrinking cleanly to top-left badges on the first content slide), timeline zooming, focal scaling, 12-actor live bar reorganization, and rare 50/50 split curtain unfolds. All non-`!!` shapes are automatically isolated per slide (`!!_s{slide}_{spid}`) so zero thin-line-to-block explosions or aimless shape jumps ever occur.
- **Humanized, Zero-AI-Smell Copy & No Trailing Periods** — Concrete facts, zero buzzwords/emojis, anti-widow (`孤行`) line breaks, and **zero trailing periods/closing punctuation at the end of slide text blocks**.

## Style Core (v2.5 Gold Standard)

| Dimension | Standard |
|---|---|
| **Canvas & Lighting** | 16:9 widescreen (`13.333 × 7.500 in`), `0px` sharp corners · Native `<p:bg>` `135°` studio wash + 4-stop Gaussian `add_spotlight` (`alpha 7–13%`, low halo) · Selective floating data cards with diffused shadows (`blur 38–42pt`, `dist 14–15pt`, light `alpha 15–17%`, dark `alpha 30–50%` + `0.75pt` `#444450` rim) |
| **Palette (60-30-10)** | Dark `#2E2E36 → #151518 → #070709` (crimson mood `#361C21 → #141216 → #070709`) / Light `#FFFFFF → #F1F1ED → #DCDCD5` (60%) · Ink `#1F1F22`, `#FFFFFF`, WCAG grays `#5C5C62` / `#9A9AA0` / `#C8C8CC` (30%) · **Signal Red `#C8232C` / `#E53935` (≤10%)** |
| **Scale & Weight** | **Extreme `6:1–15:1` contrast** · Chapter transition numerals: `265pt` `Impact` (chapter dividers ONLY) · Hero figures: `96–140pt` `Impact` · Headlines: `34–56pt` `Noto Sans SC Black` · Airy contrast lines: **`18–24pt` `Noto Sans SC Light`** · Body: `13.5–15pt` `Noto Sans SC` (`1.58–1.66` line height) · Meta/Page: `9–10.5pt` `Consolas` |
| **Hard Bans** | No neon/cyber gradients · No boxes behind cover/question/divider/chart/closing headlines · No persistent web UI chrome/tabs/grids/octagons · **No trailing periods (`。`, `.`, `，`, `；`) at the end of slide text blocks** · Ban `STXinwei`, `STZhongsong`, `SimSun`, `KaiTi`, `FangSong`, emojis |
| **Motion Architecture** | **Rich Semantic Morph (~65% of transitions, 3–12 coordinated `!!` actors):** opening dual-plate entry & parting, TOC `01` → `265pt` zoom, timeline rise & milestone spread, focal equation spotlight (`M → V → P×Y`), 12-actor collapse-to-recovery reorganization, live rising chart dots · **Crisp Directional Breaks:** `push` (`dir="l"` for new chapter dividers, `dir="u"` for TOC/peak), 1 rare `split` (`vert`) climax + full-bleed curtain unfold, calm `fade` closing |

## 5-Step Agent Workflow

1. **Plan narrative & humanize copy.**
   Read [references/copywriting-humanizer.md](./references/copywriting-humanizer.md). Keep only the 10% core thesis and 30% concrete proof on slides; place deep detail and full citations in speaker notes (`slide.set_notes(...)`). Enforce anti-widow line breaks and **zero trailing periods**.

2. **Map borderless poster layouts & polarity rhythm.**
   Read [references/design-system.md](./references/design-system.md) and [references/poster-layouts.md](./references/poster-layouts.md). Alternate dark chiaroscuro slides (covers, tension, chapter dividers, formulas, charts, closing) with warm gallery-paper light slides (TOC, data proof, timelines, comparisons).

3. **Choreograph purposeful `!!` Morph transitions.**
   Read [references/motion-choreography.md](./references/motion-choreography.md) and inspect [examples/reference_deck_v25.py](./examples/reference_deck_v25.py) for proven coordinates, timings, and multi-actor `!!` patterns. Use giant `265pt` `01/02/03/04` numerals strictly on chapter-transition slides (never repeating on every content slide).

4. **Generate the `.pptx` with the zero-dependency OOXML engine.**
   Import `scripts/ppt_engine.py` relative to this skill's folder (requires only Python 3 stdlib; clones the Microsoft-PowerPoint-certified skeleton [resources/base_template.pptx](./resources/base_template.pptx) so PowerPoint opens with zero repair dialogs):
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

   deck = Deck(title="Deck Title", author="delicious-ppt")
   s = deck.add_slide(bg_color=BG_DARK)
   s.set_ambient_bg(dark=True, angle_deg=135)              # native <p:bg> low-halo wash
   s.add_spotlight(3.6, 3.0, 5.2, color=WHITE, alpha=0.09, name="!!spot")
   s.set_morph(dur_ms=850, option="byObject")              # or s.set_transition("push", 700, "l")
   s.add_gradient_rect(x, y, w, h, stops, angle_deg=140, line_color="E4E4DE", line_pt=0.75, shadow=(40, 15, 0.16))
   s.add_text(x, y, w, h, "标题", size_pt=50, color=WHITE, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True)
   s.set_notes("Speaker notes here")
   deck.save("output.pptx")
   ```
   > **Note on `add_rich_text`:** Never put `\n` inside a single `run` string; use separate paragraph dicts in the `paragraphs` list so PowerPoint renders clean line breaks.

5. **Validate and run the pre-delivery 4-check audit.**
   ```bash
   python <skill-dir>/scripts/ppt_engine.py --validate <output.pptx>
   ```
   Must report **`Summary: 0 error(s), 0 warning(s)`** (checks XML validity, broken rels, `rPr`/`spPr` element ordering, banned fonts, Morph `!!` pairing, thin-line explosions, trailing periods, text density, red area cap, and `notesStyle`). Also verify zero foreground text bounding-box overlaps.

## Reference Library (All Self-Contained)

- [references/design-system.md](./references/design-system.md) — High-relief monochrome studio lighting, 60-30-10 tokens, WCAG contrast, `6:1–15:1` typography, subtraction rules.
- [references/poster-layouts.md](./references/poster-layouts.md) — Borderless editorial poster archetypes, chapter-transition giant-numeral posters, and rare climax splits.
- [references/motion-choreography.md](./references/motion-choreography.md) — Same-Thing-New-Focus Morph patterns, multi-actor recipes, low-halo rules, and forbidden anti-patterns.
- [references/copywriting-humanizer.md](./references/copywriting-humanizer.md) — Density budgets, `humanizer-zh` + `@tutuMochi` anti-AI-slop rules, no-trailing-period rule, 4-check audit.
- [scripts/ppt_engine.py](./scripts/ppt_engine.py) — Zero-dependency Python 3 OOXML `.pptx` generator + validator (uses [resources/base_template.pptx](./resources/base_template.pptx)).
- [examples/minimal_demo_spec.py](./examples/minimal_demo_spec.py) — Compact 5-slide v2.5+ starter template & smoke test.
- [examples/reference_deck_v25.py](./examples/reference_deck_v25.py) — Complete 22-slide v2.5 gold-standard reference implementation (all coordinates, timings, and 3–12 actor Morph choreography).

## Pre-Delivery 4-Check Anti-AI Audit (`@tutuMochi` + Technical QA)

- [ ] **Squint Test (眯眼测试):** Zoomed out, does each slide reveal **1 unmistakable focal point** within 3 seconds?
- [ ] **Subtraction & Proximity Test (留白与亲密性):** `45–60%` open space, inter-group gap `≥ 2×` intra-group gap, borderless headlines (no unnecessary boxes behind cover/question/divider/chart/closing text).
- [ ] **Contrast & No-Widow Test (对比度与断行):** WCAG `≥ 4.5:1` body contrast, CN line-height `1.58–1.66`, zero 1–2 char widow lines, **文本块末尾无句号（大标题严禁加句号）**, zero banned fonts.
- [ ] **Silent Motion Test (静音动效测试):** Every Morph obeys "same thing, new focus" (giant `01/02/03/04` numerals strictly on chapter-transition slides shrinking cleanly to top-left badge; rich 3–12 actor semantic continuity; automatic `!!_s{n}_{id}` isolation; low-halo native `<p:bg>` + 4-stop Gaussian spotlights); `ppt_engine.py --validate` reports `0 error(s), 0 warning(s)`.

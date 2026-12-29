# Poster Layouts — v2 (Borderless Editorial Archetypes)

Philosophy: **every slide stands alone as a calm, legible editorial poster — built with scale contrast, alignment, and whitespace rather than boxes, borders, or web-UI chrome.**

> **Anti-Clone Rule:** Do NOT put persistent web navigation bars, 6-tab era strips, dashboard widget boxes, or heavy footer rules on every slide. Use a quiet page number (`04`, `9.5pt` muted `Consolas` at bottom-right) only when helpful.

---

## Visual Pacing & Depth Rules

- **One protagonist per slide.** Every page must pass the 3-second Squint Test: 1 dominant focal point, 1 clear reading path.
- **3-layer studio Z-depth (without boxing headlines).** Build depth with high-relief native `<p:bg>` directional washes (`set_ambient_bg(..., angle_deg=135)`), smooth 4-stop Gaussian focal spotlights (`add_spotlight`, `alpha 7–13%`), rare `5–7%` alpha ghost numerals (`44` on Cover, `04` on TOC), and selective floating proof/data planes with deeper diffused contact shadows (`blur 38–42pt`, `dist 14–15pt`, light `alpha 15–17%`, dark `alpha 30–50%` + `0.75pt` rim). Never wrap Cover, Core Question, Chapter Divider, Chart, or Closing headlines in giant background boxes.
- **Dramatic scale & weight variety.** Vary hero sizes (`92–142pt`) and pair airy `Noto Sans SC Light` (`20–26pt`) directly against heavy `Noto Sans SC Black` (`40–60pt`) — never lock every slide into monotonous `30pt / 16pt` uniformity.
- **Polarity breathing.** Alternate matte dark (`#161618` wash) for tension/theses/mechanisms/pauses with warm daylight paper (`#F4F4F2` wash) for structure/evidence/timelines.
- **Rarity rule for split wipes.** Full 50/50 dark-light splits and panel expansions are **Tier 2 Climax Archetypes** — use them **at most 1–2 times** in a 20-slide deck so they stay impactful.

---

## Tier 1 — Everyday Editorial Archetypes (85%+ of Deck)

### 1. Pure Typographic Cover (`DARK` or `LIGHT`)
- Only subtle corner L-brackets (`0.52 in` inset) — no background grid, no side widget box.
- Asymmetric left monumental headline (`46–72pt` `Impact` + `Noto Sans SC Black`), short crimson period bar (`0.85 × 0.05 in`), and 1 crisp subtitle line. `≥60%` open canvas.

### 2. Open Two-Column Typographic Contrast (`DARK` or `LIGHT`)
- Pure open canvas (no split background panels!). Two monumental anchors side by side (e.g., `1980` white vs `2008` crimson, `72–84pt` `Impact`) with 1 key metric and 2 crisp lines underneath each. Separated purely by generous center gutter (`≥1.2 in`).

### 3. Editorial Index / TOC (`LIGHT`)
- Left monumental `目录` (`56pt`) + quiet `CONTENTS` + optional `04` ghost numeral (`5.5%` alpha) directly on open warm paper (no dark sidebar box).
- Right floating museum-white TOC sheet with 3–5 horizontal rows separated by whisper `0.012 in` hairlines: `01` index (`30pt`) + crisp title + 1 concrete factual clue. Zero arrows, zero pill badges.

### 3B. Chapter Transition Poster (`01 / 02 / 03 / 04` · `DARK`)
- Used **strictly** on the single divider slide entering each major chapter — **never** repeated as a giant background numeral on every content slide.
- Pure borderless dark studio canvas (`set_ambient_bg(dark=True, angle_deg=135)`) + soft 4-stop Gaussian spotlight.
- Right side: colossal **`265pt` `Impact` chapter numeral** (`01`, `02`, `03`, `04`, right-aligned, `x=7.30, w=5.40`).
- Left side (`x=0.95, w≤6.15`, clean `≥0.20 in` gutter from right numeral): quiet mono `CHAPTER 0X` kicker + crisp `40–50pt` chapter headline + short crimson rule + 1–2 lines of airy `Light` preview (or iconic punchline).
- Entry/exit: Chapter `01` zooms directly from TOC Row `01` via Morph; Chapters `02–04` enter cleanly via `push (dir="l", 700ms)`. On the next slide, the `265pt` numeral shrinks smoothly via Morph into a small `14–24pt` top-left crimson badge.

### 4. Anchor-Carryover Breakdown (`LIGHT` or `DARK`)
- Morph the chapter number & title from the TOC row smoothly into the top-left header.
- Asymmetric body: left oversized stat/figure (`52–72pt` `Impact`) + quiet context; right 2–3 **borderless** Gestalt-grouped insights separated by wide vertical gaps (`≥0.60 in`), never card borders.

### 5. Horizontal Timeline Unfold (`LIGHT` or `DARK`)
- Single ultra-thin horizontal baseline (`0.018 in`) with one crisp crimson dot gliding to the active milestone.
- 2–4 open chronological columns directly below the axis — zero enclosing frames.

### 6. Focal Mechanism / Formula Spotlight (`DARK` or `LIGHT`)
- Large open display formula or process across the upper canvas (e.g., `M × V = P × Y`, `72–84pt` `Impact`).
- Active term lights up in `#C8232C` while inactive terms dim; a precision crimson cursor underline (`1.25 × 0.06 in`) **translates smoothly** under the active term across consecutive slides.
- Concise 2-line explanation aligned directly underneath.

### 7. Borderless Hero KPI Poster (`LIGHT` or `DARK`)
- Left monumental figure (`84–100pt` `Impact`, e.g., `79.6B%` or `-43%`) + plain label + quiet source citation.
- Right 2–3 bare typographic supporting facts separated by whitespace — **no KPI box border**.

### 8. Open 3-Column Comparison / Takeaways (`LIGHT` or `DARK`)
- Bold top-left assertion headline; 3 open columns separated by generous horizontal space (`0.85 in` gutters, **no vertical dividing walls**).
- Optional slim `0.10 in` horizontal gauge bar (left-aligned, no heavy track box) when quantifying relative collapse vs recovery.

### 9. Breathing Pause / Thesis Poster (`DARK`)
- `≥65%` open matte `#161618` space. **No inner rectangle frame.**
- One sharp 2-line thesis or question (`32–38pt` white, one key phrase optionally in `#E53935` crimson) + short crimson period bar (`0.90 × 0.05 in`).

### 10. Floating Trajectory Chart (`DARK` or `LIGHT`)
- Plotted directly on the open canvas (**no enclosing chart box border**).
- 1–2 whisper horizontal reference lines + crisp segments connecting 4–6 annotated milestone nodes with alternating above/below labels that never collide.

---

## Tier 2 — Rare Climax Archetypes (Max 1–2 per 20-Slide Deck)

### 11. 50/50 Dark-Light Split Contrast (`DUAL`)
- Reserve strictly for the single biggest conceptual contrast in the presentation (e.g., `2008 ZWD` vs `2024 ZiG`). Clean flat `#161618` left / `#F4F4F2` right, zero extra icons or widgets.

### 12. Split-to-Full Focus Reveal (`LIGHT` or `DARK`)
- Paired immediately after Archetype 11: slide the relevant half cleanly across the canvas to reveal the decisive outcome (e.g., `-43%` reality check). Never repeat this wipe pattern every few slides.

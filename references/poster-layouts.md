# Poster Layouts — v2.6 (Selectable Borderless Editorial Families)

Philosophy: **every slide stands alone as a calm, legible editorial poster — built with scale contrast, alignment, and whitespace rather than boxes, borders, or web-UI chrome.**

> **Anti-Template-Cloning Rule:** Do NOT default to the same cover, TOC, chapter divider, or chart sequence on every deck. Choose layouts from the families below based on the **topic's genre and data shape** (e.g., academic monograph vs technical product brief vs historical narrative).
> **Anti-Clone UI Rule:** Never put persistent web navigation bars, tab strips, dashboard widget frames, or heavy footer rules on slides. Use a quiet bottom-right mono page number (`04` or `04 / 16`, `9–9.5pt` `Consolas`) only.

---

## Visual Pacing & Depth Rules

- **One protagonist per slide.** Every page must pass the 3-second Squint Test: 1 dominant focal point, 1 clear reading path.
- **3-layer studio Z-depth (without boxing headlines).** Use native `<p:bg>` directional washes (`set_ambient_bg(..., angle_deg=135)`), smooth 4-stop Gaussian focal spotlights (`add_spotlight`, `alpha 7–13%`), occasional `5–7%` alpha ghost numerals, and selective floating proof/data planes with soft diffused contact shadows (`blur 38–42pt`, `dist 14–15pt`). Never wrap Cover, Core Question, Chapter Divider, Chart, or Closing headlines in giant background boxes.
- **Dramatic scale & weight variety.** Pair airy `Noto Sans SC Light` (`18–24pt`) directly against heavy `Noto Sans SC Black` (`34–64pt`) and monumental `Impact` numerals (`92–140pt`).
- **Polarity breathing.** Alternate dark chiaroscuro slides with warm daylight gallery-paper slides — and vary whether the deck **opens dark or light** to fit the topic!
- **Rarity rule for split wipes.** Full dark-light splits (50/50 or 38/62) are **Tier 2 Climax Archetypes** — use at most **1** per deck so they stay memorable.

---

## Family A — Cover & Closing Bookends (Pick 1 Pair per Deck)

### A1. Light Monograph Cover + Left Obsidian Spine (`LIGHT`)
- Best for: academic studies, research reports, policy briefs, essays.
- Narrow dark spine (`x=0, w=1.05–1.15 in`, full height) carrying a quiet monogram/date; warm daylight paper on the right with bottom-left monumental Chinese headline (`60–72pt`), short crimson bar, and an optional bare right-hand typographic data column separated by a single `0.012 in` hairline.
- **Bookend Closing:** Mirror the exact same left obsidian spine on warm daylight paper with `≥65%` open whitespace and the final thesis.

### A2. Dark Pure Typographic Cover (`DARK`)
- Best for: dramatic narratives, keynotes, flagship product launches.
- Matte obsidian wash + subtle corner L-brackets (`0.52 in` inset), optional ghost numeral (`5–7%` alpha), asymmetric left monumental headline (`50–120pt`), crimson bar, and 1 crisp `Light` subtitle.
- **Bookend Closing:** Borderless dark breathing poster with corner L-brackets, `Light` setup line + `Black` white/crimson thesis.

### A3. Top-Rule Asymmetric Editorial Cover (`LIGHT` or `DARK`)
- Best for: technical architecture reviews, engineering briefs.
- Full-width top metadata bar + `0.012 in` whisper rule; upper-left oversized headline paired with a compact sculpted dark proof monolith on the lower-right holding 2–3 key release anchors.

---

## Family B — Opening Tension / Framing (Pick 1 or Skip Directly to TOC)

### B1. Horizontal Stacked Paradox Bands (`DARK` or `LIGHT`)
- Full-width upper band (macro trend / baseline) separated by a single horizontal hairline (`y≈4.0 in`) from a crimson-lit lower band (hidden reality / tension). Great for contrasting two conflicting truths without card boxes.

### B2. Twin Tonal Contrast Plates (`DARK`)
- Two sculpted dark/crimson comparison slabs side-by-side (`w≈5.55 in` each) anchoring two pivotal eras or models (`1980` vs `2008`, `Before` vs `After`), separated by generous center air.

### B3. Borderless Core Question / Thesis Poster (`DARK`)
- `≥65%` open space, zero boxes: 1 airy `Light` setup line (`22–24pt`) + 1 razor-sharp `Black` question or assertion (`44–50pt`) + short crimson bar.

---

## Family C — Index / TOC Families (Pick 1)

### C1. Open 4-Column Horizontal Index (`LIGHT`)
- Full-width warm paper divided into 3–4 tall open columns by whisper `0.012 in` vertical hairlines — zero cards! Each column holds a large numeral (`60–66pt`), bold chapter title, mono subtitle, and 2–3 crisp clue lines.

### C2. Open Paper + Floating Museum-White Sheet (`LIGHT`)
- Left open canvas (`目录` `56pt` + optional `04` ghost numeral); right floating white proof sheet with 3–5 horizontal rows separated by whisper hairlines.

### C3. Obsidian Left Spine + Clean Paper Rows (`LIGHT`)
- Left dark spine (`w≈3.9–4.2 in`) holding `CONTENTS` / `目录` + deck framing; right open paper holding 3–5 numbered horizontal rows.

---

## Family D — Chapter Transition Dividers (Pick 1 Gravity per Deck, or Vary Cleanly)

Use chapter numerals **strictly** on chapter-divider slides — shrink them to small `14–24pt` top-left badges on content slides (never repeat giant background chapter numbers on every page).

### D1. Bottom-Left Numeral + Upper-Right Headline (`DARK`)
- Monumental `200–240pt` chapter numeral anchored bottom-left; chapter title, crimson rule, and airy 2-line preview anchored upper-right for dynamic diagonal tension.

### D2. Right-Aligned Monumental Numeral (`DARK`)
- Left side (`x=0.95, w≤6.15`): mono kicker + bold chapter headline + crimson rule + preview; right side (`x=7.30`): colossal `240–265pt` `Impact` numeral.

### D3. Centered Breathing Typographic Break (`DARK`)
- No giant numeral at all — centered mono `CHAPTER 0X`, airy `Light` contrast setup, bold `46–50pt` centered punchline, and short centered crimson bar. Ideal for conceptual turns.

### D4. Top-Left Numeral + Bottom-Anchored Wide Punchline (`DARK`)
- `180–200pt` numeral at top-left, single horizontal divider across mid-canvas, wide bottom-anchored assertion spanning full width.

---

## Family E — Data Visualization & Editorial Breakdowns (Match to Data Shape!)

### E1. Vertical Rising Column Chart (`DARK` or `LIGHT`)
- Best for: age ladders, cohort distributions, discrete period counts (4–7 groups).
- Clean horizontal baseline + optional horizontal benchmark reference line; sharp `0px` vertical bars switching from slate-white/charcoal to signal red once crossing the critical threshold.

### E2. Proportional Horizontal Bar-Ladder (`LIGHT` or `DARK`)
- Best for: chronological decline/growth or ranked benchmarks (3–6 items).
- Left mono labels + proportional `0px` horizontal bars + bold right value + concise single-line annotation underneath. Zero enclosing chart frame.

### E3. Paired Comparison Bars (`LIGHT` or `DARK`)
- Best for: urban vs rural, baseline vs new model, before vs after across 2–4 cohorts.
- Tightly grouped dual bars per cohort (muted gray vs ink/crimson) + direct multiplier callout (`1.95×`, `-41%`) + aligned takeaway row below.

### E4. Borderless Swiss Matrix Table (`LIGHT`)
- Best for: literature reviews, scholar/model comparisons, spec matrices (3 columns × 3–5 rows).
- Horizontal `0.012 in` hairlines only — **zero vertical cell walls, zero background zebra fills**. Active column marked with a crisp top crimson bar.

### E5. Floating Trajectory Polyline Chart (`DARK` or `LIGHT`)
- Best for: multi-decade turning points and non-linear historical cycles (4–6 milestones).
- Plotted directly on open canvas with 1–2 horizontal reference hairlines, crisp angled segments, and alternating above/below labels verified for zero overlap.

### E6. Asymmetric Left-KPI + Right Horizontal Ledger (`LIGHT` or `DARK`)
- Best for: pairing 1 monumental figure (`-75%`, `24H`, `$4.40`) with 3 concrete explanatory mechanisms.
- Left bare oversized figure (`96–134pt` `Impact`) + short label; right 3 open horizontal ledger rows separated by `0.012 in` hairlines.

### E7. Open 2×2 Swiss Crosshair Blueprint (`LIGHT` or `DARK`)
- Best for: 4-pillar architectures, public-health/policy frameworks, capability quadrants.
- 1 vertical hairline + 1 horizontal hairline dividing the canvas into 4 spacious borderless quadrants — zero card boxes.

### E8. Focal Term / Process Spotlight (`DARK`)
- Best for: 3-step mechanisms, equations (`M × V = P × Y`), or pipelines (`AUDIO · VIDEO · REASON`).
- Giant display terms across upper canvas; active term scales up in crimson with a soft Gaussian spotlight + cursor bar while inactive terms dim.

### E9. Dual-Voice Editorial Spread (`DARK` or `LIGHT`)
- Best for: pairing two complementary perspectives, concepts, or case studies (e.g., cultural ethics vs field sociology; pros vs boundaries).
- Left bare typographic voice + right sculpted tonal reading slab (asymmetric weight contrast, generous center gutter).

---

## Family F — Tier 2 Rare Climax Archetypes (Max 1 per Deck)

### F1. Asymmetric 38/62 Split (`DUAL`)
- Narrow dark spine (`w≈4.6–4.8 in`) summarizing the past/baseline vs broad warm-paper canvas (`w≈8.5 in`) unfolding 3 horizontal causal chains or modern outcomes.

### F2. 50/50 Dark-Light Split + Curtain Unfold (`DUAL` → `LIGHT` / `DARK`)
- Classic high-contrast binary clash (`2008` dark vs `2024` light), immediately followed by sweeping one half off-canvas to unfold the decisive outcome full-bleed.

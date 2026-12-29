# Motion Choreography — v2.6 (Modular Atomic Morph Menu)

Core doctrine from the user & `@tutuMochi`: **Motion is meaning — not decoration.**
Every transition must answer **what to look at next** and **what changed since the previous slide**. If a transition draws attention to a shape morphing instead of the content shift, strip it back.

---

## 1. Motion Budget & Selection Strategy

| Role | Target Share | Purpose |
|---|---|---|
| **Semantic Morph (`p159:morph`)** | **~55–75% of transitions** | Pick **3–5 distinct atomic techniques** from Section 3 that match the deck's actual data & story structure. |
| **Directional Clean Breaks** | **Chapter shifts & resets** | `push` (`dir="l"` or `"u"`, `680–720 ms`) for new chapters/sections; calm `fade` (`580–680 ms`) for mental resets and closing. |
| **Tier 2 Rare Climax** | **At most 1 per deck** | One vertical `split` (`700 ms`) + optional curtain unfold Morph (`850 ms`) at the single biggest conceptual clash. |

---

## 2. Strictly Forbidden Motion Patterns

1. **Thin-line-to-background explosions (严禁细线变巨块/铺满背景):**
   Never morph a hairline, bar, or accent rule (`w ≤ 0.15 in` or `h ≤ 0.15 in`) into a thick block or full-screen background (`w ≥ 3.0 in` AND `h ≥ 3.0 in`), or vice versa.
2. **Aimless shape/line wandering (严禁无语义乱移):**
   Never reuse a `!!` cursor line or container box across unrelated slides just to force movement. `ppt_engine.py` automatically isolates every non-`!!` shape via `!!_s{slide}_{spid}` so PowerPoint **only** morphs shapes with explicit shared semantic `!!` names.
3. **Template-script cloning (严禁整套搬运示例剧本):**
   Never replay all 6 signature acts from `examples/reference_deck_v25.py` (dual-plate opening → TOC zoom → timeline zoom → 3-letter formula → 12-actor meter → 6-dot line → 50/50 split) as a fixed template. Choose only the atomic moves that genuinely clarify the current topic.
4. **Gimmick animations:** Zero Fly-In, Bounce, Spin, Swivel, Zoom, Typewriter, Dissolve, or click-per-bullet bloat.

---

## 3. Modular Atomic Morph Menu (Pick 3–5 per Deck)

### M1 — Spine-to-Canvas Expansion (书脊铺展成暗底)
- **Use for:** Light Monograph Cover → Dark Paradox/Tension Slide (or reversing back).
- **Mechanics:** A substantial vertical obsidian spine (`!!spine`, `w ≈ 1.05–1.15 in`, `h = 7.50 in` — wide enough to avoid thin-line explosion!) expands smoothly across the canvas to `w = 13.333 in` (`850 ms`), while the cover title (`!!deck_title`) shrinks cleanly to top-left and a focal stat (`!!stat_85`) magnifies into the spotlight.

### M2 — Chapter Numeral Zoom & Badge Shrink (章节数字缩放承接)
- **Use for:** TOC → Chapter Divider → First Content Slide.
- **Mechanics:** Magnify `!!ch1_num` from TOC (`30–66pt`) to a monumental divider numeral (`196–265pt`), then shrink it on the next slide into a crisp `16–24pt` top-left badge. Works cleanly with **any** divider gravity (bottom-left, top-left, or right-aligned).

### M3 — Vertical Column Live Rise (等比柱体自基线升起)
- **Use for:** Chapter Divider → Vertical Column Bar Chart (age gradients, cohort ladders, quarterly metrics).
- **Mechanics:** Stage 4–7 rectangular column stubs (`w ≥ 0.85 in, h ≈ 0.22 in`) just below the bottom canvas edge (`y = 7.65 in`) on the divider slide with names `!!col_1`..`!!col_n`. On the chart slide, extend each column upward from the baseline to its exact proportional height (`840–860 ms`).

### M4 — Trajectory Dot Live Plot (折线节点跃升绘线)
- **Use for:** Preceding breakdown slide → Floating Trajectory Polyline Chart.
- **Mechanics:** Stage 4–6 small circular nodes (`!!dot_1`..`!!dot_n`) off-bottom at their exact target X coordinates; on the chart slide, each dot rises vertically to its exact curve Y coordinate (`860 ms`).

### M5 — Focal Scale & Spotlight Cursor Glide (无框聚光与游标滑移)
- **Use for:** Consecutive 2–3 step process/equation/pillar breakdowns (`M → V → P×Y`, `AUDIO → VIDEO → REASON`).
- **Mechanics:** Keep terms in fixed optical centers; scale active term (`60pt ↔ 124–136pt`) while gliding a 4-stop Gaussian crimson spotlight (`!!eq_glow`, `alpha 10–13%`) and fixed-height crimson cursor (`!!cursor`, `0.055–0.06 in` tall) horizontally underneath (`700–740 ms`).

### M6 — Multi-Actor Bar Reorganization (多要素条形重组)
- **Use for:** Direct before-and-after transformations (e.g., 3-column gaps/collapse → right-hand recovery/intervention gauges).
- **Mechanics:** Match 3 numerals (`!!iv1_num`..), 3 labels (`!!iv1_lbl`..), 3 tracks (`!!iv1_trk`..), and 3 fixed-height fill bars (`!!iv1_fill`..) so all 12 actors pan smoothly into a vertical gauge stack while bars elongate and shift crimson → charcoal (`850–880 ms`).

### M7 — Timeline Track & Milestone Zoom (时间轴升顶与节点展开)
- **Use for:** Baseline slide → Chronological milestone breakdown.
- **Mechanics:** Lift `!!tl_line` (`0.018 in`) from bottom margin to upper axis while clustered ticks (`!!tl_t1`, `!!tl_t2`, `!!tl_dot`) spread horizontally across 3–4 columns (`820–840 ms`).

### M8 — Value Anchor Carryover & Split Curtain Unfold (核心数值承接 / 幕布展开)
- **Use for:** Chart → Paired Comparison (e.g., `!!val_3858` glides from vertical bar peak directly onto horizontal comparison bar), or Rare Split (50/50 or 38/62) → Full-Bleed Reveal (`!!split_l` retracts off-left while `!!split_r` unfolds across `13.333 in`).

---

## 4. Low-Halo Lighting & Duration Calibration

- **Low-Halo Lighting:** Always render directional background washes inside native `<p:bg>` (`set_ambient_bg(..., angle_deg=135)`), and keep `add_spotlight` at 4-stop Gaussian falloff (`alpha 7–13%`).
- **Durations:**
  - Micro cursor / spotlight shift: `680–740 ms`
  - Standard translation / rise / unfold: `800–860 ms`
  - Multi-actor (8–12 object) reorganization: `850–880 ms`
  - Directional chapter break (`push` `l`/`u`): `680–720 ms`
  - Calm reset / closing (`fade`): `580–680 ms`
  - Optional in-slide entrance: single `Fade` (`presetID="10"`, `380–480 ms`, `withEffect`) on cover/closing display headline only.

All Morph transitions MUST use `Slide.set_morph()` in `scripts/ppt_engine.py`, which wraps `<p159:morph option="byObject"/>` inside `<mc:AlternateContent>` with `<p:fade/>` fallback.

---

## 5. The Silent Motion Test (静音动效测试)

Watch two consecutive slides transition **without reading the presenter notes**:
- Can your eye instantly track *which element moved* and *what the next slide wants you to read first*?
- Does the motion feel calm, physical, and bespoke to this slide's content — not a recycled trick?
If a transition feels loud, bouncy, or forced, replace it with a clean `push` or `fade`.

# Motion Choreography — v2 (Purposeful Translation & Unfolding)

Core doctrine from the user & `@tutuMochi`: **Motion is meaning — not decoration.**
Every transition must answer **what to look at next** and **what changed since the previous slide**. If a transition draws attention to a shape morphing instead of the content shift, strip it back.

---

## 1. Motion Budget & Hierarchy

| Tier | Share of Deck | Techniques | Purpose |
|---|---|---|---|
| **Tier 1 — Primary** | **~80% of Morph slides** | Translation (平移), Headline-up / Content Unfold (上移展开), Focal Scale & Dim Shift (主角放大/配角退隐), Precision Cursor Glide (游标滑移), Slim Gauge Elongation | Calm, crisp spatial guidance pointing directly to the next slide's takeaway. |
| **Tier 2 — Rare Accent** | **≤1–2 per 20-slide deck** | 50/50 Polarity Split (`split`) & Single Panel Unfold (`morph` panel width) | Reserved solely for a major narrative climax so it stays surprising, never repetitive. |
| **Non-Morph Clean Breaks** | Chapter shifts | `fade` (`550–700ms`) or subtle vertical `push` (`700–750ms`, `dir="u"`) | Give the audience a clean mental reset between unrelated sections. |

---

## 2. Strictly Forbidden Motion Patterns

1. **Thin-line-to-background explosions (严禁细线变巨块/铺满背景):**
   Never morph a hairline, bar, or accent rule (`w ≤ 0.15 in` or `h ≤ 0.15 in`) into a thick block or full-screen background (`w ≥ 3.0 in` AND `h ≥ 3.0 in`), or vice versa.
2. **Aimless shape/line wandering (严禁无语义乱移):**
   Never reuse a `!!` cursor line or container box across unrelated slides just to force movement (e.g., turning an exchange-rate card into a printing press box, or jumping a red underline randomly from slide to slide). `ppt_engine.py` automatically isolates every non-`!!` shape via `!!_s{slide}_{spid}` so PowerPoint **only** morphs shapes with explicit shared semantic `!!` names.
3. **Gimmick animations:** Zero Fly-In, Bounce, Spin, Swivel, Zoom, Typewriter, Dissolve, or click-per-bullet bloat.

---

## 3. Tier 1 Primary Morph Patterns (Same-Thing, New-Focus Law)

### Pattern A — Chapter-Transition Giant Numerals (`01 / 02 / 03 / 04` 仅用于章节切换页)
- **TOC → Chapter 01:** Magnify `!!ch_01` (`01`) directly from its `30pt` TOC row into a colossal **`260pt` architectural chapter numeral** on the borderless Chapter 01 divider (`850ms`), while scaling `!!ch_01_t` into the section headline.
- **Chapter Divider → First Content Slide:** On the slide immediately following a chapter divider (`01` / `02` / `03`), smoothly shrink the colossal `260pt` chapter number into a crisp small top-left section badge (`14–24pt` crimson) — **do NOT leave giant background chapter numbers repeating across every content slide.**
- **Chapter Breaks (`02`, `03`, `04`):** Enter each new chapter divider cleanly with a directional `push` (`dir="l"`, `700ms`) revealing the next colossal `260pt` chapter numeral (`02` / `03` / `04`), keeping content slides uncluttered.

### Pattern B — Large-Area Focus Magnification (大面积平移 = 放大视觉重点)
- Reserve large-area pans strictly to zoom the audience's eye onto the visual centerpiece:
  - **Curtain Unfold:** On a rare 50/50 vertical `split` (`2008` dark vs `2024` light), sweep the outgoing dark half off-left while unfolding the light panel across the entire 16:9 canvas to spotlight `-43%`.
  - **Focal Spotlight & Scale Shift:** On equation/step breakdowns (`M → V → P × Y`), glide a soft 4-stop Gaussian crimson spotlight (`!!eq_glow`) + precision crimson underline (`!!eq_cursor`) directly across `M → V → P × Y` while scaling the active letter (`62pt → 136pt`) around exact optical centers — borderless, zero boxes.

### Pattern C — Focal Scale & Reference Tag (主角放大 / 退为参照标签)
- When transitioning from a dramatic stat (`!!peak_num` = `79.6B%` at `138pt` crimson) or year (`!!idx_2024` = `2024`) to its consequences, shrink it cleanly into a quiet corner tag (`18–19pt` muted) while the breakdown appears.

### Pattern D — Timeline Track & Dot Glide (时间轴平移)
- Keep `!!tl_line` (`0.018 in` thin track) sliding vertically from footer margin to upper axis while `!!tl_dot` (small crimson circle) glides smoothly rightward from `1980` → `2000`.

### Pattern E — Slim Gauge Elongation (纤细标尺左起延展)
- For direct before-and-after comparisons (e.g., 2008 collapsed monetary functions → 2009 dollarization recovery), keep 3 slim `0.12 in` bars (`!!fn1_fill`..`!!fn3_fill`) with fixed height and smoothly pan + elongate their width (`850ms`) while shifting crimson → charcoal.

### Low-Halo Lighting Discipline
- Put all base directional studio washes inside native `<p:bg>` (`set_ambient_bg(..., angle_deg=135)`), and use smooth 4-stop Gaussian falloff on `add_spotlight` (`alpha 7–13%`) so light fades cleanly before shape edges without boxing headlines.

---

## 4. Duration Calibration & Native OOXML

- **Micro focus / cursor glide:** `650–750 ms` (`p159:morph option="byObject"`)
- **Standard translation / unfold / gauge:** `750–850 ms` (`p159:morph option="byObject"`)
- **Rare climax split/unfold:** `700–850 ms` (`split` / `morph`)
- **Chapter break:** `fade` `550–700 ms` or vertical `push` `700–750 ms`
- **In-slide entrance:** Optional single `Fade` (`presetID="10"`, `380–480 ms`, `withEffect`) on cover headline only. No click-per-bullet chains.

All Morph transitions MUST use `Slide.set_morph()` in `scripts/ppt_engine.py`, which wraps `<p159:morph option="byObject"/>` inside `<mc:AlternateContent>` with `<p:fade/>` fallback.

---

## 5. The Silent Motion Test (静音动效测试)

Watch two consecutive slides transition **without reading the presenter notes**:
- Can your eye instantly track *which element moved* and *what the next slide wants you to read first*?
- Does the motion feel calm, physical, and decisive — like sliding a print sheet into focus on a drafting table?
If a transition feels loud, bouncy, or gimmicky, simplify it to a clean translation or plain `fade`.

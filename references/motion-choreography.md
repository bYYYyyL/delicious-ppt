# Motion Choreography — v3.0 (Cinema-Grade Kinetic Morph System)

Core shift from v2 to v3: **Stop making timid 2-label Morph nudges. Direct Keynote/cinema-grade spatial choreography using native PowerPoint Morph.**

When a viewer watches your slides advance, the deck should feel like a **single continuous physical exhibition space** viewed through a smooth cinema camera — zooming into schematics, rotating geometric parts open into exploded blueprints, gliding across multi-plane parallax layers, and snapping focal highlights into place.

---

## 1. Cinema Morph Targets & Pacing

| Layer | Target | Standard |
|---|---|---|
| **Morph Coverage** | **75–85% of slide transitions** | Almost every consecutive slide within an act shares a live spatial Morph (`p159:morph option="byObject"`). |
| **Coordinated `!!` Actors** | **6–18 named actors per Morph** | Combine background cropped type, midground geometric protagonist pieces, and foreground focus rules so the whole frame breathes together. |
| **Camera Weight (Duration)** | **`680–1450 ms` dynamic range** | Fast mechanical snaps: `680–820 ms` · Standard spatial shifts: `880–1050 ms` · Heavy cinema dollies / parallax / exploded blueprints: **`1100–1450 ms`**. |
| **Directional / Clean Breaks** | **15–25% of transitions** | Reserve `push` (`l`/`u`, `700 ms`), 1 rare `split` (`720 ms`), and calm closing `fade` (`700 ms`) strictly for intentional act resets. |

---

## 2. The 5 Cinema-Grade Morph Techniques (`K1`–`K5`)

### K1 · Multi-Plane Parallax Camera Dolly (多平面视差镜头推拉 · `1100–1450 ms`)
Simulate genuine **3D camera tracking depth** in 2D PowerPoint by moving three Z-planes at **different speeds & scales**:
- **Back Plane (Slow — `0.5–1.2 in` drift):** Cropped giant `240–320pt` ghost numeral (`alpha 5–8%`) or large `donut` background ring shifts slightly and scales `1.05×–1.15×`.
- **Mid Plane (Hero — decisive zoom/pan):** Your geometric visual protagonist (`blockArc` arcs, die mosaic, architectural frame) scales **`2.0×–3.8×`** into full-slide focal size or pans cleanly into the golden-ratio pocket.
- **Fore Plane (Fast — sweeps off-canvas):** Outgoing titles, foreground accent wedges, or edge-bleed blocks fly rapidly off the canvas (`x = -6` or `x = 15`, `y = -4` or `y = 9`) in the opposite direction.

### K2 · Rotational Blueprint Deconstruction (旋转 + 爆炸拆解 · `950–1250 ms`)
PowerPoint Morph smoothly interpolates **`rot_deg` + `x/y` + `w/h` + `fill color` simultaneously**!
- **Slide A (Assembled State):** Stack 3–6 geometric layers (`!!layer_1`..`!!layer_5`) tightly together as one crisp sculptural emblem or rotated isometric diamond (`rot_deg = 45°` or `0°`).
- **Slide B (Exploded Anatomy):** Rotate the pieces (`45° → 0°` or `0° → 90°`) while pulling them apart along vertical, horizontal, or diagonal axes into a full-slide labelled blueprint (`P09`) — with leader lines & technical callouts appearing cleanly alongside.
- **Slide C (Re-Assembly / Re-Configuration):** Snap those exact pieces into a proportional bar chart, a 2×2 matrix, or a stacked comparison!

### K3 · Persistent Visual Protagonist Evolution (视觉主角跨 3–5 页连续演化)
Instead of inventing disconnected graphics on every slide, keep **ONE iconic geometric protagonist** (4–10 named `!!` pieces) alive across **3 to 5 consecutive slides**:
- *Example (Optics / Semiconductor):* 4 concentric `blockArc` rings (`!!arc_1`..`!!arc_4`) open as a cropped Constructivist Cover emblem → zoom & rotate into a `0.33 NA → 0.55 NA` EUV aperture diagram → flatten/stretch into a proportional comparison → dock cleanly as a miniature badge!
- *Example (Data / Architecture):* A 3×3 silicon die mosaic (`!!die_1`..`!!die_9`) starts compact inside a `1×` reticle frame → explodes into a `5.5×` CoWoS-L chiplet + HBM4 layout → realigns into live-rising vertical capacity columns!

### K4 · Edge-Bleed Kinetic Sweeps (画外涌入与裁切退场)
Never let dramatic elements simply pop into existence inside polite margins. Stage entering protagonists, diagonal slashes, or vertical column stubs **partially or fully off-canvas** (`x < -2`, `x > 14`, `y > 7.7`) on Slide N so they physically glide into frame on Slide N+1, while outgoing elements sweep cleanly into the opposite void.

### K5 · Kinetic Data Growth + Staggered Micro-Fade (数据实时生长 + 微滞后层次)
- **Live Column / Bar / Dot / Arc Growth:** Stage vertical columns as `0.22 in` baseline stubs (`!!col_1`..`!!col_6`), trajectory dots off-bottom (`!!dot_1`..`!!dot_6`), or horizontal bars at baseline width — then grow them to exact proportional values during the Morph (`880–1050 ms`).
- **Staggered Micro-Fade Polish:** After a lush `1100 ms` Morph lands, optionally add 1–2 subtle `add_fade_in(spid, dur_ms=340, delay_ms=140)` / `delay_ms=260` entrances on crisp secondary takeaways so the eye reads: **1. Geometry lands → 2. Headline locks → 3. Evidence whispers in**. (Zero click-per-bullet chains — always `on_click=False`!)

---

## 3. Strictly Forbidden Motion Patterns

1. **Thin-line-to-background explosions (严禁细线变巨块):** Never morph a thin line (`w ≤ 0.15 in` or `h ≤ 0.15 in`) into a thick block (`w ≥ 3.0 in` AND `h ≥ 3.0 in`), or vice versa. (Keep spines/slabs `≥ 0.85 in` wide when expanding them into panels!)
2. **Aimless shape wandering:** Never reuse a `!!` name across semantically unrelated objects. `ppt_engine.py` automatically isolates every non-`!!` shape via `!!_s{slide}_{spid}` so **only** your explicit `!!` actors morph.
3. **Mutating `adj` handles on Morphing `blockArc` / `donut` / `frame` shapes (严禁跨页改动几何 `adj` 参数，避免重影鬼影 bug):**
   PowerPoint's Morph engine **cannot** interpolate `<a:avLst>` adjustment handles (`adj`, `adj1`, `adj2`, `adj3`) on preset shapes (`blockArc`, `donut`, `frame`). If any `adj` handle changes between consecutive slides on a shared `!!` shape, PowerPoint falls back to cross-fading the old shape while fading in the new shape — creating **duplicate extra rings mid-transition that vanish at the end**.
   - **Fix 1:** Freeze `adj` values **100% identically** across both slides whenever Morphing a `blockArc` / `donut` / `frame` (only animate `x`, `y`, `w`, `h`, `rot_deg`, and `fill` color).
   - **Fix 2:** For concentric circular rings, prefer pure `add_ellipse(..., fill=None, line_color=..., line_pt=...)` (zero `adj` handles → 100% single-object vector Morph with zero ghosts!).
   - `ppt_engine.py --validate` automatically detects any `prst` or `adj` mismatch on `!!` Morph pairs.
4. **Timid 1–2 label Morphs:** Do not set `set_morph` just to nudge a tiny `01` page tag 2 inches while the entire rest of the slide cross-fades — either choreograph a real multi-actor spatial move (6+ actors) or use a crisp `push`/`fade`.
5. **Template-script cloning:** Never copy all acts of `reference_deck_v25.py` verbatim.
6. **Gimmick animations:** Zero Fly-In, Bounce, Swivel, Zoom, Typewriter, Dissolve, or click-by-click bullet spam.

---

## 4. Technical Calibration (Native OOXML)

- Always use `Slide.set_morph(dur_ms=..., option="byObject")` (or `option="byWord"` for kinetic typographic rearrangement slides), which emits native `<p159:morph>` inside `<mc:AlternateContent>` with `<p:fade/>` fallback.
- Rotation values (`rot_deg`) are automatically normalized modulo `360°` to positive OOXML angles (`0..21600000`) by `ppt_engine.py` — for smooth Morph spins, rotate by `±15°` to `±120°` between consecutive slides (`15° → 105°` rotates cleanly `90°` clockwise; `345° → 15°` rotates cleanly `30°` across zero).
- Keep directional washes inside native `<p:bg>` (`set_ambient_bg`) and spotlights at 4-stop Gaussian (`alpha 7–14%`) for zero ugly alpha-halo ghosts during fast Morph sweeps.

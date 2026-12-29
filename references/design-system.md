# Design System — v2 (Industrial Editorial PPT)

Core principle: **Design is information denoising (`设计 = 信息降噪`), not decoration.**
Synthesized from the user's taste (`tem.pptx`, `刘诺弋ppt_新版.pptx`, the restrained tone of their reference web exhibit) and `@tutuMochi`'s anti-AI-smell methodology (*“到底什么才叫设计？什么才叫 AI 味？”*).

> **Important boundary:** Reference the user's website for **tone, restraint, contrast, and motion smoothness** — never clone website UI components (6-tab nav strips, dashboard card boxes, KPI widget frames, faint grid-paper wallpapers, or cloned geometric octagon docks) onto slides.

---

## 1. Canvas & Spacing Rhythm

| Property | Value |
|---|---|
| **Slide Size** | `13.333 × 7.500 in` (`12192000 × 6858000 EMU`, 16:9) |
| **Outer Safe Margins** | Left/Right: `0.85–0.95 in` · Top/Bottom: `0.55–0.70 in` |
| **Usable Content Zone** | `x = 0.95 in` to `12.38 in` (`w = 11.43 in`) · `y = 0.60 in` to `6.80 in` |
| **Corner Radius** | Strictly `0px` (`prst="rect"`). Zero rounded corners, drop shadows, or gradients. |
| **Negative Space** | Target **`45–60%`** open breathing room on standard slides; **`≥65%`** on pause/cover slides. |
| **Gestalt Proximity** | **Inter-group gap ≥ `2×` intra-group gap.** Group related elements tightly; separate unrelated sections with whitespace — *not* enclosing boxes or thick dividers. |

---

## 2. High-Relief Monochrome Studio Depth & 60-30-10 Color

Minimalism is **not** dead-flat solid fills — and **depth does NOT mean putting rectangular color boxes behind every headline.** Keep covers, thesis statements, pauses, timelines, charts, and closing slides **borderless**, letting typography breathe directly on sculpted studio light:

- **Native `<p:bg>` directional studio lighting (`set_ambient_bg`):**
  - Dark canvas (`135°`): `#2E2E36 → #151518 → #070709` (distinct overhead key light falling to deep shadow corner; crimson-mood slides `#361C21 → #141216 → #070709`). Native `<p:bg>` creates real chiaroscuro atmosphere with minimal background halo.
  - Light canvas (`135°`): `#FFFFFF → #F1F1ED → #DCDCD5` (bright gallery daylight falling to warm stone).
- **Soft 4-stop Gaussian spotlights (`add_spotlight`):** Subtle radial light pools (`alpha 7–13%`) that fade smoothly to `0` well before the shape edge — adding focal glow behind hero typography and data without harsh square halos.
- **Selective elevation planes (ONLY for genuine data cards & comparison slabs):**
  - Light cards (`1 ZWD ≈ $1.47`, TOC sheet, 3-column proof cards, `-43%` card): `#FFFFFF → #F6F6F2` subtle surface + whisper `0.75pt` `#E4E4DE` edge + deeper diffused studio shadow (`blur 36–42pt`, `dist 13–15pt`, `alpha 14–17%`).
  - Dark comparison/data slabs (1980/2008 dual planes, obsidian stats sidebar): directional `#2D2D36 → #15151A` surface + subtle `0.75pt` rim (`#444450`) + grounded shadow (`blur 38–44pt`, `dist 14–16pt`, `alpha 36–48%`).
  - **Never wrap Cover, Core Question, Chapter Divider, Chart, or Closing headlines in giant background boxes.**
- **3-Layer Z-Axis Composition:** Background (directional studio `<p:bg>` light + soft Gaussian focal pool) → Midground (selective floating data slab where data truly requires it) → Foreground (extreme `6:1–15:1` scale & `Light`/`Black` typographic hierarchy + surgical `#C8232C` red).

Avoid harsh pure `#000000`/`#FFFFFF` eye fatigue for everyday reading. Maintain WCAG **`≥ 4.5:1`** contrast for body copy and **`≥ 3:1`** for large display headings.

### Polarity Tokens

| Token | Hex | Share | Role |
|---|---|---|---|
| `BG_DARK` | `#161618` | 60% (dark slides) | Matte obsidian charcoal canvas (covers, tension, mechanisms, pauses, closing) |
| `BG_LIGHT` | `#F4F4F2` | 60% (light slides) | Warm editorial off-white paper canvas (clarity, data, comparisons, timelines) |
| `INK_DARK` | `#1F1F22` | 30% (on light) | Primary headline & body ink (softer and sharper than harsh pure black) |
| `WHITE` | `#FFFFFF` | 30% (on dark) | Primary headline & hero figures on `#161618` |
| `MUTED_LIGHT` | `#5C5C62` | Secondary (on light) | Descriptions, subheads, citations (`~6.1:1` WCAG contrast on `#F4F4F2`) |
| `MUTED_DARK` | `#9A9AA0` | Secondary (on dark) | Descriptions, subheads, citations (`~6.4:1` WCAG contrast on `#161618`) |
| `SUBTLE_LIGHT` | `#C8C8CC` | Calm body (on dark) | Comfortable reading copy on dark canvas |
| `RULE_LIGHT` | `#D4D4D0` | Whisper hairline | Minimal `0.012–0.018 in` structural reference line (only when whitespace isn't enough) |
| `RULE_DARK` | `#343438` | Whisper hairline | Minimal `0.012–0.018 in` structural reference line on dark |
| `RED` | `#C8232C` | **≤10%** | **Surgical signal red.** Active focus term, key KPI number, cursor underline, timeline dot. |
| `RED_BRIGHT` | `#E53935` | Rare accent (on dark) | High-legibility red highlight text on `#161618` when `#C8232C` needs extra luminance. |

**Color Restraint Rules:**
- **10% accent cap:** Red marks *meaning* (what changed or what to read first) — never decorative framing or wallpaper.
- **Zero cyber-gradients, neon glow, glassmorphism, or decorative pastels.**

---

## 3. Typography Hierarchy (`6:1–15:1` Scale & Weight Contrast)

Monotonous `28pt title / 16pt body` sizing across every slide feels boring and flat. Deploy **dramatic size AND weight contrast** so every slide has unmistakable visual drama and passes the **3-second Squint Test**.

### Verified Local Fonts (Windows) & Fallbacks

Always emit **both** `<a:latin>` and `<a:ea>` tags on every run so Chinese never falls back to `SimSun`.

| Role | Latin (`<a:latin>`) | East Asian (`<a:ea>`) | Fallback |
|---|---|---|---|
| **Ghost Watermark / Hero Figures** (`44`, `1980`, `79.6B%`, `-43%`) | `Impact` | `Noto Sans SC Black` | `Bahnschrift SemiBold Condensed` |
| **Compact Subheads** | `Bahnschrift SemiBold Condensed` | `Noto Sans SC Black` | `Arial Narrow Bold` |
| **CN Poster Headline** | `Impact` / `Noto Sans SC Black` | `Noto Sans SC Black` | `Microsoft YaHei` (Bold) |
| **Airy Light Contrast Lines** (tension setups, editorial lead-ins) | `Bahnschrift Light` | `Noto Sans SC Light` | `Microsoft YaHei Light` |
| **Body & Analytical Copy** | `Noto Sans SC` | `Noto Sans SC` | `MiSans` / `Microsoft YaHei` |
| **Quiet Meta / Colophon** | `Consolas` | `Noto Sans SC` | `JetBrains Mono` |

### Five-Level Scale Ladder

| Level | Size (pt) | Weight | Line Height | Align | Job |
|---|---|---|---|---|---|
| **Ghost Background Type** | `190–240` | Heavy (`5–7%` alpha) | `0.90` | Asymmetric | Atmospheric depth layer (`03`, `04`, `44`) |
| **Hero Figure / Monumental Word** | `92–142` | Heavy/Black | `0.92–1.02` | Left | Unmistakable 3-second protagonist |
| **Section / Punchline Headline** | `40–60` | Black | `1.18–1.30` | Left | High-impact assertion or turn |
| **Light Contrast Lead / Setup** | `20–26` | **Light** (`Noto Sans SC Light`) | `1.45–1.55` | Left | Airy quiet setup amplifying a bold punchline |
| **Body Copy / Subhead** | `13–15.5` / `19–22` | Regular / Bold | **`1.55–1.72`** | Left | Concrete proof (flush-left, no widows!) |
| **Meta / Citation / Colophon** | `9.5–11.5` | Regular | `1.30` | Left / Right | Quiet provenance & colophon (never bottom-right page numbers!) |

### Line-Break & Anti-Widow Rule
- Never allow 1–2 lonely Chinese characters (`孤行`) on a trailing line. Tighten phrasing or insert deliberate `\n` breaks at natural semantic pauses.
- Keep desktop body lines concise (`16–28` CN chars per column line; comfortable single-column prose `≤38` CN chars).

### Explicitly Banned Fonts (Validator Hard-Fails)
`STXinwei` (华文新魏), `STZhongsong` (华文中宋), `SimSun` / `NSimSun` (宋体), `KaiTi` (楷体), `FangSong` (仿宋), `Comic Sans MS`, `Papyrus`, `Brush Script MT`.

---

## 4. Subtraction-First Geometry (Less Is Louder)

Do **three passes of subtraction** before accepting a slide:
1. **Cut boxes:** Remove rectangle frames around text blocks, metrics, and charts. Let alignment and generous margins define groups.
2. **Cut lines:** Remove heavy footer divider bars and multi-axis borders. Use at most one whisper hairline (`0.012–0.018 in`) where a true axis or table row needs a baseline.
3. **Cut ornaments & page numbers:** Skip background grids, floating shapes, decorative corner ticks on interior slides, repeated geometric icons, and **all bottom-right page numbers / slide footers (`02`, `02 / 12`)**. Keep corner L-brackets strictly for **Cover** and **Closing** posters.

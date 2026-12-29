# Copywriting & Anti-AI-Slop Rules — v2 (`humanizer-zh` + `@tutuMochi`)

Goal: **sharp, natural, human-readable slides with real substance and zero AI smell.**
Every word must earn its space through **information denoising (`10% 核心 · 30% 辅助 · 60% 删掉`)**.

---

## 1. Information Density Budgets

Count visible slide prose (excluding tiny page numbers/mono citations). Put rich background stories and full citations in **Speaker Notes** (`slide.set_notes(...)`).

| Slide Archetype | Chinese Char Budget | English Word Budget | Content Standard |
|---|---|---|---|
| **Cover / Pause Poster** | `10–30` 字 | `6–20` words | 1 crisp thesis or genuine question. Zero hype taglines. |
| **TOC / Index** | `30–70` 字 | `20–50` words | Chapter name + 1 concrete clue about what it shows. |
| **Editorial Breakdown / Formula Step** | `35–90` 字 | `25–70` words | Clear assertion + 1–3 concrete mechanisms or facts. |
| **Data Proof / 3-Column Comparison** | `45–115` 字 | `30–85` words | Exact numbers + units + source scope + plain takeaway. |
| **Hard Upper Limit** | `140` 字 (validator warns) | `120` words (validator warns) | Split across 2 slides with translation Morph if exceeded. |

---

## 2. Anti-AI-Slop Editing Rules (`humanizer-zh` for Slides)

1. **Cut fake contrasts (`不是 X，而是 Y` / `不仅……更……`).** Keep contrasts only when correcting a real misconception.
2. **Cut empty hype & buzzwords:** `赋能`、`闭环`、`至关重要`、`新时代`、`彰显`、`重塑`、`颠覆`、`生态`、`抓手`、`降维打击`、`全方位`、`深入探讨`、`无缝`.
3. **Never pad 2 real points into a forced triad.** Keep only independent facts.
4. **Cut throat-clearing openers & cliché closers:** `随着……的发展`、`接下来让我们深入看看`、`总而言之`、`让我们拭目以待`、`感谢聆听`.
5. **Cut title-repeating lead sentences.** Go straight to the number, limit, or mechanism.
6. **Untangle stacked `的` and `进行 + 动词`.** Write direct verbs and clean short clauses.
7. **Prevent widow lines (`孤行`).** Never leave 1–2 lonely Chinese characters hanging on a new line — tighten phrasing or insert intentional `\n` line breaks at natural pauses.
8. **Preserve factual accuracy & scope.** Never invent numbers, dates, or quotes. Keep qualifiers accurate (`可能` ≠ `必然`, `计划` ≠ `已上线`, `示意` clearly labeled when non-proportional).
9. **No trailing periods or closing punctuation on slide text blocks (末尾无句号规则).**
   Mid-block periods (`。`) are allowed to separate two sentences inside one text box, but the **final sentence/line of every text block must end with NO punctuation** — never `。`, `.`, `，`, `；`, or `、`. Short display headlines especially must never carry a period (`印钞机` not `印钞机。`; `历史开始重演` not `历史开始重演。`). Only a genuine question mark (`？`) on an explicit question slide is allowed.
10. **Zero decorative emojis or ASCII arrow clutter.** Use clean Chinese punctuation (`“”`、`，。` mid-sentence) and calm typography.

---

## 3. Before → After Examples

- **Cover:**
  - ❌ `赋能未来：新时代下货币信用生态的重塑与思考`
  - ✅ `津巴布韦经济简史：1980–2024 四十四年里的六次货币转向`
- **Analytical Breakdown:**
  - ❌ `传统流程不仅效率低下，而且难以满足日益增长的多样化需求，彰显了自动化的至关重要性。`
  - ✅ `人工核对 200 行报表耗时 40 分钟，漏检率约 6%；脚本预检后降到 8 分钟`
- **Conclusion:**
  - ❌ `总而言之，让我们携手同行，共同迎接更加稳健的明天。`
  - ✅ `货币的锚不在纸面承诺里，而在财政克制、真实产出与可验证的信用里`

---

## 4. The 4-Check Pre-Delivery Anti-AI Audit (`@tutuMochi`)

Before shipping any deck, run these four human checks aloud/visually:
1. **眯眼测试 (Squint Test):** Zoom out — can you spot **1 unmistakable focal point** within 3 seconds?
2. **留白与亲密性测试 (Subtraction & Proximity):** Is there any crowded corner? Is `组间距离 ≥ 2× 组内距离`? Did you cut unnecessary borders/boxes?
3. **对比度与断行测试 (Contrast & No-Widow):** Does every body line read effortlessly (`≥ 4.5:1` contrast, `1.55–1.72` line height) with zero awkward 1–2 char widow lines?
4. **静音动效测试 (Silent Motion Test):** Without narration, does every transition clearly guide the eye to the next slide's key change — with no gimmicks or thin-line-to-background explosions?

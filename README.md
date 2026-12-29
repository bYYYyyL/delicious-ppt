# delicious-ppt

面向 AI Agent 的极简工业风 / 瑞士网格海报式 PowerPoint（`.pptx`）生成 Skill。以克制的黑白灰明暗光影、高对比信号红点缀、有语义目的的平滑移动（Morph）动效以及去 AI 味的自然文案为核心标准。

> 零第三方 Python 依赖（无需安装 `python-pptx`）。仅使用 Python 3 标准库与经过 PowerPoint 认证的空白母版骨架（`resources/base_template.pptx`）直接输出原生 OOXML，打开零“尝试修复”弹窗。

[English Version ↓](#english)

## 核心特性

- **无框海报版式（v2.5 黄金标准）**：保持 `45–60%` 画面留白、格式塔亲密性间距（`组间距离 ≥ 2× 组内距离`）、`6:1–15:1` 强字号与 `Light / Black` 字重反差，封面、提问、章节页、图表与封底均不用色块框住标题。
- **高浮雕明暗层次与弱晕影光影**：使用原生 `<p:bg>` `135°` 斜向明暗背景、4 段高斯衰减径向柔光，以及带有弥散接触阴影与受光细边的悬浮证明卡片。
- **有目的的多要素平滑移动（Morph）**：`265pt` 巨型 `01 / 02 / 03 / 04` 数字仅用于章节切换页并顺滑收束为左上角小徽标；内置时间轴节点放大、公式聚光滑移、12 要素崩溃→恢复标尺重组、折线节点实时绘出等动效模式；引擎自动对非 `!!` 元素做按页隔离（`!!_s{页码}_{id}`），杜绝细线展成色块或无关元素乱移。
- **去 AI 味文案与内置校验器**：内置信息降噪预算、防孤行断行、禁用字体拦截、红色面积上限以及**文本块末尾无句号规则**，通过 `scripts/ppt_engine.py --validate` 一键检查。

## 安装方法（支持任意 Agent）

将仓库直接克隆到对应 Agent 的 Skills 目录即可使用：

```bash
# Antigravity 全局目录
git clone https://github.com/bYYYyyL/delicious-ppt.git ~/.gemini/config/skills/delicious-ppt

# 任意项目工作区（.agents/skills）
git clone https://github.com/bYYYyyL/delicious-ppt.git .agents/skills/delicious-ppt

# Claude Code 全局目录
git clone https://github.com/bYYYyyL/delicious-ppt.git ~/.claude/skills/delicious-ppt
```

## 快速验证

生成 5 页精简起手范例并校验：

```bash
python examples/minimal_demo_spec.py demo.pptx
python scripts/ppt_engine.py --validate demo.pptx
```

生成完整的 22 页 v2.5 黄金参考演示稿并校验：

```bash
python examples/reference_deck_v25.py reference.pptx
python scripts/ppt_engine.py --validate reference.pptx
```

## 仓库结构

```text
delicious-ppt/
├── SKILL.md                             # Skill 入口总规范、API 速查与 4 项交付自检
├── references/
│   ├── design-system.md                 # 明暗光影体系、60-30-10 色值与字体字号阶梯
│   ├── poster-layouts.md                # 无框海报版式原型与大数字章节切换页规范
│   ├── motion-choreography.md           # 同物聚焦语义 Morph 规则与弱晕影光影纪律
│   └── copywriting-humanizer.md         # 去 AI 味文案准则与文本块末尾无句号规则
├── scripts/
│   └── ppt_engine.py                    # 零依赖原生 OOXML 生成器与自动校验器
├── resources/
│   └── base_template.pptx               # PowerPoint 原生认证空白母版骨架
└── examples/
    ├── minimal_demo_spec.py             # 5 页精简起手范例
    └── reference_deck_v25.py            # 22 页 v2.5 黄金参考源码
```

---

<a id="english"></a>

# delicious-ppt (English)

Minimalist industrial, Swiss-grid editorial/poster-style PowerPoint (`.pptx`) Agent Skill — built on calm chiaroscuro monochrome lighting, surgical signal-red accents, semantically purposeful PowerPoint Morph transitions, and humanized non-AI-sounding copywriting.

> Zero third-party Python dependencies (`python-pptx` not required). Uses pure Python 3 stdlib + a Microsoft-PowerPoint-certified OOXML skeleton (`resources/base_template.pptx`) so generated decks open cleanly with zero repair dialogs.

## Highlights

- **Borderless Poster Layouts (`v2.5` Gold Standard):** `45–60%` negative space, Gestalt proximity (`≥2×`), extreme `6:1–15:1` scale & `Light`/`Black` weight contrast, and zero boxes behind headlines.
- **High-Relief Monochrome Depth + Low-Halo Lighting:** Native `<p:bg>` directional studio lighting (`135°`), 4-stop Gaussian radial spotlights, and selective floating proof cards with soft diffused contact shadows.
- **Purposeful Multi-Actor Morph Choreography:** Giant `265pt` `01/02/03/04` numerals strictly on chapter-transition slides, timeline zooming, focal equation spotlights, 12-actor collapse-to-recovery bar reorganization, and automatic slide-scoped `!!_s{slide}_{spid}` isolation (zero unintended thin-line-to-block explosions).
- **Anti-AI-Smell Copy & Built-in Validator:** Enforces concrete prose, anti-widow line breaks, banned-font rejection, red-area budget, and **no trailing periods** on slide text blocks via `scripts/ppt_engine.py --validate`.

## Installation (Any Agent)

Clone directly into your agent's skills directory:

```bash
# Antigravity (global)
git clone https://github.com/bYYYyyL/delicious-ppt.git ~/.gemini/config/skills/delicious-ppt

# Workspace-scoped (.agents/skills)
git clone https://github.com/bYYYyyL/delicious-ppt.git .agents/skills/delicious-ppt

# Claude Code (global)
git clone https://github.com/bYYYyyL/delicious-ppt.git ~/.claude/skills/delicious-ppt
```

## Quick Smoke Test

```bash
python examples/minimal_demo_spec.py demo.pptx
python scripts/ppt_engine.py --validate demo.pptx
```

To build the full 22-slide reference showcase:

```bash
python examples/reference_deck_v25.py reference.pptx
python scripts/ppt_engine.py --validate reference.pptx
```

## Repository Structure

```text
delicious-ppt/
├── SKILL.md                             # Entry spec, API quick-start & 4-check QA audit
├── references/
│   ├── design-system.md                 # Studio lighting, 60-30-10 tokens & typography
│   ├── poster-layouts.md                # Borderless archetypes & chapter-transition posters
│   ├── motion-choreography.md           # Semantic Morph rules & low-halo discipline
│   └── copywriting-humanizer.md         # Anti-AI-slop rules & no-trailing-period standard
├── scripts/
│   └── ppt_engine.py                    # Zero-dependency OOXML generator & validator
├── resources/
│   └── base_template.pptx               # Certified blank OOXML master/layout skeleton
└── examples/
    ├── minimal_demo_spec.py             # 5-slide starter showcase
    └── reference_deck_v25.py            # 22-slide v2.5 gold-standard reference
```

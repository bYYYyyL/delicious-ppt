# delicious-ppt

面向 AI Agent 的极简工业风 / 瑞士网格海报式 PowerPoint（`.pptx`）生成 Skill。坚持**“风格基因固定、版式构图随题材长出来”**：以克制的黑白灰明暗光影、≤10% 信号红点缀、模块化有语义的平滑移动（Morph）动效以及去 AI 味的自然文案为核心标准。

> 零第三方 Python 依赖（无需安装 `python-pptx`）。仅使用 Python 3 标准库与经过 PowerPoint 认证的空白母版骨架（`resources/base_template.pptx`）直接输出原生 OOXML，打开零“尝试修复”弹窗。

[English Version ↓](#english)

## 核心特性（v2.6 模块化文法）

- **风格统一，绝不套模**：锁定视觉基因（黑白灰明暗层次、0px 直角、≤10% 信号红、强字号字重反差），但内置**多套可选版式家族**（浅色书脊专著封面 / 暗底无框封面、开放四栏目录 / 浮动白纸目录、竖柱图 / 横向阶梯 / 配对倍差条 / 瑞士文献矩阵 / 2×2 十字象限 / 折线图 / 38-62 非对称分栏），明确禁止 Agent 照搬参考示例的页序与固定坐标。
- **高浮雕明暗层次与弱晕影光影**：使用原生 `<p:bg>` `135°` 斜向明暗背景、4 段高斯衰减径向柔光，以及带有弥散接触阴影与受光细边的悬浮证明卡片。
- **原子化语义 Morph 菜单**：提供 8 种可按题材自由组合的原子平滑移动手法（书脊铺屏、章节数字缩放、等比柱体自基线升起、折线节点跃升、聚光游标滑移、多要素条形重组、时间轴展开、幕布展开）；引擎自动对非 `!!` 元素做按页隔离（`!!_s{页码}_{id}`），杜绝细线展成色块或无关元素乱移。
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

生成 22 页 OOXML / Morph 技法参考演示稿并校验：

```bash
python examples/reference_deck_v25.py reference.pptx
python scripts/ppt_engine.py --validate reference.pptx
```

## 仓库结构

```text
delicious-ppt/
├── SKILL.md                             # Skill 入口总规范、去模板化纪律、API 速查与 5 项交付自检
├── references/
│   ├── design-system.md                 # 明暗光影体系、60-30-10 色值与字体字号阶梯
│   ├── poster-layouts.md                # 可选无框海报版式家族（封面/目录/章节/图表/矩阵/象限）
│   ├── motion-choreography.md           # 8 种原子语义 Morph 菜单与弱晕影光影纪律
│   └── copywriting-humanizer.md         # 去 AI 味文案准则与文本块末尾无句号规则
├── scripts/
│   └── ppt_engine.py                    # 零依赖原生 OOXML 生成器与自动校验器
├── resources/
│   └── base_template.pptx               # PowerPoint 原生认证空白母版骨架
└── examples/
    ├── minimal_demo_spec.py             # 5 页精简起手范例
    └── reference_deck_v25.py            # 22 页 OOXML / Morph 技法语法示例（仅作 API 参考，勿作固定模板）
```

---

<a id="english"></a>

# delicious-ppt (English)

Minimalist industrial, Swiss-grid editorial/poster-style PowerPoint (`.pptx`) Agent Skill — engineered for **consistent visual DNA with topic-native bespoke compositions**: calm chiaroscuro monochrome lighting, surgical signal-red accents, modular semantically purposeful PowerPoint Morph transitions, and humanized non-AI-sounding copywriting.

> Zero third-party Python dependencies (`python-pptx` not required). Uses pure Python 3 stdlib + a Microsoft-PowerPoint-certified OOXML skeleton (`resources/base_template.pptx`) so generated decks open cleanly with zero repair dialogs.

## Highlights (v2.6 Modular Grammar)

- **Consistent Taste, Zero Template-Cloning:** Locks in visual craft (`45–60%` negative space, Gestalt proximity `≥2×`, extreme `6:1–15:1` scale & `Light`/`Black` contrast, borderless headlines) while providing **selectable layout families** (light obsidian-spine monograph vs dark poster cover, open 4-column TOC vs floating sheet, rising vertical columns, horizontal bar-ladders, paired comparison bars, Swiss literature/spec matrices, 2×2 crosshair blueprints, asymmetric 38/62 splits) and explicitly banning agents from copying the example script's slide order.
- **High-Relief Monochrome Depth + Low-Halo Lighting:** Native `<p:bg>` directional studio lighting (`135°`), 4-stop Gaussian radial spotlights, and selective floating proof cards with soft diffused contact shadows.
- **Modular Atomic Morph Menu:** 8 composable semantic Morph primitives (spine-to-canvas expansion, chapter numeral zoom/shrink, live-rising vertical columns, trajectory dot plots, focal spotlight glide, multi-actor bar reorganization, timeline zoom, and rare split curtain unfold) with automatic slide-scoped `!!_s{slide}_{spid}` isolation.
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

To build the 22-slide API/Morph syntax showcase:

```bash
python examples/reference_deck_v25.py reference.pptx
python scripts/ppt_engine.py --validate reference.pptx
```

## Repository Structure

```text
delicious-ppt/
├── SKILL.md                             # Entry spec, anti-template-cloning law, API quick-start & 5-check audit
├── references/
│   ├── design-system.md                 # Studio lighting, 60-30-10 tokens & typography
│   ├── poster-layouts.md                # Selectable layout families (covers, TOCs, dividers, charts, matrices, 2x2)
│   ├── motion-choreography.md           # 8 atomic semantic Morph techniques & low-halo discipline
│   └── copywriting-humanizer.md         # Anti-AI-slop rules & no-trailing-period standard
├── scripts/
│   └── ppt_engine.py                    # Zero-dependency OOXML generator & validator
├── resources/
│   └── base_template.pptx               # Certified blank OOXML master/layout skeleton
└── examples/
    ├── minimal_demo_spec.py             # 5-slide starter showcase
    └── reference_deck_v25.py            # 22-slide OOXML/Morph syntax cookbook (API reference only, not a template)
```

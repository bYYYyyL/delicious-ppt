# delicious-ppt (v3.0 — Poster & Cinema-Morph System)

面向 AI Agent 的**展览级海报排版 + 电影级平滑移动（Morph）** PowerPoint（`.pptx`）生成 Skill。脱胎于国际主义瑞士网格（Josef Müller-Brockmann）、俄国构成主义、东京-苏黎世展览海报与 Apple Keynote 级空间动效美学。

> 零第三方 Python 依赖（无需安装 `python-pptx`）。仅使用 Python 3 标准库 + PowerPoint 原生认证空白母版骨架（`resources/base_template.pptx`），原生支持 `blockArc / donut / frame / parallelogram` 构成几何、`vert="eaVert"` 纵排汉字与旋转 Morph，打开零“尝试修复”弹窗。

[English Version ↓](#english)

## v3.0 核心跃升

- **10 大国际海报排版库（`P01`–`P10`）**：彻底打破“左上标题 + 下面分点”的平庸 PPT 套路，涵盖全出血巨字裁切、四角压边剧场、构成主义对角斜切、纵排汉字书脊（`vertical=True`）、布罗克曼数学构成几何、破格瑞士网格矩阵、阶梯错落排版、非对称/斜切双极切割、工业蓝图爆炸拆解与画廊留白定格。
- **电影级多平面 Morph 编舞（`K1`–`K5`）**：75–85% 页面联动，单页 **6–18 个命名 `!!` 角色协同运动**——支持三层视差镜头推拉（`1050–1450 ms`）、旋转爆炸拆解（`rot_deg` + 空间分离）、跨 3–5 页持续演化的几何视觉主角、画外全出血涌入退场，以及柱体/弧段/节点实时生长。
- **零模板锁定与强视觉主角**：明文禁止复刻参考示例页序，要求 ≥40% 页面具备原生 OOXML 几何视觉主角（弧段、光圈环、剖面层、面积马赛克），绝不做纯文字墙。
- **去 AI 味文案与内置校验器**：内置信息降噪预算、防孤行断行、禁用字体拦截、红色面积上限、**禁用右下角页码（`02/12`）**、**跨页 `adj` 参数一致性校验（杜绝圆环 Morph 重影）**、文本块末尾无句号规则与按页自动 `!!_s{页码}_{id}` 隔离，通过 `scripts/ppt_engine.py --validate` 一键核验。

## 安装方法（支持任意 Agent）

```bash
# Antigravity 全局目录
git clone https://github.com/bYYYyyL/delicious-ppt.git ~/.gemini/config/skills/delicious-ppt

# 任意项目工作区（.agents/skills）
git clone https://github.com/bYYYyyL/delicious-ppt.git .agents/skills/delicious-ppt

# Claude Code 全局目录
git clone https://github.com/bYYYyyL/delicious-ppt.git ~/.claude/skills/delicious-ppt
```

## 快速验证

```bash
python examples/minimal_demo_spec.py demo.pptx
python scripts/ppt_engine.py --validate demo.pptx
```

## 仓库结构

```text
delicious-ppt/
├── SKILL.md                             # v3.0 总规范、海报与电影动效标准、5 项交付自检
├── references/
│   ├── poster-layouts.md                # 10 大国际海报排版库（P01–P10）与原生几何配方
│   ├── motion-choreography.md           # 电影级 Morph 编舞体系（K1–K5：视差/旋转拆解/主角演化）
│   ├── design-system.md                 # 明暗光影体系、60-30-10 色值与极端微宏字号阶梯
│   └── copywriting-humanizer.md         # 去 AI 味文案准则与文本块末尾无句号规则
├── scripts/
│   └── ppt_engine.py                    # 零依赖原生 OOXML 生成器（支持 add_shape/纵排/旋转）与校验器
├── resources/
│   └── base_template.pptx               # PowerPoint 原生认证空白母版骨架
└── examples/
    ├── minimal_demo_spec.py             # 5 页起手冒烟测试
    └── reference_deck_v25.py            # 可选 OOXML/Morph 语法参考（严禁套用其页序与坐标）
```

---

<a id="english"></a>

# delicious-ppt (v3.0 — Poster & Cinema-Morph System)

An Agent Skill for generating **exhibition-grade poster PowerPoint (`.pptx`) decks** with **cinema-grade PowerPoint Morph choreography** — synthesizing International Typographic Style (Josef Müller-Brockmann), Constructivist diagonal geometry, Tokyo–Zurich vertical CJK exhibition posters, and Keynote-level multi-plane spatial motion.

> Zero third-party Python dependencies. Pure Python 3 stdlib + Microsoft-PowerPoint-certified OOXML skeleton (`resources/base_template.pptx`) with native `add_shape` (`blockArc`, `donut`, `frame`, `parallelogram`), `vertical=True` (`vert="eaVert"`), and full `rot_deg` rotation Morph support.

## Highlights (v3.0)

- **10 International Poster Archetypes (`P01`–`P10`):** Eliminates "top-left header + bullet list" slide monotony via edge-bleed cropped monumental type, four-corner perimeter locking, Constructivist diagonal slashes, vertical CJK spines, Concrete Art geometric protagonists, break-the-grid Swiss matrices, staggered staircases, exploded blueprint anatomies, and stark gallery pauses.
- **Cinema-Grade Kinetic Morph (`K1`–`K5`):** 75–85% Morph coverage with **6–18 coordinated `!!` actors per transition** — multi-plane parallax camera dollies (`1050–1450 ms`), rotational blueprint deconstruction (`rot_deg` + explode), persistent geometric protagonists evolving across 3–5 consecutive slides, edge-bleed sweeps, and live data growth.
- **Zero Template-Cloning + Visual Protagonists:** Explicitly bans copying example slide orders; mandates native geometric visual protagonists on ≥40% of slides.
- **Anti-AI Copy & Built-in OOXML Validator:** Enforces concrete prose, anti-widow line breaks, banned-font rejection, **no bottom-right page numbers (`02/12`)**, **frozen `adj` handle verification (prevents duplicate ring ghosts in PowerPoint Morph)**, no trailing periods, and automatic `!!_s{slide}_{spid}` isolation via `scripts/ppt_engine.py --validate`.

## Installation

```bash
git clone https://github.com/bYYYyyL/delicious-ppt.git ~/.gemini/config/skills/delicious-ppt
```

## Quick Smoke Test

```bash
python examples/minimal_demo_spec.py demo.pptx
python scripts/ppt_engine.py --validate demo.pptx
```

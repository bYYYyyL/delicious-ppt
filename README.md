# delicious-ppt

Minimalist industrial, Swiss-grid editorial/poster-style PowerPoint (`.pptx`) Agent Skill — built on calm chiaroscuro monochrome lighting, surgical signal-red accents, semantically purposeful PowerPoint Morph (平滑移动) choreography, and humanized non-AI-sounding copywriting.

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

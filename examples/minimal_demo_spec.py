#!/usr/bin/env python3
"""Compact 5-slide v2.5+ starter showcase & smoke test for delicious-ppt.

Demonstrates the finalized v2.5 Gold Standard:
  Slide 1: Borderless Dark Poster Cover (native <p:bg> chiaroscuro + 4-stop Gaussian spotlight + fade-in)
  Slide 2: Open Warm-Paper TOC (floating museum-white sheet, '01' ready to zoom)
  Slide 3: Chapter 01 Transition Poster ('01' zooms 30pt -> 265pt, TOC sheet sweeps off-left)
  Slide 4: 3-Column Collapse Proof ('01' shrinks to top-left badge; 3 slim red gauges)
  Slide 5: 12-Actor Live Reorganization (numbers, titles, tracks & 8x elongating dark recovery bars)

Usage:
    python minimal_demo_spec.py [output.pptx]
"""

from __future__ import annotations

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, "..", "scripts"))
sys.path.insert(0, ENGINE_DIR)

from ppt_engine import (  # noqa: E402
    BG_DARK,
    BG_LIGHT,
    Deck,
    FONT_BODY_CN,
    FONT_CONDENSED_EN,
    FONT_DISPLAY_CN,
    FONT_DISPLAY_EN,
    FONT_LIGHT_CN,
    FONT_LIGHT_EN,
    FONT_MONO,
    INK_DARK,
    MUTED_DARK,
    MUTED_LIGHT,
    RED,
    RED_BRIGHT,
    RULE_LIGHT,
    SUBTLE_LIGHT,
    WHITE,
)

CARD_WHITE_STOPS = [(0.0, "FFFFFF", 1.0), (1.0, "F6F6F2", 1.0)]


def build_demo(out_path: str) -> str:
    deck = Deck(title="Delicious PPT v2.5 Starter", author="delicious-ppt")

    # Slide 1: Borderless Dark Poster Cover
    s1 = deck.add_slide(bg_color=BG_DARK)
    s1.set_ambient_bg(dark=True, angle_deg=135)
    s1.add_spotlight(3.60, 3.00, 5.20, color=WHITE, alpha=0.09)
    s1.add_corner_brackets(dark=True, margin=0.52, length=0.85, thickness=0.018, color="4E4E58")

    s1.add_text(
        8.25, 0.90, 4.80, 4.90, "05",
        size_pt=240, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        alpha=0.065, align="r", line_spacing=0.90, margin=(0.0, 0.0, 0.0, 0.0),
    )
    s1.add_text(
        0.95, 1.38, 6.00, 0.30, "INDUSTRIAL EDITORIAL  //  STARTER",
        size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, margin=(0.0, 0.0, 0.0, 0.0),
    )
    t_en = s1.add_text(
        0.90, 1.72, 11.40, 2.05, "CLARITY",
        size_pt=126, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        line_spacing=0.92, tracking_pt=-1.4, margin=(0.0, 0.0, 0.0, 0.0),
    )
    s1.add_text(
        0.95, 3.82, 9.60, 0.96, "工业极简海报排版范例",
        size_pt=50, color=WHITE, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN,
        bold=True, line_spacing=1.08, margin=(0.0, 0.0, 0.0, 0.0),
    )
    s1.add_line(0.95, 4.98, 0.95, 0.055, RED)
    s1.add_text(
        0.95, 5.26, 8.20, 0.48, "用明暗层次、克制红点与有目的的平滑移动组织内容",
        size_pt=18, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_EN, font_cn=FONT_LIGHT_CN,
        line_spacing=1.45, margin=(0.0, 0.0, 0.0, 0.0),
    )
    s1.add_fade_in(t_en, dur_ms=420, delay_ms=120)
    s1.set_notes("无框暗底海报封面，原生 135° 明暗斜光 + 4 段高斯柔光。")

    # Slide 2: Open Warm-Paper TOC
    s2 = deck.add_slide(bg_color=BG_LIGHT)
    s2.set_ambient_bg(dark=False, angle_deg=135)
    s2.set_transition(kind="push", dur_ms=680, direction="u")

    s2.add_text(0.45, 2.25, 3.80, 4.30, "02", size_pt=220, color=INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, alpha=0.055, line_spacing=0.90, margin=(0.0, 0.0, 0.0, 0.0))
    s2.add_text(0.95, 1.12, 2.60, 0.28, "CONTENTS", size_pt=9.5, color=MUTED_LIGHT, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, margin=(0.0, 0.0, 0.0, 0.0))
    s2.add_text(0.95, 1.48, 2.90, 1.05, "目录", size_pt=56, color=INK_DARK, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s2.add_line(0.95, 2.68, 0.72, 0.05, RED)

    s2.add_gradient_rect(
        4.15, 1.38, 8.28, 4.65, CARD_WHITE_STOPS,
        angle_deg=140, line_color="E4E4DE", line_pt=0.75,
        shadow=(38, 14, 0.15), name="!!toc_sheet",
    )
    rows = [
        ("01", "版式减法与光影层次", "去掉冗余边框，用投影与字号建立视线路径", True),
        ("02", "语义联动平滑移动", "同类元素同物聚焦，拒绝细线乱扩与无目的位移", False),
    ]
    ry = 2.05
    for i, (num, title, clue, first) in enumerate(rows):
        if i > 0:
            s2.add_line(4.72, ry - 0.34, 7.14, 0.012, RULE_LIGHT)
        s2.add_text(4.72, ry - 0.04, 0.85, 0.68, num, size_pt=30, color=RED if first else INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!ch_01" if first else None, margin=(0.0, 0.0, 0.0, 0.0))
        s2.add_text(5.66, ry + 0.02, 6.20, 0.44, title, size_pt=20.5, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, name="!!ch_01_t" if first else None, margin=(0.0, 0.0, 0.0, 0.0))
        s2.add_text(5.66, ry + 0.50, 6.20, 0.34, clue, size_pt=12.5, color=MUTED_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))
        ry += 1.75
    s2.set_notes("开阔浅纸目录页，下一页 01 直接放大为 265pt 章节过渡数字。")

    # Slide 3: Chapter 01 Transition Poster (Giant '01' ONLY here!)
    s3 = deck.add_slide(bg_color=BG_DARK)
    s3.set_ambient_bg(dark=True, angle_deg=135)
    s3.set_morph(dur_ms=860, option="byObject")
    s3.add_spotlight(9.80, 3.60, 4.80, color=RED, alpha=0.09)
    s3.add_gradient_rect(-8.90, 1.38, 8.28, 4.65, CARD_WHITE_STOPS, angle_deg=140, line_color="E4E4DE", line_pt=0.75, shadow=(38, 14, 0.15), name="!!toc_sheet")

    s3.add_text(
        7.30, 1.25, 5.40, 4.85, "01",
        size_pt=265, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        alpha=0.92, align="r", line_spacing=0.90, name="!!ch_01", margin=(0.0, 0.0, 0.0, 0.0),
    )
    s3.add_text(0.95, 2.02, 5.60, 0.30, "CHAPTER 01  //  VISUAL HIERARCHY", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, margin=(0.0, 0.0, 0.0, 0.0))
    s3.add_text(
        0.95, 2.48, 6.10, 1.05, "版式减法与光影层次",
        size_pt=40, color=WHITE, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN,
        bold=True, line_spacing=1.15, name="!!ch_01_t", margin=(0.0, 0.0, 0.0, 0.0),
    )
    s3.add_line(0.95, 3.74, 1.05, 0.055, RED)
    s3.add_text(
        0.95, 4.12, 6.00, 1.10, "大数字只负责章节大切换，\n进入正文即收束为左上角小徽标",
        size_pt=17.5, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN,
        line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0),
    )
    s3.set_notes("章节过渡海报：01 放大至 265pt，下一页收束回左上角小徽标。")

    # Slide 4: 3-Column Baseline Cards
    s4 = deck.add_slide(bg_color=BG_LIGHT)
    s4.set_ambient_bg(dark=False, angle_deg=135)
    s4.set_morph(dur_ms=840, option="byObject")

    s4.add_text(0.95, 0.66, 0.68, 0.48, "01", size_pt=24, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!ch_01", margin=(0.0, 0.0, 0.0, 0.0))
    s4.add_text(1.66, 0.70, 6.20, 0.44, "版式减法与光影层次", size_pt=16, color=MUTED_LIGHT, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, name="!!ch_01_t", margin=(0.0, 0.0, 0.0, 0.0))

    cw = 3.52
    cols = [
        (0.95, "01", "视线聚焦", "压缩冗余装饰与边框，\n三秒内锁定唯一主角", 0.14, "fn1"),
        (4.92, "02", "层次分明", "用斜向柔光与投影区分\n前景文字和承托纸面", 0.09, "fn2"),
        (8.89, "03", "语义衔接", "只让有直接关联的元素\n跨页平滑移动", 0.06, "fn3"),
    ]
    for x, num, title, desc, ratio, pref in cols:
        s4.add_gradient_rect(x, 1.98, cw, 4.02, CARD_WHITE_STOPS, angle_deg=140, line_color="E4E4DE", line_pt=0.75, shadow=(38, 14, 0.15))
        s4.add_text(x + 0.34, 2.26, 1.60, 0.88, num, size_pt=50, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name=f"!!{pref}_num", margin=(0.0, 0.0, 0.0, 0.0))
        s4.add_text(x + 0.34, 3.24, cw - 0.68, 0.46, title, size_pt=21, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, name=f"!!{pref}_lbl", margin=(0.0, 0.0, 0.0, 0.0))
        s4.add_text(x + 0.34, 3.80, cw - 0.68, 0.92, desc, size_pt=13.5, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.62, margin=(0.0, 0.0, 0.0, 0.0))
        s4.add_rect(x + 0.34, 5.14, cw - 0.68, 0.12, fill="E4E4E0", name=f"!!{pref}_trk")
        s4.add_rect(x + 0.34, 5.14, (cw - 0.68) * ratio, 0.12, fill=RED, name=f"!!{pref}_fill")
        s4.add_text(x + 0.34, 5.38, cw - 0.68, 0.28, "优化前示意", size_pt=10.0, color=MUTED_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))
    s4.set_notes("01 收束回左上角，三张卡片内的 12 个元素将在下一页联动重组。")

    # Slide 5: 12-Actor Live Reorganization
    s5 = deck.add_slide(bg_color=BG_LIGHT)
    s5.set_ambient_bg(dark=False, angle_deg=135)
    s5.set_morph(dur_ms=880, option="byObject")

    s5.add_text(0.95, 1.35, 4.80, 1.45, "12×", size_pt=108, color=INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.95, margin=(0.0, 0.0, 0.0, 0.0))
    s5.add_text(0.95, 3.00, 5.20, 0.58, "12 要素同步语义重组", size_pt=26, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s5.add_text(0.95, 3.74, 5.15, 1.10, "编号、标题、底轨与进度条同时移位并右射延展，\n无需任何花哨特效就能传达状态跃迁", size_pt=14.0, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0))

    s5.add_gradient_rect(6.65, 1.38, 5.75, 4.65, CARD_WHITE_STOPS, angle_deg=140, line_color="E4E4DE", line_pt=0.75, shadow=(40, 15, 0.16))
    s5.add_text(7.15, 1.82, 4.80, 0.34, "REORGANIZED METERS  //  V2.5+", size_pt=10.5, color=MUTED_LIGHT, font_en=FONT_MONO, font_cn=FONT_BODY_CN, tracking_pt=0.8, margin=(0.0, 0.0, 0.0, 0.0))
    bw = 4.75
    for num, lbl, ratio, by, pref in [("01", "视线聚焦", 0.90, 2.52, "fn1"), ("02", "层次分明", 0.85, 3.66, "fn2"), ("03", "语义衔接", 0.92, 4.80, "fn3")]:
        s5.add_text(7.15, by, 0.48, 0.34, num, size_pt=15.0, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name=f"!!{pref}_num", margin=(0.0, 0.0, 0.0, 0.0))
        s5.add_text(7.66, by, 3.80, 0.34, lbl, size_pt=15.0, color=INK_DARK, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, bold=True, name=f"!!{pref}_lbl", margin=(0.0, 0.0, 0.0, 0.0))
        s5.add_rect(7.15, by + 0.44, bw, 0.12, fill="E4E4E0", name=f"!!{pref}_trk")
        s5.add_rect(7.15, by + 0.44, bw * ratio, 0.12, fill=INK_DARK, name=f"!!{pref}_fill")
    s5.set_notes("12 个语义元素联动重组演示，零末尾句号、零误差。")

    return deck.save(out_path)


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "demo_v25_preview.pptx"
    saved = build_demo(target)
    print(f"Generated: {saved}")

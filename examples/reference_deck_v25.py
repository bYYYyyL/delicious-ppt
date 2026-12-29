#!/usr/bin/env python3
"""Build v2.5-based Motion-Enriched 22-slide Industrial Editorial PPTX: Zimbabwe Economic History (1980-2024).

Preserves 100% of the approved borderless v2.5 aesthetic & chapter-only giant numerals (01/02/03/04),
while significantly enriching purposeful, semantically unified Morph choreography:
  - 14 rich semantic Morph transitions (3-12 synchronized !! actors per transition; zero random jumps)
  - 5 crisp directional pushes (TOC up, Ch02/03/04 left, 79.6B% peak up) + 1 climax vertical split + 1 closing fade
  - Showpiece motion moments:
      * S01->02->03: Opening dual plates glide in & part like gallery doors while 1980/2008 dock top-left
      * S04->05->06->07: TOC sheet sweeps off as '01' zooms to 265pt -> shrinks to badge -> continuous
        timeline rise & 1997/1998/2000 tick zoom-out!
      * S08->09->10->11: Giant '02' shrinks to badge while '印钞机' glow & cursor lock onto M -> V -> P×Y
      * S13->14: 12 synchronized actors (01/02/03 numerals, titles, tracks, and 8x elongating red->dark bars)
        reorganize live from 3-column collapse into the right-hand dollarization recovery meter!
      * S16->17: 6 trajectory dots rise vertically to plot the 44-year inflation curve live!
      * S19->20->21: 50/50 split unfolds 2024 full-bleed while the -43% proof card glides smoothly in & out
  - Borderless chiaroscuro studio lighting, low-halo native <p:bg> + 4-stop Gaussian spotlights,
    full !!_s{idx}_{id} isolation, zero trailing periods.
"""

from __future__ import annotations

import math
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
    RULE_DARK,
    RULE_LIGHT,
    SUBTLE_LIGHT,
    WHITE,
)

DEFAULT_OUT = "zimbabwe_v25_reference.pptx"

LIGHT_BG_STOPS = [(0.0, "FFFFFF", 1.0), (0.54, "F1F1ED", 1.0), (1.0, "DCDCD5", 1.0)]
DARK_BG_STOPS = [(0.0, "2E2E36", 1.0), (0.50, "151518", 1.0), (1.0, "070709", 1.0)]

CARD_WHITE_STOPS = [(0.0, "FFFFFF", 1.0), (1.0, "F6F6F2", 1.0)]
SLAB_DARK_STOPS = [(0.0, "2C2C34", 1.0), (1.0, "151519", 1.0)]
SLAB_CRIMSON_STOPS = [(0.0, "321D21", 1.0), (1.0, "151215", 1.0)]


def add_pg(slide, num: int, dark: bool = False) -> None:
    slide.add_text(
        11.62, 6.88, 0.78, 0.28,
        f"{num:02d}",
        size_pt=9.0,
        color=MUTED_DARK if dark else MUTED_LIGHT,
        font_en=FONT_MONO, font_cn=FONT_MONO,
        align="r", tracking_pt=0.8,
        margin=(0.0, 0.0, 0.0, 0.0),
    )


def draw_segment(slide, x1: float, y1: float, x2: float, y2: float, color: str, thickness: float = 0.04) -> int:
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy)
    angle = math.degrees(math.atan2(dy, dx))
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    return slide.add_rect(mx - length / 2.0, my - thickness / 2.0, length, thickness, fill=color, rot_deg=angle)


def build_deck(out_path: str = DEFAULT_OUT) -> str:
    deck = Deck(title="津巴布韦经济简史 (1980–2024)", author="delicious-ppt v2.5")

    # =======================================================================
    # Slide 01: Pure Borderless Typographic Cover [DARK]
    # =======================================================================
    s1 = deck.add_slide(bg_color=BG_DARK)
    s1.set_ambient_bg(dark=True, angle_deg=135)
    s1.add_spotlight(3.60, 3.00, 5.20, color=WHITE, alpha=0.09, name="!!spot")
    s1.add_corner_brackets(dark=True, margin=0.52, length=0.85, thickness=0.018, color="4E4E58")

    s1.add_text(
        8.25, 0.90, 4.80, 4.90, "44",
        size_pt=240, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        alpha=0.065, align="r", line_spacing=0.90, margin=(0.0, 0.0, 0.0, 0.0),
    )
    s1.add_text(
        0.95, 1.38, 6.00, 0.30, "MONETARY HISTORY  //  1980–2024",
        size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, margin=(0.0, 0.0, 0.0, 0.0),
    )
    t_en = s1.add_text(
        0.90, 1.72, 11.40, 2.05, "ZIMBABWE",
        size_pt=126, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        line_spacing=0.92, tracking_pt=-1.4, name="!!hero_en", margin=(0.0, 0.0, 0.0, 0.0),
    )
    s1.add_text(
        0.95, 3.82, 9.60, 0.96, "津巴布韦经济简史",
        size_pt=50, color=WHITE, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN,
        bold=True, line_spacing=1.08, name="!!hero_cn", margin=(0.0, 0.0, 0.0, 0.0),
    )
    s1.add_line(0.95, 4.98, 0.95, 0.055, RED, name="!!open_cursor")
    s1.add_text(
        0.95, 5.26, 8.20, 0.48, "四十四年里的六次货币转向",
        size_pt=18, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_EN, font_cn=FONT_LIGHT_CN,
        line_spacing=1.45, margin=(0.0, 0.0, 0.0, 0.0),
    )

    # Off-canvas staging for S02 twin plates & years (exact target dimensions)
    s1.add_gradient_rect(-6.10, 1.48, 5.55, 4.55, SLAB_DARK_STOPS, angle_deg=145, line_color="444450", line_pt=0.75, shadow=(40, 15, 0.48), name="!!s2_plane_l")
    s1.add_text(-5.68, 1.72, 4.70, 1.95, "1980", size_pt=118, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!yr_1980", margin=(0.0, 0.0, 0.0, 0.0))
    s1.add_gradient_rect(13.88, 1.48, 5.55, 4.55, SLAB_CRIMSON_STOPS, angle_deg=145, line_color="5C2E35", line_pt=0.75, shadow=(40, 15, 0.50), name="!!s2_plane_r")
    s1.add_text(14.30, 1.72, 4.70, 1.95, "2008", size_pt=118, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!yr_2008", margin=(0.0, 0.0, 0.0, 0.0))

    s1.add_fade_in(t_en, dur_ms=420, delay_ms=120)
    s1.set_notes("无框暗调海报封面，下一页 ZIMBABWE 上推退场、1980 与 2008 双板同步从左右合拢")

    # =======================================================================
    # Slide 02: 1980 vs 2008 Tonal Planes [DARK | Morph 850ms]
    # =======================================================================
    s2 = deck.add_slide(bg_color=BG_DARK)
    s2.set_ambient_bg(dark=True, angle_deg=135)
    s2.set_morph(dur_ms=850, option="byObject")
    s2.add_spotlight(9.80, 3.20, 4.60, color=RED, alpha=0.095, name="!!spot")

    # ZIMBABWE exits smoothly off-top while CN title shrinks to quiet top-left kicker
    s2.add_text(0.90, -2.50, 11.40, 2.05, "ZIMBABWE", size_pt=126, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.92, tracking_pt=-1.4, name="!!hero_en", margin=(0.0, 0.0, 0.0, 0.0))
    s2.add_text(0.95, 0.66, 4.50, 0.34, "津巴布韦经济简史", size_pt=12, color=MUTED_DARK, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, name="!!hero_cn", margin=(0.0, 0.0, 0.0, 0.0))

    s2.add_gradient_rect(
        0.80, 1.48, 5.55, 4.55, SLAB_DARK_STOPS,
        angle_deg=145, line_color="444450", line_pt=0.75,
        shadow=(40, 15, 0.48), name="!!s2_plane_l",
    )
    s2.add_text(1.22, 1.72, 4.70, 1.95, "1980", size_pt=118, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!yr_1980", margin=(0.0, 0.0, 0.0, 0.0))
    s2.add_text(1.25, 3.82, 4.60, 0.50, "1 ZWD ≈ $1.47", size_pt=23, color=WHITE, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s2.add_text(1.25, 4.44, 4.60, 0.96, "“非洲粮仓”，农工底子完整，\n独立初期本币高于美元", size_pt=14.0, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0))

    s2.add_gradient_rect(
        6.98, 1.48, 5.55, 4.55, SLAB_CRIMSON_STOPS,
        angle_deg=145, line_color="5C2E35", line_pt=0.75,
        shadow=(40, 15, 0.50), name="!!s2_plane_r",
    )
    s2.add_text(7.40, 1.72, 4.70, 1.95, "2008", size_pt=118, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!yr_2008", margin=(0.0, 0.0, 0.0, 0.0))
    s2.add_line(7.43, 3.68, 0.95, 0.055, RED, name="!!open_cursor")
    s2.add_text(7.43, 3.86, 4.60, 0.50, "月通胀 796 亿%", size_pt=23, color=WHITE, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s2.add_text(7.43, 4.48, 4.60, 0.96, "物价每 24.7 小时翻倍，\n百兆纸币买不起单程车票", size_pt=14.0, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s2, 2, dark=True)
    s2.set_notes("冷灰与暗红双板合拢定格，下一页双板像对开门一样向两侧退开，露出无框核心提问")

    # =======================================================================
    # Slide 03: Borderless Core Question Poster [DARK | Morph 820ms]
    # =======================================================================
    s3 = deck.add_slide(bg_color=BG_DARK)
    s3.set_ambient_bg(dark=True, angle_deg=135)
    s3.set_morph(dur_ms=820, option="byObject")
    s3.add_spotlight(5.20, 3.50, 5.40, color=WHITE, alpha=0.095, name="!!spot")

    # Twin plates part cleanly off-left & off-right like gallery doors
    s3.add_gradient_rect(-6.10, 1.48, 5.55, 4.55, SLAB_DARK_STOPS, angle_deg=145, line_color="444450", line_pt=0.75, shadow=(40, 15, 0.48), name="!!s2_plane_l")
    s3.add_gradient_rect(13.88, 1.48, 5.55, 4.55, SLAB_CRIMSON_STOPS, angle_deg=145, line_color="5C2E35", line_pt=0.75, shadow=(40, 15, 0.50), name="!!s2_plane_r")

    s3.add_text(0.95, 0.68, 1.05, 0.42, "1980", size_pt=18, color=MUTED_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!yr_1980", margin=(0.0, 0.0, 0.0, 0.0))
    s3.add_text(2.01, 0.72, 0.36, 0.34, "—", size_pt=13, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s3.add_text(2.38, 0.68, 1.05, 0.42, "2008", size_pt=18, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!yr_2008", margin=(0.0, 0.0, 0.0, 0.0))

    s3.add_text(0.95, 2.38, 10.60, 0.56, "一个底子不差的经济体", size_pt=24, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))
    s3.add_text(0.95, 3.04, 11.40, 1.25, "为什么会走到货币彻底失效？", size_pt=50, color=WHITE, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, line_spacing=1.18, margin=(0.0, 0.0, 0.0, 0.0))
    s3.add_line(0.95, 4.44, 0.95, 0.055, RED, name="!!open_cursor")
    s3.add_text(0.95, 4.80, 9.20, 0.48, "财政失衡、供给塌方与央行印钞三股力量的链式反应", size_pt=15.0, color=MUTED_DARK, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s3, 3, dark=True)
    s3.set_notes("双板向两侧对开退场，年份缩退左上角，无框聚焦全篇核心提问")

    # =======================================================================
    # Slide 04: Editorial TOC (v2.5 Open Paper + Floating Sheet) [LIGHT | Push Up 680ms]
    # =======================================================================
    s4 = deck.add_slide(bg_color=BG_LIGHT)
    s4.set_ambient_bg(dark=False, angle_deg=135)
    s4.set_transition(kind="push", dur_ms=680, direction="u")

    s4.add_text(0.45, 2.25, 3.80, 4.30, "04", size_pt=220, color=INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, alpha=0.055, line_spacing=0.90, margin=(0.0, 0.0, 0.0, 0.0))
    s4.add_text(0.95, 1.12, 2.60, 0.28, "CONTENTS", size_pt=9.5, color=MUTED_LIGHT, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, margin=(0.0, 0.0, 0.0, 0.0))
    s4.add_text(0.95, 1.48, 2.90, 1.05, "目录", size_pt=56, color=INK_DARK, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s4.add_line(0.95, 2.68, 0.72, 0.05, RED)

    s4.add_gradient_rect(
        4.15, 0.96, 8.28, 5.56, CARD_WHITE_STOPS,
        angle_deg=140, line_color="E4E4DE", line_pt=0.75,
        shadow=(38, 14, 0.15), name="!!toc_sheet",
    )
    rows = [
        ("01", "起落转折  1980–2000", "独立起点、财政赤字与土改冲击", True),
        ("02", "恶性通胀  2006–2009", "印钞补赤字、MV = PY 失控与美元化止血", False),
        ("03", "重启与反复  2016–2023", "债券票据、新津元复燃与四十四年周期", False),
        ("04", "黄金锚与启示  2024", "ZiG 五个月贬值 43% 与三条底线", False),
    ]
    ry = 1.38
    for i, (num, title, clue, first) in enumerate(rows):
        if i > 0:
            s4.add_line(4.72, ry - 0.18, 7.14, 0.012, RULE_LIGHT)
        s4.add_text(4.72, ry - 0.04, 0.85, 0.68, num, size_pt=30, color=RED if first else INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!ch_01" if first else None, margin=(0.0, 0.0, 0.0, 0.0))
        s4.add_text(5.66, ry + 0.02, 6.20, 0.44, title, size_pt=20.5, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, name="!!ch_01_t" if first else None, margin=(0.0, 0.0, 0.0, 0.0))
        s4.add_text(5.66, ry + 0.50, 6.20, 0.34, clue, size_pt=12.5, color=MUTED_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))
        ry += 1.24

    add_pg(s4, 4, dark=False)
    s4.set_notes("向上推进切入目录，下一页目录白纸向左滑走、01 直接放大为 265pt 巨型章节数字")

    # =======================================================================
    # Slide 05: CHAPTER 01 TRANSITION POSTER (Giant '01' ONLY here!) [DARK | Morph 860ms]
    # =======================================================================
    s5 = deck.add_slide(bg_color=BG_DARK)
    s5.set_ambient_bg(dark=True, angle_deg=135)
    s5.set_morph(dur_ms=860, option="byObject")
    s5.add_spotlight(9.80, 3.60, 4.80, color=RED, alpha=0.09)

    # TOC sheet sweeps cleanly off-left as '01' magnifies to 265pt on the right
    s5.add_gradient_rect(-8.90, 0.96, 8.28, 5.56, CARD_WHITE_STOPS, angle_deg=140, line_color="E4E4DE", line_pt=0.75, shadow=(38, 14, 0.15), name="!!toc_sheet")

    s5.add_text(
        7.30, 1.25, 5.40, 4.85, "01",
        size_pt=265, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        alpha=0.92, align="r", line_spacing=0.90, name="!!ch_01", margin=(0.0, 0.0, 0.0, 0.0),
    )
    s5.add_text(0.95, 2.02, 5.60, 0.30, "CHAPTER 01  //  1980–2000", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, margin=(0.0, 0.0, 0.0, 0.0))
    s5.add_text(
        0.95, 2.48, 6.10, 1.05, "起落转折  1980–2000",
        size_pt=40, color=WHITE, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN,
        bold=True, line_spacing=1.15, name="!!ch_01_t", margin=(0.0, 0.0, 0.0, 0.0),
    )
    s5.add_line(0.95, 3.74, 1.05, 0.055, RED)
    s5.add_text(
        0.95, 4.12, 6.00, 1.10, "从“非洲粮仓”的高起点，\n走向财政透支与农业供给的双重撕裂",
        size_pt=17.5, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN,
        line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0),
    )

    # Stage S06 bottom timeline cleanly below bottom edge for smooth rise-in
    s5.add_line(0.95, 7.85, 11.40, 0.018, RULE_LIGHT, name="!!tl_line")
    s5.add_ellipse(1.45, 7.86, 0.095, fill=RED, name="!!tl_dot")

    add_pg(s5, 5, dark=True)
    s5.set_notes("目录页退场、01 放大至 265pt，下一页 01 收束回左上角同时底部时间轴平滑升起")

    # =======================================================================
    # Slide 06: 1980 Baseline (v2.5 Clean — NO giant bg numeral!) [LIGHT | Morph 840ms]
    # =======================================================================
    s6 = deck.add_slide(bg_color=BG_LIGHT)
    s6.set_ambient_bg(dark=False, angle_deg=135)
    s6.set_morph(dur_ms=840, option="byObject")

    s6.add_text(0.95, 0.66, 0.68, 0.48, "01", size_pt=24, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!ch_01", margin=(0.0, 0.0, 0.0, 0.0))
    s6.add_text(1.66, 0.70, 5.20, 0.42, "起落转折  1980–2000", size_pt=16, color=MUTED_LIGHT, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, name="!!ch_01_t", margin=(0.0, 0.0, 0.0, 0.0))

    s6.add_gradient_rect(
        0.95, 1.82, 5.55, 3.40, CARD_WHITE_STOPS,
        angle_deg=140, line_color="E4E4DE", line_pt=0.75,
        shadow=(40, 15, 0.16), name="!!s6_card",
    )
    s6.add_text(1.38, 2.28, 4.70, 0.28, "EXCHANGE RATE  //  APRIL 1980", size_pt=9.5, color=MUTED_LIGHT, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.2, margin=(0.0, 0.0, 0.0, 0.0))
    s6.add_text(1.38, 2.74, 4.75, 1.25, "1 ZWD ≈ $1.47", size_pt=64, color=INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, tracking_pt=-0.8, margin=(0.0, 0.0, 0.0, 0.0))
    s6.add_line(1.38, 4.10, 0.85, 0.04, INK_DARK)
    s6.add_text(1.38, 4.32, 4.65, 0.50, "独立初期官方汇率，高于 1 美元", size_pt=13.5, color=MUTED_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))

    s6.add_text(7.20, 2.15, 5.10, 0.44, "商业农业与制造基础", size_pt=22, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s6.add_text(7.20, 2.68, 5.15, 0.88, "烟草与粮食稳定出口创汇，矿业和加工业齐备，\n一度被称为“非洲粮仓”", size_pt=14.0, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0))
    s6.add_text(7.20, 3.88, 5.10, 0.44, "初期通胀可控在 10%–20%", size_pt=22, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s6.add_text(7.20, 4.41, 5.15, 0.88, "社会教育与基础医疗同步扩建，\n财政基本能够覆盖日常开支", size_pt=14.0, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0))

    # Timeline with 1997/1998 ticks on the right half that physically zoom & spread on S07!
    s6.add_line(0.95, 6.12, 11.40, 0.018, RULE_LIGHT, name="!!tl_line")
    s6.add_ellipse(1.45, 6.13, 0.095, fill=RED, name="!!tl_dot")
    s6.add_ellipse(9.50, 6.13, 0.045, fill=MUTED_LIGHT, name="!!tl_t1")
    s6.add_ellipse(10.35, 6.13, 0.045, fill=MUTED_LIGHT, name="!!tl_t2")
    s6.add_text(1.05, 6.28, 0.80, 0.28, "1980", size_pt=10.0, color=INK_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, bold=True, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s6.add_text(11.35, 6.28, 0.95, 0.28, "2000", size_pt=10.0, color=MUTED_LIGHT, font_en=FONT_MONO, font_cn=FONT_MONO, align="r", margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s6, 6, dark=False)
    s6.set_notes("底部时间轴由下升起，右侧 1997/1998 小节点将在下一页随时间轴上移并展开放大")

    # =======================================================================
    # Slide 07: Escalating Timeline Shocks (Timeline Zoom & Spread!) [LIGHT | Morph 840ms]
    # =======================================================================
    s7 = deck.add_slide(bg_color=BG_LIGHT)
    s7.set_ambient_bg(dark=False, angle_deg=135)
    s7.set_morph(dur_ms=840, option="byObject")
    s7.add_spotlight(10.50, 3.60, 3.80, color=RED, alpha=0.065)

    # S06 proof card exits cleanly off-left while timeline zooms into 1997-2000
    s7.add_gradient_rect(-6.20, 1.82, 5.55, 3.40, CARD_WHITE_STOPS, angle_deg=140, line_color="E4E4DE", line_pt=0.75, shadow=(40, 15, 0.16), name="!!s6_card")

    s7.add_text(0.95, 0.66, 9.20, 0.72, "财政与供给的双重撕裂", size_pt=36, color=INK_DARK, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))

    s7.add_line(0.95, 2.26, 11.40, 0.018, RULE_LIGHT, name="!!tl_line")
    s7.add_ellipse(1.65, 2.27, 0.065, fill=MUTED_LIGHT, name="!!tl_t1")
    s7.add_ellipse(5.55, 2.27, 0.065, fill=MUTED_LIGHT, name="!!tl_t2")
    s7.add_ellipse(9.55, 2.27, 0.125, fill=RED, name="!!tl_dot")

    milestones = [
        (0.95, "1997", 42, "预算外退伍补贴", "计划外大额现金支出\n引发抛售，汇率重挫", MUTED_LIGHT, 2.88, 0.78),
        (4.95, "1998", 54, "介入刚果战事", "跨境军费消耗储备，\n财政赤字迅速扩大", INK_DARK, 2.74, 0.96),
        (8.95, "2000", 76, "快速土地改革", "农业产出、出口创汇\n与外资同步骤降", RED, 2.52, 1.18),
    ]
    for mx, yr, ysz, title, desc, clr, ytop, yh in milestones:
        s7.add_text(mx, ytop, 3.55, yh, yr, size_pt=ysz, color=clr, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.95, margin=(0.0, 0.0, 0.0, 0.0))
        s7.add_text(mx, 3.92, 3.35, 0.44, title, size_pt=20, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
        s7.add_text(mx, 4.46, 3.35, 0.96, desc, size_pt=14.0, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.62, margin=(0.0, 0.0, 0.0, 0.0))

    s7.add_text(0.95, 5.96, 10.60, 0.42, "税收萎缩、外债中断、创汇枯竭——财政只剩向央行透支一条路", size_pt=14.0, color=INK_DARK, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s7, 7, dark=False)
    s7.set_notes("时间轴升顶并放大展开 1997/1998/2000 节点，红点直指 2000 危机关口")

    # =======================================================================
    # Slide 08: CHAPTER 02 TRANSITION POSTER (Giant '02' + 印钞机) [DARK | Push Left 700ms]
    # =======================================================================
    s8 = deck.add_slide(bg_color=BG_DARK)
    s8.set_ambient_bg(dark=True, angle_deg=135, accent_tint=True)
    s8.set_transition(kind="push", dur_ms=700, direction="l")
    s8.add_spotlight(3.60, 4.20, 4.50, color=RED, alpha=0.10, name="!!eq_glow")

    s8.add_text(
        7.30, 1.25, 5.40, 4.85, "02",
        size_pt=265, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        alpha=0.92, align="r", line_spacing=0.90, name="!!ch_02", margin=(0.0, 0.0, 0.0, 0.0),
    )
    s8.add_text(0.95, 1.72, 5.80, 0.36, "CHAPTER 02  //  HYPERINFLATION", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, margin=(0.0, 0.0, 0.0, 0.0))
    s8.add_text(0.95, 2.34, 6.05, 1.05, "税收不够，外债借不到，出口断了。\n政府只剩最后一台机器", size_pt=20.5, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.55, margin=(0.0, 0.0, 0.0, 0.0))
    s8.add_text(0.95, 3.60, 5.80, 1.65, "印钞机", size_pt=84, color=RED_BRIGHT, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, line_spacing=1.0, name="!!p8_word", margin=(0.0, 0.0, 0.0, 0.0))
    s8.add_line(0.95, 5.38, 1.05, 0.055, RED, name="!!eq_cursor")

    add_pg(s8, 8, dark=True)
    s8.set_notes("第二章过渡页：265pt 巨型 02 + 印钞机，下一页红光与红线直奔货币供给 M")

    # =======================================================================
    # Slide 09: MV=PY Step 1/3 — Focus M [DARK | Morph 840ms]
    # Exact optical centers: M=2.15, V=4.83, P=7.50, Y=10.10
    # =======================================================================
    s9 = deck.add_slide(bg_color=BG_DARK)
    s9.set_ambient_bg(dark=True, angle_deg=135)
    s9.set_morph(dur_ms=840, option="byObject")
    s9.add_spotlight(2.15, 2.65, 2.50, color=RED, alpha=0.13, name="!!eq_glow")

    # '印钞机' glides smoothly off-left as M takes the spotlight
    s9.add_text(-6.80, 3.60, 5.80, 1.65, "印钞机", size_pt=84, color=RED_BRIGHT, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, line_spacing=1.0, name="!!p8_word", margin=(0.0, 0.0, 0.0, 0.0))

    s9.add_text(0.95, 0.66, 0.48, 0.34, "02", size_pt=14.0, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!ch_02", margin=(0.0, 0.0, 0.0, 0.0))
    s9.add_text(1.48, 0.68, 5.60, 0.30, "//  QUANTITY EQUATION", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.6, margin=(0.0, 0.0, 0.0, 0.0))

    s9.add_text(1.17, 1.48, 1.96, 2.25, "M", size_pt=136, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_m", margin=(0.0, 0.0, 0.0, 0.0))
    s9.add_text(3.18, 2.24, 0.62, 0.96, "×", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s9.add_text(4.03, 2.08, 1.60, 1.32, "V", size_pt=62, color="4E4E56", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_v", margin=(0.0, 0.0, 0.0, 0.0))
    s9.add_text(5.86, 2.24, 0.62, 0.96, "=", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s9.add_text(6.70, 2.08, 1.60, 1.32, "P", size_pt=62, color="4E4E56", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_p", margin=(0.0, 0.0, 0.0, 0.0))
    s9.add_text(8.50, 2.24, 0.60, 0.96, "×", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s9.add_text(9.30, 2.08, 1.60, 1.32, "Y", size_pt=62, color="4E4E56", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_y", margin=(0.0, 0.0, 0.0, 0.0))

    s9.add_line(1.42, 3.84, 1.46, 0.06, RED, name="!!eq_cursor")
    s9.add_text(1.42, 4.46, 9.60, 0.60, "货币供给 M 指数扩张", size_pt=30, color=WHITE, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s9.add_text(1.42, 5.18, 8.80, 0.90, "储备银行直接印钞填补财政与准财政赤字，基础货币供应失去刹车", size_pt=14.5, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s9, 9, dark=True)
    s9.set_notes("02 收束左上角，印钞机左移退场，柔红光与游标同步聚拢锁定 M")

    # =======================================================================
    # Slide 10: MV=PY Step 2/3 — Focus V [DARK | Morph 700ms]
    # =======================================================================
    s10 = deck.add_slide(bg_color=BG_DARK)
    s10.set_ambient_bg(dark=True, angle_deg=135)
    s10.set_morph(dur_ms=700, option="byObject")
    s10.add_spotlight(4.83, 2.65, 2.50, color=RED, alpha=0.13, name="!!eq_glow")

    s10.add_text(0.95, 0.66, 0.48, 0.34, "02", size_pt=14.0, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!ch_02", margin=(0.0, 0.0, 0.0, 0.0))
    s10.add_text(1.48, 0.68, 5.60, 0.30, "//  QUANTITY EQUATION", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.6, margin=(0.0, 0.0, 0.0, 0.0))

    s10.add_text(1.35, 2.08, 1.60, 1.32, "M", size_pt=62, color="4E4E56", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_m", margin=(0.0, 0.0, 0.0, 0.0))
    s10.add_text(3.18, 2.24, 0.62, 0.96, "×", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s10.add_text(3.85, 1.48, 1.96, 2.25, "V", size_pt=136, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_v", margin=(0.0, 0.0, 0.0, 0.0))
    s10.add_text(5.86, 2.24, 0.62, 0.96, "=", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s10.add_text(6.70, 2.08, 1.60, 1.32, "P", size_pt=62, color="4E4E56", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_p", margin=(0.0, 0.0, 0.0, 0.0))
    s10.add_text(8.50, 2.24, 0.60, 0.96, "×", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s10.add_text(9.30, 2.08, 1.60, 1.32, "Y", size_pt=62, color="4E4E56", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_y", margin=(0.0, 0.0, 0.0, 0.0))

    s10.add_line(4.10, 3.84, 1.46, 0.06, RED, name="!!eq_cursor")
    s10.add_text(1.42, 4.46, 9.60, 0.60, "流通速度 V 失控飙升", size_pt=30, color=WHITE, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s10.add_text(1.42, 5.18, 9.10, 0.90, "发薪后几小时内就必须花掉。人人急着把纸币换成粮食或外币，物价每 24.7 小时翻倍", size_pt=14.5, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s10, 10, dark=True)
    s10.set_notes("柔红聚光与游标平滑右移聚焦 V，136pt ↔ 62pt 原位缩放无晃动")

    # =======================================================================
    # Slide 11: MV=PY Step 3/3 — Focus P × Y [DARK | Morph 700ms]
    # =======================================================================
    s11 = deck.add_slide(bg_color=BG_DARK)
    s11.set_ambient_bg(dark=True, angle_deg=135)
    s11.set_morph(dur_ms=700, option="byObject")
    s11.add_spotlight(8.80, 2.65, 2.95, color=RED, alpha=0.13, name="!!eq_glow")

    s11.add_text(0.95, 0.66, 0.48, 0.34, "02", size_pt=14.0, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!ch_02", margin=(0.0, 0.0, 0.0, 0.0))
    s11.add_text(1.48, 0.68, 5.60, 0.30, "//  QUANTITY EQUATION", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.6, margin=(0.0, 0.0, 0.0, 0.0))

    s11.add_text(1.35, 2.08, 1.60, 1.32, "M", size_pt=62, color="4E4E56", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_m", margin=(0.0, 0.0, 0.0, 0.0))
    s11.add_text(3.18, 2.24, 0.62, 0.96, "×", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s11.add_text(4.03, 2.08, 1.60, 1.32, "V", size_pt=62, color="4E4E56", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_v", margin=(0.0, 0.0, 0.0, 0.0))
    s11.add_text(5.86, 2.24, 0.62, 0.96, "=", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s11.add_text(6.52, 1.48, 1.96, 2.25, "P", size_pt=136, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_p", margin=(0.0, 0.0, 0.0, 0.0))
    s11.add_text(8.50, 2.24, 0.60, 0.96, "×", size_pt=40, color="54545E", font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
    s11.add_text(9.12, 1.48, 1.96, 2.25, "Y", size_pt=136, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="ctr", name="!!eq_y", margin=(0.0, 0.0, 0.0, 0.0))

    s11.add_line(6.74, 3.84, 4.12, 0.06, RED, name="!!eq_cursor")
    s11.add_text(1.42, 4.46, 9.60, 0.60, "产出 Y 塌方，物价 P 爆炸", size_pt=30, color=WHITE, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s11.add_text(1.42, 5.18, 9.10, 0.90, "农业与工业停摆造成实物极度短缺。更多的钱追逐更少的货，定价体系彻底失锚", size_pt=14.5, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s11, 11, dark=True)
    s11.set_notes("柔红聚光与游标覆盖 P × Y，准备向上推入 79.6B% 峰值页")

    # =======================================================================
    # Slide 12: 2008 Peak Hero + Obsidian Slab [LIGHT | Push Up 720ms]
    # =======================================================================
    s12 = deck.add_slide(bg_color=BG_LIGHT)
    s12.set_ambient_bg(dark=False, angle_deg=135)
    s12.set_transition(kind="push", dur_ms=720, direction="u")
    s12.add_spotlight(3.60, 3.00, 3.80, color=RED, alpha=0.07)

    s12.add_text(0.90, 1.38, 7.10, 2.55, "79.6B%", size_pt=138, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.92, tracking_pt=-1.8, name="!!peak_num", margin=(0.0, 0.0, 0.0, 0.0))
    s12.add_text(0.98, 4.02, 6.60, 0.56, "2008 年 11 月月度通胀峰值（约 796 亿%）", size_pt=21, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s12.add_text(0.98, 4.68, 6.20, 0.72, "官方停更统计后，学者 Hanke & Kwok\n按两地上市股价隐含汇率测算", size_pt=13.0, color=MUTED_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.55, margin=(0.0, 0.0, 0.0, 0.0))

    s12.add_gradient_rect(
        8.10, 1.18, 4.35, 5.15, SLAB_DARK_STOPS,
        angle_deg=155, line_color="444450", line_pt=0.75,
        shadow=(42, 15, 0.32), name="!!s12_slab",
    )
    facts = [
        ("24.7 h", "物价翻倍周期"),
        ("100 万亿", "最大面额，买不起车票"),
        ("25 个零", "2006–2009 三次改币"),
    ]
    fy = 1.66
    for idx_f, (ftitle, fsub) in enumerate(facts):
        if idx_f > 0:
            s12.add_line(8.56, fy - 0.18, 3.40, 0.012, "3C3C46")
        s12.add_text(8.56, fy, 3.45, 0.68, ftitle, size_pt=36, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
        s12.add_text(8.56, fy + 0.74, 3.45, 0.34, fsub, size_pt=12.5, color=MUTED_DARK, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))
        fy += 1.50

    add_pg(s12, 12, dark=False)
    s12.set_notes("垂直上推亮出 79.6B% 与深炭黑数据碑，下一页黑碑向右滑走、79.6B% 缩退右上角")

    # =======================================================================
    # Slide 13: Three Monetary Functions [LIGHT | Morph 820ms]
    # =======================================================================
    s13 = deck.add_slide(bg_color=BG_LIGHT)
    s13.set_ambient_bg(dark=False, angle_deg=135)
    s13.set_morph(dur_ms=820, option="byObject")

    # S12 dark slab exits cleanly off-right
    s13.add_gradient_rect(13.90, 1.18, 4.35, 5.15, SLAB_DARK_STOPS, angle_deg=155, line_color="444450", line_pt=0.75, shadow=(42, 15, 0.32), name="!!s12_slab")

    s13.add_text(10.20, 0.66, 2.20, 0.44, "79.6B%", size_pt=19, color=MUTED_LIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="r", name="!!peak_num", margin=(0.0, 0.0, 0.0, 0.0))
    s13.add_text(0.95, 0.66, 8.60, 0.72, "三大货币职能同时失灵", size_pt=38, color=INK_DARK, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))

    cw = 3.52
    funcs = [
        (0.95, "01", "交易媒介", "商店拒收津元，日常买卖\n退回以物易物或用美元", 0.12, "fn1"),
        (4.92, "02", "计价单位", "物价按小时跳涨，标价失效，\n企业无法核算成本", 0.06, "fn2"),
        (8.89, "03", "价值储藏", "储蓄与养老金数周蒸发，\n现金迅速被换成实物", 0.03, "fn3"),
    ]
    for x, num, title, desc, ratio, pref in funcs:
        s13.add_gradient_rect(
            x, 1.98, cw, 4.02, CARD_WHITE_STOPS,
            angle_deg=140, line_color="E4E4DE", line_pt=0.75,
            shadow=(38, 14, 0.15),
        )
        s13.add_text(x + 0.34, 2.26, 1.60, 0.88, num, size_pt=50, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name=f"!!{pref}_num", margin=(0.0, 0.0, 0.0, 0.0))
        s13.add_text(x + 0.34, 3.24, cw - 0.68, 0.46, title, size_pt=21, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, name=f"!!{pref}_lbl", margin=(0.0, 0.0, 0.0, 0.0))
        s13.add_text(x + 0.34, 3.80, cw - 0.68, 0.92, desc, size_pt=13.5, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.62, margin=(0.0, 0.0, 0.0, 0.0))
        s13.add_rect(x + 0.34, 5.14, cw - 0.68, 0.12, fill="E4E4E0", name=f"!!{pref}_trk")
        s13.add_rect(x + 0.34, 5.14, (cw - 0.68) * ratio, 0.12, fill=RED, name=f"!!{pref}_fill")
        s13.add_text(x + 0.34, 5.38, cw - 0.68, 0.28, "留存示意", size_pt=10.0, color=MUTED_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s13, 13, dark=False)
    s13.set_notes("下一页 01/02/03 编号、职能标题、底轨与三条短红标尺全部 12 要素联动重组为美元化恢复面板")

    # =======================================================================
    # Slide 14: 2009 Dollarization Recovery (12-Actor Live Reorganization!) [LIGHT | Morph 880ms]
    # =======================================================================
    s14 = deck.add_slide(bg_color=BG_LIGHT)
    s14.set_ambient_bg(dark=False, angle_deg=135)
    s14.set_morph(dur_ms=880, option="byObject")

    s14.add_text(0.95, 1.02, 4.40, 1.50, "2009", size_pt=96, color=INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.95, margin=(0.0, 0.0, 0.0, 0.0))
    s14.add_text(0.95, 2.66, 5.20, 0.58, "放弃本币，强行止血", size_pt=26, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s14.add_text(0.95, 3.60, 5.10, 0.38, "多币种合法化", size_pt=17.5, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s14.add_text(0.95, 4.02, 5.15, 0.80, "停用津元，允许美元与兰特流通，\n恶性通胀迅速回落", size_pt=14.0, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.60, margin=(0.0, 0.0, 0.0, 0.0))
    s14.add_text(0.95, 5.02, 5.10, 0.38, "隐性代价", size_pt=17.5, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s14.add_text(0.95, 5.44, 5.15, 0.80, "央行失去独立利率调节与最后贷款人能力，\n流动性全靠外汇流入", size_pt=14.0, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.60, margin=(0.0, 0.0, 0.0, 0.0))

    s14.add_gradient_rect(
        6.65, 1.38, 5.75, 4.65, CARD_WHITE_STOPS,
        angle_deg=140, line_color="E4E4DE", line_pt=0.75,
        shadow=(40, 15, 0.16),
    )
    s14.add_text(7.15, 1.82, 4.80, 0.34, "三大职能恢复示意  //  2009–2013", size_pt=10.5, color=MUTED_LIGHT, font_en=FONT_MONO, font_cn=FONT_BODY_CN, tracking_pt=0.8, margin=(0.0, 0.0, 0.0, 0.0))
    bw = 4.75
    for num, lbl, ratio, by, pref in [("01", "交易媒介", 0.86, 2.52, "fn1"), ("02", "计价单位", 0.84, 3.66, "fn2"), ("03", "价值储藏", 0.76, 4.80, "fn3")]:
        s14.add_text(7.15, by, 0.48, 0.34, num, size_pt=15.0, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name=f"!!{pref}_num", margin=(0.0, 0.0, 0.0, 0.0))
        s14.add_text(7.66, by, 3.80, 0.34, lbl, size_pt=15.0, color=INK_DARK, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, bold=True, name=f"!!{pref}_lbl", margin=(0.0, 0.0, 0.0, 0.0))
        s14.add_rect(7.15, by + 0.44, bw, 0.12, fill="E4E4E0", name=f"!!{pref}_trk")
        s14.add_rect(7.15, by + 0.44, bw * ratio, 0.12, fill=INK_DARK, name=f"!!{pref}_fill")

    add_pg(s14, 14, dark=False)
    s14.set_notes("12 要素同步从三栏崩溃卡重组为右侧恢复标尺，红条 8 倍右射转黑")

    # =======================================================================
    # Slide 15: CHAPTER 03 TRANSITION POSTER (Giant '03' ONLY here!) [DARK | Push Left 700ms]
    # =======================================================================
    s15 = deck.add_slide(bg_color=BG_DARK)
    s15.set_ambient_bg(dark=True, angle_deg=135)
    s15.set_transition(kind="push", dur_ms=700, direction="l")
    s15.add_spotlight(4.20, 3.60, 5.00, color=WHITE, alpha=0.085)

    s15.add_text(
        7.30, 1.25, 5.40, 4.85, "03",
        size_pt=265, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        alpha=0.88, align="r", line_spacing=0.90, name="!!ch_03", margin=(0.0, 0.0, 0.0, 0.0),
    )
    s15.add_text(0.95, 1.84, 5.80, 0.34, "CHAPTER 03  //  2016–2023", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, name="!!ch3_meta", margin=(0.0, 0.0, 0.0, 0.0))
    s15.add_text(0.95, 2.42, 6.05, 0.56, "美元化止住了通胀，却没补上财政缺口", size_pt=20.0, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))
    s15.add_text(0.95, 3.16, 6.15, 1.48, "当政府想重新拿回发币权，\n历史开始重演", size_pt=36, color=WHITE, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, line_spacing=1.28, name="!!ch3_quote", margin=(0.0, 0.0, 0.0, 0.0))
    s15.add_line(0.95, 4.98, 1.05, 0.055, RED)

    add_pg(s15, 15, dark=True)
    s15.set_notes("第三章过渡页：265pt 巨型 03，下一页 03 收束左上角、副标移至右上角、导语左出")

    # =======================================================================
    # Slide 16: 2016-2023 & Credibility Loop [LIGHT | Morph 840ms]
    # =======================================================================
    s16 = deck.add_slide(bg_color=BG_LIGHT)
    s16.set_ambient_bg(dark=False, angle_deg=135)
    s16.set_morph(dur_ms=840, option="byObject")

    # S15 headline glides cleanly off-left
    s16.add_text(-6.80, 3.16, 6.15, 1.48, "当政府想重新拿回发币权，\n历史开始重演", size_pt=36, color=WHITE, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, line_spacing=1.28, name="!!ch3_quote", margin=(0.0, 0.0, 0.0, 0.0))

    s16.add_text(0.95, 0.76, 0.68, 0.48, "03", size_pt=24, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!ch_03", margin=(0.0, 0.0, 0.0, 0.0))
    s16.add_text(1.66, 0.70, 7.20, 0.64, "本币重启与旧病复发", size_pt=34, color=INK_DARK, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s16.add_text(9.00, 0.86, 3.40, 0.30, "CHAPTER 03  //  2016–2023", size_pt=9.5, color=MUTED_LIGHT, font_en=FONT_MONO, font_cn=FONT_MONO, align="r", tracking_pt=1.4, name="!!ch3_meta", margin=(0.0, 0.0, 0.0, 0.0))

    events = [
        ("2016 债券票据", "美元现钞紧缺，央行发行名义\n1:1 挂钩美元的替代券，很快折价", False, 18.0),
        ("2019 重启新津元 (SI 142)", "6 月取消外币法定交易地位，\n电子余额转为新津元（ZWL）", True, 22.5),
        ("2020–2023 通胀复燃", "储备不足叠加财政扩张，新津元贬值，\n市场再次自发回归美元", False, 18.0),
    ]
    ey = 1.98
    for etitle, edesc, is_act, tsz in events:
        s16.add_rect(0.95, ey + 0.06, 0.06 if is_act else 0.025, 1.00, fill=RED if is_act else RULE_LIGHT)
        s16.add_text(1.24, ey, 5.55, 0.44, etitle, size_pt=tsz, color=RED if is_act else INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
        s16.add_text(1.24, ey + 0.50, 5.55, 0.74, edesc, size_pt=13.5, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.58, margin=(0.0, 0.0, 0.0, 0.0))
        ey += 1.56

    s16.add_gradient_rect(
        7.35, 1.58, 5.05, 4.72, SLAB_DARK_STOPS,
        angle_deg=155, line_color="444450", line_pt=0.75,
        shadow=(42, 15, 0.30), name="!!s16_slab",
    )
    s16.add_text(7.85, 2.02, 4.00, 0.30, "CREDIBILITY LOOP", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.5, margin=(0.0, 0.0, 0.0, 0.0))
    loop_items = [("01", "财政继续扩张", WHITE), ("02", "官方与黑市汇差拉大", RED_BRIGHT), ("03", "居民拒收，自发再美元化", WHITE)]
    ly = 2.66
    for idx_l, (ln, ltxt, lclr) in enumerate(loop_items):
        s16.add_text(7.85, ly, 0.55, 0.42, ln, size_pt=13.5, color=lclr, font_en=FONT_MONO, font_cn=FONT_MONO, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
        s16.add_text(8.46, ly - 0.05, 3.65, 0.46, ltxt, size_pt=18.5, color=lclr, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
        if idx_l < 2:
            s16.add_rect(8.02, ly + 0.54, 0.02, 0.44, fill="464652")
        ly += 1.18

    # Stage 6 tiny trajectory dots off-bottom at exact X coordinates so S17 plots the 44-yr curve live!
    nodes = [
        (2.15, 5.25, "1980", "法币稳健", WHITE, "below"),
        (4.05, 4.30, "2000", "土改冲击", WHITE, "above"),
        (5.95, 2.55, "2008", "796亿%峰值", RED_BRIGHT, "below"),
        (7.85, 5.10, "2009", "美元化止血", WHITE, "below"),
        (9.75, 3.35, "2019", "重启ZWL", RED_BRIGHT, "above"),
        (11.65, 3.92, "2024", "ZiG贬值43%", RED_BRIGHT, "below"),
    ]
    for nx, _, yr, _, clr, _ in nodes:
        r_dot = 0.135 if yr == "2008" else 0.105
        s16.add_ellipse(nx, 7.90, r_dot, fill=clr, line_color=BG_DARK, line_pt=1.5, name=f"!!dot_{yr}")

    add_pg(s16, 16, dark=False)
    s16.set_notes("下一页右侧黑板滑出、6 个年份节点从底端垂直跃升至各自高峰绘出全景曲线")

    # =======================================================================
    # Slide 17: 44-Year Trajectory (Live Rising Curve!) [DARK | Morph 860ms]
    # =======================================================================
    s17 = deck.add_slide(bg_color=BG_DARK)
    s17.set_ambient_bg(dark=True, angle_deg=135, accent_tint=True)
    s17.set_morph(dur_ms=860, option="byObject")
    s17.add_spotlight(5.95, 2.55, 2.80, color=RED, alpha=0.12)

    # S16 right slab glides cleanly off-right
    s17.add_gradient_rect(13.90, 1.58, 5.05, 4.72, SLAB_DARK_STOPS, angle_deg=155, line_color="444450", line_pt=0.75, shadow=(42, 15, 0.30), name="!!s16_slab")

    s17.add_text(0.95, 0.64, 9.80, 0.70, "四十四年六次转向", size_pt=40, color=WHITE, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s17.add_text(0.95, 1.38, 6.20, 0.34, "通胀与信任起伏定性示意（非等比纵轴）", size_pt=12.5, color=MUTED_DARK, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))

    s17.add_line(1.50, 2.55, 10.85, 0.012, RULE_DARK)
    s17.add_text(0.68, 2.41, 0.70, 0.28, "失控", size_pt=10.0, color=MUTED_DARK, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, align="r", margin=(0.0, 0.0, 0.0, 0.0))
    s17.add_line(1.50, 5.25, 10.85, 0.012, RULE_DARK)
    s17.add_text(0.68, 5.11, 0.70, 0.28, "稳定", size_pt=10.0, color=MUTED_DARK, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, align="r", margin=(0.0, 0.0, 0.0, 0.0))

    seg_clrs = [WHITE, RED, WHITE, RED, RED]
    for i in range(len(nodes) - 1):
        draw_segment(s17, nodes[i][0], nodes[i][1], nodes[i + 1][0], nodes[i + 1][1], seg_clrs[i], thickness=0.04)

    for nx, ny, yr, lbl, clr, pos in nodes:
        r_dot = 0.135 if yr == "2008" else 0.105
        s17.add_ellipse(nx, ny, r_dot, fill=clr, line_color=BG_DARK, line_pt=1.5, name=f"!!dot_{yr}")
        if pos == "above":
            s17.add_text(nx - 0.80, ny - 0.78, 1.60, 0.30, yr, size_pt=13.5, color=clr, font_en=FONT_MONO, font_cn=FONT_MONO, bold=True, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
            s17.add_text(nx - 0.85, ny - 0.46, 1.70, 0.28, lbl, size_pt=11.0, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
        else:
            s17.add_text(nx - 0.80, ny + 0.24, 1.60, 0.30, yr, size_pt=13.5, color=clr, font_en=FONT_MONO, font_cn=FONT_MONO, bold=True, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))
            s17.add_text(nx - 0.85, ny + 0.56, 1.70, 0.28, lbl, size_pt=11.0, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, align="ctr", margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s17, 17, dark=True)
    s17.set_notes("6 个历史节点从底部实时升至各自高度，形成无框暗底全景折线")

    # =======================================================================
    # Slide 18: CHAPTER 04 TRANSITION POSTER (Giant '04' ONLY here!) [DARK | Push Left 700ms]
    # =======================================================================
    s18 = deck.add_slide(bg_color=BG_DARK)
    s18.set_ambient_bg(dark=True, angle_deg=135)
    s18.set_transition(kind="push", dur_ms=700, direction="l")
    s18.add_spotlight(9.80, 3.60, 4.80, color=RED, alpha=0.09)

    s18.add_text(
        7.30, 1.25, 5.40, 4.85, "04",
        size_pt=265, color=RED_BRIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN,
        alpha=0.92, align="r", line_spacing=0.90, margin=(0.0, 0.0, 0.0, 0.0),
    )
    s18.add_text(0.95, 2.02, 5.80, 0.30, "CHAPTER 04  //  2024 GOLD-BACKED EXPERIMENT", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.8, margin=(0.0, 0.0, 0.0, 0.0))
    s18.add_text(0.95, 2.48, 6.00, 1.10, "黄金锚与启示", size_pt=50, color=WHITE, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, line_spacing=1.15, margin=(0.0, 0.0, 0.0, 0.0))
    s18.add_line(0.95, 3.82, 1.05, 0.055, RED)
    s18.add_text(
        0.95, 4.20, 6.00, 1.10, "以黄金与外汇背书的新币 ZiG，\n能否打破四十四年的信用魔咒？",
        size_pt=17.5, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN,
        line_spacing=1.65, margin=(0.0, 0.0, 0.0, 0.0),
    )

    add_pg(s18, 18, dark=True)
    s18.set_notes("第四章过渡页：265pt 巨型 04，准备垂直分栏切入 2008 vs 2024")

    # =======================================================================
    # Slide 19: RARE TIER 2 CLIMAX — Lit 50/50 Split [DUAL | Split Vert 700ms]
    # =======================================================================
    s19 = deck.add_slide(bg_color=BG_LIGHT)
    s19.set_transition(kind="split", dur_ms=700, direction="vert")
    s19.add_gradient_rect(0.00, 0.00, 6.667, 7.50, DARK_BG_STOPS, angle_deg=135, name="!!split_dark")
    s19.add_gradient_rect(6.667, 0.00, 6.666, 7.50, LIGHT_BG_STOPS, angle_deg=135, name="!!split_light")

    s19.add_text(0.95, 1.50, 4.60, 1.80, "2008", size_pt=104, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!idx_2008", margin=(0.0, 0.0, 0.0, 0.0))
    s19.add_text(0.98, 3.36, 4.80, 0.46, "ZWD  纯信用法币", size_pt=20, color=RED_BRIGHT, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s19.add_text(0.98, 4.10, 4.80, 1.65, "无实物资产背书\n直接印钞填补赤字\n纸币信用彻底归零", size_pt=15.0, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.82, margin=(0.0, 0.0, 0.0, 0.0))

    s19.add_text(7.62, 1.50, 4.60, 1.80, "2024", size_pt=104, color=INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!idx_2024", margin=(0.0, 0.0, 0.0, 0.0))
    s19.add_text(7.65, 3.36, 4.80, 0.46, "ZiG  黄金与外汇锚", size_pt=20, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
    s19.add_text(7.65, 4.10, 4.80, 1.65, "2024 年 4 月推出新币种\n宣称以黄金与外汇背书\n试图用实物锚重建信任", size_pt=15.0, color=MUTED_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.82, margin=(0.0, 0.0, 0.0, 0.0))

    # Stage S20 -43% card & KPI cleanly off-right so they unfold smoothly with the right panel!
    s19.add_gradient_rect(13.85, 1.56, 5.15, 4.42, CARD_WHITE_STOPS, angle_deg=140, line_color="E4E4DE", line_pt=0.75, shadow=(42, 15, 0.17), name="!!s20_card")
    s19.add_text(14.26, 2.34, 4.45, 2.25, "-43%", size_pt=136, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.92, tracking_pt=-1.8, name="!!zig_kpi", margin=(0.0, 0.0, 0.0, 0.0))

    s19.set_notes("垂直分栏高潮（Split）：2008 暗底 vs 2024 亮底，下一页推走暗半边同时右侧 -43% 浮板滑入")

    # =======================================================================
    # Slide 20: Curtain Unfold — Colossal -43% [LIGHT | Morph 860ms]
    # =======================================================================
    s20 = deck.add_slide(bg_color=BG_LIGHT)
    s20.set_morph(dur_ms=860, option="byObject")
    s20.add_gradient_rect(-6.80, 0.00, 6.67, 7.50, DARK_BG_STOPS, angle_deg=135, name="!!split_dark")
    s20.add_gradient_rect(0.00, 0.00, 13.333, 7.50, LIGHT_BG_STOPS, angle_deg=135, name="!!split_light")
    s20.add_text(-5.85, 1.50, 4.60, 1.80, "2008", size_pt=104, color=WHITE, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!idx_2008", margin=(0.0, 0.0, 0.0, 0.0))

    s20.add_text(0.95, 0.64, 2.20, 0.78, "2024", size_pt=40, color=INK_DARK, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, name="!!idx_2024", margin=(0.0, 0.0, 0.0, 0.0))
    s20.add_text(0.95, 1.98, 5.95, 0.66, "黄金锚的第一次压力测试", size_pt=32, color=INK_DARK, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))

    obs = [
        ("上线五个月，汇差再度拉大", "官方汇率与平行市场迅速脱节"),
        ("储备难以覆盖长期需求", "黄金与外汇规模有限，难对冲换汇压力"),
        ("美元仍主导日常结算", "交易习惯已固化，更名难一步逆转"),
    ]
    oy = 3.04
    for otitle, odesc in obs:
        s20.add_text(0.95, oy, 5.80, 0.42, otitle, size_pt=19, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
        s20.add_text(0.95, oy + 0.46, 5.80, 0.38, odesc, size_pt=13.5, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, margin=(0.0, 0.0, 0.0, 0.0))
        oy += 1.18

    s20.add_gradient_rect(
        7.25, 1.56, 5.15, 4.42, CARD_WHITE_STOPS,
        angle_deg=140, line_color="E4E4DE", line_pt=0.75,
        shadow=(42, 15, 0.17), name="!!s20_card",
    )
    s20.add_text(7.72, 1.98, 4.20, 0.28, "SEPT 2024 OFFICIAL SHIFT", size_pt=9.5, color=MUTED_LIGHT, font_en=FONT_MONO, font_cn=FONT_MONO, tracking_pt=1.2, margin=(0.0, 0.0, 0.0, 0.0))
    s20.add_text(7.66, 2.34, 4.45, 2.25, "-43%", size_pt=136, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.92, tracking_pt=-1.8, name="!!zig_kpi", margin=(0.0, 0.0, 0.0, 0.0))
    s20.add_line(7.72, 4.66, 1.00, 0.05, RED)
    s20.add_text(7.72, 4.92, 4.20, 0.78, "2024 年 9 月一次性下调 ZiG\n官方汇率 43%，向平行市场靠拢", size_pt=13.5, color=MUTED_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, line_spacing=1.58, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s20, 20, dark=False)
    s20.set_notes("左暗板推走、浅底全幅展开同时 -43% 浮雕证明卡自右侧稳稳滑入")

    # =======================================================================
    # Slide 21: Three Macro Lessons [LIGHT | Morph 820ms]
    # =======================================================================
    s21 = deck.add_slide(bg_color=BG_LIGHT)
    s21.set_ambient_bg(dark=False, angle_deg=135)
    s21.set_morph(dur_ms=820, option="byObject")

    # -43% card & KPI glide cleanly off-right
    s21.add_gradient_rect(13.85, 1.56, 5.15, 4.42, CARD_WHITE_STOPS, angle_deg=140, line_color="E4E4DE", line_pt=0.75, shadow=(42, 15, 0.17), name="!!s20_card")
    s21.add_text(14.26, 2.34, 4.45, 2.25, "-43%", size_pt=136, color=RED, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.92, tracking_pt=-1.8, name="!!zig_kpi", margin=(0.0, 0.0, 0.0, 0.0))

    s21.add_text(10.80, 0.68, 1.60, 0.42, "2024", size_pt=18, color=MUTED_LIGHT, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, align="r", name="!!idx_2024", margin=(0.0, 0.0, 0.0, 0.0))
    s21.add_text(0.95, 0.64, 9.20, 0.72, "津巴布韦留下的三条底线", size_pt=38, color=INK_DARK, font_en=FONT_DISPLAY_CN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))

    lessons = [
        (0.95, "01", "财政纪律是底线", "当央行被迫替政府赤字买单，\n换币、删零和限价\n都挡不住通胀", RED),
        (4.92, "02", "真实产出撑起购买力", "农业与制造供给断档后，\n商品稀缺会把每一次\n货币扩张成倍放大", INK_DARK),
        (8.89, "03", "信用比名称更难重建", "经历过储蓄清零的社会，\n哪怕新币挂钩黄金，\n也要多年克制换回信任", INK_DARK),
    ]
    for x, num, title, desc, nclr in lessons:
        s21.add_gradient_rect(
            x, 1.98, 3.52, 4.05, CARD_WHITE_STOPS,
            angle_deg=140, line_color="E4E4DE", line_pt=0.75,
            shadow=(38, 14, 0.15),
        )
        s21.add_text(x + 0.34, 2.26, 1.95, 1.28, num, size_pt=78, color=nclr, font_en=FONT_DISPLAY_EN, font_cn=FONT_DISPLAY_EN, line_spacing=0.92, margin=(0.0, 0.0, 0.0, 0.0))
        s21.add_text(x + 0.34, 3.72, 2.86, 0.46, title, size_pt=20.5, color=INK_DARK, font_en=FONT_CONDENSED_EN, font_cn=FONT_DISPLAY_CN, bold=True, margin=(0.0, 0.0, 0.0, 0.0))
        s21.add_text(x + 0.34, 4.30, 2.86, 1.32, desc, size_pt=13.5, color=MUTED_LIGHT, font_en=FONT_BODY_CN, font_cn=FONT_BODY_CN, line_spacing=1.66, margin=(0.0, 0.0, 0.0, 0.0))

    add_pg(s21, 21, dark=False)
    s21.set_notes("-43% 证明卡向右平稳退场，2024 缩退右上角，三张底线卡清晰落位")

    # =======================================================================
    # Slide 22: Pure Borderless Closing Poster [DARK | Fade 680ms + Gentle Fade-In]
    # =======================================================================
    s22 = deck.add_slide(bg_color=BG_DARK)
    s22.set_ambient_bg(dark=True, angle_deg=135)
    s22.set_transition(kind="fade", dur_ms=680)
    s22.add_spotlight(4.60, 3.50, 5.20, color=WHITE, alpha=0.09)
    s22.add_corner_brackets(dark=True, margin=0.52, length=0.85, thickness=0.018, color="4E4E58")

    s22.add_text(1.10, 2.40, 10.60, 0.56, "货币的锚从来不在纸面承诺里", size_pt=24, color=SUBTLE_LIGHT, font_en=FONT_LIGHT_CN, font_cn=FONT_LIGHT_CN, margin=(0.0, 0.0, 0.0, 0.0))
    t_end = s22.add_rich_text(
        1.10, 3.12, 11.30, 1.75,
        [
            {"align": "l", "line_spacing": 1.24, "runs": [
                {"text": "而在 ", "size_pt": 46, "color": WHITE, "font_en": FONT_DISPLAY_CN, "font_cn": FONT_DISPLAY_CN, "bold": True},
                {"text": "财政克制、真实产出", "size_pt": 46, "color": RED_BRIGHT, "font_en": FONT_DISPLAY_CN, "font_cn": FONT_DISPLAY_CN, "bold": True},
            ]},
            {"align": "l", "line_spacing": 1.24, "runs": [
                {"text": "与可验证的信用", "size_pt": 46, "color": RED_BRIGHT, "font_en": FONT_DISPLAY_CN, "font_cn": FONT_DISPLAY_CN, "bold": True},
                {"text": " 里", "size_pt": 46, "color": WHITE, "font_en": FONT_DISPLAY_CN, "font_cn": FONT_DISPLAY_CN, "bold": True},
            ]},
        ],
        margin=(0.0, 0.0, 0.0, 0.0),
    )
    s22.add_line(1.10, 5.10, 0.95, 0.055, RED)
    s22.add_text(1.10, 6.24, 10.80, 0.34, "Sources: Hanke & Kwok (2009), IMF, Reserve Bank of Zimbabwe, World Bank", size_pt=9.5, color=MUTED_DARK, font_en=FONT_MONO, font_cn=FONT_BODY_CN, tracking_pt=0.4, margin=(0.0, 0.0, 0.0, 0.0))

    s22.add_fade_in(t_end, dur_ms=480, delay_ms=160)
    s22.set_notes("无框暗底封底，红白结语柔和浮现收束全篇")

    return deck.save(out_path)


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUT
    saved = build_deck(target)
    print(f"Built v2.5 reference {saved} ({os.path.getsize(saved):,} bytes)")

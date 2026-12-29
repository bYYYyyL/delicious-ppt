#!/usr/bin/env python3
"""Zero-dependency OOXML (.pptx) generator and validator for delicious-ppt.

Uses only the Python 3 standard library. Emits 16:9 widescreen (13.333 x 7.500 in)
decks with strict 0px corners, monochrome + surgical signal-red tokens, exact
Latin + East Asian font pairing, p159:morph (byObject) transitions with fade
fallback, restrained presetID=10 Fade animations, and speaker notes.

CLI validation:
    python ppt_engine.py --validate path/to/deck.pptx
"""

from __future__ import annotations

import argparse
import datetime as _dt
import html as _html
import math
import os
import posixpath
import re
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile
from typing import Dict, List, Optional, Sequence, Tuple

# ---------------------------------------------------------------------------
# Design Tokens (Industrial Editorial Monochrome + Signal Red)
# ---------------------------------------------------------------------------

EMU_PER_INCH = 914400
SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.500
SLIDE_W_EMU = 12192000  # exact 13.333333 in
SLIDE_H_EMU = 6858000   # exact 7.500 in

# Color tokens (v2 calm 60-30-10 neutral monochrome + surgical crimson)
BG_DARK = "161618"
BG_LIGHT = "F4F4F2"
SURFACE_DARK = "0F0F11"
SURFACE_DARK_2 = "1C1C1F"
WHITE = "FFFFFF"
INK_DARK = "1F1F22"
INK_PURE = "000000"
MUTED_LIGHT = "5C5C62"
MUTED_DARK = "9A9AA0"
SUBTLE_LIGHT = "C8C8CC"
RULE_LIGHT = "D4D4D0"
RULE_DARK = "343438"
RULE_DARK_ALT = "3A3A3F"
GRID_LIGHT = "E6E6E3"
GRID_DARK = "222226"
RED = "C8232C"
RED_BRIGHT = "E53935"

# Verified Windows fonts & fallbacks
FONT_DISPLAY_EN = "Impact"
FONT_CONDENSED_EN = "Bahnschrift SemiBold Condensed"
FONT_DISPLAY_CN = "Noto Sans SC Black"
FONT_BODY_CN = "Noto Sans SC"
FONT_LIGHT_CN = "Noto Sans SC Light"
FONT_LIGHT_EN = "Bahnschrift Light"
FONT_BODY_FALLBACK = "Microsoft YaHei"
FONT_MONO = "Consolas"

BANNED_FONTS = {
    "stxinwei",
    "华文新魏",
    "stzhongsong",
    "华文中宋",
    "simsun",
    "nsimsun",
    "宋体",
    "新宋体",
    "kaiti",
    "楷体",
    "fangsong",
    "仿宋",
    "comic sans ms",
    "papyrus",
    "brush script mt",
}

RED_HEXES = {RED.upper(), RED_BRIGHT.upper(), "C00000", "FF0000", "D92D20", "FF453A"}

# XML Namespaces
NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
NS_P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

BASE_TEMPLATE_PATH = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "resources", "base_template.pptx")
)

_POLY_PRST_MAP = {
    3: "triangle",
    4: "diamond",
    5: "pentagon",
    6: "hexagon",
    8: "octagon",
    10: "decagon",
    12: "dodecagon",
}


def _in(val: float) -> int:
    return int(round(val * EMU_PER_INCH))


def _hex(color: str) -> str:
    c = color.strip().lstrip("#").upper()
    if not re.fullmatch(r"[0-9A-F]{6}", c):
        raise ValueError(f"Invalid hex color: {color!r}")
    return c


def _esc(text: str) -> str:
    return _html.escape(text, quote=True)


def _srgb_xml(color: str, alpha: Optional[float] = None) -> str:
    c = _hex(color)
    if alpha is not None:
        pct = max(0, min(100000, int(round(alpha * 100000))))
        return f'<a:srgbClr val="{c}"><a:alpha val="{pct}"/></a:srgbClr>'
    return f'<a:srgbClr val="{c}"/>'


def _contains_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" or "\u3000" <= ch <= "\u303f" for ch in text)


def _image_dimensions(path: str) -> Tuple[int, int, str]:
    """Return (width_px, height_px, ext) for PNG or JPEG using stdlib only."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return w, h, "png"
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5 : i + 9])
                return w, h, "jpeg"
            if marker in (0xD8, 0xD9) or (0xD0 <= marker <= 0xD7):
                i += 2
                continue
            seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
            i += 2 + seg_len
        return 1920, 1080, "jpeg"
    raise ValueError(f"Unsupported image format (only PNG/JPEG): {path}")


# ---------------------------------------------------------------------------
# Slide Builder
# ---------------------------------------------------------------------------


class Slide:
    """Represents a single 16:9 slide with sharp geometric primitives & Morph."""

    def __init__(self, deck: "Deck", index: int, bg_color: str = BG_LIGHT) -> None:
        self.deck = deck
        self.index = index
        self.bg_color = _hex(bg_color)
        self._bg_grad_xml: Optional[str] = None
        self._next_spid = 2  # id=1 is reserved for root nvGrpSpPr
        self._shapes_xml: List[str] = []
        self._transition_xml: str = ""
        self._is_morph: bool = False
        self._fade_anims: List[Tuple[int, int, int, bool]] = []  # (spid, dur_ms, delay_ms, on_click)
        self._rels: List[Tuple[str, str, str]] = []  # (rId, type, target)
        self._next_rid = 2  # rId1 reserved for slideLayout1.xml
        self.notes_text: str = ""

    def _alloc_spid(self) -> int:
        spid = self._next_spid
        self._next_spid += 1
        return spid

    def _alloc_rid(self) -> str:
        rid = f"rId{self._next_rid}"
        self._next_rid += 1
        return rid

    def _resolve_name(self, name: Optional[str], fallback_prefix: str, spid: int) -> str:
        """Keep explicit '!!' names for deliberate semantic Morph actors; isolate all other
        shapes per slide so PowerPoint never creates random unintended shape or line morphs."""
        if name and name.startswith("!!"):
            return _esc(name)
        return _esc(f"!!_s{self.index}_{spid}")

    def _build_grad_xml(self, stops: Sequence[Tuple[float, str, float]], angle_deg: float = 135.0, radial: bool = False) -> str:
        gs_items = []
        for pos, clr, alpha in sorted(stops, key=lambda t: t[0]):
            pos_val = max(0, min(100000, int(round(float(pos) * 100000))))
            gs_items.append(f'<a:gs pos="{pos_val}">{_srgb_xml(clr, float(alpha))}</a:gs>')
        if radial:
            shape_xml = '<a:path path="circle"><a:fillToRect l="50000" t="50000" r="50000" b="50000"/></a:path>'
        else:
            ang = int(round((angle_deg % 360.0) * 60000))
            shape_xml = f'<a:lin ang="{ang}" scaled="1"/>'
        return f'<a:gradFill><a:gsLst>{"".join(gs_items)}</a:gsLst>{shape_xml}</a:gradFill>'

    def set_gradient_bg(self, stops: Sequence[Tuple[float, str, float]], angle_deg: float = 135.0, radial: bool = False) -> "Slide":
        """Render studio lighting gradient directly inside native <p:bg> to eliminate Morph bg halos."""
        self._bg_grad_xml = self._build_grad_xml(stops, angle_deg=angle_deg, radial=radial)
        return self

    def set_ambient_bg(self, dark: bool = True, angle_deg: float = 135.0, accent_tint: bool = False) -> "Slide":
        """Native <p:bg> high-relief directional monochrome studio wash (zero floating <p:sp> halo)."""
        if dark:
            if accent_tint:
                stops = [(0.0, "361C21", 1.0), (0.48, "141216", 1.0), (1.0, "070709", 1.0)]
            else:
                stops = [(0.0, "2E2E36", 1.0), (0.50, "151518", 1.0), (1.0, "070709", 1.0)]
        else:
            stops = [(0.0, "FFFFFF", 1.0), (0.54, "F1F1ED", 1.0), (1.0, "DCDCD5", 1.0)]
        return self.set_gradient_bg(stops, angle_deg=angle_deg, radial=False)

    # --- Transitions & Notes ------------------------------------------------

    def set_morph(self, dur_ms: int = 850, option: str = "byObject") -> "Slide":
        """Set native PowerPoint Morph transition with fade fallback."""
        spd = "slow" if dur_ms >= 800 else "med"
        dur_ms = max(250, min(5000, int(dur_ms)))
        opt = option if option in ("byObject", "byWord", "byChar") else "byObject"
        self._is_morph = True
        self._transition_xml = (
            '<mc:AlternateContent>'
            '<mc:Choice Requires="p159">'
            f'<p:transition spd="{spd}" p14:dur="{dur_ms}">'
            f'<p159:morph option="{opt}"/>'
            '</p:transition>'
            '</mc:Choice>'
            '<mc:Fallback>'
            '<p:transition spd="med"><p:fade/></p:transition>'
            '</mc:Fallback>'
            '</mc:AlternateContent>'
        )
        return self

    def set_transition(self, kind: str = "fade", dur_ms: int = 650, direction: str = "u") -> "Slide":
        """Set a restrained non-Morph transition: fade, push, or split."""
        spd = "slow" if dur_ms >= 850 else ("med" if dur_ms >= 500 else "fast")
        if kind == "push":
            d = direction if direction in ("l", "r", "u", "d") else "u"
            inner = f'<p:push dir="{d}"/>'
        elif kind == "split":
            orient = "vert" if direction in ("v", "vert", "l", "r") else "horz"
            inner = f'<p:split orient="{orient}"/>'
        else:
            inner = "<p:fade/>"
        self._is_morph = False
        self._transition_xml = f'<p:transition spd="{spd}">{inner}</p:transition>'
        return self

    def set_notes(self, text: str) -> "Slide":
        self.notes_text = text.strip()
        return self

    def add_fade_in(self, spid: int, dur_ms: int = 420, delay_ms: int = 180, on_click: bool = False) -> "Slide":
        """Register a restrained Fade entrance (presetID=10) for a shape."""
        self._fade_anims.append((int(spid), max(120, int(dur_ms)), max(0, int(delay_ms)), bool(on_click)))
        return self

    # --- Low-level Shape Primitives ----------------------------------------

    def _shadow_xml(self, shadow: Optional[Tuple[float, float, float]]) -> str:
        """Build ultra-soft diffused contact shadow (blur_pt, dist_pt, alpha)."""
        if not shadow:
            return ""
        blur_pt, dist_pt, alpha = shadow
        blur_emu = max(0, int(round(float(blur_pt) * 12700)))
        dist_emu = max(0, int(round(float(dist_pt) * 12700)))
        return (
            f'<a:effectLst>'
            f'<a:outerShdw blurRad="{blur_emu}" dist="{dist_emu}" dir="5400000" rotWithShape="0">'
            f'{_srgb_xml("000000", float(alpha))}'
            f'</a:outerShdw>'
            f'</a:effectLst>'
        )

    def add_rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: Optional[str] = None,
        line_color: Optional[str] = None,
        line_pt: float = 1.0,
        name: Optional[str] = None,
        rot_deg: float = 0.0,
        alpha: Optional[float] = None,
        shadow: Optional[Tuple[float, float, float]] = None,
    ) -> int:
        spid = self._alloc_spid()
        sp_name = self._resolve_name(name, "Rect", spid)
        rot_mod = rot_deg % 360.0
        rot_attr = f' rot="{int(round(rot_mod * 60000))}"' if rot_mod else ""
        fill_xml = f"<a:solidFill>{_srgb_xml(fill, alpha)}</a:solidFill>" if fill else "<a:noFill/>"
        if line_color:
            lw = int(round(line_pt * 12700))
            ln_xml = f'<a:ln w="{lw}"><a:solidFill>{_srgb_xml(line_color)}</a:solidFill></a:ln>'
        else:
            ln_xml = "<a:ln><a:noFill/></a:ln>"
        eff_xml = self._shadow_xml(shadow)

        # OOXML spPr strict order: xfrm -> prstGeom -> fill -> ln -> effectLst
        xml = (
            f'<p:sp>'
            f'<p:nvSpPr>'
            f'<p:cNvPr id="{spid}" name="{sp_name}"/>'
            f'<p:cNvSpPr/>'
            f'<p:nvPr/>'
            f'</p:nvSpPr>'
            f'<p:spPr>'
            f'<a:xfrm{rot_attr}><a:off x="{_in(x)}" y="{_in(y)}"/><a:ext cx="{_in(w)}" cy="{_in(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'{fill_xml}'
            f'{ln_xml}'
            f'{eff_xml}'
            f'</p:spPr>'
            f'<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="zh-CN"/></a:p></p:txBody>'
            f'</p:sp>'
        )
        self._shapes_xml.append(xml)
        return spid

    def add_gradient_rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        stops: Sequence[Tuple[float, str, float]],
        angle_deg: float = 135.0,
        radial: bool = False,
        name: Optional[str] = None,
        line_color: Optional[str] = None,
        line_pt: float = 0.75,
        rot_deg: float = 0.0,
        shadow: Optional[Tuple[float, float, float]] = None,
    ) -> int:
        """Draw a rectangle with linear or radial studio gradient fill, optional rotation, rim border & shadow."""
        spid = self._alloc_spid()
        sp_name = self._resolve_name(name, "Grad", spid)
        rot_mod = rot_deg % 360.0
        rot_attr = f' rot="{int(round(rot_mod * 60000))}"' if rot_mod else ""
        grad_xml = self._build_grad_xml(stops, angle_deg=angle_deg, radial=radial)
        if line_color:
            lw = int(round(line_pt * 12700))
            ln_xml = f'<a:ln w="{lw}"><a:solidFill>{_srgb_xml(line_color)}</a:solidFill></a:ln>'
        else:
            ln_xml = "<a:ln><a:noFill/></a:ln>"
        eff_xml = self._shadow_xml(shadow)

        # OOXML spPr strict order: xfrm -> prstGeom -> gradFill -> ln -> effectLst
        xml = (
            f'<p:sp>'
            f'<p:nvSpPr><p:cNvPr id="{spid}" name="{sp_name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>'
            f'<a:xfrm{rot_attr}><a:off x="{_in(x)}" y="{_in(y)}"/><a:ext cx="{_in(w)}" cy="{_in(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'{grad_xml}'
            f'{ln_xml}'
            f'{eff_xml}'
            f'</p:spPr>'
            f'<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="zh-CN"/></a:p></p:txBody>'
            f'</p:sp>'
        )
        self._shapes_xml.append(xml)
        return spid

    def add_ambient_bg(self, dark: bool = True, angle_deg: float = 135.0, accent_tint: bool = False, name: Optional[str] = None) -> int:
        """Redirect to native <p:bg> studio gradient wash so Morph transitions minimize background halos."""
        self.set_ambient_bg(dark=dark, angle_deg=angle_deg, accent_tint=accent_tint)
        return 0

    def add_spotlight(
        self,
        cx: float,
        cy: float,
        radius: float,
        color: str = WHITE,
        alpha: float = 0.08,
        name: Optional[str] = None,
    ) -> int:
        """Ultra-soft 4-stop Gaussian radial spotlight pool (fades cleanly before bounding edge)."""
        stops = [
            (0.0, color, alpha),
            (0.35, color, alpha * 0.42),
            (0.68, color, alpha * 0.10),
            (1.0, color, 0.0),
        ]
        return self.add_gradient_rect(
            cx - radius, cy - radius, radius * 2.0, radius * 2.0,
            stops, radial=True, name=name or "spotlight",
        )

    def add_line(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        color: str,
        name: Optional[str] = None,
        alpha: Optional[float] = None,
        rot_deg: float = 0.0,
    ) -> int:
        """Draw a hairline rule as a thin rect so PowerPoint Morph interpolates cleanly."""
        return self.add_rect(x, y, w, h, fill=color, line_color=None, name=name, rot_deg=rot_deg, alpha=alpha)

    def add_ellipse(
        self,
        cx: float,
        cy: float,
        rx: float,
        ry: Optional[float] = None,
        fill: Optional[str] = None,
        line_color: Optional[str] = None,
        line_pt: float = 1.0,
        rot_deg: float = 0.0,
        name: Optional[str] = None,
        alpha: Optional[float] = None,
        shadow: Optional[Tuple[float, float, float]] = None,
    ) -> int:
        ry = rx if ry is None else ry
        spid = self._alloc_spid()
        sp_name = self._resolve_name(name, "Ellipse", spid)
        rot_mod = rot_deg % 360.0
        rot_attr = f' rot="{int(round(rot_mod * 60000))}"' if rot_mod else ""
        fill_xml = f"<a:solidFill>{_srgb_xml(fill, alpha)}</a:solidFill>" if fill else "<a:noFill/>"
        if line_color:
            lw = int(round(line_pt * 12700))
            ln_xml = f'<a:ln w="{lw}"><a:solidFill>{_srgb_xml(line_color, alpha)}</a:solidFill></a:ln>'
        else:
            ln_xml = "<a:ln><a:noFill/></a:ln>"
        eff_xml = self._shadow_xml(shadow)
        xml = (
            f'<p:sp>'
            f'<p:nvSpPr><p:cNvPr id="{spid}" name="{sp_name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>'
            f'<a:xfrm{rot_attr}><a:off x="{_in(cx - rx)}" y="{_in(cy - ry)}"/><a:ext cx="{_in(rx * 2)}" cy="{_in(ry * 2)}"/></a:xfrm>'
            f'<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom>'
            f'{fill_xml}{ln_xml}{eff_xml}'
            f'</p:spPr>'
            f'<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="zh-CN"/></a:p></p:txBody>'
            f'</p:sp>'
        )
        self._shapes_xml.append(xml)
        return spid

    def add_shape(
        self,
        prst: str,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: Optional[str] = None,
        line_color: Optional[str] = None,
        line_pt: float = 1.0,
        rot_deg: float = 0.0,
        alpha: Optional[float] = None,
        adj: Optional[Dict[str, int]] = None,
        shadow: Optional[Tuple[float, float, float]] = None,
        name: Optional[str] = None,
    ) -> int:
        """Draw any native OOXML preset shape (donut, blockArc, pie, frame, rtTriangle, parallelogram, etc.)."""
        spid = self._alloc_spid()
        sp_name = self._resolve_name(name, f"Shape_{prst}", spid)
        rot_mod = rot_deg % 360.0
        rot_attr = f' rot="{int(round(rot_mod * 60000))}"' if rot_mod else ""
        if adj:
            gd_xml = "".join(f'<a:gd name="{_esc(k)}" fmla="val {int(v)}"/>' for k, v in adj.items())
            av_xml = f"<a:avLst>{gd_xml}</a:avLst>"
        else:
            av_xml = "<a:avLst/>"
        fill_xml = f"<a:solidFill>{_srgb_xml(fill, alpha)}</a:solidFill>" if fill else "<a:noFill/>"
        if line_color:
            lw = int(round(line_pt * 12700))
            ln_xml = f'<a:ln w="{lw}"><a:solidFill>{_srgb_xml(line_color, alpha)}</a:solidFill></a:ln>'
        else:
            ln_xml = "<a:ln><a:noFill/></a:ln>"
        eff_xml = self._shadow_xml(shadow)
        xml = (
            f'<p:sp>'
            f'<p:nvSpPr><p:cNvPr id="{spid}" name="{sp_name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>'
            f'<a:xfrm{rot_attr}><a:off x="{_in(x)}" y="{_in(y)}"/><a:ext cx="{_in(w)}" cy="{_in(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{_esc(prst)}">{av_xml}</a:prstGeom>'
            f'{fill_xml}{ln_xml}{eff_xml}'
            f'</p:spPr>'
            f'<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="zh-CN"/></a:p></p:txBody>'
            f'</p:sp>'
        )
        self._shapes_xml.append(xml)
        return spid

    def add_polygon(
        self,
        cx: float,
        cy: float,
        radius: float,
        sides: int = 8,
        fill: Optional[str] = None,
        line_color: Optional[str] = None,
        line_pt: float = 1.0,
        rot_deg: float = 0.0,
        name: Optional[str] = None,
        alpha: Optional[float] = None,
    ) -> int:
        """Draw a regular n-gon using native PowerPoint preset geometry."""
        sides = max(3, int(sides))
        prst = _POLY_PRST_MAP.get(sides, "octagon")
        spid = self._alloc_spid()
        sp_name = self._resolve_name(name, f"Poly{sides}", spid)
        rot_mod = rot_deg % 360.0
        rot_attr = f' rot="{int(round(rot_mod * 60000))}"' if rot_mod else ""
        fill_xml = f"<a:solidFill>{_srgb_xml(fill, alpha)}</a:solidFill>" if fill else "<a:noFill/>"
        if line_color:
            lw = int(round(line_pt * 12700))
            ln_xml = f'<a:ln w="{lw}"><a:solidFill>{_srgb_xml(line_color, alpha)}</a:solidFill></a:ln>'
        else:
            ln_xml = "<a:ln><a:noFill/></a:ln>"

        xml = (
            f'<p:sp>'
            f'<p:nvSpPr><p:cNvPr id="{spid}" name="{sp_name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>'
            f'<a:xfrm{rot_attr}><a:off x="{_in(cx - radius)}" y="{_in(cy - radius)}"/><a:ext cx="{_in(radius * 2)}" cy="{_in(radius * 2)}"/></a:xfrm>'
            f'<a:prstGeom prst="{prst}"><a:avLst/></a:prstGeom>'
            f'{fill_xml}{ln_xml}'
            f'</p:spPr>'
            f'<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="zh-CN"/></a:p></p:txBody>'
            f'</p:sp>'
        )
        self._shapes_xml.append(xml)
        return spid

    # --- Structural & Editorial Motifs -------------------------------------

    def add_concentric_polygons(
        self,
        cx: float,
        cy: float,
        outer_r: float,
        rings: int = 5,
        sides: int = 8,
        core_fill: str = RED,
        ring_color: str = RULE_DARK,
        rot_deg: float = 0.0,
        name_prefix: str = "!!geo",
    ) -> List[int]:
        """Website-inspired concentric geometric wireframe rings + solid core."""
        ids: List[int] = []
        core_r = outer_r * 0.34
        for i in range(rings):
            t = i / max(1, rings - 1)
            r = outer_r - t * (outer_r - core_r * 1.24)
            ring_alpha = 0.25 + 0.55 * t
            ids.append(
                self.add_polygon(
                    cx,
                    cy,
                    r,
                    sides=sides,
                    fill=None,
                    line_color=ring_color,
                    line_pt=0.9,
                    rot_deg=rot_deg,
                    name=f"{name_prefix}_ring_{i}",
                    alpha=ring_alpha,
                )
            )
        ids.append(
            self.add_polygon(
                cx,
                cy,
                core_r,
                sides=sides,
                fill=core_fill,
                line_color=None,
                rot_deg=rot_deg,
                name=f"{name_prefix}_core",
            )
        )
        return ids

    def add_bg_grid(
        self,
        step_in: float = 0.50,
        dark: bool = False,
        x0: float = 0.0,
        y0: float = 0.0,
        w: float = SLIDE_W_IN,
        h: float = SLIDE_H_IN,
        line_color: Optional[str] = None,
        thickness: float = 0.008,
    ) -> None:
        """Render a subtle Swiss architectural hairline mesh."""
        clr = line_color or (GRID_DARK if dark else GRID_LIGHT)
        x = x0 + step_in
        while x < x0 + w - 0.01:
            self.add_line(x, y0, thickness, h, clr, name=f"grid_v_{x:.2f}")
            x += step_in
        y = y0 + step_in
        while y < y0 + h - 0.01:
            self.add_line(x0, y, w, thickness, clr, name=f"grid_h_{y:.2f}")
            y += step_in

    def add_corner_brackets(
        self,
        dark: bool = True,
        margin: float = 0.52,
        length: float = 0.95,
        thickness: float = 0.02,
        color: Optional[str] = None,
    ) -> None:
        """Signature blueprint L-registration marks at top-right & bottom-left."""
        clr = color or (WHITE if dark else INK_DARK)
        # Top-right L
        self.add_line(SLIDE_W_IN - margin - length, margin, length, thickness, clr, name="brk_tr_h")
        self.add_line(SLIDE_W_IN - margin - thickness, margin, thickness, length, clr, name="brk_tr_v")
        # Bottom-left L
        self.add_line(margin, SLIDE_H_IN - margin - thickness, length, thickness, clr, name="brk_bl_h")
        self.add_line(margin, SLIDE_H_IN - margin - length, thickness, length, clr, name="brk_bl_v")

    # --- Typography ---------------------------------------------------------

    def _build_run_xml(
        self,
        text: str,
        size_pt: float,
        color: str,
        font_en: str,
        font_cn: str,
        bold: bool = False,
        italic: bool = False,
        tracking_pt: float = 0.0,
        alpha: Optional[float] = None,
    ) -> str:
        sz = int(round(size_pt * 100))
        b_attr = ' b="1"' if bold else ' b="0"'
        i_attr = ' i="1"' if italic else ""
        spc_attr = f' spc="{int(round(tracking_pt * 100))}"' if tracking_pt else ""
        fe = _esc(font_en)
        fc = _esc(font_cn)
        # OOXML a:rPr strict order: solidFill -> latin -> ea -> cs
        return (
            f'<a:r>'
            f'<a:rPr lang="zh-CN" sz="{sz}"{b_attr}{i_attr}{spc_attr} dirty="0">'
            f'<a:solidFill>{_srgb_xml(color, alpha)}</a:solidFill>'
            f'<a:latin typeface="{fe}"/>'
            f'<a:ea typeface="{fc}"/>'
            f'<a:cs typeface="{fe}"/>'
            f'</a:rPr>'
            f'<a:t>{_esc(text)}</a:t>'
            f'</a:r>'
        )

    def add_text(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        text: str,
        size_pt: float = 18.0,
        color: str = INK_DARK,
        font_en: str = FONT_DISPLAY_EN,
        font_cn: str = FONT_BODY_CN,
        bold: bool = False,
        italic: bool = False,
        align: str = "l",
        valign: str = "t",
        line_spacing: float = 1.32,
        tracking_pt: float = 0.0,
        space_after_pt: float = 0.0,
        alpha: Optional[float] = None,
        name: Optional[str] = None,
        margin: Tuple[float, float, float, float] = (0.04, 0.02, 0.04, 0.02),
        rot_deg: float = 0.0,
        vertical: bool = False,
    ) -> int:
        lines = text.split("\n")
        paragraphs = []
        for line in lines:
            paragraphs.append(
                {
                    "align": align,
                    "line_spacing": line_spacing,
                    "space_after_pt": space_after_pt,
                    "runs": [
                        {
                            "text": line,
                            "size_pt": size_pt,
                            "color": color,
                            "font_en": font_en,
                            "font_cn": font_cn,
                            "bold": bold,
                            "italic": italic,
                            "tracking_pt": tracking_pt,
                            "alpha": alpha,
                        }
                    ],
                }
            )
        return self.add_rich_text(
            x, y, w, h, paragraphs, valign=valign, name=name, margin=margin,
            rot_deg=rot_deg, vertical=vertical,
        )

    def add_rich_text(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        paragraphs: Sequence[Dict],
        valign: str = "t",
        name: Optional[str] = None,
        margin: Tuple[float, float, float, float] = (0.04, 0.02, 0.04, 0.02),
        rot_deg: float = 0.0,
        vertical: bool = False,
    ) -> int:
        spid = self._alloc_spid()
        sp_name = self._resolve_name(name, "Text", spid)
        anchor_map = {"t": "t", "m": "ctr", "ctr": "ctr", "b": "b"}
        anchor = anchor_map.get(valign, "t")
        l_ins, t_ins, r_ins, b_ins = (_in(m) for m in margin)
        rot_mod = rot_deg % 360.0
        rot_attr = f' rot="{int(round(rot_mod * 60000))}"' if rot_mod else ""
        vert_attr = ' vert="eaVert"' if vertical else ""

        p_xmls = []
        for p in paragraphs:
            algn = p.get("align", "l")
            ln_spc = int(round(float(p.get("line_spacing", 1.32)) * 100000))
            spc_aft = int(round(float(p.get("space_after_pt", 0.0)) * 100))
            spc_bef = int(round(float(p.get("space_before_pt", 0.0)) * 100))
            # OOXML a:pPr strict order: lnSpc -> spcBef -> spcAft -> buNone
            ppr = (
                f'<a:pPr algn="{algn}">'
                f'<a:lnSpc><a:spcPct val="{ln_spc}"/></a:lnSpc>'
                + (f'<a:spcBef><a:spcPts val="{spc_bef}"/></a:spcBef>' if spc_bef else "")
                + (f'<a:spcAft><a:spcPts val="{spc_aft}"/></a:spcAft>' if spc_aft else "")
                + '<a:buNone/>'
                f'</a:pPr>'
            )
            runs_xml = []
            for r in p.get("runs", []):
                txt = r.get("text", "")
                runs_xml.append(
                    self._build_run_xml(
                        text=txt,
                        size_pt=float(r.get("size_pt", 16.0)),
                        color=r.get("color", INK_DARK),
                        font_en=r.get("font_en", FONT_BODY_CN),
                        font_cn=r.get("font_cn", FONT_BODY_CN),
                        bold=bool(r.get("bold", False)),
                        italic=bool(r.get("italic", False)),
                        tracking_pt=float(r.get("tracking_pt", 0.0)),
                        alpha=r.get("alpha"),
                    )
                )
            p_xmls.append(f'<a:p>{ppr}{"".join(runs_xml)}<a:endParaRPr lang="zh-CN" dirty="0"/></a:p>')

        xml = (
            f'<p:sp>'
            f'<p:nvSpPr>'
            f'<p:cNvPr id="{spid}" name="{sp_name}"/>'
            f'<p:cNvSpPr txBox="1"/>'
            f'<p:nvPr/>'
            f'</p:nvSpPr>'
            f'<p:spPr>'
            f'<a:xfrm{rot_attr}><a:off x="{_in(x)}" y="{_in(y)}"/><a:ext cx="{_in(w)}" cy="{_in(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'<a:noFill/><a:ln><a:noFill/></a:ln>'
            f'</p:spPr>'
            f'<p:txBody>'
            f'<a:bodyPr{vert_attr} wrap="square" lIns="{l_ins}" tIns="{t_ins}" rIns="{r_ins}" bIns="{b_ins}" anchor="{anchor}"/>'
            f'<a:lstStyle/>'
            f'{"".join(p_xmls)}'
            f'</p:txBody>'
            f'</p:sp>'
        )
        self._shapes_xml.append(xml)
        return spid

    # --- High-Level Editorial Components -----------------------------------

    def add_signal_item(
        self,
        x: float,
        y: float,
        w: float,
        title: str,
        desc: Optional[str] = None,
        active: bool = True,
        dark: bool = False,
        title_pt: float = 20.0,
        desc_pt: float = 13.5,
        bar_h: Optional[float] = None,
        name_prefix: Optional[str] = None,
    ) -> Tuple[int, int]:
        """0.07 in vertical signal bar + flush-left title & concise body."""
        if bar_h is None:
            bar_h = 0.86 if desc else 0.48
            if not active:
                bar_h = 0.44
        bar_w = 0.07 if active else 0.04
        bar_clr = RED if active else (RULE_DARK if dark else RULE_LIGHT)
        title_clr = (WHITE if dark else INK_DARK) if active else (MUTED_DARK if dark else MUTED_LIGHT)
        desc_clr = MUTED_DARK if dark else MUTED_LIGHT

        bar_name = f"!!{name_prefix}_bar" if name_prefix else None
        txt_name = f"!!{name_prefix}_txt" if name_prefix else None

        bid = self.add_rect(x, y, bar_w, bar_h, fill=bar_clr, name=bar_name)
        paragraphs = [
            {
                "align": "l",
                "line_spacing": 1.18,
                "space_after_pt": 4.0 if desc else 0.0,
                "runs": [
                    {
                        "text": title,
                        "size_pt": title_pt if active else max(14.0, title_pt - 5.0),
                        "color": title_clr,
                        "font_en": FONT_CONDENSED_EN,
                        "font_cn": FONT_DISPLAY_CN if active else FONT_BODY_CN,
                        "bold": active,
                    }
                ],
            }
        ]
        if desc:
            paragraphs.append(
                {
                    "align": "l",
                    "line_spacing": 1.38,
                    "runs": [
                        {
                            "text": desc,
                            "size_pt": desc_pt,
                            "color": desc_clr,
                            "font_en": FONT_BODY_CN,
                            "font_cn": FONT_BODY_CN,
                            "bold": False,
                        }
                    ],
                }
            )
        tid = self.add_rich_text(x + 0.24, y - 0.04, w - 0.24, bar_h + 0.20, paragraphs, valign="t", name=txt_name, margin=(0.0, 0.0, 0.0, 0.0))
        return bid, tid

    def add_kpi_box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        value: str,
        caption: Optional[str] = None,
        dark: bool = False,
        value_color: str = RED,
        value_pt: float = 56.0,
        name_prefix: Optional[str] = None,
    ) -> int:
        """Framed 0px architectural KPI proof card."""
        surf = SURFACE_DARK if dark else WHITE
        border = RULE_DARK if dark else RULE_LIGHT
        label_clr = MUTED_DARK if dark else MUTED_LIGHT
        cap_clr = SUBTLE_LIGHT if dark else MUTED_LIGHT
        box_name = f"!!{name_prefix}_box" if name_prefix else None
        val_name = f"!!{name_prefix}_val" if name_prefix else None

        bid = self.add_rect(x, y, w, h, fill=surf, line_color=border, line_pt=1.0, name=box_name)
        self.add_text(
            x + 0.30,
            y + 0.24,
            w - 0.60,
            0.32,
            label.upper(),
            size_pt=10.0,
            color=label_clr,
            font_en=FONT_MONO,
            font_cn=FONT_BODY_CN,
            tracking_pt=1.2,
            margin=(0.0, 0.0, 0.0, 0.0),
        )
        self.add_text(
            x + 0.28,
            y + 0.56,
            w - 0.56,
            1.15,
            value,
            size_pt=value_pt,
            color=value_color,
            font_en=FONT_DISPLAY_EN,
            font_cn=FONT_DISPLAY_CN,
            bold=False,
            line_spacing=1.0,
            tracking_pt=-0.8,
            name=val_name,
            margin=(0.0, 0.0, 0.0, 0.0),
        )
        if caption:
            self.add_line(x + 0.30, y + h - 0.82, w - 0.60, 0.015, border)
            self.add_text(
                x + 0.30,
                y + h - 0.70,
                w - 0.60,
                0.56,
                caption,
                size_pt=12.0,
                color=cap_clr,
                font_en=FONT_BODY_CN,
                font_cn=FONT_BODY_CN,
                line_spacing=1.32,
                margin=(0.0, 0.0, 0.0, 0.0),
            )
        return bid

    def add_bar_meter(
        self,
        x: float,
        y: float,
        w: float,
        label: str,
        ratio: float,
        value_text: str = "",
        dark: bool = False,
        accent: bool = False,
        bar_h: float = 0.12,
        name_prefix: Optional[str] = None,
    ) -> int:
        """Horizontal flat technical meter with left-anchored Morphable fill bar."""
        ratio = max(0.02, min(1.0, float(ratio)))
        lbl_clr = SUBTLE_LIGHT if dark else INK_DARK
        val_clr = (RED_BRIGHT if dark else RED) if accent else (WHITE if dark else INK_DARK)
        track_clr = RULE_DARK if dark else "DDDDDB"
        fill_clr = RED if accent else (WHITE if dark else INK_DARK)

        self.add_text(
            x,
            y,
            w * 0.66,
            0.30,
            label,
            size_pt=12.5,
            color=lbl_clr,
            font_en=FONT_MONO,
            font_cn=FONT_BODY_CN,
            margin=(0.0, 0.0, 0.0, 0.0),
        )
        if value_text:
            self.add_text(
                x + w * 0.68,
                y,
                w * 0.32,
                0.30,
                value_text,
                size_pt=12.5,
                color=val_clr,
                font_en=FONT_MONO,
                font_cn=FONT_BODY_CN,
                bold=True,
                align="r",
                margin=(0.0, 0.0, 0.0, 0.0),
            )
        self.add_rect(x, y + 0.33, w, bar_h, fill=track_clr, name=f"{name_prefix}_track" if name_prefix else None)
        fill_name = f"!!{name_prefix}_fill" if name_prefix else None
        return self.add_rect(x, y + 0.33, w * ratio, bar_h, fill=fill_clr, name=fill_name)

    def add_image(self, x: float, y: float, w: float, h: float, image_path: str, name: Optional[str] = None) -> int:
        """Embed PNG/JPEG image preserving package integrity."""
        media_name = self.deck.register_media(image_path)
        rid = self._alloc_rid()
        self._rels.append(
            (rid, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image", f"../media/{media_name}")
        )
        spid = self._alloc_spid()
        sp_name = self._resolve_name(name, "Pic", spid)
        xml = (
            f'<p:pic>'
            f'<p:nvPicPr>'
            f'<p:cNvPr id="{spid}" name="{sp_name}"/>'
            f'<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>'
            f'<p:nvPr/>'
            f'</p:nvPicPr>'
            f'<p:blipFill>'
            f'<a:blip r:embed="{rid}"/>'
            f'<a:stretch><a:fillRect/></a:stretch>'
            f'</p:blipFill>'
            f'<p:spPr>'
            f'<a:xfrm><a:off x="{_in(x)}" y="{_in(y)}"/><a:ext cx="{_in(w)}" cy="{_in(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'</p:spPr>'
            f'</p:pic>'
        )
        self._shapes_xml.append(xml)
        return spid

    # --- XML Serialization --------------------------------------------------

    def _build_timing_xml(self) -> str:
        if not self._fade_anims:
            return ""
        next_ctn = 3
        pars = []
        for idx, (spid, dur_ms, delay_ms, on_click) in enumerate(self._fade_anims):
            par_outer = next_ctn
            par_inner = next_ctn + 1
            ctn_eff = next_ctn + 2
            ctn_set = next_ctn + 3
            ctn_anim = next_ctn + 4
            next_ctn += 5

            node_type = "clickEffect" if on_click else "withEffect"
            if on_click or idx == 0:
                cond_outer = '<p:cond delay="indefinite"/>' if on_click else '<p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>'
            else:
                cond_outer = '<p:cond delay="0"/>'

            pars.append(
                f'<p:par><p:cTn id="{par_outer}" fill="hold">'
                f'<p:stCondLst>{cond_outer}</p:stCondLst>'
                f'<p:childTnLst><p:par><p:cTn id="{par_inner}" fill="hold">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                f'<p:childTnLst><p:par>'
                f'<p:cTn id="{ctn_eff}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{node_type}">'
                f'<p:stCondLst><p:cond delay="{delay_ms}"/></p:stCondLst>'
                f'<p:childTnLst>'
                f'<p:set><p:cBhvr><p:cTn id="{ctn_set}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
                f'<p:to><p:strVal val="visible"/></p:to></p:set>'
                f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{ctn_anim}" dur="{dur_ms}"/>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
                f'</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
            )

        return (
            '<p:timing><p:tnLst><p:par>'
            '<p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
            '<p:childTnLst><p:seq concurrent="1" nextAc="seek">'
            '<p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
            f'<p:childTnLst>{"".join(pars)}</p:childTnLst>'
            '</p:cTn>'
            '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
            '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
            '</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'
        )

    def to_xml(self) -> str:
        bg_fill_xml = self._bg_grad_xml if self._bg_grad_xml else f'<a:solidFill>{_srgb_xml(self.bg_color)}</a:solidFill>'
        bg_xml = f'<p:bg><p:bgPr>{bg_fill_xml}<a:effectLst/></p:bgPr></p:bg>'
        ns_decl = f'xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}"'
        if self._is_morph:
            ns_decl += f' xmlns:mc="{NS_MC}" xmlns:p14="{NS_P14}" xmlns:p159="{NS_P159}"'
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:sld {ns_decl}>'
            '<p:cSld>'
            f'{bg_xml}'
            '<p:spTree>'
            '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
            '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            f'{"".join(self._shapes_xml)}'
            '</p:spTree>'
            '</p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>'
            f'{self._transition_xml}'
            f'{self._build_timing_xml()}'
            '</p:sld>'
        )

    def to_rels_xml(self, notes_target: Optional[str] = None, layout_file: str = "slideLayout1.xml") -> str:
        items = [
            f'<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/{layout_file}"/>'
        ]
        for rid, rtype, target in self._rels:
            items.append(f'<Relationship Id="{rid}" Type="{rtype}" Target="{_esc(target)}"/>')
        if notes_target:
            nrid = self._alloc_rid()
            items.append(
                f'<Relationship Id="{nrid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide" Target="{_esc(notes_target)}"/>'
            )
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            f'{"".join(items)}'
            '</Relationships>'
        )


# ---------------------------------------------------------------------------
# Deck Package Builder
# ---------------------------------------------------------------------------


class Deck:
    """Builds and saves a complete, valid OOXML .pptx package."""

    def __init__(self, title: str = "Industrial Editorial Deck", author: str = "") -> None:
        self.title = title
        self.author = author
        self.slides: List[Slide] = []
        self._media_map: Dict[str, str] = {}  # abs_path -> mediaN.ext
        self._media_exts: set = set()

    def add_slide(self, bg_color: str = BG_LIGHT) -> Slide:
        slide = Slide(self, len(self.slides) + 1, bg_color=bg_color)
        self.slides.append(slide)
        return slide

    def register_media(self, image_path: str) -> str:
        ap = os.path.abspath(image_path)
        if ap in self._media_map:
            return self._media_map[ap]
        _, _, ext = _image_dimensions(ap)
        idx = len(self._media_map) + 1
        fname = f"media{idx}.{ext}"
        self._media_map[ap] = fname
        self._media_exts.add(ext)
        return fname

    def save(self, out_path: str) -> str:
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        has_notes = any(bool(s.notes_text) for s in self.slides)
        now_iso = _dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
        use_tpl = os.path.isfile(BASE_TEMPLATE_PATH)

        skeleton_xml_parts: List[str] = []
        with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
            if use_tpl:
                with zipfile.ZipFile(BASE_TEMPLATE_PATH, "r") as tpl:
                    for name in sorted(tpl.namelist()):
                        if not has_notes and (name.startswith("ppt/notesMasters/") or name == "ppt/theme/theme2.xml"):
                            continue
                        z.writestr(name, tpl.read(name))
                        if name.endswith(".xml"):
                            skeleton_xml_parts.append(name)
            else:
                z.writestr("ppt/presProps.xml", self._pres_props_xml())
                z.writestr("ppt/viewProps.xml", self._view_props_xml())
                z.writestr("ppt/tableStyles.xml", self._table_styles_xml())
                z.writestr("ppt/theme/theme1.xml", self._theme_xml())
                z.writestr("ppt/slideMasters/slideMaster1.xml", self._slide_master_xml())
                z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", self._slide_master_rels_xml())
                z.writestr("ppt/slideLayouts/slideLayout1.xml", self._slide_layout_xml())
                z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", self._slide_layout_rels_xml())
                if has_notes:
                    z.writestr("ppt/notesMasters/notesMaster1.xml", self._notes_master_xml())
                    z.writestr("ppt/notesMasters/_rels/notesMaster1.xml.rels", self._notes_master_rels_xml())

            z.writestr("[Content_Types].xml", self._content_types_xml(has_notes, skeleton_xml_parts))
            z.writestr("_rels/.rels", self._root_rels_xml())
            z.writestr("docProps/core.xml", self._core_xml(now_iso))
            z.writestr("docProps/app.xml", self._app_xml())
            z.writestr("ppt/presentation.xml", self._presentation_xml(has_notes))
            z.writestr("ppt/_rels/presentation.xml.rels", self._presentation_rels_xml(has_notes))

            for ap, fname in self._media_map.items():
                with open(ap, "rb") as f:
                    z.writestr(f"ppt/media/{fname}", f.read())

            layout_file = "slideLayout7.xml" if use_tpl else "slideLayout1.xml"
            for i, s in enumerate(self.slides, 1):
                notes_target = f"../notesSlides/notesSlide{i}.xml" if s.notes_text else None
                z.writestr(f"ppt/slides/slide{i}.xml", s.to_xml())
                z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", s.to_rels_xml(notes_target, layout_file=layout_file))
                if s.notes_text:
                    z.writestr(f"ppt/notesSlides/notesSlide{i}.xml", self._notes_slide_xml(i, s.notes_text))
                    z.writestr(f"ppt/notesSlides/_rels/notesSlide{i}.xml.rels", self._notes_slide_rels_xml(i))

        return out_path

    def _content_types_xml(self, has_notes: bool, skeleton_xml_parts: Optional[List[str]] = None) -> str:
        defaults = [
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
            '<Default Extension="xml" ContentType="application/xml"/>',
        ]
        for ext in sorted(self._media_exts):
            mime = "image/png" if ext == "png" else "image/jpeg"
            defaults.append(f'<Default Extension="{ext}" ContentType="{mime}"/>')

        overrides = [
            '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
            '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
            '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
        ]

        if skeleton_xml_parts:
            for name in skeleton_xml_parts:
                if name == "ppt/presProps.xml":
                    ctype = "application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"
                elif name == "ppt/viewProps.xml":
                    ctype = "application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"
                elif name == "ppt/tableStyles.xml":
                    ctype = "application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"
                elif name.startswith("ppt/theme/"):
                    ctype = "application/vnd.openxmlformats-officedocument.theme+xml"
                elif name.startswith("ppt/slideMasters/"):
                    ctype = "application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"
                elif name.startswith("ppt/slideLayouts/"):
                    ctype = "application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"
                elif name.startswith("ppt/notesMasters/"):
                    ctype = "application/vnd.openxmlformats-officedocument.presentationml.notesMaster+xml"
                else:
                    continue
                overrides.append(f'<Override PartName="/{name}" ContentType="{ctype}"/>')
        else:
            overrides.extend([
                '<Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>',
                '<Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>',
                '<Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>',
                '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
                '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
                '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
            ])
            if has_notes:
                overrides.append(
                    '<Override PartName="/ppt/notesMasters/notesMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesMaster+xml"/>'
                )

        for i, s in enumerate(self.slides, 1):
            overrides.append(
                f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
            )
            if s.notes_text:
                overrides.append(
                    f'<Override PartName="/ppt/notesSlides/notesSlide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>'
                )

        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            f'{"".join(defaults)}{"".join(overrides)}</Types>'
        )

    def _root_rels_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
            '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
            '</Relationships>'
        )

    def _core_xml(self, now_iso: str) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" '
            'xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            f'<dc:title>{_esc(self.title)}</dc:title>'
            f'<dc:creator>{_esc(self.author)}</dc:creator>'
            f'<dcterms:created xsi:type="dcterms:W3CDTF">{now_iso}</dcterms:created>'
            f'<dcterms:modified xsi:type="dcterms:W3CDTF">{now_iso}</dcterms:modified>'
            '</cp:coreProperties>'
        )

    def _app_xml(self) -> str:
        n = len(self.slides)
        notes_count = sum(1 for s in self.slides if s.notes_text)
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
            '<Application>Microsoft Office PowerPoint</Application>'
            '<PresentationFormat>On-screen Show (16:9)</PresentationFormat>'
            f'<Slides>{n}</Slides>'
            f'<Notes>{notes_count}</Notes>'
            '</Properties>'
        )

    def _presentation_xml(self, has_notes: bool) -> str:
        sld_ids = "".join(f'<p:sldId id="{256 + i}" r:id="rId{2 + i}"/>' for i in range(len(self.slides)))
        notes_master_rid = f"rId{2 + len(self.slides) + 4}"
        nm_xml = f'<p:notesMasterIdLst><p:notesMasterId r:id="{notes_master_rid}"/></p:notesMasterIdLst>' if has_notes else ""
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:presentation xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}" saveSubsetFonts="1" autoCompressPictures="0">'
            '<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
            f'{nm_xml}'
            f'<p:sldIdLst>{sld_ids}</p:sldIdLst>'
            f'<p:sldSz cx="{SLIDE_W_EMU}" cy="{SLIDE_H_EMU}"/>'
            '<p:notesSz cx="6858000" cy="9144000"/>'
            '<p:defaultTextStyle><a:defPPr><a:defRPr lang="zh-CN"/></a:defPPr></p:defaultTextStyle>'
            '</p:presentation>'
        )

    def _presentation_rels_xml(self, has_notes: bool) -> str:
        items = [
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
        ]
        for i in range(len(self.slides)):
            items.append(
                f'<Relationship Id="rId{2 + i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i + 1}.xml"/>'
            )
        base = 2 + len(self.slides)
        items.extend(
            [
                f'<Relationship Id="rId{base}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/presProps" Target="presProps.xml"/>',
                f'<Relationship Id="rId{base + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/viewProps" Target="viewProps.xml"/>',
                f'<Relationship Id="rId{base + 2}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>',
                f'<Relationship Id="rId{base + 3}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/tableStyles" Target="tableStyles.xml"/>',
            ]
        )
        if has_notes:
            items.append(
                f'<Relationship Id="rId{base + 4}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesMaster" Target="notesMasters/notesMaster1.xml"/>'
            )
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            f'{"".join(items)}</Relationships>'
        )

    def _pres_props_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:presentationPr xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}"/>'
        )

    def _view_props_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:viewPr xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}" lastView="sldView">'
            '<p:normalViewPr><p:restoredLeft sz="15620"/><p:restoredTop sz="94660"/></p:normalViewPr>'
            '<p:slideViewPr><p:cSldViewPr snapToGrid="0" snapToObjects="1"><p:cViewPr varScale="1"><p:scale><a:sx n="100" d="100"/><a:sy n="100" d="100"/></p:scale><p:origin x="0" y="0"/></p:cViewPr><p:guideLst/></p:cSldViewPr></p:slideViewPr>'
            '<p:notesTextViewPr><p:cViewPr><p:scale><a:sx n="100" d="100"/><a:sy n="100" d="100"/></p:scale><p:origin x="0" y="0"/></p:cViewPr></p:notesTextViewPr>'
            '<p:gridSpacing cx="76200" cy="76200"/>'
            '</p:viewPr>'
        )

    def _table_styles_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<a:tblStyleLst xmlns:a="{NS_A}" def="{{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}}"/>'
        )

    def _theme_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<a:theme xmlns:a="{NS_A}" name="Industrial Editorial">'
            '<a:themeElements>'
            '<a:clrScheme name="Industrial Monochrome Red">'
            f'<a:dk1><a:srgbClr val="{INK_DARK}"/></a:dk1>'
            f'<a:lt1><a:srgbClr val="{BG_LIGHT}"/></a:lt1>'
            f'<a:dk2><a:srgbClr val="{BG_DARK}"/></a:dk2>'
            f'<a:lt2><a:srgbClr val="{WHITE}"/></a:lt2>'
            f'<a:accent1><a:srgbClr val="{RED}"/></a:accent1>'
            f'<a:accent2><a:srgbClr val="{MUTED_LIGHT}"/></a:accent2>'
            f'<a:accent3><a:srgbClr val="{MUTED_DARK}"/></a:accent3>'
            f'<a:accent4><a:srgbClr val="{RULE_LIGHT}"/></a:accent4>'
            f'<a:accent5><a:srgbClr val="{RULE_DARK}"/></a:accent5>'
            f'<a:accent6><a:srgbClr val="{SURFACE_DARK}"/></a:accent6>'
            f'<a:hlink><a:srgbClr val="{RED}"/></a:hlink>'
            f'<a:folHlink><a:srgbClr val="{MUTED_LIGHT}"/></a:folHlink>'
            '</a:clrScheme>'
            '<a:fontScheme name="Industrial Editorial Fonts">'
            f'<a:majorFont><a:latin typeface="{FONT_DISPLAY_EN}"/><a:ea typeface="{FONT_DISPLAY_CN}"/><a:cs typeface="{FONT_DISPLAY_EN}"/></a:majorFont>'
            f'<a:minorFont><a:latin typeface="{FONT_BODY_CN}"/><a:ea typeface="{FONT_BODY_CN}"/><a:cs typeface="{FONT_BODY_CN}"/></a:minorFont>'
            '</a:fontScheme>'
            '<a:fmtScheme name="Flat Industrial">'
            '<a:fillStyleLst>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '</a:fillStyleLst>'
            '<a:lnStyleLst>'
            '<a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '<a:ln w="19050"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '<a:ln w="25400"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '</a:lnStyleLst>'
            '<a:effectStyleLst>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '</a:effectStyleLst>'
            '<a:bgFillStyleLst>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '</a:bgFillStyleLst>'
            '</a:fmtScheme>'
            '</a:themeElements>'
            '<a:objectDefaults/><a:extraClrSchemeLst/>'
            '</a:theme>'
        )

    def _slide_master_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:sldMaster xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">'
            '<p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>'
            '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '</p:spTree></p:cSld>'
            '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
            '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>'
            '<p:txStyles>'
            '<p:titleStyle><a:lvl1pPr algn="l"><a:defRPr sz="3600"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill></a:defRPr></a:lvl1pPr></p:titleStyle>'
            '<p:bodyStyle><a:lvl1pPr algn="l"><a:defRPr sz="1800"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill></a:defRPr></a:lvl1pPr></p:bodyStyle>'
            '<p:otherStyle><a:lvl1pPr algn="l"><a:defRPr sz="1800"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill></a:defRPr></a:lvl1pPr></p:otherStyle>'
            '</p:txStyles>'
            '</p:sldMaster>'
        )

    def _slide_master_rels_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>'
            '</Relationships>'
        )

    def _slide_layout_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:sldLayout xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}" type="blank" preserve="1">'
            '<p:cSld name="Blank"><p:spTree>'
            '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '</p:spTree></p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>'
            '</p:sldLayout>'
        )

    def _slide_layout_rels_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>'
            '</Relationships>'
        )

    def _notes_master_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:notesMaster xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">'
            '<p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>'
            '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '</p:spTree></p:cSld>'
            '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
            '<p:notesStyle><a:lvl1pPr marL="0" algn="l"><a:defRPr sz="1200"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill><a:latin typeface="+mn-lt"/><a:ea typeface="+mn-ea"/><a:cs typeface="+mn-cs"/></a:defRPr></a:lvl1pPr></p:notesStyle>'
            '</p:notesMaster>'
        )

    def _notes_master_rels_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>'
            '</Relationships>'
        )

    def _notes_slide_xml(self, idx: int, text: str) -> str:
        paras = "".join(
            f'<a:p><a:r><a:rPr lang="zh-CN" sz="1200" dirty="0"/><a:t>{_esc(line)}</a:t></a:r><a:endParaRPr lang="zh-CN"/></a:p>'
            for line in text.split("\n")
        )
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:notes xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">'
            '<p:cSld><p:spTree>'
            '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '<p:sp><p:nvSpPr><p:cNvPr id="2" name="Slide Image Placeholder 1"/>'
            '<p:cNvSpPr><a:spLocks noGrp="1" noRot="1" noChangeAspect="1"/></p:cNvSpPr>'
            '<p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr><p:spPr/></p:sp>'
            '<p:sp><p:nvSpPr><p:cNvPr id="3" name="Notes Placeholder 2"/>'
            '<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            '<p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr>'
            '<p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/>'
            f'{paras}</p:txBody></p:sp>'
            '</p:spTree></p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>'
            '</p:notes>'
        )

    def _notes_slide_rels_xml(self, idx: int) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesMaster" Target="../notesMasters/notesMaster1.xml"/>'
            f'<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="../slides/slide{idx}.xml"/>'
            '</Relationships>'
        )


# ---------------------------------------------------------------------------
# OOXML & Design-System Validator
# ---------------------------------------------------------------------------

_RPR_ORDER = [
    "ln",
    "noFill",
    "solidFill",
    "gradFill",
    "blipFill",
    "pattFill",
    "grpFill",
    "effectLst",
    "effectDag",
    "highlight",
    "uLnTx",
    "uLn",
    "uFillTx",
    "uFill",
    "latin",
    "ea",
    "cs",
    "sym",
    "hlinkClick",
    "hlinkMouseOver",
    "rtl",
    "extLst",
]
_RPR_RANK = {tag: i for i, tag in enumerate(_RPR_ORDER)}

_SPPR_ORDER = [
    "xfrm",
    "custGeom",
    "prstGeom",
    "noFill",
    "solidFill",
    "gradFill",
    "blipFill",
    "pattFill",
    "grpFill",
    "ln",
    "effectLst",
    "effectDag",
    "scene3d",
    "sp3d",
    "extLst",
]
_SPPR_RANK = {tag: i for i, tag in enumerate(_SPPR_ORDER)}


def _local(tag: str) -> str:
    return tag.split("}", 1)[-1]


def validate_pptx(path: str) -> Tuple[List[str], List[str], List[str]]:
    """Validate OOXML syntax, element ordering, fonts, Morph pairing, density & red ratio."""
    errors: List[str] = []
    warnings: List[str] = []
    info: List[str] = []

    if not os.path.isfile(path):
        return [f"File not found: {path}"], warnings, info

    with zipfile.ZipFile(path, "r") as z:
        names = set(z.namelist())
        parsed: Dict[str, ET.Element] = {}

        # 1. Parse every XML & .rels
        for n in sorted(names):
            if n.endswith(".xml") or n.endswith(".rels"):
                try:
                    parsed[n] = ET.fromstring(z.read(n))
                except ET.ParseError as exc:
                    errors.append(f"XML parse error in {n}: {exc}")

        # 2. Verify relationship targets exist
        for n, root in parsed.items():
            if not n.endswith(".rels"):
                continue
            base_dir = posixpath.dirname(posixpath.dirname(n)) if "/_rels/" in n else ""
            if n == "_rels/.rels":
                base_dir = ""
            for rel in root:
                if _local(rel.tag) != "Relationship":
                    continue
                if rel.attrib.get("TargetMode") == "External":
                    continue
                tgt = rel.attrib.get("Target", "")
                if not tgt:
                    errors.append(f"Empty target in {n}")
                    continue
                resolved = tgt.lstrip("/") if tgt.startswith("/") else posixpath.normpath(posixpath.join(base_dir, tgt))
                if resolved not in names:
                    errors.append(f"Broken relationship in {n}: {tgt} -> {resolved}")

        # 3. Inspect slides
        slide_files = sorted(
            [n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)],
            key=lambda s: int(re.search(r"(\d+)", s).group(1)),
        )
        info.append(f"Total slides: {len(slide_files)}")

        prev_morph_names: set = set()
        prev_morph_dims: Dict[str, Tuple[float, float]] = {}
        prev_morph_geom: Dict[str, Tuple[str, Tuple[Tuple[str, str], ...]]] = {}
        ns = {"a": NS_A, "p": NS_P, "p159": NS_P159}

        for idx, sf in enumerate(slide_files, 1):
            root = parsed.get(sf)
            if root is None:
                continue

            # Unique shape IDs
            seen_ids = set()
            for cnv in root.findall(".//p:cNvPr", ns):
                sid = cnv.attrib.get("id")
                if sid in seen_ids:
                    errors.append(f"Slide {idx}: duplicate cNvPr id={sid}")
                seen_ids.add(sid)

            # Reject p14: attributes on <p:transition> outside <mc:AlternateContent>
            parent_map = {c: p for p in root.iter() for c in p}
            for tr in root.findall(".//p:transition", ns):
                has_p14_attr = any(NS_P14 in k for k in tr.attrib)
                if has_p14_attr:
                    anc = tr
                    in_alt = False
                    while anc in parent_map:
                        anc = parent_map[anc]
                        if _local(anc.tag) == "AlternateContent":
                            in_alt = True
                            break
                    if not in_alt:
                        errors.append(f"Slide {idx}: <p:transition> uses p14:* attribute outside <mc:AlternateContent>")

            # Reject negative rot on <a:xfrm>
            for xfrm in root.findall(".//a:xfrm", ns):
                if "rot" in xfrm.attrib and int(xfrm.attrib["rot"]) < 0:
                    errors.append(f"Slide {idx}: negative rotation angle rot={xfrm.attrib['rot']}")

            # Check OOXML child ordering on a:rPr and p:spPr
            for rpr in root.findall(".//a:rPr", ns):
                ranks = [_RPR_RANK[t] for t in (_local(c.tag) for c in rpr) if t in _RPR_RANK]
                if ranks != sorted(ranks):
                    errors.append(f"Slide {idx}: out-of-order <a:rPr> children: {[_local(c.tag) for c in rpr]}")
            for sppr in root.findall(".//p:spPr", ns):
                ranks = [_SPPR_RANK[t] for t in (_local(c.tag) for c in sppr) if t in _SPPR_RANK]
                if ranks != sorted(ranks):
                    errors.append(f"Slide {idx}: out-of-order <p:spPr> children: {[_local(c.tag) for c in sppr]}")

            # Banned font audit
            for ftag in ("latin", "ea", "cs"):
                for fe in root.findall(f".//a:{ftag}", ns):
                    tf = fe.attrib.get("typeface", "").strip()
                    if tf.lower() in BANNED_FONTS:
                        errors.append(f"Slide {idx}: banned font detected ({ftag}): {tf!r}")

            # Collect intentional shared '!!' names (ignore auto-isolated '!!_s{idx}_*' shapes)
            cur_morph_names = set()
            cur_morph_dims: Dict[str, Tuple[float, float]] = {}
            cur_morph_geom: Dict[str, Tuple[str, Tuple[Tuple[str, str], ...]]] = {}
            for sp in root.findall(".//p:sp", ns):
                cnv = sp.find(".//p:cNvPr", ns)
                nm = cnv.attrib.get("name", "") if cnv is not None else ""
                if not nm.startswith("!!") or nm.startswith("!!_s"):
                    continue
                if nm in cur_morph_names:
                    warnings.append(f"Slide {idx:02d}: duplicate Morph name {nm!r} on same slide (causes ghost shapes)")
                cur_morph_names.add(nm)
                ext = sp.find("p:spPr/a:xfrm/a:ext", ns)
                if ext is not None:
                    cur_morph_dims[nm] = (int(ext.attrib["cx"]) / EMU_PER_INCH, int(ext.attrib["cy"]) / EMU_PER_INCH)
                pg = sp.find("p:spPr/a:prstGeom", ns)
                if pg is not None:
                    prst_val = pg.attrib.get("prst", "rect")
                    av_pairs = tuple(
                        sorted(
                            (gd.attrib.get("name", ""), gd.attrib.get("fmla", ""))
                            for gd in pg.findall("a:avLst/a:gd", ns)
                        )
                    )
                    cur_morph_geom[nm] = (prst_val, av_pairs)

            has_morph = root.find(".//p159:morph", ns) is not None
            if has_morph:
                matched = sorted(cur_morph_names & prev_morph_names)
                if idx == 1:
                    info.append(f"Slide {idx:02d}: Morph set on first slide (ignored by PowerPoint)")
                elif not matched:
                    warnings.append(f"Slide {idx:02d}: p159:morph enabled but 0 matching '!!' shapes with Slide {idx - 1:02d}")
                else:
                    info.append(f"Slide {idx:02d}: Morph OK ({len(matched)} matched '!!' objects: {', '.join(matched[:6])}{'...' if len(matched) > 6 else ''})")
                    # Guard against thin-line-to-block explosions & adj/prst ghost-shape bugs
                    for nm in matched:
                        if nm in prev_morph_dims and nm in cur_morph_dims:
                            pw, ph = prev_morph_dims[nm]
                            cw, ch = cur_morph_dims[nm]
                            prev_thin = pw <= 0.15 or ph <= 0.15
                            cur_thin = cw <= 0.15 or ch <= 0.15
                            prev_huge = pw >= 3.0 and ph >= 3.0
                            cur_huge = cw >= 3.0 and ch >= 3.0
                            if (prev_thin and cur_huge) or (prev_huge and cur_thin):
                                warnings.append(
                                    f"Slide {idx:02d}: Morph thin-line explosion on {nm!r} ({pw:.2f}x{ph:.2f} in -> {cw:.2f}x{ch:.2f} in)"
                                )
                        if nm in prev_morph_geom and nm in cur_morph_geom:
                            if prev_morph_geom[nm] != cur_morph_geom[nm]:
                                warnings.append(
                                    f"Slide {idx:02d}: Morph preset/adj mismatch on {nm!r} "
                                    f"({prev_morph_geom[nm][0]} {prev_morph_geom[nm][1]} -> {cur_morph_geom[nm][0]} {cur_morph_geom[nm][1]}) "
                                    f"— freeze adj values identically across slides to avoid PowerPoint duplicate ghost shapes"
                                )
            else:
                info.append(f"Slide {idx:02d}: non-Morph transition")
            prev_morph_names = cur_morph_names
            prev_morph_dims = cur_morph_dims
            prev_morph_geom = cur_morph_geom

            # Trailing punctuation & banned bottom-right page-number footer audit
            for sp in root.findall(".//p:sp", ns):
                txt = "".join((t.text or "") for t in sp.findall(".//a:t", ns)).strip()
                if not txt:
                    continue
                xfrm = sp.find("p:spPr/a:xfrm", ns)
                x0_in = y0_in = 0.0
                if xfrm is not None:
                    off, ext = xfrm.find("a:off", ns), xfrm.find("a:ext", ns)
                    if off is not None and ext is not None:
                        x0, y0 = int(off.attrib["x"]), int(off.attrib["y"])
                        x1, y1 = x0 + int(ext.attrib["cx"]), y0 + int(ext.attrib["cy"])
                        if x1 <= 0 or x0 >= SLIDE_W_EMU or y1 <= 0 or y0 >= SLIDE_H_EMU:
                            continue
                        x0_in, y0_in = x0 / EMU_PER_INCH, y0 / EMU_PER_INCH
                if x0_in >= 10.5 and y0_in >= 6.45 and re.fullmatch(r"\d{1,2}(\s*/\s*\d{1,2})?", txt):
                    warnings.append(f"Slide {idx:02d}: bottom-right page number footer detected ({txt!r}) — page numbers are banned")
                if txt[-1] in "。，；、,;":
                    warnings.append(f"Slide {idx:02d}: trailing punctuation at end of text block: {txt[-24:]!r}")
                elif txt.endswith(".") and not txt.endswith("...") and len(txt) >= 2 and (txt[-2].isalpha() or "\u4e00" <= txt[-2] <= "\u9fff"):
                    warnings.append(f"Slide {idx:02d}: trailing period at end of text block: {txt[-24:]!r}")

            # Text density audit
            all_txt = " ".join((t.text or "") for t in root.findall(".//a:t", ns))
            cjk_count = sum(1 for ch in all_txt if "\u4e00" <= ch <= "\u9fff")
            en_words = len(re.findall(r"[A-Za-z0-9]+", all_txt))
            if cjk_count > 140:
                warnings.append(f"Slide {idx:02d}: high CN text density ({cjk_count} chars > 140)")
            if en_words > 120:
                warnings.append(f"Slide {idx:02d}: high EN word density ({en_words} words > 120)")

            # Red accent area audit (visible clipped inside slide canvas)
            red_area = 0.0
            for sp in root.findall(".//p:sp", ns):
                sppr = sp.find("p:spPr", ns)
                if sppr is None:
                    continue
                fill = sppr.find("a:solidFill/a:srgbClr", ns)
                if fill is None or fill.attrib.get("val", "").upper() not in RED_HEXES:
                    continue
                xfrm = sppr.find("a:xfrm", ns)
                if xfrm is None:
                    continue
                off = xfrm.find("a:off", ns)
                ext = xfrm.find("a:ext", ns)
                if off is None or ext is None:
                    continue
                x0 = int(off.attrib["x"])
                y0 = int(off.attrib["y"])
                x1 = x0 + int(ext.attrib["cx"])
                y1 = y0 + int(ext.attrib["cy"])
                cw = max(0, min(x1, SLIDE_W_EMU) - max(x0, 0))
                ch = max(0, min(y1, SLIDE_H_EMU) - max(y0, 0))
                prst_el = sppr.find("a:prstGeom", ns)
                prst = prst_el.attrib.get("prst", "rect") if prst_el is not None else "rect"
                fill_factor = {"blockArc": 0.18, "donut": 0.28, "frame": 0.16, "arc": 0.05}.get(prst, 1.0)
                alp_el = fill.find("a:alpha", ns)
                alp_factor = (int(alp_el.attrib["val"]) / 100000.0) if (alp_el is not None and "val" in alp_el.attrib) else 1.0
                red_area += cw * ch * fill_factor * alp_factor
            red_pct = (red_area / (SLIDE_W_EMU * SLIDE_H_EMU)) * 100.0
            if red_pct > 15.0:
                warnings.append(f"Slide {idx:02d}: red accent fill covers {red_pct:.1f}% of canvas (> 15%)")

        # 4. Verify notesMaster includes notesStyle if present
        nm_key = "ppt/notesMasters/notesMaster1.xml"
        if nm_key in parsed and parsed[nm_key].find(".//p:notesStyle", ns) is None:
            errors.append("ppt/notesMasters/notesMaster1.xml: missing <p:notesStyle>")

    return errors, warnings, info


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a delicious-ppt .pptx file.")
    parser.add_argument("--validate", required=True, help="Path to the .pptx file to validate")
    args = parser.parse_args()

    errors, warnings, info = validate_pptx(args.validate)
    print(f"=== Validation Report: {args.validate} ===")
    for line in info:
        print(f"  [OK]   {line}")
    for line in warnings:
        print(f"  [WARN] {line}")
    for line in errors:
        print(f"  [ERR]  {line}")
    print(f"Summary: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

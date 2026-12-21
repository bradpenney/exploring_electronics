"""Light-palette pass for the maker sites' figures (Brad, 2026-12-21).

The maker sites (Electronics, Radio, CNC) moved to a light theme. The figure
generators were written for a dark page, so render_all() runs every SVG
through relight() before writing it. The rules work by role, not by figure:

- shapes: slate panels, boxes and chips become warm paper tones, slate
  hairlines become tan, and light or greyish lines and small marks darken to
  3:1 (the contrast bar for graphics); a large light object stays light. A deep tint of a colour (the generators'
  shade(colour, -0.5 or darker), used for ground, maps, curve fills and pills)
  becomes a light tint of the same hue. Saturated colours and all 3D shading
  (gradient stops, gloss, glow, shadows, side faces) are kept.
- text takes its colour from what it sits on: the last shape drawn before it
  whose bounds contain it. On a light shape, or on nothing but the panel,
  white becomes ink and other colours darken (hue kept, neutrals warmed) to
  4.5:1 against that shape. On a dark or saturated shape, the text keeps the
  colour it was designed with. A text halo (a stroke painted behind the
  glyphs) takes the colour of what the text sits on.

A shape marked data-shade="1" (a 3D box's top and side faces, already
shaded from a light-theme colour by box3d) is left exactly as drawn.

A figure the rules get wrong is fixed in its own generator, never here.
This file is identical in every maker site's illustrations/ folder.
"""

import colorsys
import re

PAPER = "#fdf8ee"
INK = "#2b2417"
WARM_HUE = 38 / 360
LIGHT_UNDER = 0.45          # relative luminance above which a shape counts as light

SLATE_FILLS = {
    "#1a202c": "#fbf3e2", "#252c39": "#f7ecd8", "#282e39": "#f7ecd8",
    "#2d3748": "#f3e5ca", "#3a4250": "#ecdcbc", "#4a5568": "#e3d0aa",
    "#2a2f3a": "#ecdcbc",
}
SLATE_STROKES = {"#4a5568": "#cdb68c", "#3a4250": "#c4ab7f", "#718096": "#a8916a"}
PANEL_STOPS = [
    (r'stop-color="#2d3748" stop-opacity="0\.45"', 'stop-color="#fffdf7" stop-opacity="0.95"'),
    (r'stop-color="#1a202c" stop-opacity="0\.15"', 'stop-color="#f4e7cc" stop-opacity="0.75"'),
]
WHITES = {"#ffffff", "#fff", "#f7fafc"}
BACKDROPS = {"panel", "gloss", "glow", "tm-panel", "tm-gloss"}   # never "under" a label
SHAPES = {"rect", "circle", "ellipse", "polygon", "path"}


# --- colour arithmetic ------------------------------------------------------

def _rgb(c):
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _hex(rgb):
    return "#" + "".join(f"{round(max(0, min(1, v)) * 255):02x}" for v in rgb)


def lum(c):
    def lin(v):
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in _rgb(c))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b=PAPER):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def darken(c, target, against=PAPER):
    """The colour, hue kept (neutrals warmed), darkened until contrast >= target."""
    h, l, s = colorsys.rgb_to_hls(*_rgb(c))
    if s < 0.25:
        h, s = WARM_HUE, 0.22
    while l > 0:
        out = _hex(colorsys.hls_to_rgb(h, l, s))
        if contrast(out, against) >= target:
            return out
        l -= 0.01
    return INK


def _is_hex(v):
    return re.fullmatch(r"#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?", v or "") is not None


def stroke_colour(c):
    c = c.lower()
    if c in SLATE_STROKES:
        return SLATE_STROKES[c]
    _, l, s = colorsys.rgb_to_hls(*_rgb(c))
    if contrast(c) < 3 and (l > 0.68 or s < 0.3):
        return darken(c, 3.2)
    return c


def fill_colour(c, box=None):
    """box: the shape's bounds, when known. Light greys darken only on small
    marks (arrowheads, ticks, wires); a large light object (white insulation,
    a paper card) stays light."""
    c = c.lower()
    if c in SLATE_FILLS:
        return SLATE_FILLS[c]
    if c in WHITES:
        return c
    h, l, s = colorsys.rgb_to_hls(*_rgb(c))
    if l > 0.7 and s < 0.3:
        if box and min(box[2] - box[0], box[3] - box[1]) >= 30:
            return c
        return darken(c, 3.2)
    if l <= 0.25 and s >= 0.35:
        return _hex(colorsys.hls_to_rgb(h, 0.88, min(s, 0.7)))   # deep tint -> light tint
    return c


def text_colour(c, under):
    """under: the hex colour the label sits on, or None for the panel."""
    c = c.lower()
    if under is not None and lum(under) <= LIGHT_UNDER:
        return c                                    # designed for this shape
    bg = under or PAPER
    if c in WHITES:
        return INK
    if contrast(c, bg) >= 4.5:
        return c
    return darken(c, 4.8, bg)


# --- geometry ---------------------------------------------------------------

def _attr(attrs, name):
    m = re.search(r'\b' + re.escape(name) + r'="([^"]*)"', attrs)
    return m.group(1) if m else None


def _num(attrs, name, default=0.0):
    v = _attr(attrs, name)
    try:
        return float(v) if v is not None else default
    except ValueError:
        return default


def _translate(attrs):
    t = _attr(attrs, "transform") or ""
    m = re.fullmatch(r"\s*translate\(\s*([-\d.]+)[ ,]*([-\d.]*)\s*\)\s*", t)
    if m:
        return float(m.group(1)), float(m.group(2) or 0)
    return (0.0, 0.0) if not t else None            # None: a transform we can't follow


def _bbox(tag, attrs):
    if tag == "rect":
        x, y = _num(attrs, "x"), _num(attrs, "y")
        return x, y, x + _num(attrs, "width"), y + _num(attrs, "height")
    if tag == "circle":
        cx, cy, r = _num(attrs, "cx"), _num(attrs, "cy"), _num(attrs, "r")
        return cx - r, cy - r, cx + r, cy + r
    if tag == "ellipse":
        cx, cy = _num(attrs, "cx"), _num(attrs, "cy")
        rx, ry = _num(attrs, "rx"), _num(attrs, "ry")
        return cx - rx, cy - ry, cx + rx, cy + ry
    if tag in ("polygon", "path"):
        data = _attr(attrs, "points" if tag == "polygon" else "d") or ""
        if tag == "path" and (re.search(r"[a-yA-Y]", re.sub(r"[MLHVCSQTZmz]", "", data))
                              or re.search(r"[lhvcsqt]", data)):
            return None                              # arcs or relative moves: skip
        nums = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?(?:e-?\d+)?", data)]
        if len(nums) < 4:
            return None
        xs, ys = nums[0::2], nums[1::2]
        return min(xs), min(ys), max(xs), max(ys)
    return None


# --- the pass ---------------------------------------------------------------

TAG = re.compile(r"<(/?)([a-zA-Z][\w:-]*)([^>]*?)(/?)>")
ATTR = re.compile(r'\b(fill|stroke)="([^"]+)"')


def _gradients(svg):
    """{id: mean stop colour} for every gradient, so a gradient fill has a colour."""
    out = {}
    for m in re.finditer(r'<(linear|radial)Gradient\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</\1Gradient>', svg, re.S):
        stops = [c for c in re.findall(r'stop-color="(#[0-9a-fA-F]{3,6})"', m.group(3))]
        if stops:
            rgbs = [_rgb(c) for c in stops]
            out[m.group(2)] = _hex(tuple(sum(v[i] for v in rgbs) / len(rgbs) for i in range(3)))
    return out


def _under_colour(fill, grads):
    if not fill or fill == "none":
        return None
    m = re.fullmatch(r"url\(#([^)]+)\)", fill)
    if m:
        return None if m.group(1) in BACKDROPS else grads.get(m.group(1))
    return fill if _is_hex(fill) else None


def relight(svg):
    for old, new in PANEL_STOPS:
        svg = re.sub(old, new, svg)
    grads = _gradients(svg)
    out, pos = [], 0
    stack = [(0.0, 0.0)]            # translate offsets of open <g>s (None = unknown)
    shapes = []                     # (x0, y0, x1, y1, colour) in document order
    in_style = False
    pending_text = None             # index in out of an open <text>, with its data
    for m in TAG.finditer(svg):
        between = svg[pos:m.start()]
        out.append(re.sub(r"#(?:ffffff|fff)\b", INK, between, flags=re.I) if in_style else between)
        pos = m.end()
        closing, tag, attrs, selfclose = m.group(1), m.group(2), m.group(3), m.group(4)
        if closing:
            if tag == "g" and len(stack) > 1:
                stack.pop()
            if tag == "style":
                in_style = False
            out.append(m.group(0))
            continue
        if tag == "style":
            in_style = True
        off = stack[-1]
        own = _translate(attrs)
        here = None if off is None or own is None else (off[0] + own[0], off[1] + own[1])
        if tag == "g" and not selfclose:
            stack.append(here)
        if tag == "stop":
            out.append(m.group(0))
            continue

        if tag in ("text", "tspan"):
            under = None
            if here is not None:
                x, y = _num(attrs, "x"), _num(attrs, "y")
                size = _num(attrs, "font-size", 14)
                label = re.sub(r"<[^>]*>", "", svg[m.end():svg.find("</text>", m.end())])
                width = 0.55 * size * len(label.strip())
                anchor = _attr(attrs, "text-anchor") or "start"
                shift = {"start": width / 2, "middle": 0.0, "end": -width / 2}.get(anchor, 0.0)
                px, py = here[0] + x + shift, here[1] + y - size * 0.35
                for x0, y0, x1, y1, col in reversed(shapes):
                    if x0 <= px <= x1 and y0 <= py <= y1:
                        under = col
                        break

            def tfix(mm, under=under):
                name, val = mm.group(1), mm.group(2)
                if not _is_hex(val):
                    return mm.group(0)
                if name == "fill":
                    new = text_colour(val, under)
                elif lum(val) < 0.06:                       # a dark halo: match the ground
                    new = under or PAPER
                else:
                    new = stroke_colour(val)
                return f'{name}="{new}"'
            out.append(f"<{tag}{ATTR.sub(tfix, attrs)}{selfclose}>")
            continue

        box = _bbox(tag, attrs) if tag in SHAPES else None

        if 'data-shade="1"' in attrs:
            out.append(m.group(0))
            continue

        def sfix(mm):
            name, val = mm.group(1), mm.group(2)
            if not _is_hex(val):
                return mm.group(0)
            return f'{name}="{stroke_colour(val) if name == "stroke" else fill_colour(val, box)}"'
        new_attrs = ATTR.sub(sfix, attrs)
        out.append(f"<{tag}{new_attrs}{selfclose}>")

        if tag in SHAPES and here is not None:
            op = min(_num(attrs, "fill-opacity", 1.0), _num(attrs, "opacity", 1.0))
            col = _under_colour(_attr(new_attrs, "fill"), grads)
            if box and col and op >= 0.5:
                x0, y0, x1, y1 = box
                shapes.append((x0 + here[0], y0 + here[1], x1 + here[0], y1 + here[1], col))
    out.append(svg[pos:])
    return "".join(out)

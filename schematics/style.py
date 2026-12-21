"""Shared styling for every Exploring Electronics schematic.

The site uses a light theme (Brad, 2026-12-21: the maker sites are lighter and
more playful), so schematics are drawn in warm ink on a transparent background
and sit straight on the page. Build EVERY schematic through ``site_drawing()``
so the whole site stays visually consistent and no diagram ever ships with the
wrong colours.

This is the single file a future tool migration would need to re-implement —
keep all colour/weight decisions here, never inline them in individual circuit
scripts.
"""

import schemdraw

# Palette: warm ink and a dark amber, tuned to read on the light page.
STROKE = "#2b2417"   # lines and component bodies (warm ink)
LABEL = "#2b2417"    # label text
ACCENT = "#b45309"   # dark amber, the theme accent on paper; use sparingly
LINE_WIDTH = 2.2
FONT_SIZE = 14


def site_drawing(**kwargs):
    """Return a ``schemdraw.Drawing`` pre-styled for the site theme.

    The native SVG backend writes a transparent background, so the schematic
    blends straight into the page. Pass any normal ``Drawing`` kwargs through.
    """
    kwargs.setdefault("show", False)  # never try to pop open a viewer at build time
    d = schemdraw.Drawing(**kwargs)
    d.config(color=STROKE, lw=LINE_WIDTH, fontsize=FONT_SIZE)
    return d

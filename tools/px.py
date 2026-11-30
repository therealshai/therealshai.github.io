"""Tiny pixel-art SVG toolkit: a grid of cells, merged into rects."""
from PIL import Image, ImageDraw, ImageFont

import os
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FONT = {
    "big": (f"{FONTS}/press-start-2p-latin-400-normal.ttf", 8),
    "body": (f"{FONTS}/tiny5-latin-400-normal.ttf", 8),
    "bold": (f"{FONTS}/press-start-2p-latin-400-normal.ttf", 8),
    "tiny": (f"{FONTS}/silkscreen-latin-400-normal.ttf", 8),
}

# palette
INK = "#3b3530"
CREAM = "#fbf5e9"
PAPER = "#f3e8d3"
SAGE = "#8fae84"
SAGE_D = "#5f7f58"
SAGE_L = "#c5d9b8"
PINK = "#f4b6b0"
PINK_D = "#e0877f"
BUTTER = "#f6d98a"
SKY = "#bfe0e6"
SKY2 = "#d6ecec"
SKY3 = "#e8f4ef"
WOOD = "#b98256"
WOOD_D = "#8a5a3a"
LILAC = "#c9b6e4"
BLUE = "#8db4d9"
GINGER = "#f0a868"
WHITE = "#ffffff"


def text_cells(text, font="body"):
    """Return (set of (x,y), width, height) for text rendered with no antialiasing."""
    path, size = FONT[font]
    f = ImageFont.truetype(path, size)
    w = int(f.getlength(text)) + 4
    h = size * 2
    im = Image.new("1", (w, h), 0)
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    d.text((0, 0), text, font=f, fill=1)
    pts = {(x, y) for y in range(h) for x in range(w) if im.getpixel((x, y))}
    if not pts:
        return set(), 0, 0
    minx = min(p[0] for p in pts); maxx = max(p[0] for p in pts)
    # vertical: keep baseline consistent, crop to font's cap box
    top = {"big": 0, "body": 0, "bold": 0, "tiny": 0}[font]
    miny = min(p[1] for p in pts)
    maxy = max(p[1] for p in pts)
    pts = {(x - minx, y - miny) for x, y in pts}
    return pts, maxx - minx + 1, maxy - miny + 1


def text_box(text, font="body"):
    """Consistent-height box: crop relative to a reference string so lines align."""
    path, size = FONT[font]
    f = ImageFont.truetype(path, size)
    ref = "Hdgjpqy|"
    w = int(f.getlength(text)) + 4
    h = size * 2
    im = Image.new("1", (w, h), 0); d = ImageDraw.Draw(im); d.fontmode = "1"
    d.text((0, 0), text, font=f, fill=1)
    rim = Image.new("1", (200, h), 0); rd = ImageDraw.Draw(rim); rd.fontmode = "1"
    rd.text((0, 0), "H", font=f, fill=1)
    rp = [y for y in range(h) for x in range(200) if rim.getpixel((x, y))]
    cap_top = min(rp)
    pts = {(x, y) for y in range(h) for x in range(w) if im.getpixel((x, y))}
    minx = min(p[0] for p in pts) if pts else 0
    maxx = max(p[0] for p in pts) if pts else 0
    pts = {(x - minx, y - cap_top) for x, y in pts}
    return pts, maxx - minx + 1


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.cells = {}            # (x,y) -> color, base layer
        self.layers = []           # (css_class, {(x,y):color})

    def set(self, x, y, c, layer=None):
        tgt = self.cells if layer is None else layer
        if 0 <= x < self.w and 0 <= y < self.h:
            if c is None:
                tgt.pop((x, y), None)
            else:
                tgt[(x, y)] = c

    def rect(self, x, y, w, h, c, layer=None):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, c, layer)

    def hline(self, x, y, w, c, layer=None):
        self.rect(x, y, w, 1, c, layer)

    def vline(self, x, y, h, c, layer=None):
        self.rect(x, y, 1, h, c, layer)

    def frame(self, x, y, w, h, fill, border=INK, layer=None):
        """Rounded pixel box (corners cut) with 1px border."""
        self.rect(x + 1, y + 1, w - 2, h - 2, fill, layer)
        self.hline(x + 1, y, w - 2, border, layer)
        self.hline(x + 1, y + h - 1, w - 2, border, layer)
        self.vline(x, y + 1, h - 2, border, layer)
        self.vline(x + w - 1, y + 1, h - 2, border, layer)

    def sprite(self, x, y, rows, pal, layer=None):
        width = len(rows[0])
        for j, row in enumerate(rows):
            assert len(row) == width, (j, row, len(row), width)
            for i, ch in enumerate(row):
                if ch != "." and ch in pal:
                    self.set(x + i, y + j, pal[ch], layer)

    def text(self, x, y, s, c, font="body", layer=None, scale=1):
        pts, w = text_box(s, font)
        for px, py in pts:
            self.rect(x + px * scale, y + py * scale, scale, scale, c, layer)
        return w * scale

    def new_layer(self, cls):
        d = {}
        self.layers.append((cls, d))
        return d

    @staticmethod
    def _rects(cells):
        out = []
        bycolor = {}
        for (x, y), c in cells.items():
            bycolor.setdefault(c, set()).add((x, y))
        for c, pts in bycolor.items():
            rows = {}
            for x, y in pts:
                rows.setdefault(y, []).append(x)
            # horizontal runs, then merge identical runs vertically
            runs = {}
            for y, xs in rows.items():
                xs.sort()
                start = prev = xs[0]
                for x in xs[1:] + [None]:
                    if x is not None and x == prev + 1:
                        prev = x
                        continue
                    runs.setdefault((start, prev - start + 1), []).append(y)
                    if x is not None:
                        start = prev = x
            for (x0, w), ys in runs.items():
                ys.sort()
                s = p = ys[0]
                for y in ys[1:] + [None]:
                    if y is not None and y == p + 1:
                        p = y
                        continue
                    out.append(f'<rect x="{x0}" y="{s}" width="{w}" height="{p - s + 1}" fill="{c}"/>')
                    if y is not None:
                        s = p = y
        return "".join(out)

    def svg(self, scale=4, css="", title="", extra=""):
        W, H = self.w, self.h
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*scale}" height="{H*scale}" shape-rendering="crispEdges" role="img" aria-label="{title}">',
            f"<title>{title}</title>",
        ]
        if css:
            parts.append(f"<style>{css}</style>")
        parts.append(self._rects(self.cells))
        for cls, d in self.layers:
            parts.append(f'<g class="{cls}">{self._rects(d)}</g>')
        parts.append(extra)
        parts.append("</svg>")
        return "".join(parts)

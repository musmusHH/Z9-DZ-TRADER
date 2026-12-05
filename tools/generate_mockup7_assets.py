#!/usr/bin/env python3
"""Generate the Mockup 7 24-bit BMP skin assets using only Python stdlib.

These files are static, text-free UI artwork. Dynamic values remain MQL4 labels.
"""
from __future__ import annotations

import math
import struct
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "Z9_DZTrader_PRO_v5.69" / "MQL4" / "Images" / "Z9_DZTrader_PRO"

CHART = (19, 23, 34)       # #131722
PANEL = (17, 27, 44)       # #111B2C
CARD = (14, 23, 38)        # #0E1726
CARD2 = (18, 30, 48)       # subtle lift
BORDER = (33, 51, 78)      # #21334E
MUTED = (140, 155, 180)    # #8C9BB4
CYAN = (34, 211, 238)      # #22D3EE
GREEN = (34, 197, 94)      # #22C55E
RED = (239, 68, 68)        # #EF4444
AMBER = (245, 158, 11)     # #F59E0B
VIOLET = (139, 92, 246)    # #8B5CF6
LIME = (163, 230, 53)      # #A3E635
GOLD = (233, 196, 106)     # #E9C46A


def mix(a, b, t):
    return tuple(round(a[i] * (1.0 - t) + b[i] * t) for i in range(3))


class Bitmap:
    def __init__(self, w: int, h: int, bg=CHART):
        self.w, self.h = w, h
        self.buf = bytearray(bytes((bg[2], bg[1], bg[0])) * (w * h))  # BGR rows, top-down in memory

    def rect(self, x: int, y: int, w: int, h: int, color):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        if x0 >= x1 or y0 >= y1:
            return
        px = bytes((color[2], color[1], color[0]))
        row = px * (x1 - x0)
        for yy in range(y0, y1):
            off = (yy * self.w + x0) * 3
            self.buf[off:off + len(row)] = row

    def rounded(self, x: int, y: int, w: int, h: int, r: int, fill, border=None, bw=1):
        if w <= 0 or h <= 0:
            return
        r = max(0, min(r, w // 2, h // 2))
        if border is not None and bw > 0:
            self._rounded_fill(x, y, w, h, r, border)
            self._rounded_fill(x + bw, y + bw, w - 2 * bw, h - 2 * bw, max(0, r - bw), fill)
        else:
            self._rounded_fill(x, y, w, h, r, fill)

    def _rounded_fill(self, x: int, y: int, w: int, h: int, r: int, color):
        if w <= 0 or h <= 0:
            return
        x0, x1 = max(0, x), min(self.w, x + w)
        y0, y1 = max(0, y), min(self.h, y + h)
        if x0 >= x1 or y0 >= y1:
            return
        r = max(0, min(r, w // 2, h // 2))
        px = bytes((color[2], color[1], color[0]))
        for yy in range(y0, y1):
            dy = min(yy - y, y + h - 1 - yy)
            inset = 0
            if r and dy < r:
                inset = max(0, r - int(math.sqrt(max(0.0, r * r - (r - dy) * (r - dy)))))
            left = max(x0, x + inset)
            right = min(x1, x + w - inset)
            if left < right:
                off = (yy * self.w + left) * 3
                row = px * (right - left)
                self.buf[off:off + len(row)] = row

    def line_h(self, x: int, y: int, w: int, color, thickness=1):
        self.rect(x, y, w, thickness, color)

    def line_v(self, x: int, y: int, h: int, color, thickness=1):
        self.rect(x, y, thickness, h, color)

    def dashed_h(self, x: int, y: int, w: int, color, dash=3, gap=4):
        pos = x
        while pos < x + w:
            self.rect(pos, y, min(dash, x + w - pos), 1, color)
            pos += dash + gap

    def save(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        row_raw = self.w * 3
        pad = (4 - row_raw % 4) % 4
        image_size = (row_raw + pad) * self.h
        file_size = 14 + 40 + image_size
        header = b"BM" + struct.pack("<IHHI", file_size, 0, 0, 54)
        info = struct.pack("<IiiHHIIiiII", 40, self.w, self.h, 1, 24, 0, image_size, 2835, 2835, 0, 0)
        with path.open("wb") as f:
            f.write(header)
            f.write(info)
            zero = b"\0" * pad
            for yy in range(self.h - 1, -1, -1):
                off = yy * row_raw
                f.write(self.buf[off:off + row_raw])
                if pad:
                    f.write(zero)


def panel(w, h, accent):
    b = Bitmap(w, h, CHART)
    b.rounded(0, 0, w, h, 13, PANEL, BORDER, 1)
    b.line_h(12, 1, w - 24, accent, 2)
    return b


def well(b, x, y, w, h, accent=None, radius=7):
    b.rounded(x, y, w, h, radius, CARD, BORDER, 1)
    if accent:
        b.line_h(x + radius, y + 1, max(1, w - 2 * radius), accent, 1)


def make_hud():
    w, h = 402, 345
    b = panel(w, h, GOLD)
    b.line_h(12, 33, w - 24, BORDER, 1)
    # Account snapshot and risk/performance wells.
    well(b, 10, 39, 186, 236, CYAN, 8)
    well(b, 206, 39, 186, 236, GOLD, 8)
    b.line_h(18, 69, 170, BORDER, 1)
    b.line_h(18, 108, 170, BORDER, 1)
    b.line_h(18, 147, 170, BORDER, 1)
    b.line_h(18, 186, 170, BORDER, 1)
    for yy in (80, 106, 132, 158, 184, 210, 236):
        b.line_h(214, yy, 170, BORDER, 1)
    b.line_h(10, 282, 382, BORDER, 1)
    b.rounded(10, 286, 382, 48, 7, CARD, BORDER, 1)
    b.line_h(18, 308, 366, BORDER, 1)
    return b


def make_analyser():
    w, h = 871, 345
    b = panel(w, h, VIOLET)
    b.line_h(12, 42, w - 24, BORDER, 1)
    # The selected design's three clear analyser zones: daily table, summary, periods.
    well(b, 10, 50, 385, 283, VIOLET, 8)
    well(b, 403, 50, 210, 283, CYAN, 8)
    well(b, 621, 50, 240, 283, VIOLET, 8)
    b.rounded(18, 77, 369, 22, 4, CARD2, BORDER, 1)
    for yy in (103, 132, 161, 190, 219, 248, 277, 306):
        b.line_h(18, yy, 369, BORDER, 1)
    for yy in (99, 134, 169, 204, 239, 274, 309):
        b.line_h(411, yy, 194, BORDER, 1)
    for row in range(4):
        yy = 91 + row * 57
        b.rounded(629, yy, 224, 49, 5, CARD2, BORDER, 1)
        b.line_h(637, yy + 23, 208, BORDER, 1)
    return b


def make_equity():
    w, h = 610, 290
    b = panel(w, h, LIME)
    b.line_h(12, 32, w - 24, BORDER, 1)
    well(b, 10, 40, 178, 202, CYAN, 7)
    well(b, 196, 36, 402, 207, LIME, 7)
    for yy in (70, 99, 128, 157, 186, 215):
        b.line_h(18, yy, 162, BORDER, 1)
    # Quiet plotting well; the real curve/grid are rasterized dynamically over it.
    plot = CARD
    b.rounded(202, 42, 390, 195, 4, plot, BORDER, 1)
    for yy in (82, 121, 160, 199, 230):
        b.dashed_h(210, yy, 374, (29, 44, 64), 2, 5)
    b.line_h(10, 249, 588, BORDER, 1)
    b.rounded(10, 253, 588, 27, 5, CARD, BORDER, 1)
    return b


def make_matrix():
    w, h = 663, 290
    b = panel(w, h, CYAN)
    b.line_h(12, 32, w - 24, BORDER, 1)
    for row in range(3):
        for col in range(3):
            xx = 10 + col * 216
            yy = 34 + row * 85
            well(b, xx, yy, 210, 79, None, 7)
    return b

STATE = {
    "off": MUTED,
    "wait": (92, 112, 145),
    "pend": AMBER,
    "buy": GREEN,
    "sell": RED,
    "be": CYAN,
    "trail": LIME,
    "salv": (249, 115, 22),
}


def make_cell(state):
    accent = STATE[state]
    fill = mix(CARD, accent, 0.10 if state != "off" else 0.025)
    b = Bitmap(210, 79, CARD)
    b.rounded(0, 0, 210, 79, 7, fill, mix(BORDER, accent, 0.72), 1)
    b.rounded(1, 1, 3, 77, 2, accent, None)
    b.line_h(9, 18, 193, mix(BORDER, accent, 0.25), 1)
    b.line_h(9, 38, 193, BORDER, 1)
    b.line_h(9, 58, 193, BORDER, 1)
    return b


def make_countdown(minimized=False):
    h = 26 if minimized else 34
    b = Bitmap(118, h, CHART)
    b.rounded(0, 0, 118, h, 7, PANEL, CYAN, 1)
    b.line_h(7, 1, 104, CYAN, 2)
    b.line_h(7, 15 if not minimized else 11, 104, BORDER, 1)
    return b


def write_readme():
    text = """MOCKUP 7 MQL4 SKIN ASSETS\n\nThese are new 24-bit BMP assets generated for the selected GOLD X9 Mockup 7 layout.\nThey contain no dynamic text; live values and captions remain MQL4 objects.\n\nAssets:\n  m7_hud.bmp         402x345\n  m7_analyser.bmp    871x345\n  m7_equity.bmp      610x290\n  m7_matrix.bmp      663x290\n  m7_countdown.bmp   118x34\n  m7_countdown_min.bmp 118x26\n  m7_cell_<state>.bmp 210x79 for off/wait/pend/buy/sell/be/trail/salv\n\nThe original skin bitmaps are retained for legacy layout compatibility. The updated\nMockup 7 source references these m7_* assets at the approved base chart geometry.\n"""
    (OUT / "README_MOCKUP7_ASSETS.txt").write_text(text)


def main():
    assets = {
        "m7_hud.bmp": make_hud(),
        "m7_analyser.bmp": make_analyser(),
        "m7_equity.bmp": make_equity(),
        "m7_matrix.bmp": make_matrix(),
        "m7_countdown.bmp": make_countdown(),
        "m7_countdown_min.bmp": make_countdown(minimized=True),
    }
    for state in STATE:
        assets[f"m7_cell_{state}.bmp"] = make_cell(state)
    for name, bitmap in assets.items():
        bitmap.save(OUT / name)
    write_readme()
    print(f"Generated {len(assets)} Mockup 7 BMP assets in {OUT}")


if __name__ == "__main__":
    main()

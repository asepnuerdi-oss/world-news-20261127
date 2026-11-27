#!/usr/bin/env python3
"""Draw the 1024x1024 'world news of Friday 27 November 2026' image.

Pure PIL drawing, fixed geometry, no randomness, no clock, no network.
Output: world-news-2026-11-27.png next to this script.

Stories are the real world news of Friday 27 November 2026, researched
from the 10 Things daily briefing and the wires it cites (Reuters, AP,
BBC, CNN, Washington Post, UNCTAD); see NEWS_SOURCES.md for the source
headline behind every panel.

Layout: navy masthead with the date, one wide lead card with a drawn
night scene of the Kuwait drone attack, a 2x2 grid of story cards each
with its own small pictogram, a bottom row of three short headlines,
and a source footer.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "world-news-2026-11-27.png")

W = H = 1024
PAPER = (244, 240, 230)
CARD = (255, 255, 255)
INK = (18, 22, 34)
MUTED = (96, 100, 114)
NAVY = (13, 27, 51)
NAVY_SOFT = (28, 48, 84)
RED = (178, 34, 52)
RED_SOFT = (214, 74, 88)
GOLD = (201, 154, 52)
TEAL = (24, 120, 110)
SKY = (16, 30, 58)
SAND = (206, 164, 110)
SAND_DARK = (172, 128, 80)
WHITE = (255, 255, 255)
OFFWHITE = (232, 236, 244)
RULE = (210, 203, 188)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, fill, max_w, leading):
    """Draw wrapped text; return the y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, xy, text, color=RED):
    draw.text(xy, text, font=font(SANS_B, 19), fill=color)


def headline(draw, xy, text, size, max_w, leading, fill=INK):
    return para(draw, xy, text, font(SERIF_B, size), fill, max_w, leading)


def draw_stars(draw, box, count=26):
    """Fixed stars from a tiny deterministic hash (no randomness)."""
    x0, y0, x1, y1 = box
    for i in range(count):
        h = (i * 2654435761) % 1000003
        sx = x0 + (h % (x1 - x0 - 8)) + 4
        sy = y0 + ((h // 97) % (y1 - y0 - 8)) + 4
        r = 1 + (h % 2)
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=OFFWHITE)


def draw_drone_scene(draw, box):
    """Night desert with a radar dish and a drone silhouette."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    draw_stars(draw, (x0, y0, x1, y0 + (y1 - y0) * 2 // 3))
    # Moon
    draw.ellipse([x1 - 78, y0 + 22, x1 - 34, y0 + 66], fill=(235, 228, 196))
    draw.ellipse([x1 - 66, y0 + 30, x1 - 52, y0 + 44], fill=(214, 204, 168))
    # Dunes
    draw.polygon([(x0, y1), (x0, y1 - 52), (x0 + 130, y1 - 88),
                  (x0 + 260, y1 - 46), (x0 + 340, y1 - 70), (x1, y1 - 30),
                  (x1, y1)], fill=SAND_DARK)
    draw.polygon([(x0, y1), (x0, y1 - 26), (x0 + 170, y1 - 58),
                  (x0 + 330, y1 - 18), (x1, y1 - 44), (x1, y1)], fill=SAND)
    # Radar dish on a mast
    mx, my = x0 + 92, y1 - 96
    draw.line([mx, my, mx, y1 - 30], fill=INK, width=6)
    draw.line([mx - 26, y1 - 30, mx + 26, y1 - 30], fill=INK, width=6)
    draw.arc([mx - 40, my - 46, mx + 40, my + 26], 200, 340, fill=OFFWHITE, width=5)
    draw.line([mx, my - 8, mx + 34, my - 34], fill=OFFWHITE, width=4)
    # Drone silhouette with a red warning light
    dx, dy = x0 + 218, y0 + 74
    draw.line([dx - 42, dy - 8, dx + 42, dy - 8], fill=INK, width=3)
    draw.ellipse([dx - 30, dy - 6, dx + 30, dy + 12], fill=INK)
    draw.line([dx - 12, dy + 12, dx - 22, dy + 26], fill=INK, width=3)
    draw.line([dx + 12, dy + 12, dx + 22, dy + 26], fill=INK, width=3)
    draw.ellipse([dx - 4, dy - 16, dx + 4, dy - 8], fill=RED_SOFT)
    draw.ellipse([dx - 2, dy - 14, dx + 2, dy - 10], fill=(255, 120, 120))
    # Smoke plume and fire from the ground strike
    sx = x0 + 300
    for i, (ox, oy, r) in enumerate([(0, 0, 16), (10, -18, 20), (24, -34, 24), (40, -48, 18)]):
        shade = 120 + i * 18
        draw.ellipse([sx + ox - r, y1 - 96 + oy - r, sx + ox + r, y1 - 96 + oy + r],
                     fill=(shade, shade, shade + 8))
    draw.ellipse([sx - 8, y1 - 100, sx + 34, y1 - 78], fill=(232, 120, 40))
    draw.ellipse([sx + 2, y1 - 96, sx + 24, y1 - 82], fill=(250, 190, 60))


def glyph_globe(draw, cx, cy, r, color):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=4)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=color, width=3)
    draw.line([cx - r, cy, cx + r, cy], fill=color, width=3)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 0, 180, fill=color, width=3)


def glyph_missile(draw, cx, cy, r, color):
    draw.line([cx - r, cy + r, cx + r, cy - r], fill=color, width=7)
    draw.polygon([(cx + r, cy - r), (cx + r - 12, cy - r + 2), (cx + r - 2, cy - r + 12)],
                 fill=color)
    draw.line([cx - r + 6, cy + r - 14, cx - r + 18, cy + r - 2], fill=color, width=4)
    draw.line([cx - r + 14, cy + r - 6, cx - r + 2, cy + r + 6], fill=color, width=4)


def glyph_bank(draw, cx, cy, r, color):
    draw.polygon([(cx - r, cy - r // 2), (cx + r, cy - r // 2), (cx, cy - r)],
                 fill=color)
    for i in (-1, 0, 1):
        draw.rectangle([cx + i * (r // 2) - 3, cy - r // 3, cx + i * (r // 2) + 3,
                        cy + r // 2], fill=color)
    draw.rectangle([cx - r, cy + r // 2, cx + r, cy + r // 2 + 5], fill=color)


def glyph_virus(draw, cx, cy, r, color):
    draw.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=color)
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        x1, y1 = cx + int((r // 2) * math.cos(a)), cy + int((r // 2) * math.sin(a))
        x2, y2 = cx + int(r * math.cos(a)), cy + int(r * math.sin(a))
        draw.line([x1, y1, x2, y2], fill=color, width=4)
        draw.ellipse([x2 - 4, y2 - 4, x2 + 4, y2 + 4], fill=color)


def card(draw, box, band, glyph, kick, head, body):
    """One grid story card: coloured band, pictogram disc, kicker, headline, body."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=CARD, outline=RULE, width=2)
    draw.rectangle([x0, y0, x1, y0 + 8], fill=band)
    cx, cy, r = x0 + 46, y0 + 52, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=band)
    glyph(draw, cx, cy, 15, WHITE)
    kicker(draw, (x0 + 84, y0 + 38), kick)
    y = headline(draw, (x0 + 24, y0 + 84), head, 26, x1 - x0 - 48, 31)
    para(draw, (x0 + 24, y + 8), body, font(SANS, 16), MUTED,
         x1 - x0 - 48, 21)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead: 0..110, red rule 110..116 ----
    d.rectangle([0, 0, W, 110], fill=NAVY)
    d.rectangle([0, 110, W, 116], fill=RED)
    d.text((28, 20), "WORLD NEWS", font=font(SERIF_B, 52), fill=WHITE)
    d.text((28, 78), "THE DAY IN ONE IMAGE", font=font(SANS_B, 16), fill=(168, 182, 205))
    date = "FRIDAY 27 NOVEMBER 2026"
    dw = d.textlength(date, font=font(SANS_B, 25))
    d.text((W - 28 - dw, 24), date, font=font(SANS_B, 25), fill=WHITE)
    d.text((W - 28 - d.textlength("27 NOV 2026", font=font(SANS_B, 16)), 78),
           "27 NOV 2026", font=font(SANS_B, 16), fill=(168, 182, 205))

    # ---- Lead card: 126..410 ----
    lx0, ly0, lx1, ly1 = 28, 126, 996, 410
    d.rectangle([lx0, ly0, lx1, ly1], fill=CARD, outline=RULE, width=2)
    d.rectangle([lx0, ly0, lx0 + 8, ly1], fill=RED)
    tx = lx0 + 30
    kicker(d, (tx, ly0 + 18), "MIDDLE EAST  ·  KUWAIT")
    y = headline(d, (tx, ly0 + 48), "Two Italians killed in Kuwait drone attack",
                 40, 560, 46)
    para(d, (tx, y + 10),
         "A drone hit an air-defence site in Kuwait, killing two Italian "
         "technicians who maintained its radar kit. Kuwait and Italy "
         "blame Iran; Tehran denies it, calling the attack a "
         "\u2018false flag\u2019.",
         font(SANS, 22), INK, 560, 29)
    draw_drone_scene(d, (lx0 + 610, ly0 + 16, lx1 - 16, ly1 - 16))

    # ---- 2x2 grid: rows 426..630 and 646..850 ----
    gx = [(28, 498), (526, 996)]
    gy = [(426, 630), (646, 850)]
    card(d, (gx[0][0], gy[0][0], gx[0][1], gy[0][1]), NAVY_SOFT, glyph_globe,
         "UKRAINE WAR  ·  DIPLOMACY",
         "Trump tells Putin: end the aggression in Europe",
         "Washington widens the peace push after Russian jets crossed "
         "into Polish airspace.")
    card(d, (gx[1][0], gy[0][0], gx[1][1], gy[0][1]), RED, glyph_missile,
         "ASIA  ·  KOREA",
         "North Korea \u2018suspends\u2019 arms aid to Russia",
         "Pyongyang halts missile and shell deliveries after a row "
         "with Moscow over Seoul.")
    card(d, (gx[0][0], gy[1][0], gx[0][1], gy[1][1]), TEAL, glyph_bank,
         "EUROPE  ·  ECONOMY",
         "De Cos picked as the next ECB chief",
         "The ex-Spanish central banker succeeds Lagarde on 7 February "
         "as eurozone inflation runs at 4%.")
    card(d, (gx[1][0], gy[1][0], gx[1][1], gy[1][1]), GOLD, glyph_virus,
         "AFRICA  ·  HEALTH",
         "Congo Ebola cases pass 12,000",
         "The fastest-growing Ebola outbreak on record: 12,021 cases, "
         "5,904 dead; fighting blocks aid.")

    # ---- Bottom strip: three short headlines ----
    d.text((28, 866), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
    d.line([150, 876, 996, 876], fill=RULE, width=2)
    strips = [
        ("EGYPT", "Fuel tanker fire near Cairo kills at least 31"),
        ("BRITAIN", "100,000 veterans contacted in first recall drive since the Cold War"),
        ("TRADE", "US allies reject new tariff plan on 14 economies"),
    ]
    sw = (996 - 28) // 3
    for i, (kick, head) in enumerate(strips):
        sx = 28 + i * sw
        d.rectangle([sx, 892, sx + 12, 904], fill=RED)
        d.text((sx + 22, 884), kick, font=font(SANS_B, 17), fill=RED)
        para(d, (sx, 910), head, font(SANS_B, 20), INK, sw - 24, 25)

    # ---- Footer ----
    d.line([28, 988, 996, 988], fill=RULE, width=2)
    foot = "Sources: Reuters · AP · BBC · CNN · Washington Post · UNCTAD — Friday 27 November 2026"
    fw = d.textlength(foot, font=font(SANS, 15))
    d.text(((W - fw) / 2, 996), foot, font=font(SANS, 15), fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()

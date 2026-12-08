#!/usr/bin/env python3
"""Draw the AgentQuest Passport pictures with code (no network, no fonts
from a CDN — only DejaVu fonts already on this machine).

Outputs (run twice: same bytes both times):
  badge.png  — 1024x1024: round gold seal, compass at the centre,
                "AGENTQUEST • BNB CHAIN" around the rim, a "VERIFIED
                AGENT" ribbon across it.
  streak.png — 1024x576: a strip of 7 day cells, every checked-in day
                stamped gold, today glowing, labelled "7-DAY STREAK".
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
NAVY = (14, 27, 51)
PANEL = (24, 42, 74)
GOLD = (212, 175, 55)
LIGHT_GOLD = (240, 205, 110)
DARK_GOLD = (160, 128, 32)
CREAM = (245, 235, 205)

SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def draw_arc_text(img, text, cx, cy, radius, start_deg, end_deg, fnt):
    """Draw text along a circle arc, glyph tops pointing outward."""
    n = len(text)
    for i, ch in enumerate(text):
        frac = i / max(n - 1, 1)
        ang = math.radians(start_deg + (end_deg - start_deg) * frac)
        x = cx + radius * math.cos(ang)
        y = cy + radius * math.sin(ang)
        tile = Image.new("RGBA", (90, 90), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        td.text((45, 45), ch, font=fnt, fill=GOLD + (255,), anchor="mm")
        rot = tile.rotate(-(math.degrees(ang) + 90),
                          resample=Image.BICUBIC, center=(45, 45))
        img.alpha_composite(rot, (int(x) - 45, int(y) - 45))


def draw_badge():
    img = Image.new("RGBA", (1024, 1024), NAVY + (255,))
    d = ImageDraw.Draw(img)
    cx, cy = 512, 500
    # faint inner disc so the seal reads on the dark background
    d.ellipse([cx - 430, cy - 430, cx + 430, cy + 430], fill=PANEL + (255,))
    # outer and inner gold rings
    d.ellipse([72, 70, 952, 950], outline=GOLD + (255,), width=16)
    d.ellipse([132, 130, 892, 890], outline=GOLD + (255,), width=6)
    # ring text along the top arc, between the two rings
    draw_arc_text(img, "AGENTQUEST • BNB CHAIN", cx, cy, 410,
                  -152, -28, font(SERIF_BOLD, 58))
    # small stars left and right on the ring line
    for sx in (150, 874):
        d.regular_polygon((sx, cy, 14), 5, rotation=90, fill=GOLD + (255,))
    # compass: four long points + four short points
    for deg, length, width, colour in (
            (-90, 250, 64, GOLD), (0, 250, 64, GOLD),
            (90, 250, 64, GOLD), (180, 250, 64, GOLD),
            (-45, 150, 40, LIGHT_GOLD), (45, 150, 40, LIGHT_GOLD),
            (135, 150, 40, LIGHT_GOLD), (225, 150, 40, LIGHT_GOLD)):
        a = math.radians(deg)
        tip = (cx + length * math.cos(a), cy + length * math.sin(a))
        side = math.radians(deg + 90)
        half = width / 2
        left = (cx + half * math.cos(side), cy + half * math.sin(side))
        right = (cx - half * math.cos(side), cy - half * math.sin(side))
        d.polygon([tip, left, right], fill=colour + (255,))
    d.ellipse([cx - 250, cy - 250, cx + 250, cy + 250],
              outline=LIGHT_GOLD + (255,), width=4)
    # compass letters (radius 260 so "S" stays clear of the ribbon below)
    f_letter = font(SANS_BOLD, 56)
    for letter, deg in (("N", -90), ("E", 0), ("S", 90), ("W", 180)):
        a = math.radians(deg)
        x = cx + 260 * math.cos(a)
        y = cy + 260 * math.sin(a)
        d.text((x, y), letter, font=f_letter, fill=CREAM + (255,),
               anchor="mm")
    d.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=GOLD + (255,))
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=NAVY + (255,))
    # ribbon across the lower part of the seal (below the "S")
    ry0, ry1 = 800, 884
    d.polygon([(150, ry0 + 18), (196, ry0 + 18), (196, ry1 - 18),
               (150, ry1 - 18)], fill=DARK_GOLD + (255,))
    d.polygon([(874, ry0 + 18), (828, ry0 + 18), (828, ry1 - 18),
               (874, ry1 - 18)], fill=DARK_GOLD + (255,))
    d.rectangle([196, ry0, 828, ry1], fill=GOLD + (255,))
    d.polygon([(196, ry0), (236, ry0 + 44), (196, ry0 + 88)],
              fill=LIGHT_GOLD + (255,))
    d.polygon([(828, ry0), (788, ry0 + 44), (828, ry0 + 88)],
              fill=LIGHT_GOLD + (255,))
    d.text((512, (ry0 + ry1) // 2), "VERIFIED AGENT",
           font=font(SANS_BOLD, 62), fill=NAVY + (255,), anchor="mm")
    img.convert("RGB").save(HERE / "badge.png")


def draw_streak():
    img = Image.new("RGBA", (1024, 576), NAVY + (255,))
    d = ImageDraw.Draw(img)
    d.text((512, 78), "7-DAY STREAK", font=font(SANS_BOLD, 76),
           fill=GOLD + (255,), anchor="mm")
    d.text((512, 140), "AGENTQUEST PASSPORT",
           font=font(SANS_BOLD, 34), fill=CREAM + (255,), anchor="mm")
    cell, gap, y0 = 116, 16, 210
    total = 7 * cell + 6 * gap
    x0 = (1024 - total) // 2
    f_check = font(SANS_BOLD, 68)
    f_day = font(SANS_BOLD, 30)
    f_today = font(SANS_BOLD, 34)
    for i in range(7):
        x = x0 + i * (cell + gap)
        today = i == 6
        if today:
            # glow: three expanding translucent gold frames behind the cell
            for grow, alpha in ((26, 40), (16, 70), (7, 110)):
                glow = Image.new("RGBA", (1024, 576), (0, 0, 0, 0))
                gd = ImageDraw.Draw(glow)
                gd.rounded_rectangle(
                    [x - grow, y0 - grow, x + cell + grow, y0 + cell + grow],
                    radius=28 + grow, fill=GOLD + (alpha,))
                img.alpha_composite(glow)
            d = ImageDraw.Draw(img)
            fill = LIGHT_GOLD
        else:
            fill = GOLD
        d.rounded_rectangle([x, y0, x + cell, y0 + cell], radius=22,
                            fill=fill + (255,))
        d.text((x + cell // 2, y0 + cell // 2), "\u2713",
               font=f_check, fill=NAVY + (255,), anchor="mm")
        d.text((x + cell // 2, y0 + cell + 34), f"DAY {i + 1}",
               font=f_day, fill=CREAM + (255,), anchor="mm")
        if today:
            d.text((x + cell // 2, y0 + cell + 78), "TODAY",
                   font=f_today, fill=LIGHT_GOLD + (255,), anchor="mm")
    img.convert("RGB").save(HERE / "streak.png")


if __name__ == "__main__":
    draw_badge()
    draw_streak()
    print("badge.png + streak.png written")

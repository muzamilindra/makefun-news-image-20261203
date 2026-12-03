#!/usr/bin/env python3
"""Render the '3 December 2026 world news' summary image (1024x1024 PNG)."""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG_TOP = (11, 16, 28)
BG_BOT = (21, 29, 47)
CARD = (24, 32, 49)
CARD_EDGE = (46, 59, 86)
WHITE = (244, 247, 252)
MUTED = (152, 166, 191)
ACCENT = (255, 124, 92)
ACCENT2 = (98, 192, 255)
GOLD = (255, 201, 92)
GREEN = (146, 232, 168)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), BG_TOP)
d = ImageDraw.Draw(img)

# soft vertical gradient
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(
        int(BG_TOP[0] + (BG_BOT[0] - BG_TOP[0]) * t),
        int(BG_TOP[1] + (BG_BOT[1] - BG_TOP[1]) * t),
        int(BG_TOP[2] + (BG_BOT[2] - BG_TOP[2]) * t)))

# ---------------- header ----------------
d.rectangle([0, 0, W, 128], fill=(8, 12, 22))
d.rectangle([0, 128, W, 133], fill=ACCENT)

d.text((44, 24), "WORLD NEWS  ·  THURSDAY", font=f(BOLD, 22), fill=ACCENT)
d.text((44, 58), "3 DECEMBER 2026", font=f(BOLD, 52), fill=WHITE)
d.text((W - 44, 44), "SIX STORIES", font=f(BOLD, 20), fill=MUTED, anchor="ra")
d.text((W - 44, 72), "ONE IMAGE  ·  ONE DAY", font=f(BOLD, 20), fill=MUTED, anchor="ra")

# ---------------- cards ----------------
cards = [
    ("EUROPE", ACCENT, "Russian strikes kill 24 in Ukraine;", "German embassy hit in Kyiv", "burst"),
    ("UNITED STATES", ACCENT2, "Senate passes Epstein files bill", "and sends it to Trump to sign", "doc"),
    ("EAST ASIA", ACCENT2, "Xi hosts Kim Jong Un in Beijing", "on his first state visit", "hands"),
    ("SOUTH ASIA", GOLD, "Nepal confirms 3,915 dead", "from the August flash flood", "wave"),
    ("MIDDLE EAST", ACCENT, "Iran threatens a regionwide reply", "if its energy sites are hit", "derrick"),
    ("MARKETS", GREEN, "Stocks rally a sixth straight day", "the yen slides past 161 a dollar", "chart"),
]

X0 = 40
GAP = 18
CW = (W - 2 * X0 - GAP) // 2
CH = 196
TOP_Y = 160
PAD = 22

for i, (tag, col, l1, l2, glyph) in enumerate(cards):
    r, c = divmod(i, 2)
    x = X0 + c * (CW + GAP)
    y = TOP_Y + r * (CH + GAP)

    d.rounded_rectangle([x, y, x + CW, y + CH], radius=16, fill=CARD, outline=CARD_EDGE, width=2)
    d.rounded_rectangle([x, y, x + 6, y + CH], radius=3, fill=col)
    d.text((x + PAD + 6, y + 16), tag, font=f(BOLD, 16), fill=col)

    # glyph, top-right of the card
    gx, gy = x + CW - 52, y + 56
    if glyph == "burst":
        for a in range(0, 360, 45):
            d.line([(gx, gy), (gx + 24 * math.cos(math.radians(a)), gy + 24 * math.sin(math.radians(a)))],
                   fill=col, width=3)
        d.ellipse([gx - 8, gy - 8, gx + 8, gy + 8], fill=col)
    elif glyph == "doc":
        d.rounded_rectangle([gx - 17, gy - 22, gx + 15, gy + 22], radius=3, outline=col, width=3)
        for k in range(3):
            d.line([(gx - 9, gy - 11 + k * 10), (gx + 7, gy - 11 + k * 10)], fill=col, width=2)
    elif glyph == "hands":
        d.ellipse([gx - 30, gy - 24, gx - 2, gy + 4], outline=col, width=3)
        d.ellipse([gx + 2, gy - 4, gx + 30, gy + 24], outline=col, width=3)
    elif glyph == "wave":
        d.arc([gx - 28, gy - 10, gx + 28, gy + 38], 200, 340, fill=col, width=3)
        d.arc([gx - 28, gy - 26, gx + 28, gy + 22], 200, 340, fill=col, width=3)
    elif glyph == "derrick":
        d.polygon([(gx - 18, gy + 22), (gx + 18, gy + 22), (gx + 5, gy - 22), (gx - 5, gy - 22)],
                  outline=col, width=3)
        d.line([(gx - 12, gy + 5), (gx + 12, gy + 5)], fill=col, width=3)
    elif glyph == "chart":
        d.line([(gx - 24, gy + 16), (gx - 8, gy + 2), (gx + 3, gy + 9), (gx + 24, gy - 18)], fill=col, width=3)
        d.polygon([(gx + 24, gy - 22), (gx + 11, gy - 20), (gx + 21, gy - 10)], fill=col)

    f1 = f(BOLD, 21)
    d.text((x + PAD + 6, y + 52), l1, font=f1, fill=WHITE)
    d.text((x + PAD + 6, y + 84), l2, font=f1, fill=WHITE)

    # thin divider + small context line
    d.line([(x + PAD + 6, y + CH - 46), (x + CW - PAD, y + CH - 46)], fill=(40, 51, 74), width=1)
    d.text((x + PAD + 6, y + CH - 36), {"EUROPE": "Kyiv and other regions, overnight",
                                        "UNITED STATES": "passed the Senate unanimously",
                                        "EAST ASIA": "second day of his China visit",
                                        "SOUTH ASIA": "of 5,285 missing since 26 August",
                                        "MIDDLE EAST": "after strikes on its nuclear sites",
                                        "MARKETS": "sixth session of the global rebound"}[tag],
           font=f(REG, 15), fill=MUTED)

# ---------------- also today ----------------
TY = TOP_Y + 3 * (CH + GAP) + 2
d.rectangle([X0, TY, W - X0, TY + 96], fill=(15, 21, 36), outline=CARD_EDGE, width=2)
d.text((X0 + PAD, TY + 13), "ALSO TODAY", font=f(BOLD, 15), fill=ACCENT)
d.text((X0 + 140, TY + 12),
       "EU budget summit fails after 15 hours of talks  ·  Houthi missile debris hits a Riyadh tower",
       font=f(REG, 17), fill=(209, 217, 232))
d.text((X0 + 140, TY + 38),
       "China and Japan trade air-patrol charges  ·  Taal volcano on alert  ·  Kim leaves Beijing",
       font=f(REG, 17), fill=(209, 217, 232))
d.line([(X0 + PAD, TY + 70), (W - X0 - PAD, TY + 70)], fill=(38, 48, 70), width=1)
d.text((X0 + PAD, TY + 76), "Drawn from wire reports filed on 3 December 2026",
       font=f(REG, 14), fill=MUTED)

img.save("/home/hermes/makefun/work/news-image/repo/entry.png", optimize=True)
print("wrote entry.png")

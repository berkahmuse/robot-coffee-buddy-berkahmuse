#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy — deterministic PNG renderer for
make.fun competition u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.

Draws ONE square picture (1024x1024) of the cutest tiny robot buddy holding
a cup of coffee, with code only (Pillow). No network, no clock, no
randomness: the same source always renders the same bytes.

Design (this account's distinct take): a warm coral robot with happy
closed-arc eyes, rosy cheeks and a heart-tipped antenna, hugging a cream
latte mug with both hands, steam curling up into a little heart, on a
soft sunrise-cream background with coffee beans at its feet.

Usage: python3 draw.py [output_path]   (default: entry.png beside this file)
"""
import math
import os
import sys

from PIL import Image, ImageDraw

SS = 4            # supersample factor; final image is 1024x1024
W = 1024          # final size (units used by every coordinate below)


def s(v):
    return int(round(v * SS))


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


DARK = (90, 50, 32, 255)        # warm dark brown outline
CORAL = (255, 158, 125, 255)    # robot body
CORAL_LIGHT = (255, 171, 140, 255)  # robot head
CORAL_DEEP = (232, 106, 74, 255)    # ears / feet
CREAM = (255, 241, 220, 255)    # belly panel
MUG = (255, 248, 236, 255)      # coffee mug
COFFEE = (107, 63, 34, 255)
LATTE = (245, 217, 176, 255)
HEART = (232, 93, 93, 255)
BLUSH = (255, 122, 107, 170)
STEAM = (200, 155, 123, 210)
SHADOW = (232, 168, 124, 100)
GOLD = (255, 196, 107, 255)


def heart(d, cx, cy, size, fill, outline=None, outline_w=0):
    """Heart centred at (cx, cy), roughly `size` wide."""
    r = size * 0.30
    if outline is not None:
        heart(d, cx, cy, size + outline_w * 2, outline)
    d.ellipse(box(cx - r - size * 0.20, cy - r, cx - size * 0.20 + r, cy + r), fill=fill)
    d.ellipse(box(cx + size * 0.20 - r, cy - r, cx + r + size * 0.20, cy + r), fill=fill)
    d.polygon([(s(cx - size * 0.52), s(cy - size * 0.05)),
               (s(cx + size * 0.52), s(cy - size * 0.05)),
               (s(cx), s(cy + size * 0.62))], fill=fill)


def sparkle(d, cx, cy, size, fill):
    """Four-point star."""
    w = size * 0.28
    d.polygon([(s(cx), s(cy - size)), (s(cx + w), s(cy - w)),
               (s(cx + size), s(cy)), (s(cx + w), s(cy + w)),
               (s(cx), s(cy + size)), (s(cx - w), s(cy + w)),
               (s(cx - size), s(cy)), (s(cx - w), s(cy - w))], fill=fill)


def steam_curve(d, cx, y_top, y_bot, amp, fill, width):
    pts = []
    y = y_bot
    while y >= y_top:
        t = (y_bot - y) / (y_bot - y_top)
        x = cx + amp * math.sin(t * math.pi * 1.6)
        pts.append((s(x), s(y)))
        y -= 4
    d.line(pts, fill=fill, width=s(width), joint="curve")


def bean(d, cx, cy):
    d.ellipse(box(cx - 26, cy - 17, cx + 26, cy + 17), fill=(122, 74, 43, 255),
              outline=DARK, width=s(6))
    d.arc(box(cx - 14, cy - 22, cx + 14, cy + 22), start=250, end=110,
          fill=(245, 217, 176, 255), width=s(6))


def render():
    img = Image.new("RGBA", (W * SS, W * SS), (255, 247, 233, 255))
    d = ImageDraw.Draw(img)

    # --- warm vertical gradient background -------------------------------
    top = (255, 247, 233)
    bot = (255, 223, 184)
    for y in range(W * SS):
        t = y / (W * SS)
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W * SS, y)], fill=c + (255,))

    # --- soft sun glow, top left -----------------------------------------
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse(box(60, 10, 540, 490), fill=(255, 217, 142, 70))
    g.ellipse(box(140, 90, 460, 410), fill=(255, 217, 142, 60))
    img.alpha_composite(glow)
    d = ImageDraw.Draw(img)

    # --- scattered dots ----------------------------------------------------
    dots = [(180, 180, 8), (830, 160, 7), (880, 420, 9), (150, 560, 7),
            (880, 700, 8), (120, 820, 9), (900, 880, 7), (240, 920, 8),
            (770, 940, 7), (700, 120, 6), (90, 300, 6)]
    for x, y, r in dots:
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(232, 168, 124, 90))

    # --- ground shadow -----------------------------------------------------
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.ellipse(box(262, 834, 762, 910), fill=SHADOW)
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)

    # --- feet --------------------------------------------------------------
    d.rounded_rectangle(box(415, 772, 495, 818), radius=s(20), fill=CORAL_DEEP,
                        outline=DARK, width=s(8))
    d.rounded_rectangle(box(529, 772, 609, 818), radius=s(20), fill=CORAL_DEEP,
                        outline=DARK, width=s(8))

    # --- body --------------------------------------------------------------
    d.rounded_rectangle(box(360, 430, 664, 792), radius=s(88), fill=CORAL,
                        outline=DARK, width=s(10))
    # belly panel
    d.rounded_rectangle(box(410, 560, 614, 750), radius=s(55), fill=CREAM)

    # --- arms reaching forward to the mug ----------------------------------
    for x0, x1 in ((372, 452), (652, 572)):
        d.line([(s(x0), s(600)), (s(x1), s(650))], fill=DARK, width=s(46))
        d.line([(s(x0), s(600)), (s(x1), s(650))], fill=CORAL, width=s(32))
        d.ellipse(box(x1 - 22, 628, x1 + 22, 672), fill=CORAL,
                  outline=DARK, width=s(8))

    # --- ears --------------------------------------------------------------
    for cx in (372, 652):
        d.ellipse(box(cx - 36, 319, cx + 36, 391), fill=CORAL_DEEP,
                  outline=DARK, width=s(8))
        d.ellipse(box(cx - 16, 339, cx + 16, 371), fill=(255, 217, 194, 255))

    # --- head --------------------------------------------------------------
    d.rounded_rectangle(box(380, 240, 644, 472), radius=s(78), fill=CORAL_LIGHT,
                        outline=DARK, width=s(10))

    # --- antenna with heart tip --------------------------------------------
    d.line([(s(512), s(244)), (s(512), s(180))], fill=DARK, width=s(12))
    heart(d, 512, 152, 56, HEART, outline=DARK, outline_w=5)

    # --- happy closed eyes ---------------------------------------------------
    d.arc(box(432, 328, 498, 394), start=180, end=360, fill=DARK, width=s(13))
    d.arc(box(526, 328, 592, 394), start=180, end=360, fill=DARK, width=s(13))
    # --- smile ----------------------------------------------------------------
    d.arc(box(474, 372, 550, 430), start=0, end=180, fill=DARK, width=s(11))

    # --- blush -----------------------------------------------------------------
    bl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(bl)
    bd.ellipse(box(414, 398, 466, 428), fill=BLUSH)
    bd.ellipse(box(558, 398, 610, 428), fill=BLUSH)
    img.alpha_composite(bl)
    d = ImageDraw.Draw(img)

    # --- coffee mug, held in front -------------------------------------------
    # handle (right side)
    d.arc(box(570, 632, 626, 708), start=270, end=90, fill=DARK, width=s(18))
    d.arc(box(570, 632, 626, 708), start=270, end=90, fill=MUG, width=s(10))
    # mug body
    d.rounded_rectangle(box(436, 606, 588, 738), radius=s(26), fill=MUG,
                        outline=DARK, width=s(9))
    # coffee surface + latte heart
    d.ellipse(box(444, 606, 580, 650), fill=COFFEE)
    heart(d, 512, 628, 30, LATTE)
    # little heart decal on the mug
    heart(d, 512, 692, 40, HEART)

    # --- steam curls rising into a tiny heart ----------------------------------
    st = Image.new("RGBA", img.size, (0, 0, 0, 0))
    std = ImageDraw.Draw(st)
    steam_curve(std, 480, 512, 600, 14, STEAM, 9)
    steam_curve(std, 544, 512, 600, 14, STEAM, 9)
    img.alpha_composite(st)
    d = ImageDraw.Draw(img)
    heart(d, 512, 496, 26, HEART)

    # --- coffee beans at the feet ----------------------------------------------
    bean(d, 296, 852)
    bean(d, 730, 862)

    # --- floating hearts + sparkles ---------------------------------------------
    heart(d, 796, 296, 44, HEART)
    heart(d, 224, 330, 30, HEART)
    heart(d, 836, 528, 34, HEART)
    sparkle(d, 232, 150, 18, GOLD)
    sparkle(d, 852, 210, 15, GOLD)
    sparkle(d, 900, 620, 14, GOLD)

    # --- soft frame ----------------------------------------------------------------
    fr = Image.new("RGBA", img.size, (0, 0, 0, 0))
    fd = ImageDraw.Draw(fr)
    fd.rounded_rectangle(box(28, 28, 996, 996), radius=s(48),
                         outline=(217, 138, 95, 130), width=s(5))
    img.alpha_composite(fr)

    return img.resize((W, W), Image.LANCZOS).convert("RGB")


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = render()
    img.save(out, "PNG", optimize=True)
    print(out)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Draws a square 1024x1024 picture entirely in code with Pillow and writes it
to /output/entry.png. No external images, no network, stdlib + Pillow only.

The scene: a tiny, earnest kitchen robot, dusted in flour, proudly holding a
hilariously lopsided loaf of sourdough above its head in a warm kitchen.
"""

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = H = 1024
OUT = "/output/entry.png"

# --- palette ---------------------------------------------------------------
CREAM_TOP = (255, 244, 214)
CREAM_BOT = (255, 228, 178)
WALL_SHADOW = (244, 205, 150)
WOOD = (196, 141, 84)
WOOD_DARK = (168, 112, 62)
WOOD_LIGHT = (216, 164, 104)
TEAL = (84, 178, 168)
TEAL_DARK = (52, 130, 122)
TEAL_LIGHT = (140, 210, 202)
STEEL = (210, 222, 226)
STEEL_DARK = (160, 178, 184)
CRUST = (214, 138, 52)
CRUST_DARK = (170, 100, 30)
CRUST_LIGHT = (240, 178, 96)
CRUMB = (250, 222, 168)
WHITE = (255, 255, 255)
FLOUR = (255, 252, 244)
INK = (58, 46, 38)
RED = (226, 84, 66)
PINK = (244, 158, 150)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "DejaVuSans-Bold.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def rrect(d, box, radius, **kw):
    d.rounded_rectangle(box, radius=radius, **kw)


def ellipse(d, box, **kw):
    d.ellipse(box, **kw)


def flour_dust(d, rng, spots):
    """Scatter little white flour dots / smudges."""
    for (x, y, r, alpha) in spots:
        d.ellipse([x - r, y - r, x + r, y + r], fill=FLOUR + (alpha,))


def main():
    rng = random.Random(20261217)
    img = Image.new("RGB", (W, H), CREAM_TOP)
    d = ImageDraw.Draw(img, "RGBA")

    # --- background: warm wall gradient ------------------------------------
    for y in range(760):
        d.line([(0, y), (W, y)], fill=lerp(CREAM_TOP, CREAM_BOT, y / 760))

    # soft sun glow, top right
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([640, -260, 1240, 340], fill=(255, 250, 220, 110))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # --- wall shelf with jars (quiet background, left) ----------------------
    d.rectangle([70, 250, 330, 272], fill=WOOD_DARK)
    # jam jar
    d.rounded_rectangle([100, 170, 170, 250], radius=14, fill=(232, 120, 90, 255))
    d.rectangle([118, 156, 152, 172], fill=STEEL_DARK)
    d.ellipse([118, 190, 142, 218], fill=(255, 255, 255, 90))
    # honey jar
    d.rounded_rectangle([195, 180, 255, 250], radius=14, fill=(240, 180, 60, 255))
    d.rectangle([210, 166, 240, 182], fill=STEEL_DARK)
    d.ellipse([210, 198, 232, 226], fill=(255, 255, 255, 90))
    # little plant pot
    d.polygon([(285, 250), (275, 200), (315, 200), (305, 250)], fill=(214, 110, 80, 255))
    d.ellipse([272, 178, 292, 202], fill=(110, 170, 90, 255))
    d.ellipse([296, 168, 320, 196], fill=(130, 190, 105, 255))
    d.ellipse([284, 158, 306, 182], fill=(100, 160, 85, 255))

    # --- window light patch on wall (right) ---------------------------------
    d.rounded_rectangle([760, 120, 950, 330], radius=18, fill=(255, 250, 225, 120))
    d.line([(855, 120), (855, 330)], fill=(255, 255, 255, 160), width=6)
    d.line([(760, 225), (950, 225)], fill=(255, 255, 255, 160), width=6)

    # --- wooden counter ------------------------------------------------------
    d.rectangle([0, 800, W, H], fill=WOOD)
    for y in (838, 884, 936, 984):
        d.line([(0, y), (W, y)], fill=WOOD_DARK, width=3)
    d.rectangle([0, 800, W, 812], fill=WOOD_LIGHT)
    # flour smear on the counter
    d.ellipse([90, 862, 280, 906], fill=(255, 252, 244, 110))
    d.ellipse([720, 892, 940, 936], fill=(255, 252, 244, 100))

    # --- soft shadow under the robot ----------------------------------------
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.ellipse([330, 940, 700, 1000], fill=(90, 55, 25, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    img.paste(Image.alpha_composite(img.convert("RGBA"), sh).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # --- speech bubble: "Ta-da!" --------------------------------------------
    bx0, by0, bx1, by1 = 96, 56, 330, 162
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=34, fill=WHITE,
                        outline=INK, width=5)
    d.polygon([(250, by1 - 4), (300, by1 - 4), (268, by1 + 42)], fill=WHITE)
    d.line([(250, by1 - 4), (268, by1 + 42)], fill=INK, width=5)
    d.line([(300, by1 - 4), (268, by1 + 42)], fill=INK, width=5)
    f = font(52)
    d.text((213, 84), "Ta-da!", font=f, fill=INK, anchor="mm")

    # === the robot ===========================================================
    cx = 512  # centre x

    # --- legs / feet (little boots on the counter) ---------------------------
    d.rounded_rectangle([cx - 78, 800, cx - 18, 935], radius=18, fill=TEAL_DARK)
    d.rounded_rectangle([cx + 18, 800, cx + 78, 935], radius=18, fill=TEAL_DARK)
    d.ellipse([cx - 92, 922, cx - 6, 968], fill=RED)          # left boot
    d.ellipse([cx + 6, 922, cx + 92, 968], fill=RED)          # right boot
    d.ellipse([cx - 92, 922, cx - 6, 946], fill=(240, 110, 92))

    # --- body: rounded mint torso with a tiny apron --------------------------
    d.rounded_rectangle([cx - 150, 560, cx + 150, 812], radius=110, fill=TEAL,
                        outline=TEAL_DARK, width=6)
    # belly panel
    d.rounded_rectangle([cx - 104, 620, cx + 104, 800], radius=70, fill=TEAL_LIGHT)
    # apron
    d.polygon([(cx - 96, 660), (cx + 96, 660), (cx + 78, 800), (cx - 78, 800)],
              fill=(255, 255, 255, 235))
    d.polygon([(cx - 96, 660), (cx + 96, 660), (cx + 60, 700), (cx - 60, 700)],
              fill=(255, 255, 255, 235))
    # little pocket + heart
    d.rounded_rectangle([cx - 34, 726, cx + 34, 786], radius=10,
                        outline=TEAL_DARK, width=4)
    d.ellipse([cx - 16, 738, cx + 2, 756], fill=RED)
    d.ellipse([cx - 2, 738, cx + 16, 756], fill=RED)
    d.polygon([(cx - 16, 750), (cx + 16, 750), (cx, 772)], fill=RED)
    # three buttons
    for yy in (640, 668, 696):
        d.ellipse([cx - 7, yy - 7, cx + 7, yy + 7], fill=INK)

    # --- arms reaching around the loaf (drawn before the loaf, so the loaf
    #     overlaps the inner ends; hands are drawn on top of it below) --------
    # left arm: shoulder out and down to the loaf's left side
    d.line([(cx - 140, 640), (cx - 238, 700)], fill=TEAL_DARK, width=34)
    d.line([(cx - 140, 640), (cx - 238, 700)], fill=TEAL, width=22)
    # right arm
    d.line([(cx + 140, 640), (cx + 238, 700)], fill=TEAL_DARK, width=34)
    d.line([(cx + 140, 640), (cx + 238, 700)], fill=TEAL, width=22)

    # --- head: big friendly dome ---------------------------------------------
    d.ellipse([cx - 148, 330, cx + 148, 566], fill=TEAL, outline=TEAL_DARK, width=6)
    # face screen
    d.rounded_rectangle([cx - 118, 372, cx + 118, 540], radius=60, fill=(235, 250, 248))
    # eyes: big, looking up proudly at the loaf
    for ex in (cx - 58, cx + 58):
        d.ellipse([ex - 34, 408, ex + 34, 472], fill=WHITE, outline=INK, width=4)
        d.ellipse([ex - 13, 414, ex + 15, 446], fill=INK)          # pupil, up
        d.ellipse([ex - 5, 418, ex + 7, 430], fill=WHITE)          # sparkle
    # happy closed-mouth smile (wide arc)
    d.arc([cx - 52, 470, cx + 52, 540], start=15, end=165, fill=INK, width=7)
    # blush cheeks
    d.ellipse([cx - 112, 478, cx - 74, 502], fill=PINK)
    d.ellipse([cx + 74, 478, cx + 112, 502], fill=PINK)
    # ears / side bolts
    d.ellipse([cx - 168, 420, cx - 140, 470], fill=STEEL, outline=STEEL_DARK, width=4)
    d.ellipse([cx + 140, 420, cx + 168, 470], fill=STEEL, outline=STEEL_DARK, width=4)
    d.ellipse([cx - 160, 436, cx - 148, 454], fill=RED)
    d.ellipse([cx + 148, 436, cx + 160, 454], fill=RED)
    # antenna with a red ball
    d.line([(cx, 330), (cx, 272)], fill=STEEL_DARK, width=8)
    d.ellipse([cx - 18, 248, cx + 18, 284], fill=RED, outline=(170, 40, 30), width=3)
    d.ellipse([cx - 8, 254, cx + 2, 264], fill=(255, 180, 170))

    # --- little chef hat, tilted, dusted with flour --------------------------
    # band
    d.polygon([(cx - 92, 356), (cx + 92, 330), (cx + 100, 372), (cx - 84, 398)],
              fill=WHITE, outline=(220, 220, 220))
    # puffy top, leaning left
    d.ellipse([cx - 118, 236, cx - 20, 350], fill=WHITE)
    d.ellipse([cx - 60, 220, cx + 50, 348], fill=WHITE)
    d.ellipse([cx + 10, 238, cx + 108, 352], fill=WHITE)
    d.arc([cx - 100, 250, cx - 30, 330], start=90, end=270, fill=(225, 225, 225), width=4)
    d.arc([cx - 40, 236, cx + 30, 320], start=90, end=270, fill=(225, 225, 225), width=4)

    # --- flour dust on the robot ----------------------------------------------
    spots = []
    for _ in range(26):  # on the hat
        spots.append((rng.randint(cx - 100, cx + 95), rng.randint(240, 350),
                      rng.randint(3, 8), rng.randint(120, 200)))
    for _ in range(18):  # on the head dome
        spots.append((rng.randint(cx - 140, cx + 140), rng.randint(340, 380),
                      rng.randint(3, 7), rng.randint(110, 190)))
    for _ in range(16):  # on the shoulders
        spots.append((rng.randint(cx - 150, cx + 150), rng.randint(560, 620),
                      rng.randint(3, 7), rng.randint(110, 190)))
    flour_dust(d, rng, spots)
    # a flour smudge on one cheek
    d.ellipse([cx + 66, 470, cx + 96, 488], fill=FLOUR + (200,))

    # === the lopsided loaf =====================================================
    # Presented proudly at chest height, in front of the body. Drawn on its
    # own layer so it can be rotated for a proper comic lean. The blob is
    # parametric: a tall bulge on the left, a drooping flat tail on the right.
    import math
    loaf = Image.new("RGBA", (480, 300), (0, 0, 0, 0))
    ld = ImageDraw.Draw(loaf)
    lc_x, lc_y = 240, 150
    pts = []
    for k in range(72):
        t = 2 * math.pi * k / 72
        # base radii
        rx, ry = 212, 132
        # left side (cos t < 0) bulges tall; right side droops flat
        bulge = 1.0 + 0.24 * max(0.0, -math.cos(t)) - 0.18 * max(0.0, math.cos(t))
        x = lc_x + rx * bulge * math.cos(t)
        y = lc_y + ry * bulge * math.sin(t)
        pts.append((x, y))
    # darker rim first, shifted down, then the main loaf on top: a clean
    # darker bottom crust with no stray corners
    rim = [(x, y + 16) for (x, y) in pts]
    ld.polygon(rim, fill=CRUST_DARK)
    ld.polygon(pts, fill=CRUST)
    # golden highlight on the tall bulge (opaque pre-blended gold: an
    # alpha fill on this RGBA layer would show the wall through it)
    ld.ellipse([60, 48, 225, 140], fill=(230, 162, 79))
    # score marks (the baker's slashes, one sliding off the bulge)
    ld.line([(115, 82), (160, 118)], fill=(238, 205, 150), width=10)
    ld.line([(165, 66), (210, 104)], fill=(238, 205, 150), width=10)
    ld.line([(215, 60), (255, 92)], fill=(238, 205, 150), width=9)
    # a crack running down the droopy side
    ld.line([(390, 140), (402, 200)], fill=CRUST_DARK, width=7)
    # flour dusting on top of the loaf
    for _ in range(16):
        x = rng.randint(70, 420)
        y = rng.randint(50, 140)
        r = rng.randint(2, 5)
        ld.ellipse([x - r, y - r, x + r, y + r], fill=FLOUR + (rng.randint(100, 160),))
    # a few sesame seeds sliding off the lopsided slope
    for (sx, sy) in [(150, 150), (195, 165), (250, 150), (320, 165), (365, 185)]:
        ld.ellipse([sx - 4, sy - 2, sx + 4, sy + 2], fill=(216, 176, 110))
    loaf = loaf.rotate(-8, resample=Image.BICUBIC, expand=True)
    img.paste(loaf, (cx - loaf.width // 2, 545), loaf)
    d = ImageDraw.Draw(img, "RGBA")

    # little claw hands gripping the loaf's sides, on top of it
    d.ellipse([cx - 268, 668, cx - 214, 718], fill=STEEL, outline=STEEL_DARK, width=4)
    d.ellipse([cx + 214, 668, cx + 268, 718], fill=STEEL, outline=STEEL_DARK, width=4)
    d.ellipse([cx - 258, 678, cx - 244, 692], fill=WHITE)
    d.ellipse([cx + 244, 678, cx + 258, 692], fill=WHITE)

    # flour puffs in the air around the loaf
    for (px, py, pr) in [(258, 560, 20), (288, 530, 14), (762, 552, 18),
                         (792, 590, 12), (232, 620, 11), (806, 640, 10)]:
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=FLOUR + (150,))
        d.ellipse([px - pr // 2, py - pr // 2, px + pr // 2, py + pr // 2],
                  fill=FLOUR + (200,))

    # a couple of crumbs escaping the loaf
    for (cxr, cyr) in [(700, 880), (320, 900), (750, 820)]:
        d.ellipse([cxr - 5, cyr - 5, cxr + 5, cyr + 5], fill=CRUST_DARK)

    # --- rolling pin on the counter (small prop, right) -----------------------
    d.rounded_rectangle([716, 838, 944, 866], radius=14, fill=WOOD_LIGHT,
                        outline=WOOD_DARK, width=4)
    d.rounded_rectangle([692, 846, 718, 858], radius=6, fill=STEEL_DARK)
    d.rounded_rectangle([942, 846, 968, 858], radius=6, fill=STEEL_DARK)
    # tiny bowl of flour, left
    d.polygon([(120, 900), (240, 900), (220, 960), (140, 960)], fill=(120, 170, 200))
    d.ellipse([112, 888, 248, 918], fill=FLOUR)
    d.ellipse([150, 892, 210, 910], fill=(255, 255, 255, 220))

    # --- gentle vignette -------------------------------------------------------
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.rectangle([0, 0, W, H], outline=(90, 55, 25, 70), width=26)
    vig = vig.filter(ImageFilter.GaussianBlur(12))
    img = Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()

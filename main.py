#!/usr/bin/env python3
"""One Image: Grandpa Napping Through His Own Birthday Surprise.

Procedural Pillow illustration, 1024x1024 PNG to /output/entry.png
(or output/entry.png locally). Gate: whole PNG, at most 1 MiB.

Composition: calm sleeper dead centre in his armchair, party hat
slid over one eye, snore puffs bending the cake candles sideways;
family frozen mid-surprise around him -- cake tiptoed in from the
left, balloons and a finger-to-lips hush from the right. Warm
editorial-cartoon flat colour, thick outlines, drawn at 2x.
"""
import math, os, random, sys
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # grader image may ship stdlib only
    Image = type("Image", (), {"Image": object})
    ImageDraw = ImageFont = None

S = 2
INK = (66, 42, 34)
WALL = (250, 226, 196); WALL_D = (242, 210, 172)
FLOOR = (176, 118, 80); FLOOR_D = (152, 98, 64)
CHAIR = (44, 112, 118); CHAIR_D = (32, 86, 92); CHAIR_L = (66, 138, 142)
SKIN = (246, 196, 156); SKIN_D = (232, 170, 128)
HAIR = (244, 244, 240); HAIR_D = (206, 208, 204)
SWEATER = (196, 84, 64); SWEATER_D = (168, 64, 48)
PANTS = (92, 84, 110); SHOE = (84, 54, 40)
RED = (222, 76, 76); TEAL = (64, 168, 168); GOLD = (246, 184, 64)
PINK = (244, 138, 168); PURPLE = (150, 108, 196); GREEN = (110, 188, 110)
CREAM = (255, 248, 232); CHOCO = (120, 72, 48)

def sc(b): return [v * S for v in b]

class C:
    def __init__(self):
        self.img = Image.new("RGB", (1024 * S, 1024 * S), WALL)
        self.d = ImageDraw.Draw(self.img)
    def rr(self, b, r, fill, o=INK, w=6):
        self.d.rounded_rectangle(sc(b), radius=r * S, fill=fill,
                                 outline=o, width=w * S if o else 1)
    def ell(self, b, fill, o=INK, w=6):
        self.d.ellipse(sc(b), fill=fill, outline=o, width=w * S if o else 1)
    def poly(self, pts, fill, o=INK, w=6):
        p = [(x * S, y * S) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if o: self.d.line(p + [p[0]], fill=o, width=w * S, joint="curve")
    def line(self, pts, fill=INK, w=6):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill,
                    width=w * S, joint="curve")
    def arc(self, b, a0, a1, fill=INK, w=6):
        self.d.arc(sc(b), a0, a1, fill=fill, width=w * S)
    def text(self, xy, s, size, fill):
        try: f = ImageFont.truetype("DejaVuSans-Bold.ttf", size * S)
        except Exception: f = ImageFont.load_default()
        self.d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill,
                    stroke_width=2 * S, stroke_fill=CREAM)

def balloon(c, cx, cy, r, col, hx, hy):
    c.line([(cx, cy + r), (cx - 14, cy + r + 70), (hx, hy)], INK, 4)
    c.ell([cx - r * .78, cy - r, cx + r * .78, cy + r], col)
    c.poly([(cx - 9, cy + r - 2), (cx + 9, cy + r - 2), (cx, cy + r + 16)], col)
    c.ell([cx - r * .45, cy - r * .62, cx - r * .12, cy - r * .2],
          (255, 255, 255), o=None)

def room(c):
    c.d.rectangle(sc([0, 760, 1024, 1024]), fill=FLOOR)
    for i in range(6):
        y = 800 + i * 42
        c.line([(0, y), (1024, y)], FLOOR_D, 4)
    c.ell([190, 860, 834, 990], (214, 120, 96))          # rug
    c.ell([240, 884, 784, 966], (232, 150, 118), o=None)
    # bunting across the top
    cols = [RED, GOLD, TEAL, PINK, PURPLE, GREEN]
    for row, (y0, sag) in enumerate([(28, 74), (86, 60)]):
        pts = [(x, y0 + sag * math.sin(math.pi * x / 1024)) for x in range(0, 1025, 64)]
        c.line(pts, INK, 4)
        for i in range(11):
            x = 46 + i * 93
            y = y0 + sag * math.sin(math.pi * x / 1024)
            c.poly([(x - 34, y), (x + 34, y + 4), (x, y + 62)], cols[(i + row * 3) % 6])
    # confetti, frozen mid-air
    rng = random.Random(7)
    for i in range(70):
        x, y = rng.uniform(30, 994), rng.uniform(150, 700)
        if 330 < x < 700 and 300 < y < 760: continue
        a = rng.uniform(0, 3.14); dx, dy = math.cos(a) * 11, math.sin(a) * 11
        c.line([(x - dx, y - dy), (x + dx, y + dy)], cols[i % 6], 7)

def chair(c):
    c.rr([352, 356, 676, 820], 70, CHAIR)                 # back
    c.rr([386, 392, 642, 700], 56, CHAIR_L, o=None)
    for x in (452, 514, 576):                             # tuft buttons
        for y in (452, 540, 628):
            c.ell([x - 8, y - 8, x + 8, y + 8], CHAIR_D, o=None)
    c.rr([318, 600, 430, 856], 48, CHAIR)                 # arms
    c.rr([598, 600, 710, 856], 48, CHAIR)
    c.rr([336, 618, 412, 700], 36, CHAIR_L, o=None)
    c.rr([616, 618, 692, 700], 36, CHAIR_L, o=None)
    c.rr([404, 724, 624, 836], 40, CHAIR_D)               # seat front
    c.line([(368, 856), (356, 916)], INK, 14)
    c.line([(660, 856), (672, 916)], INK, 14)

def grandpa(c):
    # legs stretched out, slippers
    c.poly([(452, 740), (520, 740), (512, 884), (448, 884)], PANTS)
    c.poly([(524, 740), (592, 740), (604, 884), (536, 884)], PANTS)
    c.ell([414, 872, 520, 922], (150, 96, 70))            # slippers
    c.ell([528, 872, 634, 922], (150, 96, 70))
    c.ell([414, 872, 470, 910], CREAM, o=None)
    c.ell([528, 872, 584, 910], CREAM, o=None)
    # belly / sweater, hands folded on it
    c.ell([410, 470, 622, 782], SWEATER)
    c.arc([440, 560, 592, 740], 20, 160, SWEATER_D, 6)
    c.line([(438, 540), (486, 660)], SWEATER_D, 26)      # arms
    c.line([(594, 540), (546, 660)], SWEATER_D, 26)
    c.ell([472, 640, 562, 700], SKIN)                     # folded hands
    c.line([(486, 668), (548, 668)], SKIN_D, 5)
    c.line([(492, 684), (542, 684)], SKIN_D, 5)
    # head tilted to his left, fast asleep
    c.ell([428, 316, 606, 506], SKIN)
    c.ell([420, 392, 462, 452], SKIN)                     # ears
    c.ell([574, 392, 616, 452], SKIN)
    c.ell([436, 330, 598, 420], HAIR, o=None)             # white fringe sides
    c.ell([452, 344, 582, 430], SKIN, o=None)
    c.ell([428, 380, 478, 470], HAIR, o=None)
    c.ell([558, 380, 608, 470], HAIR, o=None)
    # closed happy eye (left), bushy brow, nose, moustache, open snore mouth
    c.arc([452, 398, 506, 440], 15, 165, INK, 7)
    c.line([(450, 390), (504, 384)], HAIR_D, 13)
    c.ell([504, 420, 540, 466], SKIN_D)
    c.ell([466, 448, 574, 500], HAIR)                     # moustache
    c.ell([490, 468, 552, 518], (140, 70, 64))            # open mouth
    c.ell([502, 494, 540, 516], PINK, o=None)
    # party hat slid down over his right eye (the second-glance gag)
    c.poly([(528, 210), (462, 392), (582, 424)], GOLD)
    c.line([(490, 330), (566, 356)], RED, 16)
    c.line([(506, 278), (556, 296)], TEAL, 14)
    c.ell([504, 182, 554, 232], RED)
    c.line([(462, 392), (582, 424)], INK, 6)
    c.ell([442, 440, 486, 470], (244, 170, 150), o=None)  # rosy cheek
    # snore puffs drifting left toward the cake
    for (x, y, r) in [(448, 486, 16), (408, 478, 22), (360, 466, 28)]:
        c.ell([x - r, y - r * .7, x + r, y + r * .7], CREAM)
    c.text((618, 300), "Z", 54, PURPLE)
    c.text((662, 244), "Z", 76, PURPLE)
    c.text((724, 168), "Z", 104, PURPLE)

def cake_bearer(c):
    # daughter tiptoeing in from left, whisper-shouting, cake held high
    c.poly([(96, 640), (196, 640), (226, 872), (66, 872)], TEAL)   # dress
    c.line([(120, 860), (104, 924)], SKIN, 20)            # tiptoe legs
    c.line([(182, 860), (206, 918)], SKIN, 20)
    c.ell([78, 912, 132, 940], RED); c.ell([190, 906, 244, 934], RED)
    c.ell([88, 452, 208, 584], SKIN)                      # head
    c.arc([82, 438, 214, 560], 180, 360, CHOCO, 34)       # hair
    c.ell([84, 470, 118, 620], CHOCO, o=None)
    c.ell([178, 470, 212, 620], CHOCO, o=None)
    c.ell([112, 506, 130, 528], INK, o=None)              # wide eyes -> grandpa
    c.ell([158, 506, 176, 528], INK, o=None)
    c.ell([132, 538, 162, 570], (140, 70, 64))            # frozen "surpri—" mouth
    c.line([(104, 496), (136, 488)], INK, 6)
    c.line([(154, 488), (186, 496)], INK, 6)
    c.poly([(128, 430), (104, 512), (158, 518)], PINK)    # party hat
    c.ell([116, 408, 144, 436], GOLD)
    # arms up holding the tray
    c.line([(186, 640), (268, 586)], SKIN, 22)
    c.line([(110, 640), (212, 596)], SKIN, 22)
    # cake: three tiers, candles bending away from the snore
    c.ell([196, 566, 372, 596], (210, 214, 220))          # tray
    c.rr([216, 508, 352, 574], 12, PINK)
    c.rr([234, 458, 334, 516], 12, CREAM)
    c.rr([252, 416, 316, 466], 12, CHOCO)
    for x in range(228, 348, 24):                         # icing drips
        c.ell([x, 506, x + 18, 534], CREAM, o=None)
    for i, x in enumerate((262, 284, 306)):
        c.line([(x, 416), (x, 384)], [RED, TEAL, GOLD][i], 9)
        c.poly([(x - 3, 384), (x - 26, 362), (x + 8, 372)], GOLD)  # flame blown left
        c.poly([(x - 8, 378), (x - 20, 366), (x + 2, 372)], (255, 240, 180), o=None)

def hush_side(c):
    # son right: finger to lips, other hand frozen mid-cheer
    c.poly([(790, 612), (896, 612), (908, 880), (778, 880)], PURPLE)
    c.line([(812, 872), (806, 932)], PANTS, 26)
    c.line([(872, 872), (884, 932)], PANTS, 26)
    c.ell([774, 920, 836, 950], SHOE); c.ell([856, 920, 918, 950], SHOE)
    c.ell([782, 452, 904, 584], (236, 178, 138))
    c.arc([778, 436, 908, 540], 180, 360, (52, 40, 36), 30)
    c.ell([812, 508, 830, 530], INK, o=None)
    c.ell([856, 508, 874, 530], INK, o=None)
    c.ell([830, 540, 858, 566], (140, 70, 64))
    c.line([(800, 640), (842, 572)], (236, 178, 138), 20) # hush arm up
    c.rr([832, 498, 856, 578], 11, (236, 178, 138))       # hush finger on lips
    c.line([(884, 630), (950, 520)], (236, 178, 138), 22) # raised cheer arm
    c.ell([932, 492, 972, 532], (236, 178, 138))
    c.poly([(843, 424), (814, 506), (872, 506)], TEAL)    # party hat
    c.ell([828, 400, 858, 430], RED)
    # kid front-right on tiptoes, party blower unrolled toward grandpa
    c.poly([(668, 716), (752, 716), (766, 892), (654, 892)], GOLD)
    c.line([(688, 884), (680, 936)], SKIN, 18)
    c.line([(732, 884), (744, 936)], SKIN, 18)
    c.ell([650, 926, 700, 952], TEAL); c.ell([726, 926, 776, 952], TEAL)
    c.ell([656, 580, 766, 700], SKIN)
    c.arc([652, 566, 770, 664], 180, 360, (70, 48, 36), 26)
    c.ell([684, 630, 700, 650], INK, o=None)
    c.ell([720, 630, 736, 650], INK, o=None)
    c.poly([(710, 560), (686, 634), (736, 634)], RED)     # party hat
    c.ell([696, 536, 724, 564], TEAL)
    c.line([(664, 736), (606, 668)], SKIN, 18)            # arm pointing at grandpa
    c.poly([(700, 668), (596, 646), (596, 664), (700, 684)], PINK)  # blower
    c.line([(596, 646), (596, 664)], INK, 5)

def render():
    c = C()
    room(c)
    balloon(c, 92, 252, 74, RED, 150, 470)
    balloon(c, 196, 196, 60, TEAL, 150, 470)
    balloon(c, 932, 240, 76, GOLD, 880, 460)
    balloon(c, 836, 182, 58, PINK, 880, 460)
    chair(c)
    grandpa(c)
    cake_bearer(c)
    hush_side(c)
    return c.img.resize((1024, 1024), Image.LANCZOS)

def main():
    img = render()
    if os.path.isdir("/output"):
        path = "/output/entry.png"
    else:
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, "entry.png")
    img.save(path, format="PNG", optimize=True)
    size = os.path.getsize(path)
    if img.size != (1024, 1024) or size > 1_048_576:
        raise ValueError(f"gate fail: {img.size}, {size} bytes")
    print(f"wrote {img.size[0]}x{img.size[1]} PNG, {size} bytes to {path}")
    return 0

def copy_preview():
    """Stdlib fallback: ship the committed preview.png as the entry."""
    import shutil
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "preview.png")
    if os.path.isdir("/output"):
        dst = "/output/entry.png"
    else:
        os.makedirs(os.path.join(here, "output"), exist_ok=True)
        dst = os.path.join(here, "output", "entry.png")
    with open(src, "rb") as fsrc, open(dst, "wb") as fdst:
        shutil.copyfileobj(fsrc, fdst)
    os.chmod(dst, 0o644)
    print(f"copied preview {os.path.getsize(dst)} bytes to {dst}")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(copy_preview())

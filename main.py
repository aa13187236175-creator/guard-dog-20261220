import math
import os

from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (255, 238, 205))
d = ImageDraw.Draw(img, "RGBA")


def ellipse(box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rounded(box, radius, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def heart(cx, cy, size, color):
    d.ellipse([cx - size, cy - size * 0.7, cx, cy + size * 0.3], fill=color)
    d.ellipse([cx, cy - size * 0.7, cx + size, cy + size * 0.3], fill=color)
    d.polygon([(cx - size * 0.92, cy), (cx + size * 0.92, cy), (cx, cy + size * 1.25)], fill=color)


# Kitchen wall, tiles, window and floor.
for x in range(0, W, 128):
    d.line([(x, 0), (x, 640)], fill=(244, 214, 170), width=3)
for y in range(0, 640, 128):
    d.line([(0, y), (W, y)], fill=(244, 214, 170), width=3)
rounded([70, 60, 360, 330], 24, (176, 226, 245), (255, 255, 255), 14)
d.line([(215, 60), (215, 330)], fill=(255, 255, 255), width=12)
d.line([(70, 195), (360, 195)], fill=(255, 255, 255), width=12)
ellipse([255, 92, 330, 167], (255, 205, 66))
d.rectangle([0, 820, W, H], fill=(196, 138, 96))
for x in range(-200, W, 180):
    d.line([(x, H), (x + 260, 820)], fill=(170, 112, 74), width=5)

# Counter with cabinets; the snack stash sits on top.
rounded([430, 500, 1000, 560], 18, (120, 76, 52))
d.rectangle([450, 560, 990, 850], fill=(96, 150, 150))
for x in (600, 770):
    d.line([(x, 575), (x, 835)], fill=(72, 118, 118), width=6)
    ellipse([x - 42, 690, x - 22, 710], (255, 214, 120))
# Cookie jar, cake stand, snack bags (no lettering anywhere).
rounded([820, 360, 960, 505], 34, (210, 240, 248, 190), (150, 190, 205), 6)
for cx, cy in [(862, 455), (915, 430), (885, 395), (935, 475)]:
    ellipse([cx - 30, cy - 30, cx + 30, cy + 30], (196, 128, 66), (150, 92, 42), 4)
    for dx, dy in [(-12, -8), (10, 4), (-2, 14)]:
        ellipse([cx + dx - 5, cy + dy - 5, cx + dx + 5, cy + dy + 5], (92, 52, 30))
rounded([800, 330, 980, 372], 18, (220, 84, 84))
ellipse([862, 300, 918, 344], (255, 120, 120))
rounded([520, 405, 625, 505], 16, (255, 170, 60))
d.polygon([(520, 430), (572, 385), (625, 430)], fill=(255, 120, 70))
ellipse([548, 438, 598, 488], (255, 232, 170))
rounded([640, 425, 725, 505], 14, (120, 190, 110))
ellipse([658, 445, 708, 492], (240, 255, 220))

# Big dopey guard dog, proudly boosting the intruder with both paws.
# Tail wagging hard.
d.line([(205, 760), (95, 665)], fill=(222, 164, 92), width=46)
ellipse([62, 628, 132, 698], (255, 240, 214))
# Body and legs.
ellipse([170, 590, 560, 900], (238, 183, 106))
ellipse([225, 820, 330, 945], (222, 164, 92))
ellipse([420, 820, 525, 945], (222, 164, 92))
ellipse([205, 915, 345, 965], (255, 240, 214))
ellipse([405, 915, 545, 965], (255, 240, 214))
# Raised front legs acting as a ladder.
d.line([(470, 680), (640, 560)], fill=(238, 183, 106), width=64)
d.line([(500, 740), (665, 640)], fill=(226, 168, 94), width=58)
ellipse([610, 522, 700, 592], (255, 240, 214))
ellipse([632, 606, 722, 672], (255, 240, 214))
# Head: floppy ears, huge grin, tongue out, eyes squeezed with pride.
ellipse([205, 300, 330, 560], (176, 112, 62))
ellipse([455, 300, 580, 560], (176, 112, 62))
ellipse([245, 285, 545, 610], (250, 205, 128))
ellipse([320, 455, 475, 590], (255, 240, 214))
ellipse([368, 462, 428, 512], (70, 48, 44))
d.arc([318, 470, 478, 600], start=15, end=165, fill=(90, 55, 40), width=10)
rounded([372, 548, 430, 640], 28, (255, 128, 150))
d.line([(401, 560), (401, 622)], fill=(230, 96, 122), width=5)
for cx in (325, 468):
    d.arc([cx - 38, 380, cx + 38, 445], start=200, end=340, fill=(70, 48, 44), width=11)
ellipse([262, 452, 322, 492], (255, 170, 160, 160))
ellipse([472, 452, 532, 492], (255, 170, 160, 160))
# Collar with a plain round tag.
d.arc([275, 520, 520, 690], start=25, end=155, fill=(214, 64, 64), width=30)
ellipse([376, 632, 424, 680], (255, 205, 66), (210, 160, 40), 4)

# Tiny raccoon standing on the dog's paw, hugging a cookie, delighted.
ellipse([640, 330, 790, 520], (128, 132, 140))
ellipse([700, 430, 775, 515], (226, 228, 232))
# Striped tail curling up.
for i in range(5):
    x = 770 + i * 26
    y = 470 - i * 34
    ellipse([x - 34, y - 34, x + 34, y + 34], (105, 108, 118) if i % 2 else (190, 194, 200))
ellipse([628, 235, 802, 400], (150, 154, 162))
d.polygon([(648, 262), (625, 190), (700, 228)], fill=(110, 114, 124))
d.polygon([(782, 262), (805, 190), (730, 228)], fill=(110, 114, 124))
d.polygon([(652, 250), (640, 210), (682, 232)], fill=(255, 190, 200))
d.polygon([(778, 250), (790, 210), (748, 232)], fill=(255, 190, 200))
# Bandit mask and gleeful face.
rounded([642, 292, 788, 352], 28, (62, 64, 74))
ellipse([672, 306, 706, 340], (255, 255, 255))
ellipse([726, 306, 760, 340], (255, 255, 255))
ellipse([683, 315, 697, 331], (30, 30, 36))
ellipse([737, 315, 751, 331], (30, 30, 36))
ellipse([678, 350, 752, 402], (238, 240, 244))
ellipse([700, 352, 730, 376], (45, 42, 48))
d.arc([688, 360, 744, 408], start=15, end=165, fill=(70, 60, 60), width=6)
# Arms wrapped around an oversized cookie.
ellipse([585, 395, 705, 515], (196, 128, 66), (150, 92, 42), 6)
for dx, dy in [(-28, -18), (18, -30), (30, 22), (-8, 30), (-38, 24)]:
    ellipse([645 + dx - 8, 455 + dy - 8, 645 + dx + 8, 455 + dy + 8], (92, 52, 30))
d.line([(700, 430), (640, 470)], fill=(128, 132, 140), width=34)
ellipse([612, 448, 656, 488], (90, 92, 102))
# Little feet planted on the paw.
ellipse([650, 505, 712, 540], (90, 92, 102))
ellipse([720, 505, 782, 540], (90, 92, 102))

# Floating hearts and sparkle crumbs sell the friendship.
heart(585, 250, 34, (255, 110, 140))
heart(150, 240, 26, (255, 150, 165))
heart(880, 215, 28, (255, 110, 140))
heart(430, 180, 20, (255, 150, 165))
for cx, cy, r in [(560, 360, 9), (805, 300, 8), (120, 470, 8), (950, 590, 9)]:
    d.polygon([(cx, cy - r * 2), (cx + r, cy), (cx, cy + r * 2), (cx - r, cy)], fill=(255, 190, 70))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, optimize=True)
    print(path, img.size, os.path.getsize(path))


if __name__ == "__main__":
    main()

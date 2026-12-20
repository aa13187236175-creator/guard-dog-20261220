import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def blend(x, y, color, alpha):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        for k in range(3):
            px[i + k] = int(px[i + k] * (1 - alpha) + color[k] * alpha)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        base = y * W * 3
        row = bytes(color) * (min(W, x1) - max(0, x0))
        start = base + max(0, x0) * 3
        px[start:start + len(row)] = row


def ellipse(x0, y0, x1, y1, color, alpha=1.0):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    for y in range(max(0, int(y0)), min(H, int(y1) + 1)):
        t = (y - cy) / ry if ry else 0
        if abs(t) > 1:
            continue
        half = rx * math.sqrt(1 - t * t)
        for x in range(max(0, int(cx - half)), min(W, int(cx + half) + 1)):
            if alpha >= 1:
                put(x, y, color)
            else:
                blend(x, y, color, alpha)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        nodes = []
        for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for a, b in zip(nodes[::2], nodes[1::2]):
            rect(int(a), y, int(b) + 1, y + 1, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = width // 2
    for i in range(steps + 1):
        x = x0 + (x1 - x0) * i // steps
        y = y0 + (y1 - y0) * i // steps
        ellipse(x - r, y - r, x + r, y + r, color)


def arc(x0, y0, x1, y1, start_deg, end_deg, width, color):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    steps = 90
    for i in range(steps + 1):
        a = math.radians(start_deg + (end_deg - start_deg) * i / steps)
        x, y = int(cx + rx * math.cos(a)), int(cy + ry * math.sin(a))
        r = width // 2
        ellipse(x - r, y - r, x + r, y + r, color)


def heart(cx, cy, size, color):
    ellipse(cx - size, int(cy - size * 0.7), cx, int(cy + size * 0.3), color)
    ellipse(cx, int(cy - size * 0.7), cx + size, int(cy + size * 0.3), color)
    polygon([(int(cx - size * 0.92), cy), (int(cx + size * 0.92), cy),
             (cx, int(cy + size * 1.25))], color)


def cookie(cx, cy, r):
    ellipse(cx - r, cy - r, cx + r, cy + r, (196, 128, 66))
    ellipse(cx - r, cy - r, cx + r, cy + r, (196, 128, 66))
    for dx, dy in [(-12, -8), (10, 4), (-2, 14)]:
        s = max(4, r // 6)
        ellipse(cx + dx - s, cy + dy - s, cx + dx + s, cy + dy + s, (92, 52, 30))


# Wall, tiles, window, floor.
rect(0, 0, W, H, (255, 238, 205))
for x in range(0, W, 128):
    rect(x, 0, x + 3, 640, (244, 214, 170))
for y in range(0, 640, 128):
    rect(0, y, W, y + 3, (244, 214, 170))
rect(70, 60, 360, 330, (176, 226, 245))
rect(209, 60, 221, 330, (255, 255, 255))
rect(70, 189, 360, 201, (255, 255, 255))
ellipse(255, 92, 330, 167, (255, 205, 66))
rect(0, 820, W, H, (196, 138, 96))
for x in range(-200, W, 180):
    thick_line(x, H, x + 260, 820, 5, (170, 112, 74))

# Counter and cabinets.
rect(430, 500, 1000, 560, (120, 76, 52))
rect(450, 560, 990, 850, (96, 150, 150))
for x in (600, 770):
    rect(x, 575, x + 6, 835, (72, 118, 118))
    ellipse(x - 42, 690, x - 22, 710, (255, 214, 120))
# Cookie jar and snack bags, completely wordless.
rect(820, 360, 960, 505, (210, 240, 248))
for cx, cy in [(862, 455), (915, 430), (885, 395), (935, 475)]:
    cookie(cx, cy, 30)
rect(800, 330, 980, 372, (220, 84, 84))
ellipse(862, 300, 918, 344, (255, 120, 120))
rect(520, 405, 625, 505, (255, 170, 60))
polygon([(520, 430), (572, 385), (625, 430)], (255, 120, 70))
ellipse(548, 438, 598, 488, (255, 232, 170))
rect(640, 425, 725, 505, (120, 190, 110))
ellipse(658, 445, 708, 492, (240, 255, 220))

# Dopey guard dog boosting the intruder.
thick_line(205, 760, 95, 665, 46, (222, 164, 92))
ellipse(62, 628, 132, 698, (255, 240, 214))
ellipse(170, 590, 560, 900, (238, 183, 106))
ellipse(225, 820, 330, 945, (222, 164, 92))
ellipse(420, 820, 525, 945, (222, 164, 92))
ellipse(205, 915, 345, 965, (255, 240, 214))
ellipse(405, 915, 545, 965, (255, 240, 214))
thick_line(470, 680, 640, 560, 64, (238, 183, 106))
thick_line(500, 740, 665, 640, 58, (226, 168, 94))
ellipse(610, 522, 700, 592, (255, 240, 214))
ellipse(632, 606, 722, 672, (255, 240, 214))
ellipse(205, 300, 330, 560, (176, 112, 62))
ellipse(455, 300, 580, 560, (176, 112, 62))
ellipse(245, 285, 545, 610, (250, 205, 128))
ellipse(320, 455, 475, 590, (255, 240, 214))
ellipse(368, 462, 428, 512, (70, 48, 44))
arc(318, 470, 478, 600, 15, 165, 10, (90, 55, 40))
rect(372, 548, 430, 628, (255, 128, 150))
ellipse(372, 596, 430, 640, (255, 128, 150))
thick_line(401, 560, 401, 622, 5, (230, 96, 122))
for cx in (325, 468):
    arc(cx - 38, 380, cx + 38, 445, 200, 340, 11, (70, 48, 44))
ellipse(262, 452, 322, 492, (255, 170, 160), alpha=0.65)
ellipse(472, 452, 532, 492, (255, 170, 160), alpha=0.65)
arc(275, 520, 520, 690, 25, 155, 30, (214, 64, 64))
ellipse(376, 632, 424, 680, (255, 205, 66))

# Tiny raccoon on the counter hugging a cookie.
ellipse(640, 330, 790, 520, (128, 132, 140))
ellipse(700, 430, 775, 515, (226, 228, 232))
for i in range(5):
    x, y = 770 + i * 26, 470 - i * 34
    ellipse(x - 34, y - 34, x + 34, y + 34,
            (105, 108, 118) if i % 2 else (190, 194, 200))
ellipse(628, 235, 802, 400, (150, 154, 162))
polygon([(648, 262), (625, 190), (700, 228)], (110, 114, 124))
polygon([(782, 262), (805, 190), (730, 228)], (110, 114, 124))
polygon([(652, 250), (640, 210), (682, 232)], (255, 190, 200))
polygon([(778, 250), (790, 210), (748, 232)], (255, 190, 200))
rect(642, 292, 788, 352, (62, 64, 74))
ellipse(672, 306, 706, 340, (255, 255, 255))
ellipse(726, 306, 760, 340, (255, 255, 255))
ellipse(683, 315, 697, 331, (30, 30, 36))
ellipse(737, 315, 751, 331, (30, 30, 36))
ellipse(678, 350, 752, 402, (238, 240, 244))
ellipse(700, 352, 730, 376, (45, 42, 48))
arc(688, 360, 744, 408, 15, 165, 6, (70, 60, 60))
cookie(645, 455, 60)
thick_line(700, 430, 640, 470, 34, (128, 132, 140))
ellipse(612, 448, 656, 488, (90, 92, 102))
ellipse(650, 505, 712, 540, (90, 92, 102))
ellipse(720, 505, 782, 540, (90, 92, 102))

heart(585, 250, 34, (255, 110, 140))
heart(150, 240, 26, (255, 150, 165))
heart(880, 215, 28, (255, 110, 140))
heart(430, 180, 20, (255, 150, 165))
heart(985, 120, 18, (255, 150, 165))
for cx, cy, r in [(560, 360, 9), (805, 300, 8), (120, 470, 8), (950, 590, 9)]:
    polygon([(cx, cy - r * 2), (cx + r, cy), (cx, cy + r * 2), (cx - r, cy)],
            (255, 190, 70))


def chunk(kind, data):
    body = kind + data
    return struct.pack(">I", len(data)) + body + struct.pack(
        ">I", zlib.crc32(body) & 0xFFFFFFFF)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(png)
    os.chmod(path, 0o644)
    print(path, len(png))


if __name__ == "__main__":
    main()

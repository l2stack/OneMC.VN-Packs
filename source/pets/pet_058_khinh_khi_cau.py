"""Khinh Khi Cau Phieu Luu (su thi): qua cau soc ba mau co mat cuoi, chong chong sao tren dinh, lua dot, gio may dan,
vali du lich, ong nhom, bao cat, mo neo dung dua, may va chim bay quanh. Chao bang co hieu, ngu thi doi mu ngu."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, flame, sweep

p = Pet(58, "khinh_khi_cau", "Khinh Khi Cau Phieu Luu", "[su thi] phuong tien",
        "Khinh khi cau song: soc ba mau mat cuoi, lua dot, gio may cho vali va ong nhom, mo neo, may va chim bay cung")

CREAM, CREAM_D, CREAM_L = "#fff0d0", "#f0d4a0", "#fffcee"
CORAL, CORAL_D, CORAL_L = "#ff6a5c", "#cc3c44", "#ffa08c"
TEAL, TEAL_D, TEAL_L = "#28b4b0", "#167880", "#80e8dc"
GOLD, GOLD_D, GOLD_L = "#ffc440", "#a86c14", "#fff0a0"
WICK, WICK_D, WICK_L = "#c8843c", "#7c4a20", "#ecb468"
ROPE, ROPE_D = "#d8b070", "#8c6434"
INK = "#2c1830"


# ---------------- vo cau: soc doc lien tuc theo toa do ----------------
def gore(w):
    """Ve soc theo toa do ngang cua mat (w = be rong khoi)."""
    def fn(d, t, W, H):
        for x in range(W):
            off = abs((x + 0.5) / W - 0.5) * w
            if off < 3.7:
                c, l, k = CREAM, CREAM_L, CREAM_D
            elif off < 5.1:
                c, l, k = CORAL, CORAL_L, CORAL_D
            else:
                c, l, k = TEAL, TEAL_L, TEAL_D
            d.line([(x, 0), (x, H)], fill=c)
            d.point((x, 0), fill=l)
            d.point((x, H - 1), fill=k)
        for x in range(2, W - 1, 5):
            d.point((x, H // 2), fill=GOLD_L)
    return fn


def gore_back(w):
    def fn(d, t, W, H):
        n = max(1, round(w / 2.6))
        cols = ((CORAL, CORAL_L, CORAL_D), (CREAM, CREAM_L, CREAM_D), (TEAL, TEAL_L, TEAL_D), (CREAM, CREAM_L, CREAM_D))
        for x in range(W):
            off = ((x + 0.5) / W - 0.5) * w
            i = int(abs(off) / 2.3)
            c, l, k = cols[i % 4]
            d.line([(x, 0), (x, H)], fill=c)
            d.point((x, 0), fill=l)
            d.point((x, H - 1), fill=k)
    return fn


def cap(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CORAL)
    cx, cy = W // 2, H // 2
    for i in range(12):
        a = TAU * i / 12
        d.line([(cx, cy), (cx + W * math.cos(a), cy + W * S(a))], fill=CREAM if i % 2 else TEAL, width=3)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=GOLD, outline=GOLD_D)


def band(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    k = int(t * 6)
    for i, x in enumerate(range(2, W - 1, 4)):
        d.rectangle([x, H // 2 - 1, x + 1, H // 2], fill=("#ff6a5c", "#28b4b0", "#ffffff")[(i + k) % 3])


band.animated = True


def wicker(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WICK)
    for y in range(0, H, 3):
        for x in range((y // 3 % 2) * 3 - 3, W, 6):
            d.rectangle([x, y, x + 2, y + 1], fill=WICK_L)
            d.line([(x + 3, y + 2), (x + 5, y + 2)], fill=WICK_D)
    d.line([(0, 0), (0, H)], fill=WICK_D)
    d.line([(W - 1, 0), (W - 1, H)], fill=WICK_D)


def badge(t):
    """La ban: kim quay nhe."""
    img = Image.new("RGBA", (16, 16))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 15, 15], fill=(255, 196, 64, 255), outline=(140, 88, 16, 255))
    d.ellipse([2, 2, 13, 13], fill=(255, 250, 232, 255), outline=(168, 108, 20, 255))
    a = -math.pi / 2 + 0.7 * S(TAU * t * 2)
    d.line([(7.5, 7.5), (7.5 + 5 * math.cos(a), 7.5 + 5 * S(a))], fill=(216, 48, 56, 255), width=2)
    d.line([(7.5, 7.5), (7.5 - 4 * math.cos(a), 7.5 - 4 * S(a))], fill=(40, 100, 140, 255), width=2)
    for x, y in ((7, 3), (7, 12), (3, 7), (12, 7)):
        d.point((x, y), fill=(90, 60, 30, 255))
    return img


badge.animated = True


def rim(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WICK_D)
    for x in range(-H, W, 3):
        d.line([(x, H), (x + H, 0)], fill=WICK_L)
    d.line([(0, 0), (W, 0)], fill=WICK_L)


def rope(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ROPE)
    for y in range(0, H, 2):
        d.line([(0, y), (W, y + 1)], fill=ROPE_D)


def metal(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#a0a8c0")
    d.line([(0, 0), (W, 0)], fill="#e8ecf8")
    d.line([(0, H - 1), (W, H - 1)], fill="#5c6480")
    for x in range(1, W, 3):
        d.point((x, H // 2), fill="#5c6480")


def brass(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)


def lens(d, t, W, H):
    brass(d, t, W, H)
    d.ellipse([1, 1, W - 2, H - 2], fill="#2c6c90", outline=GOLD_D)
    d.point((W // 3, H // 3), fill="#ffffff")


def case(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#9c4c34")
    d.rectangle([0, 0, W - 1, H - 1], outline="#602818")
    d.line([(1, 1), (W - 2, 1)], fill="#cc7450")
    if W >= 8 and H >= 6:
        d.line([(W // 4, 0), (W // 4, H)], fill=GOLD_D)
        d.line([(W * 3 // 4, 0), (W * 3 // 4, H)], fill=GOLD_D)
        d.ellipse([W // 2 - 2, 2, W // 2 + 2, 6], fill=TEAL_L, outline=TEAL_D)


def sack(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#d8c8a0")
    for y in range(1, H, 3):
        for x in range((y // 3) % 2, W, 3):
            d.point((x, y), fill="#ac9870")
    d.line([(0, H - 1), (W, H - 1)], fill="#8c7850")


def block(bone, c, sz, color, fn, north=None, south=None, side=None, up=None, down=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), south or fn), "east": draw(*px(dp, h), side or fn),
           "west": draw(*px(dp, h), side or fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), down or fn)}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow)


# ---------------- qua cau ----------------
p.groups["body"]["origin"] = [0, 12, 0]
SLICES = ((13.3, 1.4, 4.6), (14.6, 1.4, 7.6), (16.2, 2.0, 10.4), (18.5, 2.8, 12.4), (21.3, 3.0, 13.0), (23.9, 2.4, 11.8), (25.9, 1.8, 9.4),
          (27.3, 1.2, 6.4), (28.3, 0.9, 3.6))
for y, h, w in SLICES:
    n = round(w * 0.72, 2)
    block("body", (0, y, 0), (w, h, n), CREAM, gore(w), south=gore_back(w), side=gore_back(n), up=gore_back(w), down=gore_back(w))
    block("body", (0, y, 0), (n, h - 0.04, w), CREAM, gore(n), south=gore_back(n), side=gore_back(w), up=gore_back(n), down=gore_back(n))
    m = round(w * 0.88, 2)
    block("body", (0, y, 0), (m, h - 0.08, m), CREAM, gore(m), south=gore_back(m), side=gore_back(m), up=cap if y > 28 else gore_back(m), down=gore_back(m))
block("body", (0, 15.15, 0), (10.9, 0.55, 10.9), GOLD, band, mat="gold")
block("body", (0, 12.45, 0), (4.0, 0.6, 4.0), GOLD, band, mat="gold")

# mat
FZ = -6.55
for s, n_ in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n_}", (s * 2.1, 20.7, FZ - 0.02), "body")
    p.plane(f"eye_{n_}", (s * 2.1, 20.6, FZ - 0.06), (2.7, 3.0), eye("#1c8c9c", "#8cf0e8", INK), glow=True)
    p.bone(f"lid_{n_}", (s * 2.1, 20.7, FZ - 0.08), "body")
    p.plane(f"lid_{n_}", (s * 2.1, 20.6, FZ - 0.11), (2.75, 3.05), lid(INK), glow=True)


def blush(t):
    img = Image.new("RGBA", (8, 5))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 7, 4], fill=(255, 130, 140, 230))
    d.point((2, 1), fill=(255, 220, 220, 255))
    return img


def brow(flip):
    def art(t):
        img = Image.new("RGBA", (10, 4))
        d = ImageDraw.Draw(img)
        d.arc([0, 0, 9, 6], 200, 340, fill=(150, 90, 50, 255))
        return img
    return art


for s in (1, -1):
    p.plane("body", (s * 3.5, 18.7, FZ - 0.02), (1.8, 1.1), blush, glow=True)
    p.plane("body", (s * 2.1, 22.45, FZ - 0.02), (2.1, 0.8), brow(s < 0), glow=True)


def smile(t):
    img = Image.new("RGBA", (12, 6))
    d = ImageDraw.Draw(img)
    d.line([(1, 1), (3, 3), (5, 4), (6, 4), (8, 3), (10, 1)], fill=(120, 40, 50, 255))
    return img


def laugh(t):
    img = Image.new("RGBA", (12, 9))
    d = ImageDraw.Draw(img)
    d.pieslice([0, -6, 11, 8], 0, 180, fill=(140, 36, 52, 255), outline=(92, 20, 34, 255))
    d.ellipse([3, 4, 8, 7], fill=(255, 130, 140, 255))
    return img


p.bone("mieng", (0, 18.5, FZ - 0.02), "body")
p.plane("mieng", (0, 18.5, FZ - 0.05), (2.6, 1.3), smile, glow=True)
p.bone("float_mieng", (0, 18.3, FZ - 0.04), "body")
p.plane("float_mieng", (0, 18.2, FZ - 0.08), (2.7, 2.0), laugh, glow=True)

def sun(t):
    img = Image.new("RGBA", (16, 16))
    d = ImageDraw.Draw(img)
    for i in range(8):
        a = TAU * (i / 8 + t / 8)
        d.line([(7.5, 7.5), (7.5 + 7.5 * math.cos(a), 7.5 + 7.5 * S(a))], fill=(255, 168, 40, 255), width=2)
    d.ellipse([3, 3, 12, 12], fill=(255, 212, 72, 255), outline=(176, 108, 16, 255))
    d.ellipse([5, 5, 8, 8], fill=(255, 248, 190, 255))
    return img


sun.animated = True
p.plane("body", (0, 24.0, -5.98), (2.4, 2.4), sun, glow=True)


def bowtie(t):
    img = Image.new("RGBA", (20, 10))
    d = ImageDraw.Draw(img)
    for s in (1, -1):
        d.polygon([(10, 4), (10 + s * 9, 0), (10 + s * 9, 9), (10, 6)], fill=(255, 106, 92, 255), outline=(168, 40, 56, 255))
        d.point((10 + s * 6, 4), fill=(255, 240, 208, 255))
    d.rectangle([8, 3, 11, 6], fill=(255, 196, 64, 255), outline=(168, 108, 20, 255))
    return img


p.plane("body", (0, 16.2, -5.3), (4.4, 2.2), bowtie, glow=True)

# chong chong sao tren dinh
block("body", (0, 29.3, 0), (1.6, 1.0, 1.6), GOLD, brass, mat="gold")
block("body", (0, 30.6, 0), (0.45, 1.8, 0.45), GOLD, brass, mat="gold")


def star(t):
    img = Image.new("RGBA", (20, 20))
    d = ImageDraw.Draw(img)
    pts = [(10 + (9.5 if i % 2 == 0 else 4.2) * math.cos(TAU * i / 10 - math.pi / 2),
            10.5 + (9.5 if i % 2 == 0 else 4.2) * S(TAU * i / 10 - math.pi / 2)) for i in range(10)]
    d.polygon(pts, fill=(255, 212, 72, 255), outline=(176, 108, 16, 255))
    d.polygon([(10, 5), (12, 9), (10, 11), (8, 9)], fill=(255, 250, 200, 255))
    return sweep(img, (t * 2) % 1, 3, 110)


star.animated = True
p.bone("spin_sao", (0, 32.6, 0), "body")
p.plane("spin_sao", (0, 32.6, 0), (3.8, 3.8), star, glow=True)

# ---------------- day, lua dot, gio may ----------------
for sx in (1, -1):
    for sz_ in (1, -1):
        block("body", (sx * 2.45, 10.6, sz_ * 2.45), (0.35, 3.8, 0.35), ROPE, rope)
        block("body", (sx * 1.9, 12.2, sz_ * 1.9), (0.45, 0.9, 0.45), ROPE, rope)
block("body", (0, 10.0, 0), (1.9, 0.8, 1.9), "#a0a8c0", metal, mat="metal")
for sx in (1, -1):
    block("body", (sx * 1.7, 10.0, 0), (1.6, 0.3, 0.3), "#a0a8c0", metal, mat="metal")
fl = p.bone("float_lua", (0, 10.4, 0), "body")
p.plane(fl, (0, 12.0, 0), (3.6, 3.6), flame("#f04810", "#ff9420", "#fff090", 14, 15, 3), glow=True)
p.plane(fl, (0, 12.0, 0), (3.6, 3.6), flame("#f04810", "#ff9420", "#fff090", 14, 15, 8), facing="x", glow=True)

block("body", (0, 6.7, 0), (6.0, 3.6, 6.0), WICK, wicker)
block("body", (0, 8.75, 0), (6.8, 0.7, 6.8), WICK_D, rim)
block("body", (0, 4.6, 0), (5.0, 0.7, 5.0), WICK_D, rim)
p.plane("body", (0, 6.7, -3.08), (3.0, 3.0), badge, glow=True)

# vali, cuon ban do, ong nhom
block("body", (-1.3, 9.7, 0.8), (2.8, 2.0, 1.7), "#9c4c34", case)
block("body", (-1.3, 10.9, 0.8), (1.0, 0.4, 0.4), GOLD, brass, mat="gold")
block("body", (1.4, 9.6, 1.6), (0.9, 2.2, 0.9), CREAM, rope)
og = p.bone("ongnhom", (1.5, 9.6, -1.2), "body")
block(og, (1.5, 9.3, -1.2), (0.4, 0.9, 0.4), GOLD_D, brass, mat="gold")
block(og, (1.5, 10.1, -1.6), (0.9, 0.9, 2.2), GOLD, brass, mat="gold")
block(og, (1.5, 10.1, -3.0), (1.3, 1.3, 0.9), GOLD, brass, north=lens, mat="gold")


# co hieu (chao)
def pennant(t):
    img = Image.new("RGBA", (20, 12))
    d = ImageDraw.Draw(img)
    w = lambda x: round(1.3 * S(TAU * (t * 3 - x / 14)) * x / 19)
    for x in range(20):
        half = 5.5 * (1 - x / 22)
        d.line([(x, 6 - half + w(x)), (x, 6 + half + w(x))], fill=(255, 106, 92, 255) if (x // 4) % 2 == 0 else (255, 240, 208, 255))
    d.ellipse([3, 4, 7, 8], fill=(255, 196, 64, 255))
    return img


pennant.animated = True
co = p.bone("float_co", (3.2, 9.2, -1.4), "body")
block(co, (4.6, 12.0, -1.6), (0.35, 6.0, 0.35), ROPE, rope)
block(co, (4.6, 15.15, -1.6), (0.7, 0.5, 0.7), GOLD, brass, mat="gold")
block(co, (3.9, 9.2, -1.6), (1.6, 0.8, 0.8), "#ffd048", sack)
p.plane(co, (7.9, 13.4, -1.6), (6.4, 3.9), pennant, glow=True)


# bong co day hai ben thanh gio, bao cat, mo neo
def bunting(t):
    img = Image.new("RGBA", (26, 9))
    d = ImageDraw.Draw(img)
    cols = ((255, 106, 92, 255), (255, 212, 72, 255), (40, 180, 176, 255), (170, 130, 255, 255))
    for i in range(6):
        x = 1 + i * 4
        dy = 1 + round(S(math.pi * i / 5) * 2)
        sw = round(S(TAU * (t * 2 + i / 6)))
        d.polygon([(x, dy), (x + 3, dy), (x + 1 + sw, dy + 5)], fill=cols[i % 4])
    d.line([(0, 0), (6, 2), (13, 3), (19, 2), (25, 0)], fill=(140, 100, 52, 255))
    return img


bunting.animated = True
for s, n_ in ((1, "l"), (-1, "r")):
    p.plane("body", (s * 3.5, 7.6, 0), (6.4, 2.2), bunting, facing="x")
    sb = p.bone(f"cat_{n_}", (s * 3.5, 8.6, 2.0), "body")
    block(sb, (s * 3.9, 7.4, 2.0), (0.3, 2.2, 0.3), ROPE, rope)
    block(sb, (s * 3.95, 5.6, 2.0), (1.4, 1.8, 1.6), "#d8c8a0", sack)
    block(sb, (s * 3.95, 6.65, 2.0), (0.7, 0.4, 0.8), ROPE_D, rope)


def anchor(t):
    img = Image.new("RGBA", (14, 26))
    d = ImageDraw.Draw(img)
    for y in range(0, 14):
        d.line([(6, y), (7, y)], fill=(216, 176, 112, 255) if y % 3 else (140, 100, 52, 255))
    line, lit = (60, 66, 92, 255), (170, 178, 206, 255)
    d.ellipse([4, 13, 9, 17], outline=line, width=2)
    d.line([(6.5, 17), (6.5, 24)], fill=line, width=3)
    d.line([(6.5, 17), (6.5, 23)], fill=lit)
    d.line([(3, 19), (10, 19)], fill=line, width=2)
    d.arc([1, 16, 12, 25], 0, 180, fill=line, width=2)
    d.polygon([(0, 21), (3, 19), (3, 23)], fill=line)
    d.polygon([(13, 21), (10, 19), (10, 23)], fill=line)
    return img


neo = p.bone("neo", (0, 4.4, 0), "body")
p.plane(neo, (0, 1.9, 0), (2.9, 5.4), anchor)


# ---------------- may, chim, hieu ung ----------------
def puff(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffffff")
    d.rectangle([0, H * 0.6, W, H], fill="#dceaff")
    d.line([(0, H - 1), (W, H - 1)], fill="#a8c4ee")
    for x in range(2, W - 3, 7):
        d.arc([x, H * 0.25, x + 6, H * 0.75], 20, 160, fill="#c4d8f8")


for i, (x, y, z) in enumerate(((-9.0, 4.0, 1.5), (9.2, 7.0, 3.0), (-9.6, 24.0, 4.0))):
    c = p.bone(f"float_may{i}", (x, y, z), "root")
    for dx, dy, w, h, dp in ((0, 0, 3.6, 1.8, 2.4), (-2.0, -0.35, 2.0, 1.2, 1.8), (2.0, -0.4, 2.2, 1.1, 1.8), (-0.3, 1.0, 2.0, 1.1, 1.5)):
        block(c, (x + dx, y + dy, z), (w, h, dp), "#ffffff", puff, glow=True)


def bird(phase, flip):
    def art(t):
        img = Image.new("RGBA", (18, 14))
        d = ImageDraw.Draw(img)
        up = S(TAU * (t * 4 + phase))
        body, line = (120, 196, 255, 255), (36, 84, 160, 255)
        d.ellipse([4, 5, 13, 11], fill=body, outline=line)
        d.ellipse([10, 3, 15, 8], fill=body, outline=line)
        d.polygon([(15, 5), (17, 6), (15, 7)], fill=(255, 170, 50, 255))
        d.point((13, 5), fill=(20, 20, 40, 255))
        d.polygon([(4, 7), (0, 5), (1, 9)], fill=body, outline=line)
        d.polygon([(6, 7), (11, 7), (7, 7 - 7 * up)], fill=(224, 244, 255, 255), outline=line)
        return img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
    art.animated = True
    return art


for i, (x, y, z) in enumerate(((10.5, 25, -1), (-10.5, 13, -3))):
    f = p.bone(f"float_chim{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (4.2, 3.3), bird(i / 2, i == 0), glow=True)
for i, (x, y, z) in enumerate(((9, 15, -5), (-9, 29, 0), (8, 31, 4), (-7, 8, -6))):
    f = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (2.0, 2.0), twinkle("#fff0a0" if i % 2 else "#b0f4ff"), glow=True)


def wind(t):
    img = Image.new("RGBA", (30, 24))
    d = ImageDraw.Draw(img)
    for i, (y, ln) in enumerate(((4, 14), (12, 20), (20, 11))):
        x = int(((t * 3 + i * 0.37) % 1) * (30 + ln)) - ln
        d.line([(x, y), (x + ln, y)], fill=(255, 255, 255, 230))
        d.line([(x + 3, y + 2), (x + ln - 3, y + 2)], fill=(220, 240, 255, 150))
    return img


wind.animated = True
w_ = p.bone("float_gio", (0, 17, 9), "root")
p.plane(w_, (9.6, 17, 4), (10, 8), wind, facing="x", glow=True)
p.plane(w_, (-9.6, 17, 4), (10, 8), wind, facing="x", glow=True)


def confetti(seed):
    def art(t):
        img = Image.new("RGBA", (40, 40))
        d = ImageDraw.Draw(img)
        rnd = random.Random(seed)
        cols = ((255, 106, 92, 255), (40, 180, 176, 255), (255, 212, 72, 255), (170, 130, 255, 255))
        for i in range(20):
            x0, y0 = rnd.randrange(38), rnd.random()
            u = (y0 + t * 2) % 1
            x = x0 + 2.5 * S(TAU * (u * 2 + i * 0.17))
            d.rectangle([x, u * 38, x + (2 if (i + int(t * 12)) % 2 else 1), u * 38 + 1], fill=cols[i % 4])
        return img
    art.animated = True
    return art


for i, x in enumerate((-9.5, 9.5)):
    f = p.bone(f"float_giay{i}", (x, 22, -4), "root")
    p.plane(f, (x, 22, -4), (9, 9), confetti(i + 5), glow=True)


def heart(t):
    img = Image.new("RGBA", (16, 14))
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 120, 255))
    return img


heart.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (40, 60, 130, 255)), (0, (232, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def nightcap(t):
    img = Image.new("RGBA", (30, 22))
    d = ImageDraw.Draw(img)
    drop = round(S(TAU * t))
    d.polygon([(4, 18), (10, 4), (17, 1), (24, 5), (27, 12 + drop), (23, 12), (20, 8), (19, 18)], fill=(110, 100, 210, 255), outline=(52, 40, 130, 255))
    for x, y in ((11, 8), (15, 13), (19, 5), (9, 14)):
        d.point((x, y), fill=(255, 240, 160, 255))
        d.point((x + 1, y), fill=(255, 240, 160, 255))
    d.rectangle([3, 16, 20, 20], fill=(255, 255, 255, 255), outline=(170, 180, 220, 255))
    d.ellipse([23, 11 + drop, 29, 17 + drop], fill=(255, 255, 255, 255), outline=(170, 180, 220, 255))
    return img


nightcap.animated = True
p.bone("float_mu", (2.5, 27.5, -5), "body")
p.plane("float_mu", (2.8, 26.8, -5.0), (8.0, 5.9), nightcap, glow=True)
p.bone("float_tim", (-9, 24, -4), "root")
p.plane("float_tim", (-9, 24, -4), (4.8, 4.2), heart, glow=True)
p.bone("float_zz", (-9, 25, -5), "root")
p.plane("float_zz", (-9, 25, -5), (5, 5), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


BONES = ("root", "body", "cat_l", "cat_r", "neo", "ongnhom", "mieng")
for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
    for b in BONES[2:] + ("float_mieng", "float_lua", "float_co", "float_mu"):
        p.animate(anim, b, "position", still)
    p.animate(anim, "body", "position", lambda k: (0, 1.0 * S(TAU * 2 * k), 0))
    p.animate(anim, "mieng", "scale", lambda k: SHOW)
    for name in ("float_mieng", "float_co", "float_tim", "float_zz", "float_mu", "float_gio", "float_giay0", "float_giay1"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "spin_sao", "rotation", lambda k, t=3 if anim in ("fly", "happy") else 1: (0, 360 * t * k, 0))
    for n_, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"cat_{n_}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * max(0, round(S(TAU * 2 * k + s)))))
    p.animate(anim, "neo", "rotation", lambda k: (0, 0, 22.5 * round(S(TAU * 2 * k + 1) * 0.8)))
    for i in range(3):
        p.animate(anim, f"float_may{i}", "position", lambda k, i=i: (1.0 * S(TAU * (k + i / 3)), 0.4 * S(TAU * (2 * k + i / 3)), 0))
    for i in range(2):
        p.animate(anim, f"float_chim{i}", "position", lambda k, i=i: (1.8 * S(TAU * (k + i / 2)), 1.2 * S(TAU * (2 * k + i / 2)), 0))
    for i in range(4):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.8 * S(TAU * (k + i / 4)), 0))

# cho: thinh thoang dot lua cho cau nhich len, ong nhom quet ngang
burn = lambda k: 0.2 < k < 0.45 or 0.7 < k < 0.8
p.animate("idle", "float_lua", "scale", lambda k: (1.1, 1.3 + 0.15 * S(TAU * 16 * k), 1.1) if burn(k) else (0.8, 0.75, 0.8))
p.animate("idle", "body", "position", lambda k: (0, 0.6 * S(TAU * 2 * k) + (1.2 * S(math.pi * (k - 0.2) / 0.5) if 0.2 < k < 0.7 else 0), 0))
p.animate("idle", "ongnhom", "rotation", lambda k: (0, 45 if 0.5 < k < 0.62 else (22.5 if 0.46 < k <= 0.5 or 0.62 <= k < 0.66 else 0), 0))
p.animate("idle", "body", "rotation", lambda k: (0, 0, 22.5 if 0.86 < k < 0.93 else 0))
# bay: nghieng theo gio, lua lon, day neo bay ra sau, vet gio
p.animate("fly", "float_lua", "scale", lambda k: (1.2, 1.35 + 0.2 * S(TAU * 16 * k), 1.2))
p.animate("fly", "body", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "neo", "rotation", lambda k: (45 if S(TAU * 3 * k) > 0 else 22.5, 0, 0))
for n_ in ("l", "r"):
    p.animate("fly", f"cat_{n_}", "rotation", lambda k: (45 if S(TAU * 2 * k) > 0 else 22.5, 0, 0))
p.animate("fly", "float_gio", "scale", lambda k: SHOW)
# vui: bung lua, bay vot len, xoay tron, giay mau, tim
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.84)))
p.animate("happy", "body", "position", lambda k: (0, 3.2 * air(k), 0))
p.animate("happy", "body", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.2) / 0.55)), 0))
p.animate("happy", "float_lua", "scale", lambda k: (1.35, 1.5, 1.35) if 0.08 < k < 0.7 else (0.7, 0.7, 0.7))
p.animate("happy", "float_giay0", "scale", pop(0.1, 0.98))
p.animate("happy", "float_giay1", "scale", pop(0.2, 0.98))
p.animate("happy", "float_tim", "scale", pop(0.3, 0.95))
p.animate("happy", "float_mieng", "scale", lambda k: SHOW)
p.animate("happy", "mieng", "scale", lambda k: HIDE)
# chao: gio co hieu vay, nghieng cau
hi = lambda k: 0.1 < k < 0.9
p.animate("greet", "float_co", "scale", pop(0.08, 0.95))
p.animate("greet", "float_co", "rotation", lambda k: (0, 0, (-22.5, 0)[int(k * 10) % 2]))
p.animate("greet", "body", "rotation", lambda k: (0, 0, 22.5 if 0.3 < k < 0.7 else 0))
p.animate("greet", "float_lua", "scale", lambda k: (0.8, 0.8, 0.8))
p.animate("greet", "float_mieng", "scale", lambda k: SHOW if hi(k) else HIDE)
p.animate("greet", "mieng", "scale", lambda k: HIDE if hi(k) else SHOW)
p.animate("greet", "float_tim", "scale", pop(0.2, 0.9))
# ngu: ha thap, xep mot chut, lua riu riu, doi mu ngu
p.animate("sleep", "body", "position", lambda k: (0, -1.4 + 0.3 * S(TAU * k), 0))
p.animate("sleep", "body", "scale", lambda k: (1.02, 0.95 + 0.015 * S(TAU * k), 1.02))
p.animate("sleep", "float_lua", "scale", lambda k: (0.35, 0.3 + 0.05 * S(TAU * 3 * k), 0.35))
p.animate("sleep", "float_mu", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "spin_sao", "rotation", still)
for n_ in ("l", "r"):
    p.animate("sleep", f"eye_{n_}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n_}", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "rise", "ascend"
p.save()

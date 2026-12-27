"""Tuyet Nu Hoa Du (than thoai): thieu nu tuyet chibi toc oai huong dai, kimono trang - tim man nhieu lop,
khan long cao tuyet, du giay ve hoa man nghieng tren vai (hoa tiet du quay), tay cam canh man phu bang."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, mandala, twinkle

p = Pet(104, "tuyet_nu", "Tuyet Nu Hoa Du", "[than thoai] nhan vat",
        "Thieu nu tuyet cam du giay ve hoa man va canh man bang: du quay, tuyet roi, goi bao tuyet hoa khi vui")

SKIN, SKIN_D = "#ffe6da", "#f2c6bc"
HAIR, HAIR_L, HAIR_D = "#b9a2e4", "#e6dafc", "#8468b4"
WHITE, SHADE_W, LINE_W = "#f8f5fd", "#dcd3ee", "#a898c8"
PLUM, PLUM_L, PLUM_D = "#7c2c6c", "#b4508c", "#4c1646"
PINK, PINK_L = "#f4709c", "#ffc4d8"
GOLD, GOLD_L, GOLD_D = "#ecc468", "#fff0b8", "#a87c30"
ICE, ICE_D = "#c8f0ff", "#68a8e0"
INK = "#2c1440"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def mix(a, b, t):
    a, b, t = rgba(a), rgba(b), max(0.0, min(1.0, t))
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


def block(bone, c, sz, color, fn, up=None, rot=None, pivot=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), fn), "south": draw(*px(w, h), fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    kw = {}
    if rot:
        kw = {"rot": rot, "pivot": pivot or c}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow, **kw)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def blossom(d, x, y, r, col=PINK, core=GOLD_L, line=PLUM, turn=0.0):
    """Hoa man nam canh."""
    pts = [(x + r * 0.62 * math.cos(turn + TAU * i / 5 - TAU / 4), y + r * 0.62 * S(turn + TAU * i / 5 - TAU / 4)) for i in range(5)]
    q = r * 0.52
    for px_, py_ in pts:
        d.ellipse([px_ - q - 0.8, py_ - q - 0.8, px_ + q + 0.8, py_ + q + 0.8], fill=rgba(line))
    for px_, py_ in pts:
        d.ellipse([px_ - q, py_ - q, px_ + q, py_ + q], fill=rgba(col))
    d.ellipse([x - r * 0.34, y - r * 0.34, x + r * 0.34, y + r * 0.34], fill=rgba(core))


def flake(d, x, y, r, col, width=1, turn=0.0):
    for i in range(6):
        a = turn + TAU * i / 6
        e = (x + r * math.cos(a), y + r * S(a))
        d.line([(x, y), e], fill=col, width=width)
        m = (x + r * 0.6 * math.cos(a), y + r * 0.6 * S(a))
        for s in (0.7, -0.7):
            d.line([m, (m[0] + r * 0.34 * math.cos(a + s), m[1] + r * 0.34 * S(a + s))], fill=col, width=width)


# ---------------- chat lieu ----------------
def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, H - 1), (W, H - 1)], fill=SKIN_D)


def hair(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=HAIR)
    for i, x in enumerate(range(1, W, 3)):
        d.line([(x, 0), (x + (i % 2), H)], fill=(HAIR_D, "#a48cd4", "#cbb8f0")[i % 3])
    d.line([(0, 1), (W, 1)], fill=HAIR_L)
    if H > 10:
        for x in range(0, W, 2):
            d.point((x, int(H * 0.3) + (x // 2) % 2), fill=HAIR_L)


def fur(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#fbfaff")
    for y in range(0, H, 2):
        for x in range((y // 2 % 2) * 2, W, 4):
            d.line([(x, y + 1), (x + 1, y)], fill="#cfc6ea")
    d.line([(0, H - 1), (W, H - 1)], fill="#b4a8d8")


def plum(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=PLUM)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=PLUM_D)
    for x in range(2, W, 6):
        d.point((x, H // 2), fill=PINK_L)
        d.point((x + 1, H // 2 - 1), fill=PLUM_L)
        d.point((x + 1, H // 2 + 1), fill=PLUM_L)


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)


def robe(d, t, W, H):  # than tren trang
    d.rectangle([0, 0, W, H], fill=WHITE)
    for x in range(2, W, 4):
        d.line([(x, H // 2), (x, H)], fill=SHADE_W)
    d.line([(0, H - 1), (W, H - 1)], fill=LINE_W)


def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#6c3450")
    d.line([(0, 0), (0, H)], fill="#9c5874")


def grip(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=PLUM_D)
    for y in range(0, H, 2):
        d.line([(0, y), (W, y)], fill=GOLD)


def snow(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#e8f2ff")
    d.line([(0, 0), (W, 0)], fill="#ffffff")
    for x in range(0, W, 5):
        d.ellipse([x - 2, H - 3, x + 4, H + 2], fill="#c4d8f4")
        d.point((x + 2, 1 + (x % 3)), fill="#a8c8f0")


def snowtop(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f4f9ff")
    for i in range(W * H // 14):
        x, y = (i * 7 + 3) % W, (i * 5 + i // 3) % H
        d.point((x, y), fill=("#cfe0fa", "#ffffff", "#b8d4f8")[i % 3])
    for x, y in ((W * 0.18, H * 0.25), (W * 0.8, H * 0.7), (W * 0.7, H * 0.16)):
        blossom(d, x, y, 2.4)


def ice(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=(150, 214, 255, 215))
    d.line([(0, 0), (W, 0)], fill=(250, 254, 255, 255))
    d.line([(0, H), (W, 0)], fill=(220, 244, 255, 255))
    d.line([(0, 0), (0, H)], fill=(236, 250, 255, 255))


# ---------------- nen tuyet ----------------
p.plane("root", (0, 0.1, 0), (17, 17), mandala(96, (150, 222, 255), (196, 168, 255), 6, (180, 224, 255, 70)), facing="y", glow=True)
block("root", (0, 0.75, 0), (9.6, 1.1, 6.4), "#e8f2ff", snow, up=snowtop)
block("root", (0, 0.73, 0), (6.4, 1.06, 9.4), "#e8f2ff", snow, up=snowtop)
block("root", (0, 1.5, 0.3), (6.6, 0.5, 5.8), "#e8f2ff", snow, up=snowtop)
for c, h, ang in (((-4.6, 1.9, -2.6), 2.2, 22.5), ((-5.2, 1.5, -1.3), 1.4, 45), ((4.7, 1.8, 2.5), 2.0, -22.5), ((5.0, 1.4, -2.4), 1.3, -22.5)):
    block("root", c, (0.7, h, 0.7), ICE, ice, rot=(0, 0, ang), glow=True)

p.bone("bo", (0, 2.0, 0), "root")

# hai chiec guoc ló duoi vat ao
for s in (1, -1):
    block("bo", (s * 1.1, 2.0, -2.9), (1.35, 0.55, 1.3), PLUM, plum)


# ---------------- vay kimono (A-line, chuyen mau theo do cao) ----------------
def skirt(y0, y1, seed):
    """Mau theo do cao tuyet doi nen cac tang lien mach: trang o tren -> tim man o gau."""
    def fn(d, t, W, H):
        for j in range(H):
            y = y1 - (y1 - y0) * (j + 0.5) / H
            if y < 3.0:
                col = mix(PLUM_D, PLUM, (y - 1.8) / 1.2)
            elif y < 4.6:
                col = mix("#9c3c80", "#d8a8d8", (y - 3.0) / 1.6)
            else:
                col = mix("#e4d0f0", WHITE, (y - 4.6) / 1.1)
            d.line([(0, j), (W, j)], fill=col)
        for x in range(3, W, 6):
            for j in range(H):
                y = y1 - (y1 - y0) * (j + 0.5) / H
                d.point((x, j), fill=mix("#d4c8ec", "#8c3474", (5.0 - y) / 2.0))
        for i, (bx, by, r) in enumerate(((0.2, 3.5, 2.8), (0.72, 4.2, 2.4), (0.52, 2.7, 2.0), (0.92, 3.1, 1.8), (0.07, 5.0, 1.6))):
            x, j = ((bx + seed * 0.19) % 1) * W, (y1 - by) / (y1 - y0) * H
            if -4 < j < H + 4:
                d.line([(x - 4, j + 4), (x, j), (x + 4, j - 1)], fill=rgba(PLUM_D))
                blossom(d, x, j, r, PINK_L if i % 2 else PINK, turn=i)
        if y0 < 2.5:  # vien gau vang + lop ao trong
            j = (y1 - 2.35) / (y1 - y0) * H
            d.line([(0, j), (W, j)], fill=rgba(GOLD_L))
            for x in range(1, W, 4):
                d.point((x, j + 2), fill=rgba(PINK_L))
    return fn


def fold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WHITE)
    d.rectangle([1, 1, W - 2, H - 2], outline=SHADE_W)


for i, (y0, y1, w, dp) in enumerate(((1.75, 3.2, 7.4, 4.4), (3.2, 4.7, 6.2, 3.8), (4.7, 6.0, 5.0, 3.0), (6.0, 7.0, 4.0, 2.5))):
    block("bo", (0, (y0 + y1) / 2, 0), (w, y1 - y0, dp), WHITE, skirt(y0, y1, i), up=fold)
    block("bo", (0, (y0 + y1) / 2 - 0.02, 0), (w * 0.72, y1 - y0 - 0.02, dp * 1.36), WHITE, skirt(y0, y1, i + 2), up=fold)


def apron(d, t, img):  # day obi tha phia truoc co hoa tiet tuyet
    W, H = img.size
    sw = 1.2 * S(TAU * t)
    for x0, x1, ln, sh in ((3, 11, H - 3, sw), (12, 18, H - 12, -sw)):
        d.polygon([(x0, 0), (x1, 0), (x1 + 1 + sh, ln - 3), ((x0 + x1) / 2 + sh, ln), (x0 - 1 + sh, ln - 3)], fill=rgba(PLUM), outline=rgba(GOLD))
        d.line([(x0 + 2, 1), (x0 + 1 + sh, ln - 5)], fill=rgba(PLUM_L))
    flake(d, 7 + sw * 0.5, H * 0.45, 3.2, rgba(ICE))
    blossom(d, 7 + sw, H - 9, 3, PINK_L)
    flake(d, 15 - sw * 0.5, H * 0.3, 2.2, rgba("#ffffff"))


p.plane("bo", (0.3, 5.0, -2.75), (2.6, 4.6), img_art(21, 36, apron, True))


def train(d, t, img):  # vat ao sau loe rong
    W, H = img.size
    sw = 2 * S(TAU * t)
    pts = [(W * 0.33, 0), (W * 0.67, 0), (W - 6 + sw, H - 8), (W - 2 + sw, H - 2)]
    pts += [(W - 8 - i * 9 + sw, H - 2 - (5 if i % 2 == 0 else 0)) for i in range(1, 6)]
    pts += [(2 + sw, H - 2), (6 + sw, H - 8)]
    d.polygon(pts, fill=rgba(PLUM), outline=rgba(GOLD_L))
    d.polygon([(W * 0.39, 1), (W * 0.61, 1), (W * 0.72 + sw * 0.6, H - 9), (W * 0.28 + sw * 0.6, H - 9)], fill=rgba("#9c3c80"))
    d.line([(W * 0.3, H - 3), (W * 0.45, H * 0.55), (W * 0.6, H * 0.45), (W * 0.62, H * 0.2)], fill=rgba(PLUM_D), width=2)
    for i, (x, y, r) in enumerate(((0.3, 0.72, 4.2), (0.46, 0.53, 3.4), (0.62, 0.42, 3.0), (0.72, 0.72, 3.6), (0.57, 0.2, 2.4))):
        blossom(d, x * W + sw * y, y * H, r, PINK_L if i % 2 else PINK, turn=i)
    for x, y in ((0.18, 0.86), (0.84, 0.88), (0.5, 0.82), (0.4, 0.28)):
        flake(d, x * W + sw, y * H, 3, rgba(ICE))


p.bone("duoi_ao", (0, 6.0, 2.4), "bo")
p.plane("duoi_ao", (0, 3.9, 2.95), (8.6, 4.4), img_art(62, 32, train, True))

# ---------------- than tren ----------------
p.bone("than", (0, 7.0, 0), "bo")
block("than", (0, 8.5, 0), (3.6, 3.2, 2.3), WHITE, robe)
block("than", (0, 9.6, 0), (4.3, 1.1, 2.45), WHITE, robe)
block("than", (0, 7.35, 0), (4.15, 1.3, 2.8), PLUM, plum)
block("than", (0, 7.35, 0), (4.35, 0.35, 2.95), GOLD, gold)


def collar(d, t, img):
    W, H = img.size
    d.polygon([(2, 0), (W - 3, 0), (W // 2, H - 2)], fill=rgba(PLUM))
    d.polygon([(6, 0), (W - 7, 0), (W // 2, H - 7)], fill=rgba("#c8a8e8"))
    d.polygon([(10, 0), (W - 11, 0), (W // 2, H - 11)], fill=rgba(SKIN))
    d.line([(1, 0), (W // 2 + 2, H - 1)], fill=rgba(GOLD), width=1)
    d.line([(W - 2, 0), (W // 2 - 2, H - 1)], fill=rgba(GOLD), width=1)


p.plane("than", (0, 8.95, -1.26), (3.4, 2.5), img_art(28, 20, collar))


def clasp(d, t, img):
    k = 0.5 * S(TAU * t)
    d.ellipse([3, 3, 13, 13], fill=rgba(ICE_D), outline=rgba(GOLD_L), width=1)
    flake(d, 8, 8, 5 + k, rgba("#ffffff"), turn=t * TAU / 6)


p.plane("than", (0, 7.4, -1.52), (1.7, 1.7), img_art(16, 16, clasp, True), glow=True)


def bow(d, t, img):  # no obi lon sau lung
    W, H = img.size
    sw = S(TAU * t)
    for x0, x1 in ((2, 0), (W - 3, W - 1)):
        s = 1 if x0 < W / 2 else -1
        d.polygon([(W / 2, 12), (x0, 1 + sw), (x1, 9), (x0 + s, 20 - sw), (W / 2, 16)], fill=rgba(PLUM), outline=rgba(GOLD_L))
        d.line([(W / 2, 13), (x0 + s * 5, 6 + sw)], fill=rgba(PLUM_D), width=2)
        d.line([(W / 2, 15), (x0 + s * 5, 16 - sw)], fill=rgba(PLUM_D), width=2)
        blossom(d, x0 + s * 7, 10, 3.4, PINK_L)
        d.polygon([(W / 2 - s * 2, 15), (W / 2 - s * 11 + sw, H - 3), (W / 2 - s * 7 + sw, H - 6), (W / 2 - s * 3 + sw, H - 1), (W / 2 + s, 16)],
                  fill=rgba(PLUM_L), outline=rgba(GOLD))
    d.ellipse([W / 2 - 5, 8, W / 2 + 4, 18], fill=rgba(GOLD), outline=rgba(GOLD_D))
    flake(d, W / 2 - 0.5, 13, 3.5, rgba("#ffffff"))


p.plane("than", (0, 6.8, 2.2), (7.6, 4.6), img_art(56, 34, bow, True))
block("than", (0, 7.4, 1.7), (2.2, 1.7, 0.9), PLUM, plum)

# khan long cao tuyet
block("than", (0, 10.3, -1.3), (4.6, 1.15, 1.0), WHITE, fur)
block("than", (0, 10.45, 1.2), (5.2, 1.25, 1.2), WHITE, fur)
for s in (1, -1):
    block("than", (s * 2.3, 10.4, -0.1), (1.3, 1.3, 2.4), WHITE, fur)
    block("than", (s * 2.95, 10.15, -0.2), (0.8, 0.8, 1.4), WHITE, fur)
    block("than", (s * 1.6, 9.65, -1.45), (1.15, 0.8, 0.8), WHITE, fur)


def pompom(d, t, img):  # hai duoi cao long rung rinh
    sw = S(TAU * t)
    for x, ln, k in ((5, 20, 1), (13, 16, -1)):
        d.line([(x, 0), (x + sw * k, ln - 8)], fill=rgba(GOLD), width=1)
        cx, cy = x + sw * k * 1.5, ln - 3
        d.ellipse([cx - 4, cy - 6, cx + 4, cy + 4], fill=rgba("#fbfaff"), outline=rgba("#a898d0"))
        d.polygon([(cx - 3, cy + 1), (cx, cy + 6), (cx + 3, cy + 1)], fill=rgba("#b4a0e4"))
        d.line([(cx - 2, cy - 2), (cx - 1, cy - 4)], fill=rgba("#cfc6ea"))


p.plane("than", (1.75, 8.55, -1.95), (2.0, 2.8), img_art(18, 26, pompom, True))


# ---------------- tay + tay ao rong ----------------
def sleeve(flip):
    def fn(d, t, img):
        W, H = img.size
        sw = 1.5 * S(TAU * t)
        pts = [(2, 1), (15, 0), (24, 9), (25 + sw, H - 6), (19 + sw, H - 1), (6 + sw, H - 2), (1 + sw, H - 9)]
        d.polygon(pts, fill=rgba(WHITE), outline=rgba(LINE_W))
        d.polygon([(1 + sw * 0.6, H - 14), (25 + sw * 0.6, H - 11), (25 + sw, H - 6), (19 + sw, H - 1), (6 + sw, H - 2), (1 + sw, H - 9)], fill=rgba("#c890cc"))
        d.polygon([(1 + sw, H - 9), (25 + sw, H - 6), (19 + sw, H - 1), (6 + sw, H - 2)], fill=rgba(PLUM), outline=rgba(PLUM_D))
        d.line([(1 + sw, H - 9), (25 + sw, H - 6)], fill=rgba(GOLD_L))
        d.line([(3, H - 10), (10, H - 16), (13, H - 24), (20, H - 27)], fill=rgba(PLUM_D), width=1)
        for x, y, r in ((10, H - 16, 3.2), (19, H - 27, 2.6), (16, H - 13, 2.2)):
            blossom(d, x + sw * 0.5, y, r)
        flake(d, 7, H - 26, 2.8, rgba(ICE_D))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"arm_{n}", (s * 2.2, 9.7, 0), "than")
    block(b, (s * 2.55, 9.1, -0.1), (1.3, 1.6, 1.5), WHITE, robe)
    block(b, (s * 3.0, 8.4, -0.7), (1.5, 1.4, 1.9), WHITE, robe)
    block(b, (s * 3.2, 8.45, -1.55), (1.65, 1.55, 0.45), PLUM, plum)
    block(b, (s * 3.4, 8.5, -2.05), (0.95, 0.95, 0.85), SKIN, skin)
    p.plane(b, (s * 3.55, 6.55, -0.75), (3.0, 4.2), img_art(27, 38, sleeve(s < 0), True))
    p.plane(b, (s * 3.3, 6.9, -0.4), (2.0, 3.0), img_art(14, 22, lambda d, t, img: (
        d.polygon([(1, 0), (12, 0), (13, 18), (7, 21), (0, 18)], fill=rgba("#e4d8f4"), outline=rgba(LINE_W)),
        d.polygon([(0, 14), (13, 14), (13, 18), (7, 21), (0, 18)], fill=rgba(PLUM)))), facing="x")

# ---------------- du giay (nghieng 45 do ve sau) ----------------
HX, HY, HZ = -3.6, 8.5, -2.05
L, R = 10.8, 6.9
K = math.sin(math.pi / 4)
CX, CY, CZ = HX, HY + L * K, HZ + L * K
RD = 96  # pixel cho duong kinh du
p.bone("kasa", (HX, HY, HZ), "arm_r")


def kasa_rim(c, r, n, a0, dip):
    """Vanh du hinh vo so: n nhip."""
    pts = []
    for i in range(n * 6):
        a = a0 + TAU * i / (n * 6)
        u = (i % 6) / 6
        rr = r - dip * S(math.pi * u)
        pts.append((c + rr * math.cos(a), c + rr * S(a)))
    return pts


def kasa_top(d, t, img):
    c = (RD - 1) / 2
    a0 = t * TAU / 8
    d.polygon(kasa_rim(c, c, 16, a0, 2.2), fill=rgba(PLUM_D))
    d.polygon(kasa_rim(c, c - 2.5, 16, a0, 2.0), fill=rgba(PLUM))
    d.ellipse([c - 39, c - 39, c + 39, c + 39], fill=rgba("#fbf4ff"), outline=rgba(GOLD), width=2)
    d.ellipse([c - 27, c - 27, c + 27, c + 27], fill=rgba("#c4a4e8"), outline=rgba(PLUM_L), width=2)
    d.ellipse([c - 17, c - 17, c + 17, c + 17], fill=rgba("#fbf4ff"), outline=rgba(PLUM_L))
    d.ellipse([c - 10, c - 10, c + 10, c + 10], fill=rgba(PLUM), outline=rgba(GOLD_L), width=2)
    for i in range(16):
        a = a0 + TAU * i / 16
        d.line([(c + 11 * math.cos(a), c + 11 * S(a)), (c + 46 * math.cos(a), c + 46 * S(a))], fill=rgba("#9874bc"), width=1)
    for i in range(8):
        a = a0 + TAU * (i + 0.25) / 8
        x, y = c + 33 * math.cos(a), c + 33 * S(a)
        b = a + 0.38
        d.line([(x, y), (c + 36 * math.cos(b), c + 36 * S(b))], fill=rgba(PLUM_D), width=2)
        blossom(d, x, y, 6.2, PINK if i % 2 == 0 else PINK_L, turn=a)
        blossom(d, c + 37 * math.cos(b), c + 37 * S(b), 3.0, PINK_L, turn=a)
        a2 = a0 + TAU * (i + 0.75) / 8
        flake(d, c + 22 * math.cos(a2), c + 22 * S(a2), 3.8, rgba("#ffffff"), turn=a2)
        x, y = c + 42.5 * math.cos(a2), c + 42.5 * S(a2)
        d.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=rgba(GOLD_L))


def kasa_under(d, t, img):
    c = (RD - 1) / 2
    a0 = t * TAU / 8
    d.polygon(kasa_rim(c, c, 16, a0, 2.2), fill=rgba(PLUM))
    d.ellipse([c - 42, c - 42, c + 42, c + 42], fill=rgba("#e6d4f6"), outline=rgba(GOLD_L), width=1)
    d.ellipse([c - 33, c - 33, c + 33, c + 33], fill=rgba("#f8eefe"))
    for i in range(8):
        a = a0 + TAU * (i + 0.25) / 8
        blossom(d, c + 35 * math.cos(a), c + 35 * S(a), 4.6, PINK_L, turn=a)
    for i in range(16):
        a = a0 + TAU * i / 16
        e = (c + 46 * math.cos(a), c + 46 * S(a))
        d.line([(c, c), e], fill=rgba("#7c3c60"), width=2)
    for r, col in ((24, PLUM_L), (20, ICE_D), (16, PINK)):  # chi ngu sac dan quanh cot
        pts = [(c + (r if i % 2 else r - 5) * math.cos(a0 + TAU * i / 32), c + (r if i % 2 else r - 5) * S(a0 + TAU * i / 32)) for i in range(33)]
        d.line(pts, fill=rgba(col), width=1)
    d.ellipse([c - 7, c - 7, c + 7, c + 7], fill=rgba(PLUM_D), outline=rgba(GOLD), width=2)


def tier(size):
    """Tang tren cua mai du: cat giua tranh goc nen hoa tiet noi lien."""
    def art(t):
        full = Image.new("RGBA", (RD, RD))
        kasa_top(ImageDraw.Draw(full), t, full)
        o = (RD - size) // 2
        out = full.crop((o, o, o + size, o + size))
        mask = Image.new("L", out.size)
        ImageDraw.Draw(mask).ellipse([0, 0, size - 1, size - 1], fill=255)
        clean = Image.new("RGBA", out.size)
        clean.paste(out, (0, 0), mask)
        ImageDraw.Draw(clean).ellipse([0, 0, size - 1, size - 1], outline=rgba(PLUM_L))
        return clean
    art.animated = True
    return art


def disc(y, dia, up, under=None):
    spec = {"up": ("art", up)}
    spec["down"] = ("art", under or up, "flipv")
    p._add("kasa", (CX, CY + y, CZ), (dia, 0.02, dia), (45, 0, 0), (CX, CY, CZ), spec, False)


disc(0.0, 2 * R, img_art(RD, RD, kasa_top, True), img_art(RD, RD, kasa_under, True))
disc(0.6, 2 * R * 72 / RD, tier(72))
disc(1.15, 2 * R * 50 / RD, tier(50))
disc(1.65, 2 * R * 26 / RD, tier(26))


def dome(d, t, img):  # bien dang mai du khi nhin ngang
    W, H = img.size
    d.polygon([(0, H - 1), (10, H - 6), (23, H - 10), (36, H - 13), (W / 2, 0), (W - 37, H - 13), (W - 24, H - 10), (W - 11, H - 6), (W - 1, H - 1)],
              fill=rgba(PLUM), outline=rgba(PLUM_D))
    d.line([(10, H - 5), (23, H - 9), (36, H - 12), (W / 2, 2), (W - 37, H - 12), (W - 24, H - 9), (W - 11, H - 5)], fill=rgba("#fbf4ff"), width=2)
    for x in range(8, W - 6, 10):
        d.line([(W / 2, 1), (x, H - 1)], fill=rgba(GOLD))


p.plane("kasa", (CX, CY + 0.9, CZ), (2 * R, 1.8), img_art(96, 16, dome), rot=(45, 0, 0), pivot=(CX, CY, CZ), facing="x")
block("kasa", (CX, CY + 2.1, CZ), (0.8, 1.0, 0.8), GOLD, gold, rot=(45, 0, 0), pivot=(CX, CY, CZ))
# can du + tay cam
mid = L / 2 - 0.9
block("kasa", (HX, HY + mid * K, HZ + mid * K), (0.34, L + 1.6, 0.34), "#6c3450", wood, rot=(45, 0, 0))
block("kasa", (HX, HY - 0.35 * K, HZ - 0.35 * K), (0.55, 2.0, 0.55), PLUM_D, grip, rot=(45, 0, 0))


def charm(d, t, img):  # day tua bong tuyet treo o vanh du
    sw = 1.6 * S(TAU * t)
    d.line([(7, 0), (7 + sw * 0.5, 9)], fill=rgba(GOLD), width=1)
    blossom(d, 7 + sw * 0.3, 4, 2.6)
    flake(d, 7 + sw * 0.7, 13, 5, rgba("#ffffff"))
    d.ellipse([6 + sw * 0.7, 12, 8 + sw * 0.7, 14], fill=rgba(ICE_D))
    d.line([(7 + sw * 0.8, 18), (7 + sw, 23)], fill=rgba(PINK), width=2)


charm_art = img_art(16, 24, charm, True)
for x, y, z in ((CX - R + 0.3, CY - 1.7, CZ), (CX + R - 0.3, CY - 1.7, CZ)):
    p.plane("kasa", (x, y, z), (2.1, 3.2), charm_art, glow=True)


def whirl(d, t, img):  # gio tuyet khi du xoay nhanh
    c = 47.5
    for i in range(6):
        a0 = 360 * t + i * 60
        d.arc([3, 3, 92, 92], a0, a0 + 30, fill=(255, 255, 255, 255), width=3)
        d.arc([14, 14, 81, 81], a0 + 24, a0 + 48, fill=(180, 228, 255, 255), width=2)
        a = math.radians(a0 + 34)
        flake(d, c + 44 * math.cos(a), c + 44 * S(a), 4, (255, 255, 255, 255))


p.bone("xoay", (CX, CY, CZ), "kasa")
p.plane("xoay", (CX, CY - 0.5, CZ), (16.5, 16.5), img_art(96, 96, whirl, True), rot=(45, 0, 0), pivot=(CX, CY, CZ), facing="y", glow=True)


# ---------------- canh man phu bang (tay trai) ----------------
def branch(d, t, img):
    W, H = img.size
    bark, hi = rgba("#4c2444"), rgba("#9c6c9c")
    for pts, w in ((((3, 55), (9, 43), (12, 31), (21, 21), (22, 6)), 4), (((12, 33), (6, 24), (7, 13)), 3), (((18, 24), (29, 20), (33, 11)), 2), (((9, 43), (20, 39), (26, 33)), 2)):
        d.line(pts, fill=bark, width=w, joint="curve")
        d.line([(x - 1, y) for x, y in pts], fill=hi, width=1)
    for x, y, ln in ((10, 41, 6), (25, 22, 7), (17, 39, 4), (6, 22, 4)):  # nhu bang
        d.polygon([(x - 2, y), (x + 1, y), (x - 0.5, y + ln)], fill=rgba(ICE), outline=rgba(ICE_D))
    k = 0.5 * S(TAU * t)
    for i, (x, y, r) in enumerate(((22, 7, 5.6), (7, 12, 4.8), (32, 12, 4.2), (15, 27, 5.0), (27, 32, 4.0), (27, 19, 2.6))):
        blossom(d, x, y, r + (k if i % 2 else -k), PINK if i % 2 == 0 else PINK_L, turn=i * 0.7)
    for x, y in ((14, 8), (33, 3), (3, 31)):
        flake(d, x, y, 2.6 + k, rgba("#ffffff"))


branch_art = img_art(36, 56, branch, True)
p.bone("canh", (3.45, 8.5, -2.3), "arm_l")
p.plane("canh", (5.45, 11.9, -2.55), (4.8, 7.5), branch_art, glow=True)
p.plane("canh", (5.2, 11.9, -2.45), (3.2, 7.5), branch_art, facing="x", glow=True)

# ---------------- dau ----------------
p.bone("head", (0, 10.8, 0), "than")
block("head", (0, 13.3, 0), (5.6, 4.8, 4.8), SKIN, skin)
block("head", (0, 15.8, 0.15), (6.2, 1.2, 5.4), HAIR, hair)
block("head", (0, 16.6, 0.3), (4.9, 0.5, 4.3), HAIR, hair)
block("head", (0, 13.4, 2.5), (6.2, 5.2, 1.0), HAIR, hair)
for s in (1, -1):
    block("head", (s * 3.0, 13.6, 0.85), (0.6, 4.4, 3.6), HAIR, hair)
# bui toc + tram hoa man
block("head", (0.5, 17.6, 0.7), (2.8, 1.5, 2.2), HAIR, hair)
block("head", (0.5, 17.75, 0.7), (2.0, 2.0, 1.7), HAIR, hair)
block("head", (0.5, 16.95, 0.7), (3.0, 0.45, 2.45), PLUM, plum)
block("head", (0.5, 17.9, 0.7), (5.8, 0.28, 0.28), GOLD, gold)


def kanzashi(d, t, img):
    blossom(d, 9, 10, 7, PINK, turn=0.3)
    blossom(d, 19, 7, 5, "#ffffff", PINK, turn=1)
    blossom(d, 19, 17, 4, PINK_L, turn=2)
    k = 1 if (t * 2) % 1 < 0.5 else 0
    flake(d, 26, 12, 3 + k, rgba(ICE))


kz = img_art(30, 22, kanzashi, True)
p.plane("head", (2.3, 16.45, -2.75), (3.5, 2.6), kz, glow=True)
p.plane("head", (2.6, 17.9, -0.55), (3.0, 2.2), kz, glow=True)


def dangle(d, t, img):
    sw = 1.5 * S(TAU * t)
    for x, ln in ((3, 24), (8, 18)):
        for y in range(0, ln, 3):
            off = sw * y / ln
            d.ellipse([x + off - 1, y, x + off + 1, y + 2], fill=rgba(GOLD_L if y % 2 else PINK_L))
        d.polygon([(x + sw - 2, ln), (x + sw, ln + 5), (x + sw + 2, ln)], fill=rgba(ICE), outline=rgba(ICE_D))


p.plane("head", (3.55, 14.25, -2.2), (1.5, 3.8), img_art(12, 30, dangle, True), glow=True)

# toc dai sau lung
p.bone("toc", (0, 11.2, 2.7), "head")
for y, z, w, h in ((10.3, 3.0, 4.2, 1.8), (8.7, 3.25, 3.1, 1.6), (7.2, 3.45, 2.2, 1.5)):
    block("toc", (0, y, z), (w, h, 0.9), HAIR, hair)
block("toc", (0, 8.1, 3.4), (2.85, 0.55, 1.15), PLUM, plum)


def backhair(d, t, img):
    W, H = img.size
    for i, x0 in enumerate((10, 46, 17, 39, 24, 32, 28)):
        sw = 2.6 * S(TAU * (t + i / 7))
        out = (x0 - W / 2) * 0.28
        ln = H - 3 - max(0, abs(x0 - 28) - 4) * 1.25
        pts = [(x0 - 5, 1), (x0 + 5, 1), (x0 + out * 0.6 + 4 + sw * 0.5, ln * 0.6), (x0 + out + sw, ln), (x0 + out * 0.5 - 3 + sw * 0.5, ln * 0.62)]
        d.polygon(pts, fill=rgba((HAIR, "#c8b4ee", "#a890d8")[i % 3]), outline=rgba(HAIR_D))
        d.line([(x0, 3), (x0 + out * 0.6 + sw * 0.5, ln * 0.6), (x0 + out * 0.9 + sw * 0.9, ln - 6)], fill=rgba(HAIR_L))
    for x, y in ((18, 28), (37, 38), (27, 52)):
        flake(d, x, y, 3, rgba("#ffffff"))


p.plane("toc", (0, 8.6, 3.93), (7.0, 8.6), img_art(56, 66, backhair, True))


def ribbon(d, t, img):
    sw = S(TAU * t)
    for s in (1, -1):
        d.polygon([(15, 7), (15 + s * 12, 1 + sw), (15 + s * 13, 12 - sw)], fill=rgba(PLUM), outline=rgba(GOLD))
        d.line([(15, 8), (15 + s * 6 + sw, 21)], fill=rgba(PLUM_L), width=3)
    blossom(d, 15, 7, 5, PINK)


p.plane("head", (0, 13.0, 3.12), (3.8, 2.8), img_art(31, 23, ribbon, True))

FZ = -2.42


def bangs(d, t, img):
    sw = S(TAU * t)
    d.polygon([(0, 0), (47, 0), (47, 15), (43, 9), (39, 13), (35, 6), (31, 10), (25, 2), (23, 4), (21, 2), (16, 10), (12, 6), (8, 13), (4, 9), (0, 15)],
              fill=rgba(HAIR), outline=rgba(HAIR_D))
    for x in (6, 12, 34, 41):
        d.line([(x, 1), (x + sw, 7)], fill=rgba(HAIR_L), width=1)


p.plane("head", (0, 14.75, FZ - 0.14), (6.1, 2.2), img_art(48, 17, bangs, True))


def huadian(d, t, img):
    blossom(d, 4, 4, 3.6, "#e8407c", GOLD_L, "#e8407c")


p.plane("head", (0, 14.6, FZ - 0.08), (0.9, 0.9), img_art(9, 9, huadian))


def lock(flip):
    def fn(d, t, img):
        sw = 1.5 * S(TAU * t)
        d.polygon([(1, 0), (11, 0), (10 + sw * 0.5, 20), (9 + sw, 39), (3 + sw, 39), (2 + sw * 0.5, 20)], fill=rgba(HAIR), outline=rgba(HAIR_D))
        d.line([(5, 2), (5 + sw * 0.5, 22), (5 + sw, 36)], fill=rgba(HAIR_L), width=1)
        d.rectangle([2 + sw * 0.7, 27, 10 + sw * 0.7, 30], fill=rgba(PLUM), outline=rgba(GOLD))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s in (1, -1):
    p.plane("head", (s * 2.95, 12.3, FZ - 0.05), (1.3, 4.9), img_art(12, 40, lock(s > 0), True))

# mat
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.3, 12.75, FZ - 0.03), "head")
    p.plane(f"eye_{n}", (s * 1.3, 12.75, FZ - 0.06), (1.5, 1.75), eye("#8438b0", "#f0a0e8", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.3, 12.75, FZ - 0.08), "head")
    p.plane(f"lid_{n}", (s * 1.3, 12.75, FZ - 0.1), (1.6, 1.85), lid(INK))
    p.plane("head", (s * 1.35, 13.85, FZ - 0.05), (1.15, 0.4),
            img_art(10, 3, lambda d, t, img, s=s: d.line([(0, 1), (5, 0), (9, 2)] if s > 0 else [(0, 2), (4, 0), (9, 1)], fill=rgba("#74589c"))))


def blush(d, t, img):
    d.ellipse([0, 0, 7, 4], fill=(255, 130, 160, 215))
    d.point((2, 1), fill=(255, 216, 228, 255))


blush_art = img_art(8, 5, blush)
for s in (1, -1):
    p.plane("head", (s * 1.95, 11.65, FZ - 0.05), (0.95, 0.6), blush_art)
p.bone("mieng", (0, 11.45, FZ - 0.05), "head")
p.plane("mieng", (0, 11.45, FZ - 0.07), (1.0, 0.5), img_art(8, 4, lambda d, t, img: d.line([(1, 1), (3, 2), (5, 2), (6, 1)], fill=rgba("#c0486c"))))
p.bone("float_mieng", (0, 11.4, FZ - 0.06), "head")
p.plane("float_mieng", (0, 11.35, FZ - 0.11), (1.05, 0.85), img_art(10, 7, lambda d, t, img: (
    d.chord([0, -4, 9, 6], 0, 180, fill=rgba("#8c2850"), outline=rgba("#b04870")), d.ellipse([3, 3, 6, 5], fill=rgba("#ff8c9c")))))


# ---------------- bong tuyet bay quanh ----------------
def snowflake(variant):
    def art(t):
        img = Image.new("RGBA", (15, 15))
        d = ImageDraw.Draw(img)
        a = t * TAU / 6
        flake(d, 7, 7, 6.4, rgba(ICE_D), 3, a)
        flake(d, 7, 7, 6.2, rgba("#ffffff"), 1, a)
        if variant:
            d.ellipse([5, 5, 9, 9], fill=rgba(ICE), outline=rgba("#ffffff"))
        return img
    art.animated = True
    return art


def petal(d, t, img):
    k = S(TAU * t)
    d.polygon([(2, 4 + k), (6, 1), (9, 3), (8, 5), (10, 6 - k), (6, 9), (3, 8)], fill=rgba(PINK_L), outline=rgba(PINK))


flakes = (snowflake(False), snowflake(True), img_art(12, 11, petal, True))
FLAKES = ((-9.6, 12.0, -2.0, 0, 1.9), (8.8, 14.0, 1.0, 1, 1.8), (-6.8, 9.0, -4.0, 2, 1.3), (7.6, 9.5, -3.0, 0, 1.3),
          (8.0, 12.5, 4.0, 2, 1.3), (-8.4, 10.0, 3.6, 1, 1.5))
for i, (x, y, z, kind, size) in enumerate(FLAKES):
    f = p.bone(f"float_tuyet{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (size, size), flakes[kind], glow=True)


# ---------------- hieu ung theo trang thai ----------------
def blizzard(d, t, img):  # vong bao tuyet hoa quanh nguoi
    c = 47.5
    for i in range(4):
        a0 = 360 * t + i * 90
        for k, (w, al) in enumerate(((6, 250), (4, 180), (2, 110))):
            d.arc([3, 3, 92, 92], a0 - k * 24, a0 - k * 24 + 28, fill=(214, 240, 255, al), width=w)
        d.arc([13, 13, 82, 82], a0 + 40, a0 + 76, fill=(210, 180, 255, 220), width=2)
        for da, rr, kind in ((34, 43, 0), (52, 37, 1), (62, 45, 0)):
            a = math.radians(a0 + da)
            x, y = c + rr * math.cos(a), c + rr * S(a)
            if kind:
                blossom(d, x, y, 4.2, turn=a)
            else:
                flake(d, x, y, 3.6, (255, 255, 255, 255))


p.bone("float_gio", (0, 4.5, 0), "root")
p.plane("float_gio", (0, 4.5, 0), (18, 18), img_art(96, 96, blizzard, True), facing="y", glow=True)


def spikes(d, t, img):  # tinh the bang moc len
    W, H = img.size
    for x, h, w in ((8, 22, 5), (16, 34, 6), (25, 18, 4), (W - 9, 24, 5), (W - 18, 36, 6), (W - 27, 16, 4)):
        d.polygon([(x - w, H - 1), (x - w * 0.6, H - h * 0.7), (x, H - h), (x + w * 0.6, H - h * 0.65), (x + w, H - 1)], fill=rgba("#9cd8ff", 225), outline=rgba("#f0fcff"))
        d.line([(x, H - h + 1), (x - 1, H - 2)], fill=rgba("#ffffff"))
        d.line([(x + w * 0.5, H - h * 0.5), (x + 1, H - 2)], fill=rgba(ICE_D))
    for i in range(6):
        u = (t * 2 + i / 6) % 1
        flake(d, 6 + i * 13, H - 10 - 30 * u, 2.4, (255, 255, 255, int(255 * (1 - u))))


p.bone("float_bang", (0, 1.0, -3.0), "root")
p.plane("float_bang", (0, 4.0, -3.4), (16, 6.4), img_art(84, 40, spikes, True), glow=True)
p.plane("float_bang", (0, 4.0, 4.6), (16, 6.4), img_art(84, 40, spikes, True), glow=True)


def burst(d, t, img):  # bong tuyet lon no sau lung
    W, H = img.size
    c = (W - 1) / 2
    a = t * TAU / 6
    flake(d, c, c, 45, rgba(ICE_D), 5, a)
    flake(d, c, c, 44, rgba("#ffffff"), 2, a)
    for i in range(6):
        b = a + TAU * (i + 0.5) / 6
        blossom(d, c + 34 * math.cos(b), c + 34 * S(b), 6, PINK if i % 2 else PINK_L, turn=b)
        x, y = c + 44 * math.cos(b), c + 44 * S(b)
        d.polygon([(x - 3, y), (x, y - 3), (x + 3, y), (x, y + 3)], fill=rgba(GOLD_L))


p.bone("float_no", (0, 11.5, 6.0), "root")
p.plane("float_no", (0, 11.5, 11.2), (20, 20), img_art(96, 96, burst, True), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (244, 72, 140, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (80, 36, 112, 255)), (0, (240, 248, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


def puff(d, t, img):  # hoi tuyet thoi ra tu long ban tay
    for i in range(14):
        u = (t * 2 + i / 14) % 1
        x = 4 + 38 * u
        y = 13 + (i % 5 - 2) * 9 * u
        if i % 3 == 0:
            blossom(d, x, y, 2 + 1.6 * u, PINK_L)
        else:
            flake(d, x, y, 1.6 + 2.8 * u, rgba(ICE_D), 2)
            flake(d, x, y, 1.6 + 2.8 * u, (255, 255, 255, 255))


p.bone("float_tim", (6.4, 17.0, -3), "root")
p.plane("float_tim", (6.4, 17.0, -3), (3.8, 3.3), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (5.4, 17.0, -3), "root")
p.plane("float_zz", (5.4, 17.0, -3), (4.2, 4.2), img_art(18, 18, zzz, True), glow=True)
p.bone("float_thoi", (-7.4, 8.8, -3.4), "root")
p.plane("float_thoi", (-7.4, 8.8, -3.4), (6.6, 3.8), img_art(46, 27, lambda d, t, img: (puff(d, t, img), img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))), True), glow=True)


def drift(d, t, img):  # chan tuyet dap khi ngu
    W, H = img.size
    bumps = ((10, 12, 11), (24, 9, 13), (41, 11, 12), (56, 8, 13), (69, 13, 10))
    for grow, col in ((1.4, "#98b4e8"), (0, "#f4f9ff")):
        for x, y, r in bumps:
            d.ellipse([x - r - grow, y - r * 0.7 - grow + 5, x + r + grow, y + r * 0.7 + grow + 5], fill=rgba(col))
    for x, y in ((14, 16), (33, 13), (50, 17), (66, 16)):
        flake(d, x, y, 2.6, rgba(ICE_D))
    blossom(d, 25, 19, 3.2)
    blossom(d, 58, 11, 2.6, PINK_L)


p.bone("float_chan", (0, 2.6, -4.6), "root")
p.plane("float_chan", (0, 2.7, -4.6), (11.5, 3.8), img_art(78, 26, drift, True), glow=True)

for i, c in enumerate(((-9.8, 17.0, 1), (8.2, 19.0, 0), (6.6, 4.2, -4))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.5, 1.5), twinkle(("#d8f4ff", "#ffffff", "#ffd8f0")[i]), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "head", "toc", "duoi_ao", "arm_l", "arm_r", "kasa", "canh", "mieng")
EXTRA = ("float_gio", "float_bang", "float_no", "float_tim", "float_zz", "float_thoi", "float_chan", "float_mieng")


def snowfall(anim, speed, drop):
    """Bong tuyet roi vong lap; nho dan o hai dau nen khong giat."""
    for i in range(len(FLAKES)):
        ph = (i * 0.37) % 1

        def pos(k, ph=ph, i=i):
            u = (k * speed + ph) % 1
            return (0.8 * S(TAU * (u + i / 6)), drop * (0.5 - u), 0)

        def scale(k, ph=ph):
            u = (k * speed + ph) % 1
            return (max(0.01, min(1.0, u / 0.14, (1 - u) / 0.14)),) * 3

        p.animate(anim, f"float_tuyet{i}", "position", pos)
        p.animate(anim, f"float_tuyet{i}", "scale", scale)


def blink(anim, on, sides=("l", "r")):
    for n in ("l", "r"):
        shut = (lambda k: on(k)) if n in sides else (lambda k: False)
        p.animate(anim, f"eye_{n}", "scale", lambda k, f=shut: HIDE if f(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k, f=shut: SHOW if f(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "float_mieng", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "xoay", "scale", lambda k: HIDE)
    p.animate(anim, "bo", "position", lambda k: (0, 0.3 + 0.3 * S(TAU * k), 0))
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 3)), 0))
    snowfall(anim, 1, 7.0)

# cho: dua canh man len ngam, nghieng dau, mim cuoi
gaze = lambda k: win(k, 0.3, 0.68)
p.animate("idle", "head", "rotation", lambda k: (0, 0, 7 * gaze(k)))
p.animate("idle", "arm_l", "rotation", lambda k: (0, 0, 22.5 * gaze(k)))
p.animate("idle", "canh", "rotation", lambda k: (0, 0, -22.5 * gaze(k)))
blink("idle", lambda k: 0.16 < k < 0.19 or 0.84 < k < 0.87)
talk("idle", lambda k: 0.46 < k < 0.62)

# bay: luot gio, toc va vat ao bay ra sau
p.animate("fly", "root", "position", lambda k: (0, 1.6 + 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "than", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "head", "rotation", lambda k: (-22.5, 0, 0))
p.animate("fly", "toc", "rotation", lambda k: (-22.5 if S(TAU * 3 * k) > -0.2 else -45, 0, 0))
p.animate("fly", "duoi_ao", "rotation", lambda k: (-22.5 if S(TAU * 3 * k + 1.5) > -0.2 else -45, 0, 0))
p.animate("fly", "float_gio", "scale", lambda k: (0.72, 1, 0.72))
p.animate("fly", "float_gio", "position", lambda k: (0, -2.6, 0))
talk("fly", lambda k: True)
snowfall("fly", 2, 9.0)

# vui: nang du, du xoay tit, bang moc, bao tuyet hoa cuon quanh, bong tuyet lon no
up = lambda k: win(k, 0.08, 0.92)
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.8)))
p.animate("happy", "bo", "position", lambda k: (0, 0.3 + 2.4 * air(k), 0))
p.animate("happy", "arm_r", "position", lambda k: (0.3 * up(k), 1.3 * up(k), -0.3 * up(k)))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, 67.5 * up(k)))
p.animate("happy", "canh", "rotation", lambda k: (0, 0, -67.5 * up(k)))
p.animate("happy", "canh", "scale", lambda k: (1 + 0.2 * up(k),) * 3)
p.animate("happy", "head", "rotation", lambda k: (0, 0, 9 * S(TAU * 2 * k) * up(k)))
p.animate("happy", "toc", "rotation", lambda k: (-22.5 if up(k) > 0.5 else 0, 0, 0))
p.animate("happy", "duoi_ao", "rotation", lambda k: (-22.5 if up(k) > 0.5 else 0, 0, 0))
p.animate("happy", "xoay", "scale", pop(0.1, 0.94))
p.animate("happy", "float_gio", "scale", pop(0.12, 0.95))
p.animate("happy", "float_gio", "position", lambda k: (0, -2.0 + 9.0 * min(1.0, max(0.0, (k - 0.2) / 0.6)), 0))
p.animate("happy", "float_bang", "scale", lambda k: (1, max(0.01, min(1.0, (k - 0.12) / 0.16, (0.96 - k) / 0.16)), 1) if 0.12 < k < 0.96 else HIDE)
p.animate("happy", "float_no", "scale", pop(0.3, 0.92))
p.animate("happy", "float_no", "position", lambda k: (0, 2.0 * air(k), 0))
p.animate("happy", "float_tim", "scale", pop(0.55, 0.96))
blink("happy", lambda k: 0.22 < k < 0.8)
talk("happy", lambda k: 0.06 < k < 0.94)
snowfall("happy", 3, 11.0)

# chao: cui chao kieu cach, roi nang canh man vay, nhay mat, thoi hoi tuyet hoa
nod = lambda k: 0.08 < k < 0.3
wave = lambda k: 0.4 < k < 0.92
p.animate("greet", "than", "rotation", lambda k: (22.5 if nod(k) else 0, 0, 0))
p.animate("greet", "head", "rotation", lambda k: (0, 0, 10 if wave(k) else 0))
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, (67.5 if int(k * 12) % 2 else 45) if wave(k) else 0))
p.animate("greet", "canh", "rotation", lambda k: (0, 0, -45 if wave(k) else 0))
for n in ("l", "r"):
    shut = lambda k, n=n: nod(k) or (n == "l" and 0.55 < k < 0.82)
    p.animate("greet", f"eye_{n}", "scale", lambda k, f=shut: HIDE if f(k) else SHOW)
    p.animate("greet", f"lid_{n}", "scale", lambda k, f=shut: SHOW if f(k) else HIDE)
talk("greet", wave)
p.animate("greet", "float_thoi", "scale", pop(0.46, 0.94))
p.animate("greet", "float_thoi", "position", lambda k: (1.2 * min(1.0, max(0.0, (k - 0.46) / 0.45)), 0, 0))
p.animate("greet", "float_tim", "scale", pop(0.62, 0.96))

# ngu: ha thap, guc dau, chan tuyet phu truoc, tuyet roi cham
p.animate("sleep", "bo", "position", lambda k: (0, -0.2 + 0.15 * S(TAU * k), 0))
p.animate("sleep", "head", "rotation", lambda k: (8, 0, 9))
p.animate("sleep", "head", "position", lambda k: (0, -0.25 + 0.12 * S(TAU * k), 0))
p.animate("sleep", "float_chan", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
blink("sleep", lambda k: True)
talk("sleep", lambda k: False)
snowfall("sleep", 0.5, 6.0)

p.spawn_style, p.despawn_style = "comet", "ascend"
p.save()

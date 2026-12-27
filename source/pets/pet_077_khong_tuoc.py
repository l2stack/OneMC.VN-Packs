"""Khong Tuoc Ngoc (huyen thoai): cong lam ngoc vuong mien long vu, quat duoi ba tang mat ngoc lap lanh xoe cup,
canh dong vang, dung tren da ngoc giua hoa sen va tran phap vang, ba vien bao ngoc bay quanh."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, mandala, twinkle

p = Pet(77, "khong_tuoc", "Khong Tuoc Ngoc", "[huyen thoai] thu",
        "Cong ngoc vuong mien long vu, xoe quat duoi tram mat ngoc, ba vien bao ngoc bay quanh, tran phap vang")

BLUE, BLUE_L, BLUE_D = "#2458d8", "#4c94ff", "#1c3490"
TEAL, TEAL_L = "#14a89c", "#54e4c8"
GOLD, GOLD_L, GOLD_D = "#f4bc34", "#ffec90", "#b4761c"
INK = "#101838"
C = Math = None


def plume(d, t, W, H):
    """Long vu xep vay: xanh lam, vien ngoc, cham vang."""
    d.rectangle([0, 0, W, H], fill=BLUE)
    for j, y in enumerate(range(-2, H + 3, 4)):
        for x in range(-4 + (j % 2) * 3, W + 4, 6):
            d.pieslice([x - 3, y - 3, x + 3, y + 4], 0, 180, fill=(BLUE, "#2c68e8", "#1c48c0")[(x + j) % 3])
            d.arc([x - 3, y - 3, x + 3, y + 4], 20, 160, fill=TEAL_L if (x + y) % 5 else GOLD_L)


def teal(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=TEAL)
    for j, y in enumerate(range(0, H + 3, 3)):
        for x in range((j % 2) * 2, W + 3, 4):
            d.arc([x - 2, y - 2, x + 2, y + 2], 0, 180, fill=TEAL_L)
            d.point((x, y), fill=BLUE_L)


def headfn(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BLUE)
    d.line([(1, 0), (max(1, W - 2), 0)], fill=BLUE_L)
    for i in range(W * H // 14):
        x, y = (i * 13 + H) % max(1, W), (i * 7 + W) % max(1, H)
        d.point((x, y), fill=BLUE_L if i % 2 else "#1c48c0")


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    if min(W, H) >= 3:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        x = int((t * 2 % 1) * (W + H + 12)) - H - 6
        d.line([(x, H), (x + H, 0)], fill=GOLD_L, width=2)


gold.animated = True


def jade(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#48b890")
    d.line([(0, 0), (W, 0)], fill="#b4f4d0")
    for i in range(max(1, W * H // 40)):
        x, y = (i * 23 + H) % max(1, W), (i * 11 + W) % max(1, H)
        d.line([(x, y), (x + 3, y + 2), (x + 6, y + 1)], fill="#8ce4bc" if i % 2 else "#2c8c74")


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


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


# ---------------- tran phap + da ngoc + sen ----------------
p.plane("root", (0, 0.15, 0.3), (18, 18), mandala(96, (255, 208, 80), (96, 232, 208), 16, 0), facing="y", glow=True)
block("root", (0, 0.95, 0.2), (8.4, 1.5, 5.4), "#48b890", jade)
block("root", (0, 0.93, 0.2), (6.4, 1.46, 7.0), "#48b890", jade)
block("root", (0, 2.1, 0.2), (6.6, 0.9, 4.2), "#48b890", jade)
block("root", (0, 2.08, 0.2), (5.0, 0.88, 5.2), "#48b890", jade)
block("root", (0, 1.7, 0.2), (8.6, 0.3, 5.6), GOLD, gold)


def lotus(d, t, img):
    sw = 0.8 * S(TAU * t)
    d.ellipse([2, 20, 37, 29], fill=rgba("#3ca864"), outline=rgba("#20704c"))
    for dx, h, col in ((-13, 9, "#f478ac"), (13, 9, "#f478ac"), (-8, 14, "#ff98c0"), (8, 14, "#ff98c0"), (0, 18, "#ffc0d8")):
        x = 20 + dx * 0.55
        tip = (20 + dx + sw, 24 - h)
        d.polygon([(20, 25), (x - 5, 24 - h * 0.45), tip, (x + 5, 24 - h * 0.45)], fill=rgba(col), outline=rgba("#c04880"))
    d.ellipse([17, 19, 23, 23], fill=rgba(GOLD_L), outline=rgba(GOLD_D))


for i, (x, z, sz) in enumerate(((-5.6, -2.4, 4.4), (5.8, -1.6, 3.6), (-4.6, 3.6, 3.2))):
    p.plane("root", (x, 1.5 + sz * 0.3, z), (sz, sz * 0.75), img_art(40, 30, lotus, True))


# ---------------- quat duoi ----------------
def feather_eye(d, cx, cy, ang, ln, t, i, big=1.0):
    """Mot long duoi: cong, to to, mat ngoc o dau."""
    ux, uy = math.cos(ang), -S(ang)
    nx, ny = -uy, ux
    tip = (cx + ux * ln, cy + uy * ln)
    w = 7.5 * big
    body = [(cx, cy), (cx + ux * ln * 0.55 + nx * w * 0.7, cy + uy * ln * 0.55 + ny * w * 0.7),
            (tip[0] + nx * w, tip[1] + ny * w), (tip[0] + ux * w * 1.3, tip[1] + uy * w * 1.3),
            (tip[0] - nx * w, tip[1] - ny * w), (cx + ux * ln * 0.55 - nx * w * 0.7, cy + uy * ln * 0.55 - ny * w * 0.7)]
    d.polygon(body, fill=rgba(("#149c84", "#18ac8c", "#108c80")[i % 3]), outline=rgba("#0c5858"))
    for k in range(3, 10):  # to long
        f = k / 10
        bx, by = cx + ux * ln * f, cy + uy * ln * f
        for s in (-1, 1):
            d.line([(bx, by), (bx + ux * 7 + nx * s * w * f * 0.95, by + uy * 7 + ny * s * w * f * 0.95)], fill=rgba("#54e0b4" if k % 2 else "#2cc0a0"))
    d.line([(cx, cy), tip], fill=rgba("#e8c860"), width=1)
    lit = (t * 2 + i * 0.17) % 1 < 0.3
    for r, col in ((6.6, "#ffcc40" if lit else "#dca028"), (5.0, "#b0641c"), (3.8, "#38e8d0" if lit else "#1cc0c0"), (2.4, "#2448c8"), (1.2, "#101450")):
        rr = r * big
        ex, ey = tip[0] + ux * (6.6 - r) * big * 0.25, tip[1] + uy * (6.6 - r) * big * 0.25
        d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=rgba(col))
    d.point((tip[0] - 2, tip[1] - 2), fill=(255, 255, 255, 255))
    if lit:
        x, y = tip
        d.line([(x - 5, y - 3), (x - 1, y - 3)], fill=(255, 255, 230, 255))
        d.line([(x - 3, y - 5), (x - 3, y - 1)], fill=(255, 255, 230, 255))


FW, FH, U = 168, 138, 6.0
BASE = (FW / 2, 102)


def fan_back(d, t, img):
    cx, cy = BASE
    for i in range(13):
        a = math.radians(-14 + 208 * i / 12) + 0.018 * S(TAU * (t + i / 13))
        feather_eye(d, cx, cy, a, 71 + (3 if i % 2 else 0), t, i)


def fan_mid(d, t, img):
    cx, cy = BASE
    for i in range(12):
        a = math.radians(-6 + 192 * i / 11) - 0.02 * S(TAU * (t + i / 12))
        feather_eye(d, cx, cy, a, 49, t, i + 5, 0.82)


def fan_in(d, t, img):
    cx, cy = BASE
    for i in range(15):
        a = math.radians(-8 + 196 * i / 14)
        ux, uy = math.cos(a), -S(a)
        tip = (cx + ux * 34, cy + uy * 34)
        d.polygon([(cx - uy * 3, cy + ux * 3), (tip[0] - uy * 4, tip[1] + ux * 4), (tip[0] + ux * 7, tip[1] + uy * 7),
                   (tip[0] + uy * 4, tip[1] - ux * 4), (cx + uy * 3, cy - ux * 3)], fill=rgba(("#8ce884", "#c4f488")[i % 2]), outline=rgba("#2c8c60"))
        d.line([(cx, cy), tip], fill=rgba("#f4fcc0"))
        d.ellipse([tip[0] - 2, tip[1] - 2, tip[0] + 2, tip[1] + 2], fill=rgba(GOLD), outline=rgba(GOLD_D))


QP = (0, 7.0, 3.6)
PY = QP[1] + (BASE[1] - FH / 2) / U
p.bone("bo", (0, 2.5, 0), "root")
p.bone("quat", QP, "bo")
p.plane("quat", (0, PY, 4.0), (FW / U, FH / U), img_art(FW, FH, fan_back, True), glow=True)
p.plane("quat", (0, PY, 3.6), (FW / U, FH / U), img_art(FW, FH, fan_mid, True), glow=True)
p.plane("quat", (0, PY, 3.2), (FW / U, FH / U), img_art(FW, FH, fan_in, True))

# ---------------- chan ----------------
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 1.3, 5.0, 0.2), "bo")
    block(b, (s * 1.3, 4.0, 0.2), (0.65, 2.6, 0.65), GOLD, gold)
    block(b, (s * 1.3, 5.0, 0.2), (1.2, 0.8, 1.2), BLUE, plume)
    for dx in (-0.6, 0.0, 0.6):
        block(b, (s * 1.3 + dx, 2.75, -0.55 - (0.25 if dx == 0 else 0)), (0.4, 0.4, 1.5), GOLD, gold)
    block(b, (s * 1.3, 2.75, 1.0), (0.4, 0.4, 0.8), GOLD, gold)

# ---------------- than ----------------
p.bone("than", (0, 5.2, 0), "bo")
block("than", (0, 7.4, 0.4), (5.4, 4.6, 6.0), BLUE, plume)
block("than", (0, 7.2, 0.4), (6.2, 3.4, 4.8), BLUE, plume)
block("than", (0, 7.4, 0.4), (4.2, 5.6, 4.8), BLUE, plume)
block("than", (0, 7.7, -2.8), (4.4, 3.8, 1.4), BLUE, plume)
block("than", (0, 7.7, -3.4), (3.0, 2.8, 0.8), TEAL, teal)
block("than", (0, 8.0, 3.8), (3.6, 3.2, 1.6), TEAL, teal)


def necklace(d, t, img):
    for i in range(11):
        x = 2 + i * 3.6
        y = 3 + 7 * S(math.pi * i / 10)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.polygon([(20, 9), (25, 15), (20, 23), (15, 15)], fill=rgba("#ff4c6c" if (t * 2) % 1 < 0.5 else "#e8284c"), outline=rgba(GOLD_L))
    d.line([(18, 14), (20, 11)], fill=(255, 255, 255, 255), width=2)


p.plane("than", (0, 8.6, -3.85), (3.6, 2.2), img_art(40, 25, necklace, True), glow=True)


# canh cup: dong vang van soc
def wing(flip):
    def fn(d, t, img):
        d.polygon([(1, 8), (10, 1), (24, 4), (41, 17), (32, 17), (35, 22), (24, 21), (26, 26), (13, 24), (3, 18)],
                  fill=rgba("#c8862c"), outline=rgba("#5c3418"))
        for i in range(6):
            d.line([(9 + i * 5, 5 + i * 2), (5 + i * 5, 20 + i // 2)], fill=rgba("#6c3c1c"), width=2)
        d.line([(9, 8), (34, 17)], fill=rgba(GOLD_L))
        d.polygon([(1, 8), (10, 1), (19, 3), (16, 12), (6, 16)], fill=rgba(BLUE), outline=rgba(BLUE_D))
        for x, y in ((7, 8), (12, 6), (11, 11)):
            d.ellipse([x - 2, y - 1, x + 2, y + 2], fill=rgba(TEAL_L))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"wing_{n}", (s * 3.3, 9.0, -1.4), "than")
    block(b, (s * 3.3, 7.8, 0.3), (0.6, 2.4, 3.8), "#c8862c", lambda d, t, W, H: d.rectangle([0, 0, W, H], fill="#c8862c"))
    p.plane(b, (s * 3.66, 7.4, 0.9), (7.0, 4.6), img_art(42, 28, wing(s < 0)), facing="x")


def spread(side):
    def fn(d, t, img):
        for i, (ang, ln, col) in enumerate(((62, 44, "#1c48c0"), (44, 47, "#2458d8"), (26, 46, "#14a89c"), (8, 42, "#c8862c"), (-10, 36, "#e0a038"), (-28, 29, "#c8862c"))):
            a = math.radians(ang)
            ux, uy = math.cos(a), -S(a)
            x0, y0 = 3, 30
            tip = (x0 + ux * ln, y0 + uy * ln)
            d.polygon([(x0, y0 - 3), (x0 + ux * ln * 0.6 - uy * 5, y0 + uy * ln * 0.6 + ux * 5), tip,
                       (x0 + ux * ln * 0.6 + uy * 5, y0 + uy * ln * 0.6 - ux * 5), (x0, y0 + 3)], fill=rgba(col), outline=rgba("#14205c"))
            d.line([(x0, y0), (x0 + ux * ln * 0.85, y0 + uy * ln * 0.85)], fill=rgba(GOLD_L))
        for ang, ln, col, w in ((70, 17, "#14a89c", 4), (48, 19, "#54e4c8", 4), (26, 19, "#14a89c", 4), (4, 17, "#54e4c8", 4), (-18, 14, "#14a89c", 3.5),
                                (55, 10, "#2458d8", 3.5), (28, 11, "#4c94ff", 3.5), (2, 10, "#2458d8", 3)):
            a = math.radians(ang)
            ux, uy = math.cos(a), -S(a)
            x0, y0 = 3, 30
            tip = (x0 + ux * ln, y0 + uy * ln)
            d.polygon([(x0, y0), (x0 + ux * ln * 0.6 - uy * w, y0 + uy * ln * 0.6 + ux * w), tip,
                       (x0 + ux * ln * 0.6 + uy * w, y0 + uy * ln * 0.6 - ux * w)], fill=rgba(col), outline=rgba("#14407c"))
            d.line([(x0, y0), (x0 + ux * ln * 0.75, y0 + uy * ln * 0.75)], fill=rgba(GOLD_L))
        if side < 0:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


# world +x = ben trai anh nhin tu truoc
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"float_canh_{n}", (s * 2.8, 8.5, 0.6), "bo")
    p.plane(b, (s * 6.6, 9.6, 0.6), (8.4, 8.0), img_art(50, 48, spread(-s)), glow=True)


# long phu keo sau (thay duoc khi nhin ngang)
def train(flip):
    def fn(d, t, img):
        sw = S(TAU * t)
        for i, (ex, ey) in enumerate(((50, 33), (44, 40), (56, 22), (36, 42))):
            x0, y0 = 2, 6 + i
            mx, my = (x0 + ex) / 2, (y0 + ey) / 2 - 7
            pts = [(x0, y0), (mx, my + sw), (ex, ey + sw * 2)]
            d.line(pts, fill=rgba("#0c5858"), width=8, joint="curve")
            d.line(pts, fill=rgba("#18ac8c"), width=6, joint="curve")
            d.line(pts, fill=rgba("#e8c860"), width=1)
            x, y = ex, ey + sw * 2
            for r, col in ((5.5, "#e8ac30"), (4, "#1cc0c0"), (2.4, "#2448c8"), (1, "#101450")):
                d.ellipse([x - r, y - r, x + r, y + r], fill=rgba(col))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


p.bone("tail", (0, 8.0, 4.0), "than")
for s in (1, -1):
    p.plane("tail", (s * 1.2, 5.6, 9.0), (10.0, 7.6), img_art(64, 48, train(s < 0), True), facing="x")

# ---------------- co + dau ----------------
p.bone("co", (0, 9.2, -2.6), "than")
block("co", (0, 10.2, -2.7), (3.0, 2.2, 2.6), BLUE, plume)
block("co", (0, 11.9, -3.0), (2.4, 2.0, 2.2), BLUE, plume)
block("co", (0, 13.4, -2.9), (2.2, 1.8, 2.0), BLUE, plume)
block("co", (0, 10.9, -3.0), (3.2, 0.5, 2.8), GOLD, gold)

p.bone("head", (0, 14.0, -3.0), "co")
block("head", (0, 15.5, -3.0), (3.7, 2.7, 3.0), BLUE, headfn)
block("head", (0, 15.4, -3.0), (4.2, 1.8, 2.4), BLUE, headfn)
block("head", (0, 15.5, -2.9), (2.8, 3.5, 2.6), BLUE, headfn)
FZ = -4.52


def stripe(up):
    def fn(d, t, img):
        if up:
            d.pieslice([0, 0, 18, 12], 180, 360, fill=(250, 252, 255, 255))
            d.pieslice([2, 3, 16, 13], 180, 360, fill=(0, 0, 0, 0))
        else:
            d.ellipse([3, 0, 15, 5], fill=(250, 252, 255, 255))
    return fn


for s in (1, -1):
    p.plane("head", (s * 1.05, 16.45, FZ - 0.02), (1.8, 0.7), img_art(19, 7, stripe(True)))
    p.plane("head", (s * 1.05, 14.95, FZ - 0.02), (1.8, 0.55), img_art(19, 6, stripe(False)))
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.05, 15.75, FZ - 0.05), "head")
    p.plane(f"eye_{n}", (s * 1.05, 15.75, FZ - 0.08), (1.35, 1.55), eye("#146c84", "#50f0d0", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.05, 15.75, FZ - 0.1), "head")
    p.plane(f"lid_{n}", (s * 1.05, 15.75, FZ - 0.13), (1.45, 1.65), lid(INK))
    p.plane("head", (s * 1.7, 14.6, FZ - 0.06), (0.7, 0.45), img_art(7, 5, lambda d, t, img: d.ellipse([0, 0, 6, 4], fill=(255, 130, 168, 220))))
block("head", (0, 14.7, -4.9), (1.1, 0.75, 1.0), GOLD, gold)
block("head", (0, 14.62, -5.75), (0.7, 0.55, 0.9), GOLD, gold)
block("head", (0, 14.45, -6.35), (0.4, 0.4, 0.55), GOLD_D, gold)
p.bone("mo", (0, 14.2, -4.6), "head")
block("mo", (0, 14.15, -4.95), (0.8, 0.35, 0.9), "#d89424", lambda d, t, W, H: d.rectangle([0, 0, W, H], fill="#d89424"))


def forehead(d, t, img):
    d.polygon([(7, 0), (11, 5), (7, 12), (3, 5)], fill=rgba("#ff4c6c"), outline=rgba(GOLD_L))
    d.line([(6, 4), (7, 2)], fill=(255, 255, 255, 255))


p.plane("head", (0, 16.95, FZ - 0.05), (0.85, 1.1), img_art(15, 13, forehead), glow=True)


def crest(d, t, img):
    sw = 1.2 * S(TAU * t)
    for i, (x, y) in enumerate(((4, 13), (11, 6), (20, 3), (29, 6), (36, 13))):
        xx = x + sw * (1 if i % 2 else -1)
        d.line([(20, 27), ((20 + xx) / 2 + (xx - 20) * 0.1, (27 + y) / 2), (xx, y)], fill=rgba(GOLD), width=1)
        d.polygon([(xx, y - 4), (xx + 4, y), (xx, y + 4), (xx - 4, y)], fill=rgba("#18ac8c"), outline=rgba(GOLD_L))
        d.ellipse([xx - 2, y - 2, xx + 2, y + 2], fill=rgba("#2448c8"))
        d.point((xx - 1, y - 1), fill=(255, 255, 255, 255))


p.bone("mao", (0, 17.2, -2.8), "head")
p.plane("mao", (0, 18.9, -2.8), (5.6, 3.9), img_art(40, 28, crest, True), glow=True)

# ---------------- bao ngoc bay quanh ----------------
GEMS = (("#ff5c84", "#ffd0dc"), ("#58e8ff", "#e4fcff"), ("#ffd24c", "#fff4c0"))
for i, (col, lite) in enumerate(GEMS):
    g = p.bone(f"float_ngoc{i}", (0, 8.0, 0), "root")
    fn = lambda d, t, W, H, col=col, lite=lite: (d.rectangle([0, 0, W, H], fill=col), d.line([(0, 0), (W, 0)], fill=lite), d.point((1, 1), fill=lite))
    block(g, (0, 8.0, 0), (0.9, 1.7, 0.9), col, fn, glow=True)
    block(g, (0, 8.0, 0), (1.5, 0.8, 0.8), col, fn, glow=True)
    block(g, (0, 8.0, 0), (0.8, 0.8, 1.5), col, fn, glow=True)
    p.plane(g, (0, 8.0, -0.8), (2.8, 2.8), twinkle(lite), glow=True)


# ---------------- long roi, tung, tim, zz, not nhac ----------------
def eyefeather(d, x, y, ang, sc=1.0):
    ux, uy = math.cos(ang), S(ang)
    d.line([(x - ux * 7 * sc, y - uy * 7 * sc), (x, y)], fill=rgba("#18ac8c"), width=3)
    d.line([(x - ux * 7 * sc, y - uy * 7 * sc), (x, y)], fill=rgba("#e8c860"), width=1)
    for r, col in ((4, "#e8ac30"), (2.8, "#1cc0c0"), (1.6, "#2448c8")):
        d.ellipse([x - r * sc, y - r * sc, x + r * sc, y + r * sc], fill=rgba(col))


def falling(d, t, img):
    for i in range(7):
        u = (t + i * 0.143) % 1
        x = 6 + (i * 37 % 84) + 4 * S(TAU * (u * 2 + i / 7))
        y = 4 + u * 86
        if 26 < x < 70 and 16 < y < 80:
            continue
        eyefeather(d, x, y, math.radians(90) + 0.6 * S(TAU * (u * 2 + i / 5)))


p.bone("float_long", (0, 11, -5), "root")
p.plane("float_long", (0, 11, -5.2), (22, 22), img_art(96, 96, falling, True), glow=True)


def burst(d, t, img):
    for i in range(12):
        u = (t * 2 + i * 0.173) % 1
        a = TAU * i / 12
        eyefeather(d, 64 + (38 + 20 * u) * math.cos(a), 64 + (38 + 20 * u) * S(a), a, 1.2 - 0.5 * u)
    for i in range(10):
        u = (t * 3 + i * 0.29) % 1
        a = TAU * (i + 0.5) / 10
        x, y = 64 + (26 + 30 * u) * math.cos(a), 64 + (26 + 30 * u) * S(a)
        d.line([(x - 2, y), (x + 2, y)], fill=(255, 240, 160, 255))
        d.line([(x, y - 2), (x, y + 2)], fill=(255, 240, 160, 255))


p.bone("float_tung", (0, 11, -4), "root")
p.plane("float_tung", (0, 11, -5.6), (30, 30), img_art(128, 128, burst, True), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 120, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 40, 110, 255)), (0, (224, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (-6.0, 17.0, -5), "root")
p.plane("float_tim", (-6.0, 17.0, -5), (4.4, 3.8), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-6.0, 15.0, -5), "root")
p.plane("float_zz", (-6.0, 15.0, -5), (4.8, 4.8), img_art(18, 18, zzz, True), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def window(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "co", "head", "mo", "mao", "quat", "tail", "leg_l", "leg_r", "wing_l", "wing_r")


def orbit(anim, speed, radius, lift):
    for i in range(3):
        def pos(k, i=i):
            a = TAU * (speed * k + i / 3)
            return (radius * math.cos(a), lift + 1.4 * S(a * 2), radius * 0.75 * S(a))
        p.animate(anim, f"float_ngoc{i}", "position", pos)


def wings(anim, on, beat):
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"wing_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"float_canh_{n}", "scale", lambda k: SHOW if on(k) else HIDE)
        p.animate(anim, f"float_canh_{n}", "position", still)
        p.animate(anim, f"float_canh_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * round(S(TAU * beat * k) * 1.4)))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in ("float_long", "float_tung", "float_tim", "float_zz"):
        p.animate(anim, name, "position", still)
    for name in ("float_tung", "float_tim", "float_zz"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "float_long", "scale", lambda k: SHOW)
    orbit(anim, 1, 9.0, 0)
    wings(anim, lambda k: False, 2)
    p.animate(anim, "than", "scale", lambda k: (1, 1 + 0.02 * S(TAU * 2 * k), 1))
    p.animate(anim, "quat", "scale", lambda k: (1 + 0.03 * S(TAU * k), 1 + 0.03 * S(TAU * k + 1.2), 1))


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


# cho: nghieng co ngam nghia, cup quat mot chut roi xoe bung, chop mat
p.animate("idle", "co", "position", lambda k: (-0.6 * window(k, 0.1, 0.3) + 0.6 * window(k, 0.34, 0.54), 0.25 * S(TAU * 2 * k), 0))
fold = lambda k: window(k, 0.58, 0.76)
p.animate("idle", "quat", "scale", lambda k: (1 + 0.03 * S(TAU * k) - 0.45 * fold(k) + 0.1 * window(k, 0.76, 0.88), 1 - 0.1 * fold(k) + 0.06 * window(k, 0.76, 0.88), 1))
blink("idle", lambda k: 0.22 < k < 0.25 or 0.92 < k < 0.95)
p.animate("idle", "mo", "position", lambda k: (0, -0.4 if 0.8 < k < 0.88 and int(k * 24) % 2 == 0 else 0, 0))

# di chuyen: cat canh khoi da, vo canh, chan co, quat thu gon keo theo
p.animate("fly", "bo", "position", lambda k: (0, 3.0 + 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "co", "position", lambda k: (0, -0.3 * S(TAU * 2 * k), -0.6))
p.animate("fly", "quat", "scale", lambda k: (0.68 + 0.03 * S(TAU * 4 * k), 0.82, 1))
for n in ("l", "r"):
    p.animate("fly", f"leg_{n}", "position", lambda k: (0, 1.1, 0.9))
wings("fly", lambda k: True, 4)
orbit("fly", 1.5, 9.5, 2.0)

# vui: cup quat, nhay len xoay mot vong roi bung quat, mua long mat ngoc
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.8)))
p.animate("happy", "bo", "position", lambda k: (0, 3.2 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.25) / 0.45)), 0))
p.animate("happy", "quat", "scale", lambda k: (1 - 0.65 * window(k, 0.05, 0.62) + 0.2 * window(k, 0.66, 0.9), 1 - 0.2 * window(k, 0.05, 0.62) + 0.12 * window(k, 0.66, 0.9), 1))
wings("happy", lambda k: 0.12 < k < 0.88, 3)
blink("happy", lambda k: 0.15 < k < 0.9)
p.animate("happy", "mo", "position", lambda k: (0, -0.45 if 0.2 < k < 0.9 else 0, 0))
p.animate("happy", "float_tung", "scale", pop(0.6, 0.98))
p.animate("happy", "float_tim", "scale", pop(0.25, 0.95))
p.animate("happy", "float_long", "scale", lambda k: HIDE)
orbit("happy", 2, 10.0, 2.0)

# chao: cui co chao, roi ngang dau hot, rung quat
bow = lambda k: window(k, 0.1, 0.4)
p.animate("greet", "co", "position", lambda k: (0, -1.8 * bow(k) + 0.6 * window(k, 0.5, 0.9), -1.2 * bow(k)))
call = lambda k: 0.5 < k < 0.9
p.animate("greet", "mo", "position", lambda k: (0, -0.5 if call(k) and int(k * 16) % 3 != 2 else 0, 0))
p.animate("greet", "quat", "scale", lambda k: (1 - 0.3 * bow(k) + (0.12 + 0.03 * S(TAU * 12 * k)) * window(k, 0.48, 0.92), 1 + (0.08 + 0.03 * S(TAU * 12 * k)) * window(k, 0.48, 0.92), 1))
blink("greet", lambda k: 0.14 < k < 0.4)
wings("greet", lambda k: 0.52 < k < 0.86, 3)
p.animate("greet", "float_tim", "scale", pop(0.52, 0.95))

# ngu: cup quat, rut co, nham mat, bao ngoc troi cham
p.animate("sleep", "quat", "scale", lambda k: (0.42 + 0.02 * S(TAU * k), 0.62 + 0.02 * S(TAU * k), 1))
p.animate("sleep", "co", "position", lambda k: (0, -1.7 + 0.2 * S(TAU * k), 0.6))
p.animate("sleep", "head", "position", lambda k: (-0.5, -0.4, 0))
p.animate("sleep", "bo", "position", lambda k: (0, -0.6 + 0.15 * S(TAU * k), 0))
for n in ("l", "r"):
    p.animate("sleep", f"leg_{n}", "position", lambda k: (0, 0.6 - 0.15 * S(TAU * k), 0))
blink("sleep", lambda k: True)
p.animate("sleep", "float_long", "scale", lambda k: HIDE)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
orbit("sleep", 0.5, 7.5, -2.5)

p.spawn_style, p.despawn_style = "rise", "ascend"
p.save()

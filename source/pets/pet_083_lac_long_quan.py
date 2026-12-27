"""Lac Long Quan (than thoai): Rong chua chibi sung rong, giap vay luc bao vien dong, hoa van Dong Son,
toc den bui cao, kiem dong ngan va ngoc rong; rong vang luon quanh minh, dung tren mom da giua may vang."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, mandala, twinkle, flame
import fx

p = Pet(83, "lac_long_quan", "Lac Long Quan", "[than thoai] nhan vat",
        "Rong chua Lac Viet: sung rong, giap vay luc bao hoa van Dong Son, kiem dong, ngoc rong, rong vang luon quanh tren mom da may vang")

SKIN, SKIN_D = "#f4cca4", "#dca880"
HAIR, HAIR_L, HAIR_D = "#2a1c1c", "#6c4a34", "#140c10"
JADE, JADE_L, JADE_D = "#17855c", "#5ce0a4", "#0b4c3c"
BRZ, BRZ_L, BRZ_D = "#b47830", "#ecbc68", "#6c4018"
GOLD, GOLD_L, GOLD_D = "#f8c838", "#fff2a0", "#c07818"
INK = "#1c100c"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


# ---------------- chat lieu ve tay ----------------
def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, H - 1), (W, H - 1)], fill=SKIN_D)


def hair(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=HAIR)
    for x in range(1, W, 3):
        d.line([(x, 0), (x + (x % 2), H)], fill=(HAIR_D, "#46302a", HAIR_D)[x % 3])
    for x in range(2, W - 1, 3):
        d.line([(x, 1), (x, 2 + x % 2)], fill=HAIR_L)


def armor(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=JADE_D)
    for j, y in enumerate(range(0, H + 3, 3)):
        for x in range((j % 2) * 2, W + 3, 4):
            d.pieslice([x - 2, y - 2, x + 2, y + 2], 0, 180, fill=JADE, outline=BRZ_L if j % 3 == 1 else JADE_L)


def bronze(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BRZ)
    d.line([(0, 0), (W, 0)], fill=BRZ_L)
    if min(W, H) >= 3:
        d.line([(0, H - 1), (W, H - 1)], fill=BRZ_D)
        x = int((t * 2 % 1) * (W + H + 12)) - H - 6
        d.line([(x, H), (x + H, 0)], fill="#ffe8a8", width=1)
    if H >= 8 and W >= 6:
        for x in range(1, W, 4):
            d.line([(x, H // 2 + 1), (x + 2, H // 2 - 1), (x + 4, H // 2 + 1)], fill=BRZ_D)


bronze.animated = True


def dongson(d, t, W, H):
    """Dai hoa van Dong Son: rang cua + vong tron cham giua."""
    d.rectangle([0, 0, W, H], fill=BRZ)
    d.line([(0, 0), (W, 0)], fill=BRZ_L)
    d.line([(0, H - 1), (W, H - 1)], fill=BRZ_D)
    for x in range(0, W + 3, 3):
        d.polygon([(x, 1), (x + 1.5, 3), (x + 3, 1)], fill=BRZ_D)
    if H >= 8:
        for x in range(3, W, 7):
            y = H // 2 + 1
            d.ellipse([x - 2, y - 2, x + 2, y + 2], outline=BRZ_L)
            d.point((x, y), fill="#48d0a0")


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    if min(W, H) >= 3:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        d.line([(1, H - 2), (W // 2, 1)], fill=GOLD_L)


def scale(d, t, W, H):  # vay rong vang, bung kem
    d.rectangle([0, 0, W, H], fill=GOLD)
    for j, y in enumerate(range(1, H + 3, 3)):
        for x in range((j % 2) * 2, W + 3, 4):
            d.arc([x - 2, y - 2, x + 2, y + 1], 0, 180, fill=GOLD_D)
    d.line([(0, H - 1), (W, H - 1)], fill="#fff0b8")


def belly(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#fff0b8")
    for y in range(1, H, 2):
        d.line([(0, y), (W, y)], fill="#e8b058")


def jade(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#2cb87c")
    d.line([(0, 0), (W, 0)], fill="#b8ffd8")
    d.line([(0, H - 1), (W, H - 1)], fill=JADE_D)


def rock(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#4c6460")
    for i in range(max(2, W * H // 14)):
        x, y = (i * 37 + W) % W, (i * 23 + i // 3) % H
        d.line([(x, y), (x + 1 + i % 2, y)], fill=("#6c847c", "#364a4a", "#5c7670")[i % 3])
    for x in range(3, W, 9):
        d.line([(x, 1), (x - 1, H // 2), (x + 1, H - 1)], fill="#2c3c40")
    d.line([(0, 0), (W, 0)], fill="#90a89c")


def moss(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#3c8c58")
    for i in range(max(3, W * H // 10)):
        x, y = (i * 29 + 3) % W, (i * 17 + i // 4) % H
        d.point((x, y), fill=("#64b870", "#2c6c48", "#a8d878")[i % 3])
    d.rectangle([0, 0, W - 1, H - 1], outline="#2c6c48")


CACHE = {}


def tile(w, h, fn):
    key = (fn, w, h)
    if key not in CACHE:
        CACHE[key] = draw(w, h, fn, getattr(fn, "animated", False))
    return CACHE[key]


def block(bone, c, sz, color, fn, up=None, down=None, mat="soft", glow=False, **faces):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": tile(*px(w, h), fn), "south": tile(*px(w, h), fn), "east": tile(*px(dp, h), fn),
           "west": tile(*px(dp, h), fn), "up": tile(*px(w, dp), up or fn), "down": tile(*px(w, dp), down or fn)}
    for f, f_fn in faces.items():
        art[f] = tile(*px(*((w, h) if f in ("north", "south") else (dp, h))), f_fn)
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def star(d, c, r0, r1, n, fill, a0=0.0):
    pts = []
    for i in range(n * 2):
        a, r = a0 + math.pi * i / n, r1 if i % 2 == 0 else r0
        pts.append((c[0] + r * math.cos(a), c[1] + r * S(a)))
    d.polygon(pts, fill=fill)


def drumdisc(d, t, img):
    """Mat trong dong thu nho: mat troi nhieu canh + vanh cham."""
    W = img.width
    c = (W - 1) / 2
    R = c - 0.5
    d.ellipse([0, 0, W - 1, W - 1], fill=rgba(BRZ), outline=rgba(BRZ_D))
    d.ellipse([2, 2, W - 3, W - 3], outline=rgba(BRZ_L))
    for i in range(12):
        a = TAU * i / 12 + TAU * t / 12
        d.point((c + R * 0.72 * math.cos(a), c + R * 0.72 * S(a)), fill=rgba(BRZ_D))
    star(d, (c, c), R * 0.22, R * 0.62, 10, rgba(GOLD_L), TAU * t / 10)
    d.ellipse([c - 2, c - 2, c + 2, c + 2], fill=rgba(JADE_L), outline=rgba(JADE_D))


# ---------------- tran duoi dat, mom da, may vang ----------------
p.plane("root", (0, 0.12, 0), (17, 17), mandala(96, (248, 204, 80), (72, 216, 156), 12, 0), facing="y", glow=True)

p.bone("bo", (0, 0.6, 0), "root")
block("bo", (0, 0.95, 0), (8.6, 1.5, 4.8), "#4c6460", rock)
block("bo", (0, 0.93, 0), (5.8, 1.46, 7.0), "#4c6460", rock)
block("bo", (0, 2.05, 0), (6.8, 0.8, 4.0), BRZ, dongson, up=moss)
block("bo", (0, 2.03, 0), (4.6, 0.76, 5.6), BRZ, dongson, up=moss)
block("bo", (0, 2.68, 0), (5.6, 0.56, 3.8), "#4c6460", rock, up=moss)
# mom da nhon phia sau va hai ben
for x, z, w, h in ((-3.6, 2.2, 1.7, 3.0), (3.5, 2.5, 1.5, 2.3), (0.3, 3.45, 2.0, 1.8)):
    block("bo", (x, 0.2 + h / 2, z), (w, h, w * 0.9), "#4c6460", rock)
    if h > 1.5:
        block("bo", (x, 0.2 + h + 0.3, z), (w * 0.55, 0.6, w * 0.5), "#4c6460", rock, up=moss)
p.plane("bo", (0, 1.45, -3.54), (2.4, 2.4), img_art(19, 19, drumdisc, True), glow=True)


def goldcloud(flip, ph):
    """May lanh dang dai: ba tang vun tron lech nhau, duoi gio vuot nhon va hat vang."""
    def fn(d, t, img):
        sw = round(2 * S(TAU * (t + ph)))
        line = rgba("#d8a040")
        puffs = ((13, 13, 4), (21, 11, 5.5), (29, 13, 4.5), (7, 15, 2.5), (37, 15, 2.5))
        for grow, col in ((1.2, line), (0, rgba("#fff0c4"))):
            for x, y, r in puffs:
                d.ellipse([x - r - grow + sw, y - r - grow, x + r + grow + sw, y + r + grow], fill=col)
            d.rectangle([7 - grow + sw, 13, 39 + grow + sw, 17 + grow], fill=col)
        # moc cuon mot vong o cum giua, day may vang va duoi gio dai
        d.line([(16 + sw, 14), (17 + sw, 10), (21 + sw, 8), (25 + sw, 10), (25 + sw, 13), (22 + sw, 14), (20 + sw, 12), (21 + sw, 11)], fill=line)
        d.arc([29 + sw, 11, 35 + sw, 16], 180, 340, fill=line)
        d.polygon([(8 + sw, 16), (39 + sw, 16), (47, 18), (33 + sw, 19), (42, 21), (18 + sw, 20), (0, 21), (9 + sw, 18)], fill=rgba("#f8cc68"))
        d.line([(10 + sw, 16), (36 + sw, 16)], fill=rgba("#fffbe4"))
        d.line([(0, 21), (18 + sw, 20), (42, 21)], fill=line)
        d.line([(39 + sw, 16), (47, 18)], fill=line)
        for x, y in ((2, 12), (44, 9)):
            d.point((x, y + sw // 2), fill=rgba("#fff6c0"))
            d.line([(x - 1, y + sw // 2), (x + 1, y + sw // 2)], fill=rgba("#ffe080"))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for i, (c, sz, flip, ry) in enumerate((
        ((4.6, 1.15, -4.1), (6.4, 2.6), True, -22.5), ((-4.9, 0.95, -3.8), (5.8, 2.4), False, 22.5),
        ((5.2, 1.8, 2.9), (6.4, 2.8), False, 45), ((-5.2, 1.5, 2.7), (6.0, 2.7), True, -45),
        ((0.3, 1.7, 4.9), (8.0, 3.2), False, 0))):
    b = p.bone(f"float_may{i}", c, "root")
    p.plane(b, c, sz, img_art(48, 23, goldcloud(flip, i * 0.21), True), rot=(0, ry, 0), glow=True)


# ---------------- chan ----------------
def boot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=JADE_D)
    d.rectangle([0, 0, W, 1], fill=BRZ_L)
    if H >= 6:
        for x in range(0, W, 3):
            d.line([(x, H // 2), (x + 1, H // 2 - 2), (x + 2, H // 2)], fill=BRZ_L)
    d.line([(0, H - 1), (W, H - 1)], fill=BRZ)


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 1.15, 6.0, 0), "bo")
    block(b, (s * 1.2, 3.95, 0), (1.75, 2.0, 1.9), JADE_D, boot)
    block(b, (s * 1.2, 3.28, -0.75), (1.55, 0.65, 1.2), BRZ, bronze)
    block(b, (s * 1.2, 5.0, 0), (1.95, 0.4, 2.1), BRZ, bronze)
    block(b, (s * 1.15, 5.6, 0), (1.45, 0.9, 1.45), SKIN, skin)

# ---------------- than giap ----------------
p.bone("than", (0, 6.0, 0), "bo")
block("than", (0, 6.5, 0), (3.9, 1.3, 2.4), JADE, armor)
block("than", (0, 8.6, 0), (3.7, 3.2, 2.3), JADE, armor)
block("than", (0, 9.6, 0), (4.5, 1.2, 2.55), JADE, armor)
block("than", (0, 7.1, 0), (4.25, 0.75, 2.8), BRZ, dongson)
block("than", (0, 10.3, 0), (3.2, 0.4, 2.75), BRZ, bronze)
block("than", (0, 10.65, 0), (1.5, 0.6, 1.4), SKIN, skin)


def chest(d, t, img):
    d.polygon([(1, 0), (16, 12), (32, 0), (27, 0), (16, 7), (6, 0)], fill=rgba(BRZ), outline=rgba(BRZ_D))
    for x in (6, 11, 22, 27):
        y = 13 - abs(x - 16) * 0.8
        d.ellipse([x - 1, y, x + 1, y + 2], fill=rgba(GOLD_L))
    k = 1 if (t * 2) % 1 < 0.5 else 0
    d.ellipse([9, 9, 23, 23], fill=rgba(BRZ), outline=rgba(BRZ_D))
    star(d, (16, 16), 3, 7 + k, 10, rgba(GOLD_L), TAU * t / 10)
    d.ellipse([13, 13, 19, 19], fill=rgba(JADE_L), outline=rgba(JADE_D))
    d.point((15, 15), fill=(255, 255, 255, 255))


p.plane("than", (0, 8.9, -1.31), (3.5, 2.65), img_art(33, 25, chest, True), glow=True)


def apron(d, t, img):
    """Khố Lac Viet: vat truoc dai co hoa van."""
    W, H = img.size
    sw = 1.3 * S(TAU * t)
    d.polygon([(2, 0), (W - 3, 0), (W - 4 + sw, H - 6), (W / 2 + sw, H - 1), (3 + sw, H - 6)], fill=rgba("#f4e4bc"), outline=rgba(BRZ_D))
    for y in (3, H - 11):
        x0 = sw * y / H
        d.rectangle([3 + x0, y, W - 4 + x0, y + 3], fill=rgba(JADE), outline=rgba(BRZ))
    cx = W / 2 + sw * 0.5
    d.ellipse([cx - 4, 8, cx + 4, 16], outline=rgba(BRZ_D))
    star(d, (cx, 12), 1, 3, 8, rgba(BRZ))
    d.line([(cx - 4, H - 6), (cx + sw, H - 3), (cx + 4, H - 6)], fill=rgba(JADE), width=2)


p.plane("than", (0, 5.35, -1.47), (2.4, 3.1), img_art(18, 26, apron, True))


def tasset(n, ph):
    def fn(d, t, img):
        W, H = img.size
        sw = 1.2 * S(TAU * (t + ph))
        for i in range(n):
            x0, x1 = i * W / n, (i + 1) * W / n
            mid = (x0 + x1) / 2 + sw
            d.polygon([(x0, 0), (x1, 0), (x1 - 1 + sw, H - 6), (mid, H - 1), (x0 + 1 + sw, H - 6)], fill=rgba((JADE_D, JADE)[i % 2]), outline=rgba(BRZ_L))
            d.arc([mid - 3, H - 14, mid + 3, H - 8], 0, 180, fill=rgba(JADE_L))
            d.ellipse([mid - 1, H - 6, mid + 1, H - 4], fill=rgba(GOLD_L))
        d.rectangle([0, 0, W, 2], fill=rgba(BRZ))
        d.line([(0, 0), (W, 0)], fill=rgba(BRZ_L))
    return fn


for s in (1, -1):
    p.plane("than", (s * 1.75, 5.65, -1.4), (1.35, 2.5), img_art(10, 20, tasset(1, 0.3 * s), True))
    p.plane("than", (s * 2.2, 5.55, 0), (2.8, 2.7), img_art(22, 22, tasset(2, 0.2 * s), True), facing="x")
p.plane("than", (0, 5.55, 1.4), (4.4, 2.7), img_art(34, 22, tasset(3, 0.5), True))


def cape(d, t, img):
    W, H = img.size
    pts_l, pts_r = [], []
    for i in range(9):
        u = i / 8
        sw = 3 * S(TAU * (t - u)) * u
        half = 14 + 13 * u
        pts_l.append((W / 2 - half + sw, u * (H - 9)))
        pts_r.append((W / 2 + half + sw, u * (H - 9)))
    hem = [(W / 2 + 27 - i * 6.75, H - 9 + (8 if i % 2 else 0) + 1.5 * S(TAU * (t + i / 8))) for i in range(9)]
    edge = pts_l + hem[::-1] + pts_r[::-1]
    d.polygon(edge, fill=rgba(JADE_D), outline=rgba(GOLD))
    d.line(pts_l + hem[::-1] + pts_r[::-1], fill=rgba(GOLD), width=2)
    sw = 2 * S(TAU * (t - 0.6))
    cx, cy = W / 2 + sw, 30
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], outline=rgba(BRZ_L), width=2)
    for i in range(16):
        a = TAU * i / 16
        d.point((cx + 12 * math.cos(a), cy + 12 * S(a)), fill=rgba(GOLD_L))
    star(d, (cx, cy), 3, 10, 14, rgba(GOLD))
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=rgba(JADE_L), outline=rgba(BRZ_D))
    for x in range(8, W - 8, 8):
        d.line([(x, H - 14), (x + 4, H - 18), (x + 8, H - 14)], fill=rgba(BRZ_L))


p.bone("ao", (0, 10.0, 1.4), "than")
p.plane("ao", (0, 6.65, 1.75), (8.4, 7.3), img_art(60, 52, cape, True))

# vai giap dau rong: tang dong, tang vay, gai
for s in (1, -1):
    block("than", (s * 2.8, 9.95, 0), (1.9, 0.9, 2.7), BRZ, dongson)
    block("than", (s * 2.9, 10.6, 0), (1.55, 0.55, 2.2), JADE, armor)
    block("than", (s * 3.45, 11.05, 0), (0.7, 0.55, 1.0), GOLD, gold)

# ---------------- tay + kiem dong ----------------
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"arm_{n}", (s * 2.6, 9.6, 0), "than")
    block(b, (s * 2.9, 8.4, 0), (1.15, 2.4, 1.3), JADE, armor)
    ox = 0.0 if s > 0 else 1.0
    block(b, (s * (2.95 + ox * 0.35), 7.0, -0.15 - ox * 0.2), (1.4, 1.1, 1.5), BRZ, dongson)
    block(b, (s * (3.0 + ox * 0.7), 6.05, -0.3 - ox * 0.4), (1.15, 0.95, 1.15), SKIN, skin)

KX, KZ = -4.1, -1.15
block("arm_r", (KX, 4.95, KZ), (0.9, 0.55, 0.7), GOLD, gold)
block("arm_r", (KX, 6.0, KZ), (0.5, 1.9, 0.5), BRZ_D, lambda d, t, W, H: (
    d.rectangle([0, 0, W, H], fill=BRZ_D), [d.line([(0, y), (W, y - 1)], fill=BRZ_L) for y in range(2, H, 3)]))
block("arm_r", (KX, 7.15, KZ), (2.1, 0.5, 0.8), BRZ, dongson)
for s in (1, -1):
    block("arm_r", (KX + s * 1.0, 7.55, KZ), (0.4, 0.45, 0.6), GOLD, gold)


def blade(d, t, img):
    W, H = img.size
    d.polygon([(4, H - 1), (4, H - 9), (5, 28), (3, 12), (8, 0), (13, 12), (11, 28), (12, H - 9), (12, H - 1)], fill=rgba("#c88c40"), outline=rgba("#4c2c10"))
    d.polygon([(8, 2), (8, H - 2), (5, H - 2), (5, H - 9), (6, 28), (4, 12)], fill=rgba("#ecc070"))
    d.line([(8, 3), (8, H - 2)], fill=rgba("#6c4018"), width=1)
    for y in (H - 7, H - 13, H - 19):
        d.ellipse([6, y - 2, 10, y + 2], outline=rgba(BRZ_D))
        d.point((8, y), fill=rgba(JADE_L))
    y = int((t * 2 % 1) * (H + 14)) - 7
    if 8 < y < H - 8:
        d.line([(4, y + 3), (12, y - 2)], fill=(255, 255, 232, 255), width=2)


p.plane("arm_r", (KX, 10.3, KZ), (1.7, 5.9), img_art(17, 52, blade, True), glow=True)
p.plane("arm_r", (KX, 10.3, KZ), (0.7, 5.9), img_art(6, 52, lambda d, t, img: d.polygon(
    [(1, 51), (0, 30), (2, 1), (3, 1), (5, 30), (4, 51)], fill=rgba("#c08838"), outline=rgba(BRZ_D))), facing="x")

# ---------------- dau ----------------
p.bone("head", (0, 10.8, 0), "than")
FZ = -2.42
block("head", (0, 13.3, 0), (5.6, 4.8, 4.8), SKIN, skin)
block("head", (0, 15.75, 0.15), (6.1, 1.3, 5.3), HAIR, hair)
block("head", (0, 16.55, 0.3), (5.0, 0.6, 4.2), HAIR, hair)
block("head", (0, 13.35, 2.5), (6.1, 5.3, 1.0), HAIR, hair)
for s in (1, -1):
    block("head", (s * 2.98, 13.6, 0.85), (0.6, 4.4, 3.6), HAIR, hair)
# bui toc cao + vong dong + tram
block("head", (0, 17.45, 0.6), (2.5, 1.4, 2.5), HAIR, hair)
block("head", (0, 17.45, 0.6), (3.0, 1.0, 1.9), HAIR, hair)
block("head", (0, 18.45, 0.6), (1.9, 0.7, 1.9), HAIR, hair)
block("head", (0, 16.98, 0.6), (3.15, 0.45, 2.7), BRZ, bronze)
block("head", (0, 17.8, 0.6), (4.4, 0.3, 0.3), GOLD, gold)
for s in (1, -1):
    block("head", (s * 2.25, 17.8, 0.6), (0.55, 0.55, 0.55), "#2cb87c", jade)
# duoi toc dai tha sau lung
for y, z, w, h in ((11.6, 3.05, 4.2, 1.8), (10.1, 3.5, 3.2, 1.6), (8.75, 3.85, 2.3, 1.4), (7.65, 4.15, 1.4, 1.1)):
    block("head", (0, y, z), (w, h, 1.1), HAIR, hair)
for y, z, w in ((10.55, 3.5, 3.45), (8.4, 3.85, 2.55)):
    block("head", (0, y, z), (w, 0.45, 1.3), BRZ, bronze)


def backhair(d, t, img):
    W, H = img.size
    for i, x0 in enumerate(range(7, W - 6, 7)):
        sw = 3 * S(TAU * (t + i / 8))
        out = (x0 - W / 2) * 0.4
        ln = H - 6 - (i % 3) * 7
        pts = [(x0 - 4, 2), (x0 + 5, 2), (x0 + out * 0.5 + sw * 0.5 + 4, ln * 0.6), (x0 + out + sw, ln), (x0 + out * 0.5 + sw * 0.5 - 3, ln * 0.55)]
        d.polygon(pts, fill=rgba((HAIR, "#3a2824", HAIR)[i % 3]), outline=rgba(HAIR_D))
        d.line([(x0, 4), (x0 + out * 0.5 + sw * 0.5, ln * 0.6), (x0 + out * 0.9 + sw * 0.9, ln - 5)], fill=rgba(HAIR_L))


p.plane("head", (0, 10.7, 3.12), (8.0, 9.0), img_art(56, 62, backhair, True))
p.plane("head", (0, 13.7, 3.24), (3.6, 3.6), img_art(29, 29, drumdisc, True), glow=True)


def sidefin(flip):
    """Tai rong + day cai toc nhin tu ben."""
    def fn(d, t, img):
        sw = S(TAU * t * 2)
        d.line([(0, 3), (31, 5)], fill=rgba(BRZ), width=3)
        d.line([(0, 2), (31, 4)], fill=rgba(BRZ_L))
        d.polygon([(8, 12), (30 + sw, 6), (24, 14), (31 + sw, 19), (21, 19), (26 + sw, 28), (12, 22)], fill=rgba("#2cb87c"), outline=rgba(JADE_D))
        for q in ((28, 8), (28, 19), (23, 25)):
            d.line([(11, 16), (q[0] + sw, q[1])], fill=rgba("#b8ffd8"))
        d.ellipse([4, 10, 16, 22], fill=rgba(BRZ), outline=rgba(BRZ_D))
        star(d, (10, 16), 2, 5, 8, rgba(GOLD_L))
        d.ellipse([8, 14, 12, 18], fill=rgba(JADE_L))
        for y in (24, 27, 30):
            d.ellipse([9, y - 1, 11, y + 1], fill=rgba(GOLD if y < 30 else JADE_L))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, face in ((1, "x"), (-1, "x")):
    # mat east (+x) nhin tu ben: mep trai anh la phia sau (+z)
    p.plane("head", (s * 3.34, 13.2, 0.5), (3.8, 3.8), img_art(32, 32, sidefin(s > 0), True), facing=face)
    p.plane("head", (s * 2.83, 13.0, -1.55), (1.3, 3.8), img_art(10, 30, lambda d, t, img: d.polygon(
        [(0, 0), (9, 0), (8, 14), (6, 27), (3, 18), (1, 9)], fill=rgba(HAIR), outline=rgba(HAIR_D))), facing="x")

# vanh tran dong co ngoc
block("head", (0, 15.55, FZ - 0.12), (6.0, 0.6, 0.45), BRZ, dongson)
for s in (1, -1):
    block("head", (s * 3.15, 15.55, -0.2), (0.4, 0.6, 4.4), BRZ, dongson)


def diadem(d, t, img):
    d.polygon([(0, 11), (5, 7), (8, 9), (12, 0), (16, 9), (19, 7), (24, 11), (16, 13), (12, 16), (8, 13)], fill=rgba(GOLD), outline=rgba(BRZ_D))
    k = 1 if (t * 2) % 1 < 0.5 else 0
    d.ellipse([9 - k, 7 - k, 15 + k, 13 + k], fill=rgba("#3ce098"), outline=rgba(JADE_D))
    d.point((11, 9), fill=(255, 255, 255, 255))


p.plane("head", (0, 15.95, FZ - 0.38), (2.5, 1.7), img_art(25, 17, diadem, True), glow=True)

# sung rong: than sung vuon len, choe ra ngoai, hai nhanh
for s in (1, -1):
    block("head", (s * 2.05, 17.0, -1.0), (1.0, 1.0, 1.0), BRZ, bronze)
    block("head", (s * 2.55, 17.95, -0.85), (0.8, 1.1, 0.8), GOLD_D, gold)
    block("head", (s * 3.25, 18.85, -0.65), (0.75, 1.0, 0.65), GOLD, gold)
    block("head", (s * 3.55, 19.8, -0.5), (0.5, 1.1, 0.5), GOLD_L, gold)
    block("head", (s * 4.0, 18.75, -0.65), (0.9, 0.45, 0.45), GOLD_L, gold)


def bangs(d, t, img):
    sw = S(TAU * t)
    d.polygon([(0, 0), (45, 0), (45, 13), (41, 8), (38, 11), (33, 4), (29, 7), (24, 2), (17, 8), (14, 5), (9, 9), (6, 6), (0, 14)], fill=rgba(HAIR), outline=rgba(HAIR_D))
    for x in (6, 14, 31, 39):
        d.line([(x, 1), (x + sw, 6)], fill=rgba(HAIR_L), width=1)


p.plane("head", (0, 14.65, FZ - 0.08), (5.9, 2.1), img_art(46, 16, bangs, True))


def lock(flip):
    def fn(d, t, img):
        sw = 1.5 * S(TAU * t)
        d.polygon([(2, 0), (10, 0), (9 + sw * 0.5, 17), (6 + sw, 29), (4 + sw * 0.7, 20), (3, 10)], fill=rgba(HAIR), outline=rgba(HAIR_D))
        d.line([(5, 2), (6 + sw * 0.5, 22)], fill=rgba(HAIR_L), width=1)
        d.rectangle([3, 15, 9, 18], fill=rgba(BRZ_L), outline=rgba(BRZ_D))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s in (1, -1):
    p.plane("head", (s * 3.0, 12.9, FZ - 0.04), (1.35, 3.8), img_art(12, 32, lock(s > 0), True))


def dragonear(flip):
    def fn(d, t, img):
        sw = S(TAU * t * 2)
        d.polygon([(2, 12), (18 + sw, 1), (14, 9), (17 + sw, 14), (10, 15), (4, 19)], fill=rgba("#2cb87c"), outline=rgba(JADE_D))
        d.line([(3, 15), (17 + sw, 2)], fill=rgba(GOLD_L))
        d.line([(3, 16), (15 + sw, 13)], fill=rgba("#b8ffd8"))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s in (1, -1):
    p.plane("head", (s * 4.05, 12.9, -0.4), (2.2, 2.2), img_art(20, 21, dragonear(s > 0), True))

# mat, long may ram, khuyen tai
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.3, 12.7, FZ - 0.03), "head")
    p.plane(f"eye_{n}", (s * 1.3, 12.7, FZ - 0.06), (1.5, 1.65), eye("#18885c", "#e0f060", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.3, 12.7, FZ - 0.08), "head")
    p.plane(f"lid_{n}", (s * 1.3, 12.7, FZ - 0.1), (1.6, 1.75), lid(INK))
    p.plane("head", (s * 1.4, 13.82, FZ - 0.11), (1.6, 0.55), img_art(13, 4, lambda d, t, img, s=s: d.polygon(
        [(0, 0), (12, 2), (12, 3), (8, 3), (0, 2)] if s > 0 else [(12, 0), (0, 2), (0, 3), (4, 3), (12, 2)], fill=rgba(INK))))
    block("head", (s * 3.0, 11.35, -0.9), (0.45, 0.7, 0.7), GOLD, gold)


def cheek(d, t, img):
    d.ellipse([0, 1, 7, 4], fill=(240, 132, 108, 170))


for s in (1, -1):
    p.plane("head", (s * 2.1, 11.7, FZ - 0.05), (0.9, 0.6), img_art(8, 5, cheek))
p.bone("mieng", (0, 11.4, FZ - 0.05), "head")
p.plane("mieng", (0, 11.4, FZ - 0.07), (1.1, 0.5), img_art(9, 4, lambda d, t, img: d.line([(1, 1), (3, 2), (5, 2), (7, 0)], fill=rgba("#8c3c30"))))
p.bone("float_mieng", (0, 11.35, FZ - 0.06), "head")
p.plane("float_mieng", (0, 11.3, FZ - 0.11), (1.2, 0.85), img_art(10, 7, lambda d, t, img: (
    d.chord([0, -4, 9, 6], 0, 180, fill=rgba("#742c28"), outline=rgba("#8c3c30")), d.line([(2, 1), (7, 1)], fill=(255, 255, 255, 255)),
    d.ellipse([3, 3, 6, 5], fill=rgba("#f08878")))))

# ---------------- ngoc rong tren tay trai ----------------
NGOC = (4.55, 8.3, -1.7)
p.bone("float_ngoc", NGOC, "than")


def orb(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffd850")
    d.line([(0, 0), (W, 0)], fill="#fffbe0")
    d.line([(0, H - 1), (W, H - 1)], fill="#f09828")
    d.rectangle([1, 1, 2, 2], fill="#ffffff")


block("float_ngoc", NGOC, (1.4, 1.4, 1.4), GOLD, orb, glow=True)
block("float_ngoc", NGOC, (1.85, 0.85, 0.85), GOLD, orb, glow=True)
block("float_ngoc", NGOC, (0.85, 1.85, 0.85), GOLD, orb, glow=True)


def aura(d, t, img):
    c = 15.5
    for i in range(3):
        a0 = 360 * t + i * 120
        d.arc([2, 2, 29, 29], a0, a0 + 65, fill=rgba(GOLD_L), width=2)
        d.arc([5, 5, 26, 26], -a0, -a0 + 45, fill=rgba("#8cf4c0"), width=1)


p.plane("float_ngoc", (NGOC[0], NGOC[1], NGOC[2] - 1.0), (3.2, 3.2), img_art(32, 32, aura, True), glow=True)

# ---------------- rong vang luon quanh ----------------
# Toan bo rong nam trong spin_rong (chi khoi thang), dau o -X nhin ve truoc, than vong ra sau.
R, N, STEP = 6.8, 19, math.radians(10.8)
p.bone("spin_rong", (0, 7, 0), "root")


def dpos(i):
    a = math.pi - (i + 0.9) * STEP
    u = i / (N - 1)
    return (R * math.cos(a), 8.0 - 4.7 * u + 0.45 * S(i * 0.7), R * S(a))


SEGS = []
for i in range(N):
    c = dpos(i)
    z = 1.95 - 0.7 * (i / (N - 1)) ** 1.2
    b = p.bone(f"float_r{i}", c, "spin_rong")
    SEGS.append((b, i))
    block(b, c, (z, z * 0.92, z), GOLD, scale, down=belly)
    if i % 2 == 0:
        block(b, (c[0], c[1] + z * 0.46 + 0.25, c[2]), (z * 0.36, 0.6, z * 0.36), "#2cb87c", jade)
    if i in (3, 11):  # vuot
        a = math.atan2(c[2], c[0])
        for side in (1, -1):
            fx_, fz_ = c[0] + side * math.cos(a) * z * 0.62, c[2] + side * S(a) * z * 0.62
            block(b, (fx_, c[1] - z * 0.55, fz_), (0.65, 1.0, 0.65), GOLD_D, gold)
# chum duoi
tc = dpos(N - 1)
tb = f"float_r{N - 1}"


def tuft(d, t, img):
    sw = 2 * S(TAU * t * 2)
    for col, k in ((JADE_D, 1.0), ("#2cb87c", 0.74), ("#c8f880", 0.42)):
        d.polygon([(12 - 4 * k, 23), (12 - 11 * k, 23 - 13 * k), (12 - 5 * k, 23 - 10 * k), (12 + sw * k, 23 - 22 * k),
                   (12 + 5 * k, 23 - 10 * k), (12 + 11 * k, 23 - 14 * k), (12 + 4 * k, 23)], fill=rgba(col))


p.plane(tb, (tc[0], tc[1] + 1.1, tc[2]), (2.8, 2.8), img_art(24, 24, tuft, True), glow=True)
p.plane(tb, (tc[0], tc[1] + 1.1, tc[2]), (2.8, 2.8), img_art(24, 24, tuft, True), glow=True, facing="x")

# dau rong
HX, HY, HZ = -R, 8.6, -0.1
p.bone("float_dau", (HX, HY, HZ), "spin_rong")


def eyeball(d, x0, y0):
    """Mat rong 5x6: trong trang, con nguoi ngoc, diem sang."""
    d.rectangle([x0, y0, x0 + 4, y0 + 5], fill="#ffffff", outline="#6c3008")
    d.rectangle([x0 + 1, y0 + 2, x0 + 3, y0 + 4], fill="#0c6848")
    d.rectangle([x0 + 2, y0 + 3, x0 + 2, y0 + 4], fill="#06281c")
    d.point((x0 + 1, y0 + 2), fill="#ffffff")


def dface(d, t, W, H):  # 12 x 10
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    eyeball(d, 0, 2)
    eyeball(d, W - 5, 2)
    d.line([(0, 0), (3, 1)], fill="#c8400c", width=1)
    d.line([(W - 1, 0), (W - 4, 1)], fill="#c8400c", width=1)
    d.line([(5, 3), (6, 3)], fill=GOLD_L)


def dside(front_left):
    def fn(d, t, W, H):
        scale(d, t, W, H)
        eyeball(d, 1 if front_left else W - 6, 2)
    return fn


def snout(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffdc60")
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.rectangle([1, 1, 2, 2], fill="#8c4410")
    d.rectangle([W - 3, 1, W - 2, 2], fill="#8c4410")
    d.line([(1, H - 2), (W - 2, H - 2)], fill="#a0501c")
    for x in (2, W - 3):
        d.line([(x, H - 1), (x, H)], fill="#ffffff")


# mat ngang: east = +x, west = -x; mui o -z
block("float_dau", (HX, HY, HZ), (3.0, 2.5, 2.5), GOLD, scale, north=dface, east=dside(False), west=dside(True))
block("float_dau", (HX, HY - 0.55, HZ - 1.8), (2.1, 1.2, 1.3), GOLD, snout, up=gold, east=gold, west=gold)
block("float_dau", (HX, HY - 1.45, HZ - 1.2), (1.8, 0.5, 2.0), "#fff0b8", belly, up=lambda d, t, W, H: d.rectangle([0, 0, W, H], fill="#c8403c"))
block("float_dau", (HX, HY + 0.2, HZ - 2.25), (0.9, 0.45, 0.6), GOLD_L, gold)
for s in (1, -1):
    block("float_dau", (HX + s * 0.9, HY + 1.6, HZ + 0.3), (0.55, 1.0, 0.55), "#e8d8a8", belly)
    block("float_dau", (HX + s * 1.15, HY + 2.4, HZ + 0.8), (0.5, 0.75, 0.5), "#e8d8a8", belly)
    block("float_dau", (HX + s * 1.2, HY + 2.85, HZ + 1.3), (0.4, 0.45, 0.6), "#e8d8a8", belly)
    block("float_dau", (HX + s * 1.75, HY + 0.4, HZ + 0.7), (0.55, 0.8, 1.0), "#2cb87c", jade)


def mane(d, t, img):
    sw = 2 * S(TAU * t * 2)
    for col, k in ((JADE_D, 1.0), (JADE, 0.76), ("#48c890", 0.4)):
        d.polygon([(0, 13 - 10 * k), (9 * k, 13 - 6 * k), (23 * k, 13 - 11 * k + sw), (16 * k, 13 - 2 * k), (25 * k, 13 + 3 * k - sw), (13 * k, 13 + 4 * k), (19 * k, 13 + 11 * k), (0, 13 + 9 * k)], fill=rgba(col))


for s in (1, -1):
    p.plane("float_dau", (HX + s * 1.52, HY + 0.3, HZ + 2.45), (2.3, 2.0), img_art(26, 26, mane, True), facing="x", glow=True)


def whisker(flip):
    def fn(d, t, img):
        sw = 1.5 * S(TAU * t)
        pts = [(0, 10), (4, 7), (9, 7 + sw * 0.5), (13, 4 + sw), (13, 1 + sw), (11, 1 + sw), (11, 3 + sw)]
        d.line(pts, fill=rgba("#b86010"), width=3, joint="curve")
        d.line(pts, fill=rgba("#fff6c8"), joint="curve")
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s in (1, -1):
    p.plane("float_dau", (HX + s * 1.14, HY - 1.0, HZ - 1.3), (2.6, 1.5), img_art(16, 11, whisker(True), True), facing="x", glow=True)
for s in (1, -1):
    # world +x nam ben trai anh nhin tu truoc
    p.plane("float_dau", (HX + s * 1.95, HY - 0.6, HZ - 2.4), (2.0, 1.5), img_art(16, 11, whisker(s > 0), True))
# mi mat rong khi ngu
p.bone("float_rmi", (HX, HY, HZ), "float_dau")


def dlid(starts):
    def fn(d, t, img):
        for x0 in starts:
            d.rectangle([x0, 0, x0 + 4, 5], fill=rgba(GOLD))
            d.line([(x0, 2), (x0 + 1, 3), (x0 + 3, 3), (x0 + 4, 2)], fill=rgba("#6c3008"))
    return fn


EY = HY + 1.25 - 5 * 0.25
p.plane("float_rmi", (HX, EY, HZ - 1.3), (3.0, 1.5), img_art(12, 6, dlid((0, 7))), glow=True)
for s in (1, -1):
    p.plane("float_rmi", (HX + s * 1.54, EY, HZ - 0.5), (1.25, 1.5), img_art(5, 6, dlid((0,))), facing="x", glow=True)

# ---------------- hieu ung ----------------
for i, c in enumerate(((-6.6, 17.0, 0), (7.2, 13.0, -1), (6.0, 18.8, 2))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.6, 1.6), twinkle(("#ffe890", "#c8ffe0", "#ffffff")[i]), glow=True)
fx.rising(p, 7, ("#ffd850", "#6cf0b0", "#fff2a0"), 5.0, 3.0, 8.0, size=0.45)


def burst(d, t, img):
    W = img.width
    c = (W - 1) / 2
    k = 1 + 0.08 * S(TAU * t * 2)
    d.ellipse([c - 34 * k, c - 34 * k, c + 34 * k, c + 34 * k], outline=rgba(GOLD_L), width=2)
    for i in range(14):
        a = TAU * (i + t) / 14
        d.polygon([(c + 36 * math.cos(a - 0.11), c + 36 * S(a - 0.11)), (c + (47 if i % 2 else 43) * k * math.cos(a), c + (47 if i % 2 else 43) * k * S(a)),
                   (c + 36 * math.cos(a + 0.11), c + 36 * S(a + 0.11))], fill=rgba(GOLD))
        d.ellipse([c + 29 * math.cos(a) - 2, c + 29 * S(a) - 2, c + 29 * math.cos(a) + 2, c + 29 * S(a) + 2], fill=rgba("#6cf0b0"))
    for r, col in ((25, BRZ_L), (21, JADE_L)):
        d.ellipse([c - r, c - r, c + r, c + r], outline=rgba(col))


BC = (0, 14.0, 5.4)
p.bone("float_no", BC, "root")
p.plane("float_no", BC, (18, 18), img_art(96, 96, burst, True), glow=True)


def breath(d, t, img):
    for col, k, ph in (("#f07818", 1.0, 0), ("#ffc830", 0.72, 0.3), ("#fff6c0", 0.42, 0.6)):
        sw = 2 * S(TAU * (t * 2 + ph))
        d.polygon([(23, 8), (23 - 12 * k, 8 - 7 * k + sw), (23 - 9 * k, 8 - 2 * k), (23 - 22 * k, 8 + sw), (23 - 10 * k, 8 + 2 * k), (23 - 15 * k, 8 + 7 * k - sw)], fill=rgba(col))


p.bone("float_hoi", (HX, HY - 1.0, HZ - 3.7), "float_dau")
p.plane("float_hoi", (HX, HY - 1.0, HZ - 3.8), (2.6, 1.9), img_art(24, 17, breath, True), facing="x", glow=True)
p.plane("float_hoi", (HX, HY - 1.0, HZ - 3.8), (1.6, 1.6), flame("#f07818", "#ffc830", "#fff6c0", 14, 14), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (248, 80, 100, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (20, 60, 50, 255)), (0, (240, 255, 220, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (6.2, 16.0, -2), "root")
p.plane("float_tim", (6.2, 16.0, -2), (4.0, 3.5), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (6.0, 17.0, -2), "root")
p.plane("float_zz", (6.0, 17.0, -2), (4.2, 4.2), img_art(18, 18, zzz, True), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "float_mieng", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


def dip(deg):
    """Ha rong khi dau luon qua phia truoc de khong che mat."""
    return -1.3 * max(0.0, S(math.radians(deg)))


def swim(anim, speed, amp):
    """Rong uon luon: song chay doc than."""
    for b, i in SEGS + [("float_dau", 0)]:
        p.animate(anim, b, "position", lambda k, i=i: (0, amp * S(TAU * speed * k - i * 0.6), 0))


BONES = ("root", "bo", "than", "body", "head", "ao", "arm_l", "arm_r", "leg_l", "leg_r", "mieng")
EXTRA = ("float_no", "float_tim", "float_zz", "float_mieng", "float_hoi", "float_rmi")

for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "than", "position", lambda k: (0, 0.25 * S(TAU * 2 * k), 0))
    p.animate(anim, "float_ngoc", "position", lambda k: (0, 0.6 * S(TAU * 2 * k + 1.0), 0))
    p.animate(anim, "spin_rong", "position", lambda k: (0, dip(360 * k), 0))
    swim(anim, 2, 0.32)
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.7 * S(TAU * (k + i / 3)), 0))
    for i in range(5):
        p.animate(anim, f"float_may{i}", "position", lambda k, i=i: (0, 0.3 * S(TAU * (k + i * 0.23)), 0))

# cho: nang ngoc ngam, chop mat, mim cuoi
peek = lambda k: win(k, 0.3, 0.68)
p.animate("idle", "arm_l", "position", lambda k: (-0.2 * peek(k), 1.3 * peek(k), -1.0 * peek(k)))
p.animate("idle", "float_ngoc", "position", lambda k: (-0.5 * peek(k), 0.6 * S(TAU * 2 * k + 1.0) + 1.8 * peek(k), -0.8 * peek(k)))
p.animate("idle", "head", "position", lambda k: (-0.25 * peek(k), 0, 0))
blink("idle", lambda k: 0.16 < k < 0.19 or 0.84 < k < 0.87)
talk("idle", lambda k: 0.46 < k < 0.62)

# di chuyen: lao toi, ao toc bay, rong luon nhanh
p.animate("fly", "root", "position", lambda k: (0, 1.4 + 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "than", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "than", "position", lambda k: (0, -0.2 + 0.4 * S(TAU * 2 * k + 0.8), 0))
p.animate("fly", "ao", "rotation", lambda k: (-22.5 if S(TAU * 4 * k) > -0.3 else -45, 0, 0))
p.animate("fly", "arm_l", "rotation", lambda k: (0, 0, 45 if S(TAU * 4 * k) > 0 else 67.5))
p.animate("fly", "spin_rong", "rotation", lambda k: (0, 360 * k, 0))
p.animate("fly", "spin_rong", "position", lambda k: (0, -1.0 + dip(360 * k), 0))
p.animate("fly", "float_ngoc", "scale", lambda k: HIDE)
swim("fly", 2, 0.45)
talk("fly", lambda k: True)

# vui: nhay len gio kiem, ngoc bay len dinh dau, mat troi Dong Son bung sau lung, rong luon hai vong
rise = lambda k: win(k, 0.08, 0.92)
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.84)))
top = lambda k: min(1.0, max(0.0, (k - 0.08) / 0.22, 0.0), max(0.0, (0.94 - k) / 0.18))
p.animate("happy", "bo", "position", lambda k: (0, 2.2 * air(k), 0))
p.animate("happy", "arm_r", "position", lambda k: (0.5 * rise(k), 2.6 * rise(k), -0.5 * rise(k)))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, 135 if 0.15 < k < 0.85 else 0))
p.animate("happy", "arm_l", "position", lambda k: (-0.2, 0.2, -0.5) if 0.15 < k < 0.85 else (0, 0, 0))
p.animate("happy", "float_ngoc", "position", lambda k: (4.55 * top(k), 14.2 * top(k), 1.6 * top(k)))
p.animate("happy", "float_ngoc", "scale", lambda k: (1 + 0.3 * top(k),) * 3)
p.animate("happy", "float_no", "scale", pop(0.18, 0.93))
p.animate("happy", "float_hoi", "scale", lambda k: SHOW if 0.25 < k < 0.8 else HIDE)
p.animate("happy", "spin_rong", "rotation", lambda k: (0, 720 * k, 0))
p.animate("happy", "spin_rong", "position", lambda k: (0, 0.8 * air(k) + dip(720 * k), 0))
p.animate("happy", "float_tim", "scale", pop(0.55, 0.96))
swim("happy", 3, 0.45)
blink("happy", lambda k: 0.2 < k < 0.85)
talk("happy", lambda k: True)

# chao: cui dau chao, vay tay, rong luon mot vong roi phun lua vang
bow = lambda k: 0.08 < k < 0.3
wave = lambda k: 0.4 < k < 0.92
p.animate("greet", "than", "rotation", lambda k: (22.5 if bow(k) else 0, 0, 0))
blink("greet", bow)
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, (112.5 if int(k * 12) % 2 else 135) if wave(k) else 0))
p.animate("greet", "arm_l", "position", lambda k: (-0.2, 0.2, -0.9) if wave(k) else (0, 0, 0))
p.animate("greet", "float_ngoc", "position", lambda k: (0, 5.6 * min(1.0, max(0.0, (k - 0.36) / 0.2), max(0.0, (1 - k) / 0.1)), 0))
p.animate("greet", "spin_rong", "rotation", lambda k: (0, 360 * min(1.0, k / 0.7), 0))
p.animate("greet", "spin_rong", "position", lambda k: (0, 1.6 * dip(360 * min(1.0, k / 0.7)), 0))
p.animate("greet", "float_hoi", "scale", pop(0.68, 0.97))
p.animate("greet", "float_tim", "scale", pop(0.55, 0.96))
talk("greet", wave)

# ngu: rong cuon yen quanh chu, nham mat
p.animate("sleep", "spin_rong", "rotation", still)
p.animate("sleep", "spin_rong", "position", lambda k: (0, -1.6 + 0.15 * S(TAU * k), 0))
swim("sleep", 1, 0.2)
p.animate("sleep", "float_rmi", "scale", lambda k: SHOW)
p.animate("sleep", "than", "position", lambda k: (0, -0.35 + 0.12 * S(TAU * k), 0))
p.animate("sleep", "head", "position", lambda k: (-0.4, -0.45, -0.2))
p.animate("sleep", "float_ngoc", "position", lambda k: (0.6, -1.2 + 0.25 * S(TAU * k), 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
blink("sleep", lambda k: True)
talk("sleep", lambda k: False)

p.spawn_style, p.despawn_style = "comet", "ascend"
p.save()

"""Nghe Than (huyen thoai): linh vat Nghe men ngoc, bom xoan vang, duoi lua, ngoi canh tren be son son
co canh sen, ngoc chau giua hai chan. Cho: vuon chau, ngoai dau, ngap; bay: phi may; vui: tung chau, gam."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, mandala, flame, cloud

p = Pet(65, "nghe", "Nghe Than Canh Cong", "[huyen thoai] thu",
        "Linh vat Nghe men ngoc bom xoan vang, duoi lua, giu ngoc chau tren be son son canh sen, phi may gam vang")

JADE, JADE_L, JADE_D = "#22b0a4", "#6ce4cc", "#127078"
GOLD, GOLD_L, GOLD_D = "#f6b62c", "#ffe47c", "#b46c10"
RED, RED_L, RED_D = "#c02c30", "#ec5848", "#7c1424"
CREAM, CREAM_D = "#ffeec8", "#e4bc80"
INK = "#14303c"


def block(bone, c, sz, color, fn, north=None, up=None, south=None, rot=None, pivot=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), south or fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    kw = {}
    if rot:
        kw = {"rot": rot, "pivot": pivot or c}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow, **kw)


def flat(base, hi, lo=None):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        d.rectangle([0, 0, max(1, W // 2), max(0, H // 5)], fill=hi)
        if lo and H > 4:
            d.line([(0, H - 1), (W, H - 1)], fill=lo)
    return fn


def glaze(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=JADE)
    d.rectangle([0, 0, W, max(0, H // 6)], fill="#34c4b0")
    for row, y in enumerate(range(1, H + 2, 5)):
        for x in range(-3 + (row % 2) * 3, W + 3, 6):
            d.arc([x, y - 2, x + 5, y + 3], 20, 160, fill=JADE_D)
            d.point((x + 2, y + 1), fill=JADE_L)


def curl(d, t, W, H):
    """Lon bom: duong xoan oc sang tren nen vang cam, mep tren sang."""
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.rectangle([0, 0, W, max(0, H // 4)], fill="#ffd040")
    d.rectangle([0, H - max(1, H // 5), W, H], fill="#e88a18")
    if min(W, H) < 5:
        return
    cx, cy, R = (W - 1) / 2, (H - 1) / 2, min(W, H) / 2 - 0.5
    pts = [(cx + R * (1 - i / 40) * math.cos(i / 40 * TAU * 1.9 + 2.6), cy + R * (1 - i / 40) * S(i / 40 * TAU * 1.9 + 2.6)) for i in range(39)]
    d.line([(x + 1, y + 1) for x, y in pts], fill=GOLD_D, width=1)
    d.line(pts, fill="#fff4b0", width=1)


def lacquer(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([0, 0, W, max(0, H // 5)], fill=RED_L)
    if min(W, H) < 7:
        return
    d.rectangle([1, 1, W - 2, H - 2], outline=GOLD)
    cy = H // 2
    for x in range(7, W - 5, 12):
        d.arc([x - 4, cy - 2, x, cy + 2], 0, 270, fill=GOLD_L)
        d.arc([x - 1, cy - 3, x + 4, cy + 2], 150, 400, fill=GOLD_L)
        d.line([(x - 5, cy + 2), (x + 5, cy + 2)], fill=GOLD)


def stone(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c94a4")
    rnd = random.Random(W * 7 + H)
    for _ in range(max(1, W * H // 18)):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill="#aab2c0" if rnd.random() < 0.5 else "#707888")
    d.line([(0, 0), (W, 0)], fill="#b4bcca")


# ---------------- be ----------------
block("root", (0, 0.6, 0), (15.0, 1.2, 12.6), "#8c94a4", stone)
block("root", (0, 2.3, 0), (13.0, 2.2, 10.8), RED, lacquer)
block("root", (0, 3.85, 0), (14.0, 0.9, 11.8), GOLD_D, flat(GOLD, GOLD_L, GOLD_D), up=lacquer)


def petal(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ff8ca8")


def lotus_row(t):
    img = Image.new("RGBA", (64, 12))
    d = ImageDraw.Draw(img)
    for off, col, hi, tall in ((6, (232, 84, 130, 255), (255, 150, 180, 255), 8), (0, (255, 132, 168, 255), (255, 236, 240, 255), 11)):
        for x in range(off - 1, 60, 12):
            d.pieslice([x, -tall, x + 12, tall], 0, 180, fill=col, outline=(176, 40, 92, 255))
            d.ellipse([x + 4, tall - 5, x + 8, tall - 2], fill=hi)
            d.line([(x + 6, 0), (x + 6, tall - 4)], fill=hi)
    return img


p.plane("root", (0, 2.7, -6.0), (13.0, 2.2), lotus_row)
p.plane("root", (0, 2.7, 6.0), (13.0, 2.2), lotus_row)
for x in (-7.1, 7.1):
    p.plane("root", (x, 2.7, 0), (10.8, 2.2), lotus_row, facing="x")
p.bone("ring", (0, 0.15, 0), "root")
p.plane("ring", (0, 0.1, 0), (23, 23), mandala(64, (255, 208, 80), (64, 224, 200), 8, 50), facing="y", glow=True)

# ---------------- than ----------------
p.groups["body"]["origin"] = [0, 5.0, 1.5]
for i, (w, h, dp) in enumerate(((8.4, 4.8, 5.8), (6.6, 6.6, 5.8), (6.6, 4.8, 7.0))):
    block("body", (0, 7.6 + 0.012 * i, 2.2), (w, h, dp), JADE, glaze)


def belly(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    for y in range(3, H, 4):
        d.arc([1, y - 4, W - 2, y + 1], 30, 150, fill=CREAM_D)


for i, (w, h, dp) in enumerate(((7.2, 6.4, 3.8), (5.8, 8.2, 3.6), (5.8, 6.6, 4.8))):
    block("body", (0, 9.4 + 0.012 * i, -0.9), (w, h, dp), JADE, glaze, north=belly if i == 2 else None)
# chan truoc
for s, n in ((1, "l"), (-1, "r")):
    paw = p.bone(f"paw_{n}", (s * 2.7, 8.5, -2.2), "body")
    block(paw, (s * 2.75, 7.2, -2.9), (2.2, 4.0, 2.2), JADE, glaze)
    block(paw, (s * 2.8, 9.2, -2.6), (2.6, 1.8, 2.6), GOLD, curl)
    block(paw, (s * 2.85, 5.0, -3.8), (2.8, 1.4, 3.2), JADE, glaze)
    for dx in (-0.9, 0.0, 0.9):
        block(paw, (s * 2.85 + dx, 4.7, -5.55), (0.6, 0.6, 0.5), CREAM, flat(CREAM, "#ffffff"))
    # chan sau
    block("body", (s * 4.4, 6.9, 2.4), (2.0, 4.0, 4.6), JADE, glaze)
    block("body", (s * 4.7, 7.6, 2.6), (1.6, 2.6, 2.6), GOLD, curl)
    block("body", (s * 4.5, 4.95, -0.4), (2.4, 1.3, 3.6), JADE, glaze)
# song lung vang
for y, z in ((10.9, 4.0), (10.0, 5.3), (8.4, 6.0)):
    block("body", (0, y, z), (1.6, 1.6, 1.4), GOLD, curl)


def collar(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD)
    for x in range(2, W, 5):
        d.rectangle([x, H // 2 - 1, x + 1, H // 2], fill=GOLD_L)


for i, (w, dp) in enumerate(((7.6, 4.4), (6.2, 5.3))):
    block("body", (0, 12.35 + 0.01 * i, -0.9), (w, 1.2, dp), RED, collar)


def bell(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.rectangle([1, 1, max(1, W // 2), max(1, H // 3)], fill=GOLD_L)
    if H >= 6:
        d.line([(0, H * 2 // 3), (W, H * 2 // 3)], fill=GOLD_D)
        d.point((W // 2, H - 2), fill="#5c3000")


block("body", (0, 11.0, -3.7), (1.8, 1.8, 1.2), GOLD, bell)

# ---------------- duoi lua ----------------
p.bone("tail", (0, 8.0, 5.4), "body")


def plume(t):
    img = Image.new("RGBA", (48, 56))
    d = ImageDraw.Draw(img)
    for i, (ang, ln, w0) in enumerate(((140, 24, 4.6), (40, 24, 4.6), (116, 36, 5.0), (64, 36, 5.0), (90, 46, 5.6))):
        sw = 2.6 * S(TAU * (t * 2 + i / 5))
        a = math.radians(ang)
        for col, shrink in (((200, 48, 40), 0.0), ((255, 140, 32), 1.4), ((255, 216, 72), 2.8)):
            for k in range(22):
                u = k / 21
                x = 24 + ln * u * math.cos(a) + sw * S(math.pi * u * 1.6)
                y = 52 - ln * u * S(a)
                r = max(0.0, (w0 - shrink) * S(math.pi * (0.18 + 0.82 * u)) + 0.4 - shrink * 0.2)
                if r > 0.3 and u < 1 - shrink * 0.09:
                    d.ellipse([x - r, y - r, x + r, y + r], fill=col + (255,))
        ex, ey = 24 + ln * 0.62 * math.cos(a), 52 - ln * 0.62 * S(a)
        d.arc([ex - 3, ey - 3, ex + 3, ey + 3], 0, 270, fill=(255, 248, 190, 255))
    return img


plume.animated = True
p.plane("tail", (0, 15.0, 6.4), (14.0, 15.8), plume, glow=True)
p.plane("tail", (0, 12.8, 8.0), (8.6, 10.4), plume, facing="x", glow=True)
block("tail", (0, 8.0, 5.8), (2.4, 2.4, 2.0), GOLD, curl)

# ---------------- dau ----------------
p.bone("head", (0, 13.0, -1.0), "body")
HY, HZ = 16.2, -1.6
for i, (w, h, dp) in enumerate(((9.6, 4.6, 5.2), (8.0, 6.8, 5.2), (8.0, 4.8, 6.4), (6.0, 7.4, 5.4))):
    block("head", (0, HY + 0.012 * i, HZ), (w, h, dp), JADE, glaze)
block("head", (0, HY - 0.1, HZ - 0.05), (7.4, 6.0, 6.8), JADE, glaze)
FZ = HZ - 3.45
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.1, 17.1, FZ - 0.04), "head")
    p.plane(f"eye_{n}", (s * 2.1, 17.1, FZ - 0.07), (2.3, 2.6), eye("#c83c10", "#ffc028", INK), glow=True)
    p.bone(f"lid_{n}", (s * 2.1, 17.1, FZ - 0.09), "head")
    p.plane(f"lid_{n}", (s * 2.1, 17.1, FZ - 0.12), (2.4, 2.65), lid(INK))
    # long may xoan
    block("head", (s * 2.3, 19.0, FZ + 0.15), (2.6, 1.3, 0.9), GOLD, curl)
    block("head", (s * 3.9, 19.6, FZ + 0.25), (1.3, 1.3, 0.8), GOLD, curl)


def muzzle_front(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    d.line([(W // 2, 0), (W // 2, H // 2)], fill=CREAM_D)
    d.line([(1, H - 2), (W // 2, H // 2 + 1), (W - 2, H - 2)], fill="#a86830")
    for x in (3, 5, W - 6, W - 4):
        d.point((x, H // 2), fill="#b47840")


block("head", (0, 14.7, FZ - 0.85), (5.2, 2.2, 1.8), CREAM, flat(CREAM, "#fff8e4", CREAM_D), north=muzzle_front)


def nose(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([1, 1, max(1, W // 2), max(1, H // 3)], fill="#ff8878")
    if H >= 4 and W >= 6:
        d.point((2, H - 2), fill="#400810")
        d.point((W - 3, H - 2), fill="#400810")


block("head", (0, 15.75, FZ - 1.6), (2.4, 1.2, 1.0), RED, nose)
for s in (1, -1):
    block("head", (s * 1.7, 13.35, FZ - 1.45), (0.6, 0.9, 0.5), "#ffffff", flat("#ffffff", "#ffffff", "#d8d0c0"))


def mouth_in(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#6c1028")
    d.ellipse([W // 4, H // 3, W - W // 4, H + H // 3], fill="#ff6c80")


block("head", (0, 13.35, FZ - 0.5), (4.0, 0.7, 1.0), "#6c1028", mouth_in)
p.bone("jaw", (0, 13.0, FZ + 0.4), "head")
block("jaw", (0, 12.55, FZ - 0.65), (4.4, 0.9, 1.8), CREAM, flat(CREAM, "#fff8e4", CREAM_D), up=mouth_in)
for s in (1, -1):
    block("jaw", (s * 1.2, 13.05, FZ - 1.35), (0.5, 0.5, 0.4), "#ffffff", flat("#ffffff", "#ffffff"))
# rau xoan duoi cam va hai ben ma
for x, y, z, sz in ((0, 11.6, FZ - 0.2, 1.8), (-1.8, 11.9, FZ + 0.2, 1.5), (1.8, 11.9, FZ + 0.2, 1.5)):
    block("jaw", (x, y, z), (sz, sz, 1.1), GOLD, curl)
# bom quanh dau
p.bone("bom", (0, HY, 0), "head")
for s in (1, -1):
    for x, y, z, sz in ((5.0, 14.2, -2.6, 2.2), (5.5, 16.2, -1.4, 2.5), (5.2, 18.4, -0.4, 2.2), (4.7, 12.8, -0.8, 2.3), (4.6, 15.0, 0.8, 2.8),
                        (3.9, 17.8, 1.2, 2.6), (2.6, 13.2, 1.4, 2.6)):
        block("bom", (s * x, y, z), (sz, sz, sz * 0.8), GOLD, curl)
for x, y, z, sz in ((0, 18.9, 1.0, 2.8), (0, 16.3, 1.9, 3.0), (0, 13.8, 2.0, 2.8), (2.2, 19.7, -0.2, 2.0), (-2.2, 19.7, -0.2, 2.0)):
    block("bom", (x, y, z), (sz, sz, sz * 0.7), GOLD, curl)
# tai va sung
for s, n in ((1, "l"), (-1, "r")):
    ear = p.bone(f"ear_{n}", (s * 4.6, 18.6, -1.6), "head")
    block(ear, (s * 5.7, 18.9, -1.8), (2.4, 1.6, 0.8), JADE, glaze, rot=(0, 0, s * 22.5), pivot=(s * 4.6, 18.6, -1.8))
    block(ear, (s * 5.7, 18.9, -2.25), (1.6, 0.8, 0.2), "#ff8ca8", flat("#ff8ca8", "#ffc0d0"), rot=(0, 0, s * 22.5), pivot=(s * 4.6, 18.6, -1.8))
    horn = flat("#fff0c8", "#ffffff", CREAM_D)
    block("head", (s * 1.7, 20.3, -2.2), (0.9, 1.5, 0.9), CREAM, horn)
    block("head", (s * 2.2, 21.4, -2.1), (0.75, 1.3, 0.75), CREAM, horn, rot=(0, 0, s * -22.5))
    block("head", (s * 1.6, 21.3, -2.2), (0.55, 0.8, 0.55), CREAM, horn, rot=(0, 0, s * 22.5))
    block("head", (s * 1.7, 19.9, -2.2), (1.25, 0.45, 1.25), RED, flat(RED, RED_L))


def gem(t):
    img = Image.new("RGBA", (12, 14))
    d = ImageDraw.Draw(img)
    d.polygon([(6, 0), (11, 6), (6, 13), (1, 6)], fill=(232, 48, 72, 255), outline=(255, 220, 100, 255))
    d.polygon([(6, 2), (8, 5), (4, 5)], fill=(255, 170, 180, 255))
    k = int(t * 10) % 10
    if k < 3:
        d.line([(3 + k, 5), (6 + k, 5)], fill=(255, 255, 255, 255))
    return img


gem.animated = True
p.plane("head", (0, 19.0, FZ - 0.12), (1.7, 2.0), gem, glow=True)


# ---------------- ngoc chau ----------------
def pearl(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffb428")
    d.rectangle([1, 1, max(1, W - 2), max(1, H - 2)], fill="#ffd858")
    k = int(t * 12) % 12
    d.ellipse([1 + k % 4, 1, 3 + k % 4, 3], fill="#fffce0")
    if min(W, H) >= 7:
        d.arc([2, 2, W - 3, H - 3], 20 + k * 30, 140 + k * 30, fill="#ff7828")


pearl.animated = True
p.bone("float_chau", (0, 6.0, -5.2), "root")
for k, sz in enumerate(((3.0, 1.9, 1.9), (1.9, 3.0, 1.9), (1.9, 1.9, 3.0), (2.5, 2.5, 2.5))):
    block("float_chau", (0, 6.0 + 0.01 * k, -5.2), sz, "#ffd858", pearl, glow=True)


def halo(t):
    img = Image.new("RGBA", (30, 30))
    d = ImageDraw.Draw(img)
    for i in range(8):
        a = TAU * (i / 8 + t / 4)
        r = 14 if i % 2 == 0 else 11
        d.polygon([(15 + 7 * math.cos(a - 0.2), 15 + 7 * S(a - 0.2)), (15 + r * math.cos(a), 15 + r * S(a)), (15 + 7 * math.cos(a + 0.2), 15 + 7 * S(a + 0.2))], fill=(255, 244, 160, 230))
    d.ellipse([7, 7, 23, 23], outline=(255, 120, 48, 255))
    d.ellipse([6, 6, 24, 24], outline=(255, 216, 80, 200))
    return img


halo.animated = True
p.plane("float_chau", (0, 6.0, -5.1), (6.0, 6.0), halo, glow=True)


def ribbon(t):
    img = Image.new("RGBA", (36, 16))
    d = ImageDraw.Draw(img)
    for side in (-1, 1):
        pts = [(18 + side * (6 + i), 8 + 4 * S(TAU * (t * 2 + i / 14)) * i / 11 + side * i * 0.2) for i in range(12)]
        d.line(pts, fill=(232, 48, 72, 255), width=2)
        d.line([(x, y + 2) for x, y in pts], fill=(255, 216, 88, 255))
    return img


ribbon.animated = True
p.plane("float_chau", (0, 6.0, -5.25), (8.6, 3.8), ribbon, glow=True)


# ---------------- hieu ung ----------------
def auspicious(t):
    img = Image.new("RGBA", (30, 16))
    d = ImageDraw.Draw(img)
    line, fill = (232, 160, 40, 255), (255, 250, 232, 255)
    for grow, col in ((1.4, line), (0, fill)):
        for x, y, r in ((7, 10, 4.5), (14, 7, 6), (21, 10, 4.5)):
            d.ellipse([x - r - grow, y - r - grow, x + r + grow, y + r + grow], fill=col)
        d.polygon([(19, 12 + grow), (29 + grow, 14), (19, 14 + grow)], fill=col)
    for x, y in ((8, 10), (15, 7), (21, 11)):
        d.arc([x - 3, y - 3, x + 3, y + 3], 90 + int(t * 8) * 45, 360 + int(t * 8) * 45, fill=(232, 160, 40, 255))
    return img


auspicious.animated = True
CLOUDS = ((-10.0, 9.0, -1.0), (10.4, 14.5, 1.0), (-8.6, 20.0, 3.0))
for i, c in enumerate(CLOUDS):
    f = p.bone(f"float_van{i}", c, "root")
    p.plane(f, c, (5.6, 3.0), auspicious, glow=True)
# may do chan khi phi
p.bone("float_may", (0, 2.5, 0), "root")
for x, z, w in ((-5.6, -5.4, 7.0), (5.6, -5.4, 7.0), (0, -6.8, 8.0), (-6.4, 4.8, 6.0), (6.4, 4.8, 6.0)):
    p.plane("float_may", (x, 1.2, z), (w, w * 0.6), cloud(fill="#fff8e8", shade="#ffd890", line="#e8a028"))
for i, (x, z) in enumerate(((-6.6, -5.0), (6.6, -5.0))):
    f = p.bone(f"float_lua{i}", (x, 5.5, z), "root")
    p.plane(f, (x, 5.9, z), (2.6, 3.4), flame((236, 64, 40), (255, 156, 32), (255, 240, 140), 14, 20, i), glow=True)
    block("root", (x, 4.55, z), (1.8, 0.7, 1.8), GOLD, curl)


def roar(t):
    img = Image.new("RGBA", (64, 30))
    d = ImageDraw.Draw(img)
    for i in range(3):
        u = (t * 4 + i / 3) % 1
        r = 8 + 20 * u
        a = int(255 * (1 - u * 0.6))
        for side, a0 in ((-1, 140), (1, -40)):
            cx = 32 + side * 6
            d.arc([cx - r, 15 - r * 0.6, cx + r, 15 + r * 0.6], a0, a0 + 80, fill=(255, 224, 96, a), width=2)
    return img


roar.animated = True
p.bone("float_gam", (0, 14.5, -8), "head")
p.plane("float_gam", (0, 14.5, -8.2), (19, 9), roar, glow=True)
for i, (x, y, z) in enumerate(((-9.6, 16, -3), (9.0, 21, -1), (8.6, 8, -5))):
    f = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (1.9, 1.9), twinkle("#fff2a8" if i % 2 == 0 else "#c8fff0"), glow=True)


def heart(t):
    img = Image.new("RGBA", (16, 14))
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 60, 116, 255))
    return img


heart.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 40, 110, 255)), (0, (224, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True
p.bone("float_tim", (-8.5, 22, -3), "root")
p.plane("float_tim", (-8.5, 21.5, -3), (4.6, 4.0), heart, glow=True)
p.bone("float_zz", (-8, 18, -5), "root")
p.plane("float_zz", (-8, 18, -5), (5, 5), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


BONES = ("root", "body", "head", "jaw", "bom", "ear_l", "ear_r", "paw_l", "paw_r", "tail", "ring")
for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for b in ("float_chau", "float_gam"):
        p.animate(anim, b, "position", still)
    p.animate(anim, "body", "scale", lambda k: (1 - 0.01 * S(TAU * 2 * k), 1 + 0.016 * S(TAU * 2 * k), 1 - 0.01 * S(TAU * 2 * k)))
    p.animate(anim, "float_chau", "position", lambda k: (0, 0.35 * S(TAU * 3 * k), 0))
    p.animate(anim, "tail", "rotation", lambda k: (0, 0, 22.5 if S(TAU * 2 * k) > 0.6 else (-22.5 if S(TAU * 2 * k) < -0.6 else 0)))
    p.animate(anim, "bom", "position", lambda k: (0, 0.18 * S(TAU * 2 * k + 1), 0))
    for i in range(3):
        p.animate(anim, f"float_van{i}", "position", lambda k, i=i: (1.2 * S(TAU * (k + i / 3)), 0.7 * S(TAU * (2 * k + i / 3)), 0))
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.8 * S(TAU * (k + i / 3)), 0))
    for i in range(2):
        p.animate(anim, f"float_lua{i}", "position", still)
    for name in ("float_may", "float_gam", "float_tim", "float_zz"):
        p.animate(anim, name, "scale", lambda k: HIDE)

# cho: ngoai dau canh gac, vay tai, vuon chau, ngap
look = lambda k: -22.5 if 0.1 < k < 0.28 else (22.5 if 0.34 < k < 0.52 else 0)
tap = lambda k: 0.58 < k < 0.76 and int((k - 0.58) * 22) % 2 == 0
yawn = lambda k: 0.82 < k < 0.95
p.animate("idle", "head", "rotation", lambda k: (-22.5 if yawn(k) else (22.5 if 0.58 < k < 0.76 else 0), look(k), 0))
p.animate("idle", "ear_l", "rotation", lambda k: (0, 0, 22.5 if 0.04 < k < 0.08 or 0.54 < k < 0.57 else 0))
p.animate("idle", "ear_r", "rotation", lambda k: (0, 0, -22.5 if 0.3 < k < 0.33 else 0))
p.animate("idle", "paw_l", "position", lambda k: (0, 1.2 if tap(k) else 0, -0.6 if tap(k) else 0))
p.animate("idle", "float_chau", "position", lambda k: (-1.0 if tap(k) else 0, 0.35 * S(TAU * 3 * k) + (0.8 if tap(k) else 0), 0))
p.animate("idle", "jaw", "position", lambda k: (0, -1.0 if yawn(k) else 0, 0))
# bay: phi may, rua ca than, bom tung
gal = lambda k: S(TAU * 2 * k)
p.animate("fly", "root", "position", lambda k: (0, 2.2 + 1.5 * gal(k), 0))
p.animate("fly", "body", "rotation", lambda k: (-22.5 if gal(k) > 0.3 else (22.5 if gal(k) < -0.3 else 0), 0, 0))
for s, n in ((1, "l"), (-1, "r")):
    p.animate("fly", f"paw_{n}", "position", lambda k, s=s: (0, 1.4 * max(0, S(TAU * 2 * k + s)), -1.4 * max(0, S(TAU * 2 * k + s))))
p.animate("fly", "float_may", "scale", lambda k: SHOW)
p.animate("fly", "float_may", "position", lambda k: (0, 0.6 * S(TAU * 4 * k), 0))
p.animate("fly", "float_chau", "position", lambda k: (0, 1.4 * gal(k) - 0.3, -1.2))
# vui: nhay, tung chau len cao xoay quanh, gam
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.8)))
p.animate("happy", "root", "position", lambda k: (0, 3.0 * air(k), 0))
toss = lambda k: min(1.0, max(0.0, (k - 0.15) / 0.7))
p.animate("happy", "float_chau", "position", lambda k: (
    -9.0 * S(TAU * toss(k)), 0.35 * S(TAU * 3 * k) + 17.0 * S(math.pi * toss(k)), -3.0 * S(math.pi * toss(k))))
p.animate("happy", "head", "rotation", lambda k: (-22.5 if 0.2 < k < 0.8 else 0, 0, (-22.5 if int(k * 10) % 2 else 22.5) if 0.3 < k < 0.7 else 0))
p.animate("happy", "jaw", "position", lambda k: (0, -1.0 if 0.2 < k < 0.8 else 0, 0))
p.animate("happy", "float_gam", "scale", pop(0.2, 0.8))
p.animate("happy", "float_may", "scale", pop(0.1, 0.92))
p.animate("happy", "float_tim", "scale", pop(0.55, 0.97))
# chao: cui lay, roi gio mot chan vay
hi = lambda k: 0.34 < k < 0.92
p.animate("greet", "head", "rotation", lambda k: (45 if 0.08 < k < 0.3 else 0, 0, 22.5 if 0.45 < k < 0.8 else 0))
p.animate("greet", "head", "position", lambda k: (0, -1.2 if 0.08 < k < 0.3 else 0, -0.6 if 0.08 < k < 0.3 else 0))
p.animate("greet", "paw_l", "position", lambda k: ((-1.0, 0.0)[int(k * 16) % 2] if hi(k) else 0, 4.4 if hi(k) else 0, -1.8 if hi(k) else 0))
p.animate("greet", "jaw", "position", lambda k: (0, -0.8 if hi(k) else 0, 0))
p.animate("greet", "float_gam", "scale", pop(0.4, 0.7))
p.animate("greet", "float_tim", "scale", pop(0.45, 0.93))
# ngu: cui dau xuong nguc, nham mat
p.animate("sleep", "head", "position", lambda k: (0, -2.6 + 0.25 * S(TAU * k), -1.0))
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 0))
p.animate("sleep", "tail", "rotation", still)
p.animate("sleep", "bom", "position", still)
p.animate("sleep", "float_chau", "position", lambda k: (0, -0.2, 0))
for n in ("l", "r"):
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "drop", "comet"
p.save()

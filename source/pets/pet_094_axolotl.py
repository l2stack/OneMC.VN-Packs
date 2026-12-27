"""Axolotl Hong (thuong): ky giong Mexico hong, ba doi mang xu, cuoi toe toet, ngoi tren da trong ho kinh tron
co soi cuoi, rong nuoc, hoa sung, ban oc sen va bong bong."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(94, "axolotl", "Axolotl Hong", "[thuong] con vat",
        "Axolotl hong mang xu cuoi toe toet ngoi tren da trong ho kinh co soi, rong nuoc, oc sen; vui thi nhay khoi ho, ngu thoi bong mui")

PINK, PINK_L, PINK_D, PINK_DD = "#ffa6c6", "#ffd2e2", "#f47ea8", "#d4588a"
GILL, GILL_L, GILL_D = "#ff5a8e", "#ffa4c0", "#cc2c6c"
BELLY = "#ffe6ea"
INK = "#46143a"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def block(bone, c, sz, color, fn, up=None, north=None, south=None, glow=False, rot=None, pivot=None):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), south or fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    kw = {"rot": rot, "pivot": pivot} if rot else {}
    p.box(bone, c, sz, color, art=art, glow=glow, **kw)


# ---------------- da thit ----------------
def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=PINK)
    d.rectangle([0, int(H * 0.72), W, H], fill="#fa94b8")
    for i in range(W * H // 22 + 1):
        x, y = (i * 13 + H * 3) % max(1, W), (i * 7 + W) % max(1, H)
        d.point((x, y), fill=(PINK_L, PINK_D, "#ffb8d2")[i % 3])
    d.line([(1, 0), (max(1, W - 2), 0)], fill=PINK_L)
    d.line([(0, H - 1), (W, H - 1)], fill=PINK_D)


def spot(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)


def skin_top(d, t, W, H):
    skin(d, t, W, H)
    for x, y, r in ((0.5, 0.3, 0.13), (0.3, 0.55, 0.08), (0.7, 0.6, 0.09), (0.5, 0.75, 0.07), (0.18, 0.25, 0.05), (0.82, 0.28, 0.05)):
        spot(d, x * W, y * H, r * min(W, H) + 0.6, PINK_D)
        spot(d, x * W - 0.5, y * H - 0.5, r * min(W, H) * 0.45, "#ff98bc")


def head_back(d, t, W, H):
    skin(d, t, W, H)
    c = W / 2
    # tim lon giua gay, cham doi xung
    for s in (-1, 1):
        spot(d, c + s * 3.4, H * 0.42, 4.2, PINK_DD)
    d.polygon([(c - 7.6, H * 0.45), (c + 7.6, H * 0.45), (c, H * 0.8)], fill=PINK_DD)
    for s in (-1, 1):
        spot(d, c + s * 3.4, H * 0.41, 2.6, GILL_L)
    d.polygon([(c - 5.6, H * 0.45), (c + 5.6, H * 0.45), (c, H * 0.7)], fill=GILL_L)
    spot(d, c - 4, H * 0.36, 1.1, "#ffffff")
    for s in (-1, 1):
        for x, y, r in ((0.36, 0.2, 2.2), (0.42, 0.52, 1.5), (0.34, 0.76, 1.8), (0.2, 0.9, 1.1), (0.22, 0.14, 1.0)):
            spot(d, c + s * x * W, y * H, r, PINK_D)
            d.point((c + s * x * W, y * H - 1), fill=PINK_L)


def face(d, t, W, H):
    skin(d, t, W, H)
    d.ellipse([W * 0.16, H * 0.6, W * 0.84, H * 1.25], fill="#ffbed6")
    for s in (-1, 1):  # tan nhang va lo mui
        for x, y in ((0.36, 0.14), (0.4, 0.2), (0.32, 0.22)):
            d.point((W / 2 + s * x * W, y * H), fill=PINK_DD)
        d.point((W / 2 + s * 0.07 * W, H * 0.52), fill=PINK_DD)
        d.point((W / 2 + s * 0.07 * W - 1, H * 0.52), fill=PINK_DD)


def back(d, t, W, H):
    skin(d, t, W, H)
    c = W / 2
    for i, y in enumerate((0.2, 0.46, 0.72)):
        for s in (-1, 1):
            spot(d, c + s * (W * 0.3 - i), H * y, 2.2 - i * 0.3, PINK_DD)
            spot(d, c + s * (W * 0.3 - i), H * y, 1.0, GILL_L)


def belly(d, t, W, H):
    skin(d, t, W, H)
    d.ellipse([W * 0.12, H * 0.02, W * 0.88, H * 1.25], fill=BELLY)
    for y in (0.45, 0.62, 0.79):
        d.arc([W * 0.24, H * y - 5, W * 0.76, H * y + 3], 40, 140, fill="#f8bccc")


def toe(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ff8cb2")
    d.line([(0, 0), (W, 0)], fill=PINK_L)


# ---------------- ho kinh ----------------
def floor(d, t, img):
    c = 63.5
    d.ellipse([3, 3, 124, 124], fill=rgba("#7cd0e8"), outline=rgba("#3c8cc0"), width=3)
    d.ellipse([14, 14, 113, 113], fill=rgba("#f0d8a4"))
    cols = ("#c8a878", "#fff0c4", "#a88c74", "#e8b8a0", "#b4c4cc")
    for i in range(170):
        a, r = i * 2.39996, 48 * math.sqrt((i + 0.5) / 170)
        x, y = c + r * math.cos(a), c + r * S(a)
        s = 1 + (i * 7) % 3 * 0.7
        d.ellipse([x - s, y - s, x + s, y + s], fill=rgba(cols[(i * 3) % 5]))
    for i in range(5):  # anh sang gon tren day
        a = TAU * (i / 5 + t / 5)
        x, y = c + 30 * math.cos(a), c + 30 * S(a)
        d.arc([x - 12, y - 7, x + 12, y + 7], 200, 330, fill=rgba("#fffce8"), width=2)


p.plane("root", (0, 0.25, 0), (15.4, 15.4), img_art(128, 128, floor, True), facing="y")


def glass(seed):
    def fn(d, t, img):
        W, H = img.size
        d.rectangle([0, H - 4, W, H], fill=rgba("#8cdcf4"))
        d.line([(0, H - 1), (W, H - 1)], fill=rgba("#3c8cc0"))
        d.line([(0, H - 4), (W, H - 4)], fill=rgba("#e0fbff"))
        # mep nuoc gon song, noi lien giua cac tam
        pts = [(x, 6 + round(1.4 * S(TAU * (x / W + t)))) for x in range(W)]
        for x, y in pts:
            if (x // 3) % 3 != 2:
                d.point((x, y), fill=rgba("#c4f0ff"))
        for y in range(10, H - 5, 4):
            for x in range((y // 4) % 2 * 3, W, 6):
                d.point((x, y), fill=rgba("#a4e0f8"))
        if seed % 4 == 0:
            d.line([(5, 15), (5, 3)], fill=rgba("#ffffff"), width=2)
            d.line([(9, 9), (9, 5)], fill=rgba("#ffffff"))
        elif seed % 4 == 2:
            d.line([(W - 6, 13), (W - 6, 8)], fill=rgba("#ffffff"))
        for i in range(2):
            u = (t + seed * 0.37 + i * 0.5) % 1
            x, y = (seed * 9 + i * 13 + 6) % (W - 6) + 3, H - 7 - u * 8
            d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], outline=rgba("#d8f8ff"))
    return img_art(30, 22, fn, True)


def rim(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#9ce4f8")
    d.line([(0, 0), (W, 0)], fill="#eaffff")
    d.line([(0, H - 1), (W, H - 1)], fill="#4ca0d0")
    d.line([(W // 5, 1), (W // 2, 1)], fill="#ffffff")


R = 7.3
for i in range(8):
    a = 45 * i
    piv = (0, 4.3, 0)
    block("root", (0, 4.3, -R), (6.2, 0.6 + 0.02 * (i % 2), 0.8), "#9ce4f8", rim, rot=(0, a, 0), pivot=piv)
    p.plane("root", (0, 2.1, -R), (6.0, 4.2), glass(i), rot=(0, a, 0), pivot=(0, 2.1, 0))


def water(d, t, img):
    c = 63.5
    for i in range(3):
        r = 24 + 34 * ((t + i / 3) % 1)
        for a0 in range(0, 360, 72):
            d.arc([c - r, c - r, c + r, c + r], a0 + i * 31, a0 + i * 31 + 24, fill=rgba("#e4fbff"), width=2)


p.plane("root", (0, 2.7, 0), (13.6, 13.6), img_art(128, 128, water, True), facing="y")


# ---------------- soi, da, san ho ----------------
def stone(base, hi, lo):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        d.line([(1, 0), (max(1, W - 2), 0)], fill=hi)
        d.line([(0, H - 1), (W, H - 1)], fill=lo)
        for i in range(W * H // 14 + 1):
            d.point(((i * 5 + 2) % max(1, W), (i * 11 + 1) % max(1, H)), fill=(hi, lo)[i % 2])
    return fn


def mossy(d, t, W, H):
    stone("#9c94ac", "#c4bcd4", "#706888")(d, t, W, H)
    for x in range(0, W, 3):
        d.line([(x, 0), (x, 1 + (x * 7) % 4)], fill="#70c470")
    d.line([(0, 0), (W, 0)], fill="#a8e888")


block("root", (0, 1.6, 0.2), (7.6, 2.4, 6.4), "#9c94ac", mossy, up=stone("#88cc7c", "#b8ec98", "#5ca464"))
block("root", (0, 1.4, 0.2), (8.8, 1.9, 5.0), "#9c94ac", mossy)
block("root", (0, 1.2, 0.2), (6.0, 1.5, 7.6), "#9c94ac", mossy)
STONES = (("#f49cb0", "#ffd0dc", "#c86c88"), ("#f8d880", "#fff4bc", "#c8a050"), ("#8cb8e8", "#c4e0ff", "#5c84bc"),
          ("#b8a4e0", "#dcd0f8", "#8874b0"), ("#f4f0e8", "#ffffff", "#c0b8b0"))
for i, (x, z, s) in enumerate(((-5.6, -1.6, 1.7), (-4.3, -4.0, 1.3), (-1.9, -5.3, 1.1), (0.9, -5.6, 0.9), (5.8, -0.9, 1.4),
                               (4.6, 3.8, 1.8), (-4.8, 3.6, 1.4), (0.4, 5.7, 1.2))):
    st = STONES[i % 5]
    block("root", (x, 0.3 + s * 0.3, z), (s, s * 0.65, s * 0.85), st[0], stone(*st))
    block("root", (x, 0.3 + s * 0.35, z), (s * 0.7, s * 0.8, s * 0.6), st[0], stone(*st))


def shell(d, t, img):
    d.pieslice([0, 1, 23, 30], 180, 360, fill=rgba("#ffc8a0"), outline=rgba("#c8744c"))
    for a in (210, 240, 270, 300, 330):
        r = math.radians(a)
        d.line([(12, 15), (12 + 11 * math.cos(r), 15 + 13 * S(r))], fill=rgba("#e8946c"))
    d.ellipse([9, 10, 15, 16], fill=rgba("#fff8ff"), outline=rgba("#b8a0d0"))
    k = int((t * 3) % 3)
    d.point((10 + k, 11), fill=rgba("#ffffff"))


p.plane("root", (2.6, 1.6, -6.1), (2.6, 1.8), img_art(24, 17, shell, True))


def weed(cols, seed):
    def fn(d, t, img):
        W, H = img.size
        for i, (x0, top, col) in enumerate(cols):
            pts = []
            for j in range(9):
                u = j / 8
                x = x0 + 2.6 * u * S(TAU * (t + u * 0.8 + i * 0.3 + seed))
                pts.append((x, H - 1 - (H - top) * u))
            d.line(pts, fill=rgba(col), width=2)
            for j in range(1, 8):
                x, y = pts[j]
                s = 1 if j % 2 else -1
                d.ellipse([x + s * 1 - 2.4 + s * 1.4, y - 2, x + s * 1 + 2.4 + s * 1.4, y + 1], fill=rgba(col))
                d.point((x + s * 2, y - 1), fill=rgba("#c8ffa8"))
    return img_art(26, 44, fn, True)


G = ((7, 6, "#3ca86c"), (14, 14, "#70cc58"), (20, 22, "#2c9478"))
G2 = ((7, 16, "#2c9478"), (13, 3, "#54bc5c"), (19, 12, "#3ca86c"))
for i, (x, z, h, cols) in enumerate(((-5.4, 1.4, 8.4, G2), (5.6, 2.2, 6.8, G), (-2.6, 5.6, 9.0, G), (3.0, 5.8, 6.4, G2))):
    p.plane("root", (x, h / 2 + 0.3, z), (4.2, h), weed(cols, i * 0.23))


def coral(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ff8c5c")
    d.line([(0, 0), (W, 0)], fill="#ffd0a0")
    for y in range(2, H, 3):
        d.point((W // 2, y), fill="#ffe4c4")
        d.point((0, y), fill="#d85c3c")


for c, sz in (((-5.0, 2.8, 4.3), (0.9, 3.8, 0.9)), ((-5.8, 3.7, 4.3), (1.2, 0.7, 0.7)), ((-6.1, 4.6, 4.3), (0.7, 1.7, 0.7)),
              ((-4.2, 3.0, 4.3), (1.1, 0.7, 0.7)), ((-3.9, 3.8, 4.3), (0.7, 1.6, 0.7))):
    block("root", c, sz, "#ff8c5c", coral)


def lily(d, t, img):
    d.pieslice([1, 1, 30, 30], 310, 265, fill=rgba("#60c060"), outline=rgba("#2c7c44"))
    for a in (20, 80, 140, 200):
        r = math.radians(a)
        d.line([(15, 15), (15 + 12 * math.cos(r), 15 + 12 * S(r))], fill=rgba("#b0e884"))


p.plane("root", (-4.6, 2.95, -2.6), (3.8, 3.8), img_art(32, 32, lily), facing="y")


def lotus(d, t, img):
    for dx, h, col in ((-10, 8, "#ff9cc4"), (10, 8, "#ff9cc4"), (-6, 12, "#ffd0e2"), (6, 12, "#ffd0e2"), (0, 15, "#fff4f8")):
        x = 14 + dx * 0.55
        d.polygon([(14, 18), (x - 4, 17 - h * 0.5), (14 + dx, 17 - h), (x + 4, 17 - h * 0.5)], fill=rgba(col), outline=rgba("#c45888"))
    d.ellipse([11, 13, 17, 17], fill=rgba("#ffd840"), outline=rgba("#d89418"))


p.plane("root", (-4.6, 3.9, -2.6), (2.8, 2.0), img_art(29, 20, lotus))


# ---------------- oc sen tren mieng ho ----------------
def snail(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffe0a0")
    d.line([(0, 0), (W, 0)], fill="#fff4cc")
    d.line([(0, H - 1), (W, H - 1)], fill="#d8a864")


def whorl(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c78d8")
    c, r = (W / 2, H / 2), min(W, H) / 2
    for k, col in ((0.95, "#b8a8f4"), (0.62, "#6c54b8"), (0.32, "#d8ccff")):
        d.arc([c[0] - r * k, c[1] - r * k, c[0] + r * k, c[1] + r * k], 20, 330, fill=col, width=1)
    d.point(c, fill="#ffffff")


def snailface(d, t, img):
    for x in (1, 8):
        d.ellipse([x, 0, x + 4, 4], fill=rgba("#fff8e8"), outline=rgba("#a87840"))
        d.rectangle([x + 1, 1, x + 2, 2], fill=rgba(INK))
    d.line([(3, 5), (4, 10)], fill=rgba("#d8a864"))
    d.line([(10, 5), (9, 10)], fill=rgba("#d8a864"))


def snailgrin(d, t, img):
    for x in (1, 8):
        d.rectangle([x, 1, x + 1, 2], fill=rgba(INK))
        d.point((x, 4), fill=rgba("#ff7c98"))
        d.point((x + 1, 4), fill=rgba("#ff7c98"))
    d.arc([3, 1, 7, 5], 20, 160, fill=rgba("#8c3c20"))


p.bone("oc", (5.15, 4.6, -5.15), "root")
block("oc", (5.15, 5.0, -5.4), (1.8, 0.8, 2.4), "#ffe0a0", snail)
block("oc", (5.15, 5.7, -6.0), (1.4, 1.1, 1.0), "#ffe0a0", snail)
block("oc", (5.15, 6.35, -4.7), (1.3, 2.2, 1.6), "#8c78d8", whorl)
block("oc", (5.15, 6.35, -4.7), (1.5, 1.5, 2.2), "#8c78d8", whorl)
block("oc", (5.15, 6.35, -4.7), (2.1, 1.4, 1.4), "#8c78d8", whorl)
p.plane("oc", (5.15, 6.75, -6.2), (1.8, 1.5), img_art(13, 11, snailface))
p.plane("oc", (5.15, 5.65, -6.53), (1.4, 0.9), img_art(11, 7, snailgrin))

# ---------------- than ----------------
p.bone("bo", (0, 2.8, 0), "root")
p.bone("than", (0, 6.0, 0.4), "bo")
block("than", (0, 6.2, 0.4), (5.0, 4.8, 4.6), PINK, skin, north=belly, south=back)
block("than", (0, 5.8, 0.4), (5.8, 3.4, 3.8), PINK, skin, north=belly, south=back)
block("than", (0, 6.6, 0.4), (4.2, 5.4, 3.8), PINK, skin, north=belly, south=back)


def dorsal(d, t, img):
    W, H = img.size
    pts = [(0, H)]
    for x in range(0, W, 2):
        u = x / (W - 1)
        pts.append((x, H - 2 - (H - 4) * S(math.pi * (0.08 + 0.84 * u)) ** 0.6 + 1.3 * S(TAU * (t + u * 2))))
    pts.append((W - 1, H))
    d.polygon(pts, fill=rgba(GILL_L), outline=rgba(GILL_D))
    for x in range(3, W - 2, 4):
        d.line([(x, H - 1), (x - 2, H * 0.45)], fill=rgba(GILL))


# vay lung doc song lung (nhin ngang va sau)
p.plane("than", (0, 6.0, 3.0), (2.2, 5.0), img_art(16, 36, lambda d, t, img: img.paste(
    img_art(36, 16, dorsal)(t).transpose(Image.ROTATE_270)), True), facing="x")


def scarf(d, t, img):
    for i in range(9):
        x = 2 + i * 4.4
        y = 3 + 4 * S(math.pi * i / 8)
        col = ("#58d0e8", "#ffffff", "#ffd850")[i % 3]
        d.ellipse([x - 2.2, y - 2.2, x + 2.2, y + 2.2], fill=rgba(col), outline=rgba("#2c6c90"))
        d.point((x - 1, y - 1), fill=rgba("#ffffff"))
    d.polygon([(20, 7), (23, 10), (20, 14), (17, 10)], fill=rgba("#c87cf0"), outline=rgba("#6c2c9c"))
    d.point((19, 9), fill=rgba("#ffffff"))


p.plane("than", (0, 7.45, -2.0), (4.8, 1.8), img_art(40, 15, scarf))

# ---------------- chan ----------------
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 2.8, 7.2, -1.0), "than")
    block(a, (s * 3.2, 6.4, -1.3), (1.4, 2.6, 1.4), PINK, skin)
    block(a, (s * 3.35, 5.1, -1.8), (1.9, 0.9, 1.7), PINK, skin)
    for dx in (-0.66, 0, 0.66):
        block(a, (s * 3.35 + dx, 4.9, -2.9 - (0.2 if dx == 0 else 0)), (0.48, 0.5, 0.7), "#ff8cb2", toe)
    g = p.bone(f"leg_{n}", (s * 2.4, 4.8, 0), "bo")
    block(g, (s * 2.75, 4.3, -0.5), (2.0, 2.2, 2.8), PINK, skin)
    block(g, (s * 3.0, 3.3, -2.3), (2.1, 0.95, 1.7), PINK, skin)
    for dx in (-0.72, 0, 0.72):
        block(g, (s * 3.0 + dx, 3.12, -3.35 - (0.2 if dx == 0 else 0)), (0.52, 0.56, 0.6), "#ff8cb2", toe)

# ---------------- duoi ----------------
p.bone("tail", (0, 4.8, 2.4), "bo")
block("tail", (0.3, 4.8, 3.4), (2.8, 3.0, 2.2), PINK, skin, up=skin_top)
block("tail", (2.1, 4.9, 4.2), (2.4, 2.5, 2.1), PINK, skin, up=skin_top)
p.bone("tail2", (3.1, 5.0, 4.2), "tail")
block("tail2", (4.0, 5.4, 4.0), (1.8, 1.9, 1.6), PINK, skin)
block("tail2", (5.2, 6.1, 3.5), (1.5, 1.6, 1.3), PINK, skin)


def tailfin(d, t, img):
    """Vay duoi xu: goc o ben phai anh (nhin tu truoc +x nam ben trai)."""
    W, H = img.size
    w = lambda i: 1.4 * S(TAU * (t + i * 0.17))
    pts = [(44, 26), (36, 12 + w(0)), (27, 6 + w(1)), (16, 3 + w(2)), (6, 6 + w(3)), (2, 13 + w(4)),
           (5, 21 + w(5)), (12, 27 + w(6)), (24, 31 + w(7)), (36, 32)]
    d.polygon(pts, fill=rgba("#ffd4e4"), outline=rgba(GILL))
    for x, y in ((8, 9), (17, 6), (27, 9), (6, 18), (13, 25), (24, 29)):
        d.line([(34, 22), (x, y + w(x // 5))], fill=rgba(GILL))
        d.point((x, y + w(x // 5)), fill=rgba("#fff0f6"))
    d.polygon([(44, 22), (30, 17), (17, 14), (13, 16), (18, 20), (32, 25), (44, 28)], fill=rgba(PINK), outline=rgba(PINK_DD))


p.plane("tail2", (6.5, 7.0, 3.0), (6.4, 5.0), img_art(46, 36, tailfin, True))

# ---------------- dau ----------------
p.bone("head", (0, 9.0, 0), "than")
HY = 11.4
block("head", (0, HY, -0.4), (9.4, 5.2, 5.8), PINK, skin, up=skin_top, north=face, south=head_back)
block("head", (0, HY - 0.2, -0.4), (10.4, 3.6, 4.8), PINK, skin, up=skin_top, south=head_back)
block("head", (0, HY + 0.1, -0.4), (7.8, 6.2, 5.0), PINK, skin, up=skin_top, south=head_back)
block("head", (0, HY + 0.3, -0.4), (5.8, 6.8, 4.0), PINK, skin, up=skin_top, south=head_back)
FZ = -3.32

for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.85, 12.0, FZ - 0.05), "head")
    p.plane(f"eye_{n}", (s * 2.85, 12.0, FZ - 0.08), (2.0, 2.2), eye("#5c2070", "#d878d0", INK), glow=True)
    p.bone(f"lid_{n}", (s * 2.85, 12.0, FZ - 0.1), "head")
    p.plane(f"lid_{n}", (s * 2.85, 12.0, FZ - 0.13), (2.2, 2.4), lid(INK))

    def blush(d, t, img):
        d.ellipse([0, 0, 13, 7], fill=rgba("#ff6c9c"))
        for x in (3, 6, 9):
            d.line([(x, 5), (x + 2, 2)], fill=rgba("#ffc0d4"))
    p.plane("head", (s * 3.75, 10.3, FZ - 0.05), (1.6, 0.95), img_art(14, 8, blush))


def smile(d, t, img):
    d.line([(1, 1), (3, 4), (8, 7), (15, 9), (20, 9), (27, 9), (32, 9), (39, 7), (44, 4), (46, 1)], fill=rgba(INK), width=2)
    d.line([(0, 3), (3, 1)], fill=rgba(INK))
    d.line([(47, 3), (44, 1)], fill=rgba(INK))
    d.pieslice([19, 4, 28, 14], 10, 170, fill=rgba("#f4507c"), outline=rgba(INK))


p.bone("mo", (0, 10.2, FZ), "head")
p.plane("mo", (0, 10.0, FZ - 0.07), (5.2, 1.7), img_art(48, 16, smile))


def gape(d, t, img):
    d.pieslice([1, -13, 38, 19], 0, 180, fill=rgba("#8c1c48"), outline=rgba(INK), width=2)
    d.ellipse([11, 11, 28, 21], fill=rgba("#ff7c9c"))
    d.line([(19, 12), (19, 18)], fill=rgba("#e0507c"))
    d.line([(1, 3), (38, 3)], fill=rgba(INK), width=2)


p.bone("mo_ha", (0, 10.3, FZ), "head")
p.plane("mo_ha", (0, 9.75, FZ - 0.09), (4.4, 2.3), img_art(40, 21, gape))


def flower(d, t, img):
    k = 0.08 * S(TAU * t)
    for i in range(5):
        a = TAU * i / 5 - TAU / 4 + k
        x, y = 12 + 6.5 * math.cos(a), 12 + 6.5 * S(a)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=rgba("#ffffff"), outline=rgba("#d0789c"))
    d.ellipse([8, 8, 16, 16], fill=rgba("#ffd438"), outline=rgba("#d89010"))
    d.point((10, 10), fill=rgba("#fff8c0"))


p.plane("head", (-2.7, 14.5, -2.6), (2.5, 2.5), img_art(25, 25, flower, True), glow=True)

# vay dinh dau (nhin ngang / sau)
p.plane("head", (0, 15.35, 0.2), (4.6, 1.9), img_art(36, 15, dorsal, True), facing="x")


# ---------------- mang xu ----------------
def frill(ang, side, seed):
    """Canh mang: cuong cong tu goc ra ngoai theo goc ang, hai ben la tua xu rung rinh."""
    def fn(d, t, img):
        a = math.radians(ang)
        x0, y0 = 4, 24 + (6 if ang > 15 else -5 if ang < -5 else 0)
        L = 34
        spine = [(x0 + L * u * math.cos(a), y0 - L * u * S(a) - 2.5 * S(math.pi * u) * (1 if ang >= 0 else -1) +
                  1.2 * u * S(TAU * (t + seed))) for u in (i / 8 for i in range(9))]
        for i in range(1, 9):
            x, y = spine[i]
            ln = 8.5 - abs(i - 4.5) * 0.7
            for s in (-1, 1):
                b = a + s * 1.15 - s * 0.12 * i / 8 + 0.14 * S(TAU * (t + i * 0.13 + seed))
                tip = (x + ln * math.cos(b), y - ln * S(b))
                d.line([(x, y), tip], fill=rgba(GILL_D), width=3)
                d.line([(x, y), tip], fill=rgba(GILL), width=2)
                d.ellipse([tip[0] - 1.5, tip[1] - 1.5, tip[0] + 1.5, tip[1] + 1.5], fill=rgba(GILL_L))
        d.line(spine, fill=rgba(GILL_D), width=5)
        d.line(spine, fill=rgba("#ff6c98"), width=3)
        d.line(spine[:6], fill=rgba(PINK), width=2)
        x, y = spine[-1]
        d.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=rgba(GILL_L), outline=rgba(GILL_D))
        if side > 0:  # +x nam ben trai anh khi nhin tu truoc
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return img_art(48, 48, fn, True)


def stalk(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ff6c98")
    d.line([(0, 0), (W, 0)], fill=GILL_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GILL_D)
    for x in range(1, W, 3):
        d.point((x, H // 2), fill=GILL)


# (goc, y goc, z, buoc y)
GILLS = ((44, 13.2, -0.3, 0.75), (6, 11.5, 0.4, 0.1), (-30, 9.8, -0.1, -0.5))
for s, n in ((1, "l"), (-1, "r")):
    for i, (ang, y, z, dy) in enumerate(GILLS):
        g = p.bone(f"ear_{n}{i}", (s * 4.6, y, z), "head")
        x0 = 4.6 if i == 1 else 4.4 if i == 0 else 4.5
        block(g, (s * (x0 + 0.7), y + dy * 0.3, z), (1.7, 1.05, 1.0), "#ff6c98", stalk)
        block(g, (s * (x0 + 1.9), y + dy * 1.4, z), (1.3, 0.8, 0.75), "#ff6c98", stalk)
        cy = y + (1.2 if i == 0 else -0.9 if i == 2 else 0)
        p.plane(g, (s * (x0 + 2.0), cy, z - 0.55), (4.8, 4.8), frill(ang, s, i * 0.21 + (s < 0) * 0.4))
        # tua xu vuot ra sau: thay duoc khi nhin ngang (tam x: canh trai anh mat dong la -z)
        p.plane(g, (s * (x0 + 1.25 + 0.1 * i), cy - 0.1, z + 1.7), (4.0, 4.0), frill(ang * 0.8, -1, i * 0.21 + 0.5), facing="x")


# ---------------- hieu ung ----------------
def bubble(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(196, 240, 255, 150), outline=(70, 164, 224, 255))
    if r >= 2:
        d.ellipse([x - r * 0.55, y - r * 0.55, x - r * 0.05, y - r * 0.05], fill=(255, 255, 255, 255))
        d.arc([x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7], 20, 70, fill=(255, 255, 255, 255))


def column(seed, n=5):
    def fn(d, t, img):
        W, H = img.size
        for i in range(n):
            u = (t + i / n + seed + 0.07 * (i % 3)) % 1
            x = W / 2 + ((i * 7 + int(seed * 10)) % 11 - 5) * 1.5 + 2.2 * S(TAU * (u * 2 + i * 0.3))
            y = H - 6 - u * (H - 12)
            r = (1.6 + (i * 5 % 3) * 1.1) * min(1, u * 5, (1 - u) * 5)
            if r > 0.8:
                bubble(d, x, y, r)
    return img_art(28, 64, fn, True)


p.bone("float_bong_a", (-7.6, 10, 2.0), "root")
p.plane("float_bong_a", (-7.6, 9.5, 2.0), (4.0, 9.2), column(0.0), glow=True)
p.bone("float_bong_b", (7.8, 12, 1.0), "root")
p.plane("float_bong_b", (7.8, 13.0, 1.0), (4.0, 9.2), column(0.43), glow=True)


def one(d, t, img):
    bubble(d, 12, 12, 9.5 + 0.8 * S(TAU * 2 * t))


p.bone("float_to", (6.4, 8.6, -4.6), "root")
p.plane("float_to", (6.4, 8.6, -4.6), (3.0, 3.0), img_art(25, 25, one, True), glow=True)
p.bone("float_no", (6.8, 16.4, -4.2), "root")


def popfx(d, t, img):
    k = 5 + 2 * S(TAU * 2 * t)
    for i in range(8):
        a = TAU * i / 8
        d.line([(16 + k * math.cos(a), 16 + k * S(a)), (16 + (k + 6) * math.cos(a), 16 + (k + 6) * S(a))],
               fill=rgba("#ffffff" if i % 2 else "#7cd4f8"), width=2)


p.plane("float_no", (6.8, 16.4, -4.2), (3.4, 3.4), img_art(32, 32, popfx, True), glow=True)

# bong bong mui khi ngu
p.bone("phong", (0.6, 10.4, FZ - 0.3), "head")


def nose(d, t, img):
    bubble(d, 12, 12, 10.5)


p.plane("phong", (1.5, 9.1, FZ - 0.6), (2.8, 2.8), img_art(25, 25, nose), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 130, 255))


for s, n in ((1, "a"), (-1, "b")):
    p.bone(f"float_tim_{n}", (s * 5.6, 17.4, -2), "root")
    p.plane(f"float_tim_{n}", (s * 5.6, 17.4, -2), (3.8, 3.3), img_art(16, 14, heart, True), glow=True)


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (70, 30, 100, 255)), (0, (230, 248, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_zz", (-6.0, 17.2, -2.5), "root")
p.plane("float_zz", (-6.0, 17.2, -2.5), (4.4, 4.4), img_art(18, 18, zzz, True), glow=True)


def splash(d, t, img):
    for i in range(22):
        u = (t * 2 + i * 0.618) % 1
        side = -1 if i % 2 else 1
        x = 64 + side * (24 + 30 * u + (i % 4) * 3)
        y = 58 - 46 * S(math.pi * u * 0.85) * (0.6 + (i % 3) * 0.2) - (i % 5)
        r = 3.4 - 2 * u
        d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 248, 255, 255), outline=(56, 156, 220, 255))


p.bone("float_toe", (0, 4, -7.6), "root")
p.plane("float_toe", (0, 6.4, -7.7), (18, 9), img_art(128, 64, splash, True), glow=True)

for i, c in enumerate(((-7.2, 15.8, -1), (6.6, 6.8, 3.6), (3.8, 17.6, 1.0))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.6, 1.6), twinkle(("#ffffff", "#bff0ff", "#fff2a8")[i]), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


GILLB = tuple(f"ear_{n}{i}" for n in "lr" for i in range(3))
BONES = ("root", "bo", "than", "body", "head", "mo", "mo_ha", "arm_l", "arm_r", "leg_l", "leg_r", "tail", "tail2", "phong", "oc") + GILLB
FX = ("float_to", "float_no", "float_tim_a", "float_tim_b", "float_zz", "float_toe")


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "mo", "scale", lambda k: HIDE if on(k) else SHOW)
    p.animate(anim, "mo_ha", "scale", lambda k: SHOW if on(k) else HIDE)


def gills(anim, amp, beat, droop=0.0, back=0.0):
    """Mang rung bang tinh tien nho (xoay nho bi lam tron 22.5 do)."""
    for n, s in (("l", 1), ("r", -1)):
        for i in range(3):
            p.animate(anim, f"ear_{n}{i}", "position",
                      lambda k, s=s, i=i: (-s * amp * 0.7 * S(TAU * beat * k - i), amp * S(TAU * beat * k - i * 1.3) - droop, back))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in FX:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "phong", "scale", lambda k: HIDE)
    p.animate(anim, "arm_r", "scale", lambda k: SHOW)
    talk(anim, lambda k: False)
    gills(anim, 0.2, 2)
    p.animate(anim, "than", "position", lambda k: (0, 0.2 * S(TAU * 2 * k), 0))
    p.animate(anim, "head", "position", lambda k: (0, 0.15 * S(TAU * 2 * k - 0.8), 0))
    p.animate(anim, "tail2", "position", lambda k: (0, 0.3 * S(TAU * 2 * k), 0.5 * S(TAU * 2 * k - 1)))
    p.animate(anim, "float_bong_a", "position", lambda k: (0, 0.4 * S(TAU * k), 0))
    p.animate(anim, "float_bong_b", "position", lambda k: (0, 0.4 * S(TAU * k + 2), 0))
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 3)), 0))

# cho: nghieng dau ngo nghinh; mot bong bong troi tu mang len dinh roi vo, giat minh ha mieng
p.animate("idle", "head", "rotation", lambda k: (0, 0, 22.5 if 0.1 < k < 0.3 else 0))
rise = lambda k: min(1.0, max(0.0, (k - 0.4) / 0.34))
p.animate("idle", "float_to", "scale", pop(0.38, 0.76))
# keyframe x bi dao dau
p.animate("idle", "float_to", "position", lambda k: (-(0.4 * rise(k) + 0.7 * S(TAU * 2 * rise(k))), 7.8 * rise(k), 0.4 * rise(k)))
p.animate("idle", "float_no", "scale", pop(0.72, 0.84))
talk("idle", lambda k: 0.74 < k < 0.86)
blink("idle", lambda k: 0.14 < k < 0.28 or 0.92 < k < 0.96)
p.animate("idle", "arm_r", "position", lambda k: (0, 0.4 * win(k, 0.85, 1.0) * S(TAU * 8 * k), 0))

# bay: boi vot len khoi mieng ho, chan quay, mang xuoi ve sau
p.animate("fly", "bo", "position", lambda k: (0, 2.4 + 0.7 * S(TAU * 2 * k), 0))
p.animate("fly", "head", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "arm_l", "rotation", lambda k: (-45 - 22.5 * S(TAU * 3 * k), 0, 22.5))
p.animate("fly", "arm_r", "rotation", lambda k: (-45 + 22.5 * S(TAU * 3 * k), 0, -22.5))
p.animate("fly", "leg_l", "position", lambda k: (0, 0.3 * S(TAU * 3 * k), 0.6 + 0.5 * S(TAU * 3 * k)))
p.animate("fly", "leg_r", "position", lambda k: (0, -0.3 * S(TAU * 3 * k), 0.6 - 0.5 * S(TAU * 3 * k)))
p.animate("fly", "tail", "rotation", lambda k: (0, 22.5 * round(S(TAU * 3 * k)), 0))
p.animate("fly", "tail2", "position", lambda k: (0, 0.5 * S(TAU * 3 * k), 0.7 * S(TAU * 3 * k - 1)))
gills("fly", 0.35, 4, back=0.3)
talk("fly", lambda k: True)
p.animate("fly", "float_toe", "scale", lambda k: (0.6, 0.6, 0.6))
p.animate("fly", "float_toe", "position", lambda k: (0, -1.0, 0))

# vui: nhay vot khoi ho, xoay mot vong, nuoc ban, tim bay
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.8)))
p.animate("happy", "bo", "position", lambda k: (0, 5.0 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.2) / 0.55)), 0))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, 112.5 * win(k, 0.12, 0.9)))
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, -112.5 * win(k, 0.12, 0.9)))
p.animate("happy", "tail", "rotation", lambda k: (0, 22.5 * round(S(TAU * 3 * k)), 0))
gills("happy", 0.55, 4)
talk("happy", lambda k: 0.1 < k < 0.9)
blink("happy", lambda k: 0.2 < k < 0.8)
p.animate("happy", "float_toe", "scale", pop(0.08, 0.96))
p.animate("happy", "float_tim_a", "scale", pop(0.25, 0.95))
p.animate("happy", "float_tim_b", "scale", pop(0.4, 0.95))
p.animate("happy", "float_tim_a", "position", lambda k: (0, 1.6 * k, 0))
p.animate("happy", "float_tim_b", "position", lambda k: (0, 1.6 * k, 0))
p.animate("happy", "float_bong_a", "position", lambda k: (0, 3.0 * air(k), 0))
p.animate("happy", "float_bong_b", "position", lambda k: (0, 3.0 * air(k), 0))
p.animate("happy", "oc", "position", lambda k: (0, 1.2 * abs(S(TAU * 2 * k)), 0))

# chao: gio tay vay, nghieng dau, nhay mat trai, ha mieng cuoi, tha tim
hi = lambda k: win(k, 0.08, 0.92)
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, -(90 + 22.5 * (int(k * 16) % 2)) * (1 if hi(k) > 0.5 else 0)))
p.animate("greet", "arm_r", "position", lambda k: (0.7 * hi(k), 0.1 * hi(k), -2.6 * hi(k)))
p.animate("greet", "arm_r", "scale", lambda k: (1 + 0.35 * hi(k),) * 3)
p.animate("greet", "head", "rotation", lambda k: (0, 0, -22.5 if 0.2 < k < 0.8 else 0))
talk("greet", lambda k: 0.14 < k < 0.86)
gills("greet", 0.45, 3)
for n in ("l", "r"):
    p.animate("greet", f"eye_{n}", "scale", lambda k, n=n: HIDE if n == "r" and 0.35 < k < 0.7 else SHOW)
    p.animate("greet", f"lid_{n}", "scale", lambda k, n=n: SHOW if n == "r" and 0.35 < k < 0.7 else HIDE)
p.animate("greet", "float_tim_a", "scale", pop(0.3, 0.95))
p.animate("greet", "float_tim_a", "position", lambda k: (0, 1.5 * k, 0))
p.animate("greet", "float_to", "scale", pop(0.45, 0.95))
p.animate("greet", "float_to", "position", lambda k: (0, 5.0 * max(0.0, k - 0.45), 0))

# ngu: cui dau, mang ru xuong, bong bong mui phap phong, duoi yen
p.animate("sleep", "head", "position", lambda k: (0, -0.5 + 0.15 * S(TAU * k), -0.2))
p.animate("sleep", "head", "rotation", lambda k: (0, 0, 22.5))
p.animate("sleep", "than", "position", lambda k: (0, 0.15 * S(TAU * k), 0))
gills("sleep", 0.1, 1, droop=0.35)
p.animate("sleep", "tail2", "position", lambda k: (0, -0.2 + 0.1 * S(TAU * k), 0))
blink("sleep", lambda k: True)
p.animate("sleep", "phong", "scale", lambda k: (0.55 + 0.45 * S(math.pi * ((k * 2) % 1)),) * 3)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "pop", "ascend"
p.save()

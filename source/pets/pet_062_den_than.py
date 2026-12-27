"""Den Than Tham Bay (su thi): than khoi nho mau ngoc doi khan xep chui ra tu den vang,
ngoi tren tham bay hoa van gon song; ngoc quay quanh, dong xu vang, ngu thi rut vao den."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, feather

p = Pet(62, "den_than", "Den Than Tham Bay", "[su thi] do vat",
        "Than khoi ngoc bich doi khan xep chui ra tu den vang, ngoi tham bay gon song, tha mua xu vang")

TEAL, TEAL_L, TEAL_D = "#3ccfd6", "#90f0ec", "#1e96b0"
GOLD, GOLD_L, GOLD_D = "#f4b428", "#ffe880", "#b87410"
VIOLET, VIOLET_L, VIOLET_D = "#7838c4", "#a868ec", "#502090"
RED, RED_D = "#b8243c", "#80142c"
CREAM = "#fff2d8"
INK = "#14304c"


def teal(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=TEAL)
    d.rectangle([0, 0, W, max(0, H // 5)], fill="#56dce0")
    rnd = random.Random(W * 13 + H)
    for _ in range(max(1, W * H // 60)):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill=TEAL_L if rnd.random() < 0.6 else "#2cb4c4")


def violet(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=VIOLET)
    d.line([(0, 0), (W, 0)], fill=VIOLET_L)
    for x in range(2, W - 1, 5):
        d.point((x, H // 2), fill=GOLD_L)
    if H > 5:
        d.line([(0, H - 2), (W, H - 2)], fill=GOLD)


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.rectangle([0, 0, W, max(0, H // 4)], fill="#ffd048")
    if min(W, H) >= 6:
        x = int((t * 2 % 1) * (W + H + 12)) - H - 6
        d.line([(x, H), (x + H, 0)], fill=GOLD_L, width=2)
        d.line([(1, 1), (W // 3, 1)], fill="#fff6b8")
    d.line([(0, H - 1), (W, H - 1)], fill="#d89018")


gold.animated = True


def engraved(d, t, W, H):
    gold(d, t, W, H)
    if min(W, H) < 8:
        return
    y = H // 2
    d.line([(0, y - 4), (W, y - 4)], fill=GOLD_D)
    d.line([(0, y + 4), (W, y + 4)], fill=GOLD_D)
    for i, x in enumerate(range(4, W - 2, 9)):
        col = ("#e8243c", "#20b8d8", "#38c868")[i % 3]
        d.polygon([(x, y - 2), (x + 2, y), (x, y + 2), (x - 2, y)], fill=col, outline=GOLD_D)
        d.point((x - 1, y - 1), fill="#ffffff")
        d.arc([x + 2, y - 2, x + 7, y + 2], 0, 180, fill=GOLD_L)


engraved.animated = True


def block(bone, c, sz, color, fn, north=None, up=None, south=None, rot=None, pivot=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), south or north or fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    kw = {}
    if rot:
        kw = {"rot": rot, "pivot": pivot or c}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow, **kw)


# ---------------- tham bay: 5 dai theo chieu ngang de gon song ----------------
SW = 3.4


def rug(i):
    def fn(d, t, W, H):
        full = W * 5
        ox = -i * W
        d.rectangle([0, 0, W, H], fill=RED)
        for off, col in ((0, GOLD), (2, "#203c8c"), (5, GOLD_L)):
            d.rectangle([ox + off, off, ox + full - 1 - off, H - 1 - off], outline=col)
        d.rectangle([ox + 3, 3, ox + full - 4, H - 4], outline="#203c8c")
        cx, cy = ox + full // 2, H // 2
        for r, col in ((17, GOLD), (14, "#203c8c"), (10, "#20a8b8"), (6, GOLD_L), (3, RED_D)):
            d.polygon([(cx - r * 1.5, cy), (cx, cy - r), (cx + r * 1.5, cy), (cx, cy + r)], fill=col)
        for gx in (full // 7, full - full // 7):
            for gy in (H // 4, H - H // 4):
                x = ox + gx
                d.polygon([(x - 4, gy), (x, gy - 4), (x + 4, gy), (x, gy + 4)], fill=GOLD, outline=RED_D)
                d.point((x, gy), fill="#40e0e8")
        for x in range(9, full - 8, 6):
            d.point((ox + x, 8), fill=GOLD_L)
            d.point((ox + x, H - 9), fill=GOLD_L)
    return fn


def rug_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#203c8c")
    d.line([(0, 0), (W, 0)], fill=GOLD)


def under(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED_D)
    for x in range(2, W, 5):
        d.line([(x, 0), (x, H)], fill=RED)


def tassel(t):
    img = Image.new("RGBA", (8, 12))
    d = ImageDraw.Draw(img)
    sw = round(S(TAU * t * 3))
    d.ellipse([2, 0, 5, 3], fill=(255, 232, 128, 255), outline=(184, 116, 16, 255))
    for k, x in enumerate((1, 3, 5)):
        d.line([(3, 3), (x + sw + (k - 1) // 1, 11)], fill=(244, 180, 40, 255), width=1)
        d.point((x + sw + (k - 1), 11), fill=(255, 232, 128, 255))
    d.line([(4, 3), (4 + sw, 10)], fill=(232, 36, 60, 255))
    return img


tassel.animated = True
for i in range(5):
    x = (i - 2) * SW
    b = p.bone(f"float_tham{i}", (x, 2.0, 0), "root")
    block(b, (x, 2.0, 0), (SW, 0.6, 13.0), RED, rug_side, up=rug(i))
    p.box(b, (x, 1.68, 0), (SW - 0.1, 0.1, 12.8), RED_D, art={"down": draw(14, 52, under)})
    if i in (0, 4):
        sx = -1 if i == 0 else 1
        for z in (-6.3, -2.1, 2.1, 6.3):
            p.plane(b, (x + sx * 2.1, 1.2, z), (1.4, 2.1), tassel)

# ---------------- den vang ----------------
LY = 2.3
for y, h, w in ((2.75, 0.9, 6.2), (3.55, 0.8, 4.0)):
    for a, c in ((w, w * 0.6), (w * 0.6, w), (w * 0.86, w * 0.86)):
        block("root", (0, y + c * 0.002, 0), (a, h, c), GOLD, gold)
for i, (w, h, dp) in enumerate(((11.4, 2.6, 4.6), (10.0, 3.6, 5.6), (7.6, 4.4, 5.6), (7.6, 2.6, 7.4), (9.2, 3.2, 6.8))):
    block("root", (0, 5.9 + 0.012 * i, 0), (w, h, dp), GOLD, gold, north=engraved if i in (3, 4) else None)
for w, dp, y in ((6.4, 4.4, 8.25), (4.4, 6.0, 8.27), (5.6, 5.6, 8.29)):
    block("root", (0, y, 0), (w, 0.7, dp), GOLD, engraved if False else gold)
block("root", (0, 8.75, 0), (3.6, 0.5, 3.6), "#3a1c5c", lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill="#3a1c5c"), d.rectangle([1, 1, max(1, W - 2), max(1, H - 2)], fill="#8848d0")))

# voi den (ben -x) cong len
for x, y, w, h in ((-6.4, 5.6, 2.6, 2.4), (-8.0, 6.2, 2.2, 1.9), (-9.3, 7.1, 1.8, 1.7), (-10.1, 8.3, 1.5, 1.7)):
    block("root", (x, y, 0), (w, h, w * 0.85), GOLD, gold)
block("root", (-10.45, 9.4, 0), (2.1, 0.7, 2.1), GOLD_D, gold)
# quai cam (ben +x)
for x, y, w, h in ((6.4, 7.2, 2.6, 1.1), (8.2, 7.7, 1.8, 1.1), (9.2, 6.7, 1.1, 2.0), (8.8, 5.1, 1.2, 1.9), (7.4, 4.4, 2.4, 1.0)):
    block("root", (x, y, 0), (w, h, 1.3), GOLD, gold)


# nap den mo dung sau
def lidtop(d, t, W, H):
    gold(d, t, W, H)
    if min(W, H) < 10:
        return
    d.ellipse([2, 2, W - 3, H - 3], outline=GOLD_D)
    d.ellipse([W // 2 - 3, H // 2 - 3, W // 2 + 3, H // 2 + 3], fill="#e8243c", outline=GOLD_D)


p.bone("nap", (0, 8.6, 3.0), "root")
block("nap", (0, 10.6, 3.9), (4.6, 4.2, 0.8), GOLD, gold, north=lidtop, rot=(22.5, 0, 0), pivot=(0, 8.6, 3.0))
block("nap", (0, 10.6, 4.55), (1.4, 1.4, 1.0), "#e8243c", lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill="#e8243c"), d.rectangle([1, 1, 2, 2], fill="#ff9098")),
      rot=(22.5, 0, 0), pivot=(0, 8.6, 3.0))

# ---------------- than khoi ----------------
p.groups["body"]["origin"] = [0, 9.0, 0]


def smoke(t):
    img = Image.new("RGBA", (30, 28))
    d = ImageDraw.Draw(img)
    for i in range(16):
        u = (i / 16 + t * 2) % 1
        a = TAU * (u * 1.6 + i * 0.13)
        x = 15 + (2 + 10 * u) * math.cos(a)
        y = 26 - 22 * u
        r = 1.5 + 3.4 * S(math.pi * u)
        col = (168, 104, 236) if i % 2 else (90, 220, 228)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(170 * (1 - u * 0.6)),))
    return img


smoke.animated = True
p.bone("float_khoi", (0, 10.5, 2.4), "body")
p.plane("float_khoi", (0, 10.6, 2.4), (10.5, 9.8), smoke, glow=True)

for i, (x, y, w, r) in enumerate(((0.0, 9.5, 2.0, 0), (0.45, 9.0, 1.5, 45), (-0.2, 10.0, 3.0, 22.5))):
    b = p.bone(f"float_duoi{i}", (x, y, -0.2), "body")
    block(b, (x, y, -0.2), (w, 1.1, w), TEAL, teal, rot=(0, r, 0) if r else None, glow=True)


def chest(d, t, W, H):
    teal(d, t, W, H)
    d.polygon([(0, 0), (W // 3, 0), (W // 2 - 2, H), (0, H)], fill=VIOLET)
    d.polygon([(W - 1, 0), (W - W // 3, 0), (W // 2 + 2, H), (W - 1, H)], fill=VIOLET)
    d.line([(W // 3, 0), (W // 2 - 2, H)], fill=GOLD_L)
    d.line([(W - W // 3, 0), (W // 2 + 2, H)], fill=GOLD_L)
    if H >= 8:
        d.ellipse([W // 2 - 2, 2, W // 2 + 2, 6], fill="#e8243c", outline=GOLD)


block("body", (0, 11.7, 0), (5.6, 2.6, 3.8), TEAL, teal, north=chest, south=violet)
block("body", (0, 10.75, 0), (4.6, 1.2, 3.4), "#e8243c",
      lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill="#d8304c"), d.line([(0, H // 2), (W, H // 2)], fill=GOLD_L), d.line([(0, 0), (W, 0)], fill="#f86078")))
for x in (-2.9, 2.9):
    block("body", (x, 12.6, 0), (1.6, 1.0, 3.0), VIOLET, violet)

# tay
for s, n in ((1, "l"), (-1, "r")):
    arm = p.bone(f"arm_{n}", (s * 3.0, 12.4, 0), "body")
    block(arm, (s * 3.8, 11.7, -0.3), (1.7, 1.9, 1.8), TEAL, teal)
    block(arm, (s * 4.3, 10.6, -1.2), (1.55, 1.55, 1.9), TEAL, teal)
    block(arm, (s * 3.9, 10.45, -2.3), (1.9, 1.9, 0.8), GOLD, gold)
    block(arm, (s * 3.2, 10.4, -3.3), (1.7, 1.6, 1.5), TEAL, teal)
vay = p.bone("float_vay", (3.0, 12.4, 0), "body")
for x, y, z, sz in ((4.0, 12.6, -0.6, 1.8), (5.3, 13.4, -1.0, 1.7), (6.1, 14.7, -1.2, 1.5)):
    block(vay, (x, y, z), (sz, sz, sz), TEAL, teal)
block(vay, (6.4, 15.9, -1.2), (1.9, 0.8, 1.9), GOLD, gold)
block(vay, (6.5, 17.2, -1.2), (2.2, 2.0, 1.4), TEAL, teal)

# dau
p.bone("head", (0, 13.2, 0), "body")
HY = 16.2
for i, (w, h, dp) in enumerate(((8.8, 4.4, 4.8), (7.6, 6.4, 4.8), (7.6, 4.8, 6.0), (5.6, 6.8, 5.0))):
    block("head", (0, HY + 0.012 * i, 0), (w, h, dp), TEAL, teal)
block("head", (0, HY - 0.1, -0.05), (7.0, 5.6, 6.4), TEAL, teal)
FZ = -3.25
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.95, 16.3, FZ - 0.03), "head")
    p.plane(f"eye_{n}", (s * 1.95, 16.3, FZ - 0.06), (2.1, 2.5), eye("#c87810", "#ffd848", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.95, 16.3, FZ - 0.08), "head")
    p.plane(f"lid_{n}", (s * 1.95, 16.3, FZ - 0.11), (2.2, 2.55), lid(INK))


def brows(t):
    img = Image.new("RGBA", (24, 4))
    d = ImageDraw.Draw(img)
    for x0, x1 in ((2, 7), (16, 21)):
        d.arc([x0, 0, x1, 5], 200, 340, fill=(20, 72, 110, 255))
    return img


p.plane("head", (0, 17.95, FZ - 0.05), (6.6, 1.1), brows)


def blush(t):
    img = Image.new("RGBA", (8, 5))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 7, 4], fill=(255, 124, 160, 215))
    d.point((2, 1), fill=(255, 210, 224, 255))
    return img


for s in (1, -1):
    p.plane("head", (s * 2.75, 14.6, FZ - 0.05), (1.4, 0.9), blush)


def smile(t):
    img = Image.new("RGBA", (10, 6))
    d = ImageDraw.Draw(img)
    d.polygon([(1, 1), (8, 1), (6, 4), (3, 4)], fill=(120, 24, 60, 255))
    d.line([(3, 1), (6, 1)], fill=(255, 255, 255, 255))
    d.line([(4, 3), (5, 3)], fill=(255, 128, 150, 255))
    return img


p.bone("mieng", (0, 14.3, FZ - 0.05), "head")
p.plane("mieng", (0, 14.3, FZ - 0.07), (2.0, 1.2), smile)
# tai nhon va khuyen vang
for s in (1, -1):
    block("head", (s * 4.6, 15.8, 0), (1.0, 1.6, 1.2), TEAL, teal)
    block("head", (s * 5.25, 16.6, 0), (0.8, 0.9, 0.9), TEAL, teal)

    def hoop(t):
        img = Image.new("RGBA", (8, 9))
        d = ImageDraw.Draw(img)
        d.ellipse([1, 1, 6, 8], outline=(255, 216, 72, 255), width=2)
        d.point((2, 3), fill=(255, 255, 220, 255))
        return img
    p.plane("head", (s * 4.9, 14.3, -0.3), (1.5, 1.7), hoop, glow=True)


# khan xep
def turban(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    if min(W, H) < 5:
        return
    for k in range(-H, W, 7):
        d.line([(k, H), (k + H, 0)], fill=VIOLET_L, width=2)
        d.line([(k + 2, H), (k + H + 2, 0)], fill="#e0c8a0")
    d.line([(0, 0), (W, 0)], fill="#ffffff")


for y, h, w, dp in ((19.55, 1.3, 8.4, 6.2), (20.7, 1.1, 7.2, 5.6), (21.65, 0.9, 5.4, 4.4), (22.35, 0.6, 3.2, 2.8)):
    block("head", (0, y, 0), (w, h, dp), CREAM, turban)
    block("head", (0, y - 0.03, 0), (w * 0.8, h, min(7.0, dp * 1.2)), CREAM, turban)


def veil(t):
    img = Image.new("RGBA", (28, 26))
    d = ImageDraw.Draw(img)
    sw = 1.2 * S(TAU * t * 3)
    d.polygon([(2, 0), (25, 0), (23 + sw, 21), (19 + sw, 18), (14 + sw, 25), (9 + sw, 18), (5 + sw, 21)], fill=(255, 242, 216, 255), outline=(150, 104, 190, 255))
    for x in (7, 13, 19):
        d.line([(x, 1), (x + sw, 17)], fill=(168, 104, 236, 255), width=2)
    d.line([(2, 1), (25, 1)], fill=(244, 180, 40, 255), width=2)
    d.polygon([(14 + sw, 18), (16 + sw, 21), (14 + sw, 24), (12 + sw, 21)], fill=(232, 36, 60, 255), outline=(255, 216, 72, 255))
    return img


veil.animated = True
p.plane("head", (0, 16.8, 3.45), (6.6, 6.1), veil)


def brooch(t):
    img = Image.new("RGBA", (12, 12))
    d = ImageDraw.Draw(img)
    d.polygon([(6, 0), (11, 6), (6, 11), (1, 6)], fill=(255, 216, 72, 255), outline=(168, 104, 12, 255))
    d.polygon([(6, 3), (8, 6), (6, 8), (4, 6)], fill=(232, 36, 60, 255))
    k = int(t * 12) % 12
    if k < 3:
        d.line([(3 + k, 3), (5 + k, 3)], fill=(255, 255, 255, 255))
        d.line([(4 + k, 2), (4 + k, 4)], fill=(255, 255, 255, 255))
    else:
        d.point((5, 4), fill=(255, 255, 255, 255))
    return img


brooch.animated = True
p.plane("head", (0, 20.1, -3.7), (2.4, 2.4), brooch, glow=True)


def plume(t):
    img = Image.new("RGBA", (18, 28))
    d = ImageDraw.Draw(img)
    feather(d, (8, 27), 86, 25, 9, (232, 60, 104, 255), (255, 180, 206, 255), (130, 20, 60, 255))
    d.ellipse([8, 5, 12, 9], fill=(48, 196, 214, 255), outline=(255, 220, 90, 255))
    return img


p.plane("head", (0, 23.0, -3.0), (2.9, 4.5), plume)


# ---------------- hieu ung ----------------
def gem(col, hi):
    def art(t):
        img = Image.new("RGBA", (10, 12))
        d = ImageDraw.Draw(img)
        d.polygon([(5, 0), (9, 4), (5, 11), (0, 4)], fill=col + (255,), outline=(60, 30, 90, 255))
        d.line([(1, 4), (8, 4)], fill=hi + (255,))
        d.polygon([(4, 1), (6, 3), (3, 3)], fill=(255, 255, 255, 255))
        return img
    return art


GEMS = (((232, 40, 72), (255, 150, 170)), ((40, 190, 220), (170, 244, 255)), ((60, 200, 100), (180, 255, 190)))
for i, (c, h) in enumerate(GEMS):
    a = TAU * i / 3 + 0.4
    pos = (12.0 * math.cos(a), (11.0, 16.0, 13.0)[i], 12.0 * S(a))
    f = p.bone(f"float_ngoc{i}", pos, "root")
    p.plane(f, pos, (2.0, 2.4), gem(c, h), glow=True)


def coins(t):
    img = Image.new("RGBA", (48, 40))
    d = ImageDraw.Draw(img)
    for i in range(12):
        u = (t * 3 + i * 0.37) % 1
        side = -1 if i % 2 else 1
        x = 24 + side * (11 + (i % 6) * 2.3) * (0.82 + u * 0.22)
        y = 34 - 30 * S(math.pi * min(1.0, u * 1.1)) + 6 * u
        w = 1 + 2.5 * abs(math.cos(TAU * (u * 2 + i / 5)))
        d.ellipse([x - w, y - 3, x + w, y + 3], fill=(255, 208, 48, 255), outline=(168, 104, 8, 255))
        d.point((x, y - 1), fill=(255, 250, 200, 255))
    return img


coins.animated = True
p.bone("float_xu", (0, 16, -5), "root")
p.plane("float_xu", (0, 16, -5.2), (20, 16.6), coins, glow=True)
for i, (x, y, z) in enumerate(((-9.6, 13.5, -1), (7.8, 20.5, -1), (-6.5, 22, 2), (10, 9.5, 3))):
    f = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (1.9, 1.9), twinkle("#fff2a8" if i % 2 == 0 else "#b8f4ff"), glow=True)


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


def wind(t):
    img = Image.new("RGBA", (24, 40))
    d = ImageDraw.Draw(img)
    for i, x in enumerate((3, 9, 15, 21)):
        y = ((t * 4 + i * 0.27) % 1) * 34
        d.line([(x, y), (x, y + 7)], fill=(236, 252, 255, 220))
        d.point((x, y + 9), fill=(236, 252, 255, 170))
    return img


wind.animated = True
p.bone("float_gio", (0, 3, 9), "root")
for x in (-7.0, 7.0):
    p.plane("float_gio", (x, 3.0, 9.5), (4.5, 7.5), wind, facing="y", glow=True)
p.bone("float_tim", (-8.5, 22, -3), "root")
p.plane("float_tim", (-8.5, 21, -3), (4.6, 4.0), heart, glow=True)
p.bone("float_zz", (-8, 17, -4), "root")
p.plane("float_zz", (-8, 17, -4), (5, 5), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def ripple(anim, amp, rate):
    for i in range(5):
        p.animate(anim, f"float_tham{i}", "position", lambda k, i=i: (0, amp * abs(i - 2) * S(TAU * (rate * k + i * 0.14)) * 0.6, 0))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in ("body", "head", "arm_l", "arm_r", "mieng", "nap"):
        p.animate(anim, b, "rotation", still)
    for b in ("arm_l", "arm_r", "float_vay", "float_khoi", "mieng", "head", "nap"):
        p.animate(anim, b, "position", still)
    p.animate(anim, "root", "rotation", still)
    p.animate(anim, "root", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
    ripple(anim, 0.55, 2)
    p.animate(anim, "body", "position", lambda k: (0, 0.6 * S(TAU * 2 * k), 0))
    p.animate(anim, "body", "scale", lambda k: SHOW)
    for i in range(3):
        p.animate(anim, f"float_duoi{i}", "position", lambda k, i=i: (0.45 * (i + 1) * 0.5 * S(TAU * (2 * k + i * 0.3)), 0, 0))
        p.animate(anim, f"float_ngoc{i}", "position", lambda k, i=i: (
            12.0 * (math.cos(TAU * (i / 3 + k) + 0.4) - math.cos(TAU * i / 3 + 0.4)) * -1,
            1.2 * S(TAU * (2 * k + i / 3)),
            12.0 * (S(TAU * (i / 3 + k) + 0.4) - S(TAU * i / 3 + 0.4))))
    for i in range(4):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.8 * S(TAU * (k + i / 4)), 0))
    for name in ("float_vay", "float_xu", "float_tim", "float_zz", "float_gio"):
        p.animate(anim, name, "scale", lambda k: HIDE)

# cho: lac lu, xoa tay, ngo quanh
rub = lambda k: 0.55 < k < 0.85
p.animate("idle", "body", "rotation", lambda k: (0, 22.5 if 0.12 < k < 0.3 else (-22.5 if 0.34 < k < 0.5 else 0), 0))
p.animate("idle", "head", "rotation", lambda k: (0, 0, 22.5 if 0.88 < k < 0.97 else 0))
for s, n in ((1, "l"), (-1, "r")):
    p.animate("idle", f"arm_{n}", "position", lambda k, s=s: ((s * 1.3 if rub(k) else 0), (0.4 * S(TAU * 8 * k) * s if rub(k) else 0), 0))
# bay: cui nguoi, tham uon manh, vet gio
ripple("fly", 0.9, 3)
p.animate("fly", "body", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "root", "position", lambda k: (0, 1.2 + 1.0 * S(TAU * 2 * k), 0))
p.animate("fly", "float_gio", "scale", lambda k: SHOW)
for n in ("l", "r"):
    p.animate("fly", f"arm_{n}", "position", lambda k: (0, 1.0, 1.2))
# vui: xoay tit, mua xu
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.8)))
p.animate("happy", "body", "position", lambda k: (0, 2.6 * air(k), 0))
p.animate("happy", "body", "rotation", lambda k: (0, 720 * min(1.0, max(0.0, (k - 0.12) / 0.55)), 0))
p.animate("happy", "root", "position", lambda k: (0, 1.0 * abs(S(TAU * 2 * k)), 0))
p.animate("happy", "float_xu", "scale", pop(0.15, 0.96))
p.animate("happy", "float_tim", "scale", pop(0.6, 0.97))
p.animate("happy", "nap", "position", lambda k: (0, 1.6 * air(k) * abs(S(TAU * 5 * k)), 0))
# chao: cui chao roi vay
hi = lambda k: 0.3 < k < 0.95
p.animate("greet", "body", "rotation", lambda k: (22.5 if 0.08 < k < 0.28 else 0, 0, 0))
p.animate("greet", "float_vay", "scale", pop(0.3, 0.97))
p.animate("greet", "arm_l", "scale", lambda k: HIDE if hi(k) else SHOW)
p.animate("greet", "float_vay", "rotation", lambda k: (0, 0, (-22.5, 0, 22.5, 0)[int(k * 16) % 4]))
p.animate("greet", "head", "rotation", lambda k: (0, 0, 22.5 if 0.45 < k < 0.75 else 0))
p.animate("greet", "float_tim", "scale", pop(0.4, 0.9))
# ngu: thu nho chui vao den, tham gan nhu dung yen
ripple("sleep", 0.2, 1)
p.animate("sleep", "body", "scale", lambda k: (0.72, 0.72 + 0.02 * S(TAU * k), 0.72))
p.animate("sleep", "body", "position", lambda k: (0, -0.3 + 0.25 * S(TAU * k), 0))
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 0))
p.animate("sleep", "root", "position", still)
for n in ("l", "r"):
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "rise", "comet"
p.save()

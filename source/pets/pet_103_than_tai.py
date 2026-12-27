"""Than Tai (than thoai): ong than chibi ao do thieu vang, mu canh chuon, rau den, om thoi vang va quat giay,
ngoi tren nui dong xu giua tran phap; coc ba chan ngam xu va tui loc ben canh, xu vang roi, vui thi tung thoi vang."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, mandala, twinkle

p = Pet(103, "than_tai", "Than Tai", "[than thoai] nhan vat",
        "Ong than tai om thoi vang phe phay quat tren nui dong xu, coc ba chan va tui loc; vui thi tung vang, mua xu, hien chu PHAT TAI")

SKIN, SKIN_D = "#ffd9b8", "#eab494"
RED, RED_L, RED_D = "#d42c28", "#f4604c", "#8c1424"
GOLD, GOLD_L, GOLD_D = "#f8c438", "#fff2a0", "#b87414"
INK, BLACK, BLACK_L = "#2a0e18", "#2c2230", "#54445c"
JADE, JADE_L, JADE_D = "#2ca864", "#7ce08c", "#146048"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def block(bone, c, sz, color, fn, up=None, south=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), fn), "south": draw(*px(w, h), south or fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def coin(d, x, y, r, sq=1.0):
    """Dong xu lo vuong; sq < 1 = dang lat nghieng."""
    w = max(1.0, r * sq)
    d.ellipse([x - w, y - r, x + w, y + r], fill=rgba(GOLD), outline=rgba(GOLD_D))
    if w > 2.5:
        d.arc([x - w + 1, y - r + 1, x + w - 1, y + r - 1], 150, 280, fill=rgba(GOLD_L))
        h = max(1, round(r * 0.26))
        d.rectangle([x - min(h, w * 0.4), y - h, x + min(h, w * 0.4), y + h], fill=rgba("#7c4408"), outline=rgba(GOLD_L))


# ---------------- chat lieu ve ----------------
def robe(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    for j, y in enumerate(range(2, H, 6)):
        for x in range(2 + (j % 2) * 4, W, 8):
            d.arc([x - 2, y - 2, x + 2, y + 2], 0, 300, fill=RED_L)
            d.point((x, y), fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=RED_L)
    if H >= 6:
        d.line([(0, H - 1), (W, H - 1)], fill=RED_D)


def trim(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    for x in range(1, W, 4):
        d.point((x, H // 2), fill=GOLD_D)
        d.point((x + 1, H // 2), fill=RED)
    if min(W, H) >= 3:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        x = int((t * 2 % 1) * (W + H + 14)) - H - 7
        d.line([(x, H), (x + H, 0)], fill=GOLD_L, width=2)


trim.animated = True


def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, H - 1), (W, H - 1)], fill=SKIN_D)


def black(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BLACK)
    for x in range(1, W, 3):
        d.line([(x, 0), (x, H)], fill="#3c3044")
    d.line([(0, 0), (W, 0)], fill=BLACK_L)


def boot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BLACK)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, 1), (W, 1)], fill=GOLD_D)
    d.line([(0, H - 1), (W, H - 1)], fill="#f0e4cc")
    if W >= 6 and H >= 6:
        d.arc([1, 3, W - 2, H + 2], 200, 340, fill=GOLD)


def hatcloth(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED_D)
    for x in range(2, W, 5):
        d.line([(x, 0), (x, H)], fill="#a81c2c")
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    if H >= 5:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD)


def ingot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    if H >= 4:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        d.line([(0, H - 2), (W, H - 2)], fill="#dc9c24")
    d.line([(1, 1), (min(W - 2, 4), 1)], fill="#ffffff")
    x = int((t % 1) * (W + H + 16)) - H - 8
    d.line([(x, H), (x + H, 0)], fill="#fffbe0", width=2)


ingot.animated = True


def stack_side(d, t, W, H):
    """Canh chong xu: tung lop dong xu nhin nghieng."""
    d.rectangle([0, 0, W, H], fill=GOLD_D)
    for j, y in enumerate(range(0, H, 3)):
        off = (j * 5) % 9
        for x in range(-off, W, 9):
            d.rectangle([x, y, x + 7, y + 1], fill=(GOLD, "#eca828", "#ffd450")[(x + j * 2) % 3])
            d.line([(x + 1, y), (x + 4, y)], fill=GOLD_L)
    for i in range(W // 9):
        coin(d, 4 + i * 11 + (i % 2) * 2, H - 3.5 - (i % 3), 2.8)


def coin_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#c88418")
    for j, y in enumerate(range(1, H + 4, 5)):
        for x in range((j % 2) * 3, W + 4, 6):
            coin(d, x + (j % 3) - 1, y + (x % 2), 3.6)
    k = int(t * 8)
    for i in range(3):
        x, y = (k * 11 + i * 17) % max(1, W - 2) + 1, (k * 7 + i * 9) % max(1, H - 2) + 1
        d.line([(x - 1, y), (x + 1, y)], fill="#ffffff")
        d.line([(x, y - 1), (x, y + 1)], fill="#ffffff")


coin_top.animated = True

# ---------------- tran phap + nui xu ----------------
p.plane("root", (0, 0.12, 0), (18.5, 18.5), mandala(96, (255, 200, 56), (255, 96, 64), 12, (255, 224, 120, 40)), facing="y", glow=True)
for c, sz in (((0, 0.85, 0), (12.6, 1.3, 8.4)), ((0, 0.83, 0), (9.4, 1.26, 11.2)),
              ((0, 2.1, 0), (10.0, 1.2, 6.6)), ((0, 2.08, 0), (7.4, 1.16, 8.8)),
              ((0, 3.25, 0), (7.6, 1.1, 5.2)), ((0, 3.23, 0), (5.6, 1.06, 6.8))):
    block("root", c, sz, GOLD, stack_side, up=coin_top, mat="gold")
for c, sz in (((5.9, 2.1, 1.6), (2.0, 1.2, 2.0)), ((-5.6, 2.4, 1.9), (2.0, 1.8, 2.0)), ((-3.2, 2.2, 4.8), (2.0, 1.4, 2.0)), ((2.9, 2.0, 5.0), (1.8, 1.0, 1.8))):
    block("root", c, sz, GOLD, stack_side, up=lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill=GOLD_D), coin(d, W / 2 - 0.5, H / 2 - 0.5, W / 2 - 0.5)), mat="gold")


def scatter(seed):
    def fn(d, t, img):
        W, H = img.size
        for i, (x, y, r) in enumerate(((5, 17, 4.5), (13, 19, 3.5), (21, 15, 5), (30, 19, 3.8), (38, 17, 4.6))):
            coin(d, x + seed, y - (i + seed) % 2, r, (1.0, 0.7, 1.0, 0.55, 0.85)[(i + seed) % 5])
    return fn


p.plane("root", (3.0, 1.35, -5.85), (6.0, 3.0), img_art(46, 24, scatter(0)))
p.plane("root", (-2.6, 1.3, -5.7), (5.6, 2.9), img_art(46, 24, scatter(2)))

# ---------------- nhan vat ----------------
p.bone("bo", (0, 3.8, 0), "root")
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 1.5, 4.8, -0.8), "bo")
    block(b, (s * 1.65, 4.55, -2.2), (2.1, 1.45, 2.6), RED, robe)
    block(b, (s * 1.85, 4.65, -3.95), (1.9, 1.7, 1.2), BLACK, boot)
    block(b, (s * 1.85, 5.35, -4.6), (1.3, 0.6, 0.5), BLACK, boot)

p.bone("than", (0, 4.6, 0), "bo")
block("than", (0, 4.7, 0.1), (5.8, 1.8, 4.0), RED, robe)
block("than", (0, 6.95, 0), (6.0, 3.0, 3.5), RED, robe)
block("than", (0, 6.9, 0), (4.8, 2.8, 4.5), RED, robe)
block("than", (0, 9.3, 0), (5.0, 2.1, 3.2), RED, robe)
block("than", (0, 10.45, 0), (3.6, 0.5, 2.8), GOLD, trim)
block("than", (0, 6.05, 0), (6.3, 0.75, 4.8), GOLD, trim)
for s in (1, -1):
    block("than", (s * 2.55, 10.05, 0), (1.5, 0.8, 2.8), GOLD, trim)


def apron(d, t, img):
    """Vat ao truoc: song nuoc va dong tien."""
    W, H = img.size
    d.polygon([(4, 0), (W - 5, 0), (W - 2, H - 5), (W // 2, H - 1), (1, H - 5)], fill=rgba(RED_D), outline=rgba(GOLD), width=2)
    coin(d, W / 2 - 0.5, 6, 5.5)
    for k, col in enumerate(("#2c9c7c", "#2868b0", GOLD)):
        y = H - 10 + k * 3
        for x in range(5, W - 6, 6):
            d.arc([x, y - 1, x + 6, y + 5], 180, 360, fill=rgba(col), width=2)


p.plane("than", (0, 4.65, -2.42), (3.4, 2.7), img_art(30, 24, apron))


def buckle(d, t, img):
    d.rounded_rectangle([0, 1, 22, 11], 3, fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.line([(2, 2), (20, 2)], fill=rgba(GOLD_L))
    k = 1 if (t * 2) % 1 < 0.5 else 0
    d.ellipse([7, 2, 15, 10], fill=rgba("#20c878"), outline=rgba(GOLD_L))
    d.rectangle([9, 4, 9 + k, 5], fill=(255, 255, 255, 255))
    for x in (3, 19):
        d.rectangle([x - 1, 5, x + 1, 7], fill=rgba(RED))


p.plane("than", (0, 6.05, -2.47), (2.6, 1.35), img_art(23, 13, buckle, True), glow=True)


def backmark(d, t, img):
    """Sau lung: dong xu lon giua vien may vang."""
    W, H = img.size
    d.rounded_rectangle([1, 1, W - 2, H - 2], 5, fill=rgba(RED_D), outline=rgba(GOLD), width=2)
    coin(d, W / 2 - 0.5, H / 2 - 0.5, 10)
    for x, y in ((7, 7), (W - 8, 7), (7, H - 8), (W - 8, H - 8)):
        d.arc([x - 3, y - 3, x + 3, y + 3], 30, 330, fill=rgba(GOLD_L), width=2)
        d.point((x, y), fill=rgba(GOLD_L))
    k = int(t * 8) % 8
    a = TAU * k / 8
    x, y = W / 2 - 0.5 + 10 * math.cos(a), H / 2 - 0.5 + 10 * S(a)
    d.line([(x - 2, y), (x + 2, y)], fill=(255, 255, 255, 255))
    d.line([(x, y - 2), (x, y + 2)], fill=(255, 255, 255, 255))


p.plane("than", (0, 8.1, 2.3), (4.4, 3.9), img_art(36, 32, backmark, True))


def tails(d, t, img):
    W, H = img.size
    sw = 1.5 * S(TAU * t)
    for x0, x1 in ((2, 17), (20, 35)):
        d.polygon([(x0 + 2, 0), (x1 - 2, 0), (x1 + sw, H - 4), ((x0 + x1) / 2 + sw, H - 1), (x0 + sw, H - 4)], fill=rgba(RED), outline=rgba(GOLD))
        m = (x0 + x1) / 2 + sw * 0.6
        coin(d, m, H - 9, 3.4)
    d.line([(4, 1), (W - 5, 1)], fill=rgba(GOLD_L), width=2)


p.plane("than", (0, 4.6, 3.55), (4.8, 2.9), img_art(38, 23, tails, True))

# ---------------- tay, thoi vang, quat ----------------
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"arm_{n}", (s * 2.8, 9.7, 0), "than")
    block(b, (s * 3.25, 8.9, -0.1), (1.55, 2.0, 1.9), RED, robe)
    block(b, (s * 3.6, 7.6, -0.75), (2.05, 1.6, 2.4), RED, robe)
    block(b, (s * 3.65, 7.65, -2.05), (2.25, 1.8, 0.45), GOLD, trim)
    block(b, (s * 3.75, 7.7, -2.55), (1.25, 1.15, 0.8), SKIN, skin)


def drape(flip):
    def fn(d, t, img):
        sw = 1.5 * S(TAU * t)
        d.polygon([(2, 0), (17, 0), (15 + sw, 13), (8 + sw, 19), (3 + sw * 0.5, 11)], fill=rgba(RED), outline=rgba(GOLD))
        d.line([(5, 2), (8 + sw * 0.5, 14)], fill=rgba(RED_L))
        d.line([(12, 2), (12 + sw * 0.5, 11)], fill=rgba(RED_D))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "l"), (-1, "r")):
    p.plane(f"arm_{n}", (s * 4.66, 6.55, -0.6), (2.6, 2.6), img_art(20, 20, drape(s > 0), True), facing="x")

# thoi vang (kim nguyen bao)
VX, VY, VZ = 4.55, 8.85, -2.75
p.bone("float_vang", (VX, VY, VZ), "arm_l")
for c, sz in (((0, 0, 0), (3.0, 1.1, 1.8)), ((0, -0.6, 0), (2.0, 0.5, 1.35)),
              ((1.75, 0.45, 0), (0.9, 1.2, 1.9)), ((-1.75, 0.45, 0), (0.9, 1.2, 1.9)),
              ((2.25, 1.15, 0), (0.55, 0.8, 1.4)), ((-2.25, 1.15, 0), (0.55, 0.8, 1.4)),
              ((0, 0.85, 0), (1.9, 0.8, 1.5)), ((0, 1.4, 0), (1.15, 0.55, 1.0))):
    block("float_vang", (VX + c[0], VY + c[1], VZ + c[2]), sz, GOLD, ingot, mat="gold")


def seal(d, t, img):
    d.ellipse([1, 1, 11, 9], fill=rgba(RED), outline=rgba(GOLD_L))
    d.line([(4, 3), (8, 3)], fill=rgba(GOLD_L))
    d.line([(6, 3), (6, 7)], fill=rgba(GOLD_L))
    d.line([(4, 7), (8, 7)], fill=rgba(GOLD_L))


p.plane("float_vang", (VX, VY, VZ - 0.93), (1.3, 1.05), img_art(13, 11, seal))
p.plane("float_vang", (VX - 1.4, VY + 1.7, VZ - 1.0), (1.8, 1.8), twinkle("#fff8c0"), glow=True)

# quat giay
QX = -4.35
block("arm_r", (QX, 8.6, -2.65), (0.45, 2.6, 0.4), "#8c4a1c", lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill="#8c4a1c"), d.line([(1, 0), (1, H)], fill="#c87c34")))


def fan(d, t, img):
    W, H = img.size
    cx, cy = 10, H - 4
    R = 33
    box = [cx - R, cy - R, cx + R, cy + R]
    a0, a1 = 262, 368
    d.pieslice(box, a0, a1, fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.pieslice([cx - R + 3, cy - R + 3, cx + R - 3, cy + R - 3], a0 + 3, a1 - 3, fill=rgba("#fff0d0"))
    d.pieslice([cx - 14, cy - 14, cx + 14, cy + 14], a0, a1, fill=rgba(RED), outline=rgba(GOLD))
    for i in range(8):
        a = math.radians(a0 + (a1 - a0) * i / 7)
        d.line([(cx, cy), (cx + 14 * math.cos(a), cy + 14 * S(a))], fill=rgba(GOLD))
        d.line([(cx + 14 * math.cos(a), cy + 14 * S(a)), (cx + (R - 2) * math.cos(a), cy + (R - 2) * S(a))], fill=rgba("#e8c890"))
    # hoa mai do tren mat quat
    for fx, fy, r in ((24, 13, 3), (31, 23, 2.4), (16, 11, 2)):
        for k in range(5):
            a = TAU * k / 5 - math.pi / 2
            x, y = fx + r * math.cos(a), fy + r * S(a)
            d.ellipse([x - r * 0.65, y - r * 0.65, x + r * 0.65, y + r * 0.65], fill=rgba(RED_L))
        d.point((fx, fy), fill=rgba(GOLD_L))
    d.line([(20, 24), (27, 17), (31, 23)], fill=rgba("#7c3c14"))
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=rgba(GOLD), outline=rgba(GOLD_D))


p.plane("arm_r", (QX - 1.6, 11.4, -2.6), (4.9, 4.7), img_art(46, 44, fan))


def tassel(d, t, img):
    sw = 1.2 * S(TAU * t)
    d.line([(4, 0), (4 + sw * 0.5, 7)], fill=rgba(GOLD_D))
    d.ellipse([2 + sw * 0.5, 6, 6 + sw * 0.5, 10], fill=rgba("#20c878"), outline=rgba(GOLD_L))
    d.polygon([(3 + sw * 0.5, 10), (6 + sw * 0.5, 10), (8 + sw, 19), (1 + sw, 19)], fill=rgba(RED), outline=rgba(RED_D))
    d.line([(3 + sw * 0.5, 11), (7 + sw * 0.5, 11)], fill=rgba(GOLD_L))


p.plane("arm_r", (QX - 0.2, 6.25, -2.7), (1.1, 2.4), img_art(10, 20, tassel, True))

# ---------------- dau ----------------
p.bone("head", (0, 10.6, 0), "than")
block("head", (0, 13.15, 0), (5.8, 4.9, 4.8), SKIN, skin)
block("head", (0, 12.1, 0.05), (6.4, 2.4, 3.8), SKIN, skin)


def backhair(d, t, W, H):
    black(d, t, W, H)
    for x in range(3, W, 5):
        d.arc([x - 4, H - 8, x + 2, H - 1], 0, 180, fill=BLACK_L)


block("head", (0, 13.6, 2.3), (6.0, 4.3, 0.7), BLACK, backhair)
for s in (1, -1):
    block("head", (s * 2.95, 13.9, 0.85), (0.5, 3.4, 3.0), BLACK, black)
    # tai phat day
    block("head", (s * 3.45, 12.75, -0.5), (0.6, 1.7, 1.2), SKIN, lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill=SKIN), d.rectangle([1, 2, W - 2, H - 3], outline=SKIN_D)))
    block("head", (s * 3.4, 11.6, -0.55), (0.75, 0.85, 0.9), SKIN, skin)
    block("head", (s * 3.45, 10.95, -0.55), (0.4, 0.45, 0.4), GOLD, trim)
FZ = -2.42
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.35, 13.05, FZ - 0.03), "head")
    p.plane(f"eye_{n}", (s * 1.35, 13.05, FZ - 0.06), (1.45, 1.65), eye("#7c3414", "#f4a440", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.35, 13.05, FZ - 0.08), "head")
    p.plane(f"lid_{n}", (s * 1.35, 13.0, FZ - 0.1), (1.6, 1.85), lid(INK))


def brow(flip):
    def fn(d, t, img):
        d.line([(0, 4), (3, 1), (8, 0), (12, 2)], fill=rgba(BLACK), width=2)
        d.line([(0, 4), (1, 6)], fill=rgba(BLACK))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s in (1, -1):
    p.plane("head", (s * 1.55, 14.35, FZ - 0.05), (1.75, 0.9), img_art(13, 7, brow(s < 0)))


def blush(d, t, img):
    d.ellipse([0, 0, 8, 4], fill=(255, 110, 110, 220))
    d.point((2, 1), fill=(255, 212, 206, 255))


for s in (1, -1):
    p.plane("head", (s * 2.25, 11.95, FZ - 0.05), (1.05, 0.65), img_art(9, 5, blush))
block("head", (0, 12.15, FZ - 0.1), (0.75, 0.55, 0.3), "#f4bc98", lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill="#f4b894"), d.point((0, 0), fill="#ffe4cc")))


def beard(d, t, img):
    """Rau den ba chom: ria cong hai ben, chom giua dai."""
    W, H = img.size
    sw = S(TAU * t)
    c = W / 2 - 0.5
    for s in (-1, 1):
        d.polygon([(c + s * 1, 1), (c + s * 7, 2), (c + s * 13, 7), (c + s * 17, 5 + sw), (c + s * 14, 12), (c + s * 8, 9), (c + s * 2, 5)], fill=rgba(BLACK), outline=rgba("#140c18"))
        d.line([(c + s * 3, 3), (c + s * 9, 5), (c + s * 13, 9)], fill=rgba("#6c5a78"))
        d.polygon([(c + s * 9, 9), (c + s * 13, 11), (c + s * 14 + sw, 21), (c + s * 9, 15)], fill=rgba(BLACK))
    d.polygon([(c - 6, 10), (c + 6, 10), (c + 5 + sw * 0.5, 19), (c + sw, H - 1), (c - 5 + sw * 0.5, 19)], fill=rgba(BLACK), outline=rgba("#140c18"))
    for dx in (-3, 0, 3):
        d.line([(c + dx, 12), (c + dx * 0.6 + sw * 0.6, 22)], fill=rgba("#6c5a78"))


p.plane("head", (0, 10.55, FZ - 0.2), (4.5, 3.5), img_art(36, 28, beard, True))
p.bone("mieng", (0, 11.45, FZ - 0.25), "head")
p.plane("mieng", (0, 11.35, FZ - 0.28), (1.35, 0.8), img_art(11, 7, lambda d, t, img: (
    d.chord([0, -4, 10, 6], 0, 180, fill=rgba("#8c2038"), outline=rgba("#5c1028")), d.line([(2, 2), (8, 2)], fill=(255, 255, 255, 255)),
    d.rectangle([4, 4, 6, 5], fill=rgba("#ff7c84")))))
p.bone("float_mieng", (0, 11.3, FZ - 0.3), "head")
p.plane("float_mieng", (0, 11.2, FZ - 0.34), (1.6, 1.25), img_art(13, 10, lambda d, t, img: (
    d.chord([0, -6, 12, 9], 0, 180, fill=rgba("#8c2038"), outline=rgba("#5c1028")), d.line([(2, 2), (10, 2)], fill=(255, 255, 255, 255)),
    d.ellipse([3, 5, 9, 8], fill=rgba("#ff7c84")))))

# ---------------- mu canh chuon ----------------
block("head", (0, 15.95, 0.05), (6.4, 1.15, 5.4), RED_D, hatcloth)
block("head", (0, 17.15, 0.1), (5.2, 1.3, 4.0), RED_D, hatcloth)
block("head", (0, 17.13, 0.1), (4.2, 1.26, 4.9), RED_D, hatcloth)
block("head", (0, 18.4, 1.1), (4.4, 1.5, 2.2), RED_D, hatcloth)
block("head", (0, 19.3, 1.15), (3.2, 0.5, 1.7), GOLD, trim)
block("head", (0, 17.95, -1.35), (0.8, 0.5, 1.6), GOLD, trim)


def plate(d, t, img):
    W, H = img.size
    d.polygon([(1, 18), (3, 10), (8, 12), (10, 5), (15, 9), (19, 0), (23, 9), (28, 5), (30, 12), (35, 10), (37, 18)], fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.line([(2, 17), (36, 17)], fill=rgba(GOLD_L))
    d.ellipse([13, 7, 25, 18], fill=rgba(RED), outline=rgba(GOLD_L), width=2)
    d.rectangle([16, 10, 17, 11], fill=(255, 255, 255, 255))
    k = 1 if (t * 2) % 1 < 0.5 else 0
    for x in (7, 31):
        d.ellipse([x - 2, 12, x + 1 + k, 15 + k], fill=rgba("#20c878"), outline=rgba(GOLD_L))


p.plane("head", (0, 16.75, -2.72), (5.0, 2.5), img_art(39, 19, plate, True), glow=True)
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"anten_{n}", (s * 2.6, 16.4, 1.4), "head")
    block(b, (s * 3.55, 16.4, 1.4), (1.9, 0.4, 0.4), GOLD, trim)

    def wing(d, t, img, flip=s > 0):
        # canh mu: la bau duc vien vang, goc trong o ben trai anh
        d.ellipse([0, 1, 31, 17], fill=rgba(GOLD), outline=rgba(GOLD_D))
        d.ellipse([3, 3, 28, 15], fill=rgba(RED), outline=rgba(GOLD_L))
        coin(d, 18, 9, 4.6)
        d.arc([6, 5, 14, 13], 90, 270, fill=rgba(GOLD_L), width=1)
        x = int((t * 2 % 1) * 44) - 6
        d.line([(x, 5), (x - 4, 13)], fill=(255, 250, 220, 200))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))

    p.plane(b, (s * 5.7, 16.45, 1.4), (3.6, 2.15), img_art(32, 19, wing, True))


def ribbons(d, t, img):
    W, H = img.size
    for x0, ph in ((3, 0.0), (19, 0.5)):
        sw = 2 * S(TAU * (t + ph))
        d.polygon([(x0, 0), (x0 + 9, 0), (x0 + 9 + sw, H - 2), (x0 + 4.5 + sw, H - 7), (x0 + sw, H - 2)], fill=rgba(RED), outline=rgba(GOLD))
        coin(d, x0 + 4.5 + sw * 0.6, H - 14, 3.3)
        d.line([(x0 + 2, 2), (x0 + 2 + sw * 0.5, 14)], fill=rgba(RED_L))


p.plane("head", (0, 12.8, 3.1), (4.6, 5.8), img_art(32, 40, ribbons, True))


def halo(d, t, img):
    c = 47.5
    for i in range(16):
        a = TAU * (i + 2 * t) / 16
        r1 = 46 if i % 2 == 0 else 40
        d.polygon([(c + 34 * math.cos(a - 0.09), c + 34 * S(a - 0.09)), (c + r1 * math.cos(a), c + r1 * S(a)),
                   (c + 34 * math.cos(a + 0.09), c + 34 * S(a + 0.09))], fill=(255, 208, 64, 255))
    d.ellipse([c - 33, c - 33, c + 33, c + 33], outline=(255, 232, 140, 255), width=2)
    for i in range(8):
        a = TAU * (i + t) / 8
        coin(d, c + 40 * math.cos(a + 0.2), c + 40 * S(a + 0.2), 4.5)


p.plane("head", (0, 15.6, 3.6), (12.8, 12.8), img_art(96, 96, halo, True), glow=True)

# ---------------- coc ba chan ----------------
CX, CZ = -5.3, -3.55
p.bone("float_coc", (CX, 1.5, CZ), "root")


def toad(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=JADE)
    d.line([(0, 0), (W, 0)], fill=JADE_L)
    for i, (x, y) in enumerate(((2, 2), (7, 4), (4, 6), (10, 2))):
        if x < W - 1 and y < H - 1:
            d.rectangle([x, y, x + 1, y + 1], fill=(JADE_D, GOLD)[i % 2])
    if H >= 5:
        d.line([(0, H - 1), (W, H - 1)], fill=JADE_D)


def belly(d, t, W, H):
    toad(d, t, W, H)
    if W >= 6:
        d.ellipse([2, 1, W - 3, H + 3], fill="#e8f0a0", outline=JADE_D)


block("float_coc", (CX, 2.35, CZ), (2.8, 1.6, 2.6), JADE, toad)
block("float_coc", (CX, 3.35, CZ - 0.25), (2.6, 0.9, 2.0), JADE, toad)
block("float_coc", (CX, 2.2, CZ - 1.4), (1.9, 1.1, 0.25), JADE, belly)
for s in (1, -1):
    block("float_coc", (CX + s * 0.8, 4.1, CZ - 0.6), (0.9, 0.75, 0.8), JADE, toad)
    block("float_coc", (CX + s * 1.35, 1.8, CZ - 1.05), (0.75, 0.65, 1.3), JADE, toad)
block("float_coc", (CX, 1.8, CZ + 1.5), (0.9, 0.65, 0.8), JADE, toad)


def toad_eyes(closed):
    def fn(d, t, img):
        for x in (0, 11):
            if closed:
                d.line([(x + 1, 3), (x + 3, 4), (x + 5, 3)], fill=rgba(INK))
            else:
                d.ellipse([x + 1, 0, x + 5, 5], fill=rgba(GOLD_L), outline=rgba(INK))
                d.rectangle([x + 2, 2, x + 4, 4], fill=rgba(INK))
                d.point((x + 2, 2), fill=(255, 255, 255, 255))
    return fn


for n, closed in (("eye_c", False), ("lid_c", True)):
    p.bone(n, (CX, 4.1, CZ - 1.05), "float_coc")
    p.plane(n, (CX, 4.1, CZ - 1.04 - (0.02 if closed else 0)), (2.45, 0.8), img_art(18, 6, toad_eyes(closed)), glow=not closed)


def toad_mouth(d, t, img):
    d.line([(1, 3), (5, 5), (17, 5), (21, 3)], fill=rgba(JADE_D), width=1)
    coin(d, 11, 7, 5)
    d.line([(6, 4), (16, 4)], fill=rgba("#c4385c"))


p.plane("float_coc", (CX, 2.75, CZ - 1.56), (2.5, 1.5), img_art(23, 14, toad_mouth))

# ---------------- tui loc ----------------
BX, BZ = 5.35, -3.45
p.bone("float_tui", (BX, 1.5, BZ), "root")


def sack(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=RED_L)
    for x in range(2, W, 4):
        d.line([(x, 0), (x - 1, H // 3)], fill=RED_D)
    if H >= 6:
        d.line([(0, H - 2), (W, H - 2)], fill=GOLD_D)
        d.line([(0, H - 1), (W, H - 1)], fill=RED_D)


def mouth_coins(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED_D)
    for x, y in ((2, 2), (5, 4), (3, 5)):
        coin(d, x, y, 2.6)


block("float_tui", (BX, 2.45, BZ), (2.8, 1.9, 2.1), RED, sack)
block("float_tui", (BX, 2.4, BZ), (2.1, 1.8, 2.8), RED, sack)
block("float_tui", (BX, 3.55, BZ), (1.2, 0.55, 1.2), GOLD, trim)
block("float_tui", (BX, 4.15, BZ), (1.85, 0.65, 1.6), RED, sack, up=mouth_coins)
p.plane("float_tui", (BX, 2.4, BZ - 1.43), (1.7, 1.7), img_art(15, 15, lambda d, t, img: coin(d, 7, 7, 6.5)), glow=True)


# ---------------- xu bay quanh, xu roi ----------------
def spin_coin(phase):
    def fn(d, t, img):
        sq = abs(math.cos(math.pi * (t * 2 + phase)))
        coin(d, 8, 8, 7, max(0.18, sq))
    return fn


ORB = []
for i in range(4):
    name = p.bone(f"float_xu{i}", (0, 8.0, 0), "root")
    p.plane(name, (0, 8.0, 0), (1.9, 1.9), img_art(17, 17, spin_coin(i / 4), True), glow=True)
    ORB.append(name)


def rain(w, h, n, seed):
    """Xu roi: mo dan o hai dau nen khong bi cat canh cung."""
    def fn(d, t, img):
        for i in range(n):
            u = (t + (i * 0.618 + seed) % 1) % 1
            x = 5 + ((i * 0.41 + seed * 0.7) % 1) * (w - 11)
            y = 5 + u * (h - 11)
            r = 3.0 + (i % 3) * 0.7
            edge = min(1.0, u / 0.15, (1 - u) / 0.15)
            coin(d, x, y, r * max(0.35, edge), max(0.2, abs(math.cos(TAU * (t + i / n)))))
            if edge > 0.8:
                d.line([(x, y - r - 5), (x, y - r - 2)], fill=(255, 236, 150, 170))
    return img_art(w, h, fn, True)


p.bone("float_roi", (0, 13, 1), "root")
p.plane("float_roi", (8.2, 13.0, 1.6), (4.4, 13), rain(32, 96, 4, 0.13), glow=True)
p.plane("float_roi", (-8.2, 13.6, 2.0), (4.4, 13), rain(32, 96, 4, 0.57), glow=True)
p.bone("float_mua", (0, 11, -3), "root")
p.plane("float_mua", (0, 12.0, 4.6), (21, 19), rain(144, 128, 26, 0.31), glow=True)
p.plane("float_mua", (7.4, 12.0, -3.6), (5.0, 17), rain(34, 112, 5, 0.77), glow=True)
p.plane("float_mua", (-7.4, 12.0, -3.6), (5.0, 17), rain(34, 112, 5, 0.04), glow=True)


def fountain(d, t, img):
    """Coc phun suoi xu nho."""
    for i in range(7):
        u = (t * 2 + i / 7) % 1
        x = 24 + (i - 3) * 6.4 * u
        y = 38 - 32 * S(math.pi * u * 0.82)
        coin(d, x, y, 3.6 - u, max(0.25, abs(math.cos(TAU * (u * 2 + i / 7)))))


p.bone("float_phun", (CX, 3, CZ - 1.8), "root")
p.plane("float_phun", (CX - 0.2, 5.3, CZ - 1.9), (6.0, 5.0), img_art(48, 40, fountain, True), glow=True)


# ---------------- hieu ung theo trang thai ----------------
FONT = {"P": ("###.", "#..#", "###.", "#...", "#..."), "H": ("#..#", "#..#", "####", "#..#", "#..#"),
        "A": (".##.", "#..#", "####", "#..#", "#..#"), "T": ("#####", "..#..", "..#..", "..#..", "..#.."),
        "I": ("###", ".#.", ".#.", ".#.", "###")}
ACCENT = {"'": (".#", "#."), "`": ("#.", ".#")}


def banner(d, t, img):
    W, H = img.size
    d.rectangle([3, 1, W - 4, H - 2], fill=rgba(RED), outline=rgba(GOLD), width=1)
    d.line([(4, 2), (W - 5, 2)], fill=rgba(RED_L))
    for x in (0, W - 5):
        d.rectangle([x + 1, 0, x + 3, H - 1], fill=rgba(GOLD), outline=rgba(GOLD_D))
        d.line([(x + 2, 1), (x + 2, H - 2)], fill=rgba(GOLD_L))
    x = 8
    for ch, acc in (("P", None), ("H", None), ("A", "'"), ("T", None), (" ", None), ("T", None), ("A", "`"), ("I", None)):
        if ch == " ":
            x += 3
            continue
        rows = FONT[ch]
        for off, col in ((1, rgba("#5c0c14")), (0, rgba(GOLD_L))):
            for j, row in enumerate(rows):
                for i, c in enumerate(row):
                    if c == "#":
                        img.putpixel((x + i + off, 6 + j + off), col)
            if acc:
                for j, row in enumerate(ACCENT[acc]):
                    for i, c in enumerate(row):
                        if c == "#":
                            img.putpixel((x + 1 + i + off, 3 + j + off), col)
        x += len(rows[0]) + 1


bart = img_art(48, 14, banner)
p.bone("float_chu", (0, 21.6, -0.6), "root")
# hai mat cung mot tranh (khong lat) de chu doc dung ca tu phia sau
p._add("float_chu", (0, 21.6, -0.6), (11.4, 3.35, 0.02), (0, 0, 0), None, {"north": ("art", bart), "south": ("art", bart)}, True)


def burst(d, t, img):
    W, H = img.size
    for i, (x, y) in enumerate(((8, 30), (20, 9), (78, 7), (88, 28), (13, 52), (84, 50))):
        r = 2 + 4 * abs(S(math.pi * (t * 2 + i * 0.3)))
        d.polygon([(x, y - r), (x + 1, y - 1), (x + r, y), (x + 1, y + 1), (x, y + r), (x - 1, y + 1), (x - r, y), (x - 1, y - 1)],
                  fill=(255, 240, 150, 255) if i % 2 else (255, 255, 255, 255))


p.bone("float_sang", (0, 14, -4.8), "root")
p.plane("float_sang", (0, 14.0, -4.8), (17, 11), img_art(96, 62, burst, True), glow=True)


def envelope(tilt):
    def fn(d, t, img):
        body = [(3, 1), (14, 3), (11, 21), (0, 19)] if tilt else [(3, 3), (14, 1), (17, 19), (6, 21)]
        d.polygon(body, fill=rgba(RED), outline=rgba(GOLD))
        d.line([body[0], (8.5, 8), body[1]], fill=rgba(GOLD_L))
        coin(d, 8.5, 12, 3.6)
    return fn


p.bone("float_bao", (0, 13, -3.5), "root")
p.plane("float_bao", (6.9, 14.6, -3.4), (2.4, 3.0), img_art(18, 23, envelope(False)), glow=True)
p.plane("float_bao", (-7.6, 6.4, -4.4), (2.2, 2.8), img_art(18, 23, envelope(True)), glow=True)


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (110, 50, 20, 255)), (0, (255, 244, 190, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_zz", (-6.4, 17.6, -3), "root")
p.plane("float_zz", (-6.4, 17.6, -3), (4.2, 4.2), img_art(18, 18, zzz, True), glow=True)


def goldcloud(w, h, phase):
    """May vang cuon (xoan oc), khong co cap cham giong mat."""
    def fn(d, t, img):
        bob = S(TAU * (t + phase))
        blobs = ((9, 15, 7), (19, 11, 9), (31, 13, 8), (42, 16, 6), (25, 17, 8))
        for grow, col in ((1.6, GOLD_D), (0, "#ffe488")):
            for x, y, r in blobs:
                d.ellipse([x - r - grow, y - r - grow + bob, x + r + grow, y + r + grow + bob], fill=rgba(col))
        for x, y, r, a in ((18, 12, 6, 0), (34, 15, 4.5, 2)):
            pts = [(x + r * (1 - j / 24) * math.cos(a + j * 0.4), y + bob + r * (1 - j / 24) * S(a + j * 0.4)) for j in range(21)]
            d.line(pts, fill=rgba("#e89c1c"), width=2, joint="curve")
    return img_art(w, h, fn, True)


p.bone("float_may", (0, 0.5, 0), "root")
p.plane("float_may", (4.2, 0.2, -6.1), (6.4, 3.3), goldcloud(50, 27, 0.0), glow=True)
p.plane("float_may", (-4.2, 0.1, -6.0), (6.4, 3.3), goldcloud(50, 27, 0.4), glow=True)
p.plane("float_may", (6.5, 0.2, 0.6), (8.0, 3.6), goldcloud(50, 27, 0.2), facing="x", glow=True)
p.plane("float_may", (-6.5, 0.2, 0.6), (8.0, 3.6), goldcloud(50, 27, 0.7), facing="x", glow=True)
p.plane("float_may", (0, 0.3, 6.0), (9.0, 3.8), goldcloud(50, 27, 0.55), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


def eyes(anim, side, shut):
    p.animate(anim, f"eye_{side}", "scale", lambda k: HIDE if shut(k) else SHOW)
    p.animate(anim, f"lid_{side}", "scale", lambda k: SHOW if shut(k) else HIDE)


def blink(anim, on):
    for side in ("l", "r", "c"):
        eyes(anim, side, on)


def talk(anim, on):
    p.animate(anim, "float_mieng", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


def orbit(anim, speed, radius, height, wave=1.4):
    for i, name in enumerate(ORB):
        def pos(k, i=i):
            a = TAU * (speed * k + i / len(ORB)) + 0.35
            return (radius * math.cos(a), height - 8.0 + wave * S(a * 2 + i), radius * 0.8 * S(a))
        p.animate(anim, name, "position", pos)


BONES = ("root", "bo", "than", "body", "head", "arm_l", "arm_r", "leg_l", "leg_r", "anten_l", "anten_r", "mieng")
EXTRA = ("float_mua", "float_phun", "float_chu", "float_sang", "float_bao", "float_zz", "float_may", "float_mieng")

for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    for name in ("float_vang", "float_coc", "float_tui", "float_roi"):
        p.animate(anim, name, "position", still)
    p.animate(anim, "float_roi", "scale", lambda k: SHOW)
    p.animate(anim, "than", "position", lambda k: (0, 0.18 * S(TAU * 2 * k), 0))
    p.animate(anim, "float_vang", "position", lambda k: (0, 0.25 + 0.25 * S(TAU * 2 * k + 1.2), 0))
    orbit(anim, 1, 8.6, 6.6)

# cho: phe phay quat, ngam nghia thoi vang, coc nhay mot cai
fanning = lambda k: 0.12 < k < 0.42 or 0.66 < k < 0.82
p.animate("idle", "arm_r", "rotation", lambda k: (0, 0, 22.5 if fanning(k) and int(k * 24) % 2 else 0))
p.animate("idle", "arm_r", "position", lambda k: (0, 0.6 * win(k, 0.1, 0.44) + 0.6 * win(k, 0.64, 0.84), 0))
p.animate("idle", "float_vang", "position", lambda k: (0, 0.25 + 0.25 * S(TAU * 2 * k + 1.2) + 1.0 * win(k, 0.46, 0.64), 0))
p.animate("idle", "head", "position", lambda k: (-0.2 * win(k, 0.46, 0.64), 0, 0))
p.animate("idle", "float_coc", "position", lambda k: (0, 1.2 * S(math.pi * min(1.0, max(0.0, (k - 0.7) / 0.14))), 0))
blink("idle", lambda k: 0.2 < k < 0.23 or 0.88 < k < 0.91)
talk("idle", lambda k: 0.5 < k < 0.62)

# di chuyen: nui xu cuoi may vang, nghieng ve truoc, xu keo theo sau
p.animate("fly", "root", "position", lambda k: (0, 1.8 + 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "than", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "head", "rotation", lambda k: (-22.5, 0, 0))
p.animate("fly", "float_may", "scale", lambda k: SHOW)
p.animate("fly", "arm_r", "rotation", lambda k: (0, 0, 22.5 if S(TAU * 3 * k) > 0 else 0))
p.animate("fly", "anten_l", "rotation", lambda k: (0, 0, 22.5 if S(TAU * 3 * k) > 0 else 0))
p.animate("fly", "anten_r", "rotation", lambda k: (0, 0, -22.5 if S(TAU * 3 * k) > 0 else 0))
talk("fly", lambda k: True)
orbit("fly", 2, 9.0, 7.0)

# vui: than tai nhay len xoay mot vong, tung thoi vang, mua xu, coc phun tien, chu PHAT TAI
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.72)))
toss = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.14) / 0.68)))
p.animate("happy", "bo", "position", lambda k: (0, 2.2 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.2) / 0.45)), 0))
p.animate("happy", "float_vang", "position", lambda k: (-1.0 * toss(k), 5.6 * toss(k) + 0.25, 0))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, 22.5 if 0.12 < k < 0.84 else 0))
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, (22.5 if int(k * 16) % 2 else 0) if 0.1 < k < 0.9 else 0))
p.animate("happy", "arm_r", "position", lambda k: (0, 1.2 * win(k, 0.08, 0.92), 0))
for s, n in ((1, "l"), (-1, "r")):
    p.animate("happy", f"anten_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 if int(k * 14) % 2 else 0))
p.animate("happy", "float_mua", "scale", pop(0.1, 0.98))
p.animate("happy", "float_phun", "scale", pop(0.14, 0.94))
p.animate("happy", "float_chu", "scale", pop(0.24, 0.96))
p.animate("happy", "float_chu", "position", lambda k: (0, 1.2 + 0.4 * S(TAU * 3 * k), 0))
p.animate("happy", "float_sang", "scale", pop(0.2, 0.9))
p.animate("happy", "float_coc", "position", lambda k: (0, 2.0 * abs(S(TAU * 1.5 * k)) * win(k, 0.08, 0.92), 0))
p.animate("happy", "float_tui", "position", lambda k: (0, 1.3 * abs(S(TAU * 2 * k + 1.57)) * win(k, 0.08, 0.92), 0))
p.animate("happy", "float_roi", "scale", lambda k: HIDE if 0.1 < k < 0.98 else SHOW)
blink("happy", lambda k: 0.2 < k < 0.84)
talk("happy", lambda k: True)
orbit("happy", 2, 9.4, 9.0, 2.4)

# chao: cui chuc phuc, nhay mat, dua thoi vang ra moi, phe quat, li xi va chu PHAT TAI
bow = lambda k: 0.08 < k < 0.28
offer = lambda k: win(k, 0.34, 0.92)
p.animate("greet", "than", "rotation", lambda k: (22.5 if bow(k) else 0, 0, 0))
for side in ("l", "c"):
    eyes("greet", side, bow)
eyes("greet", "r", lambda k: bow(k) or 0.44 < k < 0.78)
p.animate("greet", "float_vang", "position", lambda k: (-0.4 * offer(k), 0.25 + 1.0 * offer(k), -1.3 * offer(k)))
p.animate("greet", "arm_l", "position", lambda k: (0, 0.3 * offer(k), -0.6 * offer(k)))
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, 22.5 if 0.36 < k < 0.9 and int(k * 14) % 2 else 0))
p.animate("greet", "arm_r", "position", lambda k: (0, 0.9 * offer(k), 0))
p.animate("greet", "float_chu", "scale", lambda k: (max(0.01, min(1.0, (k - 0.36) / 0.16, (0.97 - k) / 0.07)), 1, 1) if 0.36 < k < 0.97 else HIDE)
p.animate("greet", "float_bao", "scale", pop(0.46, 0.96))
p.animate("greet", "float_bao", "position", lambda k: (0, 1.0 * offer(k), 0))
p.animate("greet", "float_sang", "scale", pop(0.4, 0.92))
talk("greet", lambda k: 0.34 < k < 0.92)

# ngu: guc dau, om vang, quat ha xuong, xu ngung roi
p.animate("sleep", "than", "position", lambda k: (0, -0.25 + 0.15 * S(TAU * k), 0))
p.animate("sleep", "head", "rotation", lambda k: (0, 0, 22.5))
p.animate("sleep", "head", "position", lambda k: (0, -0.45 + 0.1 * S(TAU * k), -0.15))
p.animate("sleep", "arm_r", "position", lambda k: (0, -0.5, 0))
p.animate("sleep", "float_vang", "position", lambda k: (0, 0.1 * S(TAU * k), 0))
p.animate("sleep", "float_roi", "scale", lambda k: HIDE)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "position", lambda k: (0, 0.6 * S(TAU * k), 0))
blink("sleep", lambda k: True)
talk("sleep", lambda k: False)
orbit("sleep", 0.5, 8.2, 3.6, 0.4)

p.spawn_style, p.despawn_style = "drop", "ascend"
p.save()

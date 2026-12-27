"""Phu Thuy Trang Luoi Liem (than thoai, nhan vat): co phu thuy nho toc cam ngoi nghieng tren choi bay, non
chop rong vanh dinh sao, ao choang tim, dua phep, meo den, den sao, trang khuyet sau lung, binh thuoc va doi."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, mandala

p = Pet(72, "phu_thuy", "Phu Thuy Trang Khuyet", "[than thoai] nhan vat",
        "Tieu phu thuy toc cam cuoi choi qua trang khuyet: vay dua hoa phep, meo den, den sao, binh thuoc va dan doi vay quanh")

SKIN, SKIN_L, SKIN_D = "#ffdcc0", "#ffecd8", "#f0b898"
HAIR, HAIR_L, HAIR_D = "#f27a2c", "#ffb058", "#c04c18"
VIO, VIO_L, VIO_D = "#5c2ca4", "#8450d0", "#3c1874"
GOLD, GOLD_L, GOLD_D = "#ffc83c", "#fff09c", "#c4821c"
WOOD, WOOD_L = "#8c5028", "#bc7c44"
INK = "#2a1438"


def star(d, x, y, r, col):
    d.polygon([(x, y - r), (x + r * 0.3, y - r * 0.3), (x + r, y), (x + r * 0.3, y + r * 0.3), (x, y + r), (x - r * 0.3, y + r * 0.3), (x - r, y), (x - r * 0.3, y - r * 0.3)], fill=col)


def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, 0), (W, 0)], fill=SKIN_L)


def hair(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=HAIR)
    for x in range(1, W, 3):
        d.line([(x, (x * 7) % 4), (x, H - (x * 5) % 6)], fill=HAIR_L if x % 2 else HAIR_D)
    band = 3 + round(1.5 * S(TAU * t))
    if H > 10:
        for x in range(0, W, 2):
            d.point((x, band + (x % 4) // 2), fill="#ffd890")


hair.animated = True


def robe(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=VIO)
    d.line([(0, 0), (W, 0)], fill=VIO_L)
    for x in range(3, W, 6):
        d.line([(x, 1), (x, H)], fill=VIO_D)
    for i in range(W * H // 130):
        x, y = 2 + (i * 19 + W) % max(1, W - 4), 2 + (i * 13 + H) % max(1, H - 4)
        star(d, x, y, 2 if (t * 2 + i * 0.31) % 1 < 0.5 else 1, GOLD_L)


robe.animated = True


def hem(d, t, W, H):
    robe(d, t, W, H)
    if H >= 5:
        d.rectangle([0, H - 4, W, H], fill=GOLD)
        d.line([(0, H - 4), (W, H - 4)], fill=GOLD_L)
        for x in range(1, W, 5):
            d.polygon([(x, H - 1), (x + 2, H - 3), (x + 4, H - 1)], fill=VIO_D)


hem.animated = True


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    if min(W, H) >= 4:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        x = int((t * 2 % 1) * (W + H + 12)) - H - 6
        d.line([(x, H), (x + H, 0)], fill=GOLD_L, width=2)


gold.animated = True


def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD)
    d.line([(0, 0), (W, 0)], fill=WOOD_L)
    for x in range(3, W, 9):
        d.line([(x, H // 2), (x + 4, H // 2)], fill="#6c3818")


def straw(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#e8a83c")
    for y in range(0, H, 2):
        d.line([(0, y), (W, y)], fill="#ffd868" if y % 4 == 0 else "#b87420")
    for x in range(2, W, 5):
        d.point((x, (x * 3) % max(1, H)), fill="#fff0a8")


def stocking(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f4ecff")
    for y in range(1, H, 4):
        d.rectangle([0, y, W, y + 1], fill=VIO_L)


def boot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=INK)
    d.line([(0, 0), (W, 0)], fill="#6c4890")
    if min(W, H) >= 5:
        d.rectangle([W // 2 - 1, H // 2 - 1, W // 2 + 1, H // 2 + 1], fill=GOLD)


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


p.bone("bo", (0, 6.0, 0), "root")

# ---------------- choi bay ----------------
p.bone("choi", (0, 6.0, 0), "bo")
block("choi", (0, 6.0, 0), (13.6, 0.85, 0.85), WOOD, wood)
block("choi", (7.6, 6.45, 0), (2.6, 0.75, 0.75), WOOD, wood, rot=(0, 0, 22.5))
block("choi", (9.0, 7.45, 0), (0.75, 1.6, 0.75), WOOD, wood, rot=(0, 0, -22.5))
block("choi", (-6.7, 6.0, 0), (1.0, 1.7, 1.7), GOLD, gold)
block("choi", (-8.2, 5.95, 0), (2.2, 2.1, 2.1), "#e8a83c", straw)
block("choi", (-9.9, 5.8, 0), (1.6, 2.9, 2.4), "#e8a83c", straw)
block("choi", (-7.6, 5.95, 0), (0.5, 2.4, 2.4), VIO, robe)


def bristle(d, t, img):
    for i in range(13):
        ang = -0.62 + i * 0.104
        ln = 26 + (i * 7) % 9 + 1.5 * S(TAU * (t * 2 + i / 5))
        ex, ey = 33 - ln * math.cos(ang), 16 + ln * S(ang)
        d.line([(33, 16), (ex, ey)], fill=((255, 216, 104, 255), (232, 168, 60, 255), (184, 116, 32, 255))[i % 3], width=2)


# nhin tu truoc: -x nam ben phai anh -> lat lai de long choi xoe ra ngoai
def bristle_out(t):
    img = Image.new("RGBA", (34, 32))
    bristle(ImageDraw.Draw(img), t, img)
    return img.transpose(Image.FLIP_LEFT_RIGHT)


bristle_out.animated = True
p.plane("choi", (-10.6, 5.6, 0), (5.2, 4.9), bristle_out)


def lantern(d, t, img):
    sw = round(1.3 * S(TAU * t * 2))
    d.line([(8, 0), (8 + sw, 8)], fill=(255, 216, 96, 255))
    x = 8 + sw
    d.ellipse([x - 7, 7, x + 7, 21], fill=(255, 224, 96, 90))
    d.polygon([(x - 5, 11), (x, 7), (x + 5, 11), (x + 4, 19), (x, 22), (x - 4, 19)], fill=(255, 236, 140, 255), outline=(176, 112, 24, 255))
    star(d, x, 15, 3 + (1 if (t * 4) % 1 < 0.5 else 0), (255, 252, 230, 255))
    d.line([(x, 22), (x + sw, 26)], fill=(224, 60, 96, 255), width=2)


p.plane("choi", (9.4, 5.5, -0.5), (3.2, 5.2), img_art(17, 28, lantern, True), glow=True)

# ---------------- than ----------------
p.bone("than", (0, 6.8, 0), "bo")
block("than", (0, 9.0, 0.2), (3.8, 3.2, 2.8), VIO, robe)
block("than", (0, 9.4, 0.2), (4.4, 2.0, 2.4), VIO, robe)
# vay xoe
block("than", (0, 7.35, 0.3), (5.4, 1.5, 4.0), VIO, hem)
block("than", (0, 7.0, 0.3), (6.4, 1.0, 3.2), VIO, hem)
block("than", (0, 7.95, 0.25), (4.3, 0.6, 3.3), GOLD, gold)


def buckle(d, t, img):
    d.ellipse([0, 0, 12, 12], fill=(255, 200, 60, 255), outline=(196, 130, 28, 255))
    star(d, 6, 6, 5, (96, 232, 208, 255))
    d.point((6, 6), fill=(255, 255, 255, 255))


p.plane("than", (0, 7.95, -1.5), (1.5, 1.5), img_art(13, 13, buckle), glow=True)


def collar(d, t, img):
    d.polygon([(0, 0), (12, 0), (7, 7)], fill=(244, 236, 255, 255), outline=(150, 120, 200, 255))
    d.polygon([(12, 0), (24, 0), (17, 7)], fill=(244, 236, 255, 255), outline=(150, 120, 200, 255))
    d.ellipse([10, 1, 14, 5], fill=(224, 56, 96, 255))


p.plane("than", (0, 10.15, -1.32), (3.6, 1.2), img_art(25, 8, collar))

# chan ngoi nghieng phia truoc choi
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 1.2, 6.9, -0.6), "bo")
    block(b, (s * 1.25, 6.85, -1.3), (1.5, 1.2, 2.8), "#f4ecff", stocking)
    block(b, (s * 1.35, 5.3, -2.45), (1.35, 2.6, 1.35), "#f4ecff", stocking)
    block(b, (s * 1.4, 3.6, -2.55), (1.7, 1.2, 1.7), INK, boot)
    block(b, (s * 1.4, 3.25, -3.6), (1.3, 0.7, 1.0), INK, boot)
    block(b, (s * 1.4, 3.65, -4.15), (0.6, 0.7, 0.5), GOLD, gold)

# tay: tay trai (+x) vin choi, tay phai gio dua phep
p.bone("arm_l", (2.3, 10.0, 0), "than")
block("arm_l", (2.6, 8.9, -0.1), (1.2, 2.4, 1.4), VIO, robe)
block("arm_l", (2.85, 7.55, -0.5), (1.5, 0.6, 1.6), GOLD, gold)
block("arm_l", (2.95, 6.9, -0.6), (1.1, 1.0, 1.2), SKIN, skin)
p.bone("arm_r", (-2.3, 10.0, 0), "than")
block("arm_r", (-3.3, 9.7, -0.3), (2.8, 1.3, 1.4), VIO, robe)
block("arm_r", (-4.7, 10.3, -0.8), (1.3, 1.8, 1.3), VIO, robe)
block("arm_r", (-4.8, 11.35, -0.95), (1.6, 0.6, 1.6), GOLD, gold)
block("arm_r", (-4.85, 12.0, -1.05), (1.1, 1.0, 1.1), SKIN, skin)
block("arm_r", (-5.45, 13.4, -1.15), (0.45, 2.9, 0.45), WOOD, wood, rot=(0, 0, 22.5))


def wand_star(d, t, img):
    d.ellipse([1, 1, 19, 19], fill=(255, 236, 140, 80))
    r = 8 + 1.5 * S(TAU * t * 3)
    pts = []
    for i in range(10):
        a = TAU * i / 10 - math.pi / 2
        k = r if i % 2 == 0 else r * 0.45
        pts.append((10 + k * math.cos(a), 10 + k * S(a)))
    d.polygon(pts, fill=(255, 224, 80, 255), outline=(200, 120, 24, 255))
    d.ellipse([8, 8, 12, 12], fill=(255, 255, 230, 255))


p.plane("arm_r", (-6.2, 15.3, -1.2), (2.8, 2.8), img_art(21, 21, wand_star, True), glow=True)

# ---------------- dau ----------------
p.bone("head", (0, 10.6, 0), "than")
block("head", (0, 13.0, 0), (6.4, 5.2, 5.0), SKIN, skin)
block("head", (0, 12.9, 0), (6.9, 3.8, 4.4), SKIN, skin)
block("head", (0, 12.8, 0.05), (5.4, 5.6, 4.6), SKIN, skin)
# toc: khoi sau, mai, lon hai ben
block("head", (0, 13.5, 1.2), (7.6, 5.2, 3.8), HAIR, hair)
block("head", (0, 13.0, 1.7), (6.6, 6.6, 3.0), HAIR, hair)
block("head", (0, 15.5, -0.1), (7.2, 1.3, 5.4), HAIR, hair)
for s in (1, -1):
    block("head", (s * 3.45, 12.9, -0.4), (0.9, 4.8, 3.2), HAIR, hair)
    block("head", (s * 3.25, 11.0, -1.9), (0.9, 2.6, 0.9), HAIR, hair)


def bangs(d, t, img):
    d.rectangle([0, 0, 55, 5], fill=(242, 122, 44, 255))
    for x, w, ln in ((0, 9, 19), (7, 10, 11), (15, 11, 8), (24, 12, 13), (34, 10, 8), (41, 10, 11), (48, 8, 19)):
        d.polygon([(x, 3), (x + w, 3), (x + w * 0.45, ln)], fill=(242, 122, 44, 255), outline=(192, 76, 24, 255))
        d.line([(x + w * 0.45, 2), (x + w * 0.45, ln - 4)], fill=(255, 176, 88, 255))
    d.rectangle([0, 0, 55, 3], fill=(242, 122, 44, 255))


p.plane("head", (0, 14.45, -2.62), (7.0, 3.0), img_art(56, 24, bangs))
def backhair(d, t, img):
    for i, (x, ln) in enumerate(((0, 40), (8, 47), (17, 43), (26, 47), (34, 40))):
        sw = 1.4 * S(TAU * (t + i / 5))
        d.polygon([(x, 6), (x + 14, 6), (x + 11 + sw, ln - 6), (x + 7 + sw, ln), (x + 3 + sw, ln - 6)], fill=(242, 122, 44, 255), outline=(176, 64, 20, 255))
        d.line([(x + 5, 10), (x + 6 + sw, ln - 9)], fill=(255, 184, 92, 255), width=2)
        d.line([(x + 10, 14), (x + 9 + sw, ln - 12)], fill=(204, 88, 28, 255))


p.plane("head", (0, 11.6, 3.35), (7.6, 7.6), img_art(48, 48, backhair, True))


def bow(d, t, img):
    fill, rim = (108, 56, 188, 255), (255, 200, 60, 255)
    sw = round(1.2 * S(TAU * t * 2))
    d.polygon([(15, 9), (2, 2), (1, 16)], fill=fill, outline=rim)
    d.polygon([(16, 9), (29, 2), (30, 16)], fill=fill, outline=rim)
    d.polygon([(13, 11), (8 + sw, 27), (13 + sw, 24), (16, 12)], fill=fill, outline=rim)
    d.polygon([(18, 11), (23 + sw, 27), (18 + sw, 24), (15, 12)], fill=fill, outline=rim)
    d.ellipse([11, 5, 20, 14], fill=(255, 200, 60, 255), outline=(188, 120, 24, 255))
    star(d, 15.5, 9.5, 4, (255, 252, 224, 255))


p.plane("head", (0, 13.4, 3.62), (4.8, 4.4), img_art(32, 29, bow, True), glow=True)


FZ = -2.5
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.5, 12.6, FZ - 0.04), "head")
    p.plane(f"eye_{n}", (s * 1.5, 12.6, FZ - 0.08), (1.9, 2.3), eye("#14a064", "#90ffc0", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.5, 12.6, FZ - 0.1), "head")
    p.plane(f"lid_{n}", (s * 1.5, 12.6, FZ - 0.13), (2.0, 2.35), lid(INK))


def blush(d, t, img):
    d.ellipse([0, 0, 7, 4], fill=(255, 112, 128, 220))
    d.point((2, 1), fill=(255, 196, 200, 255))


for s in (1, -1):
    p.plane("head", (s * 2.45, 11.2, FZ - 0.08), (1.25, 0.8), img_art(8, 5, blush))
p.bone("mieng", (0, 10.95, FZ - 0.05), "head")
p.plane("mieng", (0, 10.95, FZ - 0.11), (1.4, 0.7), img_art(9, 5, lambda d, t, img: d.line([(1, 1), (3, 3), (5, 3), (7, 1)], fill=(144, 48, 56, 255))))
p.bone("float_mieng", (0, 10.9, FZ - 0.07), "head")
p.plane("float_mieng", (0, 10.85, FZ - 0.13), (1.6, 1.2), img_art(10, 8, lambda d, t, img: (
    d.chord([0, -4, 9, 7], 0, 180, fill=(144, 40, 64, 255), outline=(108, 32, 48, 255)), d.ellipse([3, 4, 6, 6], fill=(255, 128, 140, 255)))))


def braid(side):
    def fn(d, t, img):
        for i in range(8):
            u = i / 7
            x = 8 + side * 4 * u * u + side * 2.2 * S(TAU * (t + u * 0.7)) * u
            y = 4 + i * 4.3
            r = 4.2 - 1.6 * u
            d.ellipse([x - r, y - r * 0.9, x + r, y + r * 0.9], fill=(242, 122, 44, 255), outline=(176, 64, 20, 255))
            d.arc([x - r + 1, y - r * 0.9 + 1, x + r - 1, y + r * 0.9 - 1], 200, 290, fill=(255, 188, 96, 255))
        x = 8 + side * 4 + side * 2.2 * S(TAU * (t + 0.7))
        d.rectangle([x - 3, 34, x + 3, 36], fill=(96, 232, 208, 255))
        d.polygon([(x - 2, 37), (x + 2, 37), (x + side * 3, 44), (x, 40), (x - 1, 43)], fill=(255, 152, 64, 255))
    return fn


for s, n in ((1, "0"), (-1, "1")):
    f = p.bone(f"float_toc{n}", (s * 3.9, 11.8, -0.6), "head")
    p.plane(f, (s * 4.3, 9.3, -0.9), (2.9, 8.2), img_art(16, 46, braid(-s), True))

# ---------------- non phu thuy ----------------
p.bone("non", (0, 15.8, 0.2), "head")


def brim(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=VIO_D)
    d.line([(0, 0), (W, 0)], fill=VIO_L)
    if H >= 3:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD)


block("non", (0, 16.15, 0.2), (11.6, 0.55, 7.2), VIO_D, brim, up=robe)
block("non", (0, 16.13, 0.2), (7.6, 0.55, 11.0), VIO_D, brim, up=robe)
block("non", (0, 16.11, 0.2), (10.0, 0.55, 9.4), VIO_D, brim, up=robe)
block("non", (0, 17.2, 0.4), (6.6, 1.7, 5.8), VIO, robe)
block("non", (0, 18.75, 0.6), (5.0, 1.6, 4.4), VIO, robe)
block("non", (0.3, 20.2, 0.9), (3.6, 1.5, 3.2), VIO, robe)
block("non", (1.2, 21.3, 1.2), (2.4, 1.4, 2.2), VIO, robe, rot=(0, 0, -22.5))
block("non", (2.55, 21.95, 1.4), (2.0, 1.1, 1.6), VIO, robe, rot=(0, 0, -45))
block("non", (3.7, 21.3, 1.45), (0.9, 1.5, 0.9), VIO, robe, rot=(0, 0, 22.5))
block("non", (0, 16.85, 0.4), (6.9, 0.8, 6.1), GOLD, gold)


def hat_gem(d, t, img):
    d.ellipse([1, 1, 17, 17], fill=(255, 200, 60, 255), outline=(188, 120, 24, 255))
    d.ellipse([4, 4, 14, 14], fill=(36, 24, 92, 255))
    d.pieslice([5, 5, 13, 13], 50, 310, fill=(255, 240, 160, 255))
    d.ellipse([8, 5, 14, 12], fill=(36, 24, 92, 255))
    if (t * 2) % 1 < 0.5:
        star(d, 12, 8, 2, (255, 255, 255, 255))


p.plane("non", (-1.6, 17.3, -2.75), (2.2, 2.2), img_art(19, 19, hat_gem, True), glow=True)
p.bone("float_saonon", (3.8, 20.6, 1.4), "non")


def charm(d, t, img):
    sw = round(1.5 * S(TAU * t * 2))
    d.line([(7, 0), (7 + sw, 7)], fill=(255, 216, 96, 255))
    star(d, 7 + sw, 12, 6, (255, 224, 80, 255))
    star(d, 7 + sw, 12, 3, (255, 252, 224, 255))


p.plane("float_saonon", (3.9, 19.2, 0.6), (2.0, 2.8), img_art(15, 20, charm, True), glow=True)


# ---------------- ao choang ----------------
def cape(d, t, img):
    pts = [(14, 0), (34, 0)]
    for i in range(9):
        u = i / 8
        x = 47 - 46 * u
        y = 36 + 4 * (i % 2) + 2.5 * S(TAU * (t * 2 + u * 1.5))
        pts.append((x, y))
    d.polygon(pts, fill=(60, 24, 116, 255), outline=(255, 200, 60, 255))
    for k, x in enumerate((14, 24, 34)):
        d.line([(x, 3), (x + (k - 1) * 8, 32)], fill=(132, 80, 208, 255), width=2)
    for i, (x, y) in enumerate(((9, 30), (19, 20), (31, 27), (39, 32), (25, 9))):
        star(d, x, y, 3 if (t * 3 + i * 0.23) % 1 < 0.5 else 2, (255, 236, 140, 255))


p.bone("ao", (0, 10.4, 1.9), "than")
p.plane("ao", (0, 7.7, 2.9), (10.6, 9.2), img_art(48, 42, cape, True))


# ---------------- meo den ----------------
def fur(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#2c2440")
    d.line([(0, 0), (W, 0)], fill="#5c4c80")
    for x in range(2, W - 1, 4):
        d.point((x, 2 + (x * 3) % max(1, H - 2)), fill="#443860")


p.bone("meo", (5.6, 6.5, 0), "choi")
block("meo", (5.6, 7.35, 0.1), (2.3, 1.9, 2.1), "#2c2440", fur)
block("meo", (5.6, 7.55, -0.2), (1.8, 2.2, 1.7), "#2c2440", fur)
p.bone("daumeo", (5.6, 8.6, -0.3), "meo")
block("daumeo", (5.6, 9.4, -0.4), (2.8, 2.1, 2.2), "#2c2440", fur)
block("daumeo", (5.6, 9.4, -0.4), (2.2, 2.5, 2.0), "#2c2440", fur)
for s in (1, -1):
    block("daumeo", (5.6 + s * 0.95, 10.85, -0.4), (0.7, 0.9, 0.6), "#2c2440", fur, rot=(0, 0, -s * 22.5))


def cat_face(closed):
    def fn(d, t, img):
        for x in (3, 13):
            if closed or (t % 1) > 0.93:
                d.line([(x - 2, 5), (x, 6), (x + 3, 5)], fill=(255, 216, 80, 255))
            else:
                d.ellipse([x - 2, 2, x + 3, 8], fill=(255, 216, 80, 255))
                d.line([(x, 3), (x, 7)], fill=(32, 20, 40, 255), width=1)
                d.point((x + 1, 3), fill=(255, 255, 255, 255))
        d.point((8, 9), fill=(255, 128, 160, 255))
        d.point((9, 9), fill=(255, 128, 160, 255))
        d.line([(7, 11), (8, 10), (9, 10), (10, 11)], fill=(200, 180, 224, 255))
    return fn


p.bone("matmeo", (5.6, 9.3, -1.55), "daumeo")
p.plane("matmeo", (5.6, 9.3, -1.56), (2.4, 1.7), img_art(18, 13, cat_face(False), True), glow=True)
p.bone("float_matngu", (5.6, 9.3, -1.5), "daumeo")
p.plane("float_matngu", (5.6, 9.3, -1.62), (2.4, 1.7), img_art(18, 13, cat_face(True)), glow=True)
block("meo", (5.6, 7.9, -1.25), (1.9, 0.35, 0.3), "#e0385c", lambda d, t, W, H: d.rectangle([0, 0, W, H], fill="#e0385c"))
p.bone("duoimeo", (6.6, 6.8, 0.8), "meo")
block("duoimeo", (7.3, 7.0, 0.9), (1.6, 0.65, 0.65), "#2c2440", fur)
block("duoimeo", (8.1, 7.9, 0.9), (0.65, 1.9, 0.65), "#2c2440", fur, rot=(0, 0, -22.5))
block("duoimeo", (8.2, 9.2, 0.9), (0.65, 1.1, 0.65), "#2c2440", fur, rot=(0, 0, 22.5))


# ---------------- trang khuyet, vong phep ----------------
def moon(d, t, img):
    d.ellipse([2, 2, 93, 93], fill=(255, 224, 112, 255), outline=(224, 156, 40, 255), width=2)
    d.arc([7, 7, 88, 88], 110, 250, fill=(255, 248, 190, 255), width=4)
    for x, y, r in ((16, 36, 5), (21, 62, 3), (36, 78, 4)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(244, 200, 80, 255))
    d.ellipse([24, -8, 108, 76], fill=(0, 0, 0, 0))


p.bone("float_trang", (0, 13.5, 4.2), "bo")
p.plane("float_trang", (0.8, 13.5, 4.4), (20, 20), img_art(96, 96, moon), glow=True)
p.bone("ring", (0, 0.6, 0), "root")
p.plane("ring", (0, 0.5, 0), (19, 19), mandala(64, (190, 130, 255), (96, 232, 208), 7, 70), facing="y", glow=True)


# ---------------- binh thuoc, doi, hieu ung ----------------
def potion(col, shape):
    def fn(d, t, img):
        light = tuple(min(255, c + 70) for c in col) + (255,)
        d.rectangle([6, 1, 9, 3], fill=(168, 104, 56, 255))
        d.rectangle([6, 3, 9, 6], fill=(220, 240, 255, 230), outline=(120, 140, 190, 255))
        if shape == 0:
            d.ellipse([2, 5, 13, 17], fill=(220, 240, 255, 150), outline=(120, 140, 190, 255))
            d.chord([3, 6, 12, 16], -10, 190, fill=col + (255,))
        elif shape == 1:
            d.polygon([(6, 6), (9, 6), (14, 17), (1, 17)], fill=(220, 240, 255, 150), outline=(120, 140, 190, 255))
            d.polygon([(5, 11), (10, 11), (13, 16), (2, 16)], fill=col + (255,))
        else:
            d.rectangle([3, 6, 12, 17], fill=(220, 240, 255, 150), outline=(120, 140, 190, 255))
            d.rectangle([4, 9, 11, 16], fill=col + (255,))
        y = 15 - int((t * 3) % 1 * 5)
        d.point((6, y), fill=light)
        d.point((9, max(9, y - 3)), fill=light)
        d.line([(4, 8), (4, 11)], fill=(255, 255, 255, 255))
    return fn


for i, (col, shape) in enumerate((((240, 72, 128), 0), ((64, 208, 180), 1), ((120, 128, 255), 2))):
    a = TAU * i / 3
    pos = (10.0 * math.cos(a), 5.0, 7.0 * S(a))
    f = p.bone(f"float_binh{i}", pos, "root")
    p.plane(f, pos, (2.3, 2.7), img_art(16, 19, potion(col, shape), True), glow=True)


def bat(d, t, img):
    up = S(TAU * t * 4)
    body = (72, 40, 112, 255)
    for s in (1, -1):
        d.polygon([(15, 8), (15 + s * 6, 6 - 5 * up), (15 + s * 14, 8 - 6 * up), (15 + s * 10, 9 - up), (15 + s * 7, 12 - up), (15 + s * 4, 10)], fill=body, outline=(150, 108, 208, 255))
    d.ellipse([12, 5, 18, 13], fill=body)
    for x in (12, 17):
        d.polygon([(x, 6), (x + 1, 2), (x + 2, 6)], fill=body)
    for x in (13, 16):
        d.point((x, 8), fill=(255, 220, 90, 255))


for i, c in enumerate(((11.0, 18.0, 0.5), (-10.0, 20.0, 1.0))):
    f = p.bone(f"float_doi{i}", c, "root")
    p.plane(f, c, (4.2, 2.3), img_art(30, 16, bat, True))


def trail(d, t, img):
    cols = ((255, 236, 140), (190, 140, 255), (120, 240, 216))
    for i in range(16):
        u = (t * 2 + i * 0.0625) % 1
        x = 4 + 38 * u
        y = 16 + S(TAU * (u * 1.5 + i / 5)) * (3 + 10 * u)
        star(d, x, y, max(1, 4 * (1 - u)), cols[i % 3] + (255,))


p.bone("float_vet", (-12.0, 6, 0), "bo")
p.plane("float_vet", (-13.6, 5.8, 0.3), (7.4, 5.6), img_art(46, 32, trail, True), glow=True)


def spell(d, t, img):
    c = 47.5
    for r, col in ((44, (255, 232, 120, 255)), (32, (190, 140, 255, 255))):
        d.ellipse([c - r, c - r, c + r, c + r], outline=col, width=2)
    for i in range(10):
        a = TAU * i / 10 + t * TAU / 2
        star(d, c + 38 * math.cos(a), c + 38 * S(a), 5, (255, 252, 210, 255))
        d.line([(c + 16 * math.cos(a), c + 16 * S(a)), (c + 31 * math.cos(a), c + 31 * S(a))], fill=(120, 240, 216, 255), width=2)
    pts = [(c + 28 * math.cos(TAU * i * 2 / 5 - math.pi / 2 - t * TAU / 5), c + 28 * S(TAU * i * 2 / 5 - math.pi / 2 - t * TAU / 5)) for i in range(6)]
    d.line(pts, fill=(255, 232, 120, 255), width=2)


p.bone("float_phep", (-7.0, 16, -3), "root")
p.plane("float_phep", (-7.4, 16, -3.2), (9, 9), img_art(96, 96, spell, True), glow=True)


def fireworks(d, t, img):
    cols = ((255, 120, 160), (255, 232, 110), (120, 240, 216), (190, 150, 255))
    for k, (cx, cy) in enumerate(((16, 18), (80, 14), (84, 70), (12, 66))):
        u = (t * 2 + k * 0.27) % 1
        r = 3 + 13 * u
        for i in range(8):
            a = TAU * i / 8 + k
            x, y = cx + r * math.cos(a), cy + r * S(a)
            d.line([(cx + r * 0.5 * math.cos(a), cy + r * 0.5 * S(a)), (x, y)], fill=cols[k] + (255,))
            star(d, x, y, 3 * (1 - u) + 1, cols[k] + (255,))


p.bone("float_phao", (0, 12, -4), "root")
p.plane("float_phao", (0, 13, -5.0), (27, 27), img_art(96, 96, fireworks, True), glow=True)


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


p.bone("float_tim", (6.5, 17, -4), "root")
p.plane("float_tim", (6.5, 17, -4), (4.4, 3.8), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-6.5, 16, -4), "root")
p.plane("float_zz", (-6.5, 16, -4), (4.8, 4.8), img_art(18, 18, zzz, True), glow=True)
for i, c in enumerate(((-9.0, 11.0, -1), (8.5, 13.5, -1), (-4.0, 1.8, -5))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.8, 1.8), twinkle(("#fff2a8", "#e8d0ff", "#b8ffe8")[i]), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def window(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "choi", "than", "body", "head", "non", "ao", "arm_l", "arm_r", "leg_l", "leg_r", "meo", "daumeo", "duoimeo", "mieng")
EXTRA = ("float_mieng", "float_tim", "float_zz", "float_phep", "float_phao", "float_matngu", "float_vet")


def orbit(anim, speed, radius=1.0):
    for i in range(3):
        def pos(k, i=i):
            a0, a = TAU * i / 3, TAU * (k * speed + i / 3)
            return (-10.0 * radius * (math.cos(a) - math.cos(a0)) - 10.0 * (radius - 1) * math.cos(a0),
                    0.8 * S(2 * a), 7.0 * radius * (S(a) - S(a0)) + 7.0 * (radius - 1) * S(a0))
        p.animate(anim, f"float_binh{i}", "position", pos)


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in ("float_mieng", "float_matngu", "float_trang", "float_vet", "float_phep", "float_phao"):
        p.animate(anim, name, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "matmeo", "scale", lambda k: SHOW)
    p.animate(anim, "ring", "rotation", lambda k: (0, 360 * k, 0))
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.8 * S(TAU * (k + i / 3)), 0))
    for i in range(2):
        s = 1 if i == 0 else -1
        p.animate(anim, f"float_doi{i}", "position", lambda k, s=s: (s * 1.2 * S(TAU * k), 1.0 * S(TAU * 2 * k + s), 0))
    for n, s in (("0", 1), ("1", -1)):
        p.animate(anim, f"float_toc{n}", "position", lambda k, s=s: (s * 0.2 * S(TAU * 2 * k), 0, 0))
    p.animate(anim, "float_saonon", "position", lambda k: (0.3 * S(TAU * 2 * k), 0, 0))
    p.animate(anim, "bo", "position", lambda k: (0, 0.6 * S(TAU * k), 0))
    p.animate(anim, "leg_l", "position", lambda k: (0, 0.2 * S(TAU * 2 * k), 0.4 * S(TAU * 2 * k)))
    p.animate(anim, "leg_r", "position", lambda k: (0, -0.2 * S(TAU * 2 * k), -0.4 * S(TAU * 2 * k)))
    p.animate(anim, "duoimeo", "position", lambda k: (0, 0.25 * S(TAU * 2 * k), 0))
    orbit(anim, 1.0)

# cho: vay dua ve vong, meo nghieng dau, co nghieng nguoi ngam trang
wave = lambda k: window(k, 0.2, 0.62)
p.animate("idle", "arm_r", "position", lambda k: (0.5 * wave(k) * S(TAU * 6 * k), 0.7 * wave(k) * abs(S(TAU * 3 * k)), 0))
p.animate("idle", "head", "position", lambda k: (0.4 * S(TAU * k), -0.15 * window(k, 0.68, 0.95), 0))
p.animate("idle", "daumeo", "position", lambda k: (-0.4 * window(k, 0.68, 0.95), 0, 0))
p.animate("idle", "float_vet", "scale", lambda k: (0.6, 0.6, 0.6))

# bay: choi nghieng, lao vun vut, ao va toc tung bay, vet sao dai
p.animate("fly", "bo", "position", lambda k: (0, 1.6 + 1.1 * S(TAU * 2 * k), 0))
p.animate("fly", "bo", "rotation", lambda k: (0, 0, 22.5 if S(TAU * k) > -0.3 else 0))
p.animate("fly", "ao", "scale", lambda k: (1.12 + 0.08 * S(TAU * 4 * k), 1, 1))
p.animate("fly", "float_vet", "scale", lambda k: (1.2, 1.2, 1.2))
p.animate("fly", "non", "position", lambda k: (0, 0.35 * abs(S(TAU * 4 * k)), 0.3))
p.animate("fly", "arm_r", "position", lambda k: (-0.3, 0.3 * S(TAU * 4 * k), 0))
for n, s in (("0", 1), ("1", -1)):
    p.animate("fly", f"float_toc{n}", "position", lambda k, s=s: (s * (0.5 + 0.3 * S(TAU * 4 * k)), 0.8 + 0.3 * S(TAU * 4 * k + s), 0.2))
p.animate("fly", "float_mieng", "scale", lambda k: SHOW)
p.animate("fly", "mieng", "scale", lambda k: HIDE)
orbit("fly", 2.0)

# vui: lon mot vong ca choi, phao hoa phep
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.8)))
p.animate("happy", "bo", "position", lambda k: (0, 4.5 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.25) / 0.5)), 0))
p.animate("happy", "float_phao", "scale", pop(0.12, 0.96))
p.animate("happy", "float_tim", "scale", pop(0.2, 0.95))
p.animate("happy", "float_vet", "scale", lambda k: (1.2, 1.2, 1.2))
p.animate("happy", "arm_r", "position", lambda k: (-0.6, 0.8 * abs(S(TAU * 4 * k)), 0))
orbit("happy", 2.0, 1.15)
for n in ("l", "r"):
    p.animate("happy", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("happy", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("happy", "mieng", "scale", lambda k: HIDE)
p.animate("happy", "float_mieng", "scale", lambda k: SHOW)

# chao: nhac non, vung dua tao vong phep, nhay mat
tip = lambda k: window(k, 0.06, 0.34)
p.animate("greet", "non", "position", lambda k: (0, 1.6 * tip(k), -0.4 * tip(k)))
p.animate("greet", "head", "position", lambda k: (0, -0.5 * tip(k), -0.4 * tip(k)))
cast = lambda k: window(k, 0.35, 0.9)
p.animate("greet", "arm_r", "position", lambda k: (0.5 * cast(k) * math.cos(TAU * 6 * k), 0.5 * cast(k) * S(TAU * 6 * k), -0.6 * cast(k)))
p.animate("greet", "float_phep", "scale", pop(0.38, 0.95))
p.animate("greet", "float_tim", "scale", pop(0.55, 0.95))
p.animate("greet", "float_mieng", "scale", lambda k: SHOW if 0.38 < k < 0.9 else HIDE)
p.animate("greet", "mieng", "scale", lambda k: HIDE if 0.38 < k < 0.9 else SHOW)
p.animate("greet", "eye_l", "scale", lambda k: HIDE if 0.45 < k < 0.8 else SHOW)
p.animate("greet", "lid_l", "scale", lambda k: SHOW if 0.45 < k < 0.8 else HIDE)

# ngu: ha choi, non sup, meo ngu cung
p.animate("sleep", "bo", "position", lambda k: (0, -1.2 + 0.35 * S(TAU * k), 0))
p.animate("sleep", "head", "position", lambda k: (-0.5, -0.45 + 0.2 * S(TAU * k), -0.3))
p.animate("sleep", "non", "position", lambda k: (0, -0.85, -0.2))
p.animate("sleep", "arm_r", "position", lambda k: (0.6, -0.9, 0))
p.animate("sleep", "daumeo", "position", lambda k: (0.2, -0.6, -0.2))
p.animate("sleep", "matmeo", "scale", lambda k: HIDE)
p.animate("sleep", "float_matngu", "scale", lambda k: SHOW)
for n in ("l", "r"):
    p.animate("sleep", f"leg_{n}", "position", still)
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "comet", "ascend"
p.save()

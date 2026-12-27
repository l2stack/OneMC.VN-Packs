"""Tho Ca Rot (thuong): tho kem tai dai (mot tai cup), om cu ca rot giua vuon rau co hang rao,
ca rot moc dat, hoa cuc va buom. Cho: ve tai, gam ca rot; bay: nhay lo co; chao: vay tay."""
from PIL import Image, ImageDraw
import random
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(61, "tho_ca_rot", "Tho Ca Rot", "[thuong] con vat",
        "Tho kem tai dai om ca rot giua vuon rau: ve tai, gam ca rot, nhay lo co, buom bay quanh")

FUR, FUR_L, FUR_D = "#eaa862", "#ffc888", "#cc8444"
TAN, TAN_D = "#a4603a", "#804426"
PINKIN, PINK_D = "#ffaec0", "#e8708c"
ORANGE, ORANGE_D, ORANGE_L = "#ff8a22", "#d85c0c", "#ffb458"
INK = "#3c1c14"


def fur(base=FUR, hi=FUR_L, lo=FUR_D):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        rnd = random.Random(W * 17 + H * 5 + len(base) * ord(base[1]))
        for _ in range(max(1, W * H // 26)):
            x, y = rnd.randrange(W), rnd.randrange(H)
            c = hi if rnd.random() < 0.6 else lo
            d.line([(x, y), (x + rnd.choice((-1, 0, 1)), y + 1)], fill=c)
    return fn


cream = fur()
tan = fur(TAN, "#c07c50", TAN_D)
white = fur("#fff8ee", "#ffffff", "#eeddcc")


def block(bone, c, sz, color, fn, north=None, up=None, south=None, rot=None, pivot=None, mat="soft"):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), south or fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    kw = {}
    if rot:
        kw = {"rot": rot, "pivot": pivot or c}
    p.box(bone, c, sz, color, art=art, mat=mat, **kw)


# ---------------- vuon rau ----------------
def soil(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8a5a38")
    rnd = random.Random(W * 3 + H)
    for _ in range(max(2, W * H // 14)):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill="#a8744c" if rnd.random() < 0.55 else "#6a4028")
    d.line([(0, 0), (W, 0)], fill="#a8744c")


def furrow(d, t, W, H):
    soil(d, t, W, H)
    for y in range(4, H - 2, 8):
        d.line([(1, y), (W - 2, y)], fill="#64381f")
        d.line([(1, y + 1), (W - 2, y + 1)], fill="#a8744c")
    for x, y in ((2, 2), (W - 4, H // 2), (W // 3, H - 3)):
        d.rectangle([x, y, x + 1, y + 1], fill="#6cbc48")


for c, sz in (((0, 0.55, 0.4), (15.4, 1.1, 11.0)), ((0, 0.5, 0.4), (11.4, 1.0, 14.6)), ((0, 0.45, 0.4), (13.8, 0.9, 13.4))):
    block("root", c, sz, "#8a5a38", soil, up=furrow)


def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#c8925a")
    if min(W, H) < 5:
        return
    d.line([(1, 1), (1, H - 2)], fill="#e4b478")
    d.line([(W - 1, 0), (W - 1, H)], fill="#98663a")
    for y in range(3, H - 1, 5):
        d.line([(2, y), (max(2, W - 3), y)], fill="#a87444")


for x in (-6.0, -2.0, 2.0, 6.0):
    block("root", (x, 2.6, 6.6), (1.2, 3.6, 0.8), "#c8925a", wood)
    block("root", (x, 4.7, 6.6), (0.7, 0.6, 0.6), "#c8925a", wood)
block("root", (0, 3.2, 7.05), (13.6, 0.9, 0.5), "#c8925a", wood)


def leaves(phase):
    def art(t):
        img = Image.new("RGBA", (18, 18))
        d = ImageDraw.Draw(img)
        sway = 1.3 * S(TAU * (t * 2 + phase))
        for x, y, col in ((2, 4, (70, 168, 62, 255)), (16, 5, (70, 168, 62, 255)), (9, 0, (118, 204, 80, 255))):
            tx = x + sway
            d.line([(9, 17), (tx, y + 3)], fill=(56, 134, 50, 255), width=2)
            for i in range(4):
                u = i / 4
                px, py = tx + (9 - tx) * u * 0.6, y + 2 + (15 - y) * u * 0.6
                d.ellipse([px - 2.6, py - 1.6, px + 2.6, py + 1.6], fill=col)
                d.point((px, py - 1), fill=(176, 236, 130, 255))
        return img
    art.animated = True
    return art


def carrot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ORANGE)
    d.line([(1, 0), (1, H)], fill=ORANGE_L)
    d.line([(W - 1, 0), (W - 1, H)], fill=ORANGE_D)
    for y in range(2, H, 4):
        d.line([(2 + (y % 3), y), (min(W - 2, 5 + (y % 3)), y)], fill=ORANGE_D)


for i, (x, z, sc) in enumerate(((5.9, -3.6, 1.0), (-6.2, -3.0, 0.85), (-5.6, 3.8, 1.0), (5.7, 3.9, 0.8))):
    block("root", (x, 1.0 + 0.55 * sc, z), (1.7 * sc, 1.1 * sc, 1.7 * sc), ORANGE, carrot)
    p.plane("root", (x, 1.0 + 1.1 * sc + 1.6 * sc, z), (3.4 * sc, 3.4 * sc), leaves(i / 4))


def daisy(t):
    img = Image.new("RGBA", (11, 14))
    d = ImageDraw.Draw(img)
    d.line([(5, 7), (5, 13)], fill=(64, 150, 56, 255))
    d.ellipse([6, 10, 9, 11], fill=(96, 184, 70, 255))
    for x, y in ((5, 1), (5, 8), (1, 5), (9, 5), (2, 2), (8, 2), (2, 7), (8, 7)):
        d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=(255, 255, 255, 255), outline=(196, 206, 236, 255))
    d.ellipse([3, 3, 7, 7], fill=(255, 208, 40, 255), outline=(208, 140, 16, 255))
    return img


p.plane("root", (-6.9, 2.6, 0.6), (2.4, 3.1), daisy)
p.plane("root", (7.0, 2.4, 1.0), (2.1, 2.7), daisy)
p.plane("root", (-6.3, 2.1, -5.2), (1.8, 2.3), daisy)

# ---------------- than ----------------
p.groups["body"]["origin"] = [0, 1.5, 0.5]
BY = 5.2
for i, (w, h, dp) in enumerate(((8.8, 5.0, 5.6), (6.6, 7.4, 5.6), (6.6, 5.0, 7.8), (7.8, 6.4, 6.8))):
    block("body", (0, BY + 0.012 * i, 1.0), (w, h, dp), FUR, cream)
def spots(d, t, W, H):
    tan(d, t, W, H)
    for x, y, r in ((0.25, 0.35, 3), (0.7, 0.25, 2), (0.55, 0.7, 3), (0.85, 0.65, 2), (0.15, 0.75, 2)):
        cx, cy, rr = W * x, H * y, max(1, r * min(W, H) / 18)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill="#fff0dc")


block("body", (0, 5.9, 2.0), (8.0, 4.2, 6.6), TAN, spots)          # yen lung dom


def belly(d, t, W, H):
    cream(d, t, W, H)
    d.ellipse([W // 12, H // 10, W - W // 12, H + H // 4], fill="#fff8ee")


block("body", (0, 4.8, -1.4), (6.0, 5.4, 2.6), FUR, cream, north=belly)

# duoi bong
p.bone("tail", (0, 4.2, 5.0), "body")
for i, (w, h, dp) in enumerate(((3.6, 2.4, 2.2), (2.4, 3.6, 2.2), (2.4, 2.4, 3.2))):
    block("tail", (0, 4.4 + 0.01 * i, 5.6), (w, h, dp), "#ffffff", fur("#ffffff", "#ffffff", "#e8dccc"))


# chan sau
def pads(d, t, W, H):
    white(d, t, W, H)
    cx = W // 2
    d.ellipse([cx - 2, H // 2, cx + 2, H - 1], fill=PINKIN)
    for x in (cx - 4, cx, cx + 4):
        d.rectangle([x - 1, H // 4, x, H // 4 + 1], fill=PINKIN)


for s, n in ((1, "l"), (-1, "r")):
    leg = p.bone(f"leg_{n}", (s * 3.5, 3.0, 0.5), "body")
    block(leg, (s * 4.1, 3.4, 1.0), (2.4, 3.6, 4.4), FUR, cream)          # dui
    block(leg, (s * 3.6, 2.0, -3.0), (2.9, 2.0, 4.4), "#fff8ee", white, north=pads)

# khan quang co
def scarf(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#3cae6c")
    for x in range(1, W, 4):
        d.point((x, H // 2), fill="#ecfff0")
    d.line([(0, 0), (W, 0)], fill="#72d898")


for i, (w, dp) in enumerate(((9.4, 6.2), (7.2, 7.9))):
    block("body", (0, 8.45 + 0.01 * i, 0.0), (w, 1.5, dp), "#3cae6c", scarf)


def knot(t):
    img = Image.new("RGBA", (14, 12))
    d = ImageDraw.Draw(img)
    for pts in (((6, 2), (1, 11), (5, 9)), ((7, 2), (12, 10), (8, 9))):
        d.polygon(pts, fill=(60, 174, 108, 255), outline=(30, 110, 64, 255))
    d.ellipse([4, 0, 9, 4], fill=(114, 216, 152, 255), outline=(30, 110, 64, 255))
    return img


p.plane("body", (3.0, 7.2, -4.05), (3.0, 2.6), knot)

# ---------------- ca rot om truoc nguc ----------------
p.bone("carrot", (0, 4.4, -4.4), "body")
PV = (0, 4.4, -4.4)
for y, h, w in ((6.3, 1.7, 3.0), (4.8, 1.4, 2.55), (3.55, 1.2, 2.05), (2.5, 1.0, 1.5), (1.7, 0.8, 0.9)):
    block("carrot", (0, y, -4.5), (w, h, w), ORANGE, carrot, rot=(0, 0, 22.5), pivot=PV)
p.plane("carrot", (0, 8.4, -4.5), (3.0, 2.8), leaves(0.2), rot=(0, 0, 22.5), pivot=PV)

# tay om
for s, n in ((1, "l"), (-1, "r")):
    arm = p.bone(f"paw_{n}", (s * 3.0, 6.4, -2.0), "body")
    block(arm, (s * 3.0, 5.9, -2.8), (1.9, 2.0, 2.8), FUR, cream)
    block(arm, (s * 2.0, 5.0 + (0.5 if s < 0 else 0), -5.0), (1.9, 1.7, 2.3), "#fff8ee", white)

# tay vay chao
vay = p.bone("float_vay", (3.2, 6.6, -2.4), "body")
for x, y, z, sz in ((4.2, 6.8, -2.8, 2.2), (5.4, 7.9, -3.2, 2.0), (6.2, 9.3, -3.4, 1.9), (6.5, 10.9, -3.4, 2.3)):
    block(vay, (x, y, z), (sz, sz, sz), FUR, white if sz > 1.95 and y > 9 else cream, north=pads if sz > 2.25 else None)

# ---------------- dau ----------------
p.bone("head", (0, 8.8, 0), "body")
HY, HZ = 12.0, -0.6
for i, (w, h, dp) in enumerate(((9.6, 5.4, 5.8), (8.4, 7.2, 5.8), (8.4, 5.8, 6.9), (6.4, 7.8, 5.6))):
    block("head", (0, HY + 0.012 * i, HZ), (w, h, dp), FUR, cream)
block("head", (0, HY - 0.15, HZ - 0.05), (7.6, 6.5, 7.4), FUR, cream)
FZ = HZ - 3.75
# vet long trang giua mat
def blaze(t):
    img = Image.new("RGBA", (30, 26))
    d = ImageDraw.Draw(img)
    white_ = (255, 248, 238, 255)
    d.polygon([(13, 0), (16, 0), (18, 14), (11, 14)], fill=white_)
    d.ellipse([3, 11, 26, 30], fill=white_)
    return img


p.plane("head", (0, 11.95, FZ - 0.02), (7.5, 6.3), blaze)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.3, 12.2, FZ - 0.04), "head")
    p.plane(f"eye_{n}", (s * 2.3, 12.2, FZ - 0.07), (2.1, 2.6), eye("#7a3c1c", "#e89c4c", INK), glow=True)
    p.bone(f"lid_{n}", (s * 2.3, 12.2, FZ - 0.09), "head")
    p.plane(f"lid_{n}", (s * 2.3, 12.2, FZ - 0.12), (2.2, 2.65), lid(INK))


def blush(t):
    img = Image.new("RGBA", (8, 5))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 7, 4], fill=(255, 128, 150, 225))
    d.point((2, 1), fill=(255, 214, 220, 255))
    return img


for s in (1, -1):
    p.plane("head", (s * 3.0, 10.35, FZ - 0.05), (1.5, 0.95), blush)
    block("head", (s * 0.85, 10.15, FZ - 0.25), (1.75, 1.35, 0.7), "#ffffff", fur("#ffffff", "#ffffff", "#f0e4d6"))


def whisk(flip):
    def art(t):
        img = Image.new("RGBA", (16, 9))
        d = ImageDraw.Draw(img)
        for a, b in (((0, 0), (15, 3)), ((0, 4), (15, 4)), ((1, 8), (15, 6))):
            d.line([a, b], fill=(255, 250, 240, 255))
        return img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
    return art


p.plane("head", (3.7, 10.0, FZ - 0.66), (2.8, 1.6), whisk(True))
p.plane("head", (-3.7, 10.0, FZ - 0.66), (2.8, 1.6), whisk(False))
p.bone("nose", (0, 10.95, FZ - 0.75), "head")
block("nose", (0, 10.95, FZ - 0.72), (1.0, 0.65, 0.4), PINK_D, fur("#f47c98", "#ffc4d0", "#d85878"))


def teeth(t):
    img = Image.new("RGBA", (8, 8))
    d = ImageDraw.Draw(img)
    d.line([(1, 0), (3, 2), (4, 2), (6, 0)], fill=(120, 60, 50, 255))
    d.rectangle([2, 3, 5, 6], fill=(255, 255, 255, 255), outline=(170, 140, 130, 255))
    d.line([(3, 3), (3, 6)], fill=(170, 140, 130, 255))
    return img


p.bone("mieng", (0, 9.2, FZ - 0.62), "head")
p.plane("mieng", (0, 9.15, FZ - 0.64), (1.5, 1.5), teeth)


# ---------------- tai ----------------
def inner(tip):
    def fn(d, t, W, H):
        cream(d, t, W, H)
        if min(W, H) < 6:
            return
        d.rectangle([2, 0 if not tip else 3, W - 3, H], fill=PINKIN)
        d.line([(W // 2, 3), (W // 2, H - 2)], fill=PINK_D)
    return fn


for s, n in ((1, "l"), (-1, "r")):
    ear = p.bone(f"ear_{n}", (s * 2.2, 15.4, -0.2), "head")
    block(ear, (s * 2.15, 16.9, -0.2), (2.4, 3.2, 1.3), FUR, cream, north=inner(False))
    block(ear, (s * 2.45, 19.4, -0.2), (2.9, 2.2, 1.34), FUR, cream, north=inner(False))
    if s > 0:   # tai dung
        block(ear, (s * 2.75, 21.4, -0.2), (2.7, 2.0, 1.3), TAN, tan, north=inner(True))
        block(ear, (s * 2.8, 22.8, -0.2), (1.8, 0.9, 1.2), TAN, tan)
    else:       # tai cup
        piv = (s * 2.6, 20.2, -0.25)
        block(ear, (s * 2.7, 21.4, -0.35), (2.6, 2.6, 1.4), TAN, tan, rot=(0, 0, 45), pivot=piv)
        block(ear, (s * 2.75, 23.1, -0.35), (2.0, 1.1, 1.36), TAN, tan, rot=(0, 0, 45), pivot=piv)


def flower(t):
    img = Image.new("RGBA", (10, 10))
    d = ImageDraw.Draw(img)
    for x, y in ((5, 1), (1, 4), (8, 4), (3, 8), (7, 8)):
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 132, 170, 255), outline=(208, 72, 116, 255))
    d.ellipse([3, 3, 6, 6], fill=(255, 224, 80, 255))
    return img


p.plane("head", (3.5, 14.9, FZ - 0.12), (2.6, 2.6), flower)


def nape(t):
    img = Image.new("RGBA", (24, 26))
    d = ImageDraw.Draw(img)
    dark, light = (164, 96, 58, 255), (255, 240, 220, 255)
    for x, ht in ((6, 11), (11, 16), (16, 11)):
        d.polygon([(x - 1, 0), (x + 2, 0), (x + 1, ht), (x, ht)], fill=dark)
    d.ellipse([7, 18, 10, 21], fill=light)
    d.ellipse([15, 19, 17, 21], fill=light)
    d.ellipse([12, 22, 14, 24], fill=light)
    return img


p.plane("head", (0, 12.1, HZ + 3.72), (6.4, 6.6), nape)


# ---------------- hieu ung ----------------
def butterfly(t):
    img = Image.new("RGBA", (16, 12))
    d = ImageDraw.Draw(img)
    k = 0.35 + 0.65 * abs(S(TAU * t * 5))
    for s in (-1, 1):
        d.ellipse(sorted_box(8, 8 + s * 7 * k, 0, 7), fill=(255, 184, 48, 240), outline=(160, 84, 8, 255))
        d.ellipse(sorted_box(8, 8 + s * 5 * k, 6, 11), fill=(255, 122, 60, 240), outline=(160, 60, 8, 255))
        d.point((8 + s * round(4 * k), 3), fill=(255, 255, 255, 255))
    d.line([(8, 2), (8, 10)], fill=(72, 40, 24, 255))
    d.point((7, 0), fill=(72, 40, 24, 255))
    d.point((9, 0), fill=(72, 40, 24, 255))
    return img


def sorted_box(x0, x1, y0, y1):
    return [min(x0, x1), y0, max(x0, x1), y1]


butterfly.animated = True


def crumbs(t):
    img = Image.new("RGBA", (24, 16))
    d = ImageDraw.Draw(img)
    for i in range(9):
        u = (t * 5 + i / 9) % 1
        side = -1 if i % 2 else 1
        x = 12 + side * (3 + u * (5 + i % 4))
        y = 3 + 12 * u * u + (i % 3)
        d.rectangle([x, y, x + 1, y + 1], fill=(255, 138, 34, 255) if i % 3 else (255, 190, 100, 255))
    return img


crumbs.animated = True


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

p.bone("float_buom", (-9, 15, -2), "root")
p.plane("float_buom", (-9, 15, -2), (4.0, 3.0), butterfly, glow=True)
p.bone("float_vun", (0, 7, -6.2), "body")
p.plane("float_vun", (0, 7.0, -6.2), (7.2, 4.8), crumbs)
for i, (x, y, z) in enumerate(((8.6, 19, 1), (-8.4, 8, -4), (8.2, 8, 5))):
    f = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (1.8, 1.8), twinkle("#fff2a8" if i % 2 == 0 else "#ffffff"), glow=True)
p.bone("float_tim", (-8, 19, -4), "root")
p.plane("float_tim", (-8, 19, -4), (4.6, 4.0), heart, glow=True)
p.bone("float_zz", (-7.5, 16, -5), "root")
p.plane("float_zz", (-7.5, 16, -5), (5, 5), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


MOVING = ("root", "body", "head", "ear_l", "ear_r", "paw_l", "paw_r", "leg_l", "leg_r", "tail", "carrot")
for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in MOVING:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    p.animate(anim, "float_vay", "position", still)
    p.animate(anim, "body", "scale", lambda k: (1 - 0.015 * S(TAU * 2 * k), 1 + 0.022 * S(TAU * 2 * k), 1 - 0.015 * S(TAU * 2 * k)))
    for name in ("float_vay", "float_vun", "float_tim", "float_zz"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "tail", "position", lambda k: (0.35 * round(S(TAU * 4 * k)), 0, 0))
    p.animate(anim, "float_buom", "position", lambda k: (2.2 * S(TAU * k), 1.6 * S(TAU * 2 * k), 2.0 * S(TAU * k + 1.6)))
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.8 * S(TAU * (k + i / 3)), 0))
    p.animate(anim, "nose", "position", lambda k: (0, 0.18 if int(k * 24) % 3 == 0 else 0, 0))

# cho: ve tai, nghieng dau, gam ca rot
eat = lambda k: 0.46 < k < 0.82
lift = lambda k: min(1.0, max(0.0, min((k - 0.42) / 0.08, (0.86 - k) / 0.08)))
chew = lambda k: (0.3 if int(k * 30) % 2 else 0) if eat(k) else 0
p.animate("idle", "ear_l", "rotation", lambda k: (0, 0, -22.5 if 0.1 < k < 0.16 or 0.22 < k < 0.28 else 0))
p.animate("idle", "ear_r", "rotation", lambda k: (-22.5 if 0.3 < k < 0.4 else 0, 0, 0))
p.animate("idle", "head", "rotation", lambda k: (22.5 if eat(k) else 0, 0, 22.5 if 0.12 < k < 0.32 else 0))
p.animate("idle", "head", "position", lambda k: (0, -chew(k), 0))
p.animate("idle", "carrot", "position", lambda k: (0, 1.7 * lift(k) + chew(k), -0.4 * lift(k)))
for n in ("l", "r"):
    p.animate("idle", f"paw_{n}", "position", lambda k: (0, 1.7 * lift(k) + chew(k), -0.4 * lift(k)))
p.animate("idle", "float_vun", "scale", lambda k: SHOW if eat(k) else HIDE)
# bay: nhay lo co, tai lat ve sau
hop = lambda k: abs(S(TAU * k * 2))
p.animate("fly", "body", "position", lambda k: (0, 4.2 * hop(k), 0))
p.animate("fly", "body", "scale", lambda k: (1.08 - 0.12 * hop(k), 0.9 + 0.16 * hop(k), 1.08 - 0.12 * hop(k)))
p.animate("fly", "body", "rotation", lambda k: (22.5 if hop(k) > 0.6 else 0, 0, 0))
for n in ("l", "r"):
    p.animate("fly", f"ear_{n}", "rotation", lambda k: (-45 if hop(k) > 0.55 else -22.5, 0, 0))
    p.animate("fly", f"leg_{n}", "rotation", lambda k: (22.5 if hop(k) > 0.55 else 0, 0, 0))
p.animate("fly", "tail", "position", lambda k: (0, 0.8 * hop(k), 0))
# vui: nhay cao xoay vong, tung ca rot
air = lambda k: S(TAU * min(1.0, max(0.0, (k - 0.08) / 0.84)))
jump = lambda k: abs(air(k))
p.animate("happy", "body", "position", lambda k: (0, 4.6 * jump(k), 0))
p.animate("happy", "body", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.55) / 0.34)), 0))
p.animate("happy", "carrot", "position", lambda k: (0, 1.6 * jump(k), -1.4 * jump(k)))
for n in ("l", "r"):
    p.animate("happy", f"paw_{n}", "position", lambda k: (0, 1.6 * jump(k), -1.0 * jump(k)))
p.animate("happy", "ear_l", "rotation", lambda k: (0, 0, -22.5 if int(k * 12) % 2 else 0))
p.animate("happy", "ear_r", "rotation", lambda k: (0, 0, 22.5 if int(k * 12) % 2 else 0))
p.animate("happy", "float_tim", "scale", pop(0.1, 0.95))
for n in ("l", "r"):
    p.animate("happy", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("happy", f"lid_{n}", "scale", lambda k: SHOW)
# chao: gio tay vay
hi = lambda k: 0.08 < k < 0.92
p.animate("greet", "float_vay", "scale", pop(0.06, 0.96))
p.animate("greet", "float_vay", "rotation", lambda k: (0, 0, (-22.5, 0, 22.5, 0)[int(k * 16) % 4]))
p.animate("greet", "paw_l", "scale", lambda k: HIDE if hi(k) else SHOW)
p.animate("greet", "head", "rotation", lambda k: (0, 0, 22.5 if 0.25 < k < 0.75 else 0))
p.animate("greet", "ear_l", "rotation", lambda k: (0, 0, -22.5 if 0.25 < k < 0.75 else 0))
p.animate("greet", "float_tim", "scale", pop(0.2, 0.9))
# ngu: nam xep, tai ru hai ben
p.animate("sleep", "body", "position", lambda k: (0, -0.2 + 0.15 * S(TAU * k), 0))
p.animate("sleep", "body", "scale", lambda k: (1.03, 0.96 + 0.018 * S(TAU * k), 1.03))
p.animate("sleep", "head", "position", lambda k: (0, -1.0 + 0.25 * S(TAU * k), -0.3))
p.animate("sleep", "head", "rotation", still)
p.animate("sleep", "ear_l", "rotation", lambda k: (0, 0, -67.5))
p.animate("sleep", "ear_r", "rotation", lambda k: (0, 0, 67.5))
p.animate("sleep", "tail", "position", still)
p.animate("sleep", "nose", "position", still)
for n in ("l", "r"):
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "drop", "pop"
p.save()

"""Gau Truc Om Truc (thuong): gau truc map ngoi om doan truc, gam nhai, buom bay quanh, vui thi lon nhao.
Khong dung khoi nghieng; lon nhao chi xoay quanh truc X nen hinh giu nguyen."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import moving

p = Pet(29, "gau_truc", "Gau Truc Om Truc", "[thuong] con vat",
        "Gau truc map om doan truc gam nhai, la tren dau, mang non ben canh, buom lam ban, vui thi lon nhao")

WHITE, SHADE, LIGHT = "#f8f5ee", "#d8d2cc", "#ffffff"
BLACK, BLACK_L, BLACK_D = "#2c2832", "#4a4456", "#18161e"
PINK, PINK_D, INK = "#ffa0ac", "#d86c80", "#181418"
BAM, BAM_D, BAM_L, LEAF, LEAF_D = "#8cc446", "#56862a", "#c4ec7a", "#4ea83c", "#2e6e28"


# ---------------- long ----------------
def fuzz(d, W, H, base, a, b):
    d.rectangle([0, 0, W, H], fill=base)
    for i in range(W * H // 15):
        x, y = (i * i * 7 + i * 17 + 3) % W, (i * 5 + i // 3 * 7 + 1) % H
        d.line([(x, y), (x, y + 1)], fill=a if i % 3 == 0 else b)


def white(d, t, W, H):
    fuzz(d, W, H, WHITE, SHADE, LIGHT)


def black(d, t, W, H):
    fuzz(d, W, H, BLACK, BLACK_D, BLACK_L)


def torso(d, t, W, H):
    """Than: vai den, bung trang."""
    white(d, t, W, H)
    top = H // 3
    d.rectangle([0, 0, W, top], fill=BLACK)
    for x in range(W):
        h = top + (x * 7) % 3
        d.line([(x, top), (x, h)], fill=BLACK)
        d.point((x, 1 + (x * 5) % max(1, top)), fill=BLACK_L)


def belly(d, t, W, H):
    torso(d, t, W, H)
    d.ellipse([W * 0.2, H * 0.45, W * 0.8, H * 0.98], fill=LIGHT)
    d.arc([W * 0.42, H * 0.66, W * 0.58, H * 0.8], 20, 160, fill=SHADE)


def coat(cy, h):
    """Than cho khoi cao h tam cy: phia tren y=8.7 la long den."""
    def fn(d, t, W, H):
        white(d, t, W, H)
        top = max(0, round(H * (cy + h / 2 - 8.7) / h))
        d.rectangle([0, 0, W, top], fill=BLACK)
        for x in range(W):
            d.line([(x, top), (x, top + (x * 7) % 3)], fill=BLACK)
            d.point((x, 1 + (x * 5) % max(1, top)), fill=BLACK_L)
    return fn


def face(d, t, W, H):
    white(d, t, W, H)
    cx = W // 2
    for s in (1, -1):                                                               # khoang mat den xech
        x = cx + s * 8
        d.polygon([(x - s * 4, 9), (x, 8), (x + s * 5, 12), (x + s * 6, 18), (x + s * 2, 20), (x - s * 4, 17), (x - s * 5, 12)], fill=BLACK)
        d.ellipse([cx + s * 12 - 3, 20, cx + s * 12 + 2, 23], fill=PINK)
        d.point((cx + s * 12 - 1, 21), fill="#ffd4da")


def nape(d, t, W, H):
    white(d, t, W, H)
    for x, y in ((9, 8), (22, 7), (15, 14), (7, 19), (25, 18)):
        d.line([(x, y), (x + 2, y + 3), (x + 4, y)], fill=SHADE)
    d.line([(W // 2 - 5, H - 2), (W // 2, H - 5), (W // 2 + 5, H - 2)], fill=SHADE)


def muzzle(d, t, W, H):
    white(d, t, W, H)
    cx = W // 2
    d.polygon([(cx - 3, 1), (cx + 3, 1), (cx, 5)], fill=INK)
    d.point((cx - 1, 2), fill="#8a8090")
    d.line([(cx, 5), (cx, 6)], fill=INK)
    d.line([(cx - 3, 6), (cx - 2, 7), (cx - 1, 7), (cx, 6), (cx + 1, 7), (cx + 2, 7), (cx + 3, 6)], fill=INK)


def mouth(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c2c40")
    d.ellipse([W * 0.2, H * 0.3, W * 0.8, H * 1.3], fill="#ff8496")


def pad(d, t, W, H):
    black(d, t, W, H)
    cx = W // 2
    d.ellipse([cx - 3, H // 2 - 1, cx + 3, H - 2], fill=PINK)
    d.point((cx - 1, H // 2 + 1), fill="#ffd4da")
    for dx, y in ((-4, 3), (-1, 2), (3, 3)):
        d.rectangle([cx + dx, y, cx + dx + 1, y + 1], fill=PINK)


def stalk(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAM)
    d.line([(0, 1), (W, 1)], fill=BAM_L)
    d.line([(0, H - 2), (W, H - 2)], fill=BAM_D)
    for x in range(3, W, 7):
        d.line([(x, H // 2), (x + 2, H // 2)], fill=BAM_D)


def shoot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#d8b468")
    for y in range(1, H, 3):
        d.line([(0, y + 2), (W // 2, y), (W, y + 2)], fill="#8c6a2c")
    d.line([(1, 0), (1, H)], fill="#f0d898")


# ---------------- tranh ----------------
def bamboo_leaf(flip):
    def art(t):
        img = Image.new("RGBA", (16, 14))
        d = ImageDraw.Draw(img)
        w = round(S(TAU * t))
        for pts in (((1, 8), (8, 3 + w), (15, 2 + w), (9, 8)), ((1, 8), (7, 9), (13, 13 - w), (5, 11)), ((1, 8), (3, 3), (6, 0 + w), (5, 6))):
            d.polygon(pts, fill=(78, 168, 60, 255), outline=(46, 110, 40, 255))
            d.line([pts[0], pts[2]], fill=(196, 236, 122, 255))
        return img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
    art.animated = True
    return art


def eye_art(t):
    img = Image.new("RGBA", (8, 9))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 7, 8], fill=(255, 255, 255, 255))
    d.ellipse([1, 1, 6, 8], fill=(58, 34, 26, 255))
    d.rectangle([2, 4, 5, 7], fill=(20, 14, 16, 255))
    d.rectangle([2, 2, 3, 3], fill=(255, 255, 255, 255))
    d.point((5, 6), fill=(255, 255, 255, 255))
    return img


def lid_art(t):
    img = Image.new("RGBA", (8, 9))
    d = ImageDraw.Draw(img)
    d.line([(0, 6), (2, 3), (5, 3), (7, 6)], fill=(255, 255, 255, 255), width=2)
    return img


def butterfly(t):
    img = Image.new("RGBA", (15, 12))
    d = ImageDraw.Draw(img)
    w = abs(S(TAU * t * 2))
    half = 3 + round(3 * w)
    for s in (1, -1):
        d.polygon([(7, 5), (7 + s * half, 0), (7 + s * (half + 1), 4), (7 + s * 2, 6)], fill=(255, 176, 60, 255), outline=(168, 90, 20, 255))
        d.polygon([(7, 6), (7 + s * (half - 1), 7), (7 + s * max(1, half - 2), 11), (7, 8)], fill=(255, 220, 90, 255), outline=(168, 90, 20, 255))
    d.line([(7, 3), (7, 9)], fill=(40, 30, 30, 255))
    d.point((6, 2), fill=(40, 30, 30, 255))
    d.point((8, 2), fill=(40, 30, 30, 255))
    return img


butterfly.animated = True


def meadow(t):
    img = Image.new("RGBA", (48, 48))
    d = ImageDraw.Draw(img)
    d.ellipse([4, 4, 44, 44], fill=(110, 176, 74, 150), outline=(70, 130, 50, 230))
    for i in range(34):
        a, r = i * 2.4, 4 + (i * 5) % 17
        x, y = 24 + r * math.cos(a), 24 + r * S(a)
        if i % 7 == 0:
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                d.point((x + dx, y + dy), fill=(255, 255, 255, 255))
            d.point((x, y), fill=(255, 210, 70, 255))
        else:
            d.line([(x - 1, y - 1), (x, y + 1), (x + 1, y - 2)], fill=(190, 232, 110, 255) if i % 2 else (62, 122, 44, 255))
    return img


def heart(t):
    img = Image.new("RGBA", (16, 14))
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if ch == "o" else (255, 92, 128, 255))
    return img


heart.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 40, 90, 255)), (0, (255, 255, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def sides(a):
    return {f: a for f in ("north", "south", "east", "west")}


# ---------------- than ----------------
p.groups["body"]["origin"] = [0, 9.5, 0]
c1, c2, c3 = coat(7.6, 6.8), coat(7.2, 4.8), coat(7.4, 6)
p.box("body", (0, 7.6, 0.4), (8.4, 6.8, 6.6), WHITE, art={"north": draw(34, 27, belly), "south": draw(34, 27, c1),
                                                     "east": draw(26, 27, c1), "west": draw(26, 27, c1),
                                                     "up": draw(34, 26, black), "down": draw(34, 26, white)})
p.box("body", (0, 7.2, 0.4), (9.6, 4.8, 5.2), WHITE, art={"east": draw(21, 19, c2), "west": draw(21, 19, c2),
                                                     "north": draw(38, 19, c2), "south": draw(38, 19, c2),
                                                     "up": draw(38, 21, black)})
p.box("body", (0, 7.4, 0.6), (6.8, 6, 7.8), WHITE, art={"south": draw(27, 24, c3), "north": draw(27, 24, belly),
                                                   "east": draw(31, 24, c3), "west": draw(31, 24, c3),
                                                   "up": draw(27, 31, black)})
p.box("body", (0, 6.2, 4.9), (2.4, 2.2, 1.4), WHITE, mat="fur")                              # duoi

# ---------------- chan ----------------
bk, pd = draw(12, 12, black), draw(13, 12, pad)
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 3.2, 5.4, -1), "body")
    p.box(b, (s * 3.8, 4.5, -2.6), (3.2, 2.8, 4.6), BLACK, art={"east": draw(18, 11, black), "west": draw(18, 11, black),
                                                           "up": draw(13, 18, black), "north": bk, "south": bk})
    p.box(b, (s * 3.8, 4.55, -5.15), (3.4, 3.1, 0.7), BLACK, art={"north": pd, "up": bk, "east": bk, "west": bk})

# ---------------- tay ----------------
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 4.4, 10.3, 0), "body")
    p.box(a, (s * 4.9, 9.3, -0.3), (2.2, 3, 2.8), BLACK, art=sides(bk))
    p.box(a, (s * 4.5, 8.2, -2.3), (2.3, 2.3, 2.4), BLACK, art=sides(bk))
    p.box(a, (s * 3.6, 9.2, -4.1), (2.2, 2.1, 1.8), BLACK, art=sides(bk) | {"up": bk})
    p.box(a, (s * 3.6, 10.25, -5), (1.8, 0.45, 1.5), BLACK, mat="fur")
    p.box(a, (s * 3.6, 9.55, -5.65), (1.8, 1.2, 0.35), BLACK, art={"north": bk, "up": bk, "east": bk, "west": bk})
    for dx in (-0.45, 0.15):
        p.box(a, (s * 3.6 + dx + 0.15, 9.1, -5.85), (0.35, 0.35, 0.15), PINK)

# ---------------- truc ----------------
BY, BZ = 9.5, -5
p.bone("float_tre", (0, BY, BZ), "body")
st = draw(46, 5, stalk)
p.box("float_tre", (0, BY, BZ), (11.6, 1.15, 1.15), BAM, art={f: st for f in ("north", "south", "up", "down")})
for x in (-5.8, -2.1, 1.7, 5.8):
    p.box("float_tre", (x, BY, BZ), (0.45, 1.5, 1.5), BAM_D, mat="wood")
p.box("float_tre", (-6.1, BY, BZ), (0.25, 0.8, 0.8), BAM_L, mat="wood")
p.plane("float_tre", (7.6, 10.4, BZ), (4.2, 3.7), bamboo_leaf(True))
p.plane("float_tre", (6.9, 8.2, BZ - 0.3), (3.2, 2.8), bamboo_leaf(True))

# ---------------- dau ----------------
p.bone("head", (0, 11.2, -0.4), "body")
sd = draw(27, 27, white)
p.box("head", (0, 14.4, -0.6), (8.6, 6.6, 6.6), WHITE, art={"north": draw(34, 26, face), "east": sd, "west": sd,
                                                       "south": draw(34, 26, nape), "up": draw(34, 26, white), "down": draw(34, 26, white)})
p.box("head", (0, 14, -0.6), (9.6, 4.6, 5.2), WHITE, art={"east": sd, "west": sd, "up": sd})
p.box("head", (0, 18, -0.6), (6.8, 0.6, 5.2), WHITE, art={"up": draw(27, 21, white), "north": draw(27, 3, white)})
p.box("head", (0, 12.55, -4.3), (3.8, 2.3, 1), WHITE, art={"north": draw(15, 9, muzzle), "up": draw(15, 4, white),
                                                      "east": draw(4, 9, white), "west": draw(4, 9, white)})
p.bone("jaw", (0, 11.7, -3.6), "head")
p.box("jaw", (0, 11.3, -4.2), (2.4, 0.65, 0.9), WHITE, art={"up": draw(10, 4, mouth), "north": draw(10, 3, white)})
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.1, 14.75, -3.92), "head")
    p.plane(f"eye_{n}", (s * 2.1, 14.75, -3.92), (1.8, 2), eye_art)
    p.bone(f"lid_{n}", (s * 2.1, 14.75, -3.95), "head")
    p.plane(f"lid_{n}", (s * 2.1, 14.75, -3.95), (1.8, 2), lid_art)
    e = p.bone(f"ear_{n}", (s * 3.4, 17.4, -0.4), "head")
    p.box(e, (s * 3.7, 18.3, -0.4), (2.6, 2.2, 1.6), BLACK, art=sides(bk) | {"up": bk})
    p.box(e, (s * 3.7, 19.55, -0.4), (1.7, 0.5, 1.5), BLACK, mat="fur")
    p.box(e, (s * 3.7, 18.2, -1.3), (1.2, 1.1, 0.25), BLACK_L, mat="fur")
# la nho tren dau
la = p.bone("anten_la", (0.6, 18.3, -1), "head")
p.box(la, (0.6, 18.8, -1), (0.3, 1, 0.3), LEAF_D)
p.box(la, (1.35, 19.35, -1), (1.3, 0.3, 0.9), LEAF, mat="leaf")
p.box(la, (2.3, 19.5, -1), (0.7, 0.25, 0.55), "#8cd860", mat="leaf")

# ---------------- co, mang, buom, tim, Zzz ----------------
p.bone("circle", (0, 2.7, -0.5), "root")
p.plane("circle", (0, 2.7, -0.5), (21, 21), meadow, facing="y")
sh = draw(9, 8, shoot)
for x, z, k in ((8, 1.5, 1.0), (-7.6, -3, 0.72), (-8.4, 2.5, 0.55)):
    y = 2.7
    for w, h in ((2.4, 1.7), (1.8, 1.4), (1.1, 1.2), (0.55, 0.9)):
        p.box("circle", (x, y + h * k / 2, z), (w * k, h * k, w * k), "#d8b468", art=sides(sh))
        y += h * k
    p.box("circle", (x + 0.3 * k, y + 0.15, z), (0.7 * k, 0.45 * k, 0.4 * k), LEAF, mat="leaf")
p.bone("spin", (0, 14, 0), "root")
bu = p.bone("float_buom", (10, 17, 0), "spin")
p.plane(bu, (10, 17, 0), (3.6, 2.9), butterfly)
p.bone("float_tim", (-8, 17, -3), "root")
p.plane("float_tim", (-8, 17, -3), (4.6, 4), heart, glow=True)
p.bone("float_zz", (-7.5, 18, -3), "root")
p.plane("float_zz", (-7.5, 18, -3), (4.6, 4.6), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


for anim, beat in {"idle": 2, "fly": 3, "happy": 2, "greet": 2, "sleep": 1}.items():
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "body", "position", still)
    p.animate(anim, "head", "rotation", still)
    p.animate(anim, "head", "position", still)
    p.animate(anim, "jaw", "rotation", still)
    p.animate(anim, "anten_la", "rotation", lambda k, b=beat: (0, 0, 22.5 * round(0.9 * S(TAU * b * k / 2))))
    p.animate(anim, "body", "scale", lambda k, b=beat: (1 + 0.012 * S(TAU * b * k), 1 + 0.018 * S(TAU * b * k), 1))
    for n in ("l", "r"):
        p.animate(anim, f"arm_{n}", "rotation", still)
        p.animate(anim, f"arm_{n}", "position", still)
        p.animate(anim, f"leg_{n}", "rotation", still)
        p.animate(anim, f"leg_{n}", "position", still)
        p.animate(anim, f"ear_{n}", "rotation", still)
    p.animate(anim, "float_tre", "rotation", still)
    p.animate(anim, "float_tre", "position", still)
    p.animate(anim, "spin", "rotation", lambda k, t=1: (0, 360 * t * k, 0))
    p.animate(anim, "float_buom", "position", lambda k: (0, 2.2 * S(TAU * 2 * k), 0))
    p.animate(anim, "float_tim", "scale", lambda k: HIDE)
    p.animate(anim, "float_zz", "scale", lambda k: HIDE)
# cho: dua truc len gam, nhai, nghieng dau
munch = lambda k: 0.3 < k < 0.68
chew = lambda k: int((k - 0.3) * 24) % 2
lift = lambda k: (0, 0.9 + 0.2 * chew(k), 0) if munch(k) else (0, 0, 0)
p.animate("idle", "float_tre", "position", lift)
for n in ("l", "r"):
    p.animate("idle", f"arm_{n}", "position", lift)
p.animate("idle", "jaw", "rotation", lambda k: (22.5 * chew(k) if munch(k) else 0, 0, 0))
p.animate("idle", "head", "rotation", lambda k: (0, 0, 22.5 if 0.74 < k < 0.94 else 0))
p.animate("idle", "ear_l", "rotation", lambda k: (0, 0, -22.5 if 0.1 < k < 0.16 else 0))
p.animate("idle", "ear_r", "rotation", lambda k: (0, 0, 22.5 if 0.8 < k < 0.86 else 0))
# di: lac lu, chan buoc
sway = lambda k: round(S(TAU * 2 * k))
p.animate("fly", "body", "rotation", lambda k: (0, 0, 22.5 * sway(k)))
p.animate("fly", "body", "position", lambda k: (0, 0.9 * abs(S(TAU * 2 * k)), 0))
p.animate("fly", "head", "rotation", lambda k: (0, 0, -22.5 * sway(k)))
p.animate("fly", "leg_l", "position", lambda k: (0, 1.2 * max(0, S(TAU * 2 * k)), 0))
p.animate("fly", "leg_r", "position", lambda k: (0, 1.2 * max(0, -S(TAU * 2 * k)), 0))
# vui: lon nhao mot vong (chi quay quanh X) roi reo
roll = lambda k: min(1.0, max(0.0, (k - 0.08) / 0.56))
p.animate("happy", "root", "rotation", still)
p.animate("happy", "body", "rotation", lambda k: (360 * roll(k), 0, 0))
p.animate("happy", "body", "position", lambda k: (0, 6 * S(math.pi * roll(k)) + (1.6 * abs(S(TAU * 3 * (k - 0.64))) if k > 0.64 else 0), 0))
p.animate("happy", "float_tim", "scale", pop(0.62, 0.98))
toss = lambda k: S(math.pi * (k - 0.68) / 0.28) if 0.68 < k < 0.96 else 0.0
p.animate("happy", "float_tre", "position", lambda k: (0, 13 * toss(k), -1.8 * min(1.0, 4 * toss(k))))
p.animate("happy", "float_tre", "rotation", lambda k: (360 * (k - 0.68) / 0.28 if 0.68 < k < 0.96 else 0, 0, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (90, 112.5)[int(k * 16) % 2]) if k > 0.66 else (0, 0, 0))
# chao: vay tay trai, gat dau, tim
hi = lambda k: 0.12 < k < 0.88
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, (112.5, 135)[int(k * 12) % 2]) if hi(k) else (0, 0, 0))
p.animate("greet", "arm_l", "position", lambda k: (-0.6, 0.4, 0) if hi(k) else (0, 0, 0))
p.animate("greet", "head", "position", lambda k: (0, 0.5 * abs(S(TAU * 3 * k)), 0) if hi(k) else (0, 0, 0))
p.animate("greet", "float_tim", "scale", pop(0.15, 0.9))
# ngu: guc dau len truc
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 0))
p.animate("sleep", "head", "position", lambda k: (0, -0.4 + 0.2 * S(TAU * k), -0.2))
p.animate("sleep", "float_tre", "position", lambda k: (0, -0.6, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("sleep", f"arm_{n}", "position", lambda k: (0, -0.6, 0))
    p.animate("sleep", f"ear_{n}", "rotation", lambda k, s=s: (0, 0, -s * 22.5))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "drop", "rise"
p.save()

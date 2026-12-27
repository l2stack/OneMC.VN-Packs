"""Cun Shiba (thuong): cun con ngoi, mat ma phinh, khan co cham bi, duoi cuon vay tit, bat hat, qua bong, khuc xuong.
Chao thi gio chan vay, ngu thi nam dai go dau len chan. Khong dung khoi nghieng."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw

p = Pet(36, "cun_shiba", "Cun Shiba", "[thuong] con vat",
        "Cun shiba ma phinh deo khan cham bi: duoi cuon vay tit, the luoi, gio chan chao, ben bat hat, qua bong va khuc xuong")

FUR, FUR_D, FUR_L = "#e8964a", "#c47028", "#f8b870"
CREAM, CREAM_D = "#fff2da", "#e8d0a8"
INK, PINK, PINK_D = "#2c1c1c", "#ff9ca8", "#e06c84"
SCARF, SCARF_D, DOT = "#35a86c", "#1e7448", "#fff4a0"


def strokes(d, W, H, a, b, step=17):
    for i in range(W * H // step):
        x, y = (i * i * 7 + i * 17 + 3) % W, (i * 5 + i // 3 * 7 + 1) % H
        d.line([(x, y), (x, y + 1)], fill=a if i % 3 == 0 else b)


def fur(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FUR)
    strokes(d, W, H, FUR_D, FUR_L)


def cream(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    strokes(d, W, H, CREAM_D, "#ffffff")


def saddle(d, t, W, H):
    fur(d, t, W, H)
    d.ellipse([W * 0.2, -H * 0.4, W * 0.8, H * 0.75], fill="#d47c30")
    strokes(d, W, H, FUR_D, "#e8964a", 29)


def patch(cx, cy, w, h, shape):
    """Long cam, to kem theo toa do that de cac khoi chong nhau van khop mang."""
    def fn(d, t, W, H):
        fur(d, t, W, H)
        for px in range(W):
            for py in range(H):
                x = cx - w / 2 + (px + 0.5) / W * w
                y = cy + h / 2 - (py + 0.5) / H * h
                c = shape(x, y)
                if c:
                    d.point((px, py), fill=c)
    return fn


def mask(x, y):
    """Mat shiba: nua duoi kem, hai cham may, ma hong."""
    if ((abs(x) - 3.7) / 0.85) ** 2 + ((y - 12.9) / 0.55) ** 2 < 1:
        return PINK
    if ((abs(x) - 2.35) / 0.8) ** 2 + ((y - 16.25) / 0.5) ** 2 < 1:
        return CREAM
    line = 13.3 + 1.5 * min(1.0, abs(x) / 4.2) ** 2 - (0.5 if abs(x) > 4.6 else 0)
    if y < line:
        return CREAM_D if y > line - 0.3 else CREAM
    if abs(x) < 0.55 and y < 15.4:
        return CREAM
    return None


def chest(x, y):
    r = (x / 3.0) ** 2 + ((y - 7.4) / 3.9) ** 2
    if r < 1:
        return CREAM_D if r > 0.8 else CREAM
    return None


def rear(d, t, W, H):
    fur(d, t, W, H)
    d.ellipse([W * 0.24, H * 0.5, W * 0.76, H * 1.4], fill=CREAM)
    d.arc([W * 0.15, H * 0.08, W * 0.85, H * 0.7], 30, 150, fill=FUR_D)


def muzzle(d, t, W, H):
    cream(d, t, W, H)
    cx = W // 2
    d.line([(cx, 2), (cx, H - 4)], fill=INK)
    d.line([(cx - 4, H - 4), (cx - 3, H - 3), (cx - 1, H - 3), (cx, H - 4), (cx + 1, H - 3), (cx + 3, H - 3), (cx + 4, H - 4)], fill=INK)
    for s in (1, -1):
        for x, y in ((5, 3), (6, 5)):
            d.point((cx + s * x, y), fill=CREAM_D)


def nose(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=INK)
    d.line([(1, 1), (W // 2, 1)], fill="#8c7880")


def tongue(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=PINK)
    d.line([(W // 2, 0), (W // 2, H)], fill=PINK_D)


def inner(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=PINK)
    d.line([(W // 2, H // 3), (W // 2, H)], fill=PINK_D)


def scarf(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SCARF)
    for x in range(2, W, 6):
        d.rectangle([x, H // 2 - 1, x + 1, H // 2], fill=DOT)
    d.line([(0, H - 1), (W, H - 1)], fill=SCARF_D)


def bandana(t):
    img = Image.new("RGBA", (28, 16))
    d = ImageDraw.Draw(img)
    d.polygon([(0, 0), (27, 0), (14, 15), (13, 15)], fill=(53, 168, 108, 255), outline=(30, 116, 72, 255))
    for x, y in ((6, 2), (13, 3), (20, 2), (10, 7), (17, 7), (13, 11)):
        d.rectangle([x, y, x + 1, y + 1], fill=(255, 244, 160, 255))
    return img


def grass(t):
    img = Image.new("RGBA", (48, 48))
    d = ImageDraw.Draw(img)
    d.ellipse([3, 3, 45, 45], fill=(124, 192, 82, 190), outline=(78, 140, 52, 255))
    for i in range(40):
        a, r = i * 2.4, 3 + (i * 7) % 19
        x, y = 24 + r * math.cos(a), 24 + r * S(a)
        if i % 8 == 0:
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                d.point((x + dx, y + dy), fill=(255, 255, 255, 255))
            d.point((x, y), fill=(255, 200, 60, 255))
        else:
            d.line([(x - 1, y - 1), (x, y + 1), (x + 1, y - 2)], fill=(198, 236, 116, 255) if i % 2 else (72, 132, 48, 255))
    return img


def eye_art(t):
    img = Image.new("RGBA", (9, 10))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 8, 9], fill=(44, 26, 28, 255))
    d.rectangle([1, 2, 3, 4], fill=(255, 255, 255, 255))
    d.point((6, 7), fill=(255, 255, 255, 255))
    d.line([(3, 8), (5, 8)], fill=(150, 90, 70, 255))
    return img


def lid_art(t):
    img = Image.new("RGBA", (9, 10))
    d = ImageDraw.Draw(img)
    d.line([(1, 7), (3, 4), (5, 4), (7, 7)], fill=(44, 26, 28, 255), width=2)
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


def woof(t):
    """Vach keu gau gau."""
    img = Image.new("RGBA", (12, 14))
    d = ImageDraw.Draw(img)
    g = int(t * 6) % 2
    for a, b in (((1, 1), (7, 4)), ((1, 7), (8, 7)), ((1, 13), (7, 10))):
        d.line([(a[0] + g, a[1]), (b[0] + g, b[1])], fill=(64, 40, 40, 255), width=3)
        d.line([(a[0] + g, a[1]), (b[0] + g, b[1])], fill=(255, 244, 190, 255))
    return img


woof.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (70, 44, 80, 255)), (0, (255, 255, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def block(bone, c, sz, color, north=None, south=None, side=None, up=None, down=None, mat="fur"):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {}
    if north:
        art["north"] = draw(*px(w, h), north)
    if south:
        art["south"] = draw(*px(w, h), south)
    if side:
        art["east"] = art["west"] = draw(*px(dp, h), side)
    if up:
        art["up"] = draw(*px(w, dp), up)
    if down:
        art["down"] = draw(*px(w, dp), down)
    p.box(bone, c, sz, color, art=art or None, mat=mat)


def around(bone, c, sz, color, fn):
    block(bone, c, sz, color, north=fn, south=fn, side=fn, up=fn, down=fn)


# ---------------- than ----------------
p.groups["body"]["origin"] = [0, 6, 0.5]
for c, sz in (((0, 7.2, -0.2), (6.4, 6, 5.2)), ((0, 6.8, -0.2), (7.4, 4.6, 4.4))):
    block("body", c, sz, FUR, north=patch(c[0], c[1], sz[0], sz[1], chest), south=fur, side=fur, up=fur, down=cream)
block("body", (0, 5, 1.8), (7.2, 4.4, 5), FUR, north=cream, south=rear, side=fur, up=fur, down=cream)
for s in (1, -1):
    block("body", (s * 3.5, 4.4, 1.4), (2.2, 3.4, 4.2), FUR, north=fur, south=fur, side=fur, up=fur)

# chan truoc (paw) va chan sau (leg)
for s, n in ((1, "l"), (-1, "r")):
    f = p.bone(f"paw_{n}", (s * 1.9, 7, -2.2), "body")
    around(f, (s * 1.95, 4.9, -2.9), (1.9, 4.4, 1.9), FUR, fur)
    around(f, (s * 1.95, 3.1, -3.3), (2.2, 1.4, 2.6), CREAM, cream)
    for dx in (-0.55, 0.15):
        p.box(f, (s * 1.95 + dx + 0.2, 2.75, -4.65), (0.2, 0.7, 0.15), CREAM_D)
    b = p.bone(f"leg_{n}", (s * 3.6, 4, 0.5), "body")
    around(b, (s * 3.9, 3, -1), (2.2, 1.3, 3.4), CREAM, cream)

# duoi cuon
tl = p.bone("tail", (0, 6, 4), "body")
TAIL = ((0.8, 5.8, 4.8, 3.0), (2.3, 6.4, 5.1, 3.0), (3.7, 7.3, 5.0, 3.1), (4.8, 8.5, 4.6, 3.1), (5.3, 9.9, 4.0, 3.0), (5.0, 11.1, 3.4, 2.7), (3.9, 11.6, 3.0, 2.3), (2.9, 11.1, 2.9, 1.7))
for i, (x, y, z, w) in enumerate(TAIL):
    light = i >= 6
    around(tl, (x, y, z), (w, w * 0.9, w * 0.9 + i % 2 * 0.1), CREAM if light else FUR, cream if light else fur)
    if 2 <= i < 6:                                                  # long bung kem mat trong duoi
        block(tl, (x - w * 0.36, y - w * 0.12, z - w * 0.36), (w * 0.45, w * 0.7, w * 0.3), CREAM, north=cream, side=cream)

# khan co
around("body", (0, 10.3, -0.5), (7.4, 1.1, 6.2), SCARF, scarf)
def knot(t):
    img = Image.new("RGBA", (16, 10))
    d = ImageDraw.Draw(img)
    for pts in (((7, 1), (1, 9), (6, 9)), ((8, 1), (14, 8), (9, 9))):
        d.polygon(pts, fill=(53, 168, 108, 255), outline=(30, 116, 72, 255))
    d.rectangle([5, 0, 10, 3], fill=(53, 168, 108, 255), outline=(30, 116, 72, 255))
    return img


p.plane("body", (0, 9.4, 2.75), (3.6, 2.4), knot)
kn = p.bone("anten_khan", (0, 10.4, -3.7), "body")
p.plane(kn, (0, 8.9, -3.85), (5.6, 3.2), bandana)
p.box(kn, (0, 10.35, -3.9), (1, 1, 0.6), "#ffc83c", mat="gold")
p.box(kn, (0, 10.1, -4.25), (0.3, 0.3, 0.15), INK)

# ---------------- dau ----------------
p.bone("head", (0, 10.8, -0.6), "body")
for c, sz in (((0, 14.6, -0.8), (9, 7, 6.8)), ((0, 13.0, -0.8), (10.6, 3.2, 5.4)), ((0, 14.7, -0.8), (7.4, 7.8, 5.8))):
    block("head", c, sz, FUR, north=patch(c[0], c[1], sz[0], sz[1], mask), south=saddle,
          side=patch(c[2], c[1], sz[2], sz[1], lambda x, y: CREAM if y < (13.7 if sz[0] > 10 else 12.6) else None), up=fur, down=cream)
block("head", (0, 12.45, -4.85), (4.2, 2.3, 1.7), CREAM, north=muzzle, side=cream, up=cream, down=cream)
block("head", (0, 13.4, -5.8), (1.5, 0.95, 0.7), INK, north=nose, up=nose, side=nose, mat="skin")
p.bone("jaw", (0, 11.5, -4.8), "head")
block("jaw", (0, 10.95, -5.35), (1.6, 0.9, 0.55), PINK, north=tongue, side=tongue, down=tongue, mat="skin")
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.3, 14.7, -4.32), "head")
    p.plane(f"eye_{n}", (s * 2.3, 14.7, -4.33), (1.7, 1.9), eye_art)
    p.bone(f"lid_{n}", (s * 2.3, 14.7, -4.36), "head")
    p.plane(f"lid_{n}", (s * 2.3, 14.7, -4.37), (1.85, 2.05), lid_art)
    e = p.bone(f"ear_{n}", (s * 3.5, 17.6, -0.6), "head")
    for x, y, w, h, dp in ((3.5, 18.4, 3, 1.5, 1.9), (3.8, 19.7, 2.2, 1.2, 1.7), (4.05, 20.75, 1.3, 1, 1.4), (4.2, 21.45, 0.6, 0.5, 1)):
        around(e, (s * x, y, -0.6), (w, h, dp), FUR, fur)
    for x, y, w, h in ((3.5, 18.45, 1.6, 1.5), (3.75, 19.65, 1, 1.1)):
        block(e, (s * x, y, -0.6 - 1.0), (w, h, 0.2), PINK, north=inner)

# ---------------- san co va do choi ----------------
p.bone("circle", (0, 2.3, 0), "root")
p.plane("circle", (0, 2.35, 0), (21, 21), grass, facing="y")


def bowl(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#4c8ce0")
    d.line([(0, 0), (W, 0)], fill="#a4d0ff")
    d.line([(0, H - 1), (W, H - 1)], fill="#2c5ca8")
    cx = W // 2
    y = H // 2
    d.line([(cx - 3, y), (cx + 3, y)], fill="#ffffff")
    for x in (cx - 4, cx + 3):
        for dy in (-1, 1):
            d.rectangle([x, y + dy, x + 1, y + dy], fill="#ffffff")


def kibble(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c5428")
    for i in range(W * H // 6):
        x, y = (i * 7 + 2) % W, (i * 5 + i // 2 + 1) % H
        d.rectangle([x, y, x + 1, y + 1], fill="#c08040" if i % 2 else "#6c3c18")


block("circle", (-6.6, 3.2, -3), (3.6, 1.5, 3.6), "#4c8ce0", north=bowl, south=bowl, side=bowl, up=kibble, mat="soft")
for x, y, z in ((-6.9, 4.1, -3.3), (-6.1, 4.05, -2.6), (-6.4, 4.1, -3.8)):
    p.box("circle", (x, y, z), (0.8, 0.5, 0.8), "#a86c34", mat="soft")
# khuc xuong
for x, y, z, w, h, dp in ((6.4, 2.9, -3.6, 3.4, 0.9, 0.9), (4.7, 3.05, -4.05, 1.1, 1.1, 1.1), (4.7, 3.05, -3.15, 1.1, 1.1, 1.1),
                          (8.1, 3.05, -4.05, 1.1, 1.1, 1.1), (8.1, 3.05, -3.15, 1.1, 1.1, 1.1)):
    p.box("circle", (x, y, z), (w, h, dp), "#fffaea", mat="soft")
# qua bong
p.bone("float_bong", (7, 3.8, 2.6), "root")
for dims, col in (((2.8, 1.9, 1.9), "#f05858"), ((1.9, 2.8, 1.9), "#f05858"), ((1.9, 1.9, 2.8), "#f05858"), ((2.55, 0.7, 2.55), "#fff4e0"), ((2.4, 2.4, 2.4), "#f05858")):
    p.box("float_bong", (7, 3.8, 2.6), dims, col, mat="soft")

# ---------------- tim, gau, Zzz, buom ----------------
p.bone("float_tim", (-8, 19, -4), "root")
p.plane("float_tim", (-8, 19, -4), (4.6, 4), heart, glow=True)
p.bone("float_gau", (6.6, 12.5, -5), "root")
p.plane("float_gau", (6.6, 12.5, -5), (3, 3.5), woof, glow=True)
p.bone("float_zz", (-7.5, 15, -5), "root")
p.plane("float_zz", (-7.5, 15, -5), (4.6, 4.6), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


wag = lambda n, amp: lambda k: (amp * S(TAU * n * k), 0, 0)
for anim, beats in {"idle": 6, "fly": 8, "happy": 10, "greet": 8, "sleep": 1}.items():
    p.animate(anim, "root", "rotation", still)
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "body", "position", still)
    p.animate(anim, "body", "scale", lambda k: (1 + 0.01 * S(TAU * 2 * k), 1 + 0.018 * S(TAU * 2 * k), 1))
    p.animate(anim, "head", "rotation", still)
    p.animate(anim, "head", "position", still)
    p.animate(anim, "jaw", "rotation", still)
    p.animate(anim, "jaw", "position", still)
    p.animate(anim, "jaw", "scale", lambda k: SHOW)
    p.animate(anim, "tail", "rotation", lambda k, n=beats: (0, 0, 22.5 * round(S(TAU * n * k))) if n > 1 else (0, 0, 0))
    p.animate(anim, "tail", "position", wag(beats, 0.5 if beats > 1 else 0.15))
    p.animate(anim, "anten_khan", "rotation", still)
    for n in ("l", "r"):
        p.animate(anim, f"paw_{n}", "rotation", still)
        p.animate(anim, f"paw_{n}", "position", still)
        p.animate(anim, f"leg_{n}", "rotation", still)
        p.animate(anim, f"leg_{n}", "position", still)
        p.animate(anim, f"ear_{n}", "rotation", still)
    p.animate(anim, "float_bong", "position", still)
    p.animate(anim, "float_tim", "scale", lambda k: HIDE)
    p.animate(anim, "float_gau", "scale", lambda k: HIDE)
    p.animate(anim, "float_zz", "scale", lambda k: HIDE)
# cho: the luoi, nghieng dau, giat tai
pant = lambda k: (0, 0.3 * abs(S(TAU * 8 * k)), 0)
p.animate("idle", "jaw", "position", pant)
p.animate("idle", "head", "rotation", lambda k: (0, 0, 22.5 if 0.3 < k < 0.55 else -22.5 if 0.72 < k < 0.9 else 0))
p.animate("idle", "ear_l", "rotation", lambda k: (0, 0, -22.5 if 0.08 < k < 0.14 else 0))
p.animate("idle", "ear_r", "rotation", lambda k: (0, 0, 22.5 if 0.62 < k < 0.68 else 0))
# chay: chan doi nhau, nhap nho, tai cup
hop = lambda k: abs(S(TAU * 3 * k))
p.animate("fly", "body", "position", lambda k: (0, 2.2 * hop(k), 0))
p.animate("fly", "jaw", "position", pant)
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"paw_{n}", "rotation", lambda k, s=s: (-45 * max(0, round(s * S(TAU * 3 * k))), 0, 0))
    p.animate("fly", f"leg_{n}", "position", lambda k, s=s: (0, 0.6 * max(0, -s * S(TAU * 3 * k)), -1.2 * s * S(TAU * 3 * k)))
    p.animate("fly", f"ear_{n}", "rotation", lambda k, s=s: (22.5, 0, 0))
# vui: nhay xoay tron, bong nay
turn = lambda k: min(1.0, max(0.0, (k - 0.12) / 0.5))
p.animate("happy", "body", "rotation", lambda k: (0, 360 * turn(k), 0))
p.animate("happy", "body", "position", lambda k: (0, 4.5 * S(math.pi * turn(k)) + (1.8 * abs(S(TAU * 3 * (k - 0.62))) if k > 0.62 else 0), 0))
p.animate("happy", "float_bong", "position", lambda k: (0, 6 * abs(S(TAU * 2 * k)), 0))
p.animate("happy", "float_tim", "scale", pop(0.55, 0.98))
p.animate("happy", "jaw", "position", pant)
# chao: gio chan vay, sua gau gau
hi = lambda k: 0.12 < k < 0.88
p.animate("greet", "paw_r", "rotation", lambda k: ((-135, -157.5)[int(k * 12) % 2], 0, 0) if hi(k) else (0, 0, 0))
p.animate("greet", "paw_r", "position", lambda k: (3.2, 1.6, -1.6) if hi(k) else (0, 0, 0))
p.animate("greet", "head", "rotation", lambda k: (0, 0, -22.5 if hi(k) else 0))
p.animate("greet", "jaw", "position", lambda k: (0, -0.5 if int(k * 10) % 2 else 0, 0) if hi(k) else (0, 0, 0))
p.animate("greet", "float_gau", "scale", lambda k: SHOW if hi(k) and int(k * 10) % 2 else HIDE)
p.animate("greet", "float_tim", "scale", pop(0.15, 0.9))
# ngu: nam dai, go dau len hai chan
p.animate("sleep", "body", "position", lambda k: (0, -1.4, 0))
for n in ("l", "r"):
    p.animate("sleep", f"paw_{n}", "rotation", lambda k: (-90, 0, 0))
    p.animate("sleep", f"paw_{n}", "position", lambda k: (0, -2.6, -0.4))
    p.animate("sleep", f"leg_{n}", "position", lambda k: (0, 1.4, 0))
    p.animate("sleep", f"ear_{n}", "rotation", lambda k, s=1 if n == "l" else -1: (0, 0, -s * 22.5))
p.animate("sleep", "head", "position", lambda k: (0, -3.2 + 0.25 * S(TAU * k), -1.4))
p.animate("sleep", "jaw", "scale", lambda k: HIDE)
p.animate("sleep", "anten_khan", "rotation", lambda k: (-45, 0, 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "drop", "rise"
p.save()

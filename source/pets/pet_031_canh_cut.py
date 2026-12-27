"""Canh Cut Khan Len (thuong): chim canh cut doi mu len qua bong, quang khan, dung tren tang bang.
Bay = tap bay bang chum bong bong; vui = truot bung; ca nhay len tu lo bang. Khong dung khoi nghieng."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw

p = Pet(31, "canh_cut", "Canh Cut Khan Len", "[thuong] con vat",
        "Canh cut doi mu len qua bong, quang khan soc, dung tren tang bang co lo ca; tap bay bang bong bong, vui thi truot bung")

NAVY, NAVY_D, NAVY_L = "#2e3c62", "#1c2644", "#4c6294"
WHITE, SHADE, PINK = "#f8faff", "#d0dcf0", "#ff9cb0"
ORANGE, ORANGE_D, ORANGE_L = "#ff9a2c", "#c86414", "#ffc468"
TEAL, TEAL_D, YELLOW, YELLOW_D = "#1fae9e", "#137468", "#ffd152", "#d69a1c"
ICE, ICE_D, ICE_L = "#a8dcf8", "#6cacdc", "#e4f6ff"
INK = "#161a28"


def navy(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=NAVY)
    for i in range(W * H // 16):
        x, y = (i * i * 7 + i * 19 + 3) % W, (i * 11 + i // 3 * 5 + 1) % H
        d.line([(x, y), (x, y + 1)], fill=NAVY_L if i % 3 == 0 else NAVY_D)


def flipper(d, t, W, H):
    navy(d, t, W, H)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY_L)
    d.line([(1, 0), (1, H)], fill="#6c84b8")


def front(cx, cy, w, h, shape):
    """Mat truoc: to trang theo toa do that de cac khoi chong nhau van khop mang."""
    def fn(d, t, W, H):
        navy(d, t, W, H)
        for px in range(W):
            for py in range(H):
                x = cx - w / 2 + (px + 0.5) / W * w
                y = cy + h / 2 - (py + 0.5) / H * h
                v = shape(x, y)
                if v:
                    d.point((px, py), fill=v)
    return fn


def tummy(x, y):
    r = (x / 3.5) ** 2 + ((y - 6.6) / 4.9) ** 2
    if r > 1:
        return None
    return SHADE if r > 0.82 or (y < 5 and int(x * 3 + y * 5) % 7 == 0) else WHITE


def mask(x, y):
    """Mang mat trang hinh tim."""
    r = min(((abs(x) - 1.75) / 1.95) ** 2 + ((y - 14.4) / 1.9) ** 2, (x / 3.2) ** 2 + ((y - 12.6) / 1.8) ** 2)
    if r > 1:
        return None
    if ((abs(x) - 2.8) / 0.65) ** 2 + ((y - 13.05) / 0.42) ** 2 < 1:
        return PINK
    return SHADE if r > 0.8 else WHITE


def back(d, t, W, H):
    navy(d, t, W, H)
    for x, y in ((W // 3, H // 4), (W * 2 // 3, H // 3), (W // 2, H // 2), (W // 4, H * 2 // 3), (W * 3 // 4, H * 2 // 3)):
        d.line([(x - 2, y), (x, y + 2), (x + 2, y)], fill=NAVY_L)


def knit(base, dark, band, band_d):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        for x in range(0, W, 2):
            for y in range(x // 2 % 2, H, 3):
                d.point((x, y), fill=dark)
        top, bot = H // 3, max(H // 3, H * 2 // 3)
        d.rectangle([0, top, W, bot], fill=band)
        for x in range(1, W, 3):
            d.point((x, (top + bot) // 2), fill=band_d)
        d.line([(0, H - 1), (W, H - 1)], fill=dark)
    return fn


def ribbed(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=TEAL)
    for x in range(0, W, 3):
        d.line([(x, 0), (x, H)], fill=TEAL_D)
    d.line([(0, 0), (W, 0)], fill="#6ce0d0")


def tail_end(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=TEAL)
    for y in range(1, H - 3, 4):
        d.rectangle([0, y, W, y + 1], fill=YELLOW)
    for x in range(W):
        d.line([(x, H - 3), (x, H)], fill=YELLOW if x % 2 else TEAL_D)


def orange(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ORANGE)
    d.line([(0, 0), (W, 0)], fill=ORANGE_L)
    d.line([(0, H - 1), (W, H - 1)], fill=ORANGE_D)


def mouth(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c2c40")
    d.ellipse([W * 0.2, H * 0.3, W * 0.8, H * 1.3], fill="#ff8496")


def snow(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WHITE)
    for i in range(W * H // 18):
        d.point(((i * i * 5 + i * 23 + 1) % W, (i * 13 + 2) % H), fill=SHADE if i % 3 else ICE)


def ice(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ICE)
    for x in range(2, W, 8):
        d.line([(x, 0), (x + 3, H // 2), (x + 1, H)], fill=ICE_L)
        d.line([(x + 4, H // 3), (x + 6, H)], fill=ICE_D)
    d.line([(0, 0), (W, 0)], fill=WHITE)


def catch(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#3c78b8")
    for x, y in ((1, 2), (5, 6), (6, 1)):
        d.ellipse([x, y, x + 3, y + 2], fill="#c4e0f8")
        d.point((x + 2, y + 1), fill=INK)
    d.rectangle([0, 0, W - 1, H - 1], outline="#8c5428")


def bucket(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#c87c40")
    for x in range(0, W, 3):
        d.line([(x, 0), (x, H)], fill="#8c5428")
    for y in (2, H - 3):
        d.line([(0, y), (W, y)], fill="#8c94a8", width=1)


# ---------------- tranh ----------------
def eye_art(t):
    img = Image.new("RGBA", (7, 9))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 6, 8], fill=(22, 26, 40, 255))
    d.rectangle([1, 2, 2, 3], fill=(255, 255, 255, 255))
    d.point((4, 6), fill=(150, 200, 255, 255))
    d.point((3, 6), fill=(150, 200, 255, 255))
    return img


def lid_art(t):
    img = Image.new("RGBA", (7, 9))
    d = ImageDraw.Draw(img)
    d.line([(0, 6), (2, 4), (4, 4), (6, 6)], fill=(22, 26, 40, 255), width=2)
    return img


def fish(t):
    img = Image.new("RGBA", (12, 9))
    d = ImageDraw.Draw(img)
    w = round(S(TAU * t * 3))
    d.polygon([(2, 4), (5, 1), (9, 2), (11, 4), (9, 6), (5, 7)], fill=(255, 168, 60, 255), outline=(150, 74, 20, 255))
    d.polygon([(2, 4), (0, 1 + w), (0, 7 + w)], fill=(255, 208, 96, 255), outline=(150, 74, 20, 255))
    d.point((8, 3), fill=(20, 20, 30, 255))
    d.line([(6, 3), (6, 5)], fill=(255, 220, 130, 255))
    return img


fish.animated = True


def fish_tail(flip):
    def art(t):
        img = Image.new("RGBA", (9, 8))
        d = ImageDraw.Draw(img)
        d.polygon([(4, 7), (3, 4), (0, 0 + flip), (4, 2), (8, 1 - flip), (5, 4)], fill=(196, 228, 255, 255), outline=(60, 110, 176, 255))
        return img
    return art


def hole(t):
    img = Image.new("RGBA", (18, 14))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 17, 13], fill=(228, 246, 255, 255), outline=(108, 172, 220, 255))
    d.ellipse([2, 2, 15, 11], fill=(36, 90, 160, 255))
    r = 1 + 4 * t
    d.ellipse([9 - r, 7 - r * 0.6, 9 + r, 7 + r * 0.6], outline=(120, 190, 240, 255))
    return img


hole.animated = True


def balloons(t):
    img = Image.new("RGBA", (30, 34))
    d = ImageDraw.Draw(img)
    for i, (x, y, col, hi) in enumerate(((8, 9, (255, 100, 130, 255), (255, 200, 210, 255)), (22, 10, (90, 170, 255, 255), (200, 228, 255, 255)),
                                         (15, 6, (255, 210, 70, 255), (255, 244, 190, 255)))):
        dx = round(S(TAU * (t + i / 3)))
        d.line([(x + dx, y + 6), (15, 33)], fill=(90, 96, 120, 255))
        d.ellipse([x - 6 + dx, y - 6, x + 6 + dx, y + 7], fill=col, outline=(80, 50, 80, 255))
        d.ellipse([x - 3 + dx, y - 3, x - 1 + dx, y], fill=hi)
    return img


balloons.animated = True


def flake(i):
    def art(t):
        img = Image.new("RGBA", (7, 7))
        d = ImageDraw.Draw(img)
        col = (255, 255, 255, 255)
        if int(t * 4 + i) % 2:
            d.line([(1, 1), (5, 5)], fill=col)
            d.line([(5, 1), (1, 5)], fill=col)
            d.point((3, 3), fill=(140, 200, 255, 255))
        else:
            d.polygon([(3, 0), (6, 3), (3, 6), (0, 3)], outline=col)
            d.point((3, 3), fill=col)
        return img
    art.animated = True
    return art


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
        for off, col in ((1, (40, 60, 120, 255)), (0, (255, 255, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def sides(a):
    return {f: a for f in ("north", "south", "east", "west")}


def block(bone, c, sz, color, north=None, south=None, side=None, up=None, down=None):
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
    p.box(bone, c, sz, color, art=art)


# ---------------- than ----------------
p.groups["body"]["origin"] = [0, 8, 0.3]
for c, sz in (((0, 7.4, 0.3), (8, 7.4, 6.4)), ((0, 6.6, 0.3), (9.2, 5, 5.2)), ((0, 7.1, 0.3), (6.8, 6.6, 7.4))):
    block("body", c, sz, NAVY, north=front(c[0], c[1], sz[0], sz[1], tummy), south=back, side=navy, up=navy, down=navy)
block("body", (0, 4.2, 4.1), (2.2, 1, 1.6), NAVY_D, side=navy, south=navy, up=navy)                  # duoi

# chan
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 2.2, 4, -1), "body")
    block(b, (s * 2.3, 3.45, -2.6), (2.8, 0.9, 2.8), ORANGE, north=orange, side=orange, up=orange)
    for dx in (-0.95, 0, 0.95):
        p.box(b, (s * 2.3 + dx, 3.3, -4.3), (0.75, 0.6, 0.8), ORANGE, mat="skin")

# canh tay
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 4.6, 10.2, 0.3), "body")
    block(a, (s * 5.25, 8.4, 0.3), (1.2, 4.4, 3.6), NAVY, north=flipper, south=flipper, side=flipper, up=flipper, down=navy)
    block(a, (s * 5.75, 5.7, 0.3), (1, 1.4, 2.8), NAVY, north=flipper, south=flipper, side=flipper, down=navy)
    block(a, (s * 6.15, 4.75, 0.3), (0.8, 0.8, 1.7), NAVY, north=flipper, south=flipper, side=flipper, down=navy)

# ---------------- dau ----------------
p.bone("head", (0, 11.8, 0.2), "body")
for c, sz in (((0, 14.4, 0.2), (8, 5.4, 6.2)), ((0, 14.1, 0.2), (9, 3.8, 5)), ((0, 14.3, 0.2), (6.8, 5, 7))):
    block("head", c, sz, NAVY, north=front(c[0], c[1], sz[0], sz[1], mask), south=back, side=navy, up=navy, down=navy)
block("head", (0, 13.25, -3.95), (2.6, 0.9, 1.5), ORANGE, north=orange, side=orange, up=orange)
p.box("head", (0, 13.15, -4.85), (1.5, 0.6, 0.5), ORANGE_D, mat="skin")
p.bone("jaw", (0, 12.6, -3.2), "head")
block("jaw", (0, 12.45, -3.85), (2, 0.6, 1.2), ORANGE, north=orange, side=orange, up=mouth, down=orange)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.85, 14.5, -3.34), "head")
    p.plane(f"eye_{n}", (s * 1.85, 14.5, -3.35), (1.5, 1.9), eye_art)
    p.bone(f"lid_{n}", (s * 1.85, 14.5, -3.38), "head")
    p.plane(f"lid_{n}", (s * 1.85, 14.5, -3.39), (1.6, 1.95), lid_art)
# khan
p.bone("khan", (0, 11.8, 0.2), "head")
for c, sz in (((0, 11.3, 0.2), (8.8, 1.5, 7)), ((0, 11.3, 0.2), (7.4, 1.6, 8))):
    block("khan", c, sz, TEAL, north=ribbed, south=ribbed, side=ribbed, up=ribbed, down=ribbed)
kn = p.bone("anten_khan", (2.4, 11, -3.9), "khan")
block(kn, (2.5, 9.2, -4.25), (1.8, 3.4, 0.45), TEAL, north=tail_end, south=tail_end, side=ribbed)
p.box(kn, (2.4, 11.2, -4.2), (2.2, 1.1, 0.8), TEAL_D, mat="cloth")

# mu len
brim = knit(TEAL, TEAL_D, YELLOW, YELLOW_D)
cap = knit(YELLOW, YELLOW_D, TEAL, TEAL_D)
block("head", (0, 17.2, 0.2), (8.6, 1.2, 7.4), TEAL, north=brim, south=brim, side=brim, up=cap, down=brim)
block("head", (0, 18.3, 0.2), (7, 1.1, 5.8), YELLOW, north=cap, south=cap, side=cap, up=cap)
block("head", (0, 19.2, 0.2), (5, 0.8, 4.2), YELLOW, north=cap, south=cap, side=cap, up=cap)
pom = p.bone("anten_bong", (0, 19.6, 0.2), "head")
for dims in ((1.9, 1.6, 1.9), (2.3, 1, 1.2), (1.2, 1, 2.3), (1.1, 2.1, 1.1)):
    p.box(pom, (0, 20.4, 0.2), dims, WHITE, mat="fur")

# bong bong (hien khi bay)
p.bone("float_bong", (0, 17.6, 4.2), "body")
p.plane("float_bong", (0, 22.2, 4.3), (8.4, 9.5), balloons)

# ---------------- tang bang ----------------
p.bone("circle", (0, 1.5, 0), "root")
for c, sz in (((0, 2.1, -0.2), (14, 1.6, 11)), ((0.2, 2.05, 0), (11, 1.6, 13.4))):
    block("circle", c, sz, ICE, north=ice, south=ice, side=ice, up=snow, down=ice)
block("circle", (-0.3, 0.8, 0.2), (10.4, 1.2, 9), ICE_D, north=ice, south=ice, side=ice, down=ice)
block("circle", (0.6, -0.1, -0.4), (6, 0.8, 5.4), ICE_D, north=ice, south=ice, side=ice, down=ice)
for x, z, ln in ((-5, -5.3, 1.4), (-3.4, -6.4, 0.9), (4.6, -6.3, 1.6), (6.6, -3, 1.1), (-6.7, 3, 1.7), (3, 6.4, 1.2), (-2, 6.4, 0.8)):
    p.box("circle", (x, 1.3 - ln / 2, z), (0.55, ln, 0.55), ICE_L, mat="crystal")
    p.box("circle", (x, 1.3 - ln - 0.25, z), (0.3, 0.5, 0.3), WHITE, mat="crystal")
for x, z, w in ((-5.6, 3.6, 2.2), (-4.2, 4.8, 1.5), (5.4, 4.2, 1.8)):
    p.box("circle", (x, 2.9 + w * 0.25, z), (w, w * 0.5, w), WHITE, mat="soft")
    p.box("circle", (x, 2.9 + w * 0.6, z), (w * 0.55, w * 0.3, w * 0.55), WHITE, mat="soft")
# xo ca
bk = draw(11, 9, bucket)
p.box("circle", (-5.6, 4, -2.6), (2.6, 2.2, 2.6), "#c87c40", art=sides(bk) | {"up": draw(10, 10, catch)})
p.plane("circle", (-6, 5.7, -2.9), (1.8, 1.6), fish_tail(0))
p.plane("circle", (-5.1, 5.5, -2.2), (1.6, 1.4), fish_tail(1))
# lo ca va ca nhay
p.plane("circle", (5.3, 2.93, -3.5), (3.8, 3), hole, facing="y")
p.bone("float_ca", (5.3, 3.2, -3.5), "root")
p.plane("float_ca", (5.5, 3.6, -3.6), (3.6, 2.7), fish)

# ---------------- quanh ----------------
p.bone("float_tim", (-8, 18, -3), "root")
p.plane("float_tim", (-8, 18, -3), (4.6, 4), heart, glow=True)
p.bone("float_zz", (-8, 19, -3), "root")
p.plane("float_zz", (-8, 19, -3), (4.6, 4.6), zzz, glow=True)
FLAKES = ((-9, 20, 1), (8.5, 17, -2), (9.5, 22, 3), (-7, 14, 5))
for i, (x, y, z) in enumerate(FLAKES):
    f = p.bone(f"float_tuyet{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (1.7, 1.7), flake(i), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def ramp(k, a, b, e=0.1):
    return max(0.0, min(1.0, (k - a) / e, (b - k) / e))


def fall(i, k, loops):
    u = (k * loops + i * 0.27) % 1
    return (0.8 * S(TAU * (u + i * 0.3)), 2 - 7 * u, 0)


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    p.animate(anim, "root", "rotation", still)
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "body", "position", still)
    p.animate(anim, "head", "rotation", still)
    p.animate(anim, "head", "position", still)
    p.animate(anim, "jaw", "rotation", still)
    p.animate(anim, "body", "scale", lambda k, a=anim: (1 + 0.012 * S(TAU * 2 * k), 1 + 0.016 * S(TAU * 2 * k), 1))
    p.animate(anim, "anten_khan", "rotation", lambda k: (0, 0, 22.5 * round(0.7 * S(TAU * 2 * k))))
    p.animate(anim, "anten_bong", "rotation", still)
    p.animate(anim, "anten_bong", "position", lambda k, b=3 if anim == "fly" else 2: (0, 0.3 * abs(S(TAU * b * k)), 0))
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * (S(TAU * 2 * k) > 0.8)))
        p.animate(anim, f"arm_{n}", "position", still)
        p.animate(anim, f"leg_{n}", "rotation", still)
        p.animate(anim, f"leg_{n}", "position", still)
    p.animate(anim, "khan", "rotation", still)
    p.animate(anim, "float_bong", "position", still)
    p.animate(anim, "float_bong", "scale", lambda k: HIDE)
    p.animate(anim, "float_ca", "scale", lambda k: HIDE)
    p.animate(anim, "float_ca", "position", still)
    p.animate(anim, "float_tim", "scale", lambda k: HIDE)
    p.animate(anim, "float_zz", "scale", lambda k: HIDE)
    p.animate(anim, "circle", "position", still)
    for i in range(len(FLAKES)):
        p.animate(anim, f"float_tuyet{i}", "position", lambda k, i=i, n=1: fall(i, k, n))
# cho: quay dau nhin, ca nhay khoi lo
jump = lambda k: (0, 7 * S(math.pi * (k - 0.5) / 0.24), 0) if 0.5 < k < 0.74 else (0, 0, 0)
p.animate("idle", "float_ca", "position", jump)
p.animate("idle", "float_ca", "scale", lambda k: SHOW if 0.51 < k < 0.73 else HIDE)
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 if 0.12 < k < 0.32 else -22.5 if 0.52 < k < 0.72 else 0, 0))
# bay: chum bong nhac len khoi tang bang, dap canh
p.animate("fly", "float_bong", "scale", lambda k: SHOW)
p.animate("fly", "body", "position", lambda k: (0, 2.6 + 0.6 * S(TAU * 2 * k), 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (45, 90)[int(k * 12) % 2]))
    p.animate("fly", f"leg_{n}", "position", lambda k, s=s: (0, -0.3 + 0.4 * s * S(TAU * 3 * k), 0))
# vui: nga xuong truot bung tien lui roi bat day
down = lambda k: ramp(k, 0.08, 0.86)
p.animate("happy", "body", "rotation", lambda k: (90 * down(k), 0, 0))
p.animate("happy", "body", "position", lambda k: (0, -0.9 * down(k) + (2.5 * S(math.pi * (k - 0.86) / 0.14) if k > 0.86 else 0),
                                                 -3.5 * down(k) * S(TAU * (k - 0.2) / 0.6)))
p.animate("happy", "head", "rotation", lambda k: (-90 * down(k), 0, 0))
p.animate("happy", "head", "position", lambda k: (0, 2 * down(k), -0.6 * down(k)))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (45 if int(k * 16) % 2 else 67.5) * (down(k) > 0.5)))
p.animate("happy", "jaw", "rotation", lambda k: (22.5 if down(k) > 0.5 else 0, 0, 0))
p.animate("happy", "float_tim", "scale", pop(0.3, 0.98))
# chao: vay canh, keu, tim
hi = lambda k: 0.12 < k < 0.88
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, (112.5, 135)[int(k * 12) % 2]) if hi(k) else (0, 0, 0))
p.animate("greet", "jaw", "rotation", lambda k: (22.5 if hi(k) and int(k * 8) % 2 else 0, 0, 0))
p.animate("greet", "head", "position", lambda k: (0, 0.5 * abs(S(TAU * 3 * k)), 0) if hi(k) else (0, 0, 0))
p.animate("greet", "float_tim", "scale", pop(0.15, 0.9))
# ngu: guc dau vao khan
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 0))
p.animate("sleep", "head", "position", lambda k: (0, -0.5 + 0.2 * S(TAU * k), 0))
for n in ("l", "r"):
    p.animate("sleep", f"arm_{n}", "rotation", still)
p.animate("sleep", "anten_khan", "rotation", still)
p.animate("sleep", "khan", "rotation", lambda k: (-22.5, 0, 0))
p.animate("happy", "anten_khan", "rotation", lambda k: (0, 0, 90 if down(k) > 0.5 else 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "drop", "rise"
p.save()

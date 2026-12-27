"""Ca Chep Hoa Rong (huyen thoai): ca chep vang do vay lon, nhu sung rong, rau dai, vay lua, duoi quat,
boi uon minh vuot cong Vu Mon tren song nuoc; khi vui nhay vot, hien bong rong vang."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, mandala, sweep

p = Pet(59, "ca_chep_hoa_rong", "Ca Chep Hoa Rong", "[huyen thoai] thu",
        "Ca chep vang do nhu sung rong, rau dai va duoi quat, boi uon minh vuot cong Vu Mon, khi vui nhay vot hoa bong rong vang")

ORANGE, ORANGE_D, ORANGE_L = "#ff8c20", "#d85c08", "#ffc050"
RED, RED_D, RED_L = "#e83c30", "#a81820", "#ff7c5c"
CREAM, CREAM_D = "#fff0d0", "#f4cc90"
GOLD, GOLD_D, GOLD_L = "#ffcc38", "#b07810", "#fff4a0"
INK = "#3c1018"


# ---------------- vay ca ----------------
def scales(base, edge, light, patch=None, seed=0):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        rnd = random.Random(W * 7 + H * 3 + seed)
        if patch:
            for i in range(max(2, W * H // 170)):
                x, y = rnd.randrange(W), rnd.randrange(max(1, H * 2 // 3))
                r = rnd.randint(3, 5)
                d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=patch if i % 2 else CREAM)
        k = int(((t * 1.5) % 1) * (W + H + 12)) - 6
        for j, y in enumerate(range(1, H + 2, 3)):
            for x in range(-2 + (j % 2) * 2, W + 1, 4):
                d.arc([x, y - 3, x + 4, y + 1], 10, 170, fill=edge)
                d.point((x + 2, y - 1), fill=GOLD_L if abs(x + y - k) < 4 else light)

    fn.animated = True
    return fn


side = scales(ORANGE, ORANGE_D, ORANGE_L, RED, 1)
back = scales(RED, RED_D, RED_L, ORANGE, 2)
belly = scales(CREAM, CREAM_D, "#ffffff")


def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ORANGE)
    d.ellipse([3, H * 0.55, W - 4, H * 1.5], fill=CREAM)
    cx = W // 2
    d.polygon([(cx - 5, 0), (cx + 5, 0), (cx + 3, 5), (cx, 8), (cx - 3, 5)], fill=RED)
    for s in (1, -1):
        d.ellipse([cx + s * 11 - 3, H - 10, cx + s * 11 + 3, H - 7], fill="#ff6c60")
        d.arc([cx + s * 14 - 4, 6, cx + s * 14 + 4, H - 6], 90 if s > 0 else -90, 270 if s > 0 else 90, fill=ORANGE_D)


def lips(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffa08c")
    d.ellipse([2, 2, W - 3, H - 2], fill="#c84450", outline="#ff7c70")


def lip_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffa08c")
    d.line([(0, H - 1), (W, H - 1)], fill="#e07468")


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    for x in range(2, W - 1, 4):
        d.point((x, H // 2), fill=GOLD_D)


def whisk(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)


def block(bone, c, sz, color, fn, north=None, up=None, down=None, mat="soft", rot=None, pivot=None, glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), down or fn)}
    kw = {"rot": rot, "pivot": pivot} if rot else {}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow, **kw)


def body_block(bone, c, w, h, dp):
    x, y, z = c
    block(bone, c, (w, h * 0.74, dp), ORANGE, side, up=back, down=belly)
    block(bone, c, (w * 0.72, h, dp - 0.14), ORANGE, side, up=back, down=belly)
    block(bone, c, (w * 0.9, h * 0.9, dp - 0.07), ORANGE, side, up=back, down=belly)


# ---------------- vay mem ----------------
def fin(w, h, root, tips, phase, flip=False):
    """Vay quat trong: goc 'root', cac dau tia 'tips' (toa do anh)."""
    def art(t):
        img = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(img)
        wave = lambda i: 1.4 * S(TAU * (t * 3 + phase + i * 0.17))
        pts = [(x, min(h - 1, max(0, y + wave(i)))) for i, (x, y) in enumerate(tips)]
        poly = [root]
        for a, b in zip(pts, pts[1:]):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            poly += [a, (mx + (root[0] - mx) * 0.16, my + (root[1] - my) * 0.16)]
        poly.append(pts[-1])
        d.polygon(poly, fill=(255, 126, 48, 215), outline=(196, 40, 32, 255))
        for i, (x, y) in enumerate(pts):
            d.line([root, (x, y)], fill=(255, 204, 80, 255))
            mx, my = root[0] + (x - root[0]) * 0.72, root[1] + (y - root[1]) * 0.72
            d.line([(mx, my), (x, y)], fill=(255, 244, 190, 255))
        return img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
    art.animated = True
    return art


# ---------------- than ca ----------------
p.groups["body"]["origin"] = [0, 12, 1]
body_block("body", (0, 12.0, 1.0), 7.0, 7.6, 4.8)
p.bone("head", (0, 12, -1.2), "body")
for i, (w, h, dp) in enumerate(((8.6, 4.4, 3.8), (4.8, 8.6, 3.7), (7.9, 6.2, 4.3), (6.2, 7.8, 4.2), (4.6, 4.4, 5.3))):
    block("head", (0, 12.0 + 0.015 * i, -3.7), (w, h, dp), ORANGE, side, up=back, down=belly)
block("head", (0, 12.0, -4.05), (7.0, 6.6, 5.1), ORANGE, side, north=face, up=back, down=belly)
FZ = -6.6
block("head", (0, 9.9, FZ - 0.3), (3.0, 2.0, 0.8), "#ffa08c", lip_side, north=lips)
p.bone("float_o", (0, 9.9, FZ - 0.75), "head")


def mouth_o(t):
    img = Image.new("RGBA", (10, 9))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 9, 8], fill=(130, 30, 48, 255), outline=(255, 124, 112, 255), width=2)
    d.ellipse([3, 5, 6, 7], fill=(255, 130, 150, 255))
    return img


p.plane("float_o", (0, 9.8, FZ - 0.78), (2.6, 2.3), mouth_o)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.0, 12.8, FZ - 0.02), "head")
    p.plane(f"eye_{n}", (s * 2.0, 12.7, FZ - 0.06), (2.5, 2.8), eye("#b83818", "#ffb040", INK), glow=True)
    p.bone(f"lid_{n}", (s * 2.0, 12.8, FZ - 0.08), "head")
    p.plane(f"lid_{n}", (s * 2.0, 12.7, FZ - 0.11), (2.55, 2.85), lid(INK))
    # rau dai uon
    wk = p.bone(f"anten_{n}", (s * 1.6, 10.2, FZ - 0.2), "head")
    block(wk, (s * 2.5, 10.0, FZ - 0.45), (1.9, 0.45, 0.45), GOLD, whisk, mat="gold")
    block(wk, (s * 3.6, 9.3, FZ - 0.45), (0.5, 1.6, 0.45), GOLD, whisk, mat="gold")
    block(wk, (s * 4.3, 8.4, FZ - 0.4), (1.5, 0.45, 0.45), GOLD, whisk, mat="gold")
    block(wk, (s * 5.1, 9.0, FZ - 0.35), (0.45, 1.2, 0.4), GOLD, whisk, mat="gold")
    block("head", (s * 1.0, 8.95, FZ - 0.35), (0.35, 1.2, 0.35), GOLD, whisk, mat="gold")
    # nhu sung rong
    block("head", (s * 1.9, 16.4, -3.2), (0.9, 1.8, 0.9), GOLD, gold, mat="gold")
    block("head", (s * 2.35, 17.7, -2.7), (0.75, 1.4, 0.75), GOLD, gold, mat="gold")
    block("head", (s * 2.8, 18.6, -2.0), (0.55, 0.55, 1.6), GOLD, gold, mat="gold")
    block("head", (s * 3.0, 17.4, -3.4), (1.3, 0.55, 0.55), GOLD, gold, mat="gold")
    # mang
    p.plane("head", (s * 4.55, 11.4, -2.0), (4.6, 5.4), fin(18, 22, (17, 9) if s > 0 else (17, 9), ((2, 1), (0, 8), (1, 15), (6, 21)), 0.3), facing="x")


def pearl(t):
    img = Image.new("RGBA", (12, 12))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 11, 11], fill=(255, 212, 72, 255), outline=(168, 100, 8, 255))
    d.ellipse([2, 2, 9, 9], fill=(120, 236, 255, 255))
    d.ellipse([3, 3, 5, 5], fill=(255, 255, 255, 255))
    return sweep(img, (t * 2) % 1, 2, 100)


pearl.animated = True
p.plane("head", (0, 15.3, FZ - 0.05), (2.0, 2.0), pearl, glow=True)

# vay lung
p.plane("body", (0, 17.0, 1.2), (9.4, 4.8), fin(38, 20, (19, 19), ((0, 8), (8, 1), (18, 0), (28, 3), (37, 13)), 0.0), facing="x")
p.plane("body", (0, 7.6, 2.0), (4.2, 2.6), fin(17, 10, (8, 0), ((0, 6), (5, 9), (11, 9), (16, 6)), 0.5), facing="x")
# vay nguc
for s, n in ((1, "l"), (-1, "r")):
    wg = p.bone(f"wing_{n}", (s * 3.3, 10.0, -0.6), "body")
    p.plane(wg, (s * 6.0, 8.7, -0.6), (6.4, 5.0), fin(26, 20, (0, 3), ((24, 0), (25, 7), (20, 15), (11, 19)), 0.2 if s > 0 else 0.6, flip=s < 0),
            rot=(0, 0, -s * 22.5), pivot=(s * 3.3, 10.0, -0.6))

s2 = p.bone("seg2", (0, 12, 3.2), "body")
body_block(s2, (0, 12.0, 4.9), 5.4, 6.2, 3.8)
p.plane(s2, (0, 15.8, 5.4), (4.2, 2.8), fin(17, 12, (6, 11), ((0, 3), (7, 0), (16, 6)), 0.4), facing="x")
s3 = p.bone("seg3", (0, 12, 6.6), s2)
body_block(s3, (0, 12.0, 8.0), 3.6, 4.4, 3.2)
tl = p.bone("tail", (0, 12, 9.4), s3)
body_block(tl, (0, 12.0, 10.3), 2.2, 2.8, 2.2)
p.plane(tl, (0, 12.0, 14.0), (7.2, 11.6), fin(29, 46, (0, 23), ((24, 0), (28, 9), (19, 17), (21, 23), (19, 29), (28, 37), (24, 45)), 0.1), facing="x")
p.plane(tl, (0, 12.0, 13.0), (5.0, 8.0), fin(20, 32, (0, 16), ((17, 1), (19, 9), (12, 16), (19, 23), (17, 31)), 0.5), rot=(0, 22.5, 0),
        pivot=(0, 12, 10.6))
p.plane(tl, (0, 12.0, 13.0), (5.0, 8.0), fin(20, 32, (0, 16), ((17, 1), (19, 9), (12, 16), (19, 23), (17, 31)), 0.8), rot=(0, -22.5, 0),
        pivot=(0, 12, 10.6))


# ---------------- cong Vu Mon ----------------
def pillar(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (0, H)], fill=RED_L)
    d.line([(W - 1, 0), (W - 1, H)], fill=RED_D)
    for y in range(3, H - 2, 8):                                                           # rong cuon cot
        d.line([(0, y + 4), (W, y)], fill=GOLD, width=2)
        d.point((W // 2, y + 5), fill=GOLD_L)
    d.rectangle([0, 0, W, 2], fill=GOLD)
    d.rectangle([0, H - 3, W, H], fill=GOLD)


def beam(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    for x in range(3, W - 3, 7):
        d.polygon([(x, H // 2), (x + 2, 1), (x + 4, H // 2), (x + 2, H - 2)], fill=GOLD)


def tile(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#1c8c74")
    for x in range(0, W, 4):
        d.line([(x, 0), (x, H)], fill="#10604c")
        d.line([(x + 1, 0), (x + 1, H)], fill="#48c4a0")
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD)


def stone(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c94ac")
    d.line([(0, 0), (W, 0)], fill="#c0c8dc")
    d.line([(0, H - 1), (W, H - 1)], fill="#5c6480")
    rnd = random.Random(W + H)
    for _ in range(W * H // 14):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill="#767e98")


def sign(t):
    img = Image.new("RGBA", (40, 15))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 39, 14], fill=(44, 20, 28, 255), outline=(255, 204, 56, 255), width=1)
    font = {"V": ("#...#", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."),
            "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
            "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
            "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
            "N": ("#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#")}
    gold_ = (255, 232, 120, 255)

    def put(ch, x0):
        for j, row in enumerate(font[ch]):
            for m, c in enumerate(row):
                if c == "#":
                    d.point((x0 + m, 5 + j), fill=gold_)

    for ch, x0 in (("V", 3), ("U", 9), ("M", 21), ("O", 27), ("N", 33)):
        put(ch, x0)
    for x, y in ((9, 3), (10, 2), (11, 3), (12, 3), (13, 2), (28, 3), (29, 2), (30, 3)):  # dau nga va dau mu
        d.point((x, y), fill=gold_)
    return sweep(img, (t * 1.0) % 1, 3, 90)


sign.animated = True
GZ = 6.6
g = p.bone("cong", (0, 0, GZ), "root")
for s in (1, -1):
    block(g, (s * 9.4, 0.9, GZ), (2.8, 1.8, 2.8), "#8c94ac", stone)
    block(g, (s * 9.4, 11.4, GZ), (1.5, 19.2, 1.5), RED, pillar, mat="gloss")
    block(g, (s * 9.4, 24.9, GZ), (2.6, 0.9, 2.2), "#1c8c74", tile)
    block(g, (s * 11.6, 23.9, GZ), (1.6, 0.9, 2.6), GOLD, gold, mat="gold")
    block(g, (s * 12.6, 24.8, GZ), (0.9, 1.1, 2.2), GOLD, gold, mat="gold")
block(g, (0, 19.6, GZ), (18.0, 1.2, 1.0), RED, beam, mat="gloss")
block(g, (0, 22.6, GZ), (21.4, 1.0, 1.2), RED, beam, mat="gloss")
block(g, (0, 23.6, GZ), (23.0, 1.0, 3.0), "#1c8c74", tile)
block(g, (0, 24.6, GZ), (15.0, 1.1, 2.0), "#1c8c74", tile)
block(g, (0, 25.5, GZ), (15.6, 0.5, 0.9), GOLD, gold, mat="gold")
p.plane(g, (0, 26.6, GZ), (2.2, 2.2), pearl, glow=True)
p.box(g, (0, 21.1, GZ), (6.8, 2.6, 1.3), "#2c141c", art={"north": sign, "south": sign}, glow=True)


def lantern(t):
    img = Image.new("RGBA", (10, 18))
    d = ImageDraw.Draw(img)
    sw = round(S(TAU * t * 2))
    d.line([(5, 0), (5, 3)], fill=(176, 112, 16, 255))
    d.ellipse([1 + sw, 3, 8 + sw, 12], fill=(232, 56, 48, 255), outline=(144, 16, 28, 255))
    d.line([(3 + sw, 3), (6 + sw, 3)], fill=(255, 204, 56, 255))
    d.line([(3 + sw, 12), (6 + sw, 12)], fill=(255, 204, 56, 255))
    d.ellipse([3 + sw, 5, 6 + sw, 10], fill=(255, 190, 80, 255))
    d.line([(5 + sw, 13), (5 + sw, 17)], fill=(255, 204, 56, 255))
    return img


lantern.animated = True
for s in (1, -1):
    p.plane(g, (s * 7.4, 17.1, GZ - 0.2), (2.4, 4.3), lantern, glow=True)

# ---------------- song nuoc ----------------
p.bone("circle", (0, 0.3, 1), "root")
p.plane("circle", (0, 0.3, 1.5), (28, 28), mandala(64, "#38c8f0", "#c8f8ff", 12, (60, 190, 240, 70)), facing="y", glow=True)


def water(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#38b0e8")
    d.line([(0, 0), (W, 0)], fill="#c8f4ff")
    k = int(t * 8)
    for y in range(max(2, H // 2), H, 3):
        for x in range((k + y) % 8 - 8, W, 8):
            d.line([(x, y), (x + 3, y)], fill="#88dcff")
    d.line([(0, H - 1), (W, H - 1)], fill="#1878c0")


water.animated = True


def water_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#48bcec")
    k = int(t * 8)
    for y in range(1, H, 3):
        for x in range((k + y * 3) % 9 - 9, W, 9):
            d.arc([x, y - 1, x + 5, y + 2], 200, 340, fill="#d4f8ff")


water_top.animated = True
for i, (x, z, w) in enumerate(((-5.8, -3.0, 4.6), (5.8, -2.4, 4.4), (-4.6, 3.6, 5.0), (4.8, 4.2, 4.8), (0, 0.6, 5.6))):
    c = p.bone(f"float_song{i}", (x, 1.0, z), "root")
    block(c, (x, 0.9, z), (w, 1.0, 2.6), "#38b0e8", water, up=water_top, glow=True)
    block(c, (x - 0.7, 1.7, z), (w * 0.5, 0.7, 1.7), "#38b0e8", water, up=water_top, glow=True)
    block(c, (x - 1.2, 2.3, z), (w * 0.22, 0.6, 1.0), "#c8f4ff", water, glow=True)


def splash(t):
    img = Image.new("RGBA", (30, 22))
    d = ImageDraw.Draw(img)
    for i in range(16):
        u = (t * 3 + i / 16) % 1
        dx = ((i * 7) % 15 - 7) * 1.9
        x = 15 + dx * u
        y = 21 - (30 + (i % 3) * 7) * u + 30 * u * u
        d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(200, 244, 255, 255) if i % 2 else (104, 200, 255, 255))
    return img


splash.animated = True
for i, (x, z) in enumerate(((-6.5, -3.4), (6.5, -2.8))):
    f = p.bone(f"float_toe{i}", (x, 4, z), "root")
    p.plane(f, (x, 4.4, z), (6, 4.4), splash, glow=True)


def bubbles(t):
    img = Image.new("RGBA", (16, 26))
    d = ImageDraw.Draw(img)
    for i in range(4):
        u = (t * 2 + i / 4) % 1
        x = 8 + 4 * S(TAU * (u + i * 0.3))
        y = 23 - u * 20
        r = 1.2 + 1.6 * u
        d.ellipse([x - r, y - r, x + r, y + r], outline=(236, 252, 255, 255))
        d.point((x - r / 2, y - r / 2), fill=(255, 255, 255, 255))
    return img


bubbles.animated = True
p.bone("float_bot", (-4.6, 11, -8), "body")
p.plane("float_bot", (-5.2, 13.4, -7.6), (3.2, 5.2), bubbles, glow=True)


def dragon(flip):
    """Rong vang cuon bay len doc hai ben cong."""
    def art(t):
        img = Image.new("RGBA", (38, 72))
        d = ImageDraw.Draw(img)
        pts = [(17 + 9 * S(TAU * (i / 43 * 1.5 + t)) * (1 - 0.5 * i / 43), 68 - 52 * i / 43) for i in range(44)]
        for i, (x, y) in enumerate(pts):
            r = 1.4 + 3.8 * (i / 43)
            d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=(190, 96, 12, 255))
        for i, (x, y) in enumerate(pts):
            r = 1.4 + 3.8 * (i / 43)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 208, 64, 255))
            if i % 4 == 0 and i > 3:
                d.polygon([(x - r, y - 2), (x - r - 5, y), (x - r, y + 2)], fill=(240, 72, 32, 255))
                d.arc([x - r, y - r, x + r, y + r], 30, 150, fill=(220, 130, 16, 255))
            if i % 2 == 0:
                d.point((x + 1, y), fill=(255, 250, 190, 255))
        hx, hy = pts[-1]
        d.ellipse([hx - 7, hy - 7, hx + 7, hy + 6], fill=(255, 220, 76, 255), outline=(176, 92, 8, 255))
        d.polygon([(hx + 4, hy - 3), (hx + 14, hy - 1), (hx + 13, hy + 2), (hx + 4, hy + 1)], fill=(255, 220, 76, 255), outline=(176, 92, 8, 255))
        d.polygon([(hx + 3, hy + 3), (hx + 12, hy + 6), (hx + 3, hy + 7)], fill=(255, 176, 40, 255), outline=(176, 92, 8, 255))
        for dx in (-4, 1):
            d.line([(hx + dx, hy - 6), (hx + dx - 2, hy - 12), (hx + dx - 6, hy - 14)], fill=(255, 250, 190, 255), width=2)
            d.line([(hx + dx - 2, hy - 12), (hx + dx, hy - 15)], fill=(255, 250, 190, 255))
        d.rectangle([hx + 1, hy - 4, hx + 3, hy - 2], fill=(255, 255, 255, 255))
        d.rectangle([hx + 2, hy - 3, hx + 3, hy - 2], fill=(200, 24, 24, 255))
        d.line([(hx + 12, hy), (hx + 15, hy + 7), (hx + 12, hy + 12)], fill=(255, 250, 190, 255))
        d.ellipse([hx - 11, hy - 3, hx - 5, hy + 5], fill=(240, 72, 32, 255))
        return img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img

    art.animated = True
    return art


for i, side_ in enumerate((1, -1)):
    f = p.bone(f"float_rong{i}", (side_ * 13.6, 14.5, 5.4), "root")
    p.plane(f, (side_ * 13.6, 14.5, 5.4), (10.6, 20), dragon(side_ < 0), glow=True)


def heart(t):
    img = Image.new("RGBA", (16, 14))
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 120, 255))
    return img


heart.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (24, 70, 130, 255)), (0, (220, 248, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True
p.bone("spin", (0, 12, 0), "root")
for i in range(3):
    a = TAU * i / 3 + 1.6
    c = (12.6 * math.cos(a), (5.0, 19.5, 6.0)[i], 12.6 * S(a))
    f = p.bone(f"float_ngoc{i}", c, "spin")
    p.plane(f, c, (2.2, 2.2), pearl, glow=True)
for i, (x, y, z) in enumerate(((-12, 27, 2), (12, 20, -5), (6, 29, -2), (-10, 6, -8))):
    f = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (2.1, 2.1), twinkle("#fff0a0" if i % 2 else "#b0f4ff"), glow=True)
p.bone("float_tim", (-8, 19, -6), "root")
p.plane("float_tim", (-8, 19, -6), (4.8, 4.2), heart, glow=True)
p.bone("float_zz", (-7.5, 17, -7), "root")
p.plane("float_zz", (-7.5, 17, -7), (5, 5), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


BONES = ("root", "body", "head", "seg2", "seg3", "tail", "wing_l", "wing_r", "anten_l", "anten_r", "cong", "circle")


def swim(anim, rate):
    for name, lag, amp in (("seg2", 0.0, 0.8), ("seg3", 1.2, 0.8), ("tail", 2.4, 1.0)):
        p.animate(anim, name, "rotation", lambda k, lag=lag, amp=amp: (0, 22.5 * round(S(TAU * rate * k - lag) * amp), 0))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
    for b in BONES[2:] + ("float_bot", "float_o"):
        p.animate(anim, b, "position", still)
    swim(anim, 2)
    p.animate(anim, "body", "scale", lambda k: (1.14, 1.14, 1.14))
    p.animate(anim, "body", "position", lambda k: (0, 0.9 * S(TAU * 2 * k), 0))
    for name in ("float_o", "float_tim", "float_zz", "float_rong0", "float_rong1", "float_bot", "float_toe0", "float_toe1"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"wing_{n}", "rotation", lambda k, s=s: (0, s * 22.5 * round(S(TAU * 2 * k)), s * 22.5 * max(0, round(S(TAU * 2 * k + 1.5)))))
        p.animate(anim, f"anten_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * round(S(TAU * 2 * k + 0.8) * 0.8)))
    p.animate(anim, "spin", "rotation", lambda k, t=2 if anim in ("fly", "happy") else 1: (0, 360 * t * k, 0))
    for i in range(5):
        p.animate(anim, f"float_song{i}", "position", lambda k, i=i: (0.7 * S(TAU * (2 * k + i / 5)), 0.6 * S(TAU * (2 * k + i / 5) + 1.5), 0))
    for i in range(3):
        p.animate(anim, f"float_ngoc{i}", "position", lambda k, i=i: (0, 1.2 * S(TAU * (2 * k + i / 3)), 0))

# cho: tha bong bong, quay dau, quay duoi toe nuoc
blow = lambda k: 0.3 < k < 0.62
p.animate("idle", "float_o", "scale", lambda k: SHOW if blow(k) and int(k * 20) % 2 == 0 else HIDE)
p.animate("idle", "float_bot", "scale", pop(0.3, 0.68))
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 if 0.08 < k < 0.22 else (-22.5 if 0.72 < k < 0.84 else 0), 0))
p.animate("idle", "float_toe0", "scale", pop(0.66, 0.92))
p.animate("idle", "float_toe1", "scale", pop(0.7, 0.96))
# boi nhanh: uon manh, chui minh len xuong, nuoc toe
swim("fly", 3)
p.animate("fly", "body", "rotation", lambda k: (22.5 * round(S(TAU * 2 * k + 1.2) * 0.8), 22.5 * round(S(TAU * 3 * k + 1.0) * 0.6), 0))
p.animate("fly", "float_toe0", "scale", lambda k: SHOW)
p.animate("fly", "float_toe1", "scale", lambda k: SHOW)
# vui: nhay vot vuot cong, ngua dau, hien bong rong
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.78)))
p.animate("happy", "body", "position", lambda k: (0, 6.0 * air(k), 0))
p.animate("happy", "body", "rotation", lambda k: (-45 if 0.12 < k < 0.36 else (-22.5 if 0.36 <= k < 0.48 else (22.5 if 0.62 <= k < 0.72 else (45 if 0.72 <= k < 0.84 else 0))), 0, 0))
swim("happy", 4)
for i in range(2):
    p.animate("happy", f"float_rong{i}", "scale", pop(0.18, 0.96))
    p.animate("happy", f"float_rong{i}", "position", lambda k: (0, -6.0 + 9.0 * min(1.0, max(0.0, (k - 0.18) / 0.4)), 0))
p.animate("happy", "float_o", "scale", lambda k: SHOW if 0.15 < k < 0.85 else HIDE)
p.animate("happy", "float_toe0", "scale", lambda k: (1.6, 1.6, 1.6) if k < 0.3 or k > 0.75 else HIDE)
p.animate("happy", "float_toe1", "scale", lambda k: (1.6, 1.6, 1.6) if k < 0.3 or k > 0.75 else HIDE)
p.animate("happy", "float_tim", "scale", pop(0.35, 0.95))
for i in range(4):
    p.animate("happy", f"float_sao{i}", "scale", lambda k: (1.8, 1.8, 1.8))
# chao: vay vay nguc, nghieng minh
hi = lambda k: 0.1 < k < 0.9
p.animate("greet", "wing_l", "rotation", lambda k: (0, 0, (45, 90)[int(k * 10) % 2]) if hi(k) else (0, 0, 0))
p.animate("greet", "body", "rotation", lambda k: (0, 22.5 if 0.2 < k < 0.8 else 0, 22.5 if 0.3 < k < 0.7 else 0))
p.animate("greet", "float_o", "scale", lambda k: SHOW if hi(k) else HIDE)
p.animate("greet", "float_bot", "scale", pop(0.15, 0.9))
p.animate("greet", "float_tim", "scale", pop(0.2, 0.9))
# ngu: chim xuong mat nuoc, uon cham, nham mat
p.animate("sleep", "body", "position", lambda k: (0, -4.0 + 0.4 * S(TAU * k), 0))
swim("sleep", 1)
for n, s in (("l", 1), ("r", -1)):
    p.animate("sleep", f"wing_{n}", "rotation", lambda k, s=s: (0, 0, -s * 22.5))
    p.animate("sleep", f"anten_{n}", "rotation", lambda k, s=s: (0, 0, -s * 22.5))
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "spin", "rotation", lambda k: (0, 45 * S(TAU * k), 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "rise", "ascend"
p.save()

"""Ca Noc Phong (thuong): ca noc vang cam tron vo, bung kem, gai nho, vay mong, doi sao bien, boi tren dai cat
co san ho va rong. Cho: hit hoi phong to roi xi ra bong bong. Vui: phong xoay vong. Ngu: nam tren cat thoi bong mui."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(50, "ca_noc", "Ca Noc Phong", "[thuong] con vat",
        "Ca noc vang tron vo doi sao bien: hit hoi phong to xu gai, nha bong bong, vay vay, ngu thoi bong mui tren cat")

TOP, TOP_D, TOP_L = "#ffb03c", "#d4701c", "#ffd878"
BELLY, BELLY_D = "#fff4dc", "#f0d4a4"
SPOT = "#a8541c"
FIN, FIN_L, FIN_E = (255, 150, 60, 235), (255, 214, 130, 245), (150, 70, 20, 255)
INK = "#3c1c10"
CY = 12.0


def shore(x):
    """Duong ranh bung / lung (toa do y the gioi) theo cot pixel."""
    return 11.2 + 0.55 * S(x * 0.33)


def hide(cy, h, spots=True, extra=None):
    """Da ca: tinh mau theo do cao that de cac khoi ghep lai lien mach."""
    def fn(d, t, W, H):
        rnd = random.Random(W * 31 + H)
        for x in range(W):
            edge = (cy + h / 2 - shore(x)) * 4
            d.line([(x, 0), (x, H)], fill=TOP)
            if edge < H:
                d.line([(x, max(0, edge)), (x, H)], fill=BELLY)
                if edge >= 0:
                    d.point((x, edge), fill=TOP_L)
        edge = (cy + h / 2 - 11.2) * 4
        if spots:
            for _ in range(int(W * max(0, min(H, edge - 4)) // 52)):
                x, y = rnd.randrange(W), rnd.randrange(max(1, int(min(H, edge - 4))))
                r = rnd.choice((1, 1, 1.6))
                d.ellipse([x - r, y - r, x + r, y + r], fill=SPOT)
        for _ in range(W * H // 70):                                                      # nhan bung
            x, y = rnd.randrange(W), rnd.randrange(H)
            if y > edge + 4:
                d.point((x, y), fill=BELLY_D)
        if extra:
            extra(d, t, W, H)
    return fn


def top_skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=TOP)
    rnd = random.Random(W * 7 + H * 3)
    for _ in range(W * H // 34):
        x, y = rnd.randrange(W), rnd.randrange(H)
        r = rnd.choice((1, 1.6, 2.2))
        d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=TOP_L)
        d.ellipse([x - r, y - r, x + r, y + r], fill=SPOT)


def belly_skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BELLY)
    rnd = random.Random(W + H)
    for _ in range(W * H // 30):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill=BELLY_D)


def cheeks(d, t, W, H):
    cx = W // 2
    for s in (1, -1):
        d.ellipse([cx + s * 13 - 3, H - 12, cx + s * 13 + 3, H - 9], fill="#ff8c84")
        d.line([(cx + s * 5, 2), (cx + s * 9, 1), (cx + s * 13, 3)], fill=TOP_D)


def thorn(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BELLY)
    d.rectangle([1, 1, W - 2, H - 2], fill="#ffd890")
    d.point((1, 1), fill="#ffffff")


def tip(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#b85c14")
    d.point((1, 1), fill="#ffd890")


def lips(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ff8c74")
    d.line([(0, 0), (W, 0)], fill="#ffb4a0")
    d.line([(0, H - 1), (W, H - 1)], fill="#c8544c")


def pout(t):
    img = Image.new("RGBA", (10, 8))
    d = ImageDraw.Draw(img)
    d.ellipse([2, 1, 7, 6], fill=(120, 44, 40, 255), outline=(200, 84, 76, 255))
    d.point((4, 5), fill=(255, 130, 130, 255))
    d.point((5, 5), fill=(255, 130, 130, 255))
    return img


def line_mouth(t):
    img = Image.new("RGBA", (10, 8))
    d = ImageDraw.Draw(img)
    d.line([(2, 3), (4, 4), (5, 4), (7, 3)], fill=(130, 56, 40, 255), width=1)
    return img


def fin(flip):
    """Vay nguc xoe, gon nhe."""
    def art(t):
        img = Image.new("RGBA", (22, 22))
        d = ImageDraw.Draw(img)
        w = lambda i: 1.4 * S(TAU * (t * 3 + i / 5))
        tips = [(18, 1), (21, 6), (21, 12), (18, 18), (11, 21)]
        pts = [(1, 8)] + [(x + w(i) * 0.6, y + w(i)) for i, (x, y) in enumerate(tips)] + [(1, 14)]
        d.polygon(pts, fill=FIN, outline=FIN_E)
        for i, (x, y) in enumerate(tips):
            d.line([(2, 11), (x + w(i) * 0.6 - 1, y + w(i))], fill=FIN_L, width=1)
        d.line([(1, 8), (1, 14)], fill=FIN_E, width=2)
        return img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
    art.animated = True
    return art


def tail_art(t):
    img = Image.new("RGBA", (26, 28))
    d = ImageDraw.Draw(img)
    w = 1.6 * S(TAU * t * 3)
    d.polygon([(1, 11), (12, 3 + w), (22, 0 + w), (20, 8), (25, 14 + w), (20, 20), (22, 27 + w), (12, 24 + w), (1, 17)], fill=FIN, outline=FIN_E)
    for x, y in ((21, 2), (20, 8), (23, 14), (20, 20), (21, 25)):
        d.line([(2, 14), (x - 1, y + w)], fill=FIN_L, width=1)
    return img


tail_art.animated = True


def dorsal(t):
    img = Image.new("RGBA", (20, 12))
    d = ImageDraw.Draw(img)
    w = 1.2 * S(TAU * t * 3)
    d.polygon([(0, 11), (5, 3), (11 + w, 0), (17 + w, 2), (15, 6), (19, 11)], fill=FIN, outline=FIN_E)
    for x in (7, 11, 15):
        d.line([(9, 11), (x + w, 2)], fill=FIN_L)
    return img


dorsal.animated = True


def star(t):
    img = Image.new("RGBA", (20, 20))
    d = ImageDraw.Draw(img)
    pts = []
    for i in range(10):
        a = TAU * i / 10 - math.pi / 2
        r = 9.5 if i % 2 == 0 else 4.2
        pts.append((9.5 + r * math.cos(a), 10 + r * S(a)))
    d.polygon(pts, fill=(255, 104, 120, 255), outline=(150, 36, 60, 255))
    for i in range(5):
        a = TAU * i / 5 - math.pi / 2
        for r in (3, 5.5):
            d.point((9.5 + r * math.cos(a), 10 + r * S(a)), fill=(255, 210, 200, 255))
    d.point((8, 9), fill=(60, 20, 30, 255))
    d.point((11, 9), fill=(60, 20, 30, 255))
    d.line([(9, 11), (10, 11)], fill=(60, 20, 30, 255))
    return img


# ---------------- day bien ----------------
def sand(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f4d898")
    rnd = random.Random(W * 5 + H * 11)
    for _ in range(W * H // 6):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill="#d4ac68" if rnd.random() < 0.55 else "#fff0c4")
    for y in range(4, H, 9):
        d.line([(x, y + round(1.5 * S(x * 0.35 + y))) for x in range(0, W, 2)], fill="#e4c080")


def rock(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#7c8ca8")
    d.line([(0, 0), (W, 0)], fill="#b4c4dc")
    d.line([(0, H - 1), (W, H - 1)], fill="#4c5870")
    rnd = random.Random(W + H * 3)
    for _ in range(W * H // 9):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill="#5c6c88" if rnd.random() < 0.6 else "#98a8c4")


def coral(base, dark, light):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        d.line([(0, 0), (W, 0)], fill=light)
        d.line([(W - 1, 0), (W - 1, H)], fill=dark)
        for i in range(W * H // 7):
            d.point(((i * 7 + 2) % W, (i * 5 + 1) % H), fill=light if i % 2 else dark)
    return fn


def weed(phase):
    def art(t):
        img = Image.new("RGBA", (16, 36))
        d = ImageDraw.Draw(img)
        for base, hgt, col, hi in ((5, 34, (44, 148, 96, 255), (120, 212, 130, 255)), (11, 24, (60, 168, 110, 255), (150, 228, 150, 255))):
            pts = []
            for k in range(13):
                u = k / 12
                pts.append((base + 3.2 * S(TAU * (t * 2 + u * 1.2 + phase + base / 7)) * u, 35 - hgt * u))
            d.line(pts, fill=col, width=3)
            d.line(pts, fill=hi, width=1)
        return img
    art.animated = True
    return art


def shell_art(t):
    img = Image.new("RGBA", (16, 14))
    d = ImageDraw.Draw(img)
    d.pieslice([0, 0, 15, 24], 180, 360, fill=(255, 196, 214, 255), outline=(180, 90, 130, 255))
    for x in (2, 5, 8, 11, 13):
        d.line([(8, 12), (x, 3)], fill=(236, 140, 176, 255))
    d.rectangle([5, 11, 10, 13], fill=(255, 224, 234, 255), outline=(180, 90, 130, 255))
    return img


def bubbles(seed):
    def art(t):
        img = Image.new("RGBA", (24, 56))
        d = ImageDraw.Draw(img)
        for i in range(6):
            u = (t * 2 + i * 0.29 + seed) % 1
            x = (i * 9 + seed * 13) % 17 + 4 + 2 * S(TAU * (u * 2 + i * 0.2))
            y = 52 - 48 * u
            r = 1.4 + (i % 3) * 0.9
            d.ellipse([x - r, y - r, x + r, y + r], fill=(196, 240, 255, 110), outline=(236, 252, 255, 255))
            d.point((x - r / 2, y - r / 2), fill=(255, 255, 255, 255))
        return img
    art.animated = True
    return art


def big_bubble(t):
    img = Image.new("RGBA", (20, 20))
    d = ImageDraw.Draw(img)
    d.ellipse([1, 1, 18, 18], fill=(196, 240, 255, 110), outline=(240, 253, 255, 255))
    d.arc([4, 4, 15, 15], 180, 260, fill=(255, 255, 255, 255), width=2)
    d.point((13, 13), fill=(255, 255, 255, 255))
    return img


def water(t):
    """Gon nuoc loang tren cat."""
    img = Image.new("RGBA", (48, 48))
    d = ImageDraw.Draw(img)
    for i in range(9):
        a = TAU * i / 9 + t * TAU / 9
        x, y = 24 + (10 + (i % 3) * 5) * math.cos(a), 24 + (10 + (i % 3) * 5) * S(a)
        r = 2.5 + 1.5 * S(TAU * (t * 2 + i / 9))
        d.arc([x - r - 2, y - r, x + r + 2, y + r], 200, 340, fill=(214, 250, 255, 220))
    return img


water.animated = True


def heart(t):
    img = Image.new("RGBA", (16, 14))
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if ch == "o" else (255, 90, 130, 255))
    return img


heart.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (30, 70, 120, 255)), (0, (232, 252, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def block(bone, c, sz, color, north=None, south=None, side=None, up=None, down=None, mat="soft", glow=False):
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
    p.box(bone, c, sz, color, art=art or None, mat=mat, glow=glow)


def around(bone, c, sz, color, fn, mat="soft"):
    block(bone, c, sz, color, north=fn, south=fn, side=fn, up=fn, down=fn, mat=mat)


def body_box(sz, face=None):
    w, h, dp = sz
    fn = hide(CY, h)
    front = hide(CY, h, spots=False, extra=face) if face else fn
    block("body", (0, CY, 0), sz, TOP, north=front, south=fn, side=fn, up=top_skin, down=belly_skin, mat="skin")


# ---------------- day bien ----------------
p.bone("cat", (0, 0.6, 0), "root")
for c, sz in (((0, 0.8, 0), (17, 1.4, 10)), ((0, 0.78, 0), (10, 1.4, 17)), ((0, 0.76, 0), (14, 1.4, 14)), ((0.5, 1.7, 0.6), (9, 0.6, 9))):
    block("cat", c, sz, "#f4d898", north=sand, south=sand, side=sand, up=sand, down=sand)
p.plane("cat", (0, 2.06, 0), (13, 13), water, facing="y", glow=True)
for x, y, z, w, h, dp in ((-6.6, 2.3, 3.4, 3, 1.8, 2.6), (-5.0, 1.9, 4.8, 2, 1.2, 2), (6.8, 2.0, -3.6, 2.2, 1.4, 2)):
    around("cat", (x, y, z), (w, h, dp), "#7c8ca8", rock)
PINK = coral("#ff6c84", "#c8385c", "#ffb0bc")
PURPLE = coral("#a874e8", "#7048b0", "#d4b0ff")
for x, y, z, w, h, k in ((6.2, 3.8, 3.6, 1.4, 4.4, PINK), (7.5, 4.0, 3.6, 1.6, 1, PINK), (8.0, 5.0, 3.6, 0.9, 2, PINK), (4.9, 4.6, 3.6, 1.5, 0.9, PINK),
                         (4.4, 5.6, 3.6, 0.9, 1.6, PINK), (6.2, 6.6, 3.6, 0.9, 1.6, PINK), (-6.8, 4.4, 3.2, 1, 2.8, PURPLE), (-5.6, 3.6, 3.0, 0.9, 1.6, PURPLE),
                         (-7.8, 3.8, 3.0, 0.8, 1.4, PURPLE)):
    around("cat", (x, y, z), (w, h, w), "#ff6c84", k)
p.plane("cat", (-4.6, 6.4, 6.4), (5, 11), weed(0.0))
p.plane("cat", (-4.6, 6.4, 6.4), (5, 11), weed(0.0), facing="x")
p.plane("cat", (3.4, 5.4, 7.0), (4, 9), weed(0.45))
p.plane("cat", (7.8, 4.6, 0.6), (3.4, 7), weed(0.7), facing="x")
p.plane("cat", (-4.6, 3.0, -6.2), (3.4, 3), shell_art)
p.plane("cat", (5.2, 2.14, -5.2), (3.8, 3.8), star, facing="y")

# ---------------- than ca ----------------
p.groups["body"]["origin"] = [0, CY, 0]
body_box((12, 5.6, 6.4))
body_box((11.2, 7.6, 8))
body_box((10, 9.2, 8.8))
body_box((8, 10.6, 8))
body_box((6, 11.6, 6))
body_box((8.6, 8.2, 10.4), face=cheeks)
body_box((10, 6.4, 9.8))
# moi chum
p.box("body", (0, 10.35, -5.4), (1.8, 0.45, 0.5), "#ff8c74", art={"north": draw(10, 3, lips)}, mat="gloss")
p.box("body", (0, 9.45, -5.4), (1.2, 0.4, 0.5), "#ff8c74", art={"north": draw(9, 3, lips)}, mat="gloss")
p.bone("mieng", (0, 9.9, -5.33), "body")
p.plane("mieng", (0, 9.9, -5.36), (2, 1.6), line_mouth)
p.bone("float_mieng", (0, 9.9, -5.35), "body")
p.plane("float_mieng", (0, 9.9, -5.4), (2, 1.6), pout)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.4, 13.1, -5.32), "body")
    p.plane(f"eye_{n}", (s * 2.4, 13.05, -5.36), (2.9, 3.2), eye("#2c6cc8", "#8cd8ff", INK), glow=True)
    p.bone(f"lid_{n}", (s * 2.4, 13.1, -5.38), "body")
    p.plane(f"lid_{n}", (s * 2.4, 13.05, -5.41), (2.95, 3.25), lid(INK))

# gai: cung mot xuong de xu ra khi phong
g = p.bone("gai", (0, CY, 0), "body")
SPIKES = []
AX = {"x": ((1.9, 0.7, 0.7), (45, 0, 0)), "y": ((0.7, 1.9, 0.7), (0, 45, 0)), "z": ((0.7, 0.7, 1.9), (0, 0, 45))}
for s in (1, -1):
    for y, z in ((13.6, -1.6), (13.6, 1.8), (11.7, 0), (10.0, -1.8), (10.0, 2.0)):
        SPIKES.append(((s * (6.1 if 10 < y < 14 else 5.8), y, z), "x"))
for x, z in ((-1.8, -1.8), (1.8, -1.8), (-1.8, 2.0), (1.8, 2.0)):
    SPIKES.append(((x, 18.0, z), "y"))
    SPIKES.append(((x, 6.0, z), "y"))
for x, y in ((-2.6, 14.6), (2.6, 14.6), (-2.8, 10.0), (2.8, 10.0), (0, 12.4)):
    SPIKES.append(((x, y, 5.3), "z"))
for c, axis in SPIKES:
    size, rot = AX[axis]
    ends = {"x": ("east", "west"), "y": ("up", "down"), "z": ("north", "south")}[axis]
    p.box(g, c, size, BELLY, rot=rot, art={f: draw(4, 4, tip if f in ends else thorn) for f in ("north", "south", "east", "west", "up", "down")}, mat="soft")

# vay
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 5.4, 11.2, -0.6), "body")
    p.plane(a, (s * 7.9, 11.2, -0.8), (5.4, 5.6), fin(s < 0), glow=True)
tl = p.bone("tail", (0, CY, 5), "body")
block(tl, (0, CY, 5.9), (3.4, 3.4, 2), TOP, north=hide(CY, 3.4), south=hide(CY, 3.4), side=hide(CY, 3.4), up=top_skin, down=belly_skin)
for s_ in (1, -1):
    p.plane(tl, (s_ * 1.2, CY, 9.4), (6.2, 7.2), tail_art, facing="x", rot=(0, s_ * 22.5, 0), glow=True)
p.plane("body", (0, 18.0, 2.2), (5.6, 3.2), dorsal, facing="x", glow=True)
# mu sao bien
p.bone("sao_mu", (-2.6, 17.2, -2.2), "body")
p.plane("sao_mu", (-2.9, 18.3, -3.2), (4.2, 4.2), star, rot=(0, 0, 22.5))

# ---------------- ban nho, bong bong, hieu ung ----------------
p.bone("spin", (0, 13, 0), "root")
BB = (10.5, 16, 5)
p.bone("float_con", BB, "spin")
block("float_con", BB, (2.8, 2.5, 2.5), TOP, north=hide(16, 2.5, spots=False), south=hide(16, 2.5), side=hide(16, 2.5), up=top_skin, down=belly_skin)


def baby_face(t):
    img = Image.new("RGBA", (11, 10))
    d = ImageDraw.Draw(img)
    for x in (1, 7):
        d.rectangle([x, 2, x + 2, 5], fill=(40, 20, 44, 255))
        d.point((x, 2), fill=(255, 255, 255, 255))
    d.rectangle([4, 7, 6, 8], fill=(200, 84, 76, 255))
    return img


p.plane("float_con", (BB[0], BB[1], BB[2] - 1.29), (2.7, 2.45), baby_face)

p.plane("float_con", (BB[0] + 2.1, BB[1], BB[2]), (1.8, 2), fin(False), glow=True)
p.plane("float_con", (BB[0] - 2.1, BB[1], BB[2]), (1.8, 2), fin(True), glow=True)
p.plane("float_con", (BB[0], BB[1], BB[2] + 2.0), (1.8, 2.2), tail_art, facing="x", glow=True)
for i, (x, y, z) in enumerate(((-9.5, 10, -2.5), (9.5, 8, -1), (-7, 14, 6))):
    f = p.bone(f"float_bot{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (5, 11.6), bubbles(i * 0.31), glow=True)
p.bone("float_tho", (6, 11, -6), "root")
p.plane("float_tho", (6.6, 14, -6.4), (4.8, 11.5), bubbles(0.17), glow=True)
p.bone("float_mui", (2.2, 10.6, -5.6), "body")
p.plane("float_mui", (3.9, 10.2, -5.8), (3.6, 3.6), big_bubble, glow=True)
for i, (x, y, z) in enumerate(((-11, 21, 2), (11, 22, -2), (-9, 5, -8))):
    f = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (2.2, 2.2), twinkle("#c8f8ff" if i % 2 else "#fff0a4"), glow=True)
p.bone("float_tim", (-9, 21, -4), "root")
p.plane("float_tim", (-9, 21, -4), (4.8, 4.2), heart, glow=True)
p.bone("float_zz", (-8.5, 17, -5), "root")
p.plane("float_zz", (-8.5, 17, -5), (5, 5), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def puffed(k, a, b):
    """0..1: phong nhanh, giu, xi ra."""
    if not a < k < b:
        return 0.0
    u = min(1.0, (k - a) / 0.08, (b - k) / 0.14)
    return u * (1 + 0.1 * S(math.pi * min(1.0, (k - a) / 0.16)))


def swell(a, b, amt):
    return lambda k: (1 + amt * puffed(k, a, b),) * 3


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    fast = 4 if anim in ("fly", "happy") else 2
    for b in ("root", "body", "cat", "tail", "gai", "arm_l", "arm_r", "sao_mu", "mieng"):
        p.animate(anim, b, "rotation", still)
    for b in ("cat", "tail", "gai", "arm_l", "arm_r", "sao_mu", "mieng", "float_mieng", "float_mui"):
        p.animate(anim, b, "position", still)
    p.animate(anim, "body", "position", lambda k, n=fast: (0, 1.0 * S(TAU * (n / 2) * k), 0))
    p.animate(anim, "body", "scale", lambda k: (1 + 0.02 * S(TAU * 2 * k), 1 - 0.015 * S(TAU * 2 * k), 1))
    p.animate(anim, "gai", "scale", lambda k: (0.97, 0.97, 0.97))
    p.animate(anim, "mieng", "scale", lambda k: SHOW)
    for name in ("float_mieng", "float_tho", "float_mui", "float_tim", "float_zz"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "tail", "rotation", lambda k, n=fast: (0, 22.5 * round(S(TAU * n * k)), 0))
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"arm_{n}", "rotation", lambda k, s=s, f=fast: (0, s * 22.5 * round(S(TAU * f * 2 * k)), 0))
    p.animate(anim, "spin", "rotation", lambda k, t=2 if anim in ("fly", "happy") else 1: (0, 360 * t * k, 0))
    p.animate(anim, "float_con", "position", lambda k: (0, 1.3 * S(TAU * 3 * k), 0))
# cho: hit hoi phong to, gai xu, roi xi bong bong
p.animate("idle", "body", "scale", swell(0.3, 0.72, 0.3))
p.animate("idle", "gai", "scale", lambda k: (0.97 + 0.09 * puffed(k, 0.3, 0.72),) * 3)
p.animate("idle", "float_tho", "scale", pop(0.6, 0.96))
p.animate("idle", "float_mieng", "scale", lambda k: SHOW if 0.28 < k < 0.82 else HIDE)
p.animate("idle", "mieng", "scale", lambda k: HIDE if 0.28 < k < 0.82 else SHOW)
# di: boi lac minh, nghieng ve truoc
p.animate("fly", "body", "rotation", lambda k: (22.5, 22.5 * round(S(TAU * 2 * k)), 0))
p.animate("fly", "tail", "rotation", lambda k: (0, -45 * round(S(TAU * 2 * k)), 0))
p.animate("fly", "cat", "position", lambda k: (0, 0.6 * S(TAU * 2 * k), 0))
# vui: phong to xoay tron, nay cao
turn = lambda k: min(1.0, max(0.0, (k - 0.15) / 0.65))
p.animate("happy", "body", "position", lambda k: (0, 3.5 * S(math.pi * turn(k)) + 0.5 * abs(S(TAU * 4 * k)), 0))
p.animate("happy", "body", "rotation", lambda k: (0, 360 * turn(k), 0))
p.animate("happy", "body", "scale", swell(0.1, 0.9, 0.25))
p.animate("happy", "gai", "scale", lambda k: (0.97 + 0.09 * puffed(k, 0.1, 0.9),) * 3)
p.animate("happy", "float_mieng", "scale", lambda k: SHOW)
p.animate("happy", "mieng", "scale", lambda k: HIDE)
p.animate("happy", "float_tim", "scale", pop(0.3, 0.95))
# chao: vay vay mot ben, nghieng minh, tha tim
hi = lambda k: 0.1 < k < 0.9
p.animate("greet", "body", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.8 else 0))
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, (45, 67.5)[int(k * 12) % 2]) if hi(k) else (0, 0, 0))
p.animate("greet", "arm_l", "scale", lambda k: (1.35, 1.35, 1) if hi(k) else SHOW)
p.animate("greet", "float_mieng", "scale", lambda k: SHOW if hi(k) else HIDE)
p.animate("greet", "mieng", "scale", lambda k: HIDE if hi(k) else SHOW)
p.animate("greet", "float_tho", "scale", pop(0.2, 0.85))
p.animate("greet", "float_tim", "scale", pop(0.15, 0.9))
# ngu: nam xuong cat, det nhe, thoi bong mui
for n, s in (("l", 1), ("r", -1)):
    p.animate("sleep", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, -s * 22.5))
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "body", "position", lambda k: (0, -3.4 + 0.2 * S(TAU * k), 0))
p.animate("sleep", "body", "scale", lambda k: (1.05 + 0.03 * S(TAU * k), 0.9 + 0.035 * S(TAU * k), 1.03))
p.animate("sleep", "tail", "rotation", lambda k: (0, 22.5 if k > 0.5 else 0, 0))
p.animate("sleep", "float_mui", "scale", lambda k: (0.35 + 0.75 * (0.5 - 0.5 * math.cos(TAU * 2 * k)),) * 3)
p.animate("sleep", "spin", "rotation", lambda k: (0, 45 * S(TAU * k), 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "pop", "rise"
p.save()

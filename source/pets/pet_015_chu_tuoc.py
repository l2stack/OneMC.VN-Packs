"""Chu Tuoc Xich Diem (huyen thoai): phuong hoang chibi, canh ba tang long, quat duoi nam long cong, canh ngo dong."""
import math
from PIL import Image, ImageDraw, ImageOps
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, mandala, twinkle, flame, feather, sweep, moving
from fx import rising

p = Pet(15, "chu_tuoc", "Chu Tuoc Xich Diem", "[huyen thoai] thu",
        "Phuong hoang lua: mao ba long, mo vang biet hot, canh ba tang long quet sang, quat duoi nam long cong, dau canh ngo dong, vong nhat")

RED, RED_D, CRIM, ORANGE, AMBER = "#d8342f", "#8e1c2e", "#b0242c", "#ff7a26", "#ffb233"
GOLD, GOLD_D, GOLD_L, CREAM, CREAM_D = "#ffcf42", "#a96f12", "#fff2ae", "#ffedc8", "#f2c48a"
JADE, JADE_D, TEAL_L, INK = "#1fb8a6", "#0f6a70", "#9ff5e2", "#2a0f14"
WOOD, WOOD_D, LEAF, LEAF_D = "#7a4a30", "#4e2c1c", "#6fae4a", "#3c7232"


# ---------------- tranh ----------------
def scallops(d, W, H, base, edge, lite, step=8, rise=5, y0=0):
    """Long vu xep lop: hang vay tron chong len nhau."""
    d.rectangle([0, y0, W, H], fill=base)
    for row in range((H - y0) // rise + 2):
        for col in range(W // step + 2):
            x, y = col * step - (row % 2) * (step // 2), y0 + row * rise
            d.arc([x, y - rise, x + step, y + 2], 0, 180, fill=edge)
            d.point((x + step // 2, y), fill=lite)


def face(d, t, W, H):
    scallops(d, W, H, RED, CRIM, "#ee5a40")
    cx = W // 2
    d.polygon([(0, 17), (6, 15), (cx - 5, 19), (cx - 3, H), (0, H)], fill=CREAM)           # ma kem
    d.polygon([(W - 1, 17), (W - 7, 15), (cx + 4, 19), (cx + 2, H), (W - 1, H)], fill=CREAM)
    for x0, s in ((1, 1), (W - 2, -1)):                                                    # vet mi vang xech
        d.line([(x0, 4), (x0 + 3 * s, 7), (x0 + 11 * s, 8)], fill=GOLD, width=2)
        d.line([(x0, 8), (x0 + 3 * s, 10)], fill=AMBER)
    for x in (3, W - 8):
        d.ellipse([x, 20, x + 4, 22], fill="#ff9c86")
    d.polygon([(cx - 1, 0), (cx + 2, 5), (cx - 1, 10), (cx - 4, 5)], fill=GOLD, outline=GOLD_D)
    d.polygon([(cx - 1, 3), (cx, 5), (cx - 1, 7), (cx - 2, 5)], fill=TEAL_L)


def head_side(front_left):
    def fn(d, t, W, H):
        scallops(d, W, H, RED, CRIM, "#ee5a40")
        a, b = (0, 1) if front_left else (W - 1, -1)
        d.polygon([(a, H - 9), (a + b * 8, H - 6), (a + b * 12, H), (a, H)], fill=CREAM)
        d.line([(a, 7), (a + b * 6, 8), (a + b * 17, 5)], fill=GOLD, width=2)
        d.line([(a + b * 4, 11), (a + b * 14, 10)], fill=AMBER)
    return fn


def plumage(base, edge, lite):
    def fn(d, t, W, H):
        scallops(d, W, H, base, edge, lite)
    return fn


def breast(d, t, W, H):
    scallops(d, W, H, CREAM, CREAM_D, "#fff8e6", 9, 5)
    cx = W // 2
    d.polygon([(cx - 4, 0), (cx + 3, 0), (cx, 5), (cx - 1, 5)], fill=GOLD, outline=GOLD_D)
    d.ellipse([cx - 2, 5, cx + 1, 8], fill=JADE, outline=GOLD_D)
    d.point((cx - 1, 6), fill=TEAL_L)


def back(d, t, W, H):
    scallops(d, W, H, CRIM, RED_D, ORANGE)
    cx = W // 2
    for i, y in enumerate(range(2, H - 3, 5)):                                             # soc long vang doc song lung
        d.polygon([(cx, y - 2), (cx + 3 - i % 2, y + 2), (cx, y + 4), (cx - 3 + i % 2, y + 2)], fill=GOLD, outline=GOLD_D)


def wing(mirror):
    """Canh xoe: hang long bay do, hang long giua cam, long phu vang; goc o canh trai-duoi."""
    def art(t):
        img = Image.new("RGBA", (50, 46))
        d = ImageDraw.Draw(img)
        root = (4, 30)
        for ang, ln in zip((-24, -9, 6, 21, 36, 51, 66), (31, 39, 45, 47, 44, 37, 29)):
            feather(d, root, ang, ln, 3.9, CRIM, ORANGE, RED_D, AMBER)
        for ang, ln in zip((-16, 0, 16, 33, 50, 68), (24, 30, 34, 33, 28, 21)):
            feather(d, root, ang, ln, 3.5, ORANGE, AMBER, CRIM, GOLD_L)
        for ang, ln in zip((-6, 14, 36, 60), (16, 21, 21, 15)):
            feather(d, root, ang, ln, 3.2, GOLD, GOLD_L, "#d9801c", "#ffffff")
        for ang, ln in zip((6, 21, 36, 51), (45, 47, 44, 37)):                             # mat ngoc o dau long
            a = math.radians(ang)
            x, y = root[0] + ln * 0.84 * math.cos(a), root[1] - ln * 0.84 * S(a)
            d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=JADE)
            d.point((x, y - 1), fill=TEAL_L)
        d.ellipse([1, 27, 8, 34], fill=GOLD, outline=GOLD_D)
        d.ellipse([3, 29, 6, 32], fill=JADE)
        img = sweep(img, t, 4, 90)
        return ImageOps.mirror(img) if mirror else img
    return moving(art)


def plume(t):
    """Long duoi cong: than long thon, to tua hai ben, mat ngoc o dau."""
    W, H = 17, 46
    img = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    cx = W // 2
    for y in range(4, H - 1, 2):                                                           # to long
        s = (H - 1 - y) / H
        half = 2 + 5.4 * S(math.pi * min(1, s * 0.92 + 0.04))
        col = JADE_D if s < 0.55 else JADE
        for side in (-1, 1):
            d.line([(cx, y + 3), (cx + side * half, y - 1)], fill=col)
            d.point((cx + side * half, y - 1), fill=AMBER if y % 4 else TEAL_L)
    d.ellipse([1, 1, W - 2, 18], fill=AMBER, outline=GOLD_D)
    d.ellipse([3, 3, W - 4, 15], fill=JADE, outline=JADE_D)
    d.ellipse([5, 6, W - 6, 13], fill="#1c2f7a")
    glint = 0.5 + 0.5 * S(TAU * t)
    d.ellipse([6, 7, 8, 9], fill=(int(160 + 95 * glint), 245, 230, 255))
    d.line([(cx, 17), (cx, H - 1)], fill=GOLD, width=1)
    return img


plume.animated = True


def streamer(t):
    """Hai dai long duoi ru xuong, uon theo gio."""
    W, H = 12, 40
    img = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H - 6):
        x = W / 2 + 2.8 * S(TAU * (y / 24 - t))
        r = 1.8 - y / H
        d.ellipse([x - r, y - 1, x + r, y + 1], fill=ORANGE if y % 6 < 3 else AMBER)
        d.point((x, y), fill=GOLD_L)
    x = W / 2 + 2.8 * S(TAU * ((H - 7) / 24 - t))
    d.polygon([(x, H - 9), (x + 4, H - 4), (x, H - 1), (x - 4, H - 4)], fill=CRIM, outline=GOLD)
    d.ellipse([x - 1, H - 6, x + 1, H - 4], fill=JADE)
    return img


streamer.animated = True


def crest(t):
    """Long mao cong ve sau, dau co giot lua."""
    img = Image.new("RGBA", (15, 24))
    d = ImageDraw.Draw(img)
    sway = S(TAU * t)
    pts = [(7, 23), (6, 17), (7 + sway * 0.6, 11), (9 + sway * 1.4, 6)]
    d.line(pts, fill=CRIM, width=3)
    d.line(pts, fill=AMBER, width=1)
    x, y = pts[-1]
    d.polygon([(x - 3, y), (x + 1, y - 6), (x + 4, y - 1), (x + 1, y + 3)], fill=ORANGE, outline=RED_D)
    d.ellipse([x - 1, y - 2, x + 2, y + 1], fill=GOLD_L)
    return img


crest.animated = True


def leaf_art(d, t, W, H):
    d.polygon([(0, H // 2), (W * 0.4, 0), (W - 1, H // 2), (W * 0.4, H - 1)], fill=LEAF, outline=LEAF_D)
    d.line([(1, H // 2), (W - 3, H // 2)], fill="#b4e088")


def bark(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD)
    for i in range(14):
        x, y = (i * 11) % W, (i * 3 + 1) % max(1, H - 1)
        d.line([(x, y), (x + 4, y)], fill=WOOD_D)
    d.line([(0, 0), (W, 0)], fill="#a06a44")


blossom = pix([".p.p.", "ppypp", ".yyy.", "ppypp", ".p.p."], p="#e8c8ff", y=GOLD)
front_wing, back_wing = wing(False), wing(True)

# ---------------- than ----------------
p.box("body", (0, 11, 0.6), (6.2, 6, 6.2), RED, art={
    "north": draw(19, 18, plumage(RED, CRIM, "#ee5a40")), "east": draw(19, 18, plumage(RED, CRIM, ORANGE)),
    "west": draw(19, 18, plumage(RED, CRIM, ORANGE)), "south": draw(19, 18, back), "up": draw(19, 19, back)})
p.box("body", (0, 10.7, -2.75), (4.6, 5.2, 0.8), CREAM, art={"north": draw(18, 20, breast)})
p.box("body", (0, 7.7, 0.4), (4.8, 0.8, 5), CREAM, mat="feather")
for i, (y, w, col) in enumerate(((13.8, 6.8, GOLD), (13.2, 6, AMBER))):                    # vong co vang hai lop
    p.box("body", (0, y, -0.2 - i * 0.2), (w, 0.6, 6 - i), col, mat="gold")
p.box("body", (0, 13.3, -3.35), (1.3, 1.3, 0.4), JADE, mat="crystal", rot=(0, 0, 45), glow=True)
for s in (1, -1):                                                                          # giap vai vang
    p.box("body", (s * 3.3, 12.8, 0.8), (1.1, 1.5, 3.4), GOLD, mat="gold")
    p.box("body", (s * 3.75, 12.9, 0.8), (0.4, 0.8, 1.8), JADE, mat="crystal", glow=True)
    p.box("body", (s * 3.3, 14, 0.8), (0.8, 0.9, 2.2), GOLD_L, mat="gold", rot=(0, 0, -s * 22.5))
for i, z in enumerate((-0.2, 1.4, 3.0)):                                                   # gai lung long vang
    p.box("body", (0, 14.3 - i * 0.15, z), (0.6, 1.3 - i * 0.2, 1.1), GOLD_L, mat="feather", rot=(45, 0, 0))

# ---------------- dau ----------------
p.bone("head", (0, 14, -0.4), "body")
p.box("head", (0, 17.4, -1), (7.4, 6.4, 6), RED, art={"north": draw(30, 26, face), "east": draw(24, 26, head_side(False)),
                                                      "west": draw(24, 26, head_side(True)), "south": draw(30, 26, back), "up": draw(30, 24, back)})
p.box("head", (0, 15.95, -4.6), (2.2, 1.3, 1.6), GOLD, mat="gold")                         # mo tren khoam
p.box("head", (0, 15.6, -5.55), (1.4, 1, 0.8), AMBER, mat="gold")
p.box("head", (0, 15.05, -5.9), (0.7, 0.8, 0.5), GOLD_D, mat="gold")
p.bone("jaw", (0, 15.2, -4.1), "head")
p.box("jaw", (0, 14.8, -4.6), (1.7, 0.6, 1.4), AMBER, mat="gold")
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.05, 17.4, -4.03), "head")
    p.plane(f"eye_{n}", (s * 2.05, 17.4, -4.05), (2.7, 2.9), eye("#ff9a1e", "#fff27a", INK))
    p.bone(f"lid_{n}", (s * 2.05, 17.4, -4.07), "head")
    p.plane(f"lid_{n}", (s * 2.05, 17.4, -4.09), (2.7, 2.9), lid(GOLD_L))
    p.box("head", (s * 3.95, 16.4, -0.4), (0.6, 1.6, 1.6), GOLD, mat="gold")               # khuyen tai
    p.box("head", (s * 4.3, 16.4, -0.4), (0.3, 0.8, 0.8), JADE, mat="crystal", glow=True)
    ear = p.bone(f"ear_{n}", (s * 3.6, 18.6, 0), "head")                                   # tum long tai
    for j, (ang, h) in enumerate(((45, 5.6), (67.5, 4.4))):
        p.plane(ear, (s * (5 + j * 0.4), 19.8 - j * 1.6, 0.4 + j * 0.3), (2.4, h), flame(CRIM, ORANGE, GOLD_L, 10, 22, j),
                (0, 0, -s * 45), glow=True)
# vuong mien + mao ba long
p.box("head", (0, 20.8, -2.4), (4, 0.7, 2.4), GOLD, mat="gold")
p.box("head", (0, 21.5, -3.3), (1.2, 1.4, 0.5), GOLD_L, mat="gold")
p.box("head", (0, 21.5, -3.65), (0.7, 0.7, 0.3), JADE, mat="crystal", rot=(0, 0, 45), glow=True)
for s in (1, -1):
    p.box("head", (s * 1.5, 21.4, -2.8), (0.6, 1.2, 0.6), GOLD_L, mat="gold", rot=(0, 0, -s * 22.5))
for i, (x, rz, h) in enumerate(((0, 0, 8), (-1.7, 22.5, 6.6), (1.7, -22.5, 6.6))):
    b = p.bone(f"anten_mao{i}", (x, 21, -1.6), "head")
    p.plane(b, (x, 21 + h / 2, -1.6 + abs(x) * 0.3), (h * 0.62, h), crest, (0, 0, rz), (x, 21, -1.6 + abs(x) * 0.3), glow=True)

# ---------------- canh ----------------
for s, n in ((1, "l"), (-1, "r")):
    w = p.bone(f"wing_{n}", (s * 3.2, 12, 2.2), "body")
    # anh goc nam ben trai; canh +X (mat truoc nhin tu -Z bi lat) giu nguyen nhu pet_010
    p.plane(w, (s * 10.6, 15, 2.4), (16, 14.7), back_wing if s > 0 else front_wing, glow=True)
    p.box(w, (s * 4.3, 12.2, 2.2), (2.4, 1.4, 1.4), CRIM, mat="feather")
    for j, (dx, dy, dz, ln, col) in enumerate(((4.2, -0.2, 3.3, 2.6, CRIM), (5.6, 0.9, 3.8, 3, ORANGE), (6.8, 2.2, 4.3, 3.2, AMBER))):
        p.box(w, (s * dx, 12 + dy, dz), (1.1, 0.7, ln), col, mat="feather", rot=(22.5, 0, 0))

# ---------------- quat duoi nam long + hai dai ru ----------------
p.bone("tail0", (0, 10, 3.8), "body")
p.box("tail0", (0, 10.2, 4.4), (3.4, 2.6, 1.6), CRIM, mat="feather")
p.box("tail0", (0, 10.3, 5.4), (1.8, 1.8, 0.6), GOLD, mat="gold")
p.box("tail0", (0, 10.3, 5.85), (0.9, 0.9, 0.4), JADE, mat="crystal", glow=True)
for i, (ang, z, h) in enumerate(((0, 4.9, 17), (22.5, 4.75, 16), (-22.5, 4.75, 16), (45, 4.6, 14), (-45, 4.6, 14))):
    b = p.bone(f"tail{i + 1}", (0, 10.5, z), "tail0")
    p.plane(b, (0, 10.5 + h / 2, z), (h * 0.37, h), plume, (0, 0, ang), (0, 10.5, z), glow=True)
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"tail_dai{n}", (s * 1.6, 9.4, 4.4), "tail0")
    p.plane(b, (s * 2.8, 4.2, 4.8), (3.2, 11), streamer, (0, 0, s * 22.5), (s * 1.6, 9.4, 4.8), glow=True)

# long duoi nhin tu ben: hai tam doc xoe ra sau (mat truc x)
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"tail_ben{n}", (s * 1.1, 10.4, 4.8), "tail0")
    p.plane(b, (s * 1.1, 16.4, 4.8), (5, 12.5), plume, (45, 0, 0), (s * 1.1, 10.4, 4.8), glow=True, facing="x")
    p.plane(b, (s * 1.3, 4.4, 4.8), (4.2, 11), streamer, (-22.5, 0, 0), (s * 1.3, 10, 4.8), glow=True, facing="x")
for i, (y, z, w) in enumerate(((10.2, 6.7, 2.2), (9.8, 8.1, 1.7), (9.2, 9.3, 1.2))):     # cuong duoi
    p.box("tail0", (0, y, z), (w, w * 0.7, 1.6), CRIM if i < 2 else AMBER, mat="feather")

# ---------------- chan vuot ----------------
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 1.6, 8, 0), "body")
    p.box(b, (s * 1.6, 7.3, 0), (1.8, 1.6, 1.8), ORANGE, mat="feather")
    p.box(b, (s * 1.6, 6, 0), (0.8, 1.6, 0.8), GOLD, mat="gold")
    p.box(b, (s * 1.6, 6.2, 0), (1.2, 0.45, 1.2), JADE, mat="crystal", glow=True)
    p.box(b, (s * 1.6, 5, 0), (1.3, 0.6, 1.3), GOLD, mat="gold")
    for dx in (-0.8, 0, 0.8):
        p.box(b, (s * 1.6 + dx, 4.95, -1.1), (0.5, 0.45, 1.2), GOLD_L, mat="gold")
        p.box(b, (s * 1.6 + dx, 4.55, -1.75), (0.35, 0.5, 0.35), INK)
    p.box(b, (s * 1.6, 4.95, 0.95), (0.5, 0.45, 0.9), GOLD_D, mat="gold")

# ---------------- canh ngo dong ----------------
p.bone("float_canh", (0, 3.8, 0), "root")
bk = draw(48, 7, bark)
p.box("float_canh", (0, 3.6, 0), (15, 1.7, 2), WOOD, art={f: bk for f in ("north", "south", "up", "down")})
p.box("float_canh", (-8, 4.1, 0), (2.6, 1.2, 1.4), WOOD, mat="wood", rot=(0, 0, -22.5))
p.box("float_canh", (7.9, 3.3, 0), (2.4, 1, 1.2), WOOD_D, mat="wood", rot=(0, 0, -22.5))
lf = draw(15, 9, leaf_art)
for x, y, z, sz, rz in ((-9.6, 5.3, 0, 3.6, 22.5), (-8.4, 3.2, -0.8, 3, -22.5), (8.8, 2.5, 0.4, 3.4, -22.5),
                        (6.2, 2.6, -1.2, 2.6, -45), (-5.4, 2.4, 1.2, 2.8, 45)):
    p.plane("float_canh", (x, y, z), (sz, sz * 0.62), lf, (0, 0, rz))
for x, y, z, sz in ((-7.4, 5, -1.1, 2.2), (6.6, 4.6, -1.15, 1.8), (8.6, 4.2, -0.7, 1.4), (-6, 4.6, 1.15, 1.6)):
    p.plane("float_canh", (x, y, z), (sz, sz), blossom)

# ---------------- vong nhat, lua hon, tran, bui lua ----------------
p.bone("halo", (0, 18, 6), "body")
p.plane("halo", (0, 18.4, 6.4), (21, 21), mandala(56, GOLD, TEAL_L, 8, (20, 110, 120, 140)), glow=True)
p.bone("spin", (0, 12, 0), "root")
fire = flame(RED, ORANGE, GOLD_L, 12, 17)
for i in range(3):
    a = TAU * i / 3 + math.pi / 2
    c = (12.5 * math.cos(a), 8 + 6 * i, 12.5 * S(a))
    f = p.bone(f"float{i}", c, "spin")
    p.box(f, c, (1.4, 1.4, 1.4), GOLD, mat="glow", rot=(0, 45, 0), glow=True)
    for ry in (45, -45):
        p.plane(f, (c[0], c[1] + 1.2, c[2]), (2.8, 4), fire, (0, ry, 0), glow=True)
p.bone("circle", (0, 0.5, 0), "root")
p.plane("circle", (0, 0.5, 0), (20, 20), mandala(54, ORANGE, GOLD_L, 6, (255, 110, 40, 45)), facing="y", glow=True)
for i, (x, y, z) in enumerate(((-11, 21, -2), (11.5, 11, -3), (-10, 8, 3), (8, 27, 1))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.4, 2.4), twinkle(GOLD_L), glow=True)
rising(p, 9, (GOLD_L, AMBER, ORANGE), 9, 2, 19, 0.6)

# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


def flap(beats, steps):
    """Vo canh theo ba nac cua game."""
    def fn(k, s):
        return (0, 0, s * steps[int((k * beats * len(steps))) % len(steps)])
    return fn


# (nhip tim long, bien do, kieu vo)
MOOD = {"idle": (2, 1.0, None), "fly": (2, 1.6, flap(4, (22.5, 0, -22.5, 0))), "happy": (4, 2.0, flap(6, (45, 22.5, 0, 22.5))),
        "greet": (2, 1.4, None), "sleep": (1, 0.3, None)}
for anim, (beat, amp, fl) in MOOD.items():
    for n, s in (("l", 1), ("r", -1)):
        if fl:
            p.animate(anim, f"wing_{n}", "rotation", lambda k, s=s, fl=fl: fl(k, s))
        else:
            p.animate(anim, f"wing_{n}", "rotation", still)
            p.animate(anim, f"wing_{n}", "scale", lambda k, b=beat, a=amp: (1 - 0.12 * a * (0.5 - 0.5 * math.cos(TAU * b * k)), 1 + 0.04 * a * S(TAU * b * k), 1))
        p.animate(anim, f"wing_{n}", "position", lambda k, b=beat, a=amp: (0, 0.55 * a * S(TAU * b * k), 0))
        p.animate(anim, f"tail_dai{n}", "rotation", still)
        p.animate(anim, f"tail_dai{n}", "position", lambda k, s=s, a=amp: (0.45 * a * S(TAU * 2 * k + s), 0.2 * a * S(TAU * k), 0))
        p.animate(anim, f"ear_{n}", "rotation", still)
        p.animate(anim, f"ear_{n}", "scale", lambda k, s=s, a=amp: (1, 1 + 0.1 * a * S(TAU * 4 * k + s), 1))
    p.animate(anim, "tail0", "rotation", still)
    for i in range(5):
        p.animate(anim, f"tail{i + 1}", "rotation", still)
        p.animate(anim, f"tail{i + 1}", "scale", lambda k, i=i, b=beat, a=amp: (1, 1 + 0.06 * a * S(TAU * b * k - i * 1.1), 1))
    for i in range(3):
        p.animate(anim, f"anten_mao{i}", "rotation", still)
        p.animate(anim, f"anten_mao{i}", "scale", lambda k, i=i, a=amp: (1, 1 + 0.12 * a * S(TAU * 3 * k + i * 2), 1))
        p.animate(anim, f"float{i}", "position", lambda k, i=i, a=amp: (0, 1.4 * a * S(TAU * 2 * k + i * 2), 0))
    p.animate(anim, "halo", "scale", lambda k, a=amp: (1 + 0.04 * a * S(TAU * 4 * k),) * 3)
    p.animate(anim, "spin", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, t * k, 0))
    p.animate(anim, "float_canh", "position", lambda k, a=amp: (0, 0.25 * a * S(TAU * k - 1), 0))
    p.animate(anim, "circle", "scale", lambda k, a=amp: (1 + 0.05 * a * S(TAU * 2 * k), 1, 1 + 0.05 * a * S(TAU * 2 * k)))
    # than khong nghieng: moi khoi chi xoay duoc mot truc, than nghieng se nuot mat nhip vo canh
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "body", "scale", lambda k, b=beat: (1 + 0.02 * S(TAU * b * k), 1 - 0.025 * S(TAU * b * k), 1 + 0.02 * S(TAU * b * k)))
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 if 0.14 < k < 0.34 else -22.5 if 0.56 < k < 0.76 else 0, 0))
p.animate("fly", "head", "rotation", lambda k: (-22.5, 0, 0))
# chao: cui dau hanh le, xoe canh cao, hot
p.animate("greet", "head", "rotation", lambda k: (22.5 if 0.18 < k < 0.4 else -22.5 if 0.5 < k < 0.82 else 0, 0, 0))
p.animate("greet", "jaw", "rotation", lambda k: (22.5 if 0.5 < k < 0.82 and int(k * 24) % 2 == 0 else 0, 0, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("greet", f"wing_{n}", "rotation", lambda k, s=s: (0, 0, s * (45 if 0.45 < k < 0.85 else 22.5 if 0.35 < k < 0.92 else 0)))
    p.animate("sleep", f"wing_{n}", "rotation", lambda k, s=s: (0, 0, -s * 45))
    p.animate("sleep", f"wing_{n}", "scale", lambda k: (0.6, 0.85 + 0.02 * S(TAU * k), 1))
    p.animate("sleep", f"wing_{n}", "position", lambda k, s=s: (s * 0.4, -1.4, -0.6))
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 22.5))
p.animate("sleep", "halo", "scale", lambda k: (0.75 + 0.02 * S(TAU * k),) * 3)
for i in range(5):
    p.animate("happy", f"tail{i + 1}", "scale", lambda k, i=i: (1 + 0.25 * S(math.pi * k), 1 + 0.2 * S(math.pi * k), 1))
p.animate("happy", "body", "position", lambda k: (0, 3 * abs(S(TAU * 2 * k)), 0))
p.spawn_style, p.despawn_style = "ascend", "comet"
p.save()

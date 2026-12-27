"""Dua Hau Mat Lanh (thuong): qua dua hau tron vo soc, dau cat rang cua co da va ong hut, doi nap dua lech
co cuong la xoan, deo phao boi, di dep tren chieu bien. Vui thi bat nap, chao thi phun hat."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, tone, hexa
from art import eye, lid, twinkle

p = Pet(118, "dua_hau", "Dua Hau Mat Lanh", "[thuong] thuc vat",
        "Qua dua hau mat lanh doi nap dua, deo phao boi, ong hut va da vien tren dau; chao thi phun hat, vui thi bat nap")

INK = "#2c1430"
DARK, DARK_L, LIGHT, LIGHT_D, LIGHT_L = "#1c6434", "#2c8440", "#8cd24c", "#5cb040", "#b8ec6c"
RIND, FLESH, FLESH_D, SEED = "#eafcc8", "#f4425a", "#d42848", "#35141c"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def block(bone, c, sz, color, fn, up=None, down=None, glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), fn), "south": draw(*px(w, h), fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), down or fn)}
    p.box(bone, c, sz, color, art=art, glow=glow)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


# ---------------- vo dua: to theo toa do the gioi de soc lien mach qua moi khoi ----------------
def heart(x, y):
    x, y = x / 2.3, y / 2.3 + 0.15
    return (x * x + y * y - 1) ** 3 - x * x * y ** 3


def skin(x, y, z, cy, carve):
    dx, dy, dz = x, y - cy, z
    ang = math.degrees(abs(math.atan2(dx, -dz)))  # 0 = chinh dien
    jag = 3.2 * S(dy * 3.1 + ang * 0.05) + 1.8 * S(dy * 7.3 + 2)
    d = ang + jag
    band = next((b for b in (37, 75, 113, 151, 184) if abs(d - b) < 9.5), None)
    if band is not None:
        col = DARK if abs(d - band) < 5.5 else DARK_L
    else:
        col = LIGHT
        if S(d * 0.55 + dy * 2.3) * S(dy * 4.1 - d * 0.23) > 0.45:
            col = LIGHT_D
    if carve and z > 2.5:  # trai tim khac sau lung
        v = heart(x, y - 6.9)
        if v < 0:
            col = FLESH
            for sx, sy in ((-1.3, 7.6), (1.3, 7.6), (0, 6.6), (-0.8, 5.6), (0.8, 5.6), (0, 8.0)):
                if (x - sx) ** 2 * 2.2 + (y - sy) ** 2 < 0.13:
                    col = SEED
        elif v < 0.9:
            col = RIND
    n = math.sqrt(dx * dx + dy * dy + dz * dz) or 1
    lit = (dx * 0.45 + dy * 0.7 - dz * 0.55) / n
    c = tone(hexa(col), 0.2 * (lit - 0.25) if lit > 0.25 else 0.24 * (lit - 0.25))
    if (x - 3.2) ** 2 + (y - 9.9) ** 2 + (z + 3.6) ** 2 < 1.1:  # diem bong
        c = tone(c, 0.55)
    return c


def wrap(bone, c, sz, cy=7.2, carve=True, up=None, down=None):
    w, h, dp = sz
    x0, y0, z0 = c[0] - w / 2, c[1] - h / 2, c[2] - dp / 2
    x1, y1, z1 = x0 + w, y0 + h, z0 + dp
    at = {"north": (w, h, lambda u, v: (x1 - u * w, y1 - v * h, z0)),
          "south": (w, h, lambda u, v: (x0 + u * w, y1 - v * h, z1)),
          "east": (dp, h, lambda u, v: (x1, y1 - v * h, z1 - u * dp)),
          "west": (dp, h, lambda u, v: (x0, y1 - v * h, z0 + u * dp)),
          "up": (w, dp, lambda u, v: (x0 + u * w, y1, z0 + v * dp)),
          "down": (w, dp, lambda u, v: (x0 + u * w, y0, z1 - v * dp))}
    cx = c[0] if not carve else 0
    cz = c[2] if not carve else 0

    def face(a, b, where):
        def fn(d, t, W, H):
            for j in range(H):
                for i in range(W):
                    x, y, z = where((i + 0.5) / W, (j + 0.5) / H)
                    d.point((i, j), fill=skin(x - cx, y, z - cz, cy, carve))
        return draw(max(3, round(a * 4)), max(3, round(b * 4)), fn)

    art = {k: face(*v) for k, v in at.items()}
    for k, fn in (("up", up), ("down", down)):
        if fn:
            art[k] = draw(round(w * 4), round(dp * 4), fn)
    p.box(bone, c, sz, LIGHT, art=art)


def flesh(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#2c7c3c")
    d.rectangle([1, 1, W - 2, H - 2], fill=RIND)
    d.rectangle([3, 3, W - 4, H - 4], fill="#ffb4b0")
    d.rounded_rectangle([4, 4, W - 5, H - 5], 5, fill=FLESH)
    d.rounded_rectangle([W * 0.25, H * 0.25, W * 0.75, H * 0.75], 5, fill="#ff5c6c")
    for i in range(9):
        a = TAU * i / 9 + 0.3
        x, y = W / 2 + W * 0.3 * math.cos(a), H / 2 + H * 0.3 * S(a)
        d.ellipse([x - 1, y - 1.5, x + 1, y + 1.5], fill=SEED)
        d.point((x, y - 1), fill="#ffd8d8")


# ---------------- chieu bien ----------------
def mat(d, t, img):
    W, H = img.size
    cols = ("#ff6470", "#fff6e4", "#38c4cc", "#fff6e4", "#ffcc40", "#fff6e4")
    for i, x in enumerate(range(5, W - 5, 7)):
        d.rectangle([x, 1, min(x + 6, W - 6), H - 2], fill=rgba(cols[i % 6]))
    for y in range(2, H - 1, 3):
        d.line([(0, y), (4, y)], fill=rgba("#fff0d0"))
        d.line([(W - 5, y), (W - 1, y)], fill=rgba("#fff0d0"))
    d.rectangle([5, 1, W - 6, H - 2], outline=rgba("#c84454"))
    for y in range(5, H - 3, 6):
        for x in range(9 + (y % 4), W - 8, 9):
            d.point((x, y), fill=rgba("#e8a878"))
    # sao bien va vo so
    pts = []
    for i in range(10):
        r = 7 if i % 2 == 0 else 3
        a = TAU * i / 10 - 1.2
        pts.append((13 + r * math.cos(a), H - 12 + r * S(a)))
    d.polygon(pts, fill=rgba("#ff8c30"), outline=rgba("#b8481c"))
    d.point((13, H - 12), fill=rgba("#ffe0a0"))
    d.pieslice([W - 19, H - 16, W - 7, H - 4], 180, 360, fill=rgba("#ffb4c8"), outline=rgba("#b85878"))
    for a in (215, 250, 290, 325):
        r = math.radians(a)
        d.line([(W - 13, H - 10), (W - 13 + 5 * math.cos(r), H - 10 + 5 * S(r))], fill=rgba("#b85878"))


p.plane("root", (0, 0.2, -0.3), (17, 15), img_art(68, 60, mat), facing="y")


def slice_art(bite):
    def fn(d, t, img):
        d.pieslice([1, -13, 30, 19], 18, 162, fill=rgba("#1c6434"))
        d.pieslice([3, -11, 28, 17], 18, 162, fill=rgba(RIND))
        d.pieslice([5, -9, 26, 14], 18, 162, fill=rgba(FLESH))
        d.line([(3, 7), (15, 3)], fill=rgba("#ff8c94"))
        for x, y in ((10, 7), (15, 10), (20, 7), (15, 6)):
            d.line([(x, y), (x, y + 1)], fill=rgba(SEED))
        if bite:
            for x, y, r in ((27, 8, 3), (24, 5, 2)):
                d.ellipse([x - r, y - r, x + r, y + r], fill=(0, 0, 0, 0))
    return fn


p.plane("root", (6.7, 1.75, -5.2), (4.6, 3.1), img_art(31, 21, slice_art(True)))

# ---------------- chan: dep xo ngon ----------------
p.bone("bo", (0, 2.4, 0), "root")


def rind_dark(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#2a7838")
    d.line([(0, 0), (W, 0)], fill="#58a84c")
    for x in range(2, W, 5):
        d.line([(x, 1), (x, H)], fill="#1c5c30")


def sandal(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffb428")
    d.line([(0, H - 1), (W, H - 1)], fill="#c87418")


def strap(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#2a7838")
    d.line([(W // 2, 3), (1, H * 0.6)], fill="#f43c58", width=2)
    d.line([(W // 2, 3), (W - 2, H * 0.6)], fill="#f43c58", width=2)
    d.ellipse([W // 2 - 1, 2, W // 2 + 1, 4], fill="#ffffff")


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 2.3, 2.6, -0.6), "bo")
    block(b, (s * 2.4, 0.55, -2.6), (2.9, 0.5, 4.6), "#ffb428", sandal)
    block(b, (s * 2.4, 1.35, -2.8), (2.4, 1.1, 3.8), "#2a7838", rind_dark, up=strap)
    block(b, (s * 2.3, 2.2, -0.9), (1.6, 1.8, 1.6), "#2a7838", rind_dark)

# ---------------- than ----------------
p.bone("than", (0, 7.2, 0), "bo")
wrap("than", (0, 7.2, 0), (9.4, 7.4, 9.4))
wrap("than", (0, 7.2, 0), (10.8, 5.0, 7.4))
wrap("than", (0, 7.2, 0), (7.4, 5.0, 10.8))
wrap("than", (0, 7.2, 0), (7.6, 9.6, 7.6), up=flesh)


def teeth(d, t, img):
    W, H = img.size
    for x in range(0, W, 6):
        d.polygon([(x, H), (x + 3, 0), (x + 6, H)], fill=rgba(RIND), outline=rgba("#1c6434"))
    d.line([(0, H - 1), (W, H - 1)], fill=rgba("#2c8440"))


rim = img_art(31, 6, teeth)
for s in (1, -1):
    p.plane("than", (0, 12.5, s * 3.78), (7.6, 1.1), rim)
    p.plane("than", (s * 3.78, 12.5, 0), (7.6, 1.1), rim, facing="x")

# ---------------- mat mui ----------------
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.85, 8.3, -5.45), "than")
    p.plane(f"eye_{n}", (s * 1.85, 8.3, -5.5), (2.0, 2.2), eye("#6c1c30", "#ff7c8c", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.85, 8.3, -5.52), "than")
    p.plane(f"lid_{n}", (s * 1.85, 8.3, -5.55), (2.1, 2.3), lid(INK))


def cheeks(d, t, img):
    for x0 in (0, 27):
        d.ellipse([x0, 0, x0 + 8, 5], fill=rgba("#ff7c94"))
        for i in (2, 5):
            d.line([(x0 + i, 3), (x0 + i + 1, 2)], fill=rgba("#e03c64"))


p.plane("than", (0, 6.55, -5.47), (7.2, 1.2), img_art(36, 6, cheeks))


def smile(d, t, img):
    d.chord([1, -6, 15, 9], 0, 180, fill=rgba("#7c1830"), outline=rgba(INK))
    d.ellipse([5, 5, 11, 8], fill=rgba("#ff7c8c"))
    d.line([(4, 2), (12, 2)], fill=rgba("#ffffff"))


def bigmouth(d, t, img):
    d.ellipse([3, 0, 13, 9], fill=rgba("#7c1830"), outline=rgba(INK))
    d.ellipse([5, 5, 11, 9], fill=rgba("#ff7c8c"))


def calm(d, t, img):
    d.arc([3, -1, 8, 5], 20, 160, fill=rgba(INK), width=2)
    d.arc([8, -1, 13, 5], 20, 160, fill=rgba(INK), width=2)


for name, fn in (("mom", smile), ("momo", bigmouth), ("momn", calm)):
    p.bone(name, (0, 6.2, -5.45), "than")
    p.plane(name, (0, 6.0, -5.52), (2.7, 1.7), img_art(16, 10, fn))


# ---------------- ruot: da vien, ong hut, du giay ----------------
def ice(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#a8e4f8")
    d.rectangle([0, 0, W - 1, H - 1], outline="#e8fcff")
    d.line([(1, H - 3), (W - 3, 1)], fill="#ffffff")
    d.point((W - 3, H - 3), fill="#68b8e0")


p.bone("ong", (1.8, 12.0, 0.3), "than")
block("ong", (0.3, 12.55, -1.9), (1.6, 1.3, 1.6), "#a8e4f8", ice)
block("ong", (2.4, 12.4, -1.5), (1.4, 1.1, 1.4), "#a8e4f8", ice)


def candy(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffffff")
    for i in range(-W, H + W, 5):
        d.line([(0, i), (W, i + W)], fill="#f43c58", width=2)


block("ong", (2.2, 14.3, 0.2), (0.7, 4.6, 0.7), "#f43c58", candy)
block("ong", (3.05, 16.75, 0.2), (2.4, 0.7, 0.7), "#f43c58", candy)


def parasol(d, t, img):
    d.line([(15, 10), (15, 27)], fill=rgba("#a0643c"), width=2)
    for i, c in enumerate(("#38c4cc", "#fff6e4", "#ffcc40", "#fff6e4", "#38c4cc", "#ffcc40")):
        d.pieslice([1, 3, 29, 21], 180 + i * 30, 210 + i * 30, fill=rgba(c))
    d.arc([1, 3, 29, 21], 180, 360, fill=rgba("#1c7c94"))
    for x in (1, 8, 15, 22):
        d.pieslice([x, 9, x + 7, 15], 0, 180, fill=(0, 0, 0, 0))
    d.ellipse([13, 0, 17, 4], fill=rgba("#f43c58"))


p.plane("ong", (1.0, 14.1, 2.0), (3.6, 3.4), img_art(31, 28, parasol))

# ---------------- nap dua lam mu ----------------
NAP = (-3.0, 12.7, 0.3)
p.bone("nap", NAP, "than")
lidkw = dict(cy=11.2, carve=False)
wrap("nap", (NAP[0], 12.95, NAP[2]), (5.8, 1.2, 5.8), down=flesh, **lidkw)
wrap("nap", (NAP[0], 14.0, NAP[2]), (4.6, 1.0, 4.6), **lidkw)
wrap("nap", (NAP[0], 14.75, NAP[2]), (2.8, 0.6, 2.8), **lidkw)


def stalk(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#94783c")
    d.line([(0, 0), (0, H)], fill="#c4a858")


block("nap", (NAP[0], 15.7, NAP[2]), (0.7, 1.4, 0.7), "#94783c", stalk)


def sprout(d, t, img):
    # la lon ben trai, tua xoan ben phai
    d.polygon([(17, 17), (13, 8), (6, 5), (1, 8), (3, 14), (10, 18)], fill=rgba("#5cc444"), outline=rgba("#1c6434"))
    d.line([(17, 17), (4, 9)], fill=rgba("#c4f07c"))
    for x, y in ((8, 11), (11, 13)):
        d.line([(x, y), (x - 1, y - 4)], fill=rgba("#c4f07c"))
    d.line([(17, 17), (20, 9), (25, 5), (29, 7), (29, 11), (26, 13), (23, 11), (24, 8), (26, 9)], fill=rgba("#2c8440"), width=2)


p.plane("nap", (NAP[0] - 0.05, 16.9, NAP[2]), (6.0, 3.6), img_art(32, 19, sprout))


# ---------------- tay ----------------
def mitt(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#4ca440")
    d.line([(0, 0), (W, 0)], fill="#8cd860")
    d.line([(0, H - 1), (W, H - 1)], fill="#2a7838")
    for x in range(3, W - 1, 3):
        d.line([(x, H - 3), (x, H - 1)], fill="#2a7838")


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"arm_{n}", (s * 5.2, 8.2, -0.6), "than")
    block(b, (s * 5.7, 7.2, -0.6), (1.4, 2.6, 1.5), "#2a7838", rind_dark)
    block(b, (s * 5.95, 5.6, -0.6), (1.9, 1.7, 2.0), "#4ca440", mitt)


# la canh chi hien khi bay
def leafwing(side):
    def fn(d, t, img):
        d.polygon([(1, 24), (8, 9), (20, 2), (37, 1), (35, 11), (28, 20), (16, 26)], fill=rgba("#6cd04c"), outline=rgba("#1c6434"))
        d.line([(1, 24), (33, 4)], fill=rgba("#d4fc94"), width=2)
        for x, y in ((10, 18), (17, 14), (24, 9)):
            d.line([(x, y), (x, y - 7)], fill=rgba("#d4fc94"))
            d.line([(x, y), (x + 8, y)], fill=rgba("#d4fc94"))
        if side > 0:  # nhin tu truoc, +x nam ben trai anh
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"wing_{n}", (s * 4.6, 9.0, 2.6), "than")
    p.plane(b, (s * 8.0, 10.8, 2.6), (7.0, 5.2), img_art(38, 28, leafwing(s)))

# ---------------- phao boi ----------------
p.bone("phao", (0, 3.9, 0), "bo")


def float_skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#38c4cc")
    for x in range(3, W, 14):
        d.rectangle([x, 0, x + 6, H], fill="#fff6e4")
    d.line([(0, 0), (W, 0)], fill="#d4fcfc")
    d.line([(0, H - 1), (W, H - 1)], fill="#1c8494")


for s in (1, -1):
    block("phao", (0, 3.8, s * 5.5), (7.6, 1.4, 1.7), "#38c4cc", float_skin)
    block("phao", (s * 5.5, 3.8, 0), (1.7, 1.4, 7.6), "#38c4cc", float_skin)
    for q in (1, -1):
        block("phao", (s * 4.6, 3.8, q * 4.6), (2.3, 1.38, 2.3), "#38c4cc", float_skin)


# ---------------- phu kien bay quanh + hieu ung ----------------
def sun(d, t, img):
    for i in range(10):
        a = TAU * (i / 10 + t / 10)
        d.line([(16 + 9 * math.cos(a), 16 + 9 * S(a)), (16 + 15 * math.cos(a), 16 + 15 * S(a))], fill=rgba("#ffac24"), width=2)
    d.ellipse([8, 8, 24, 24], fill=rgba("#ffd840"), outline=rgba("#d88c10"))
    for x in (12, 18):
        d.arc([x, 13, x + 3, 16], 200, 340, fill=rgba("#8c4c10"))
    d.arc([13, 15, 19, 21], 20, 160, fill=rgba("#8c4c10"))


p.bone("float_nang", (7.4, 16.6, 1.5), "root")
p.plane("float_nang", (7.4, 16.6, 1.5), (4.0, 4.0), img_art(32, 32, sun, True), glow=True)
for i, c in enumerate(((-7.4, 8.4, -2.5), (7.2, 11.6, -2.0))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.6, 1.6), twinkle(("#ffffff", "#c4f8ff")[i]), glow=True)


def hearts(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 120, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (30, 70, 60, 255)), (0, (244, 255, 248, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


def juice(d, t, img):
    for i in range(14):
        u = (t * 2 + i * 0.618) % 1
        side = -1 if i % 2 else 1
        x = 32 + side * (3 + 24 * u + (i % 3) * 2)
        y = 30 - 26 * S(math.pi * u * 0.8) + (i % 4) * 2
        r = 3.2 - 1.8 * u
        d.ellipse([x - r, y - r, x + r, y + r], fill=rgba("#ff5470"), outline=rgba("#b81c48"))
        d.point((x - 1, y - 1), fill=rgba("#ffd0d8"))


def spit(d, t, img):
    """Hat ban tu mieng (goc trai tren anh) ra ngoai theo duong cong."""
    for i in range(5):
        u = (t * 3 + i / 5) % 1
        x, y = 37 - 32 * u, 6 - 7 * S(math.pi * u) + 17 * u * u + (i % 2) * 2
        d.ellipse([x - 2.4, y - 1.8, x + 2.4, y + 1.8], fill=rgba(SEED), outline=rgba("#fff0d8"))


p.bone("float_tim", (6.6, 13.6, -4), "root")
p.plane("float_tim", (6.6, 13.6, -4), (4.4, 3.8), img_art(16, 14, hearts, True), glow=True)
p.bone("float_zz", (6.0, 15.5, -3), "root")
p.plane("float_zz", (6.0, 15.5, -3), (4.6, 4.6), img_art(18, 18, zzz, True), glow=True)
p.bone("float_toe", (0, 17.0, 0), "root")
p.plane("float_toe", (0, 17.4, -1.0), (15, 8), img_art(64, 34, juice, True), glow=True)
p.bone("float_hat", (-1.0, 6.0, -5.7), "root")
p.plane("float_hat", (-4.9, 4.9, -6.9), (8.0, 4.6), img_art(40, 23, spit, True), glow=True)

# ba mieng dua quay quanh khi vui
p.bone("spin_lat", (0, 8.0, 0), "root")
for i, (x, z, y) in enumerate(((0, -9.0, 4.0), (7.8, 4.5, 8.0), (-7.8, 4.5, 11.0))):
    p.plane("spin_lat", (x, y, z), (4.0, 2.7), img_art(31, 21, slice_art(i == 1)), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "nap", "ong", "phao", "leg_l", "leg_r", "arm_l", "arm_r", "wing_l", "wing_r")
EXTRA = ("float_tim", "float_zz", "float_toe", "float_hat", "spin_lat")
TILT = 22.5


def blink(anim, on, eyes="lr"):
    for n in eyes:
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def mouth(anim, pick):
    for name in ("mom", "momo", "momn"):
        p.animate(anim, name, "scale", lambda k, name=name: SHOW if pick(k) == name else HIDE)


def arms(anim, fn):
    """fn(k) = do nang tay (duong = dua ra ngoai, len)."""
    p.animate(anim, "arm_l", "rotation", lambda k: (0, 0, fn(k)))
    p.animate(anim, "arm_r", "rotation", lambda k: (0, 0, -fn(k)))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    for n in ("l", "r"):
        p.animate(anim, f"wing_{n}", "scale", lambda k: HIDE)
    p.animate(anim, "nap", "rotation", lambda k: (0, 0, TILT))
    p.animate(anim, "than", "position", lambda k: (0, 0.25 * S(TAU * 2 * k), 0))
    p.animate(anim, "phao", "position", lambda k: (0, 0.3 * S(TAU * 2 * k - 0.9), 0))
    p.animate(anim, "float_nang", "position", lambda k: (0, 0.5 * S(TAU * k + 1.5), 0))
    for i in range(2):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 2)), 0))
    arms(anim, lambda k: 22.5 + 8 * S(TAU * 2 * k))
    mouth(anim, lambda k: "mom")

# cho: nhun nhay, nap bat len "hoi mat", lac phao, ve tay
hop = lambda k: S(math.pi * win(k, 0.55, 0.85) / 2) if 0.55 < k < 0.85 else 0
p.animate("idle", "nap", "position", lambda k: (0, 1.6 * win(k, 0.5, 0.82) + 0.25 * S(TAU * 2 * k - 1.2), 0))
p.animate("idle", "phao", "rotation", lambda k: (0, 22.5 * (win(k, 0.12, 0.3) > 0.5) - 22.5 * (win(k, 0.3, 0.46) > 0.5), 0))
p.animate("idle", "bo", "position", lambda k: (0, 0.9 * abs(S(TAU * 2 * (k - 0.1))) if 0.1 < k < 0.6 else 0, 0))
arms("idle", lambda k: 22.5 + 45 * win(k, 0.5, 0.85) + 8 * S(TAU * 2 * k))
blink("idle", lambda k: 0.4 < k < 0.46 or 0.9 < k < 0.95)

# bay: moc canh la vay nhanh, chan dap, nap phap phong
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"wing_{n}", "scale", lambda k: SHOW)
    p.animate("fly", f"wing_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * round(S(TAU * 3 * k) * 1.4)))
p.animate("fly", "bo", "position", lambda k: (0, 1.4 + 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "leg_l", "position", lambda k: (0, 0.2, 0.9 * S(TAU * 2 * k)))
p.animate("fly", "leg_r", "position", lambda k: (0, 0.2, -0.9 * S(TAU * 2 * k)))
p.animate("fly", "nap", "position", lambda k: (0, 0.7 + 0.6 * S(TAU * 2 * k - 1.5), 0))
arms("fly", lambda k: 45 + 22.5 * S(TAU * 3 * k))
mouth("fly", lambda k: "momo")

# vui: bat cao xoay mot vong, nap bay len, nuoc dua ban, ba mieng dua quay quanh
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.84)))
p.animate("happy", "bo", "position", lambda k: (0, 3.0 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.3) / 0.4)), 0))
p.animate("happy", "nap", "position", lambda k: (-0.8 * air(k), 4.6 * air(k), 0))
p.animate("happy", "nap", "rotation", lambda k: (0, 0, TILT + (22.5 if 0.25 < k < 0.75 else 0)))
p.animate("happy", "phao", "rotation", lambda k: (0, -360 * min(1.0, max(0.0, (k - 0.15) / 0.7)), 0))
p.animate("happy", "phao", "position", lambda k: (0, -0.6 * air(k), 0))
p.animate("happy", "float_toe", "scale", pop(0.12, 0.95))
p.animate("happy", "float_toe", "position", lambda k: (0, 3.0 * air(k), 0))
p.animate("happy", "spin_lat", "scale", pop(0.1, 0.95))
p.animate("happy", "float_tim", "scale", pop(0.3, 0.9))
p.animate("happy", "float_nang", "scale", pop(-1, 0.1))
arms("happy", lambda k: 22.5 + 112.5 * win(k, 0.08, 0.92))
blink("happy", lambda k: 0.15 < k < 0.85)
mouth("happy", lambda k: "momo" if 0.1 < k < 0.9 else "mom")

# chao: vay tay, nhac nap chao, nhay mat, phun hat
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, -(22.5 + (90 + 22.5 * (int(k * 16) % 2)) * win(k, 0.02, 0.56))))
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, 22.5 + 22.5 * win(k, 0.55, 0.9)))
p.animate("greet", "nap", "position", lambda k: (-1.4 * win(k, 0.1, 0.55), 2.2 * win(k, 0.1, 0.55), 0))
p.animate("greet", "nap", "rotation", lambda k: (0, 0, TILT + 22.5 * (win(k, 0.1, 0.55) > 0.5)))
p.animate("greet", "float_hat", "scale", pop(0.58, 0.92))
p.animate("greet", "float_tim", "scale", pop(0.2, 0.6))
p.animate("greet", "than", "position", lambda k: (0, 0.5 * S(TAU * 6 * k) * win(k, 0.58, 0.92), 0))
blink("greet", lambda k: 0.16 < k < 0.55, "r")
blink("greet", lambda k: False, "l")
mouth("greet", lambda k: "momo" if 0.56 < k < 0.92 else "mom")

# ngu: nap dua truot ve day lai, cat ong hut, tay buong, tho cham
p.animate("sleep", "nap", "position", lambda k: (3.0, 0.15 + 0.3 * max(0, S(TAU * k)), -0.3))
p.animate("sleep", "nap", "rotation", still)
p.animate("sleep", "ong", "scale", lambda k: HIDE)
p.animate("sleep", "than", "position", lambda k: (0, -0.3 + 0.25 * S(TAU * k), 0))
p.animate("sleep", "phao", "position", lambda k: (0, -0.3, 0))
arms("sleep", lambda k: 0)
blink("sleep", lambda k: True)
mouth("sleep", lambda k: "momn")
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "pop", "rise"
p.save()

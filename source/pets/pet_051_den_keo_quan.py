"""Den Keo Quan (su thi): den long Trung Thu biet di. Giay vang anh den voi bong nguoi ngua, tho, ca chep chay vong,
mai do goc cong, tua rua, tay go cam den ong sao, den tho nho va den tron bay quanh, dom dom, mam banh trung thu."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(51, "den_keo_quan", "Den Keo Quan", "[su thi] do vat",
        "Den keo quan Trung Thu song: bong nguoi ngua chay vong tren giay, cam den ong sao, den tho bay quanh, dom dom, phao hoa")

RED, RED_D, RED_L = "#c82c30", "#801420", "#f06048"
GOLD, GOLD_D, GOLD_L = "#ffc844", "#b47818", "#fff0a0"
PAPER, PAPER_L, PAPER_D = "#ffd268", "#fff0b0", "#f49c3c"
SIL = "#8c2c14"
INK = "#3c1408"


# ---------------- giay den: bong chay vong ----------------
def horse(d, x, y, t, c=SIL):
    """Ngua phi cung ky si cam co; (x, y) = giua than."""
    k = S(TAU * t * 6)
    d.ellipse([x - 5, y - 2, x + 4, y + 2], fill=c)
    d.polygon([(x + 2, y - 1), (x + 6, y - 6), (x + 8, y - 5), (x + 5, y + 1)], fill=c)
    d.polygon([(x + 6, y - 7), (x + 10, y - 4), (x + 8, y - 3), (x + 5, y - 5)], fill=c)
    d.line([(x - 5, y - 1), (x - 8, y + 1 + k)], fill=c, width=2)
    for dx, sw in ((-4, k), (-2, -k), (2, -k), (4, k)):
        d.line([(x + dx, y + 1), (x + dx + 2 * sw, y + 6 - abs(sw))], fill=c)
    d.rectangle([x - 1, y - 6, x + 1, y - 2], fill=c)
    d.ellipse([x - 1, y - 9, x + 2, y - 6], fill=c)
    d.line([(x - 2, y - 2), (x - 2, y - 12)], fill=c)
    d.polygon([(x - 2, y - 12), (x - 7, y - 10), (x - 2, y - 9)], fill=c)


def rabbit(d, x, y, t, c=SIL):
    h = abs(S(TAU * t * 4)) * 2
    y -= h
    d.ellipse([x - 4, y - 1, x + 2, y + 4], fill=c)
    d.ellipse([x, y - 4, x + 5, y + 1], fill=c)
    for dx in (1, 3):
        d.line([(x + dx, y - 3), (x + dx - 1, y - 8)], fill=c, width=2)
    d.ellipse([x - 6, y, x - 3, y + 3], fill=c)


def carp(d, x, y, t, c=SIL):
    w = round(S(TAU * t * 5) * 1.5)
    d.ellipse([x - 4, y - 3, x + 6, y + 3], fill=c)
    d.polygon([(x - 3, y), (x - 8, y - 4 + w), (x - 7, y), (x - 8, y + 4 + w)], fill=c)
    d.polygon([(x - 1, y - 2), (x + 2, y - 5), (x + 3, y - 2)], fill=c)
    d.point((x + 4, y - 1), fill=PAPER_L)


def child(d, x, y, t, c=SIL):
    k = S(TAU * t * 5)
    d.ellipse([x - 2, y - 8, x + 2, y - 4], fill=c)
    d.polygon([(x - 2, y - 4), (x + 2, y - 4), (x + 3, y + 1), (x - 3, y + 1)], fill=c)
    d.line([(x - 1, y + 1), (x - 2 - k * 2, y + 6)], fill=c, width=2)
    d.line([(x + 1, y + 1), (x + 2 + k * 2, y + 6)], fill=c, width=2)
    d.line([(x + 2, y - 3), (x + 6, y - 7)], fill=c)
    for i in range(5):
        a = TAU * i / 5 - math.pi / 2
        d.line([(x + 7, y - 8), (x + 7 + 3.4 * math.cos(a), y - 8 + 3.4 * S(a))], fill=c)


PARADE = (horse, rabbit, child, carp)
STEP = 22


def paper(side, front=False):
    """side = thu tu mat (0..3) de bong chuyen tiep tu mat nay sang mat ke."""
    def fn(d, t, W, H):
        for y in range(H):                                                                 # sang o giua, sam o mep
            u = abs(y / max(1, H - 1) - 0.5) * 2
            d.line([(0, y), (W, y)], fill=PAPER_L if u < 0.34 else PAPER if u < 0.72 else PAPER_D)
        if front:                                                                          # may lanh va sen duoi cam
            cx = W // 2
            for x in (3, W - 4):
                for dx, dy, r in ((-2, 0, 2.6), (2, -2, 3.2), (5, 1, 2.4)):
                    xx = x + (dx if x < cx else -dx)
                    d.ellipse([xx - r, H - 8 + dy - r, xx + r, H - 8 + dy + r], fill=PAPER_D, outline="#d86c28")
                    d.arc([xx - r * 0.55, H - 8 + dy - r * 0.55, xx + r * 0.55, H - 8 + dy + r * 0.55], 0, 270, fill="#d86c28")
            for dx in (-4, 0, 4):
                d.polygon([(cx + dx - 2, H - 5), (cx + dx, H - 10 + abs(dx) // 2), (cx + dx + 2, H - 5)], fill="#f46c78", outline="#b02c48")
            d.line([(cx - 6, H - 4), (cx + 6, H - 4)], fill="#3c8c3c", width=2)
        else:
            total = STEP * len(PARADE)
            shift = t * total + side * W
            for i, kind in enumerate(PARADE):
                x = (i * STEP + shift) % total - 8
                while x < W + 10:
                    kind(d, round(x), H // 2 + 3, t)
                    x += total
        for y in (1, H - 3):                                                               # vien hoa van
            d.rectangle([0, y, W, y + 1], fill=RED)
            for x in range(1, W, 5):
                d.point((x, y + 1 if y < H // 2 else y), fill=GOLD_L)
        if front:
            cx = W // 2
            for s in (1, -1):
                d.ellipse([cx + s * 12 - 3, 17, cx + s * 12 + 3, 20], fill="#ff7860")
    fn.animated = True
    return fn


def smile(t):
    img = Image.new("RGBA", (12, 8))
    d = ImageDraw.Draw(img)
    d.line([(2, 2), (4, 4), (7, 4), (9, 2)], fill=(110, 36, 20, 255), width=1)
    d.point((1, 1), fill=(110, 36, 20, 255))
    d.point((10, 1), fill=(110, 36, 20, 255))
    return img


def laugh(t):
    img = Image.new("RGBA", (12, 10))
    d = ImageDraw.Draw(img)
    d.pieslice([1, -7, 10, 8], 0, 180, fill=(150, 36, 40, 255), outline=(100, 28, 20, 255))
    d.ellipse([4, 4, 7, 7], fill=(255, 130, 120, 255))
    return img


# ---------------- go, mai ----------------
def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (0, H)], fill=RED_L)
    d.line([(W - 1, 0), (W - 1, H)], fill=RED_D)
    for y in range(3, H, 8):
        d.rectangle([0, y, W, y + 1], fill=GOLD)


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    for x in range(2, W - 1, 5):
        d.point((x, H // 2), fill=RED)


def eave(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    for x in range(0, W, 5):                                                              # ngoi ong
        d.line([(x, 1), (x, H - 3)], fill=RED_D)
        d.line([(x + 1, 1), (x + 1, H - 3)], fill=RED_L)
        d.ellipse([x, H - 3, x + 4, H], fill=GOLD, outline=GOLD_D)


def roof_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD)
    for k in range(4, min(W, H) // 2, 4):
        d.rectangle([k, k, W - 1 - k, H - 1 - k], outline=RED_D)
    d.line([(0, 0), (W - 1, H - 1)], fill=GOLD, width=2)
    d.line([(W - 1, 0), (0, H - 1)], fill=GOLD, width=2)


def tassel(phase):
    def art(t):
        img = Image.new("RGBA", (12, 26))
        d = ImageDraw.Draw(img)
        sw = S(TAU * (t * 2 + phase))
        d.line([(6, 0), (6, 6)], fill=(255, 200, 68, 255))
        d.ellipse([4, 4, 8, 8], fill=(80, 200, 160, 255), outline=(30, 110, 90, 255))
        d.rectangle([4, 9, 8, 11], fill=(255, 200, 68, 255), outline=(180, 120, 24, 255))
        for i in range(5):
            d.line([(4 + i, 12), (2 + i * 2 + sw * 1.8, 24 + (i % 2))], fill=(200, 44, 48, 255) if i % 2 else (240, 96, 72, 255))
        return img
    art.animated = True
    return art


def loop_art(t):
    img = Image.new("RGBA", (16, 16))
    d = ImageDraw.Draw(img)
    d.ellipse([2, 1, 13, 12], outline=(180, 120, 24, 255), width=3)
    d.ellipse([3, 2, 12, 11], outline=(255, 240, 160, 255), width=1)
    d.rectangle([6, 11, 9, 15], fill=(255, 200, 68, 255), outline=(180, 120, 24, 255))
    return img


# ---------------- den ong sao, den tho, den tron, trang ----------------
def star_lantern(t):
    img = Image.new("RGBA", (36, 36))
    d = ImageDraw.Draw(img)
    c = 17.5
    pt = lambda r, i, n=10: (c + r * math.cos(TAU * i / n - math.pi / 2), c + r * S(TAU * i / n - math.pi / 2))
    for i in range(20):                                                                   # tua giay quanh vong
        a = TAU * (i / 20 + t / 10)
        d.line([(c + 14 * math.cos(a), c + 14 * S(a)), (c + 17 * math.cos(a), c + 17 * S(a))],
               fill=((255, 220, 90, 255), (90, 210, 160, 255), (255, 110, 160, 255))[i % 3], width=2)
    d.ellipse([c - 14, c - 14, c + 14, c + 14], outline=(255, 200, 68, 255), width=2)
    d.polygon([pt(14, i) if i % 2 == 0 else pt(6, i) for i in range(10)], fill=(232, 48, 48, 255), outline=(255, 240, 160, 255))
    d.polygon([pt(6, i) for i in (1, 3, 5, 7, 9)], fill=(255, 210, 80, 255), outline=(180, 120, 24, 255))
    g = int(50 * S(TAU * t * 3))
    d.ellipse([c - 3, c - 3, c + 3, c + 3], fill=(255, 190 + g, 120, 255))
    return img


star_lantern.animated = True


def rabbit_lantern(t):
    img = Image.new("RGBA", (26, 26))
    d = ImageDraw.Draw(img)
    line = (190, 60, 60, 255)
    body = (255, 244, 224, 255)
    for x in (13, 17):
        d.ellipse([x, 1, x + 4, 13], fill=body, outline=line)
        d.line([(x + 2, 4), (x + 2, 10)], fill=(255, 140, 160, 255))
    d.ellipse([2, 12, 19, 23], fill=body, outline=line)
    d.ellipse([11, 8, 23, 19], fill=body, outline=line)
    d.ellipse([0, 13, 5, 18], fill=body, outline=line)
    d.rectangle([17, 12, 18, 13], fill=(200, 30, 40, 255))
    d.point((20, 16), fill=(255, 120, 130, 255))
    g = int(30 * S(TAU * t * 3))
    d.ellipse([6, 15, 12, 20], fill=(255, 200 + g, 90, 255))
    for x in (6, 15):
        d.ellipse([x, 22, x + 3, 25], fill=(255, 200, 68, 255), outline=(150, 90, 20, 255))
    return img


rabbit_lantern.animated = True


def moon(t):
    img = Image.new("RGBA", (30, 30))
    d = ImageDraw.Draw(img)
    for i in range(12):
        a = TAU * (i / 12 + t / 12)
        d.point((15 + 14 * math.cos(a), 15 + 14 * S(a)), fill=(255, 244, 180, 255))
    d.ellipse([3, 3, 26, 26], fill=(255, 236, 150, 255), outline=(240, 184, 70, 255), width=1)
    for x, y, r in ((9, 9, 2), (20, 12, 1.5), (18, 21, 2.2)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(248, 212, 110, 255))
    tree = (206, 142, 44, 255)
    d.line([(14, 22), (15, 14)], fill=tree, width=3)
    d.line([(15, 17), (19, 13)], fill=tree, width=2)
    for x, y, r in ((12, 11, 4.2), (17, 9, 4), (21, 13, 3.2), (9, 14, 2.6)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=tree)
    d.ellipse([9, 17, 11, 19], fill=tree)
    d.line([(10, 19), (10, 22)], fill=tree, width=2)
    return img


moon.animated = True


def firework(colors, phase):
    def art(t):
        img = Image.new("RGBA", (32, 32))
        d = ImageDraw.Draw(img)
        u = (t * 3 + phase) % 1
        for i in range(12):
            a = TAU * i / 12
            r0, r1 = 2 + 9 * u, 5 + 10.5 * u
            col = colors[i % 2]
            d.line([(16 + r0 * math.cos(a), 16 + r0 * S(a)), (16 + r1 * math.cos(a), 16 + r1 * S(a))], fill=col, width=2 if u < 0.6 else 1)
            if u > 0.45:
                d.point((16 + r1 * math.cos(a + 0.26), 16 + r1 * S(a + 0.26) + 3 * u), fill=(255, 255, 255, 255))
        return img
    art.animated = True
    return art


def light_pool(t):
    img = Image.new("RGBA", (48, 48))
    d = ImageDraw.Draw(img)
    for r, a in ((22, 60), (17, 90), (11, 120)):
        rr = r + 1.5 * S(TAU * t * 3)
        d.ellipse([24 - rr, 24 - rr, 24 + rr, 24 + rr], fill=(255, 220, 110, a))
    for i in range(10):
        a = TAU * (i / 10 + t / 5)
        d.point((24 + 20 * math.cos(a), 24 + 20 * S(a)), fill=(255, 255, 220, 255))
    return img


light_pool.animated = True


# ---------------- mam banh ----------------
def tray(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#a4642c")
    for y in range(3, H, 6):
        d.line([(0, y), (W, y + 1)], fill="#7c4418")
        d.line([(0, y + 2), (W, y + 2)], fill="#c4844c")
    d.line([(0, 0), (W, 0)], fill="#e0a868")


def cake_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#d88c34")
    cx, cy = W / 2, H / 2
    for i in range(8):
        a = TAU * i / 8
        x, y = cx + W * 0.3 * math.cos(a), cy + H * 0.3 * S(a)
        d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], outline="#f4bc60")
    d.ellipse([cx - 2.5, cy - 2.5, cx + 2.5, cy + 2.5], outline="#9c5814")
    d.point((cx, cy), fill="#f4bc60")
    d.rectangle([0, 0, W - 1, H - 1], outline="#a8601c")


def cake_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#c4762c")
    for x in range(1, W, 3):
        d.line([(x, 0), (x, H)], fill="#9c5814")
    d.line([(0, 0), (W, 0)], fill="#f0b458")


def pomelo(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#b4d44c")
    rnd = random.Random(W + H * 3)
    for _ in range(W * H // 6):
        d.point((rnd.randrange(W), rnd.randrange(H)), fill="#8cac2c" if rnd.random() < 0.6 else "#dcf080")


def cup(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f4f8ff")
    d.line([(0, 0), (W, 0)], fill=GOLD)
    for x in range(1, W, 4):
        d.ellipse([x, H // 2 - 1, x + 2, H // 2 + 1], fill="#4878c8")


def heart(t):
    img = Image.new("RGBA", (16, 14))
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if ch == "o" else (255, 90, 90, 255))
    return img


heart.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (120, 40, 20, 255)), (0, (255, 244, 176, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def block(bone, c, sz, color, north=None, south=None, east=None, west=None, up=None, down=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {}
    for face, fn, size in (("north", north, px(w, h)), ("south", south, px(w, h)), ("east", east, px(dp, h)), ("west", west, px(dp, h)),
                           ("up", up, px(w, dp)), ("down", down, px(w, dp))):
        if fn:
            art[face] = draw(*size, fn)
    p.box(bone, c, sz, color, art=art or None, mat=mat, glow=glow)


def around(bone, c, sz, color, fn, mat="soft", glow=False):
    block(bone, c, sz, color, north=fn, south=fn, east=fn, west=fn, up=fn, down=fn, mat=mat, glow=glow)


# ---------------- mam banh trung thu ----------------
p.bone("mam", (0, 0.6, 0), "root")
for c, sz in (((0, 0.6, 0), (16, 0.9, 9)), ((0, 0.58, 0), (9, 0.9, 16)), ((0, 0.56, 0), (13, 0.9, 13))):
    block("mam", c, sz, "#a4642c", north=tray, south=tray, east=tray, west=tray, up=tray, down=tray, mat="wood")
p.plane("mam", (0, 1.1, 0), (12, 12), light_pool, facing="y", glow=True)
for x, y, z, w in ((-5.4, 1.85, -3.4, 3), (-5.0, 3.25, -3.2, 2.6), (-3.0, 1.75, -5.6, 2.4), (5.6, 1.85, 3.2, 3)):
    block("mam", (x, y, z), (w, 1.4, w), "#d88c34", north=cake_side, south=cake_side, east=cake_side, west=cake_side, up=cake_top, down=cake_side)
for sz in ((3, 3, 3), (3.6, 2.2, 2.4), (2.4, 2.2, 3.6)):
    around("mam", (5.4, 2.7, -3.8), sz, "#b4d44c", pomelo)
p.box("mam", (5.4, 4.5, -3.8), (0.5, 0.8, 0.5), "#6c4420", mat="wood")
p.box("mam", (6.1, 4.6, -3.8), (1.3, 0.25, 0.8), "#4c9c34", rot=(0, 0, 22.5), mat="soft")
for x, z in ((-5.6, 3.6), (-3.2, 5.6)):
    around("mam", (x, 1.85, z), (1.5, 1.5, 1.5), "#f4f8ff", cup, "gloss")

# ---------------- than den ----------------
p.groups["body"]["origin"] = [0, 12, 0]
block("body", (0, 12.4, 0), (8.6, 10, 8.6), PAPER, north=paper(0, True), west=paper(1), south=paper(2), east=paper(3), up=roof_top, down=roof_top, glow=True)
for sx in (1, -1):
    for sz_ in (1, -1):
        around("body", (sx * 4.45, 12.4, sz_ * 4.45), (0.9, 10.4, 0.9), RED, wood, "wood")
# vanh tren duoi
around("body", (0, 17.6, 0), (10, 0.8, 10), GOLD, gold, "gold")
around("body", (0, 7.2, 0), (10, 0.8, 10), GOLD, gold, "gold")
block("body", (0, 6.4, 0), (10.8, 0.9, 10.8), RED, north=eave, south=eave, east=eave, west=eave, up=roof_top, down=roof_top)
around("body", (0, 5.55, 0), (7, 0.8, 7), RED, wood, "wood")
around("body", (0, 4.8, 0), (4, 0.7, 4), GOLD, gold, "gold")
# mai ba tang
for y, w, h in ((18.5, 12.6, 1.1), (19.6, 9.4, 1.1), (20.7, 6.4, 1.1)):
    block("body", (0, y, 0), (w, h, w), RED, north=eave, south=eave, east=eave, west=eave, up=roof_top, down=roof_top)
around("body", (0, 21.6, 0), (3, 0.8, 3), GOLD, gold, "gold")
around("body", (0, 22.5, 0), (1.5, 1.1, 1.5), RED, wood, "wood")
p.plane("body", (0, 24.2, 0), (2.6, 2.6), loop_art)
p.plane("body", (0, 24.2, 0), (2.6, 2.6), loop_art, facing="x")
for sx in (1, -1):                                                                       # goc mai cong len
    for sz_ in (1, -1):
        p.box("body", (sx * 6.5, 19.2, sz_ * 6.5), (1.3, 1.9, 1.3), RED, rot=(0, 45, 0), art={f: draw(5, 8, wood) for f in ("north", "south", "east", "west")}, mat="wood")
        p.box("body", (sx * 6.75, 20.55, sz_ * 6.75), (1, 1, 1), GOLD, rot=(0, 45, 0), mat="gold")
# tua rua: bon goc va giua
for i, (x, z) in enumerate(((5.1, -5.1), (-5.1, -5.1), (5.1, 5.1), (-5.1, 5.1), (0, 0))):
    b = p.bone(f"tua{i}", (x, 6, z), "body")
    y = 4.4 if i < 4 else 2.9
    p.plane(b, (x, y, z), (1.6, 3.2) if i < 4 else (1.8, 3.2), tassel(i / 5))
    p.plane(b, (x, y, z), (1.6, 3.2) if i < 4 else (1.8, 3.2), tassel(i / 5 + 0.5), facing="x")

# mat
p.bone("mieng", (0, 11.2, -4.35), "body")
p.plane("mieng", (0, 11.2, -4.39), (2.8, 1.9), smile, glow=True)
p.bone("float_mieng", (0, 11.2, -4.38), "body")
p.plane("float_mieng", (0, 11.0, -4.42), (2.8, 2.3), laugh, glow=True)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.2, 13.5, -4.35), "body")
    p.plane(f"eye_{n}", (s * 2.2, 13.45, -4.39), (2.5, 2.8), eye("#c4501c", "#ffc450", INK), glow=True)
    p.bone(f"lid_{n}", (s * 2.2, 13.5, -4.41), "body")
    p.plane(f"lid_{n}", (s * 2.2, 13.45, -4.44), (2.55, 2.85), lid(INK), glow=True)

# tay go
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 4.6, 11, -2), "body")
    around(a, (s * 6.1, 10.8, -2.4), (2.8, 1.2, 1.2), RED, wood, "wood")
    around(a, (s * 8.0, 10.4, -2.8), (1.7, 1.7, 1.7), GOLD, gold, "gold")
# den ong sao o tay phai
p.bone("sao_den", (-8.0, 10.4, -2.8), "arm_r")
around("sao_den", (-8.5, 14.0, -3.2), (0.45, 8.2, 0.45), "#c89444", wood, "wood")
p.plane("sao_den", (-10.0, 19.8, -3.3), (7.4, 7.4), star_lantern, glow=True)

# ---------------- den tho, den tron, trang, dom dom, phao hoa ----------------
p.bone("float_tho", (9.6, 17, -1), "root")
p.plane("float_tho", (9.6, 17, -1), (6, 6), rabbit_lantern, glow=True)
p.bone("float_trang", (8.5, 25.5, 4), "root")
p.plane("float_trang", (8.5, 25.5, 4), (6.4, 6.4), moon, glow=True)
p.bone("spin", (0, 11, 0), "root")
for i, (col, dark) in enumerate((("#ff5c48", "#a41c20"), ("#58d8a0", "#187c58"), ("#ff88c0", "#b02c70"))):
    a = TAU * i / 3 + 1.2
    x, y, z = 10.6 * math.cos(a), (7, 23, 8)[i], 10.6 * S(a)
    f = p.bone(f"float_den{i}", (x, y, z), "spin")
    fn = lambda d, t, W, H, col=col, dark=dark: (d.rectangle([0, 0, W, H], fill=col), d.line([(W // 2, 0), (W // 2, H)], fill=dark),
                                                d.line([(1, 0), (1, H)], fill=PAPER_L), d.line([(W - 2, 0), (W - 2, H)], fill=dark))
    around(f, (x, y, z), (2, 2.2, 2), col, fn, glow=True)
    around(f, (x, y + 1.35, z), (1.2, 0.5, 1.2), GOLD, gold, "gold")
    around(f, (x, y - 1.35, z), (1.2, 0.5, 1.2), GOLD, gold, "gold")
    p.plane(f, (x, y - 2.7, z), (0.9, 2.2), tassel(i / 3))
for i, (x, y, z) in enumerate(((-11, 22, 1), (11, 7, -5), (-9, 6, -7), (-8, 27, 3), (6, 27, -4))):
    f = p.bone(f"float_dom{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (2, 2), twinkle("#d8ff80" if i % 2 else "#fff0a0"), glow=True)
for i, (x, y, cols) in enumerate(((-10.5, 25, ((255, 110, 90, 255), (255, 220, 90, 255))), (11, 22, ((110, 230, 255, 255), (255, 255, 200, 255))),
                                  (0, 29.5, ((255, 130, 220, 255), (180, 255, 150, 255))))):
    f = p.bone(f"float_phao{i}", (x, y, 1), "root")
    p.plane(f, (x, y, 1), (7.5, 7.5), firework(cols, i / 3), glow=True)
p.bone("float_tim", (-10, 23, -4), "root")
p.plane("float_tim", (-10, 23, -4), (4.8, 4.2), heart, glow=True)
p.bone("float_zz", (-9, 19, -5), "root")
p.plane("float_zz", (-9, 19, -5), (5, 5), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    fast = 4 if anim in ("fly", "happy") else 2
    for b in ("root", "body", "mam", "mieng", "sao_den", "arm_l", "arm_r"):
        p.animate(anim, b, "rotation", still)
    for b in ("mam", "mieng", "sao_den", "arm_l", "arm_r", "float_mieng"):
        p.animate(anim, b, "position", still)
    p.animate(anim, "body", "position", lambda k, n=fast: (0, 0.8 * S(TAU * (n / 2) * k), 0))
    p.animate(anim, "body", "scale", lambda k: (1, 1, 1))
    p.animate(anim, "mieng", "scale", lambda k: SHOW)
    for name in ("float_mieng", "float_tim", "float_zz", "float_phao0", "float_phao1", "float_phao2"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    for i in range(5):
        p.animate(anim, f"tua{i}", "rotation", lambda k, i=i, n=fast: (0, 0, 22.5 * round(S(TAU * (n * k + i / 5)) * 0.7)))
    p.animate(anim, "spin", "rotation", lambda k, t=2 if anim in ("fly", "happy") else 1: (0, 360 * t * k, 0))
    for i in range(3):
        p.animate(anim, f"float_den{i}", "position", lambda k, i=i: (0, 1.2 * S(TAU * (2 * k + i / 3)), 0))
    p.animate(anim, "float_tho", "position", lambda k, n=fast: (0, 1.4 * abs(S(TAU * (n / 2) * k)), 0))
    p.animate(anim, "float_trang", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
# cho: lac lu dong dua, dua den ong sao qua lai
p.animate("idle", "body", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.32 else -22.5 if 0.38 < k < 0.5 else 0))
p.animate("idle", "arm_r", "rotation", lambda k: (0, 0, 22.5 * round(S(TAU * 2 * k))))
p.animate("idle", "sao_den", "rotation", lambda k: (0, 0, -22.5 * round(S(TAU * 2 * k))))
p.animate("idle", "float_mieng", "scale", lambda k: SHOW if 0.62 < k < 0.82 else HIDE)
p.animate("idle", "mieng", "scale", lambda k: HIDE if 0.62 < k < 0.82 else SHOW)
# di: nghieng ve truoc, tua bay ra sau
p.animate("fly", "body", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "body", "position", lambda k: (0, 1.3 * abs(S(TAU * 2 * k)), 0))
for i in range(5):
    p.animate("fly", f"tua{i}", "rotation", lambda k, i=i: (-45 if S(TAU * (4 * k + i / 5)) > 0 else -22.5, 0, 0))
p.animate("fly", "mam", "position", lambda k: (0, 0.5 * S(TAU * 2 * k), 0))
# vui: xoay mot vong khoe doan quan, phao hoa no, gio den ong sao
turn = lambda k: min(1.0, max(0.0, (k - 0.15) / 0.65))
p.animate("happy", "body", "position", lambda k: (0, 2.8 * S(math.pi * turn(k)) + 0.5 * abs(S(TAU * 4 * k)), 0))
p.animate("happy", "body", "rotation", lambda k: (0, 360 * turn(k), 0))
p.animate("happy", "arm_r", "position", lambda k: (0, 2.2 * abs(S(TAU * 3 * k)), 0))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, (22.5, 67.5)[int(k * 12) % 2]))
p.animate("happy", "float_mieng", "scale", lambda k: SHOW)
p.animate("happy", "mieng", "scale", lambda k: HIDE)
for i in range(3):
    p.animate("happy", f"float_phao{i}", "scale", pop(0.1 + 0.18 * i, 0.98))
# chao: gio tay trai vay, nghieng dau, tha tim
hi = lambda k: 0.1 < k < 0.9
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, (45, 90)[int(k * 12) % 2]) if hi(k) else (0, 0, 0))
p.animate("greet", "arm_l", "position", lambda k: (-0.4, 1.0, -0.4) if hi(k) else (0, 0, 0))
p.animate("greet", "body", "rotation", lambda k: (0, 0, 22.5 if 0.3 < k < 0.7 else 0))
p.animate("greet", "float_mieng", "scale", lambda k: SHOW if hi(k) else HIDE)
p.animate("greet", "mieng", "scale", lambda k: HIDE if hi(k) else SHOW)
p.animate("greet", "float_tim", "scale", pop(0.15, 0.9))
# ngu: ha xuong mam, nham mat, den quanh bay cham
p.animate("sleep", "body", "position", lambda k: (0, -3.0 + 0.2 * S(TAU * k), 0))
p.animate("sleep", "body", "rotation", lambda k: (0, 0, 0))
for i in range(5):
    p.animate("sleep", f"tua{i}", "scale", lambda k: (1, 0.45, 1))
    p.animate("sleep", f"tua{i}", "rotation", still)
p.animate("sleep", "arm_r", "rotation", lambda k: (0, 0, 22.5))
p.animate("sleep", "sao_den", "rotation", lambda k: (0, 0, 0))
for n in ("l", "r"):
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "spin", "rotation", lambda k: (0, 60 * S(TAU * k), 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "drop", "pop"
p.save()

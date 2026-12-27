"""Tau Ngam Tham Hiem (su thi): tau ngam do choi vang mup, ech thuyen truong lai tau sau o kinh tron lon,
vit con nhin qua o kinh ben, chan vit quay, kinh tiem vong ngo quanh, den pha roi, day bien co ruong bau va dan ca."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(110, "tau_ngam", "Tau Ngam Tham Hiem", "[su thi] phuong tien",
        "Tau ngam do choi vang mup: ech thuyen truong lai sau o kinh, vit con ngo ra, chan vit quay, den pha va ruong bau day bien")

INK = "#2c1c34"
Y, Y_L, Y_D, Y_DD = "#ffc928", "#ffe468", "#f0a81c", "#d8801c"
RED, RED_L, RED_D = "#e84438", "#ff7c60", "#a82838"
CREAM = "#fff4d8"
BRASS, BRASS_L, BRASS_D = "#d89438", "#ffe08c", "#8c541c"
G, G_L, G_D = "#64c448", "#a4e468", "#348838"


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def box(bone, c, sz, color, fn, up=None, down=None, rot=None, pivot=None, glow=False, north=None, south=None):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), south or fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), down or fn)}
    kw = {"rot": rot, "pivot": pivot or c} if rot else {}
    p.box(bone, c, sz, color, art=art, glow=glow, **kw)


# ---------------- son vo tau: mau theo do cao that ----------------
def hull_color(wy):
    if wy > 14.0:
        return Y_L
    if wy > 9.0:
        return Y
    if wy > 8.5:
        return CREAM
    if wy > 7.4:
        return RED
    if wy > 7.0:
        return CREAM
    return Y_D if wy > 6.0 else Y_DD


def hull(cy, h):
    def fn(d, t, W, H):
        for py in range(H):
            wy = cy + h / 2 - (py + 0.5) / H * h
            d.line([(0, py), (W - 1, py)], fill=hull_color(wy))
        for ry, col, hi in ((12.9, "#c87818", "#fff4a8"), (6.4, "#a85414", "#ffd050")):
            py = int((cy + h / 2 - ry) / h * H)
            if 0 < py < H - 1:
                for x in range(2, W - 1, 6):
                    d.point((x, py), fill=hi)
                    d.point((x + 1, py), fill=col)
                    d.point((x, py + 1), fill=col)
        d.line([(0, 0), (W, 0)], fill="#fff0a0" if cy + h / 2 > 9 else Y_D)
        if H > 8:
            d.line([(0, H - 1), (W, H - 1)], fill="#b86418")
        d.line([(0, 0), (0, H)], fill=(255, 236, 140) if cy > 9 else (240, 168, 40), width=1)
    return fn


def deck(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=Y_L)
    d.rectangle([1, 1, W - 2, H - 2], outline=Y_D)
    for x in range(3, W - 2, 5):
        d.point((x, 2), fill="#c87818")
        d.point((x, H - 3), fill="#c87818")
    for y in range(6, H - 4, 6):
        d.line([(3, y), (W - 4, y)], fill=Y)
        d.line([(3, y + 1), (W - 4, y + 1)], fill="#fff8b8")


def belly(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=Y_DD)
    d.line([(W // 2, 0), (W // 2, H)], fill="#a85414")
    for y in range(2, H, 5):
        d.line([(1, y), (W - 2, y)], fill="#e89424")


bo = p.bone("bo", (0, 10, 0), "root")
p.bone("than", (0, 10, 0), "bo")


def shell(c, sz, south=None):
    box("than", c, sz, Y, hull(c[1], sz[1]), up=deck, down=belly, south=south)


def hatch(d, t, W, H):
    hull(10, 8.6)(d, t, W, H)
    cx, cy = W / 2, H / 2 - 2
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=BRASS, outline=BRASS_D)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=Y_D, outline=BRASS_L)
    for i in range(8):
        a = TAU * i / 8
        d.point((cx + 9.5 * math.cos(a), cy + 9.5 * S(a)), fill=CREAM)


shell((0, 10, 0), (10.4, 6.2, 9.6))
shell((0, 9.98, 0), (9.0, 8.2, 10.0))
shell((0, 10.02, 0), (6.4, 9.6, 9.8))
shell((0, 10, -5.5), (8.8, 6.6, 1.2))
shell((0, 10, -5.48), (6.6, 8.6, 1.2))
shell((0, 10, 5.5), (8.0, 6.0, 1.4))
shell((0, 10, 5.48), (5.8, 7.8, 1.4), south=hatch)
shell((0, 10, 6.8), (4.6, 4.6, 1.4))


def brass(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BRASS)
    d.line([(0, 0), (W, 0)], fill=BRASS_L)
    d.line([(0, 0), (0, H)], fill=BRASS_L)
    d.line([(0, H - 1), (W, H - 1)], fill=BRASS_D)
    d.line([(W - 1, 0), (W - 1, H)], fill=BRASS_D)
    if min(W, H) >= 3:
        for i in range(max(1, max(W, H) // 7)):
            x = W // 2 if W <= H else 3 + i * 7
            y = 3 + i * 7 if W <= H else H // 2
            d.point((x, y), fill="#fff8d0")
            d.point((x + 1, y + 1), fill=BRASS_D)


box("than", (0, 10, 6.95 + 0.9), (1.7, 1.7, 1.0), BRASS, brass)


# ---------------- khung o kinh lon + buong lai ----------------
def ring_box(x, y, w, h):
    box("than", (x, y, -6.85), (w, h, 1.6), BRASS, brass)


ring_box(0, 13.45, 4.4, 0.9)
ring_box(0, 6.55, 4.4, 0.9)
ring_box(3.45, 10, 0.9, 4.4)
ring_box(-3.45, 10, 0.9, 4.4)
for sx in (1, -1):
    for sy in (1, -1):
        box("than", (sx * 2.62, 10 + sy * 2.62, -6.83), (1.45, 1.45, 1.5), BRASS, brass)


def cabin(d, t, img):
    d.polygon([(8, 0), (23, 0), (31, 8), (31, 23), (23, 31), (8, 31), (0, 23), (0, 8)], fill=(36, 100, 132, 255))
    d.polygon([(9, 2), (22, 2), (29, 9), (29, 14), (2, 14), (2, 9)], fill=(56, 140, 164, 255))
    for x, y, c in ((5, 9, (255, 100, 90)), (26, 9, (130, 240, 140)), (5, 15, (255, 220, 90))):
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=c + (255,), outline=(20, 56, 84, 255))
    d.ellipse([23, 13, 29, 19], fill=(232, 244, 240, 255), outline=(20, 56, 84, 255))
    d.line([(26, 16), (28, 14)], fill=(232, 68, 56, 255))


p.plane("than", (0, 10, -6.14), (6.4, 6.4), img_art(32, 32, cabin), glow=True)


# ---------------- ech thuyen truong ----------------
def frog_skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=G)
    d.line([(0, 0), (W, 0)], fill=G_L)
    if H > 4:
        d.line([(0, H - 1), (W, H - 1)], fill=G_D)
    for x, y in ((2, 3), (W - 3, 2), (1, H - 3)):
        d.point((x, y), fill=G_D)


def frog_face(d, t, W, H):
    frog_skin(d, t, W, H)
    d.rectangle([2, H - 5, W - 3, H - 1], fill="#d8f088")
    for x in (1, W - 5):
        d.ellipse([x, H - 7, x + 3, H - 5], fill="#ff8898")
    d.point((W // 2 - 2, 2), fill=G_D)
    d.point((W // 2 + 1, 2), fill=G_D)


ech = p.bone("ech", (0, 9.2, -6.6), "than")
box(ech, (0, 9.45, -6.75), (4.4, 2.5, 1.1), G, frog_skin, north=frog_face)
for s in (1, -1):
    box(ech, (s * 1.25, 11.05, -6.75), (1.8, 1.75, 1.0), G, frog_skin)

FZ = -7.3
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.25, 11.05, FZ - 0.04), ech)
    p.plane(f"eye_{n}", (s * 1.25, 11.05, FZ - 0.05), (1.55, 1.68), eye("#8c5418", "#ffc040", INK))
    p.bone(f"lid_{n}", (s * 1.25, 11.05, FZ - 0.08), ech)
    p.plane(f"lid_{n}", (s * 1.25, 11.0, FZ - 0.09), (1.6, 1.75), lid(INK))


def smile(d, t, img):
    d.line([(1, 1), (3, 3), (6, 4), (11, 4), (14, 3), (16, 1)], fill=(40, 84, 36, 255))


def grin(d, t, img):
    d.chord([1, -5, 12, 6], 0, 180, fill=(132, 36, 56, 255), outline=(40, 72, 36, 255))
    d.ellipse([4, 3, 9, 6], fill=(255, 120, 140, 255))


p.bone("mieng", (0, 9.4, FZ), ech)
p.plane("mieng", (0, 9.35, FZ - 0.04), (2.6, 0.9), img_art(18, 6, smile))
p.bone("mieng_ha", (0, 9.4, FZ), ech)
p.plane("mieng_ha", (0, 9.15, FZ - 0.06), (1.9, 1.1), img_art(14, 8, grin))


# mu thuy thu
def cap(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f8f8ff")
    d.rectangle([0, H - 3, W, H - 1], fill="#2c5cc0")


def badge(d, t, W, H):
    cap(d, t, W, H)
    d.rectangle([W // 2 - 1, 1, W // 2 + 1, 3], fill="#ffb820")


box(ech, (0, 12.0, -6.6), (1.7, 0.8, 1.0), "#f8f8ff", cap, north=badge)


def vest(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ff8424")
    d.polygon([(W // 2 - 4, 0), (W // 2 + 4, 0), (W // 2, 4)], fill="#d8f088")
    d.line([(W // 2, 4), (W // 2, H)], fill="#c85810")
    d.line([(0, H - 2), (W, H - 2)], fill="#fff4d8")


box(ech, (0, 7.75, -6.55), (3.4, 1.1, 0.8), "#ff8424", vest)


def wheel(d, t, img):
    c = 15.5
    for i in range(6):
        a = TAU * i / 6 + 0.25 * S(TAU * t)
        d.line([(c, 9), (c + 12 * math.cos(a), 9 + 7 * S(a))], fill=(140, 84, 28, 255), width=1)
    d.ellipse([c - 10, 3, c + 10, 15], outline=(168, 92, 32, 255), width=3)
    d.arc([c - 10, 3, c + 10, 15], 190, 350, fill=(255, 208, 112, 255), width=1)
    d.ellipse([c - 2, 7, c + 2, 11], fill=(255, 224, 140, 255), outline=(140, 84, 28, 255))


p.bone("volang", (0, 7.7, -7.3), "than")
p.plane("volang", (0, 7.75, -7.42), (4.0, 2.25), img_art(32, 18, wheel, True))


def hand(d, t, img):
    d.ellipse([1, 2, 8, 8], fill=(100, 196, 72, 255), outline=(40, 100, 44, 255))
    for x in (1, 4, 7):
        d.ellipse([x, 0, x + 2, 3], fill=(164, 228, 104, 255), outline=(40, 100, 44, 255))


for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"tay_{n}", (s * 1.7, 8.0, -7.5), ech)
    p.plane(f"tay_{n}", (s * 1.7, 8.05, -7.52), (1.2, 1.1), img_art(10, 9, hand))
p.bone("tay_vay", (2.0, 8.4, -7.6), ech)
p.plane("tay_vay", (2.45, 9.4, -7.62), (1.5, 1.4), img_art(10, 9, hand))


def glint(d, t, img):
    k = int(170 + 60 * S(TAU * t))
    d.arc([2, 2, 29, 29], 190, 250, fill=(255, 255, 255, k), width=2)
    d.arc([2, 2, 29, 29], 262, 274, fill=(255, 255, 255, k), width=2)
    d.arc([3, 3, 28, 28], 20, 60, fill=(200, 244, 255, 150), width=1)


p.plane("than", (0, 10, -7.72), (6.2, 6.2), img_art(32, 32, glint, True), glow=True)


# ---------------- o kinh ben: vit con + ca vang ----------------
def porthole(inner):
    def fn(d, t, img):
        d.ellipse([0, 0, 27, 27], fill=(216, 148, 56, 255), outline=(120, 68, 20, 255))
        d.arc([1, 1, 26, 26], 150, 300, fill=(255, 224, 140, 255), width=2)
        d.ellipse([4, 4, 23, 23], fill=(60, 156, 192, 255), outline=(92, 52, 20, 255))
        water = Image.new("RGBA", img.size)
        inner(ImageDraw.Draw(water), t)
        mask = Image.new("L", img.size)
        ImageDraw.Draw(mask).ellipse([5, 5, 22, 22], fill=255)
        img.paste(water, (0, 0), Image.composite(water.getchannel("A"), Image.new("L", img.size), mask))
        d.arc([6, 6, 21, 21], 195, 255, fill=(255, 255, 255, 255), width=1)
        for i in range(8):
            a = TAU * (i + 0.5) / 8
            d.point((13.5 + 11.5 * math.cos(a), 13.5 + 11.5 * S(a)), fill=(255, 248, 208, 255))
    return fn


def duck(d, t):
    b = round(S(TAU * t))
    d.ellipse([6, 17 + b, 21, 28 + b], fill=(255, 140, 40, 255))
    d.ellipse([7, 7 + b, 20, 19 + b], fill=(255, 232, 80, 255), outline=(200, 140, 24, 255))
    d.line([(13, 6 + b), (15, 8 + b)], fill=(200, 140, 24, 255))
    for x in (10, 16):
        d.rectangle([x, 11 + b, x + 1, 13 + b], fill=(44, 28, 52, 255))
    d.ellipse([11, 14 + b, 17, 17 + b], fill=(255, 120, 32, 255))


def bubbles(d, t):
    for i, (x, r) in enumerate(((9, 2), (16, 3), (12, 1), (19, 1))):
        y = 24 - ((t + i / 4) % 1) * 22
        d.ellipse([x - r, y - r, x + r, y + r], outline=(216, 248, 255, 255))
    d.polygon([(6, 23), (8, 15), (10, 19), (12, 23)], fill=(80, 180, 100, 255))
    d.polygon([(17, 23), (21, 17), (22, 23)], fill=(255, 120, 130, 255))


duck_hole = img_art(28, 28, porthole(duck), True)
bub_hole = img_art(28, 28, porthole(bubbles), True)
for s in (1, -1):
    p.plane("than", (s * 5.25, 11.1, -2.3), (3.7, 3.7), duck_hole, facing="x")
    p.plane("than", (s * 5.27, 11.1, 2.1), (3.2, 3.2), bub_hole, facing="x")


def plate(d, t, img):
    d.rounded_rectangle([0, 0, 29, 9], 3, fill=(255, 244, 216, 255), outline=(120, 68, 20, 255))
    # so 110 ve tay
    for x0 in (7, 12):
        d.line([(x0, 3), (x0 + 1, 2), (x0 + 1, 7)], fill=(168, 40, 56, 255))
    d.rectangle([18, 2, 22, 7], outline=(168, 40, 56, 255))
    for x in (3, 26):
        d.point((x, 4), fill=(168, 92, 32, 255))


number = img_art(30, 10, plate)
for s in (1, -1):
    p.plane("than", (s * 5.25, 8.0, 0.0), (3.6, 1.2), number, facing="x")


# ---------------- vay ben + vay duoi ----------------
def fin_paint(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=RED_L)
    d.line([(0, H - 1), (W, H - 1)], fill=RED_D)
    if W >= 6:
        for x in range(3, W - 1, 4):
            d.line([(x, 1), (x, H - 2)], fill=RED_D)


for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"vay_{n}", (s * 5.0, 7.3, 0.5), "than")
    box(f"vay_{n}", (s * 5.6, 7.0, 0.7), (1.4, 0.6, 3.2), RED, fin_paint)
    box(f"vay_{n}", (s * 6.7, 6.95, 1.4), (1.0, 0.5, 2.0), RED, fin_paint)


def tail_fin(flipv):
    def fn(d, t, img):
        d.polygon([(1, 23), (8, 4), (13, 1), (22, 1), (23, 6), (20, 23)], fill=(232, 68, 56, 255), outline=(132, 28, 48, 255))
        d.line([(9, 6), (13, 3), (20, 3)], fill=(255, 140, 112, 255))
        for x in (9, 14, 18):
            d.line([(x + 3, 7), (x - 1, 22)], fill=(180, 40, 56, 255))
        d.ellipse([12, 9, 17, 14], fill=(255, 244, 216, 255), outline=(132, 28, 48, 255))
        if flipv:
            img.paste(img.transpose(Image.FLIP_TOP_BOTTOM))
    return fn


# mat east: u tang theo -z, nen ve ben trai anh = phia duoi tau
def east_fin(flipv):
    base = tail_fin(flipv)

    def fn(d, t, img):
        base(d, t, img)
        img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


p.plane("than", (0, 14.6, 6.4), (3.8, 3.8), img_art(24, 24, east_fin(False)), facing="x")
p.plane("than", (0, 5.7, 6.4), (3.4, 3.0), img_art(24, 24, east_fin(True)), facing="x")
for s in (1, -1):
    box("than", (s * 4.4, 10.0, 6.4), (2.4, 0.55, 2.2), RED, fin_paint)


# ---------------- chan vit ----------------
def blades(spinning):
    def fn(d, t, img):
        c = 27.5
        base = t * TAU / 3 if spinning else 0.5
        for i in range(3):
            a = base + TAU * i / 3 - math.pi / 2
            pts = [(c + r * math.cos(a + da), c + r * S(a + da)) for r, da in
                   ((4, -0.5), (15, -0.55), (24, -0.3), (27, 0.05), (22, 0.38), (12, 0.45), (4, 0.5))]
            d.polygon(pts, fill=(236, 164, 56, 255), outline=(112, 64, 20, 255))
            d.line([(c + 7 * math.cos(a - 0.15), c + 7 * S(a - 0.15)), (c + 22 * math.cos(a - 0.12), c + 22 * S(a - 0.12))],
                   fill=(255, 232, 156, 255), width=2)
            if spinning:
                d.arc([3, 3, 52, 52], math.degrees(a) - 42, math.degrees(a) - 20, fill=(224, 248, 255, 200), width=2)
        d.ellipse([c - 6, c - 6, c + 6, c + 6], fill=(216, 148, 56, 255), outline=(112, 64, 20, 255))
        d.ellipse([c - 3, c - 4, c, c - 1], fill=(255, 240, 180, 255))
    return fn


p.bone("chanvit", (0, 10, 8.6), "than")
p.plane("chanvit", (0, 10, 8.55), (7.6, 7.6), img_art(56, 56, blades(True), True))
p.bone("chanvit_tinh", (0, 10, 8.6), "than")
p.plane("chanvit_tinh", (0, 10, 8.58), (7.4, 7.4), img_art(56, 56, blades(False)))


# ---------------- thap chi huy + kinh tiem vong ----------------
def tower(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=Y)
    d.line([(0, 0), (W, 0)], fill=Y_L)
    d.rectangle([0, H - 3, W, H - 1], fill=Y_D)
    for x in range(2, W - 2, 6):
        d.ellipse([x, 2, x + 3, 5], fill="#3c9cc0", outline=BRASS_D)
        d.point((x + 1, 3), fill="#ffffff")


def rim(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=RED_L)
    for x in range(1, W, 4):
        d.rectangle([x, H // 2, x + 1, H // 2], fill=CREAM)


def rim_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([1, 1, W - 2, H - 2], outline=RED_L)
    d.ellipse([W / 2 - 5, H / 2 - 2, W / 2 + 5, H / 2 + 8], fill=BRASS, outline=BRASS_D)
    d.line([(W / 2 - 3, H / 2 + 3), (W / 2 + 3, H / 2 + 3)], fill=BRASS_D)


box("than", (0, 15.6, 0.6), (4.8, 1.9, 4.2), Y, tower, up=deck)
box("than", (0, 15.58, 0.6), (3.6, 1.88, 5.6), Y, tower, up=deck)
box("than", (0, 16.8, 0.6), (4.2, 0.6, 5.0), RED, rim, up=rim_top)


def pipe(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8ca0b8")
    d.line([(0, 0), (0, H)], fill="#d8e8f4")
    d.line([(W - 1, 0), (W - 1, H)], fill="#546480")
    for y in range(2, H, 5):
        d.line([(0, y), (W, y)], fill=RED)


p.bone("kinh", (0, 17.0, 1.4), "than")
box("kinh", (0, 18.4, 1.4), (0.8, 2.8, 0.8), "#8ca0b8", pipe)
box("kinh", (0, 20.0, 0.9), (1.3, 1.2, 2.0), RED, rim)


def lens(d, t, img):
    d.ellipse([0, 0, 11, 11], fill=(96, 200, 255, 255), outline=(216, 148, 56, 255), width=2)
    d.rectangle([3, 3, 4, 4], fill=(255, 255, 255, 255))
    if (t * 2) % 1 < 0.3:
        d.point((7, 7), fill=(255, 255, 255, 255))


p.plane("kinh", (0, 20.0, -0.14), (1.2, 1.2), img_art(12, 12, lens, True), glow=True)

# ---------------- den pha ----------------
box("than", (0, 14.55, -4.4), (0.9, 0.8, 0.9), BRASS, brass)
box("than", (0, 15.85, -4.4), (2.2, 2.0, 1.8), RED, rim)


def lamp(d, t, img):
    k = 0.5 + 0.5 * S(TAU * t)
    d.ellipse([0, 0, 17, 17], fill=(216, 148, 56, 255), outline=(120, 68, 20, 255))
    d.ellipse([3, 3, 14, 14], fill=(255, 232, 120, 255))
    r = 3 + 1.5 * k
    d.ellipse([8.5 - r, 8.5 - r, 8.5 + r, 8.5 + r], fill=(255, 255, 224, 255))


def lamp_dim(d, t, img):
    d.ellipse([0, 0, 17, 17], fill=(216, 148, 56, 255), outline=(120, 68, 20, 255))
    d.ellipse([3, 3, 14, 14], fill=(84, 112, 156, 255))
    d.line([(6, 11), (11, 6)], fill=(156, 188, 224, 255))


p.bone("den", (0, 15.85, -5.35), "than")
p.plane("den", (0, 15.85, -5.36), (2.2, 2.2), img_art(18, 18, lamp, True), glow=True)
p.bone("den_tat", (0, 15.85, -5.35), "than")
p.plane("den_tat", (0, 15.85, -5.34), (2.15, 2.15), img_art(18, 18, lamp_dim))


def beam(d, t, img):
    k = 0.85 + 0.15 * S(TAU * t * 2)
    for x in range(48):
        u = x / 47
        half = 2 + 8.5 * u
        a = int(150 * (1 - u) ** 1.2 * k)
        d.line([(x, 11 - half), (x, 11 + half)], fill=(255, 244, 160, a))
        d.line([(x, 11 - half * 0.4), (x, 11 + half * 0.4)], fill=(255, 255, 232, min(255, int(a * 1.4))))
    for i in range(4):
        u = (t + i / 4) % 1
        x, y = 4 + 38 * u, 11 + (i - 1.5) * 3.6 * u
        d.line([(x - 1, y), (x + 1, y)], fill=(255, 255, 255, 220))
        d.line([(x, y - 1), (x, y + 1)], fill=(255, 255, 255, 220))


def beam_flip(d, t, img):
    beam(d, t, img)
    img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))


def beam_down(d, t, img):
    beam(d, t, img)
    img.paste(img.transpose(Image.ROTATE_90))


p.bone("tia", (0, 15.85, -5.4), "than")
p.plane("tia", (0, 15.85, -8.4), (6.0, 3.0), img_art(48, 22, beam_flip, True), facing="x", glow=True)


# ---------------- day bien ----------------
def sand(d, t, img):
    d.ellipse([1, 1, 78, 78], fill=(236, 204, 132, 255), outline=(176, 136, 84, 255))
    d.ellipse([4, 4, 75, 75], outline=(120, 204, 216, 255), width=3)
    for r, a0 in ((16, 20), (24, 200), (30, 90), (30, 300), (22, 340)):
        d.arc([39.5 - r, 39.5 - r, 39.5 + r, 39.5 + r], a0, a0 + 55, fill=(204, 164, 100, 255), width=2)
    for i in range(110):
        a, r = i * 2.39996, 34 * math.sqrt((i + 0.5) / 110)
        x, y = 39.5 + r * math.cos(a), 39.5 + r * S(a)
        d.point((x, y), fill=((255, 232, 176, 255), (196, 152, 92, 255), (255, 244, 208, 255))[i % 3])
    for x, y, c in ((24, 62, (255, 144, 160)), (58, 16, (168, 148, 240)), (14, 30, (255, 252, 240)), (62, 56, (255, 172, 88))):
        d.pieslice([x - 3, y - 3, x + 3, y + 3], 180, 360, fill=c + (255,), outline=(140, 96, 80, 255))


p.plane("root", (0, 0.2, 0), (17.5, 17.5), img_art(80, 80, sand), facing="y")


def stone(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#7c84a4")
    d.line([(0, 0), (W, 0)], fill="#b4bcd4")
    for i in range(max(1, W * H // 14)):
        x, y = (i * 17 + H * 3) % max(1, W), (i * 11 + W) % max(1, H)
        d.rectangle([x, y, x + 1, y + 1], fill=("#949cbc", "#5c6488")[i % 2])
    d.line([(0, H - 1), (W, H - 1)], fill="#505878")


def mossy(d, t, W, H):
    stone(d, t, W, H)
    d.ellipse([1, 1, W * 0.7, H * 0.7], fill="#5cb878")
    d.ellipse([3, 2, W * 0.4, H * 0.4], fill="#94dc88")


box("root", (0.4, 1.0, 1.6), (5.6, 1.6, 4.6), "#7c84a4", stone, up=mossy)
box("root", (-0.6, 2.2, 2.0), (3.2, 1.0, 2.8), "#7c84a4", stone, up=mossy)
box("root", (-6.0, 0.9, 1.8), (2.6, 1.4, 2.6), "#7c84a4", stone, up=mossy)
box("root", (6.0, 0.8, 2.8), (2.2, 1.2, 2.2), "#7c84a4", stone, up=mossy)


# ruong bau
def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#a8602c")
    for y in range(2, H, 3):
        d.line([(0, y), (W, y)], fill="#7c4020")
    d.line([(0, 0), (W, 0)], fill="#d08c48")
    for x in (1, W - 3):
        d.rectangle([x, 0, x + 1, H], fill=BRASS)
        d.point((x, 1), fill=BRASS_L)


def chest_front(d, t, W, H):
    wood(d, t, W, H)
    d.rectangle([W // 2 - 2, 0, W // 2 + 1, 3], fill=BRASS_L, outline=BRASS_D)
    d.point((W // 2 - 1, 2), fill=INK)


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffc428")
    for i in range(max(2, W * H // 7)):
        x, y = (i * 7 + i * i) % max(1, W), (i * 5) % max(1, H)
        d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=("#ffe878", "#e89418", "#fff8c0")[i % 3])
    k = int(t * 8) % 4
    d.point(((k * 5 + 2) % max(1, W), (k * 3) % max(1, H)), fill="#ffffff")


gold.animated = True
CX, CZ = 5.3, -4.3
box("root", (CX, 1.2, CZ), (3.4, 2.0, 2.4), "#a8602c", wood, north=chest_front)
box("root", (CX, 2.35, CZ), (2.8, 0.5, 1.8), "#ffc428", gold)
p.bone("nap_ruong", (CX, 2.3, CZ + 1.2), "root")
box("nap_ruong", (CX, 3.35, CZ + 1.25), (3.5, 2.2, 0.7), "#a8602c", wood)


def pearl_gems(d, t, img):
    for x, y, c in ((5, 8, (255, 80, 120)), (13, 6, (80, 220, 255)), (19, 9, (120, 240, 140))):
        d.polygon([(x, y - 3), (x + 3, y), (x, y + 3), (x - 3, y)], fill=c + (255,), outline=(90, 40, 80, 255))
        d.point((x - 1, y - 1), fill=(255, 255, 255, 255))
    if (t * 2) % 1 < 0.5:
        d.line([(9, 0), (9, 4)], fill=(255, 255, 220, 255))
        d.line([(7, 2), (11, 2)], fill=(255, 255, 220, 255))


p.plane("root", (CX, 3.0, CZ - 0.8), (2.6, 1.3), img_art(24, 12, pearl_gems, True), glow=True)


def coins(d, t, img):
    for x, y in ((4, 9), (9, 11), (15, 9), (20, 11), (12, 7)):
        d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=(255, 200, 48, 255), outline=(180, 112, 24, 255))
        d.point((x - 1, y - 1), fill=(255, 250, 200, 255))


p.plane("root", (3.2, 0.36, -6.0), (3.2, 2.0), img_art(24, 15, coins), facing="y")


def coral(main, hi, dark):
    def fn(d, t, img):
        for line, w in ((((12, 27), (12, 14), (6, 8), (5, 3)), 4), (((12, 18), (18, 12), (18, 5)), 3), (((7, 9), (2, 9)), 3),
                        (((12, 14), (13, 6), (11, 2)), 3), (((18, 11), (22, 8)), 3)):
            d.line(line, fill=dark, width=w + 2, joint="curve")
        for line, w in ((((12, 27), (12, 14), (6, 8), (5, 3)), 4), (((12, 18), (18, 12), (18, 5)), 3), (((7, 9), (2, 9)), 3),
                        (((12, 14), (13, 6), (11, 2)), 3), (((18, 11), (22, 8)), 3)):
            d.line(line, fill=main, width=w, joint="curve")
        for x, y in ((5, 3), (18, 5), (2, 9), (11, 2), (22, 8)):
            d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=hi)
    return fn


pink = img_art(24, 28, coral((255, 108, 140, 255), (255, 200, 212, 255), (156, 40, 88, 255)))
purple = img_art(24, 28, coral((164, 116, 232, 255), (224, 204, 255, 255), (88, 52, 140, 255)))
for facing in ("z", "x"):
    p.plane("root", (-6.0, 3.9, 1.8), (3.8, 4.6), pink, facing=facing)
    p.plane("root", (6.1, 3.2, 2.8), (3.0, 3.6), purple, facing=facing)


def weed(phase):
    def fn(d, t, img):
        for base, hgt, col, off in ((5, 38, (52, 152, 96, 255), 0), (11, 28, (108, 200, 108, 255), 0.3), (15, 20, (60, 168, 120, 255), 0.6)):
            pts = [(base + 2.6 * S(TAU * (t + off + phase) + i * 0.8) * i / 8, 39 - hgt * i / 8) for i in range(9)]
            d.line(pts, fill=col, width=3, joint="curve")
            for x, y in pts[2::2]:
                d.ellipse([x, y - 1, x + 3, y + 2], fill=col)
    return fn


for x, z, ph in ((-3.6, 6.4, 0.0), (3.2, 6.8, 0.5)):
    p.plane("root", (x, 3.4, z), (2.9, 6.4), img_art(20, 40, weed(ph), True))


def starfish(d, t, img):
    pts = []
    for i in range(10):
        a, r = TAU * i / 10 - math.pi / 2, 11 if i % 2 == 0 else 5
        pts.append((11.5 + r * math.cos(a), 11.5 + r * S(a)))
    d.polygon(pts, fill=(255, 132, 60, 255), outline=(168, 64, 32, 255))
    for i in range(5):
        a = TAU * i / 5 - math.pi / 2
        for r in (3, 6):
            d.point((11.5 + r * math.cos(a), 11.5 + r * S(a)), fill=(255, 224, 144, 255))
    d.point((10, 11), fill=(60, 24, 40, 255))
    d.point((13, 11), fill=(60, 24, 40, 255))


p.plane("root", (-3.4, 0.4, -5.6), (3.2, 3.2), img_art(24, 24, starfish), facing="y")


def clam(d, t, img):
    for i in range(5):
        d.pieslice([1, 1, 22, 26], 200 + i * 28, 228 + i * 28, fill=(255, 168, 188, 255) if i % 2 else (255, 204, 216, 255),
                   outline=(168, 72, 112, 255))
    d.ellipse([3, 11, 20, 17], fill=(240, 136, 164, 255), outline=(168, 72, 112, 255))
    d.ellipse([8, 8, 15, 15], fill=(248, 248, 255, 255), outline=(150, 150, 200, 255))
    d.point((10, 10), fill=(255, 255, 255, 255))


p.plane("root", (-6.0, 1.5, -3.4), (2.8, 2.3), img_art(24, 20, clam))


# ---------------- dan ca boi vong quanh ----------------
def fish(body, stripe, flip):
    def fn(d, t, img):
        w = round(2 * S(TAU * t * 2))
        d.polygon([(19, 9), (27, 3 + w), (25, 9), (27, 15 + w)], fill=stripe, outline=(60, 36, 72, 255))
        d.ellipse([1, 3, 21, 15], fill=body, outline=(60, 36, 72, 255))
        d.polygon([(9, 4), (15, 0), (16, 4)], fill=stripe)
        for x in (10, 15):
            d.line([(x, 4), (x, 14)], fill=stripe, width=2)
        d.ellipse([3, 6, 7, 10], fill=(255, 255, 255, 255))
        d.rectangle([4, 7, 5, 9], fill=(30, 20, 44, 255))
        d.point((2, 11), fill=(60, 36, 72, 255))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


# mat truoc (-z) nhin tu ngoai vong; k tang thi ca boi ve phia dau ca
FISH = (("float_ca0", 3.6, -9.2, (255, 140, 56, 255), (255, 248, 232, 255), 3.4),
        ("float_ca1", 4.8, 9.2, (80, 184, 255, 255), (255, 232, 100, 255), 2.8),
        ("float_ca2", 15.6, 9.0, (255, 112, 156, 255), (255, 214, 226, 255), 2.4))
for name, y, z, col, st, w in FISH:
    p.bone(name, (0, y, 0), "root")
    p.plane(name, (0, y, z), (w, w * 0.66), img_art(28, 18, fish(col, st, z > 0), True))


# ---------------- hieu ung theo trang thai ----------------
def wake(d, t, img):
    for i in range(9):
        u = (t + i / 9) % 1
        x = 8 + 6 * S(i * 2.3) * u + 16 * u * (1 if i % 2 else -1) * 0.4 + 12
        y = 38 - 34 * u
        r = 1 + 3.2 * S(math.pi * min(1, u * 1.1)) * (0.6 + (i % 3) * 0.25)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(196, 240, 255, 110), outline=(236, 252, 255, int(255 * (1 - u * 0.5))))
        d.point((x - r / 2, y - r / 2), fill=(255, 255, 255, 255))


p.bone("float_bot", (0, 13.6, 9.2), "bo")
p.plane("float_bot", (0, 13.6, 9.2), (4.6, 6.0), img_art(40, 40, wake, True), facing="x", glow=True)


def party(d, t, img):
    for i, (cx, cy, col) in enumerate(((16, 24, (255, 112, 144)), (80, 18, (255, 224, 96)), (84, 56, (120, 232, 200)), (12, 58, (168, 148, 255)))):
        u = (t * 2 + i * 0.27) % 1
        r = 4 + 11 * u
        for j in range(8):
            a = TAU * j / 8
            x, y = cx + r * math.cos(a), cy + r * S(a)
            if j % 2:
                d.ellipse([x - 2, y - 2, x + 2, y + 2], outline=col + (255,))
            else:
                d.line([(cx + r * 0.6 * math.cos(a), cy + r * 0.6 * S(a)), (x, y)], fill=col + (255,), width=2)


p.bone("float_phao", (0, 14, -2), "root")
p.plane("float_phao", (0, 14.0, -2.0), (23, 19), img_art(96, 80, party, True), glow=True)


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


def jelly(d, t, img):
    k = S(TAU * t)
    for i, x in enumerate((7, 11, 15)):
        pts = [(x + 2 * S(TAU * t + j * 1.3 + i), 13 + j * 3) for j in range(5)]
        d.line(pts, fill=(216, 176, 255, 230), width=1)
    d.chord([3 - k, 2, 19 + k, 20], 180, 360, fill=(196, 152, 255, 235), outline=(244, 228, 255, 255))
    for x in (8, 14):
        d.line([(x - 1, 8), (x, 9), (x + 1, 8)], fill=(76, 44, 120, 255))
    d.point((7, 5), fill=(255, 255, 255, 255))


p.bone("float_tim", (-6.4, 15.4, -5), "root")
p.plane("float_tim", (-6.4, 15.4, -5), (4.4, 3.8), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-5.6, 16.0, -5), "root")
p.plane("float_zz", (-5.6, 16.0, -5), (4.2, 4.2), img_art(18, 18, zzz, True), glow=True)
p.bone("float_sua", (6.8, 15.6, -2), "root")
p.plane("float_sua", (6.8, 15.6, -2), (3.8, 4.6), img_art(22, 27, jelly, True), glow=True)
for i, c in enumerate(((-7.0, 17.6, 0), (6.0, 19.6, 1))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.5, 1.5), twinkle(("#d8f8ff", "#fff2a8")[i]), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


def blink(anim, on, eyes=("l", "r")):
    for n in eyes:
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "mieng_ha", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


def school(anim, turns):
    for i, (name, *_) in enumerate(FISH):
        off = (20, 25, 205)[i]
        p.animate(anim, name, "rotation", lambda k, o=off: (0, o + 360 * turns * k, 0))
        p.animate(anim, name, "position", lambda k, i=i: (0, 0.5 * S(TAU * (2 * k + i / 3)), 0))


BONES = ("root", "bo", "than", "body", "ech", "volang", "kinh", "vay_l", "vay_r", "tia", "nap_ruong")
EXTRA = ("float_bot", "float_phao", "float_tim", "float_zz", "float_sua")

for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "tay_vay", "scale", lambda k: HIDE)
    p.animate(anim, "den_tat", "scale", lambda k: HIDE)
    p.animate(anim, "chanvit_tinh", "scale", lambda k: HIDE)
    for i in range(2):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 2)), 0))

# cho: tau bap benh, ech ngo trai phai, kinh tiem vong xoay, chop mat
glance = lambda k: win(k, 0.12, 0.4) - win(k, 0.56, 0.84)
p.animate("idle", "bo", "position", lambda k: (0, 0.6 * S(TAU * k), 0))
p.animate("idle", "kinh", "rotation", lambda k: (0, 67.5 * glance(k), 0))
p.animate("idle", "ech", "position", lambda k: (0.22 * glance(k), 0.12 * abs(S(TAU * 2 * k)), 0))
p.animate("idle", "vay_l", "rotation", lambda k: (0, 0, 22.5 if S(TAU * 2 * k) > 0.7 else 0))
p.animate("idle", "vay_r", "rotation", lambda k: (0, 0, -22.5 if S(TAU * 2 * k) > 0.7 else 0))
blink("idle", lambda k: 0.2 < k < 0.24 or 0.74 < k < 0.77)
talk("idle", lambda k: 0.45 < k < 0.56)
school("idle", 1)

# di chuyen: chui len lan xuong, vay quat, bong bong phia sau
p.animate("fly", "bo", "position", lambda k: (0, 1.0 + 0.9 * S(TAU * k), 0))
p.animate("fly", "bo", "rotation", lambda k: (22.5 if math.cos(TAU * k) < -0.5 else (-22.5 if math.cos(TAU * k) > 0.5 else 0), 0, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"vay_{n}", "rotation", lambda k, s=s: (0, 0, s * (22.5 if S(TAU * 2 * k) > 0 else -22.5)))
p.animate("fly", "float_bot", "scale", lambda k: SHOW)
blink("fly", lambda k: False)
talk("fly", lambda k: True)
school("fly", 1)

# vui: nhay len xoay mot vong, ruong bat nap, phao bong bong, ech vay tay cuoi
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.82)))
p.animate("happy", "bo", "position", lambda k: (0, 3.2 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.22) / 0.52)), 0))
p.animate("happy", "nap_ruong", "rotation", lambda k: (45 * win(k, 0.05, 0.98), 0, 0))
p.animate("happy", "kinh", "rotation", lambda k: (0, 720 * k, 0))
p.animate("happy", "ech", "position", lambda k: (0, 0.3 * abs(S(TAU * 3 * k)), 0))
blink("happy", lambda k: 0.1 < k < 0.9)
talk("happy", lambda k: True)
p.animate("happy", "tay_vay", "scale", lambda k: SHOW)
p.animate("happy", "tay_l", "scale", lambda k: HIDE)
p.animate("happy", "tay_vay", "position", lambda k: (-0.35 if int(k * 10) % 2 else 0.1, 0, 0))
p.animate("happy", "float_phao", "scale", pop(0.12, 0.98))
p.animate("happy", "float_tim", "scale", pop(0.25, 0.95))
school("happy", 1)

# chao: chop den pha, kinh tiem vong quay ra, ech vay tay + nhay mat
wave = lambda k: 0.22 < k < 0.94
p.animate("greet", "bo", "position", lambda k: (0, 1.0 * S(math.pi * k), 0))
p.animate("greet", "den", "scale", lambda k: HIDE if k < 0.24 and int(k * 25) % 2 else SHOW)
p.animate("greet", "den_tat", "scale", lambda k: SHOW if k < 0.24 and int(k * 25) % 2 else HIDE)
p.animate("greet", "tia", "scale", lambda k: HIDE if k < 0.24 and int(k * 25) % 2 else SHOW)
p.animate("greet", "kinh", "rotation", lambda k: (0, 45 * S(TAU * 2 * k), 0))
p.animate("greet", "tay_vay", "scale", lambda k: SHOW if wave(k) else HIDE)
p.animate("greet", "tay_l", "scale", lambda k: HIDE if wave(k) else SHOW)
p.animate("greet", "tay_vay", "position", lambda k: (-0.4 if int(k * 12) % 2 else 0.15, 0, 0))
blink("greet", lambda k: False, ("r",))
blink("greet", lambda k: 0.45 < k < 0.8, ("l",))
talk("greet", wave)
p.animate("greet", "float_tim", "scale", pop(0.4, 0.96))
school("greet", 1)

# ngu: ha sat day, tat den va chan vit, ech ngu, sua phat sang lam den ngu
p.animate("sleep", "bo", "position", lambda k: (0, -1.7 + 0.25 * S(TAU * k), 0))
p.animate("sleep", "kinh", "position", lambda k: (0, -1.3, 0))
p.animate("sleep", "ech", "position", lambda k: (0, -0.2 + 0.08 * S(TAU * k), 0))
p.animate("sleep", "den", "scale", lambda k: HIDE)
p.animate("sleep", "den_tat", "scale", lambda k: SHOW)
p.animate("sleep", "tia", "scale", lambda k: HIDE)
p.animate("sleep", "chanvit", "scale", lambda k: HIDE)
p.animate("sleep", "chanvit_tinh", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_sua", "scale", lambda k: SHOW)
p.animate("sleep", "float_sua", "position", lambda k: (0, 0.7 * S(TAU * k), 0))
blink("sleep", lambda k: True)
talk("sleep", lambda k: False)
school("sleep", 0)

p.spawn_style, p.despawn_style = "rise", "comet"
p.save()

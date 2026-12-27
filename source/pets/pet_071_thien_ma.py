"""Thien Ma Cuc Quang (huyen thoai): ngua than trang co canh long vu lon, bom va duoi mau cuc quang chay,
yem sao xanh vien vang, mong vang, vong chom sao quay quanh va may ngu sac duoi chan."""
import colorsys, math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, cloud, feather

p = Pet(71, "thien_ma", "Thien Ma Cuc Quang", "[huyen thoai] thu",
        "Thien ma canh trang, bom duoi cuc quang chay mau, phi tren may ngu sac giua vong chom sao")

COAT, COAT_L, COAT_D = "#54489c", "#8474cc", "#3c3280"
GOLD, GOLD_L, GOLD_D = "#ffc840", "#fff09c", "#c8841c"
NAVY = "#2c2c84"
PAL = ((84, 148, 255), (140, 108, 255), (240, 116, 216), (255, 176, 196), (96, 224, 228))


def mix(u):
    u = (u % 1) * len(PAL)
    i, f = int(u), u - int(u)
    a, b = PAL[i % len(PAL)], PAL[(i + 1) % len(PAL)]
    return tuple(round(a[j] + (b[j] - a[j]) * f) for j in range(3)) + (255,)


def aurora(offset):
    def fn(d, t, W, H):
        for y in range(H):
            d.line([(0, y), (W, y)], fill=mix(offset + y / max(8, H) * 0.45 - t))
        for x in range(2, W - 1, 4):
            d.line([(x, (x * 3) % max(1, H)), (x, (x * 3) % max(1, H) + 2)], fill=(232, 224, 255, 255))
        for i in range(max(1, W * H // 120)):
            x, y = (i * 13 + 3) % max(1, W), (i * 29 + 5) % max(1, H)
            if (t * 3 + i * 0.37) % 1 < 0.4:
                d.point((x, y), fill=(255, 255, 255, 255))
    fn.animated = True
    return fn


def coat(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=COAT)
    d.line([(0, 0), (W, 0)], fill=COAT_L)
    for x in range(3, W - 1, 6):
        d.point((x, 2 + (x * 5) % max(1, H - 3)), fill=COAT_D)
    for i in range(W * H // 110):  # chom sao tren long
        x, y = 1 + (i * 17 + W) % max(1, W - 2), 1 + (i * 11 + H * 3) % max(1, H - 2)
        on = (t * 2 + i * 0.29) % 1 < 0.5
        d.point((x, y), fill="#ffffff" if on else "#a8b4ff")
        if i % 3 == 0 and on:
            for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                d.point(q, fill="#a8b4ff")


coat.animated = True


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    if min(W, H) >= 4:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        x = int((t * 2 % 1) * (W + H + 12)) - H - 6
        d.line([(x, H), (x + H, 0)], fill=GOLD_L, width=2)


gold.animated = True


def saddle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=NAVY)
    if min(W, H) < 6:
        return
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD)
    d.rectangle([2, 2, W - 3, H - 3], outline="#5858c8")
    cx, cy = W // 2, H // 2
    d.polygon([(cx, cy - 4), (cx + 1, cy - 1), (cx + 4, cy), (cx + 1, cy + 1), (cx, cy + 4), (cx - 1, cy + 1), (cx - 4, cy), (cx - 1, cy - 1)], fill=GOLD_L)
    for i, (x, y) in enumerate(((4, 4), (W - 5, H - 5), (W - 6, 5), (5, H - 6))):
        d.point((x, y), fill="#ffffff" if (t * 2 + i / 4) % 1 < 0.5 else "#8888e0")


saddle.animated = True


def block(bone, c, sz, color, fn, up=None, rot=None, pivot=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), fn), "south": draw(*px(w, h), fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    kw = {}
    if rot:
        kw = {"rot": rot, "pivot": pivot or c}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow, **kw)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def mane(bone, c, sz, off, ang=0):
    block(bone, c, sz, "#9c7cf8", aurora(off), rot=(ang, 0, 0) if ang else None, glow=True)


p.bone("bo", (0, 9.0, 1.0), "root")
p.bone("than", (0, 8.5, 4.0), "bo")

# ---------------- than ----------------
block("than", (0, 9.4, 1.0), (5.4, 5.0, 8.6), COAT, coat)
block("than", (0, 9.3, 1.0), (6.4, 3.8, 7.4), COAT, coat)
block("than", (0, 9.5, 1.0), (4.4, 5.8, 7.6), COAT, coat)
block("than", (0, 9.6, -2.9), (5.0, 4.4, 1.4), COAT, coat)
# yem sao va dai bung
block("than", (0, 9.6, 1.4), (6.7, 3.4, 3.8), NAVY, saddle)
block("than", (0, 12.45, 1.4), (4.6, 0.4, 3.8), NAVY, saddle)
block("than", (0, 7.0, 1.4), (5.2, 0.6, 1.2), GOLD, gold)
for s in (1, -1):
    p.plane("than", (s * 3.45, 7.0, 1.4), (3.4, 2.0), img_art(17, 10, lambda d, t, img: [
        d.line([(x, 0), (x, 6 + (x % 4) // 2 * 2)], fill=(255, 200, 64, 255) if x % 4 else (255, 240, 156, 255)) for x in range(1, 17, 2)]), facing="x")


def gem(d, t, img):
    d.polygon([(6, 0), (11, 5), (6, 12), (1, 5)], fill=(96, 224, 228, 255), outline=(200, 132, 28, 255))
    d.polygon([(6, 2), (8, 5), (6, 5), (4, 5)], fill=(236, 255, 255, 255))
    k = int(t * 12) % 6
    d.point((3 + k, 7 - k % 3), fill=(255, 255, 255, 255))


block("than", (0, 9.3, -3.55), (5.2, 0.8, 0.4), GOLD, gold)
p.plane("than", (0, 8.8, -3.85), (2.0, 2.3), img_art(13, 14, gem, True), glow=True)

# co
block("than", (0, 12.4, -2.7), (3.2, 3.2, 3.2), COAT, coat, rot=(22.5, 0, 0))
block("than", (0, 14.2, -3.4), (3.0, 2.8, 2.8), COAT, coat)

# ---------------- dau ----------------
p.bone("head", (0, 14.8, -3.6), "than")
for y, z, sz in ((17.4, -4.4, (5.8, 4.8, 4.6)), (17.3, -4.4, (6.6, 3.2, 3.6)), (17.5, -4.4, (4.6, 5.8, 3.8)), (17.3, -4.4, (5.2, 4.0, 5.0))):
    block("head", (0, y, z), sz, COAT, coat)


def muzzle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f8d8ec")
    d.line([(0, 0), (W, 0)], fill="#fff0fa")


block("head", (0, 15.6, -7.2), (3.6, 2.4, 2.2), "#f8d8ec", muzzle)
block("head", (0, 15.6, -7.1), (4.2, 1.7, 1.8), "#f8d8ec", muzzle)
FZ = -6.95


def mask(d, t, img):
    fill, rim = (244, 240, 255, 255), (176, 164, 232, 255)
    for box in ([0, 3, 19, 25], [19, 3, 38, 25], [8, 8, 30, 31]):
        d.ellipse(box, fill=rim)
    for box in ([1, 4, 18, 24], [20, 4, 37, 24], [9, 9, 29, 30]):
        d.ellipse(box, fill=fill)
    d.polygon([(16, 2), (22, 2), (20, 14), (18, 14)], fill=fill)


p.plane("head", (0, 17.45, FZ - 0.01), (5.4, 4.4), img_art(39, 32, mask))
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.55, 17.9, FZ - 0.03), "head")
    p.plane(f"eye_{n}", (s * 1.55, 17.9, FZ - 0.07), (1.9, 2.3), eye("#5840d8", "#80e8ff", "#20103c"), glow=True)
    p.bone(f"lid_{n}", (s * 1.55, 17.9, FZ - 0.09), "head")
    p.plane(f"lid_{n}", (s * 1.55, 17.9, FZ - 0.12), (2.0, 2.35), lid("#20103c"))


def blush(d, t, img):
    d.ellipse([0, 0, 7, 4], fill=(255, 128, 180, 225))
    d.point((2, 1), fill=(255, 210, 232, 255))


for s in (1, -1):
    p.plane("head", (s * 2.5, 16.6, FZ - 0.05), (1.2, 0.8), img_art(8, 5, blush))
p.plane("head", (0, 16.2, -8.34), (2.4, 0.6), img_art(16, 4, lambda d, t, img: [d.ellipse([x, 0, x + 1, 2], fill=(160, 72, 132, 255)) for x in (3, 11)]))
p.bone("mieng", (0, 15.0, -8.32), "head")
p.plane("mieng", (0, 15.05, -8.34), (1.8, 0.7), img_art(12, 5, lambda d, t, img: d.line([(1, 0), (4, 2), (7, 2), (10, 0)], fill=(120, 40, 96, 255))))
p.bone("float_mieng", (0, 15.0, -8.34), "head")
p.plane("float_mieng", (0, 14.95, -8.38), (1.8, 1.3), img_art(12, 9, lambda d, t, img: (
    d.chord([0, -4, 11, 8], 0, 180, fill=(132, 32, 80, 255), outline=(120, 40, 96, 255)), d.ellipse([3, 5, 8, 7], fill=(255, 140, 176, 255)))))


def star_mark(d, t, img):
    k = 1 + abs(S(TAU * t * 2))
    c = 7
    d.polygon([(c, 0), (c + 2, c - 2), (c + 7, c), (c + 2, c + 2), (c, c + 7), (c - 2, c + 2), (c - 7, c), (c - 2, c - 2)], fill=(255, 200, 64, 255), outline=(200, 120, 24, 255))
    d.ellipse([c - k, c - k, c + k, c + k], fill=(255, 252, 220, 255))


p.plane("head", (0, 19.3, -6.95), (1.8, 1.8), img_art(15, 15, star_mark, True), glow=True)

# tai
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"ear_{n}", (s * 2.1, 19.8, -3.8), "head")
    block(b, (s * 2.2, 20.6, -3.8), (1.4, 1.8, 1.0), COAT, coat)
    block(b, (s * 2.4, 21.8, -3.8), (0.8, 0.9, 0.8), COAT, coat)
    p.plane(b, (s * 2.2, 20.6, -4.33), (0.9, 1.5), img_art(6, 10, lambda d, t, img: d.polygon([(2, 0), (3, 0), (5, 9), (0, 9)], fill=(255, 152, 208, 255))))

# bom: mai tren tran, chom sau dau, doc co
mane("head", (0.6, 20.3, -6.0), (2.4, 1.1, 2.0), 0.1)
mane("head", (1.7, 19.6, -6.5), (1.3, 1.6, 0.9), 0.3)
mane("head", (0, 20.7, -4.4), (2.0, 1.2, 3.2), 0.0)
mane("head", (0, 19.9, -2.3), (2.4, 2.0, 2.0), 0.2)
for i, (y, z, sz) in enumerate(((17.8, -1.4, (2.0, 3.2, 1.8)), (15.2, -1.2, (1.8, 3.0, 1.8)), (13.0, -0.8, (1.5, 2.6, 1.8)))):
    f = p.bone(f"float_bom{i}", (0, y, z), "than")
    mane(f, (0, y, z), sz, 0.3 + 0.2 * i)


def flow(side):
    """Ba lon bom manh bay ra hai ben co."""
    def fn(d, t, img):
        for k, (y0, ln, dy) in enumerate(((5, 30, 4), (15, 38, 11), (25, 28, 16))):
            for x in range(ln):
                u = x / ln
                y = y0 + dy * u * u + 3.4 * S(TAU * (u * 1.3 - t + k / 3)) * u
                half = 2.4 * (1 - u) ** 0.7 + 0.4
                d.line([(x, y - half), (x, y + half)], fill=mix(0.2 * k + u * 0.55 - t))
                d.point((x, y - half), fill=(240, 232, 255, 255))
            tip = (ln + 2, y0 + dy + 3.4 * S(TAU * (1.3 - t + k / 3)))
            d.point(tip, fill=(255, 255, 255, 255))
        if side < 0:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "0"), (-1, "1")):
    # nhin tu truoc: +x nam ben trai anh
    f = p.bone(f"float_lon{n}", (s * 1.0, 17.0, -0.9), "head")
    p.plane(f, (s * 4.6, 14.6, -0.8), (7.6, 8.4), img_art(42, 46, flow(s), True), glow=True)

# ---------------- duoi ----------------
p.bone("tail", (0, 10.8, 5.2), "than")
for c, sz, off in (((0, 11.0, 6.0), (1.8, 1.8, 2.0), 0.0), ((0, 10.6, 7.6), (2.4, 2.6, 2.0), 0.15), ((0, 9.2, 8.8), (2.8, 3.2, 1.8), 0.3),
                   ((0, 7.0, 9.3), (2.4, 2.8, 1.6), 0.45), ((0, 5.0, 9.0), (1.6, 2.2, 1.3), 0.6), ((0, 3.6, 8.4), (0.9, 1.4, 0.9), 0.75)):
    mane("tail", c, sz, off)


def tail_side(d, t, img):
    for k in range(4):
        for i in range(40):
            u = i / 40
            x = 1 + 34 * u
            y = 6 + 4 * k + (16 + 3 * k) * u * u + 2.5 * S(TAU * (u - t + k / 4)) * u
            h = 3.0 * (1 - u) + 0.5
            d.line([(x, y - h), (x, y + h)], fill=mix(0.2 * k + u * 0.4 - t))


for x in (1.5, -1.5):
    p.plane("tail", (x, 8.0, 9.6), (8.0, 9.0), img_art(40, 46, tail_side, True), glow=True, facing="x")

# ---------------- chan ----------------
def leg(name, parent, x, z):
    b = p.bone(name, (x, 8.2, z), parent)
    block(b, (x, 6.4, z), (1.9, 3.4, 2.0), COAT, coat)
    block(b, (x, 3.9, z), (1.5, 2.4, 1.6), COAT, coat)
    block(b, (x, 2.55, z), (2.1, 0.7, 2.2), "#9c7cf8", aurora(0.2), glow=True)
    block(b, (x, 1.75, z - 0.15), (1.9, 1.2, 2.2), GOLD, gold)


leg("leg_fl", "than", 1.9, -2.2)
leg("leg_fr", "than", -1.9, -2.2)
leg("leg_bl", "bo", 2.0, 4.1)
leg("leg_br", "bo", -2.0, 4.1)


# ---------------- canh ----------------
def wing_art(flip, inner):
    def fn(d, t, img):
        root = (3, 40)
        if not inner:
            for i in range(9):  # long bay ngoai
                ang = 78 - i * 11
                feather(d, (8 + i * 2.6, 24 + i * 1.6), ang, 30 - abs(i - 3) * 2.2, 3.4, (244, 240, 255, 255), mix(0.02 + i * 0.07), (120, 104, 200, 255))
        for i in range(7):  # long phu
            ang = 70 - i * 15
            feather(d, (6 + i * 2.4, 29 + i * 1.3), ang, 19 - abs(i - 2) * 1.2, 3.2, (255, 255, 255, 255), (206, 190, 255, 255), (132, 116, 208, 255), (255, 220, 120, 255))
        d.line([root, (12, 27), (24, 20), (33, 12)], fill=(255, 200, 64, 255), width=3, joint="curve")
        d.line([root, (12, 27), (24, 20), (33, 12)], fill=(255, 240, 156, 255), width=1)
        d.ellipse([10, 25, 15, 30], fill=(96, 224, 228, 255), outline=(200, 132, 28, 255))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"wing_{n}", (s * 3.0, 11.4, 1.6), "than")
    block(b, (s * 3.9, 11.7, 1.6), (1.8, 1.4, 2.6), COAT, coat, rot=(0, 0, s * 22.5))
    block(b, (s * 5.2, 12.5, 1.7), (1.8, 1.0, 1.8), COAT, coat, rot=(0, 0, s * 22.5))
    p.plane(b, (s * 8.4, 15.0, 1.9), (11.4, 11.4), img_art(48, 48, wing_art(s > 0, False), True), glow=True)
    p.plane(b, (s * 7.2, 13.8, 0.8), (9.0, 9.0), img_art(48, 48, wing_art(s > 0, True)))


# ---------------- may ngu sac, vong sao ----------------
MAY = (((0, 1.0, -4.6), (9.0, 3.8), ("#fff0fc", "#f4c0e8", "#c878c0")), ((5.0, 0.8, 1.0), (6.6, 3.0), ("#eef6ff", "#bcd4fc", "#7c98dc")),
       ((-5.2, 0.6, 2.0), (7.0, 3.2), ("#f0fff8", "#b4f0e0", "#60b8b0")), ((0.4, 0.9, 6.8), (8.6, 3.6), ("#f8f0ff", "#d4c0fc", "#9478d8")))
for i, (c, sz, cols) in enumerate(MAY):
    f = p.bone(f"float_may{i}", c, "root")
    p.plane(f, c, sz, cloud(*cols, 40, 18), glow=True)


def orbit_ring(d, t, img):
    c = 47.5
    pts = []
    for i in range(9):
        a = TAU * (i / 9 + t / 9 * 3)
        r = 44 - (i % 3) * 3
        pts.append((c + r * math.cos(a), c + r * S(a)))
    d.line(pts + [pts[0]], fill=(176, 196, 255, 130))
    for i, (x, y) in enumerate(pts):
        k = 3 if i % 3 == 0 else 2
        d.polygon([(x, y - k - 1), (x + 1, y - 1), (x + k + 1, y), (x + 1, y + 1), (x, y + k + 1), (x - 1, y + 1), (x - k - 1, y), (x - 1, y - 1)],
                  fill=(255, 236, 140, 255) if i % 2 else (255, 255, 255, 255))


p.bone("float_vong", (0, 4.6, 1.5), "root")
p.plane("float_vong", (0, 4.6, 1.5), (21, 21), img_art(96, 96, orbit_ring, True), glow=True, facing="y")


def meteors(d, t, img):
    for i in range(10):
        u = (t * 2 + i * 0.173) % 1
        a = TAU * i / 10 + 0.3
        r = 22 + 22 * u
        x, y = 48 + r * math.cos(a), 48 + r * S(a)
        d.line([(x - 8 * math.cos(a), y - 8 * S(a)), (x, y)], fill=mix(i / 10), width=2)
        d.polygon([(x, y - 3), (x + 1, y - 1), (x + 3, y), (x + 1, y + 1), (x, y + 3), (x - 1, y + 1), (x - 3, y), (x - 1, y - 1)], fill=(255, 248, 190, 255))


p.bone("float_sb", (0, 12, -4), "bo")
p.plane("float_sb", (0, 12, -6.0), (25, 25), img_art(96, 96, meteors, True), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 140, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 40, 110, 255)), (0, (224, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (-6.0, 22, -5), "root")
p.plane("float_tim", (-6.0, 22, -5), (4.4, 3.8), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-6.0, 17, -7), "root")
p.plane("float_zz", (-6.0, 17, -7), (4.8, 4.8), img_art(18, 18, zzz, True), glow=True)
SAO = ((10.0, 6.0, -2), (-10.5, 8.0, 1), (5.0, 23.5, 0), (-7.0, 21.0, 4))
for i, c in enumerate(SAO):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.9, 1.9), twinkle(("#fff2a8", "#b8ecff", "#ffd0f0", "#ffffff")[i]), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def window(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


LEGS = ("leg_fl", "leg_fr", "leg_bl", "leg_br")
BONES = ("root", "bo", "than", "body", "head", "tail", "wing_l", "wing_r", "ear_l", "ear_r", "mieng") + LEGS


def flap(anim, n, lift=22.5, low=-22.5):
    """Canh dap n nhip; goc lam tron theo buoc 22.5."""
    def ang(k):
        u = S(TAU * n * k)
        return lift if u > 0.45 else (low if u < -0.45 else 0)
    p.animate(anim, "wing_l", "rotation", lambda k: (0, 0, ang(k)))
    p.animate(anim, "wing_r", "rotation", lambda k: (0, 0, -ang(k)))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    p.animate(anim, "float_mieng", "position", still)
    for name in ("float_vong", "float_sb"):
        p.animate(anim, name, "position", still)
    for name in ("float_mieng", "float_tim", "float_zz", "float_sb"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    for i in range(4):
        p.animate(anim, f"float_may{i}", "position", lambda k, i=i: (0.45 * S(TAU * (k + i / 4)), 0.2 * S(TAU * (2 * k + i / 4)), 0))
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.8 * S(TAU * (k + i / 4)), 0))
    for i in range(3):
        p.animate(anim, f"float_bom{i}", "position", lambda k, i=i: (0.35 * (i + 1) / 2 * S(TAU * (2 * k - i / 4)), 0, 0))
    for n, s in (("0", 1), ("1", -1)):
        p.animate(anim, f"float_lon{n}", "position", lambda k, s=s: (0, 0.3 * S(TAU * (2 * k) + s), 0))
    p.animate(anim, "tail", "position", lambda k: (0.55 * S(TAU * k), 0.2 * S(TAU * 2 * k), 0))
    p.animate(anim, "bo", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
    p.animate(anim, "than", "scale", lambda k: (1, 1 + 0.012 * S(TAU * 2 * k), 1))

# cho: vay canh cham, cao mong, lac dau
flap("idle", 1, 22.5, 0)
paw_up = lambda k: window(k, 0.55, 0.9)
p.animate("idle", "leg_fr", "position", lambda k: (0, 1.3 * paw_up(k) * abs(S(TAU * 4 * k)), -0.8 * paw_up(k)))
p.animate("idle", "head", "position", lambda k: (0.45 * S(TAU * k), -0.35 * window(k, 0.55, 0.9), 0))
p.animate("idle", "ear_l", "position", lambda k: (0, 0.35 * abs(S(TAU * 4 * k)) if k < 0.12 else 0, 0))
p.animate("idle", "ear_r", "position", lambda k: (0, 0.35 * abs(S(TAU * 4 * k)) if 0.3 < k < 0.42 else 0, 0))

# bay: phi nuoc dai tren khong, canh dap manh
p.animate("fly", "bo", "position", lambda k: (0, 1.6 + 1.1 * S(TAU * 2 * k), 0))
flap("fly", 2)
for name, phase in (("leg_fl", 0.0), ("leg_fr", 0.12), ("leg_bl", 0.5), ("leg_br", 0.62)):
    def rx(k, phase=phase):
        u = S(TAU * (2 * k + phase))
        return 22.5 if u > 0.35 else (-22.5 if u < -0.35 else 0)
    p.animate("fly", name, "rotation", lambda k, rx=rx: (rx(k), 0, 0))
    p.animate("fly", name, "position", lambda k, phase=phase: (0, 0.6 + 0.5 * S(TAU * (2 * k + phase) + 1.6), 0))
p.animate("fly", "tail", "position", lambda k: (0.5 * S(TAU * 2 * k), 1.0 + 0.5 * S(TAU * 4 * k), 0))

# vui: nhay vot, xoay mot vong, mua sao bang
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.8)))
p.animate("happy", "bo", "position", lambda k: (0, 5.0 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.3) / 0.45)), 0))
flap("happy", 4, 45, -22.5)
for name in LEGS:
    front = name.startswith("leg_f")
    p.animate("happy", name, "position", lambda k, front=front: (0, 1.4 * air(k), (-0.7 if front else 0.7) * air(k)))
p.animate("happy", "float_sb", "scale", pop(0.15, 0.94))
p.animate("happy", "float_tim", "scale", pop(0.2, 0.95))
for n in ("l", "r"):
    p.animate("happy", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("happy", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("happy", "mieng", "scale", lambda k: HIDE)
p.animate("happy", "float_mieng", "scale", lambda k: SHOW)

# chao: cat vo dung hai chan sau, hi vang, xoe canh
rear = lambda k: 0.18 < k < 0.78
p.animate("greet", "than", "rotation", lambda k: (-22.5 if rear(k) else 0, 0, 0))
kick = lambda k, ph: (-45 if int(k * 14 + ph) % 2 else -22.5) if rear(k) else 0
for ph, name in enumerate(("leg_fl", "leg_fr")):
    p.animate("greet", name, "rotation", lambda k, ph=ph: (kick(k, ph), 0, 0))
    p.animate("greet", name, "position", lambda k: (0, 0.8 if rear(k) else 0, -0.8 if rear(k) else 0))
p.animate("greet", "wing_l", "rotation", lambda k: (0, 0, 45 if rear(k) else 0))
p.animate("greet", "wing_r", "rotation", lambda k: (0, 0, -45 if rear(k) else 0))
p.animate("greet", "float_mieng", "scale", lambda k: SHOW if rear(k) else HIDE)
p.animate("greet", "mieng", "scale", lambda k: HIDE if rear(k) else SHOW)
for n in ("l", "r"):
    p.animate("greet", f"eye_{n}", "scale", lambda k: HIDE if 0.45 < k < 0.8 else SHOW)
    p.animate("greet", f"lid_{n}", "scale", lambda k: SHOW if 0.45 < k < 0.8 else HIDE)
p.animate("greet", "float_tim", "scale", pop(0.45, 0.92))

# ngu: quy xuong may, thu chan, cup canh, cui dau
p.animate("sleep", "bo", "position", lambda k: (0, -3.4 + 0.2 * S(TAU * k), 0))
p.animate("sleep", "than", "scale", lambda k: (1, 1 + 0.02 * S(TAU * k), 1))
p.animate("sleep", "head", "position", lambda k: (0, -1.8 + 0.25 * S(TAU * k), -0.5))
p.animate("sleep", "wing_l", "rotation", lambda k: (0, 0, -45))
p.animate("sleep", "wing_r", "rotation", lambda k: (0, 0, 45))
for name in LEGS:
    p.animate("sleep", name, "scale", lambda k: (1, 0.4, 1))
    p.animate("sleep", name, "position", lambda k: (0, -0.2, 0))
p.animate("sleep", "tail", "position", lambda k: (0, 1.6, 0))
for n in ("l", "r"):
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "comet", "ascend"
p.save()

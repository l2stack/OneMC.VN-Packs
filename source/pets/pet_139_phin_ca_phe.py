"""Phin Ca Phe Sua (thuong): phin nhom ngoi tren ly thuy tinh co mat, ca phe nho tung giot xuong lop sua dac,
om muong dai, mang dep to ong, ngoi tren ghe nhua do, hat ca phe va da vien bay quanh."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(139, "phin_ca_phe", "Phin Ca Phe Sua", "[thuong] do uong",
        "Phin ca phe doi tren ly sua dac co mat: ca phe nho tung giot, om muong dai, mang dep to ong, ngoi ghe nhua do")

INK = "#2c160e"
COF, COF_D, CREMA = "#5c2c16", "#40200f", "#c4824c"
MILK, MILK_D = "#fff2cc", "#f4d89c"
GLASS, GLASS_L, GLASS_D = "#c6e6f0", "#f2fdff", "#86b8cc"
STEEL, STEEL_L, STEEL_D, STEEL_K = "#b4bcc8", "#eef3fa", "#848ca0", "#5a6074"
RED, RED_L, RED_D = "#e23c34", "#ff7a62", "#a2222c"


def block(bone, c, sz, color, fn, up=None, down=None, rot=None, pivot=None, south=None, north=None, side=None):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    an = getattr(fn, "animated", False)
    art = {"north": draw(*px(w, h), north or fn, an), "south": draw(*px(w, h), south or fn, an),
           "east": draw(*px(dp, h), side or fn, an), "west": draw(*px(dp, h), side or fn, an),
           "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), down or fn)}
    kw = {}
    if rot:
        kw = {"rot": rot, "pivot": pivot or c}
    p.box(bone, c, sz, color, art=art, **kw)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def flat(col, hi=None, lo=None):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=col)
        if hi:
            d.line([(0, 0), (W, 0)], fill=hi)
        if lo and H >= 4:
            d.line([(0, H - 1), (W, H - 1)], fill=lo)
    return fn


# ================= ghe nhua =================
def seat_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([1, 1, W - 2, H - 2], outline=RED_L)
    if W >= 20 and H >= 20:
        d.rectangle([4, 4, W - 5, H - 5], outline=RED_D)
        for x, y in ((3, 3), (W - 4, 3), (3, H - 4), (W - 4, H - 4)):
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=RED_D)


def seat_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=RED_L)
    d.line([(0, H - 1), (W, H - 1)], fill=RED_D)
    for x in range(3, W - 2, 5):
        d.rectangle([x, 2, x + 2, max(2, H - 3)], fill=RED_D)
        d.point((x, H - 2), fill=RED_L)


def stool_leg(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(1, 0), (1, H)], fill=RED_L)
    d.line([(W - 1, 0), (W - 1, H)], fill=RED_D)
    if W >= 5 and H >= 10:
        d.rectangle([W // 2 - 1, 3, W // 2, H - 5], fill=RED_D)
        d.rectangle([0, H - 2, W, H], fill=RED_D)


p.bone("ghe", (0, 3, 0), "root")
block("ghe", (0, 4.5, 0), (10.0, 1.0, 8.8), RED, seat_side, up=seat_top)
block("ghe", (0, 4.49, 0), (8.8, 0.98, 10.0), RED, seat_side, up=seat_top)
block("ghe", (0, 3.65, 0), (8.0, 0.7, 8.0), RED_D, seat_side)
for x in (-3.5, 3.5):
    for z in (-3.5, 3.5):
        s = 1 if x > 0 else -1
        block("ghe", (x + s * 0.65, 2.0, z), (1.5, 3.9, 1.5), RED, stool_leg,
              rot=(0, 0, s * 22.5), pivot=(x, 3.9, z))


# ================= ly thuy tinh: sua dac + ca phe + giot nho =================
def glass(front=False, back=False, phase=0.0):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=GLASS)
        for y in range(0, 10):
            d.line([(0, y), (W, y)], fill=(200 + y * 1, 232 - y // 2, 242 - y))
        # ca phe + lop crema gon song
        for x in range(W):
            top = 10 + round(0.8 * S(TAU * (t + x / 13)))
            mid = 19 + round(1.3 * S(TAU * (x / 17 + phase) + 0.6 * S(TAU * t)))
            d.line([(x, top), (x, 33)], fill=COF)
            d.line([(x, top), (x, top + 1)], fill=CREMA)
            d.point((x, top + 2), fill="#8a4a24")
            d.line([(x, mid - 3), (x, mid - 3)], fill=COF_D)
            d.line([(x, mid - 1), (x, mid - 1)], fill="#8c4c26")
            d.line([(x, mid), (x, mid + 1)], fill="#cc9058")
            d.line([(x, mid + 2), (x, mid + 2)], fill="#ecc690")
            d.line([(x, mid + 3), (x, 33)], fill=MILK)
        d.line([(0, 32), (W, 32)], fill=MILK_D)
        d.line([(0, 33), (W, 33)], fill=MILK_D)
        # day ly day
        d.rectangle([0, 34, W, H], fill="#a8d4e4")
        d.line([(0, 34), (W, 34)], fill=GLASS_L)
        d.line([(0, H - 1), (W, H - 1)], fill=GLASS_D)
        # vien + vet bong
        d.line([(0, 0), (W, 0)], fill=GLASS_D)
        d.line([(0, 1), (W, 1)], fill=GLASS_L)
        d.line([(1, 2), (1, 29)], fill="#ffffff")
        d.line([(2, 3), (2, 8)], fill="#ffffff")
        d.line([(W - 2, 12), (W - 2, 17)], fill="#e0a878")
        d.line([(W - 2, 24), (W - 2, 31)], fill="#ffffff")
        # giot nho tung giot
        u = (t + phase) % 1
        cx = W // 2 if (front or back) else W // 2 + 1
        d.rectangle([cx - 2, 0, cx + 2, 1], fill=STEEL_K)
        if u < 0.3:
            r = 1 if u < 0.15 else 2
            d.ellipse([cx - r, 1, cx + r, 2 + r * 2], fill=COF)
        elif u < 0.7:
            y = 3 + round((u - 0.3) / 0.4 * 7)
            d.line([(cx, y - 3), (cx, y)], fill=COF)
            d.ellipse([cx - 2, y - 1, cx + 2, y + 2], fill=COF)
            d.point((cx - 1, y), fill="#d8a070")
        else:
            k = 1 + round((u - 0.7) / 0.3 * 3)
            for s in (-1, 1):
                d.rectangle([cx + s * (k + 1), 9 - k, cx + s * (k + 1), 10 - k], fill=COF)
                d.line([(cx + s * k, 11), (cx + s * (k + 2), 11)], fill="#f0c090")
        if back:  # nhan giay sau lung
            x0, x1 = max(2, W // 2 - 8), min(W - 3, W // 2 + 8)
            d.rectangle([x0, 17, x1, 31], fill="#fff8ea", outline=RED)
            m = (x0 + x1) // 2
            d.ellipse([m - 4, 19, m + 4, 29], fill=COF, outline=COF_D)
            d.line([(m + 1, 20), (m - 1, 23), (m + 1, 26), (m - 1, 28)], fill="#d8a070")
            for x in (x0 + 2, x1 - 2):
                d.point((x, 19), fill=RED)
                d.point((x, 29), fill=RED)
    fn.animated = True
    return fn


def rim_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GLASS_L)


def base_fn(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#b4dcea")
    d.line([(0, 0), (W, 0)], fill=GLASS_L)
    for x in range(1, W, 5):
        d.line([(x, 1), (x, H - 1)], fill=GLASS_D)
        d.line([(x + 1, 1), (x + 1, H - 1)], fill="#ffffff")
    d.line([(0, H - 1), (W, H - 1)], fill="#6c9cb4")


p.bone("bo", (0, 5.0, 0), "root")
p.bone("than", (0, 5.0, 0), "bo")
gy = 5.0 + 9.6 / 2
block("than", (0, gy, 0), (7.6, 9.6, 5.6), GLASS, glass(phase=0.1), up=rim_top, down=rim_top, north=glass(phase=0.55),
      south=glass(phase=0.55), side=glass(phase=0.4))
block("than", (0, gy - 0.01, 0), (5.8, 9.58, 7.4), GLASS, glass(phase=0.4), up=rim_top, down=rim_top, north=glass(front=True),
      south=glass(back=True, phase=0.25), side=glass(phase=0.6))
block("than", (0, 5.5, 0), (8.0, 1.0, 6.0), GLASS_D, base_fn)
block("than", (0, 5.49, 0), (6.2, 0.98, 7.8), GLASS_D, base_fn)


# ================= phin =================
def steel(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=STEEL)
    for x in range(W):
        u = x / max(1, W - 1)
        col = STEEL_L if 0.16 < u < 0.3 else "#ccd4de" if 0.3 <= u < 0.4 else STEEL_D if u > 0.82 else None
        if col:
            d.line([(x, 0), (x, H)], fill=col)
    d.line([(0, 0), (W, 0)], fill=STEEL_L)
    if H >= 3:
        d.line([(0, H - 1), (W, H - 1)], fill=STEEL_K)


def plate_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=STEEL)
    d.rectangle([0, 0, W - 1, H - 1], outline=STEEL_L)
    if W >= 16 and H >= 16:
        d.ellipse([2, 2, W - 3, H - 3], outline=STEEL_D)
        d.ellipse([4, 4, W - 5, H - 5], outline=STEEL_L)


def chamber(front=False, back=False):
    def fn(d, t, W, H):
        steel(d, t, W, H)
        if H < 10:
            return
        for y in (2, H - 4):
            d.line([(0, y), (W, y)], fill=STEEL_K)
            d.line([(0, y + 1), (W, y + 1)], fill=STEEL_L)
        cx, cy = W // 2, H // 2
        if front:  # hinh hat ca phe dap noi
            d.ellipse([cx - 4, cy - 5, cx + 4, cy + 4], fill="#a4623a", outline=STEEL_K)
            d.line([(cx + 1, cy - 4), (cx - 1, cy - 1), (cx + 1, cy + 1), (cx - 1, cy + 3)], fill=COF_D)
            d.point((cx - 2, cy - 3), fill="#f0c090")
        elif back and W >= 17:  # chu PHIN
            font = {"P": ("##.", "#.#", "##.", "#..", "#.."), "H": ("#.#", "#.#", "###", "#.#", "#.#"),
                    "I": ("###", ".#.", ".#.", ".#.", "###"), "N": ("#...#", "##..#", "#.#.#", "#..##", "#...#")}
            x0 = cx - 8
            for i, ch in enumerate("PHIN"):
                for j, row in enumerate(font[ch]):
                    for k, c in enumerate(row):
                        if c == "#":
                            d.point((x0 + i * 4 + k, cy - 3 + j), fill=COF_D)
                            if j == 4:
                                d.point((x0 + i * 4 + k, cy + 2), fill=STEEL_L)
        else:
            for x in range(3, W - 2, 6):
                d.point((x, cy), fill=STEEL_K)
                d.point((x, cy - 1), fill=STEEL_L)
    return fn


def grounds(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=COF)
    for i in range(max(1, W * H // 6)):
        x, y = (i * 7 + i // 5) % max(1, W), (i * 11 + 3) % max(1, H)
        d.point((x, y), fill=("#8a4a24", COF_D, "#c4824c")[i % 3])
    d.rectangle([0, 0, W - 1, H - 1], outline=STEEL_L)


p.bone("phin", (0, 14.6, 0), "than")
block("phin", (0, 14.95, 0), (9.4, 0.7, 7.0), STEEL, steel, up=plate_top, down=plate_top)
block("phin", (0, 14.94, 0), (7.0, 0.68, 9.4), STEEL, steel, up=plate_top, down=plate_top)
block("phin", (0, 17.2, 0), (6.4, 3.8, 4.8), STEEL, chamber(), up=grounds)
block("phin", (0, 17.19, 0), (4.8, 3.78, 6.4), STEEL, chamber(), up=grounds, north=chamber(front=True),
      south=chamber(back=True))
block("phin", (0, 19.1, 0), (6.8, 0.4, 5.1), STEEL_L, steel, up=grounds)
block("phin", (0, 19.09, 0), (5.1, 0.38, 6.8), STEEL_L, steel, up=grounds)

p.bone("nap", (0, 19.3, 0), "phin")
block("nap", (0, 19.6, 0), (7.2, 0.6, 5.6), STEEL, steel, up=plate_top)
block("nap", (0, 19.59, 0), (5.6, 0.58, 7.2), STEEL, steel, up=plate_top)
block("nap", (0, 20.2, 0), (4.4, 0.6, 4.4), STEEL, steel, up=plate_top)
block("nap", (0, 20.75, 0), (1.0, 0.5, 1.0), STEEL_D, steel)
block("nap", (0, 21.35, 0), (1.7, 0.8, 1.7), "#4a2414", flat("#5c2c16", "#c4824c", "#40200f"))

# ================= mat =================
FZ = -3.72
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.35, 8.35, FZ - 0.04), "than")
    p.plane(f"eye_{n}", (s * 1.35, 8.35, FZ - 0.07), (1.75, 2.0), eye("#8a421c", "#f0a858", INK))
    p.bone(f"lid_{n}", (s * 1.35, 8.35, FZ - 0.09), "than")
    p.plane(f"lid_{n}", (s * 1.35, 8.35, FZ - 0.12), (1.85, 2.1), lid(INK))


def blush(d, t, img):
    d.ellipse([0, 0, 7, 4], fill=(255, 128, 128, 235))
    d.point((2, 1), fill=(255, 216, 212, 255))


for s in (1, -1):
    p.plane("than", (s * 2.2, 6.95, FZ - 0.05), (1.0, 0.65), img_art(8, 5, blush))


def smile(d, t, img):
    d.line([(1, 1), (3, 3), (4, 3), (5, 2), (6, 3), (7, 3), (9, 1)], fill=(92, 40, 24, 255))


p.bone("mieng", (0, 6.95, FZ - 0.05), "than")
p.plane("mieng", (0, 6.95, FZ - 0.08), (1.6, 0.8), img_art(11, 5, smile))


def open_mouth(d, t, img):
    d.chord([0, -5, 10, 6], 0, 180, fill=(132, 40, 40, 255), outline=(72, 28, 16, 255))
    d.ellipse([3, 3, 7, 5], fill=(255, 132, 140, 255))


p.bone("float_mieng", (0, 6.9, FZ - 0.06), "than")
p.plane("float_mieng", (0, 6.8, FZ - 0.11), (1.6, 1.05), img_art(11, 7, open_mouth))


# ================= tay + muong =================
def sleeve(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#e09a54")
    d.line([(0, 0), (W, 0)], fill="#ffd096")
    for y in range(3, H, 4):
        d.line([(0, y), (W, y)], fill="#b86c30")


mitt = flat(MILK, "#ffffff", "#d8b480")

for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"arm_{n}", (s * 3.9, 10.2, -0.4), "than")
    block(b, (s * 4.55, 9.35, -0.6), (1.3, 2.3, 1.4), "#e09a54", sleeve)
    block(b, (s * (4.85 if s > 0 else 5.15), 7.75, -0.8 if s > 0 else -1.15), (1.6, 1.3, 1.7), MILK, mitt)  # tay phai om can muong


def bowl(d, t, img):
    d.ellipse([1, 0, 18, 25], fill=(238, 243, 250, 255), outline=(90, 96, 116, 255))
    d.ellipse([4, 3, 15, 21], fill=(132, 140, 160, 255))
    d.ellipse([5, 5, 15, 21], fill=(196, 204, 216, 255))
    d.line([(6, 8), (6, 13)], fill=(255, 255, 255, 255), width=2)
    d.polygon([(7, 25), (12, 25), (11, 27), (8, 27)], fill=(180, 188, 200, 255))


b = "arm_r"
block(b, (-5.75, 9.9, -1.8), (0.6, 6.0, 0.45), STEEL, steel)
block(b, (-5.75, 7.0, -1.8), (0.95, 0.6, 0.55), STEEL_L, steel)
p.plane(b, (-5.85, 14.2, -1.82), (2.3, 3.3), img_art(20, 28, bowl))
block(b, (-5.82, 14.3, -1.8), (0.9, 1.9, 0.3), STEEL, steel)


# ================= chan + dep to ong =================
def comb(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffc830")
    for j, y in enumerate(range(1, H, 3)):
        for x in range(1 + (j % 2) * 2, W - 1, 4):
            d.rectangle([x, y, x + 1, y + 1], fill="#c07c10")


def dep_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffc830")
    d.line([(0, 0), (W, 0)], fill="#ffea8c")
    d.line([(0, H - 1), (W, H - 1)], fill="#a8680c")


def strap(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f0a818")
    d.line([(0, 0), (W, 0)], fill="#ffdc70")
    for x in range(1, W - 1, 3):
        d.point((x, min(H - 1, 2)), fill="#8c5408")


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 1.7, 5.5, -3.6), "bo")
    block(b, (s * 1.7, 5.55, -4.6), (1.4, 1.1, 2.0), "#e09a54", sleeve)
    block(b, (s * 1.7, 4.0, -5.75), (1.3, 3.0, 1.1), "#e09a54", sleeve)
    block(b, (s * 1.7, 2.1, -6.0), (2.0, 0.8, 2.7), "#ffc830", dep_side, up=comb, down=comb)
    block(b, (s * 1.7, 2.85, -6.35), (2.1, 0.8, 1.2), "#f0a818", strap, up=comb)


# ================= hat ca phe, da vien, lap lanh =================
def bean(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#7a3c1c")
    d.line([(0, 0), (W, 0)], fill="#b86c38")
    m = W // 2
    d.line([(m + 1, 0), (m - 1, H // 3), (m + 1, H * 2 // 3), (m - 1, H)], fill="#2c1408")


def ice(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=(196, 236, 255, 225))
    d.rectangle([0, 0, W - 1, H - 1], outline=(255, 255, 255, 255))
    d.line([(1, H - 3), (W - 3, 1)], fill=(255, 255, 255, 255))
    d.line([(W - 3, H - 2), (W - 2, H - 3)], fill=(112, 180, 224, 255))


p.bone("spin_hat", (0, 12, 0), "root")
ORBIT = []
for i in range(6):
    a = TAU * i / 6 + 0.35
    r = 7.6
    c = (r * math.cos(a), (12.2, 2.8, 17.8, 13.0, 3.2, 17.0)[i], r * S(a))
    f = p.bone(f"float_hat{i}", c, "spin_hat")
    ORBIT.append(f)
    if i % 3 == 2:
        block(f, c, (1.5, 1.5, 1.5), "#c4ecff", ice)
    else:
        block(f, c, (1.0, 1.45, 0.8), "#7a3c1c", bean)

for i, c in enumerate(((-6.6, 20.0, -2.0), (6.8, 19.0, -1.5))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.6, 1.6), twinkle(("#ffe890", "#d8f4ff")[i]), glow=True)


# ================= khoi =================
def steam(d, t, img):
    W, H = img.size
    for i, (bx, ph) in enumerate(((7, 0.0), (16, 0.45), (23, 0.75))):
        for j in range(26):
            v = j / 25
            x = bx + 3.0 * S(TAU * (v * 1.1 - t + ph)) * (0.3 + v)
            y = H - 3 - v * (H - 7)
            fade = S(math.pi * min(1, v * 0.9 + 0.08))
            pulse = 0.65 + 0.35 * S(TAU * (v - t + ph))
            a = int(215 * fade * pulse)
            r = 0.8 + 1.5 * S(math.pi * v)
            if a > 30:
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 242, a))


p.bone("float_hoi", (0, 22.0, 0), "phin")
p.plane("float_hoi", (0, 23.6, 0), (5.6, 4.8), img_art(30, 28, steam, True), glow=True)
p.plane("float_hoi", (0, 23.6, 0), (5.6, 4.8), img_art(30, 28, lambda d, t, img: steam(d, (t + 0.5) % 1, img), True),
        facing="x", glow=True)


# ================= hieu ung theo trang thai =================
def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")),
                       (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 80, 118, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 36, 90, 255)), (0, (232, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off),
                    (x + s + off, y + s + dy + off)], fill=col)


def ting(d, t, img):
    k = 0.75 + 0.25 * abs(S(TAU * t * 4))
    for a in range(0, 360, 45):
        r = math.radians(a)
        r0, r1 = 4, (11 if a % 90 == 0 else 8) * k
        d.line([(12 + r0 * math.cos(r), 12 + r0 * S(r)), (12 + r1 * math.cos(r), 12 + r1 * S(r))],
               fill=(255, 224, 90, 255), width=2)
    d.ellipse([10, 10, 14, 14], fill=(255, 255, 255, 255))


def confetti(d, t, img):
    cols = ((255, 224, 96), (255, 112, 140), (255, 244, 220), (196, 130, 76), (128, 216, 236))
    for i in range(20):
        a = TAU * i / 20 + (i % 3) * 0.13
        u = (t * 2 + (i * 7 % 20) / 20) % 1
        r = 16 + 24 * u
        x, y = 44 + r * math.cos(a), 40 + r * 0.85 * S(a) + 6 * u * u
        col = cols[i % 5] + (int(255 * (1 - u * 0.45)),)
        if i % 4 == 0:  # tim nho
            d.polygon([(x - 3, y - 1), (x - 1, y - 2), (x, y - 1), (x + 1, y - 2), (x + 3, y - 1), (x, y + 3)], fill=col)
        elif i % 4 == 1:
            d.line([(x - 2, y), (x + 2, y)], fill=col)
            d.line([(x, y - 2), (x, y + 2)], fill=col)
        else:
            d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=col)


def moon(d, t, img):
    d.ellipse([2, 2, 25, 25], fill=(255, 232, 132, 255), outline=(220, 156, 48, 255))
    d.ellipse([9, -3, 31, 19], fill=(0, 0, 0, 0))
    d.line([(6, 15), (8, 16), (10, 15)], fill=(120, 72, 32, 255))


def fx(name, c, size, art, parent="root"):
    p.bone(name, c, parent)
    p.plane(name, c, size, art, glow=True)


fx("float_tim", (6.6, 14.5, -4.0), (3.8, 3.3), img_art(16, 14, heart, True))
fx("float_zz", (6.8, 15.2, -8.0), (4.0, 4.0), img_art(18, 18, zzz, True))
fx("float_ting", (-4.7, 15.8, -3.0), (3.6, 3.6), img_art(24, 24, ting, True))
fx("float_no", (0, 14.0, 3.0), (20, 18), img_art(88, 80, confetti, True))
fx("float_trang", (-7.0, 21.4, 0), (3.6, 3.6), img_art(28, 28, moon))


# ================= chuyen dong =================
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "phin", "nap", "ghe", "arm_l", "arm_r", "leg_l", "leg_r", "mieng")
EXTRA = ("float_tim", "float_zz", "float_ting", "float_no", "float_trang")


def blink(anim, on, eyes=("l", "r")):
    for n in eyes:
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "float_mieng", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


def orbit(anim, turns, amp):
    p.animate(anim, "spin_hat", "rotation", lambda k: (0, 360 * turns * k, 0))
    for i, f in enumerate(ORBIT):
        p.animate(anim, f, "position", lambda k, i=i: (0, amp * S(TAU * 2 * k + i * 2.1), 0))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA + ("float_mieng",):
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "float_hoi", "position", lambda k: (0, 0.25 * S(TAU * k), 0))
    p.animate(anim, "float_hoi", "scale", lambda k: SHOW)
    for i in range(2):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 2)), 0))
    orbit(anim, 1, 0.8)

# cho: dung dua dep, nap phin he mo xem da nho het chua
peek = lambda k: win(k, 0.52, 0.78)
p.animate("idle", "nap", "position", lambda k: (0, 1.5 * peek(k), 0))
p.animate("idle", "nap", "rotation", lambda k: (0, 0, 22.5 if 0.57 < k < 0.73 else 0))
p.animate("idle", "float_hoi", "scale", lambda k: (1 + 0.25 * peek(k),) * 3)
p.animate("idle", "float_hoi", "position", lambda k: (0, 0.25 * S(TAU * k) - 1.0 * peek(k), 0))
p.animate("idle", "phin", "position", lambda k: (0, 0.12 * max(0, S(TAU * 4 * k)), 0))
p.animate("idle", "than", "scale", lambda k: (1 + 0.012 * S(TAU * 2 * k), 1 - 0.012 * S(TAU * 2 * k), 1 + 0.012 * S(TAU * 2 * k)))
for n, s in (("l", 1), ("r", -1)):
    p.animate("idle", f"leg_{n}", "rotation", lambda k, s=s: (22.5 if s * S(TAU * 2 * k) > 0.75 else 0, 0, 0))
blink("idle", lambda k: 0.14 < k < 0.18 or 0.86 < k < 0.9)
talk("idle", lambda k: 0.58 < k < 0.72)

# bay: ghe nghieng lac, chan dap luan phien, nap nay lach cach
p.animate("fly", "root", "position", lambda k: (0, 1.0 + 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "bo", "position", lambda k: (0, 0.5 * abs(S(TAU * 2 * k)), 0))
p.animate("fly", "nap", "position", lambda k: (0, 0.9 * abs(S(TAU * 3 * k)), 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"leg_{n}", "rotation", lambda k, s=s: (22.5 if s * S(TAU * 2 * k) > 0 else -22.5, 0, 0))
p.animate("fly", "arm_l", "rotation", lambda k: (0, 0, 45 if S(TAU * 4 * k) > 0 else 22.5))
p.animate("fly", "float_hoi", "position", lambda k: (0, 0.3 * S(TAU * 2 * k), 1.2))
talk("fly", lambda k: True)
orbit("fly", 1, 1.0)

# vui: ly nhun nhay, nap bat tung len xoay, khoi phun, hat ca phe xoay nhanh
air = lambda k: abs(S(TAU * min(1.0, max(0.0, (k - 0.1) / 0.8))))
up = lambda k: win(k, 0.1, 0.9)
p.animate("happy", "bo", "position", lambda k: (0, 2.6 * air(k), 0))
p.animate("happy", "than", "scale", lambda k: (1 + 0.05 * (1 - air(k)) * up(k), 1 - 0.06 * (1 - air(k)) * up(k), 1 + 0.05 * (1 - air(k)) * up(k)))
p.animate("happy", "nap", "position", lambda k: (0, 3.6 * up(k) + 0.5 * S(TAU * 3 * k) * up(k), 0))
p.animate("happy", "nap", "rotation", lambda k: (0, 720 * min(1.0, max(0.0, (k - 0.15) / 0.65)), 0))
p.animate("happy", "float_hoi", "scale", lambda k: (1 + 0.2 * up(k),) * 3)
p.animate("happy", "float_hoi", "position", lambda k: (0, -1.7 * up(k), 0))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, (112.5 if int(k * 8) % 2 else 135) * (0.12 < k < 0.88)))
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, (45 if int(k * 8) % 2 else 22.5) * (0.12 < k < 0.88)))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"leg_{n}", "rotation", lambda k, s=s: (-22.5 if 0.12 < k < 0.88 else 0, 0, 0))
blink("happy", lambda k: 0.12 < k < 0.88)
talk("happy", lambda k: 0.06 < k < 0.94)
p.animate("happy", "float_no", "scale", pop(0.12, 0.96))
p.animate("happy", "float_tim", "scale", pop(0.3, 0.92))
orbit("happy", 2, 1.4)

# chao: go muong keng keng, vay tay, nhay mat
tap = lambda k: 0.06 < k < 0.4
wave = lambda k: 0.42 < k < 0.94
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, 22.5 if tap(k) and int(k * 18) % 2 == 0 else 0))
p.animate("greet", "float_ting", "scale", lambda k: SHOW if tap(k) and int(k * 18) % 2 == 0 else HIDE)
p.animate("greet", "float_ting", "position", lambda k: (2.8, -0.2, 0))
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, (112.5 if int(k * 12) % 2 else 135) if wave(k) else 0))
p.animate("greet", "arm_l", "position", lambda k: (-0.3, 0.2, -0.6) if wave(k) else (0, 0, 0))
p.animate("greet", "nap", "position", lambda k: (0, 1.4 * win(k, 0.42, 0.92), 0))
p.animate("greet", "nap", "rotation", lambda k: (0, 0, 22.5 if 0.48 < k < 0.86 else 0))
p.animate("greet", "float_hoi", "position", lambda k: (0, -1.0 * win(k, 0.42, 0.92), 0))
blink("greet", wave, eyes=("l",))
blink("greet", lambda k: False, eyes=("r",))
talk("greet", wave)
p.animate("greet", "float_tim", "scale", pop(0.5, 0.94))

# ngu: phin nghieng nhu doi mu, khoi ngung, trang len
p.animate("sleep", "float_hoi", "scale", lambda k: HIDE)
p.animate("sleep", "than", "scale", lambda k: (1 + 0.018 * S(TAU * k), 1 - 0.022 * S(TAU * k), 1 + 0.018 * S(TAU * k)))
p.animate("sleep", "phin", "position", lambda k: (0, -0.22 * S(TAU * k) - 0.2, 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
p.animate("sleep", "float_trang", "scale", lambda k: SHOW)
p.animate("sleep", "float_trang", "position", lambda k: (0, 0.4 * S(TAU * k + 1), 0))
orbit("sleep", 0, 0.3)
p.animate("sleep", "spin_hat", "rotation", lambda k: (0, 32, 0))
blink("sleep", lambda k: True)
talk("sleep", lambda k: False)

p.spawn_style, p.despawn_style = "drop", "ascend"
p.save()

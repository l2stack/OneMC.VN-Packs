"""Su Tu Con (thuong): su tu con bom moi nhu xu, cai hoa cuc, ngoi tren mo da nang von cuon len xanh ngoc,
duoi chum long, buom vang luon quanh; chao thi gam be xiu cho bom xu to."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(135, "su_tu", "Su Tu Con", "[thuong] thu",
        "Su tu con bom moi nhu xu cai hoa cuc, ngoi mo da nang tap vo cuon len; vui thi tung bong len, chao thi gam be xiu")

FUR, FUR_L, FUR_D = "#f8c06a", "#ffdc98", "#da9244"
MANE, MANE_L, MANE_D = "#c4632a", "#ec9446", "#8c3c1c"
CREAM, INK = "#fff2d4", "#3a1a12"
ROCK, ROCK_L, ROCK_D = "#948a9c", "#bcb2bc", "#6a6078"
YARN, YARN_L, YARN_D = "#2cb4b4", "#8ce8dc", "#147884"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def block(bone, c, sz, color, fn, up=None, north=None, south=None, rot=None, pivot=None):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), south or fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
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


def speckle(d, W, H, cols, n, seed=0, ln=1):
    for i in range(n):
        x, y = (i * 13 + seed * 7 + i * i * 3) % max(1, W), (i * 7 + seed + i * i) % max(1, H)
        d.line([(x, y), (x, y + ln)], fill=cols[i % len(cols)])


# ---------------- chat lieu ve tay ----------------
def fur(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FUR)
    speckle(d, W, H, ("#ffd084", "#eeae56", "#ffd084"), W * H // 9, W)
    d.line([(0, 0), (W, 0)], fill=FUR_L)
    if H >= 6:
        d.line([(0, H - 1), (W, H - 1)], fill=FUR_D)


def furspot(d, t, W, H):
    fur(d, t, W, H)
    for i, (u, v) in enumerate(((0.2, 0.3), (0.72, 0.22), (0.48, 0.55), (0.85, 0.66), (0.18, 0.74), (0.6, 0.84))):
        x, y = int(u * W), int(v * H)
        d.ellipse([x - 1, y - 1, x + 1 + i % 2, y + 1], fill="#d8883c")
        d.point((x, y), fill="#eaa452")


def backfur(d, t, W, H):
    furspot(d, t, W, H)
    for y in range(1, H - 2, 3):
        d.line([(W // 2 - 1, y), (W // 2, y + 1)], fill="#c87830")


def belly(d, t, W, H):
    fur(d, t, W, H)
    if W >= 8 and H >= 8:
        d.ellipse([W * 0.18, H * 0.12, W * 0.82, H * 1.25], fill=CREAM)
        for x, y in ((0.4, 0.4), (0.58, 0.55), (0.45, 0.72)):
            d.line([(x * W, y * H), (x * W + 1, y * H + 2), (x * W + 2, y * H)], fill="#f0d8a8")


def legf(d, t, W, H):
    fur(d, t, W, H)
    if W >= 5:
        for y in (H // 4, H // 4 + 4):
            d.line([(1, y), (W // 2, y + 1)], fill="#dc9848")


def toes(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffd994")
    d.line([(0, 0), (W, 0)], fill=CREAM)
    for k in (1, 2):
        x = round(W * k / 3)
        d.line([(x, H // 3), (x, H)], fill="#a85c2c")
    d.line([(0, H - 1), (W, H - 1)], fill=FUR_D)


def paw_up(d, t, W, H):
    fur(d, t, W, H)
    if W >= 6:
        d.rectangle([1, H // 2, W - 2, H - 2], fill="#ffd994")


def sole(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffd994")
    if W >= 6 and H >= 6:
        d.ellipse([W * 0.25, H * 0.45, W * 0.75, H * 0.85], fill="#f48c84")
        for u in (0.2, 0.5, 0.8):
            d.ellipse([u * W - 1, H * 0.18, u * W + 1, H * 0.34], fill="#f48c84")


def mane(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=MANE)
    for j, y in enumerate(range(-2, H + 4, 5)):
        for i, x in enumerate(range(-2 + (j % 2) * 3, W + 4, 6)):
            col = ("#d8762f", "#b4561f", "#e48a3c")[(i + j) % 3]
            d.polygon([(x - 3, y), (x + 3, y), (x + 1, y + 6)], fill=col)
            d.line([(x - 2, y), (x, y + 4)], fill=MANE_L)
            d.line([(x + 3, y), (x + 1, y + 5)], fill=MANE_D)


def earf(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#eca450")
    d.line([(0, 0), (W, 0)], fill=FUR_L)


def earin(d, t, W, H):
    earf(d, t, W, H)
    if W >= 6 and H >= 6:
        d.ellipse([1, 1, W - 2, H + 1], fill="#8c3c24")
        d.ellipse([2, 2, W - 3, H + 1], fill="#ff9c94")
        d.line([(W // 2, H - 1), (W // 2 - 1, H // 2)], fill=CREAM)


def earback(d, t, W, H):
    earf(d, t, W, H)
    if W >= 6 and H >= 6:
        d.ellipse([2, 2, W - 3, H - 2], fill="#6c3020")


def face(d, t, W, H):
    fur(d, t, W, H)
    c = W / 2
    # tran sang + vach bom
    d.ellipse([c - 4, -4, c + 4, 8], fill=FUR_L)
    for dx, ln in ((-3, 3), (0, 5), (3, 3)):
        d.line([(c + dx, 0), (c + dx, ln)], fill="#c4702c")
    # quang kem quanh mat, long may
    for s in (-1, 1):
        x = c + s * 7.4
        d.ellipse([x - 5, 5, x + 5, 17], fill="#ffd994")
        d.ellipse([x - 2 - s, 3, x + 2 - s, 5], fill=CREAM)
        d.ellipse([c + s * 11 - 3, 15, c + s * 11 + 2, 18], fill="#ff9484")
        d.line([(c + s * 11 - 2, 16), (c + s * 11, 15)], fill="#ffc4b4")
    d.ellipse([c - 7, 15, c + 7, H + 6], fill=CREAM)
    d.line([(c - 1, 11), (c - 1, 15)], fill="#eaa452")
    d.line([(c, 11), (c, 15)], fill="#eaa452")


def muzzle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    d.line([(0, 0), (W, 0)], fill="#ffffff")
    d.line([(0, H - 1), (W, H - 1)], fill="#e4bc84")


p.bone("bo", (0, 3.6, 0), "root")


# ---------------- mo da nang ----------------
def stone(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ROCK)
    for i in range(max(1, W * H // 60)):
        x, y = (i * 17 + W) % max(1, W), (i * 11 + i * i * 5 + 3) % max(1, H)
        d.ellipse([x - 3, y - 2, x + 3, y + 1], fill=("#aea0a8", "#837a90", "#a89488")[i % 3])
    if W >= 12 and H >= 8:
        for u in (0.28, 0.74):
            x = int(u * W)
            d.line([(x, 0), (x - 2, H // 3), (x + 1, H // 2), (x - 1, H * 3 // 4)], fill=ROCK_D)
    d.line([(0, 0), (W, 0)], fill="#e8d8c0")
    if H >= 6:
        d.line([(0, H - 1), (W, H - 1)], fill=ROCK_D)
        for i, x in enumerate(range(2, W - 2, 11)):
            r = 2 + (i * 5 + W) % 3
            d.ellipse([x - r - 1, H - r, x + r + 1, H + r], fill="#5c8c3c")
            d.ellipse([x - r, H - r + 1, x + 1, H], fill="#84b448")


def stonetop(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#d4c2ac")
    for i in range(max(1, W * H // 90)):
        x, y = (i * 23 + 5) % max(1, W), (i * 13 + i * i * 7) % max(1, H)
        d.ellipse([x - 4, y - 2, x + 4, y + 2], fill=("#decdb2", "#c6b4a4")[i % 2])
    speckle(d, W, H, ("#ecdfc2", "#b4a498", "#f4e8cc"), W * H // 18, 3, 0)
    if W >= 20 and H >= 20:
        for x, y, r in ((0.92, 0.3, 6), (0.06, 0.74, 5), (0.78, 0.94, 4), (0.12, 0.1, 4)):
            d.ellipse([x * W - r, y * H - r, x * W + r, y * H + r], fill="#8cb450")
            d.ellipse([x * W - r + 2, y * H - r + 1, x * W, y * H], fill="#b4d468")


block("root", (0.3, 1.4, -0.3), (12.6, 2.8, 9.2), ROCK, stone, up=stonetop)
block("root", (-0.7, 1.2, 0.3), (10.0, 2.4, 12.2), ROCK, stone, up=stonetop)
block("root", (-0.2, 3.2, -0.2), (11.4, 0.8, 10.6), "#d4c2ac", stone, up=stonetop)
block("root", (0.2, 3.17, 0.1), (10.8, 0.76, 9.4), "#d4c2ac", stone, up=stonetop, rot=(0, 22.5, 0))
block("root", (-5.6, 1.4, 3.6), (4.0, 2.8, 3.8), ROCK, stone, up=stonetop, rot=(0, 22.5, 0))
block("root", (5.9, 0.9, -3.8), (3.4, 1.8, 3.4), ROCK, stone, up=stonetop, rot=(0, -22.5, 0))
block("root", (-6.7, 0.65, -2.4), (2.0, 1.3, 2.4), ROCK_D, stone, rot=(0, -22.5, 0))
block("root", (3.4, 0.7, 6.2), (2.6, 1.4, 2.2), ROCK_D, stone, rot=(0, 22.5, 0))


def grass(seed):
    def fn(d, t, img):
        sw = S(TAU * t + seed)
        for i in range(9):
            x = 2 + i * 2.4
            h = 6 + (i * 5 + seed * 3) % 7
            d.polygon([(x - 1.4, 15), (x + 1.4, 15), (x + sw * (h / 9) + ((i % 3) - 1) * 2, 15 - h)],
                      fill=rgba(("#5c9c3c", "#84bc48", "#a8d458")[i % 3]))
        fx = 6 + seed * 5 % 12
        d.line([(fx, 15), (fx + sw, 5)], fill=rgba("#5c9c3c"))
        col = ("#ffffff", "#ff9cbc", "#ffe458", "#c8a4ff")[seed % 4]
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
            d.ellipse([fx + sw + dx - 1.5, 4 + dy - 1.5, fx + sw + dx + 1.5, 4 + dy + 1.5], fill=rgba(col))
        d.ellipse([fx + sw - 1, 3, fx + sw + 1, 5], fill=rgba("#f8a018"))
    return fn


for i, (c, f) in enumerate((((5.4, 1.5, -6.1), "z"), ((-5.3, 1.5, -5.2), "z"), ((6.8, 1.5, 1.6), "x"),
                             ((-6.9, 1.5, 0.8), "x"), ((1.5, 1.5, 6.15), "z"))):
    p.plane("root", c, (3.6, 2.6), img_art(24, 16, grass(i), True), facing=f)


def strand(d, t, img):
    """Soi len ngoan ngoeo tren mat da (nhin tu tren; tren anh = phia truoc nguoi xem la canh duoi)."""
    pts = []
    for i in range(41):
        u = i / 40
        pts.append((4 + u * 66, 10 + 6 * S(u * TAU * 1.6) * (1 - u * 0.3)))
    d.line(pts, fill=rgba(YARN_D), width=3)
    d.line(pts, fill=rgba(YARN_L), width=1)
    d.arc([30, 3, 42, 15], 0, 320, fill=rgba(YARN), width=2)


p.plane("root", (-0.6, 3.66, -4.2), (7.6, 2.2), img_art(76, 22, strand), facing="y")


def hang(d, t, img):
    sw = 1.2 * S(TAU * t)
    pts = [(5, 0), (6, 4), (4 + sw * 0.5, 9), (6 + sw, 14), (5 + sw, 17)]
    d.line(pts, fill=rgba(YARN_D), width=3)
    d.line(pts, fill=rgba(YARN_L), width=1)
    x = 5 + sw
    for dx in (-3, 0, 3):
        d.line([(x, 16), (x + dx, 21)], fill=rgba(YARN), width=1)


p.plane("root", (2.6, 2.3, -6.06), (1.2, 2.8), img_art(12, 22, hang, True))

# ---------------- cuon len ----------------
BALL = (-4.2, 5.3, -4.2)


def wool(seed):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=YARN)
        for k in range(-H, W + H, 3):
            if seed:
                d.line([(k, 0), (k + H, H)], fill=YARN_D)
                d.line([(k + 1, 0), (k + H + 1, H)], fill=YARN_L if k % 2 else YARN)
            else:
                d.line([(k, H), (k + H, 0)], fill=YARN_D)
                d.line([(k + 1, H), (k + H + 1, 0)], fill=YARN_L if k % 2 else YARN)
        if W >= 8 and H >= 8:
            d.arc([-W * 0.3, H * 0.35, W * 1.3, H * 1.6], 200, 340, fill=YARN_L, width=2)
            d.arc([-W * 0.3, H * 0.35 + 2, W * 1.3, H * 1.6 + 2], 200, 340, fill=YARN_D)
    return fn


p.bone("ball", BALL, "root")
block("ball", BALL, (3.1, 1.9, 1.9), YARN, wool(0))
block("ball", BALL, (1.9, 3.1, 1.9), YARN, wool(1))
block("ball", BALL, (1.9, 1.9, 3.1), YARN, wool(0), north=wool(1))
block("ball", BALL, (2.45, 2.45, 2.45), YARN, wool(1), north=wool(0))


def disc(seed):
    def fn(d, t, img):
        W = img.width
        d.ellipse([0, 0, W - 1, W - 1], fill=rgba(YARN), outline=rgba(YARN_D))
        for i, k in enumerate(range(-3, 4)):
            off = k * 5
            box = [-6 + off, 2 + seed * 3, W + 6 + off, W + 10] if seed % 2 else [2, -6 + off, W + 10, W + 6 + off]
            d.arc(box, 180 if seed % 2 else 90, 360 if seed % 2 else 270, fill=rgba((YARN_D, YARN_L)[i % 2]), width=2)
        d.ellipse([0, 0, W - 1, W - 1], outline=rgba(YARN_D))
        d.arc([4, 4, W - 5, W - 5], 190, 260, fill=rgba("#d8fff4"), width=2)
        out = Image.new("RGBA", img.size)
        m = Image.new("L", img.size)
        ImageDraw.Draw(m).ellipse([0, 0, W - 1, W - 1], fill=255)
        out.paste(img, (0, 0), m)
        img.paste(out)
    return fn


for i, f in enumerate(("z", "x", "y")):
    p.plane("ball", BALL, (3.7, 3.7), img_art(30, 30, disc(i)), facing=f)

# ---------------- chan sau ----------------
p.bone("than", (0, 3.8, 0.6), "bo")
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 2.9, 6.0, 1.4), "bo")
    block(b, (s * 3.05, 5.35, 1.3), (2.7, 3.4, 4.0), FUR, furspot)
    block(b, (s * 3.05, 5.5, 1.3), (3.2, 2.5, 3.0), FUR, furspot)
    block(b, (s * 3.2, 4.25, -1.4), (2.3, 1.3, 2.8), FUR, paw_up, north=toes)

# ---------------- than ----------------
block("than", (0, 6.9, 0.8), (5.4, 6.2, 4.8), FUR, fur, north=belly, south=backfur)
block("than", (0, 6.4, 0.9), (6.2, 4.6, 4.2), FUR, furspot, north=belly, south=backfur)
block("than", (0, 7.2, 0.9), (4.6, 6.6, 5.6), FUR, fur, north=belly, south=backfur, up=backfur)


def bib(d, t, img):
    """Yem long nguc: cac lon nhon ru xuong."""
    for row, (y, col) in enumerate(((2, MANE), (0, "#e48a3c"), (-2, MANE_L))):
        n = 7 - row
        for i in range(n):
            x = 4 + row * 3 + i * (36 - row * 6) / max(1, n - 1)
            ln = 9 + row + (7 - 7 * abs(i - (n - 1) / 2) / (n / 2))
            d.polygon([(x - 5, y + 2), (x + 5, y + 2), (x + (1 if i % 2 else -1), y + 2 + ln - row * 3)],
                      fill=rgba(col), outline=rgba(MANE_D))
    d.line([(12, 3), (32, 3)], fill=rgba("#f8ac58"), width=2)


p.plane("than", (0, 8.6, -2.9), (5.6, 3.0), img_art(44, 22, bib))

# ---------------- chan truoc ----------------
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"paw_{n}", (s * 1.65, 8.2, -1.6), "bo")
    block(b, (s * 1.65, 6.4, -2.15), (1.9, 3.9, 2.0), FUR, legf)
    block(b, (s * 1.7, 4.3, -2.7), (2.35, 1.4, 2.8), FUR, paw_up, north=toes)

# ---------------- duoi ----------------
p.bone("tail", (1.4, 4.4, 3.2), "bo")
block("tail", (1.8, 4.35, 4.3), (1.25, 1.2, 2.6), FUR, fur)
block("tail", (4.2, 4.35, 5.1), (3.9, 1.2, 1.2), FUR, fur)
block("tail", (6.6, 4.9, 5.1), (1.3, 1.8, 1.25), FUR, fur)
block("tail", (7.4, 6.6, 5.0), (1.2, 2.4, 1.2), FUR, fur)
block("tail", (7.8, 8.6, 4.8), (1.15, 2.0, 1.15), FUR, fur)
TIP = (7.9, 10.7, 4.7)
block("tail", TIP, (2.3, 2.2, 2.0), MANE, mane)
block("tail", (TIP[0], TIP[1] + 0.3, TIP[2]), (1.6, 3.2, 1.5), MANE, mane)


def tuft(d, t, img):
    sw = 1.4 * S(TAU * t)
    for x, y, col in ((5, 9, MANE_D), (10, 3, MANE), (16, 0, MANE_L), (21, 6, "#e48a3c"), (24, 12, MANE)):
        d.polygon([(8, 26), (x + sw - 1, y + 4), (x + sw, y), (x + sw + 3, y + 6), (20, 26)], fill=rgba(col), outline=rgba(MANE_D))
    d.line([(14, 22), (15 + sw, 7)], fill=rgba("#fcc470"), width=1)


p.plane("tail", (TIP[0], TIP[1] + 1.7, TIP[2]), (2.8, 3.0), img_art(28, 30, tuft, True))

# ---------------- dau ----------------
p.bone("head", (0, 10.0, -0.8), "than")
block("head", (0, 12.9, -1.5), (7.0, 5.8, 5.2), FUR, fur, north=face)
block("head", (0, 12.7, -1.5), (7.8, 4.2, 4.4), FUR, fur)
block("head", (0, 13.0, -1.5), (5.8, 6.6, 4.4), FUR, fur)
FZ = -4.1

for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.85, 13.2, FZ - 0.04), "head")
    p.plane(f"eye_{n}", (s * 1.85, 13.2, FZ - 0.06), (1.85, 2.05), eye("#8c5414", "#f4c430", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.85, 13.2, FZ - 0.1), "head")
    p.plane(f"lid_{n}", (s * 1.85, 13.2, FZ - 0.09), (1.95, 2.15), lid(INK))

block("head", (0, 11.25, -4.45), (3.2, 1.9, 1.0), CREAM, muzzle)
block("head", (0, 11.15, -4.4), (3.9, 1.4, 0.8), CREAM, muzzle)


def nose(d, t, img):
    d.polygon([(10, 1), (21, 1), (22, 3), (17, 8), (14, 8), (9, 3)], fill=rgba("#c4485c"), outline=rgba("#6c1c30"))
    d.line([(12, 2), (15, 2)], fill=rgba("#ffacb4"), width=1)
    d.line([(15.5, 8), (15.5, 11)], fill=rgba(INK), width=1)
    d.line([(9, 11), (11, 14), (14, 14), (15, 11), (16, 11), (17, 14), (20, 14), (22, 11)], fill=rgba(INK), width=1)
    for x, y in ((3, 7), (5, 11), (2, 12), (28, 7), (26, 11), (29, 12)):
        d.point((x, y), fill=rgba("#c48c50"))
        d.point((x + 1, y), fill=rgba("#c48c50"))


p.plane("head", (0, 11.25, -5.0), (3.2, 1.9), img_art(32, 19, nose))


def whisk(flip):
    def fn(d, t, img):
        k = S(TAU * 2 * t)
        for y0, y1 in ((3, 0), (6, 6), (9, 12)):
            d.line([(1, y0), (9, (y0 + y1) / 2 - 1), (17, y1 + k)], fill=rgba("#fffdf4"), width=1)
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


# world +x = ben trai anh
for s in (1, -1):
    p.plane("head", (s * 3.1, 11.15, -4.75), (2.8, 1.8), img_art(18, 13, whisk(s > 0), True))


def roar(d, t, img):
    d.ellipse([2, 0, 18, 15], fill=rgba("#7c1c30"), outline=rgba(INK))
    d.ellipse([5, 8, 15, 15], fill=rgba("#f4747c"))
    for x in (5, 12):
        d.polygon([(x, 1), (x + 3, 1), (x + 1.5, 6)], fill=rgba("#ffffff"))


p.bone("mom", (0, 10.95, -5.0), "head")
p.plane("mom", (0, 10.55, -5.08), (1.9, 1.55), img_art(21, 16, roar))

# ---------------- tai ----------------
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"ear_{n}", (s * 3.0, 15.4, -1.8), "head")
    block(b, (s * 3.3, 16.3, -2.3), (2.6, 2.0, 1.1), "#eca450", earf, north=earin, south=earback)
    block(b, (s * 3.3, 16.5, -2.3), (1.9, 2.5, 0.96), "#eca450", earf, north=earin, south=earback)

# ---------------- bom moi nhu ----------------
p.bone("bom", (0, 12.4, -0.6), "head")
block("bom", (0, 12.3, 0.2), (10.6, 5.8, 2.6), MANE, mane)
block("bom", (0, 12.5, 0.2), (9.0, 8.2, 2.4), MANE, mane)
block("bom", (0, 12.6, 0.3), (6.8, 9.4, 2.0), MANE, mane)
block("bom", (0, 12.4, 1.6), (6.6, 5.8, 1.0), MANE, mane)


def ruff(seed, scale=1.0, back=False):
    """Vanh long xu quanh mat: ba lop lon nhon toa tron."""
    def fn(d, t, img):
        W, H = img.size
        cx, cy = W / 2, H / 2
        for layer, (r, col, n) in enumerate(((1.0, MANE, 19), (0.93, "#e08034", 17), (0.82, "#f4a450", 15))):
            for i in range(n):
                a = TAU * (i + 0.5 * layer + seed * 0.3) / n
                jit = 1 - 0.07 * ((i * 7 + layer + seed) % 3)
                rx, ry = (W / 2 - 1) * r * jit * scale, (H / 2 - 1) * r * jit * scale
                tip = (cx + rx * math.cos(a + 0.12), cy + ry * S(a + 0.12))
                b0 = (cx + rx * 0.66 * math.cos(a - 0.27), cy + ry * 0.66 * S(a - 0.27))
                b1 = (cx + rx * 0.66 * math.cos(a + 0.27), cy + ry * 0.66 * S(a + 0.27))
                d.polygon([b0, tip, b1], fill=rgba(col), outline=rgba(MANE_D) if layer < 2 else rgba("#c4682c"))
        d.ellipse([cx - W * 0.33, cy - H * 0.33, cx + W * 0.33, cy + H * 0.33], fill=rgba(MANE if back else MANE_L))
        if back:
            for i in range(14):
                a = TAU * i / 14
                for r0, col in ((0.1, MANE_D), (0.2, MANE_L)):
                    d.line([(cx + W * r0 * math.cos(a), cy + H * r0 * S(a)),
                            (cx + W * (r0 + 0.12) * math.cos(a + 0.35), cy + H * (r0 + 0.12) * S(a + 0.35))], fill=rgba(col), width=2)
    return fn


p.plane("bom", (0, 12.4, -1.7), (15.0, 13.0), img_art(72, 62, ruff(0)))
p.plane("bom", (0, 12.3, 2.15), (12.6, 11.4), img_art(60, 54, ruff(1, back=True)))


for s in (1, -1):
    p.plane("bom", (s * 5.38, 12.3, 0.3), (7.4, 10.8), img_art(38, 54, ruff(2 if s > 0 else 3, back=True)), facing="x")


def cowlick(d, t, img):
    sw = 1.2 * S(TAU * t)
    for base, tx, ty, col in ((10, 3, 5, "#f4a450"), (22, 30, 6, "#f4a450"), (16, 18, 0, "#ffd078"), (14, 9, 2, "#fcb860")):
        d.polygon([(base - 5, 17), (tx + sw, ty), (base + 5, 17)], fill=rgba(col), outline=rgba(MANE_D))


p.bone("chom", (0, 16.2, -2.9), "head")
p.plane("chom", (0, 16.9, -3.0), (4.2, 2.5), img_art(32, 18, cowlick, True))


def daisy(d, t, img):
    d.polygon([(14, 14), (21, 17), (19, 20)], fill=rgba("#6cac40"), outline=rgba("#3c742c"))
    for i in range(8):
        a = TAU * i / 8
        x, y = 10 + 6 * math.cos(a), 10 + 6 * S(a)
        d.ellipse([x - 3.2, y - 3.2, x + 3.2, y + 3.2], fill=rgba("#ffffff"), outline=rgba("#a8a4d0"))
    d.ellipse([6, 6, 14, 14], fill=rgba("#ffc820"), outline=rgba("#c87808"))
    d.point((8, 8), fill=rgba("#fff4b0"))


p.plane("bom", (-4.7, 14.9, -3.5), (2.6, 2.6), img_art(22, 22, daisy), glow=True)

# ---------------- buom, nang, tim, zz, tieng gam ----------------
BUOM = (-7.0, 15.4, -2.6)


def butterfly(d, t, img):
    k = 0.45 + 0.55 * abs(math.cos(math.pi * t * 4))
    c = 14
    for s in (-1, 1):
        d.ellipse([min(c, c + s * 13 * k), 1, max(c, c + s * 13 * k), 13], fill=rgba("#ffd428"), outline=rgba("#a85c08"))
        d.ellipse([min(c, c + s * 9 * k), 11, max(c, c + s * 9 * k), 20], fill=rgba("#ff9c28"), outline=rgba("#a84c08"))
        d.ellipse([c + s * 7 * k - 2, 5, c + s * 7 * k + 2, 9], fill=rgba("#fffdf0"))
    d.rounded_rectangle([c - 1, 5, c + 1, 18], 1, fill=rgba("#4c2414"))
    d.line([(c, 5), (c - 4, 0)], fill=rgba("#4c2414"))
    d.line([(c, 5), (c + 4, 0)], fill=rgba("#4c2414"))


p.bone("float_buom", BUOM, "root")
p.plane("float_buom", BUOM, (3.3, 2.6), img_art(29, 22, butterfly, True), glow=True)
for i, c in enumerate(((6.6, 16.6, -1.0), (-6.2, 9.0, 1.0), (4.2, 19.0, 0.5))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.6, 1.6), twinkle(("#fff2a0", "#ffffff", "#ffd050")[i]), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 84, 110, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (70, 30, 60, 255)), (0, (255, 244, 214, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (-6.4, 18.4, -3.0), "root")
p.plane("float_tim", (-6.4, 18.4, -3.0), (4.2, 3.6), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-7.2, 18.4, -3.0), "root")
p.plane("float_zz", (-7.2, 18.4, -3.0), (4.6, 4.6), img_art(18, 18, zzz, True), glow=True)


def gam(d, t, img):
    """Song am toe ra hai ben mieng."""
    W, H = img.size
    g = (t * 3) % 1
    for s in (-1, 1):
        cx = W / 2 + s * 16
        for i in range(3):
            r = 8 + 8 * i + 6 * g
            a0 = -38 if s > 0 else 142
            box = [cx - r, H / 2 - r, cx + r, H / 2 + r]
            d.arc(box, a0, a0 + 76, fill=rgba("#8c3c1c"), width=4)
            d.arc([box[0] + 1, box[1] + 1, box[2] - 1, box[3] - 1], a0 + 3, a0 + 73, fill=rgba("#fff0a0"), width=2)


p.bone("float_gam", (0, 11.0, -5.6), "root")
p.plane("float_gam", (0, 11.0, -5.6), (17.0, 8.0), img_art(102, 48, gam, True), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "head", "bom", "chom", "tail", "leg_l", "leg_r", "paw_l", "paw_r", "ear_l", "ear_r", "ball")
EXTRA = ("float_tim", "float_zz", "float_gam")


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "mom", "scale", lambda k: HIDE)
    p.animate(anim, "bom", "scale", lambda k: SHOW)
    p.animate(anim, "than", "position", lambda k: (0, 0.18 * S(TAU * 2 * k), 0))
    p.animate(anim, "tail", "rotation", lambda k: (0, 22.5 * round(S(TAU * 2 * k)) if 0.1 < k < 0.9 else 0, 0))
    p.animate(anim, "float_buom", "position", lambda k: (1.0 * S(TAU * k), 0.9 * S(TAU * 2 * k), 0.6 * math.cos(TAU * k) - 0.6))
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 3)), 0))

# cho: ngo quanh, roi vo cuon len: bong lan ra, lan ve
swat = lambda k: max(win(k, 0.40, 0.54), win(k, 0.60, 0.74))
roll = lambda k: max(0.0, S(math.pi * min(1.0, max(0.0, (k - 0.46) / 0.46))))
p.animate("idle", "paw_r", "rotation", lambda k: (-45 * swat(k), 0, 0))
p.animate("idle", "paw_r", "position", lambda k: (0.7 * swat(k), 0.35 * swat(k), 0))
p.animate("idle", "ball", "position", lambda k: (1.7 * roll(k), 1.1 * max(0.0, S(math.pi * (k - 0.74) / 0.14)) if 0.74 < k < 0.88 else 0, 0))
p.animate("idle", "ball", "rotation", lambda k: (0, 0, -90 * round(roll(k) * 2)))
p.animate("idle", "head", "rotation", lambda k: (8 * win(k, 0.4, 0.82), 0, -10 * win(k, 0.4, 0.82) + 12 * win(k, 0.08, 0.3)))
p.animate("idle", "ear_l", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.24 or 0.28 < k < 0.32 else 0))
blink("idle", lambda k: 0.17 < k < 0.21 or 0.9 < k < 0.94)

# di chuyen: phi nhong nhong, bong nay theo
hop = lambda k: abs(S(TAU * k))
p.animate("fly", "bo", "position", lambda k: (0, 0.6 + 1.6 * hop(k), 0))
p.animate("fly", "head", "position", lambda k: (0, -0.25 * hop(k), -0.3))
for n, ph in (("l", 0), ("r", 0.6)):
    p.animate("fly", f"paw_{n}", "rotation", lambda k, ph=ph: (-22.5 - 22.5 * round(S(TAU * 2 * k + ph)), 0, 0))
    p.animate("fly", f"leg_{n}", "rotation", lambda k, ph=ph: (22.5 * round(0.5 + 0.5 * S(TAU * 2 * k + ph)), 0, 0))
p.animate("fly", "ear_l", "rotation", lambda k: (0, 0, -22.5 * round(hop(k))))
p.animate("fly", "ear_r", "rotation", lambda k: (0, 0, 22.5 * round(hop(k))))
p.animate("fly", "ball", "position", lambda k: (1.3, 0.6 + 2.6 * abs(S(TAU * k + 0.9)), -0.9))
p.animate("fly", "ball", "rotation", lambda k: (360 * k, 0, 0))

# vui: nhun, nhay len xoay mot vong, tung cuon len cao
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.75)))
p.animate("happy", "bo", "position", lambda k: (0, 3.2 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.22) / 0.5)), 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"paw_{n}", "rotation", lambda k: (-22.5 if 0.1 < k < 0.21 or 0.74 < k < 0.86 else 0, 0, 0))
    p.animate("happy", f"paw_{n}", "position", lambda k, s=s: (-s * 0.35 * air(k), 0.5 * air(k), -0.35 * air(k)))
    p.animate("happy", f"ear_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * round(S(TAU * 3 * k))))
p.animate("happy", "ball", "position", lambda k: (2.2 * air(k), 8.0 * air(k), 0))
p.animate("happy", "ball", "rotation", lambda k: (0, 0, 720 * k))
p.animate("happy", "float_tim", "scale", pop(0.2, 0.96))
p.animate("happy", "bom", "scale", lambda k: (1 + 0.08 * air(k),) * 3)
blink("happy", lambda k: 0.18 < k < 0.82)

# chao: vay tay, roi lay hoi va gam be xiu cho bom xu to
wave = lambda k: win(k, 0.06, 0.44)
p.animate("greet", "paw_l", "rotation", lambda k: (-67.5 * wave(k), 0, (22.5 if int(k * 16) % 2 else 0) * wave(k)))
p.animate("greet", "paw_l", "position", lambda k: (-0.6 * wave(k), 0.7 * wave(k), -0.3 * wave(k)))
loud = lambda k: win(k, 0.52, 0.9)
p.animate("greet", "head", "rotation", lambda k: (0, 0, 14 * wave(k) + (14 * loud(k) * S(TAU * 6 * k))))
p.animate("greet", "head", "position", lambda k: (0, 0.35 * loud(k), 0))
p.animate("greet", "mom", "scale", lambda k: SHOW if 0.52 < k < 0.9 else HIDE)
p.animate("greet", "bom", "scale", lambda k: (1 + loud(k) * (0.14 + 0.03 * S(TAU * 8 * k)),) * 3)
p.animate("greet", "float_gam", "scale", pop(0.54, 0.94))
p.animate("greet", "tail", "rotation", lambda k: (0, 22.5 if int(k * 10) % 2 else 0, 0))
p.animate("greet", "float_tim", "scale", pop(0.08, 0.45))
blink("greet", lambda k: 0.54 < k < 0.88)

# ngu: guc dau, om cuon len
p.animate("sleep", "head", "position", lambda k: (0, -1.5 + 0.2 * S(TAU * k), -0.5))
p.animate("sleep", "head", "rotation", lambda k: (8, 0, 22.5))
p.animate("sleep", "than", "position", lambda k: (0, 0.2 * S(TAU * k), 0))
p.animate("sleep", "tail", "rotation", still)
p.animate("sleep", "ball", "position", lambda k: (-0.6, 0, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("sleep", f"ear_{n}", "rotation", lambda k, s=s: (0, 0, -s * 22.5))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_buom", "position", lambda k: (-4.6, 1.5 + 0.15 * S(TAU * k), 1.2))
blink("sleep", lambda k: True)

p.spawn_style, p.despawn_style = "pop", "rise"
p.save()

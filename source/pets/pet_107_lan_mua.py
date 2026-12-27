"""Lan Mua Khai Xuan (huyen thoai): lan mua do vang dau to, mi mat chop, mieng dop, guong chieu yeu tren tran,
qua bong, vien long trang, than ngan vay ngu sac, dung tren mai hoa thung; phao treo no, hoa giay bay, nha lien khai xuan."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import twinkle

p = Pet(107, "lan_mua", "Lan Mua Khai Xuan", "[huyen thoai] thu",
        "Lan mua tren mai hoa thung: mi chop mieng dop, guong tran, qua bong, phao no; vui thi nhay xoay, chao thi nha lien khai xuan")

RED, RED_L, RED_D = "#e42a2c", "#ff6248", "#a0121e"
GOLD, GOLD_L, GOLD_D = "#ffc62c", "#fff09a", "#c07c10"
FUR, FUR_S, FUR_D = "#fff8ec", "#eeddd0", "#cdb4ac"
GREEN, GREEN_L, GREEN_D = "#1cae6c", "#6ce49c", "#0c7048"
PINK, BLUE, INK = "#ff5c9c", "#2c90e4", "#2c0a12"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def block(bone, c, sz, color, fn, up=None, back=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), fn), "south": draw(*px(w, h), back or fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


# ---------------- hoa tiet ----------------
def fur(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FUR)
    for j, y in enumerate(range(1, H + 4, 4)):
        for x in range((j % 2) * 2 - 1, W + 3, 4):
            d.line([(x, y - 2), (x + 1, y + 1)], fill=FUR_S)
            d.point((x + 1, y + 1), fill=FUR_D)


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    x = int((t * 2 % 1) * (W + H + 12)) - H - 6
    d.line([(x, H), (x + H, 0)], fill=GOLD_L, width=2)


gold.animated = True


def redface(d, t, W, H):
    """Da dau lan: do, van xoay vang va cham xanh."""
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=RED_L)
    d.line([(0, H - 1), (W, H - 1)], fill=RED_D)
    for j, y in enumerate(range(4, H - 2, 10)):
        for x in range(3 + (j % 2) * 6, W - 2, 13):
            d.arc([x - 4, y - 4, x + 4, y + 4], 30, 330, fill=GOLD)
            d.arc([x - 2, y - 2, x + 2, y + 2], 200, 140, fill=GOLD_L)
            d.point((x + 6, y + 3), fill=(GREEN_L, FUR, PINK)[(x + j) % 3])


def redtop(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    cx = W // 2
    for i, (half, col) in enumerate(((5, GOLD), (3, GREEN), (1, GOLD_L))):
        d.rectangle([cx - half, 0, cx + half, H], fill=col)
    for y in range(2, H, 4):
        d.line([(cx - 5, y), (cx, y + 2), (cx + 5, y)], fill=RED_D)
    for y in range(3, H, 6):
        for x in (3, W - 5):
            d.ellipse([x - 1, y - 1, x + 2, y + 2], fill=GOLD)


SCALE_ROWS = (RED, GOLD, GREEN, RED_L, BLUE, PINK)


def scales(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED_D)
    rows = list(range(0, H + 4, 4))
    for j, y in reversed(list(enumerate(rows))):
        col = SCALE_ROWS[j % 6]
        for x in range((j % 2) * 3 - 3, W + 6, 6):
            d.pieslice([x - 3, y - 4, x + 3, y + 3], 0, 180, fill=col, outline=GOLD_L)
            d.point((x, y), fill=FUR)
    gx = int(t * (W + 16)) - 8
    d.line([(gx, 0), (gx - 4, H)], fill="#fff6c8")


scales.animated = True


def belly(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    for y in range(2, H, 4):
        d.line([(0, y), (W, y)], fill=GOLD_D)
        d.line([(0, y + 1), (W, y + 1)], fill=GOLD_L)


def trouser(d, t, W, H):
    """Quan lan: soc ngu sac hinh chu V."""
    d.rectangle([0, 0, W, H], fill=RED)
    for j, y in enumerate(range(-2, H + 2, 3)):
        col = (GOLD, RED, GREEN, RED)[j % 4]
        d.line([(0, y), (W // 2, y + 2), (W, y)], fill=col, width=2)


def cuff(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([0, H // 2, W, H], fill=FUR)
    for x in range(0, W + 2, 3):
        d.line([(x, H // 2 - 1), (x + 1, H // 2 + 1)], fill=FUR)
        d.point((x + 1, H - 1), fill=FUR_D)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)


def paw(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=FUR)
    d.line([(0, H - 1), (W, H - 1)], fill=RED_D)
    for x in range(W // 4, W - 1, max(2, W // 4)):
        d.line([(x, H // 2), (x, H - 1)], fill=GOLD_D)


def pole(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#b4301c")
    d.line([(0, 0), (0, H)], fill="#e86038")
    d.line([(W - 1, 0), (W - 1, H)], fill="#701408")
    for y in range(3, H, 9):
        d.rectangle([0, y, W, y + 1], fill=GOLD)
        d.line([(0, y + 2), (W, y + 2)], fill=GOLD_D)


def cap(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)


def plum(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD_D)
    c = (min(W, H) - 1) / 2
    cx, cy = (W - 1) / 2, (H - 1) / 2
    d.ellipse([0, 0, W - 1, H - 1], fill=RED_D, outline=GOLD_L)
    for i in range(5):
        a = TAU * i / 5 - TAU / 4
        x, y = cx + c * 0.52 * math.cos(a), cy + c * 0.52 * S(a)
        d.ellipse([x - c * 0.34, y - c * 0.34, x + c * 0.34, y + c * 0.34], fill="#ff8cb0")
    d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=GOLD_L)


def green(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GREEN)
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD)
    if min(W, H) >= 7:
        d.rectangle([3, 3, W - 4, H - 4], fill=PINK, outline=GOLD_L)


def dark(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#5c0a18")
    for x in range(2, W, 5):
        d.line([(x, 1), (x, H - 2)], fill="#7c1424")


def tongue(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ff6c88")
    d.line([(W // 2, 0), (W // 2, H)], fill="#d43c60")
    d.line([(0, 0), (W, 0)], fill="#ffa4b4")


def lettuce(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#54c43c")
    for x in range(1, W, 3):
        d.line([(x, H), (x + 1, 1)], fill="#a8ee6c")
    for x in range(0, W, 2):
        d.point((x, 0), fill="#d4ffa0")


# ---------------- san + mai hoa thung ----------------
def mat(d, t, img):
    c = 47.5
    d.ellipse([3, 3, 92, 92], fill=rgba(RED_D), outline=rgba(GOLD_L))
    d.ellipse([7, 7, 88, 88], outline=rgba(GOLD), width=2)
    d.ellipse([20, 20, 75, 75], fill=rgba(RED), outline=rgba(GOLD), width=2)
    for i in range(18):
        a = TAU * (i / 18 + t / 18)
        x, y = c + 34 * math.cos(a), c + 34 * S(a)
        d.arc([x - 4, y - 4, x + 4, y + 4], math.degrees(a), math.degrees(a) + 270, fill=rgba(GOLD), width=1)
    for i in range(36):
        a = TAU * i / 36
        d.point((c + 41 * math.cos(a), c + 41 * S(a)), fill=rgba((GOLD_L, "#ff8cb0")[i % 2]))


p.plane("root", (0, 0.15, 0.8), (16, 16), img_art(96, 96, mat, True), facing="y")


def post(x, z, top, w=1.5, cw=2.7):
    block("root", (x, (top - 0.6) / 2 + 0.05, z), (w, top - 0.7, w), "#b4301c", pole)
    block("root", (x, top - 0.3, z), (cw, 0.6, cw), GOLD, cap, up=plum)


for s in (1, -1):
    post(s * 3.3, -1.9, 4.4)
    post(s * 2.7, 4.9, 4.4)
post(0, -6.6, 2.5, 1.2, 2.4)

# "thai thanh": rau xanh + li xi tren cot giua
block("root", (0, 3.1, -6.6), (2.0, 1.1, 1.4), "#54c43c", lettuce)
block("root", (0, 3.45, -6.6), (1.2, 1.5, 1.8), "#54c43c", lettuce)


def lixi(d, t, img):
    d.rectangle([1, 0, 12, 17], fill=rgba(RED), outline=rgba(GOLD))
    d.polygon([(1, 0), (12, 0), (6.5, 5)], fill=rgba(RED_D), outline=rgba(GOLD))
    d.ellipse([3, 7, 10, 14], fill=rgba(GOLD), outline=rgba(GOLD_L))
    d.rectangle([6, 9, 7, 12], fill=rgba(RED_D))


p.plane("root", (0, 2.8, -7.55), (1.5, 2.1), img_art(14, 18, lixi))

# ---------------- chan ----------------
p.bone("bo", (0, 8.0, 0.5), "root")
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"paw_{n}", (s * 3.3, 9.4, -1.2), "bo")
    block(b, (s * 3.3, 8.2, -1.4), (2.1, 3.0, 2.1), RED, trouser)
    block(b, (s * 3.3, 6.0, -1.7), (2.3, 1.5, 2.3), FUR, cuff)
    block(b, (s * 3.3, 4.95, -2.2), (2.4, 1.1, 3.0), GOLD, paw)
    b = p.bone(f"leg_{n}", (s * 2.7, 9.0, 5.0), "bo")
    block(b, (s * 2.7, 7.8, 5.1), (2.3, 2.6, 2.5), RED, trouser)
    block(b, (s * 2.7, 6.0, 4.9), (2.2, 1.5, 2.2), FUR, cuff)
    block(b, (s * 2.7, 4.95, 4.5), (2.4, 1.1, 2.9), GOLD, paw)

# ---------------- than ----------------
p.bone("than", (0, 9.5, 1.0), "bo")
block("than", (0, 10.1, 3.2), (6.2, 4.6, 5.8), RED, scales)
block("than", (0, 9.9, 3.2), (7.2, 3.2, 4.8), RED, scales)
block("than", (0, 10.3, 3.2), (4.8, 5.6, 4.8), RED, scales)
block("than", (0, 10.5, 6.0), (4.6, 4.2, 1.4), RED, scales)
block("than", (0, 7.9, 2.6), (4.4, 0.8, 4.6), GOLD, belly)


def spine(d, t, img):
    for i in range(6):
        x = 2 + i * 9
        sw = 2 * S(TAU * t + i)
        col = (GOLD, GREEN, PINK, GOLD, BLUE, GOLD)[i]
        d.polygon([(x, 19), (x + 2 + sw, 5), (x + 7 + sw, 1), (x + 7, 9), (x + 10, 19)], fill=rgba(col), outline=rgba(RED_D))
        d.line([(x + 4, 16), (x + 5 + sw, 6)], fill=rgba(FUR))


p.plane("than", (0, 13.9, 3.6), (6.6, 2.4), img_art(55, 20, spine, True), facing="x")


def drape(d, t, img):
    W, H = img.size
    d.rectangle([0, 0, W, 3], fill=rgba(GOLD), outline=rgba(GOLD_D))
    for i in range(4):
        x = i * 11
        sw = int(round(S(TAU * t + i * 1.4)))
        col = (GREEN, GOLD, PINK, BLUE)[i]
        d.pieslice([x, -8 + sw, x + 11, 14 + sw], 0, 180, fill=rgba(col), outline=rgba(FUR))
        d.ellipse([x + 3, 6 + sw, x + 8, 10 + sw], fill=rgba(GOLD_L), outline=rgba(RED_D))
        for k in range(1, 11, 2):
            yy = 14 + sw - abs(k - 5.5) * 1.1
            d.line([(x + k, yy - 2), (x + k, yy + 3 + (k % 4 == 1))], fill=rgba(FUR))


for s in (1, -1):
    p.plane("than", (s * 3.68, 8.4, 3.2), (5.8, 2.6), img_art(44, 20, drape, True), facing="x")


def seal(d, t, img):
    """Phu hieu may vang sau lung."""
    d.ellipse([1, 1, 30, 30], fill=rgba(GOLD), outline=rgba(GOLD_D), width=2)
    d.ellipse([5, 5, 26, 26], fill=rgba(RED), outline=rgba(GOLD_L))
    for i in range(5):
        a = TAU * (i / 5 + t / 5) - TAU / 4
        x, y = 15.5 + 6 * math.cos(a), 15.5 + 6 * S(a)
        d.ellipse([x - 3.5, y - 3.5, x + 3.5, y + 3.5], fill=rgba(FUR), outline=rgba(PINK))
    d.ellipse([12, 12, 19, 19], fill=rgba(GOLD), outline=rgba(GOLD_D))


p.plane("than", (0, 10.4, 6.73), (3.9, 3.9), img_art(32, 32, seal, True))

p.bone("tail", (0, 11.8, 6.5), "than")
block("tail", (0, 12.4, 7.3), (1.4, 1.8, 1.4), RED, scales)
block("tail", (0, 14.0, 7.9), (1.2, 1.8, 1.2), GOLD, belly)
block("tail", (0, 15.5, 7.9), (2.6, 1.6, 2.0), FUR, fur)
block("tail", (0, 15.7, 7.9), (1.7, 2.7, 1.5), FUR, fur)

# ---------------- dau ----------------
p.bone("head", (0, 11.6, 0.2), "bo")
block("head", (0, 14.7, -2.6), (10.4, 5.8, 5.4), RED, redface, up=redtop)
block("head", (0, 15.0, -2.6), (8.4, 7.8, 5.0), RED, redface, up=redtop)
block("head", (0, 14.6, -2.45), (9.2, 6.6, 6.5), RED, redface, up=redtop)


def mane(d, t, img):
    """Vien long quanh dau: chum long trang dau vang hong."""
    W, H = img.size
    cx, cy = (W - 1) / 2, (H - 1) / 2
    for ring, (rx, ry, col, n) in enumerate(((0.99, 0.99, GOLD, 26), (0.93, 0.93, FUR, 22))):
        pts = []
        for i in range(n * 2):
            a = TAU * i / (n * 2)
            k = 1.0 if i % 2 == 0 else 0.84
            if i % 2 == 0:
                k += 0.025 * S(TAU * t * 2 + i)
            k = min(1.0, k)
            pts.append((cx + cx * rx * k * math.cos(a), cy + cy * ry * k * S(a)))
        d.polygon(pts, fill=rgba(col), outline=rgba(GOLD_D if ring == 0 else FUR_D))
    for i in range(22):
        a = TAU * i / 22
        d.line([(cx + cx * 0.68 * math.cos(a), cy + cy * 0.68 * S(a)), (cx + cx * 0.84 * math.cos(a), cy + cy * 0.84 * S(a))],
               fill=rgba(FUR_S), width=2)


p.plane("head", (0, 14.6, -1.3), (13.4, 11.0), img_art(80, 66, mane, True))


def backhead(d, t, img):
    """Sau gay: mat troi vang + 3 tua lua ngu sac."""
    W, H = img.size
    cx = W // 2
    for i, col in enumerate((GREEN, GOLD, PINK, GOLD, GREEN)):
        x = 6 + i * 9
        sw = 1.5 * S(TAU * t + i)
        d.polygon([(x - 4, 22), (x + 4, 22), (x + 3 + sw, 39), (x + sw, 35), (x - 3 + sw, 39)], fill=rgba(col), outline=rgba(GOLD_L))
    for i in range(12):
        a = TAU * (i / 12 + t / 12)
        d.polygon([(cx + 15 * math.cos(a), 15 + 15 * S(a)), (cx + 10 * math.cos(a - 0.22), 15 + 10 * S(a - 0.22)),
                   (cx + 10 * math.cos(a + 0.22), 15 + 10 * S(a + 0.22))], fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.ellipse([cx - 11, 4, cx + 11, 26], fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.ellipse([cx - 8, 7, cx + 8, 23], fill=rgba(RED), outline=rgba(GOLD_L))
    for a0 in (0, 180):
        d.pieslice([cx - 6, 9, cx + 6, 21], a0 + 90, a0 + 270, fill=rgba(FUR if a0 else GREEN))
    d.ellipse([cx - 3, 9, cx + 3, 15], fill=rgba(FUR))
    d.ellipse([cx - 3, 15, cx + 3, 21], fill=rgba(GREEN))
    d.ellipse([cx - 1, 11, cx + 1, 13], fill=rgba(GREEN))
    d.ellipse([cx - 1, 17, cx + 1, 19], fill=rgba(FUR))


p.plane("head", (0, 14.8, 0.86), (8.0, 7.2), img_art(44, 40, backhead, True))

# vien long ma (khoi) hai ben
for s in (1, -1):
    block("head", (s * 5.3, 15.4, -4.0), (1.0, 2.2, 1.8), FUR, fur)
    block("head", (s * 5.5, 13.2, -3.8), (1.3, 2.4, 2.0), FUR, fur)
    block("head", (s * 5.1, 11.4, -3.6), (1.2, 1.7, 2.0), FUR, fur)

# ---------------- mat ----------------
FZ = -5.7


def bigeye(d, t, img):
    d.ellipse([0, 0, 19, 19], fill=rgba(GOLD), outline=rgba(INK))
    d.ellipse([2, 2, 17, 17], fill=rgba("#ffffff"), outline=rgba(GOLD_D))
    d.ellipse([4, 4, 16, 17], fill=rgba("#38d498"), outline=rgba(GREEN_D))
    d.ellipse([6, 6, 14, 15], fill=rgba(INK))
    d.ellipse([6, 5, 10, 9], fill=rgba("#ffffff"))
    d.rectangle([12, 13, 13, 14], fill=rgba("#ffffff"))


def biglid(d, t, img):
    d.ellipse([0, 0, 19, 19], fill=rgba(RED), outline=rgba(INK))
    d.ellipse([2, 2, 17, 17], outline=rgba(GOLD))
    d.chord([0, 0, 19, 19], 20, 160, fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.arc([2, 3, 17, 14], 20, 160, fill=rgba(INK), width=2)
    for x, y in ((3, 13), (6, 15), (9, 16), (13, 15), (16, 13)):
        d.line([(x, y - 1), (x + (x - 9.5) * 0.2, y + 2)], fill=rgba(INK))


for s, n in ((1, "l"), (-1, "r")):
    block("head", (s * 2.65, 15.15, -5.85), (3.3, 3.3, 0.6), GOLD, gold)
    p.bone(f"eye_{n}", (s * 2.65, 15.15, -6.2), "head")
    p.plane(f"eye_{n}", (s * 2.65, 15.15, -6.2), (3.4, 3.4), img_art(20, 20, bigeye), glow=True)
    p.bone(f"lid_{n}", (s * 2.65, 15.15, -6.24), "head")
    p.plane(f"lid_{n}", (s * 2.65, 15.15, -6.24), (3.45, 3.45), img_art(20, 20, biglid))
    # long may xu
    p.bone(f"may_{n}", (s * 2.6, 17.2, -5.8), "head")
    block(f"may_{n}", (s * 2.7, 17.3, -5.95), (3.2, 0.9, 1.3), FUR, fur)
    block(f"may_{n}", (s * 4.45, 17.6, -5.75), (1.3, 1.3, 1.1), FUR, fur)

    def blush(d, t, img):
        d.ellipse([0, 0, 11, 7], fill=rgba(PINK), outline=rgba(GOLD_L))
        d.ellipse([3, 2, 6, 4], fill=rgba("#ffb0d0"))

    p.plane("head", (s * 3.9, 13.0, -5.73), (1.8, 1.2), img_art(12, 8, blush))


# ---------------- guong chieu yeu + sung ----------------
def mirror(d, t, img):
    for i in range(8):
        a = TAU * i / 8
        d.line([(15.5, 15.5), (15.5 + 15 * math.cos(a), 15.5 + 15 * S(a))], fill=rgba(GOLD_L), width=2)
    d.ellipse([4, 4, 27, 27], fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.ellipse([7, 7, 24, 24], fill=rgba("#bfe8ff"), outline=rgba("#3c7cb4"), width=2)
    d.chord([9, 9, 22, 22], 300, 130, fill=rgba("#7cc0f0"))
    x = 9 + int(t * 2 % 1 * 12)
    d.line([(x - 2, 19), (x + 3, 11)], fill=rgba("#ffffff"), width=2)
    d.ellipse([10, 10, 13, 13], fill=rgba("#ffffff"))


block("head", (0, 18.0, -5.4), (2.8, 2.0, 0.8), GOLD, gold)
block("head", (0, 18.0, -5.4), (2.0, 2.8, 0.76), GOLD, gold)
p.plane("head", (0, 18.0, -5.86), (3.5, 3.5), img_art(32, 32, mirror, True), glow=True)

block("head", (0, 19.4, -3.2), (1.7, 1.2, 1.7), GOLD, gold)
block("head", (0, 20.5, -3.0), (1.2, 1.1, 1.2), GREEN, green)
block("head", (0, 21.4, -2.8), (0.8, 0.9, 0.8), GOLD, gold)


# ---------------- mui + mom ----------------
def nose(d, t, W, H):
    gold(d, t, W, H)
    for x in (2, W - 5):
        d.ellipse([x, H // 2 - 1, x + 2, H // 2 + 2], fill=RED_D)
    d.line([(W // 2, 2), (W // 2, H)], fill=GOLD_D)


nose.animated = True


def lip(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED_L)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    for x in range(2, W, 7):
        d.arc([x - 3, 0, x + 3, H - 1], 180, 360, fill=GOLD)
        d.point((x, H // 2), fill=FUR)
    d.rectangle([0, H - 2, W, H], fill=GOLD)


block("head", (0, 14.35, -5.95), (1.5, 1.6, 0.8), RED, redface)
block("head", (0, 13.25, -6.4), (2.9, 1.7, 1.7), GOLD, nose)
block("head", (0, 12.05, -5.9), (8.6, 1.5, 2.2), RED_L, lip)
block("head", (0, 11.0, -3.6), (7.2, 1.3, 4.2), "#5c0a18", dark)


def teeth(up):
    def fn(d, t, img):
        W, H = img.size
        for i, x in enumerate(range(1, W - 5, 6)):
            big = i in (0, 6)
            h = H - 1 if big else H - 4
            pts = [(x, 0), (x + 5, 0), (x + 2.5, h)] if not up else [(x, H - 1), (x + 5, H - 1), (x + 2.5, H - 1 - h)]
            d.polygon(pts, fill=rgba("#ffffff"), outline=rgba(FUR_D))
    return fn


p.plane("head", (0, 10.85, -6.86), (7.6, 1.0), img_art(43, 8, teeth(False)))

p.bone("jaw", (0, 11.2, -0.8), "head")


def chin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([0, 0, W, 1], fill=GOLD)
    for x in range(3, W, 8):
        d.ellipse([x - 2, 2, x + 2, H - 1], fill=GREEN, outline=GOLD_L)


block("jaw", (0, 9.75, -4.2), (8.0, 1.3, 4.8), RED, chin, up=dark)
block("jaw", (0, 10.45, -4.7), (3.2, 0.4, 3.6), "#ff6c88", tongue)
p.plane("jaw", (0, 10.75, -6.63), (6.6, 0.85), img_art(37, 7, teeth(True)))
block("jaw", (0, 8.8, -4.6), (6.0, 0.8, 3.6), FUR, fur)


def beard(d, t, img):
    W, H = img.size
    for i in range(13):
        x = 3 + i * 3.7
        ln = H - 3 - abs(i - 6) * 1.6 + 1.5 * S(TAU * t + i)
        d.polygon([(x - 3, 0), (x + 3, 0), (x + 1 + S(TAU * t + i), ln)], fill=rgba(FUR if i % 2 else FUR_S), outline=rgba(FUR_D))
    d.rectangle([0, 0, W, 1], fill=rgba(GOLD))


p.plane("jaw", (0, 7.9, -6.5), (6.8, 2.4), img_art(52, 20, beard, True))


# ---------------- tai + qua bong ----------------
def earfn(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GREEN)
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD)
    if min(W, H) >= 7:
        d.ellipse([2, 2, W - 3, H - 2], fill=PINK, outline=GOLD_L)


def pom(base, light, dk):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        for i in range(max(4, W * H // 4)):
            x, y = (i * 5 + i // 3) % max(1, W), (i * 3 + i // 2) % max(1, H)
            d.point((x, y), fill=(light, dk, light)[i % 3])
    return fn


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"ear_{n}", (s * 4.6, 17.6, -1.9), "head")
    block(b, (s * 5.5, 18.3, -2.0), (2.4, 2.2, 0.9), GREEN, earfn)
    block(b, (s * 6.2, 19.7, -2.0), (1.2, 1.0, 0.8), GREEN, earfn)
    block(b, (s * 6.4, 20.55, -2.0), (0.9, 0.8, 0.9), FUR, fur)
    b = p.bone(f"anten_{n}", (s * 2.5, 18.4, -3.4), "head")
    block(b, (s * 2.7, 19.7, -3.4), (0.35, 2.6, 0.35), GOLD, gold)
    fn = pom(RED, "#ff9c8c", RED_D) if s > 0 else pom(GOLD, GOLD_L, GOLD_D)
    col = RED if s > 0 else GOLD
    block(b, (s * 2.9, 21.6, -3.4), (1.9, 1.3, 1.9), col, fn)
    block(b, (s * 2.9, 21.6, -3.4), (1.3, 1.9, 1.3), col, fn)


# ---------------- cot phao + day phao ----------------
def cracker(d, t, img):
    W, H = img.size
    d.line([(W // 2, 0), (W // 2, H - 8)], fill=rgba(GOLD_D), width=2)
    for i, y in enumerate(range(3, H - 14, 6)):
        for s in (-1, 1):
            x = W / 2 + s * 4.5
            yy = y + (3 if s > 0 else 0)
            d.polygon([(W / 2, yy), (x + s * 3, yy + 3), (x + s * 1, yy + 7), (W / 2, yy + 3)], fill=rgba(RED), outline=rgba(RED_D))
            d.line([(x + s * 3, yy + 3), (x + s * 1, yy + 7)], fill=rgba(GOLD_L), width=2)
    d.ellipse([W / 2 - 4, H - 13, W / 2 + 4, H - 6], fill=rgba(GOLD), outline=rgba(GOLD_D))
    for x in range(-3, 4, 2):
        d.line([(W / 2 + x, H - 6), (W / 2 + x * 1.5, H - 1)], fill=rgba(RED))


def knot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD)
    d.point((W // 2, H // 2), fill=GOLD_L)


for s, n in ((1, "l"), (-1, "r")):
    X, Z = s * 8.5, 2.0
    block("root", (X, 6.55, Z), (0.8, 13.0, 0.8), "#b4301c", pole)
    block("root", (X, 13.3, Z), (1.5, 0.6, 1.5), GOLD, cap, up=plum)
    block("root", (s * 7.8, 12.6, Z), (1.8, 0.45, 0.45), GOLD, gold)
    b = p.bone(f"day_{n}", (s * 7.3, 12.4, Z), "root")
    art = img_art(18, 56, cracker)
    block(b, (s * 7.3, 12.05, Z), (1.1, 0.9, 1.1), RED, knot)
    p.plane(b, (s * 7.3, 8.25, Z), (2.2, 6.8), art)
    p.plane(b, (s * 7.3, 8.25, Z), (2.2, 6.8), art, facing="x")


# ---------------- phao no, hoa giay, lien, zz, sao ----------------
def burst(seed):
    def fn(d, t, img):
        k = (t * 4 + seed * 0.29) % 1
        c = 23.5
        for i in range(11):
            a = TAU * i / 11 + seed + (i % 3) * 0.12
            r0, r1 = 3 + 13 * k, 8 + (15 if i % 2 else 11) * min(1, k + 0.25)
            d.line([(c + r0 * math.cos(a), c + r0 * S(a)), (c + r1 * math.cos(a), c + r1 * S(a))],
                   fill=rgba((GOLD_L, "#ff7c28", RED)[i % 3]), width=2)
        r = 8 * (1 - k)
        if r > 1.5:
            pts = [(c + (r if i % 2 == 0 else r * 0.45) * math.cos(TAU * i / 12), c + (r if i % 2 == 0 else r * 0.45) * S(TAU * i / 12))
                   for i in range(12)]
            d.polygon(pts, fill=rgba(GOLD_L), outline=rgba("#ff7c28"))
            d.ellipse([c - r * 0.3, c - r * 0.3, c + r * 0.3, c + r * 0.3], fill=rgba("#ffffff"))
    return fn


BURSTS = ((7.6, 5.6, 0.6), (-7.6, 7.6, 0.6), (7.2, 17.8, -1.0), (-7.4, 16.0, -1.0))
for i, c in enumerate(BURSTS):
    b = p.bone(f"no{i}", c, "root")
    p.plane(b, c, (4.6, 4.6), img_art(48, 48, burst(i), True), glow=True)


def confetti(seed):
    def fn(d, t, img):
        W, H = img.size
        for i in range(17):
            x = (i * 37 + seed * 11) % (W - 6) + 3 + 2.5 * S(TAU * (t * 2 + i * 0.37))
            y = (i * 23 + seed * 7 + int(t * H)) % (H - 4) + 2
            col = rgba((RED, RED, GOLD, PINK, RED_L)[i % 5])
            flip = int(t * 16 + i) % 3
            pts = [(x - 2, y - 1), (x + 2, y - 2), (x + 1, y + 1), (x - 2, y + 2)] if flip else [(x - 2, y), (x + 2, y - 1), (x + 2, y), (x - 2, y + 1)]
            d.polygon(pts, fill=col)
    return fn


for i, c in enumerate(((5.8, 9.5, -5.0), (-5.8, 9.5, -5.0))):
    b = p.bone(f"giay{i}", c, "root")
    p.plane(b, c, (5.0, 13.0), img_art(32, 84, confetti(i), True), glow=True)

LETTERS = {"K": "101101110101101", "H": "101101111101101", "A": "010101111101101", "I": "111010010010111",
           "X": "101101010101101", "U": "101101101101111", "N": "110101101101101"}


def scroll(d, t, img):
    W, H = img.size
    d.rectangle([3, 3, W - 4, H - 7], fill=rgba(RED), outline=rgba(GOLD), width=2)
    d.rectangle([6, 6, W - 7, H - 10], outline=rgba(GOLD_D))
    for row, word in enumerate(("KHAI", "XUAN")):
        y = 12 + row * 17
        for j, ch in enumerate(word):
            x = 9 + j * 8
            for q, bit in enumerate(LETTERS[ch]):
                if bit == "1":
                    px, py = x + (q % 3) * 2, y + (q // 3) * 2
                    d.rectangle([px, py, px + 1, py + 1], fill=rgba(GOLD_L))
        if word == "XUAN":  # dau mu chu A
            d.line([(25, y - 2), (27, y - 4), (29, y - 2)], fill=rgba(GOLD_L))
    for y in (0, H - 7):
        d.rectangle([0, y, W - 1, y + 3], fill=rgba(GOLD), outline=rgba(GOLD_D))
    for x in (8, W - 9):
        d.line([(x, H - 4), (x, H - 1)], fill=rgba(GOLD_L))
        d.rectangle([x - 1, H - 3, x + 1, H - 1], fill=rgba(PINK))


p.bone("lien", (0, 10.2, -7.6), "bo")
p.plane("lien", (0, 6.6, -7.6), (6.0, 7.2), img_art(46, 55, scroll), glow=True)


def zz(d, t, img):
    for i, (x, y, s) in enumerate(((2, 20, 6), (11, 11, 8), (21, 1, 9))):
        o = int(round(S(TAU * (t + i / 3))))
        pts = [(x, y + o), (x + s, y + o), (x, y + s + o), (x + s, y + s + o)]
        d.line(pts, fill=rgba("#30246c"), width=4)
        d.line(pts, fill=rgba("#e4f0ff"), width=2)


p.bone("zz", (-8.0, 19.5, -4.0), "root")
p.plane("zz", (-8.0, 19.5, -4.0), (4.4, 4.4), img_art(32, 32, zz, True), glow=True)
for i, c in enumerate(((-7.6, 19.0, -2.0), (6.4, 22.4, -2.0), (7.8, 2.8, -4.0))):
    b = p.bone(f"sao{i}", c, "root")
    p.plane(b, c, (1.7, 1.7), twinkle(("#fff2a8", "#ffd23c", "#ffa0c8")[i]), glow=True)


# ---------------- animation ----------------
still = lambda k: (0, 0, 0)
HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def win(k, a, b, e=0.08):
    return max(0.0, min(1.0, (k - a) / e, (b - k) / e))


def pop(a, b):
    return lambda k: (max(0.01, win(k, a, b, 0.07)),) * 3


BONES = ("root", "bo", "than", "head", "jaw", "tail", "paw_l", "paw_r", "leg_l", "leg_r", "ear_l", "ear_r",
         "anten_l", "anten_r", "may_l", "may_r", "day_l", "day_r")
FX = ("no0", "no1", "no2", "no3", "giay0", "giay1", "lien", "zz")

for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for b in FX:
        p.animate(anim, b, "scale", lambda k: HIDE)
    for i in range(3):
        p.animate(anim, f"sao{i}", "position", lambda k, i=i: (0, 0.7 * S(TAU * (k + i / 3)), 0))


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def both(anim, bone, ch, fn):
    """fn(k, s): s = +1 ben *_l (+X), -1 ben *_r."""
    for s, n in ((1, "l"), (-1, "r")):
        p.animate(anim, f"{bone}_{n}", ch, lambda k, s=s: fn(k, s))


# idle: nghieng dau to mo, chop mi lien hoi, dop mieng, nhip chan
p.animate("idle", "root", "position", lambda k: (0, 0.35 * S(TAU * k), 0))
p.animate("idle", "bo", "position", lambda k: (0, 0.25 * S(TAU * 4 * k), 0))
p.animate("idle", "head", "rotation", lambda k: (0, 13 * (win(k, 0.08, 0.36) - win(k, 0.52, 0.8)),
                                                 9 * (win(k, 0.08, 0.36) - win(k, 0.52, 0.8))))
p.animate("idle", "jaw", "rotation", lambda k: (16 * abs(S(TAU * 6 * k)) if 0.38 < k < 0.51 or 0.82 < k < 0.99 else 0, 0, 0))
blink("idle", lambda k: 0.2 < k < 0.24 or 0.28 < k < 0.32 or 0.7 < k < 0.74)
both("idle", "may", "position", lambda k, s: (0, 0.35 * win(k, 0.08, 0.36) if s > 0 else 0.35 * win(k, 0.52, 0.8), 0))
p.animate("idle", "paw_r", "position", lambda k: (0, 0.7 * abs(S(TAU * 3 * k)) if 0.38 < k < 0.72 else 0, 0))
both("idle", "anten", "rotation", lambda k, s: (7 * S(TAU * 3 * k + s), 0, 9 * S(TAU * 2 * k + s)))
both("idle", "ear", "rotation", lambda k, s: (0, 0, s * (12 * S(TAU * 8 * k) if 0.6 < k < 0.72 else 0)))
p.animate("idle", "tail", "rotation", lambda k: (0, 0, 12 * S(TAU * 2 * k)))
both("idle", "day", "rotation", lambda k, s: (0, 0, 4 * S(TAU * k + s)))
p.animate("idle", "no0", "scale", pop(0.4, 0.52))
p.animate("idle", "no1", "scale", pop(0.84, 0.96))

# fly: lao toi, chan co, dop mieng, hoa giay bay
gallop = lambda k: S(TAU * 2 * k)
p.animate("fly", "root", "position", lambda k: (0, 1.0 + 0.8 * gallop(k), 0))
p.animate("fly", "head", "rotation", lambda k: (7 * S(TAU * 2 * k + 1.0), 6 * S(TAU * k), 0))
p.animate("fly", "jaw", "rotation", lambda k: (8 + 8 * S(TAU * 3 * k), 0, 0))
both("fly", "paw", "rotation", lambda k, s: (28 + 14 * S(TAU * 2 * k + s * 0.6), 0, 0))
both("fly", "leg", "rotation", lambda k, s: (-28 - 14 * S(TAU * 2 * k + s * 0.6), 0, 0))
p.animate("fly", "tail", "rotation", lambda k: (-20 + 12 * S(TAU * 3 * k), 0, 14 * S(TAU * 2 * k)))
both("fly", "anten", "rotation", lambda k, s: (-22 + 8 * S(TAU * 3 * k + s), 0, 6 * s))
both("fly", "ear", "rotation", lambda k, s: (0, 0, s * (-10 + 8 * S(TAU * 2 * k))))
both("fly", "day", "rotation", lambda k, s: (14 + 6 * S(TAU * 2 * k + s), 0, 0))
for i in range(2):
    p.animate("fly", f"giay{i}", "scale", lambda k: (0.8, 0.8, 0.8))
blink("fly", lambda k: False)

# happy: nhun lay da, nhay vot khoi cot, xoay mot vong, phao no dong loat
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.16) / 0.68)))
crouch = lambda k: win(k, 0.0, 0.18, 0.08) + win(k, 0.82, 1.0, 0.08)
p.animate("happy", "bo", "position", lambda k: (0, 4.2 * air(k) - 0.7 * crouch(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * (lambda u: u * u * (3 - 2 * u))(min(1.0, max(0.0, (k - 0.22) / 0.56))), 0))
p.animate("happy", "head", "rotation", lambda k: (-8 * win(k, 0.2, 0.8, 0.15), 0, 8 * S(TAU * 2 * k)))
p.animate("happy", "jaw", "rotation", lambda k: (22 * abs(S(TAU * 3 * k)), 0, 0))
blink("happy", lambda k: 0.3 < k < 0.36 or 0.62 < k < 0.68)
both("happy", "paw", "rotation", lambda k, s: (-35 * air(k), 0, 0))
both("happy", "leg", "rotation", lambda k, s: (30 * air(k), 0, 0))
both("happy", "may", "position", lambda k, s: (0, 0.5 * air(k), 0))
both("happy", "anten", "rotation", lambda k, s: (16 * S(TAU * 4 * k), 0, s * 18 * S(TAU * 3 * k)))
both("happy", "ear", "rotation", lambda k, s: (0, 0, s * 14 * S(TAU * 4 * k)))
p.animate("happy", "tail", "rotation", lambda k: (0, 0, 24 * S(TAU * 4 * k)))
both("happy", "day", "rotation", lambda k, s: (0, 0, 14 * S(TAU * 4 * k + s)))
for i, (a, b) in enumerate(((0.1, 0.62), (0.2, 0.75), (0.34, 0.92), (0.48, 0.96))):
    p.animate("happy", f"no{i}", "scale", pop(a, b))
for i in range(2):
    p.animate("happy", f"giay{i}", "scale", pop(0.3, 0.98))

# greet: cui lay ba lan, ngang dau ha mieng tha lien "KHAI XUAN", nhay mat
bow = lambda k: win(k, 0.02, 0.26, 0.08)
show = lambda k: win(k, 0.3, 0.95, 0.1)
p.animate("greet", "head", "rotation", lambda k: (-20 * bow(k) + 9 * show(k), 0, 6 * show(k) * S(TAU * 3 * k)))
p.animate("greet", "bo", "position", lambda k: (0, -0.6 * bow(k) + 1.4 * show(k), 0))
p.animate("greet", "jaw", "rotation", lambda k: (18 * show(k), 0, 0))
p.animate("greet", "lien", "scale", lambda k: (1, max(0.01, min(1.0, (k - 0.34) / 0.16)), 1) if 0.34 < k < 0.93 else HIDE)
blink("greet", bow_on := (lambda k: 0.05 < k < 0.24))
p.animate("greet", "eye_r", "scale", lambda k: HIDE if bow_on(k) or 0.62 < k < 0.78 else SHOW)
p.animate("greet", "lid_r", "scale", lambda k: SHOW if bow_on(k) or 0.62 < k < 0.78 else HIDE)
both("greet", "paw", "position", lambda k, s: (-s * 0.0, 0.9 * show(k) * (0.5 + 0.5 * S(TAU * 4 * k + s * 1.6)), -0.5 * show(k)))
both("greet", "may", "position", lambda k, s: (0, 0.5 * show(k), 0))
both("greet", "anten", "rotation", lambda k, s: (12 * S(TAU * 4 * k), 0, s * 10 * S(TAU * 3 * k)))
p.animate("greet", "tail", "rotation", lambda k: (0, 0, 20 * S(TAU * 4 * k)))
both("greet", "day", "rotation", lambda k, s: (0, 0, 7 * S(TAU * 3 * k + s)))
for i, (a, b) in enumerate(((0.36, 0.7), (0.46, 0.8), (0.56, 0.9), (0.66, 0.96))):
    p.animate("greet", f"no{i}", "scale", pop(a, b))
for i in range(2):
    p.animate("greet", f"giay{i}", "scale", pop(0.45, 0.98))

# sleep: nam guc dau, mi khep, phao yen
p.animate("sleep", "root", "position", lambda k: (0, 0.2 * S(TAU * k), 0))
p.animate("sleep", "head", "rotation", lambda k: (-9 - 2 * S(TAU * k), 0, 7))
p.animate("sleep", "head", "position", lambda k: (0, -0.5 + 0.2 * S(TAU * k), 0))
p.animate("sleep", "than", "position", lambda k: (0, -0.35 + 0.15 * S(TAU * k + 0.6), 0))
both("sleep", "may", "position", lambda k, s: (0, -0.25, 0))
both("sleep", "ear", "rotation", lambda k, s: (0, 0, -s * 14))
both("sleep", "anten", "rotation", lambda k, s: (-6 + 3 * S(TAU * k), 0, -s * 14))
p.animate("sleep", "tail", "rotation", lambda k: (-18, 0, 5 * S(TAU * k)))
p.animate("sleep", "zz", "scale", lambda k: SHOW)
blink("sleep", lambda k: True)
for i in range(3):
    p.animate("sleep", f"sao{i}", "scale", lambda k: (0.6, 0.6, 0.6))

p.spawn_style, p.despawn_style = "drop", "comet"
p.save()

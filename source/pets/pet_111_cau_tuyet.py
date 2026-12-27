"""Qua Cau Tuyet (su thi): qua cau thuy tinh biet song tren de go cham khac co mat, chia len cot sau lung;
trong cau la nha go ti hon, cay thong, tuan loc va tuyet xoay. Kinh trong mo nen luon nhin thay ben trong."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(111, "cau_tuyet", "Qua Cau Tuyet", "[su thi] do vat",
        "Qua cau tuyet biet song tren de go co mat va chia len cot: trong cau co nha go, thong, tuan loc va tuyet xoay")

WOOD, WOOD_L, WOOD_D, WOOD_DD = "#a8623a", "#d08c52", "#7c4228", "#502818"
GOLD, GOLD_L, GOLD_D = "#f4b838", "#ffe890", "#b87820"
RED, RED_D = "#dc3c48", "#9c2038"
SNOW, SNOW_S = "#f6fbff", "#c4daf4"
INK = "#2c1620"


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def block(bone, c, sz, color, fn, up=None, side=None, back=None, front=None):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), front or fn), "south": draw(*px(w, h), back or fn),
           "east": draw(*px(dp, h), side or fn), "west": draw(*px(dp, h), side or fn),
           "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    p.box(bone, c, sz, color, art=art)


# ---------------- tranh go ----------------
def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD)
    for j, y in enumerate(range(2, H, 4)):
        d.line([(0, y), (W * 0.3, y + (j % 2)), (W * 0.65, y - (j % 3 == 1)), (W, y)], fill=WOOD_D)
    if W > 8 and H > 8:
        d.ellipse([W * 0.14, H * 0.6, W * 0.14 + 4, H * 0.6 + 2], outline=WOOD_DD)
    d.line([(0, 0), (W, 0)], fill=WOOD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=WOOD_DD)


def wood_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD_L)
    for r in range(3, max(W, H), 4):
        d.ellipse([W / 2 - r, H / 2 - r * 0.8, W / 2 + r, H / 2 + r * 0.8], outline=WOOD)


def plinth(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD_D)
    d.line([(0, 0), (W, 0)], fill=WOOD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=WOOD_DD)
    for x in range(2, W, 6):  # hat go cham noi
        d.polygon([(x, H // 2), (x + 2, H // 2 - 2), (x + 4, H // 2), (x + 2, H // 2 + 2)], fill=GOLD, outline=GOLD_D)


def collar(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, H - 2), (W, H - 2)], fill=GOLD_D)
    d.line([(0, H - 1), (W, H - 1)], fill=WOOD_DD)
    for x in range(1, W, 5):
        d.ellipse([x, H - 5, x + 2, H - 3], fill=GOLD_L, outline=GOLD_D)
    for x in range(0, W + 4, 5):  # tuyet dong tren vanh
        dep = 2 + (x // 5) % 3
        d.ellipse([x - 3, -3, x + 3, dep], fill=SNOW)


def snow(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SNOW)
    d.rectangle([0, H * 0.62, W, H], fill=SNOW_S)
    for i in range(max(1, W * H // 30)):
        x, y = (i * 17 + H) % max(1, W), (i * 7 + W) % max(1, H)
        d.point((x, y), fill="#a8c8f0")


def face(d, t, W, H):
    wood(d, t, W, H)
    d.rounded_rectangle([2, 2, W - 3, H - 3], 6, fill="#c07a48", outline=WOOD_DD)
    d.arc([3, 3, W - 4, H], 200, 340, fill=WOOD_L)
    for s in (0, 1):  # long may cham + ma hong
        x0 = W * (0.12 if not s else 0.62)
        d.arc([x0, 3, x0 + W * 0.26, 10], 200, 340, fill=WOOD_DD, width=2)
        cx = W * (0.13 if not s else 0.87)
        d.ellipse([cx - 3, H * 0.62, cx + 3, H * 0.62 + 4], fill="#ee7468")
        d.point((cx - 1, H * 0.62 + 1), fill="#ffc0b0")


def side_carve(d, t, W, H):
    wood(d, t, W, H)
    cx, cy, r = W / 2, H / 2, min(W, H) * 0.4
    d.ellipse([cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2], fill=WOOD_DD, outline=GOLD)
    for i in range(6):  # bong tuyet cham vang
        a = TAU * i / 6 - math.pi / 2
        q = (cx + r * math.cos(a), cy + r * S(a))
        d.line([(cx, cy), q], fill=GOLD_L)
        m = (cx + r * 0.62 * math.cos(a), cy + r * 0.62 * S(a))
        for da in (-0.7, 0.7):
            d.line([m, (m[0] + 2.4 * math.cos(a + da), m[1] + 2.4 * S(a + da))], fill=GOLD)


def back_carve(d, t, W, H):
    wood(d, t, W, H)
    cx, cy, r = W / 2, H / 2, H * 0.4
    for s in (-1, 1):  # hoa van xoan hai ben o khoa
        x = cx + s * W * 0.33
        d.arc([x - 5, cy - 6, x + 5, cy + 4], 0, 300, fill=GOLD, width=1)
        d.arc([x - 2, cy - 3, x + 3, cy + 2], 120, 420, fill=GOLD_L)
        d.ellipse([x - 1, cy + 5, x + 1, cy + 7], fill=GOLD)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=GOLD_D, width=2)
    d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=WOOD_DD)
    for a in range(4):
        x, y = cx + r * 0.72 * math.cos(TAU * a / 4 + 0.78), cy + r * 0.72 * S(TAU * a / 4 + 0.78)
        d.point((x, y), fill=GOLD_L)


# ---------------- de go song ----------------
p.bone("bo", (0, 3.0, 0), "root")
p.bone("de", (0, 3.0, 0), "bo")
block("de", (0, 3.85, 0), (11.6, 1.3, 8.6), WOOD_D, plinth, up=wood_top)
block("de", (0, 3.83, 0), (8.6, 1.28, 11.6), WOOD_D, plinth, up=wood_top)
block("de", (0, 6.7, 0), (10.2, 4.4, 7.4), WOOD, wood, side=side_carve, up=wood_top)
block("de", (0, 6.68, 0), (7.4, 4.36, 10.2), WOOD, wood, front=face, back=back_carve, up=wood_top)
block("de", (0, 9.45, 0), (9.2, 1.2, 6.6), GOLD, collar, up=snow)
block("de", (0, 9.43, 0), (6.6, 1.18, 9.2), GOLD, collar, up=snow)

FRONT = -5.12
for n, s in (("l", 1), ("r", -1)):
    p.bone(f"eye_{n}", (s * 1.75, 7.05, FRONT), "de")
    p.plane(f"eye_{n}", (s * 1.75, 7.05, FRONT - 0.04), (1.9, 2.1), eye("#7c4420", "#ffc860", edge=INK))
    p.bone(f"lid_{n}", (s * 1.75, 7.05, FRONT), "de")
    p.plane(f"lid_{n}", (s * 1.75, 7.05, FRONT - 0.05), (1.9, 2.1), lid(INK))


def nose(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=WOOD_D)
    d.point((1, 1), fill="#f0c088")


block("de", (0, 6.25, -5.35), (0.9, 0.8, 0.6), WOOD_L, nose)


def smile(d, t, img):
    d.arc([2, -6, 17, 6], 25, 155, fill=INK, width=2)
    d.point((3, 3), fill=INK)
    d.point((16, 3), fill=INK)


def open_mouth(d, t, img):
    d.pieslice([3, -6, 16, 8], 0, 180, fill="#64182c", outline=INK)
    d.ellipse([6, 4, 13, 8], fill="#f06878")


p.bone("mieng", (0, 5.35, FRONT), "de")
p.plane("mieng", (0, 5.3, FRONT - 0.04), (2.4, 1.1), img_art(20, 9, smile))
p.bone("ho", (0, 5.35, FRONT), "de")
p.plane("ho", (0, 5.15, FRONT - 0.06), (2.4, 1.5), img_art(20, 12, open_mouth))


def holly(d, t, img):
    for x0, x1 in ((0, 13), (31, 18)):
        sg = 1 if x1 > x0 else -1
        d.polygon([(x0, 6), (x0 + sg * 3, 3), (x0 + sg * 5, 5), (x0 + sg * 8, 1), (x1, 5), (x0 + sg * 10, 9),
                   (x0 + sg * 7, 8), (x0 + sg * 4, 11), (x0 + sg * 3, 8)], fill="#3c9458", outline="#1c5c3c")
        d.line([(x0 + sg * 2, 6), (x1, 5)], fill="#8cd488")
    for x, y in ((13, 2), (18, 3), (15, 7)):
        d.ellipse([x - 3, y - 2, x + 2, y + 4], fill=RED, outline=RED_D)
        d.point((x - 1, y), fill="#ffc0c0")


p.plane("de", (0, 9.4, -4.68), (5.6, 2.1), img_art(32, 12, holly))


def mitten(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([0, 0, W, H * 0.3], fill=SNOW)
    for x in range(0, W, 2):
        d.point((x, H * 0.3), fill=SNOW_S)
    d.line([(1, H * 0.65), (W - 2, H * 0.65)], fill="#ffe0e0")
    d.line([(0, H - 1), (W, H - 1)], fill=RED_D)


for n, s in (("l", 1), ("r", -1)):
    p.bone(f"arm_{n}", (s * 5.2, 7.4, -0.6), "de")
    block(f"arm_{n}", (s * 5.65, 6.6, -0.6), (1.1, 2.0, 1.2), WOOD_D, wood)
    block(f"arm_{n}", (s * 5.75, 5.0, -0.6), (1.6, 1.7, 1.7), RED, mitten)


def foot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD_DD)
    d.line([(0, 0), (W, 0)], fill=GOLD)
    d.line([(1, 1), (W - 2, 1)], fill=WOOD)


for n, x, z in (("l", 3.0, -3.2), ("r", -3.0, -3.2), ("l2", 3.0, 3.2), ("r2", -3.0, 3.2)):
    p.bone(f"leg_{n}", (x, 3.3, z), "de")
    block(f"leg_{n}", (x, 2.65, z), (2.4, 1.3, 2.6), WOOD_DD, foot)

# chia len cot sau lung
p.bone("chia", (0, 6.7, 5.1), "de")


def brass(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    if H >= 6 and W >= 6:
        d.ellipse([W / 2 - 2, H / 2 - 3, W / 2 + 2, H / 2 + 2], fill=WOOD_DD, outline=GOLD_D)
    x = int((t % 1) * (W + H + 10)) - H - 5
    d.line([(x, H), (x + H, 0)], fill="#fff8d0")


brass.animated = True
block("chia", (0, 6.7, 6.0), (0.8, 0.8, 1.9), GOLD, brass)
block("chia", (0, 6.7, 7.2), (1.3, 1.3, 0.8), GOLD, brass)
for s in (1, -1):
    block("chia", (s * 1.75, 6.7, 7.2), (2.2, 2.9, 0.6), GOLD, brass)
    block("chia", (s * 0.75, 6.7, 7.2), (0.5, 1.6, 0.55), GOLD, brass)

# ---------------- canh trong cau ----------------
p.bone("san", (0, 10.6, 0), "bo")
block("san", (0, 10.55, 0), (7.6, 1.3, 5.0), SNOW, snow)
block("san", (0, 10.53, 0), (5.0, 1.28, 7.6), SNOW, snow)


def ground(d, t, img):
    d.ellipse([1, 1, 38, 38], fill=(232, 244, 255, 255), outline=(176, 206, 244, 255))
    for x, y in ((9, 10), (27, 7), (31, 26), (12, 30), (22, 20), (6, 21), (20, 33)):
        d.point((x, y), fill=(150, 190, 240, 255))
    for x, y in ((14, 9), (17, 12), (15, 16), (19, 18)):  # dau chan tuan loc
        d.ellipse([x, y, x + 1, y + 2], fill=(160, 188, 226, 255))


p.plane("san", (0, 11.24, 0), (9.6, 9.6), img_art(40, 40, ground), facing="y")


def house_front(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#c87c48")
    for y in range(3, H, 3):
        d.line([(0, y), (W, y)], fill="#94502c")
    d.rectangle([1, H - 8, 5, H], fill=RED_D, outline=GOLD)
    d.point((4, H - 4), fill=GOLD_L)
    x0 = W - 7
    d.rectangle([x0, 2, x0 + 5, 7], fill="#ffe070", outline=WOOD_DD)
    d.line([(x0 + 2, 2), (x0 + 2, 7)], fill=WOOD_DD)
    if (t * 2) % 1 < 0.5:
        d.point((x0 + 1, 3), fill="#ffffff")
    d.line([(x0, 8), (x0 + 5, 8)], fill=SNOW)


house_front.animated = True


def house_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#b06c40")
    for y in range(3, H, 3):
        d.line([(0, y), (W, y)], fill="#84462c")
    d.ellipse([W / 2 - 3, 2, W / 2 + 3, 8], fill="#ffd860", outline=WOOD_DD)
    d.line([(W / 2, 2), (W / 2, 8)], fill=WOOD_DD)
    d.line([(0, H - 1), (W, H - 1)], fill=SNOW)


def roof(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    for x in range(0, W + 3, 3):
        d.arc([x - 2, H - 4, x + 1, H - 1], 0, 180, fill=RED_D)
    d.rectangle([0, 0, W, 1], fill=SNOW)
    for x in range(1, W, 4):
        d.point((x, 2), fill=SNOW)


def roof_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SNOW)
    for x in range(0, W, 4):
        d.point((x, (x * 3) % max(1, H)), fill=SNOW_S)


HX, HZ = 1.9, 1.1
p.bone("nha", (HX, 11.2, HZ), "san")
block("nha", (HX, 12.5, HZ), (3.6, 2.8, 3.0), "#c87c48", house_side, front=house_front, back=house_front)
for y, w, h in ((14.3, 4.5, 0.8), (15.05, 3.2, 0.72), (15.72, 1.8, 0.66)):
    block("nha", (HX, y, HZ), (w, h, 3.6), RED, roof, up=roof_top)


def brick(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c5064")
    for y in range(2, H, 3):
        d.line([(0, y), (W, y)], fill="#643448")
    d.rectangle([0, 0, W, 1], fill=SNOW)


block("nha", (HX + 1.1, 15.8, HZ + 0.6), (0.8, 1.6, 0.8), "#8c5064", brick, up=roof_top)


def smoke(d, t, img):
    for i in range(3):
        u = (t + i / 3) % 1
        r = 1.4 + 2.2 * u
        x, y = 8 + 3 * S(TAU * u) * u, 20 - 15 * u
        d.ellipse([x - r, y - r, x + r, y + r], fill=(206, 218, 238, int(235 * (1 - u * 0.75))))


p.plane("nha", (HX + 1.1, 17.9, HZ + 0.6), (2.0, 2.8), img_art(16, 22, smoke, True), glow=True)


def pine(d, t, img):
    W, H = img.size
    d.rectangle([W / 2 - 2, H - 6, W / 2 + 1, H], fill=WOOD_D)
    for top, bot, half in ((10, H - 4, 11), (5, H - 12, 9), (1, H - 20, 6.5)):
        pts = [(W / 2, top), (W / 2 + half, bot), (W / 2 + half * 0.45, bot - 2), (W / 2, bot + 1),
               (W / 2 - half * 0.45, bot - 2), (W / 2 - half, bot)]
        d.polygon(pts, fill="#2c8c64", outline="#145444")
        d.line([(W / 2, top + 1), (W / 2 - half + 2, bot - 2)], fill="#58bc84")
        d.line([(W / 2 - half, bot - 1), (W / 2 - half * 0.55, bot - 3)], fill=SNOW, width=2)
        d.line([(W / 2 + half, bot - 1), (W / 2 + half * 0.55, bot - 3)], fill=SNOW, width=2)
    d.polygon([(W / 2, 0), (W / 2 + 1, 2), (W / 2 + 3, 3), (W / 2 + 1, 4), (W / 2, 6), (W / 2 - 1, 4), (W / 2 - 3, 3), (W / 2 - 1, 2)], fill=GOLD_L)
    for i, (x, y) in enumerate(((8, 24), (16, 28), (12, 17), (9, 12), (15, 20), (6, 29))):
        col = ((255, 80, 96), (255, 220, 80), (96, 200, 255))[i % 3]
        if (int(t * 4) + i) % 4 == 0:
            col = (255, 255, 255)
        d.rectangle([x, y, x + 1, y + 1], fill=col + (255,))


pine_art = img_art(24, 34, pine, True)
TX, TZ = -2.6, 1.6
p.plane("san", (TX, 14.6, TZ), (4.8, 6.8), pine_art)
p.plane("san", (TX, 14.6, TZ), (4.8, 6.8), pine_art, facing="x")

# tuan loc ti hon: nhin nghieng ve phia nha, dau quay ra truoc
RX, RZ = -0.9, -2.6
FUR, FUR_D = "#b4743c", "#7c4828"


def deer(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FUR)
    d.rectangle([0, H * 0.72, W, H], fill="#f0d4a8")
    d.line([(0, 0), (W, 0)], fill="#d89858")


def deer_back(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FUR)
    for x, y in ((2, 2), (6, 1), (8, 3), (4, 4)):
        d.point((x % W, y % H), fill="#fff0d8")


def saddle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_L)
    d.line([(0, 0), (W, 0)], fill=RED_D)


def leg(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FUR_D)
    d.rectangle([0, H - 2, W, H], fill="#38201c")


def deer_face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FUR)
    d.ellipse([1, H * 0.5, W - 2, H + 2], fill="#f4dcb4")
    for x in (1, W - 3):
        d.rectangle([x, 2, x + 1, 4], fill="#1c0c14")
        d.point((x, 2), fill="#ffffff")


p.bone("nai", (RX, 11.2, RZ), "san")
for dx in (-0.85, 0.85):
    for dz in (-0.4, 0.4):
        block("nai", (RX + dx, 11.95, RZ + dz), (0.45, 1.5, 0.45), FUR_D, leg)
block("nai", (RX, 13.25, RZ), (2.6, 1.4, 1.4), FUR, deer, up=deer_back)
block("nai", (RX - 0.3, 13.6, RZ), (1.0, 0.85, 1.55), RED, saddle)
block("nai", (RX - 1.5, 13.75, RZ), (0.5, 0.6, 0.5), "#f4dcb4", snow)
p.bone("dau_nai", (RX + 1.0, 13.7, RZ), "nai")
block("dau_nai", (RX + 1.1, 14.1, RZ - 0.05), (0.8, 1.2, 0.8), FUR, deer)
block("dau_nai", (RX + 1.25, 15.15, RZ - 0.2), (1.7, 1.5, 1.4), FUR, deer, front=deer_face, up=deer_back)


def red_nose(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ff4050")
    d.point((0, 0), fill="#ffd0d0")


block("dau_nai", (RX + 1.25, 14.85, RZ - 1.05), (0.6, 0.55, 0.4), "#ff4050", red_nose)


def antlers(d, t, img):
    for s in (-1, 1):
        x = lambda v: 14 + s * v
        col = (236, 196, 128, 255)
        d.line([(x(2), 13), (x(6), 8), (x(8), 1)], fill=(96, 56, 36, 255), width=3)
        d.line([(x(2), 13), (x(6), 8), (x(8), 1)], fill=col, width=1)
        for a, b in (((5, 9), (11, 7)), ((7, 5), (3, 1))):
            d.line([(x(a[0]), a[1]), (x(b[0]), b[1])], fill=col, width=2)
        d.polygon([(x(4), 14), (x(9), 10), (x(8), 14)], fill=(180, 116, 60, 255), outline=(96, 56, 36, 255))


p.plane("dau_nai", (RX + 1.25, 16.45, RZ - 0.1), (3.4, 1.9), img_art(29, 16, antlers))


# ---------------- tuyet roi trong cau ----------------
def fall(n, seed, W=30, H=36):
    def fn(d, t, img):
        for i in range(n):
            x0 = 2 + (i * 11 + seed * 7) % (W - 4)
            y = ((i * 36 / n + (i * 5 + seed * 3) % 7) + t * H) % H
            x = x0 + 1.4 * S(TAU * (t + i / 5))
            if i % 3 == 0:
                d.line([(x - 1.5, y), (x + 1.5, y)], fill=(255, 255, 255, 255))
                d.line([(x, y - 1.5), (x, y + 1.5)], fill=(255, 255, 255, 255))
            else:
                d.rectangle([x, y, x + 1, y + 1], fill=(255, 255, 255, 255) if i % 3 == 1 else (214, 236, 255, 255))
    return img_art(W, H, fn, True)


p.bone("tuyet", (0, 16.2, 0), "bo")
p.plane("tuyet", (0, 16.4, -4.5), (7.4, 9.0), fall(7, 1), glow=True)
p.plane("tuyet", (0, 16.4, 4.5), (7.4, 9.0), fall(11, 2), glow=True)
p.plane("tuyet", (4.6, 16.4, 0), (7.4, 9.0), fall(8, 3), facing="x", glow=True)
p.plane("tuyet", (-4.6, 16.4, 0), (7.4, 9.0), fall(8, 4), facing="x", glow=True)

p.bone("spin_tuyet", (0, 18.5, 0), "bo")
for i in range(6):
    a = TAU * i / 6
    p.plane("spin_tuyet", (4.3 * math.cos(a), 18.4 + 1.5 * S(a * 2), 4.3 * S(a)), (1.2, 1.2),
            twinkle("#ffffff", 9), facing="x" if i % 2 else "z", glow=True)

p.bone("bao", (0, 16.2, 0), "bo")
p.plane("bao", (0.3, 16.6, -5.0), (8.0, 9.4), fall(16, 5), glow=True)
p.plane("bao", (-0.3, 16.6, 3.6), (8.0, 9.4), fall(20, 6), glow=True)
p.plane("bao", (3.8, 16.6, 0.3), (8.0, 9.4), fall(18, 7), facing="x", glow=True)
p.plane("bao", (-3.8, 16.6, -0.3), (8.0, 9.4), fall(18, 8), facing="x", glow=True)


def moon(d, t, img):
    d.ellipse([3, 3, 20, 20], fill=(255, 232, 140, 255), outline=(232, 176, 64, 255))
    d.ellipse([9, 0, 25, 16], fill=(0, 0, 0, 0))
    for i, (x, y) in enumerate(((19, 15), (15, 4), (21, 8))):
        if (int(t * 4) + i) % 2:
            d.line([(x - 1, y), (x + 1, y)], fill=(255, 255, 220, 255))
            d.line([(x, y - 1), (x, y + 1)], fill=(255, 255, 220, 255))
        else:
            d.point((x, y), fill=(255, 255, 220, 255))


p.bone("trang", (-1.6, 19.4, 0), "bo")
p.plane("trang", (-1.4, 19.3, -0.4), (3.8, 3.8), img_art(24, 24, moon, True), glow=True)


# ---------------- vo kinh trong (18 mat vat) ----------------
CY, D = 16.2, 6.45
A = 2 * D / (1 + math.sqrt(2))
E = (D + A / 2) / 2  # toa do tam mat canh


def glass(kind="", alpha=30):
    def fn(d, t, img):
        W = img.width
        d.rectangle([0, 0, W - 1, W - 1], fill=(184, 228, 255, alpha), outline=(214, 242, 255, 80))
        if kind == "main":
            d.arc([3, 3, 40, 40], 182, 262, fill=(255, 255, 255, 225), width=2)
            d.ellipse([4, 19, 6, 22], fill=(255, 255, 255, 210))
        elif kind == "top":
            d.line([(4, W - 6), (10, 6)], fill=(255, 255, 255, 190), width=2)
            d.line([(9, W - 7), (12, W - 12)], fill=(255, 255, 255, 150))
        elif kind == "rim":
            d.line([(W - 4, 4), (W - 4, W - 8)], fill=(255, 255, 255, 120))
    return img_art(24, 24, fn)


plain, low = glass(), glass(alpha=46)
p.bone("cau", (0, 10.0, 0), "bo")
p.plane("cau", (0, CY, -D), (A, A), glass("main"), glow=True)
p.plane("cau", (0, CY, D), (A, A), glass("main"), glow=True)
for s in (1, -1):
    p.plane("cau", (s * D, CY, 0), (A, A), glass("rim"), facing="x", glow=True)
for sx in (1, -1):
    for sz in (1, -1):  # 4 canh dung
        p.plane("cau", (sx * E, CY, sz * E), (A, A), plain, rot=(0, 45 * sx * sz, 0), glow=True)
for sy, art_z in ((1, glass("top")), (-1, low)):
    for sz in (1, -1):
        p.plane("cau", (0, CY + sy * E, sz * E), (A, A), art_z, rot=(-45 * sy * sz, 0, 0), glow=True)
    for sx in (1, -1):
        p.plane("cau", (sx * E, CY + sy * E, 0), (A, A), plain if sy > 0 else low, rot=(0, 0, 45 * sx * sy), facing="x", glow=True)
p.plane("cau", (0, CY + D, 0), (A, A), glass("top"), facing="y", glow=True)


# ---------------- hieu ung ngoai ----------------
def heart(d, t, img):
    for x, y, r in ((7, 7, 5), (17, 15, 3)):
        for grow, col in ((1, (150, 30, 70, 255)), (0, (255, 96, 128, 255))):
            rr = r + grow
            d.ellipse([x - rr, y - rr * 0.8, x, y + rr * 0.3], fill=col)
            d.ellipse([x, y - rr * 0.8, x + rr, y + rr * 0.3], fill=col)
            d.polygon([(x - rr, y), (x + rr, y), (x, y + rr + 1)], fill=col)
        d.point((x - r // 2, y - 1), fill=(255, 220, 228, 255))


p.bone("tim", (-7.6, 13.0, -2), "bo")
p.plane("tim", (-8.0, 14.2, -2), (3.2, 3.2), img_art(22, 22, heart), glow=True)
p.bone("sao", (0, 15.0, 0), "bo")
for x, y, z, sz, c in ((8.6, 19.0, -1, 2.6, "#ffe060"), (-8.6, 17.5, 0, 2.2, "#a0e0ff"), (7.8, 11.5, -3, 1.8, "#ffffff"),
                       (-7.8, 10.5, 2, 2.4, "#ffe060"), (3.0, 24.4, 0, 2.4, "#ffffff"), (-5.0, 23.0, 2, 1.8, "#ffb0c8")):
    p.plane("sao", (x, y, z), (sz, sz), twinkle(c, 11), glow=True)


def zz(d, t, img):
    for x, y, s in ((2, 13, 7), (11, 5, 5), (17, 0, 4)):
        pts = [(x, y), (x + s, y), (x, y + s), (x + s, y + s)]
        d.line(pts, fill=(52, 56, 120, 255), width=3)
        d.line(pts, fill=(210, 232, 255, 255), width=1)


p.bone("zz", (-7.0, 19.0, -1), "bo")
p.plane("zz", (-8.4, 21.0, -1), (4.2, 4.2), img_art(22, 22, zz), glow=True)

# ---------------- animation ----------------
HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)
still = lambda k: (0, 0, 0)
EXTRA = ("bao", "tim", "sao", "zz", "trang", "ho")


def pop(a, b):
    def fn(k):
        if not a < k < b:
            return HIDE
        s = min(1.0, (k - a) / 0.1, (b - k) / 0.08)
        return (max(0.01, s),) * 3
    return fn


def win(k, a, b, e=0.08):
    return max(0.0, min(1.0, (k - a) / e, (b - k) / e))


def blink(anim, on_l, on_r=None):
    for n, on in (("l", on_l), ("r", on_r or on_l)):
        p.animate(anim, f"eye_{n}", "scale", lambda k, on=on: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k, on=on: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "ho", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


BONES = ("de", "cau", "san", "nha", "nai", "dau_nai", "chia", "tuyet", "arm_l", "arm_r",
         "leg_l", "leg_r", "leg_l2", "leg_r2", "bo")
for anim in ("idle", "fly", "happy", "greet", "sleep"):
    p.animate(anim, "root", "rotation", still)
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "cau", "scale", lambda k: SHOW)

# cho: chia go tich tac tung nac, tuan loc gat dau, cau tho nhe, chop mat
tick = lambda k: (int(k * 16) + min(1.0, (k * 16) % 1 * 2.5)) * 22.5
p.animate("idle", "chia", "rotation", lambda k: (0, 0, tick(k) if k < 1 else 360))
p.animate("idle", "dau_nai", "position", lambda k: (0, -0.35 * max(win(k, 0.2, 0.36), win(k, 0.5, 0.62)), 0))
p.animate("idle", "cau", "scale", lambda k: (1 + 0.012 * S(TAU * 2 * k), 1 - 0.012 * S(TAU * 2 * k), 1 + 0.012 * S(TAU * 2 * k)))
for n, s in (("l", 1), ("r", -1)):
    p.animate("idle", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (10 + 12 * win(k, 0.62, 0.8))))
blink("idle", lambda k: 0.42 < k < 0.47 or 0.88 < k < 0.92)
talk("idle", lambda k: False)

# di chuyen: nhay loc coc, chia quay tit, tuyet xoay manh
hop = lambda k: abs(S(TAU * k))
p.animate("fly", "bo", "position", lambda k: (0, 1.3 * hop(k), 0))
p.animate("fly", "chia", "rotation", lambda k: (0, 0, 360 * k))
p.animate("fly", "bao", "scale", lambda k: SHOW)
p.animate("fly", "san", "position", lambda k: (0, 0.25 * hop(k + 0.15), 0))
p.animate("fly", "nai", "position", lambda k: (0, 0.5 * hop(k + 0.25), 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (45 + 22.5 * S(TAU * 2 * k))))
for n, z in (("l", -1), ("r", -1), ("l2", 1), ("r2", 1)):
    p.animate("fly", f"leg_{n}", "rotation", lambda k, z=z, n=n: (22.5 if S(TAU * (2 * k + ("r" in n) / 2)) > 0.3 else 0, 0, 0))
blink("fly", lambda k: False)
talk("fly", lambda k: True)

# vui: nhay len, ca canh trong cau quay mot vong, tuan loc bay, bao tuyet + sao
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.8)))
p.animate("happy", "bo", "position", lambda k: (0, 3.0 * air(k), 0))
p.animate("happy", "san", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.12) / 0.72)), 0))
p.animate("happy", "nai", "position", lambda k: (0, 2.2 * air(k), 0))
p.animate("happy", "chia", "rotation", lambda k: (0, 0, 1080 * k))
p.animate("happy", "bao", "scale", pop(0.05, 0.97))
p.animate("happy", "sao", "scale", pop(0.1, 0.95))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (135 if 0.1 < k < 0.9 else 14)))
    p.animate("happy", f"arm_{n}", "position", lambda k, s=s: (-s * 0.5 if 0.1 < k < 0.9 else 0, 0, 0))
blink("happy", lambda k: 0.12 < k < 0.88)
talk("happy", lambda k: True)

# chao: lac minh cho tuyet bay, nhay mat mot ben, vay tay
shake = lambda k: S(TAU * 4 * k / 0.4) if k < 0.4 else 0.0
p.animate("greet", "bo", "position", lambda k: (0.8 * shake(k), 0.3 * abs(shake(k)), 0))
p.animate("greet", "san", "position", lambda k: (-0.35 * shake(k), 0, 0))
p.animate("greet", "bao", "scale", pop(0.08, 0.95))
p.animate("greet", "nai", "position", lambda k: (0, 1.0 * abs(S(TAU * 2 * (k - 0.45) / 0.4)) if 0.45 < k < 0.85 else 0, 0))
p.animate("greet", "chia", "rotation", lambda k: (0, 0, 720 * k))
wave = lambda k: 0.42 < k < 0.92
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, -(112.5 if int(k * 14) % 2 else 135) if wave(k) else -14))
p.animate("greet", "arm_r", "position", lambda k: (0.5, 0.3, -0.6) if wave(k) else (0, 0, 0))
blink("greet", lambda k: 0.46 < k < 0.82, lambda k: False)
talk("greet", wave)
p.animate("greet", "tim", "scale", pop(0.5, 0.97))

# ngu: chia dung, tuyet ngung xoay, trang len trong cau, tuan loc guc dau
p.animate("sleep", "tuyet", "scale", lambda k: (1, 1, 1))
p.animate("sleep", "spin_tuyet", "scale", lambda k: HIDE)
p.animate("sleep", "trang", "scale", lambda k: SHOW)
p.animate("sleep", "zz", "scale", lambda k: (0.9 + 0.1 * S(TAU * k),) * 3)
p.animate("sleep", "dau_nai", "position", lambda k: (0, -0.8 + 0.12 * S(TAU * k), 0))
p.animate("sleep", "cau", "scale", lambda k: (1 + 0.012 * S(TAU * k), 1 + 0.018 * S(TAU * k), 1 + 0.012 * S(TAU * k)))
for n, s in (("l", 1), ("r", -1)):
    p.animate("sleep", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * 4))
blink("sleep", lambda k: True)
talk("sleep", lambda k: False)

p.spawn_style, p.despawn_style = "pop", "rise"
p.save()

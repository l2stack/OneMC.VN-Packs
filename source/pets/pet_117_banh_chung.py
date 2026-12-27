"""Banh Chung Tet (thuong): cai banh chung vuong goi la dong, buoc lat tre, co mat, bang do ngay Tet,
cam bao li xi, dung tren met tre ben mieng banh cat nhan dau thit va binh canh dao."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(117, "banh_chung", "Banh Chung Tet", "[thuong] do an",
        "Banh chung vuong goi la dong buoc lat tre, bang do Tet, cam li xi, ben mieng banh cat va canh dao; vui thi nhay xoay tung loc")

INK = "#3a2410"
LEAF_DD, LEAF_D, LEAF, LEAF_L, LEAF_V = "#1f4a22", "#2c6228", "#3f7e30", "#5c9a3a", "#8cbc50"
BAM, BAM_L, BAM_D = "#ecd084", "#fff4c0", "#a8823c"
RED, RED_L, RED_D = "#e0303c", "#ff6a60", "#98101c"
GOLD, GOLD_L, GOLD_D = "#ffc83c", "#fff0a0", "#c4801c"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def block(bone, c, sz, color, fn, up=None, down=None, north=None, south=None, ppu=4):
    px = lambda a, b: (max(3, round(a * ppu)), max(3, round(b * ppu)))
    w, h, dp = sz
    art = {"north": north or draw(*px(w, h), fn), "south": south or draw(*px(w, h), fn),
           "east": draw(*px(dp, h), fn), "west": draw(*px(dp, h), fn),
           "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), down or up or fn)}
    p.box(bone, c, sz, color, art=art)


# ================= la dong =================
K = 6  # pixel / don vi tren than banh
N = 10 * K


def veins(d, x0, y0, x1, y1, spread, col, rib):
    """Gan la dong: song chinh + gan phu song song xien."""
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    for i in range(3, int(ln), 6):
        bx, by = x0 + ux * i, y0 + uy * i
        for s in (1, -1):
            ex, ey = bx + (ux * 0.8 - uy * s * 0.75) * spread, by + (uy * 0.8 + ux * s * 0.75) * spread
            d.line([(bx, by), (ex, ey)], fill=rgba(col))
    d.line([(x0, y0), (x1, y1)], fill=rgba(rib))


def leaf_master(seed, window):
    img = Image.new("RGBA", (N, N), rgba(LEAF))
    d = ImageDraw.Draw(img)
    # cac lop la goi chong len nhau
    d.polygon([(0, 0), (N * 0.62, 0), (N * 0.2, N), (0, N)], fill=rgba("#397430"))
    d.polygon([(N, N * 0.28), (N, N), (N * 0.34, N)], fill=rgba("#468634"))
    veins(d, 2, N - 4, N * 0.42, 2, 13, "#4f8e36", LEAF_V)
    veins(d, N - 3, 3, N * 0.56, N - 2, 13, "#56943a", LEAF_V)
    veins(d, N * 0.36, 1, N - 2, N * 0.42, 9, "#519038", "#78aa46")
    d.line([(N * 0.62, 0), (N * 0.2, N)], fill=rgba(LEAF_DD), width=1)
    d.line([(N * 0.62 + 1, 0), (N * 0.2 + 1, N)], fill=rgba(LEAF_L))
    d.line([(N, N * 0.28), (N * 0.34, N)], fill=rgba(LEAF_DD))
    # vet la ng vang sau khi luoc
    for i in range(46):
        x, y = (i * 37 + seed * 11) % N, (i * 23 + i * i * 3 + seed) % N
        d.point((x, y), fill=rgba(("#76983a", LEAF_D, "#86a844")[i % 3]))
    # goc la gap
    c = 9
    for pts in (((0, 0), (c, 0), (0, c)), ((N - 1, 0), (N - 1 - c, 0), (N - 1, c)),
                ((0, N - 1), (c, N - 1), (0, N - 1 - c)), ((N - 1, N - 1), (N - 1 - c, N - 1), (N - 1, N - 1 - c))):
        d.polygon(pts, fill=rgba(LEAF_D), outline=rgba(LEAF_DD))
    if window:  # o giua sang hon de lam mat
        a, b = round((5 - 2.75) * K), round((5 + 2.75) * K)
        d.rounded_rectangle([a, a, b, b], 8, fill=rgba("#6ca63e"))
        d.rounded_rectangle([a + 3, a + 3, b - 3, b - 3], 7, fill=rgba("#80b848"))
        d.ellipse([a + 6, a + 5, b - 6, b - 6], fill=rgba("#90c452"))
        d.line([(N // 2, a + 1), (N // 2, a + 5)], fill=rgba("#a8d468"))
        d.line([(N // 2, b - 4), (N // 2, b - 1)], fill=rgba("#a8d468"))
        for dx in (-9, 9):
            d.line([(N // 2 + dx, a + 2), (N // 2 + dx // 3, a + 6)], fill=rgba("#9ccc60"))
    # bong do cua lat
    for off in (-3.0, 3.0):
        q = round((5 + off) * K) + 2
        d.line([(q, 0), (q, N)], fill=rgba(LEAF_DD), width=2)
        d.line([(0, q), (N, q)], fill=rgba(LEAF_DD), width=2)
    return img


FRONT = leaf_master(3, True)
BACK = leaf_master(17, False)

# to giay do "TET" sau lung
_d = ImageDraw.Draw(BACK)
a, b = round(2.55 * K), round(7.45 * K)
mid = N // 2
_d.polygon([(mid, a - 1), (b + 1, mid), (mid, b + 1), (a - 1, mid)], fill=rgba(RED), outline=rgba(GOLD))
_d.polygon([(mid, a + 2), (b - 2, mid), (mid, b - 2), (a + 2, mid)], outline=rgba(RED_D))
for gx, rows in ((mid - 8, ("#####", "..#..", "..#..", "..#..", "..#..")),
                 (mid - 2, ("####", "#...", "###.", "#...", "####")),
                 (mid + 3, ("#####", "..#..", "..#..", "..#..", "..#.."))):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == "#":
                _d.point((gx + i, mid - 2 + j), fill=rgba(GOLD_L))
for pt in ((mid - 2, mid - 5), (mid - 1, mid - 6), (mid, mid - 7), (mid + 1, mid - 6), (mid + 2, mid - 5), (mid + 1, mid - 9), (mid + 2, mid - 10)):
    _d.point(pt, fill=rgba(GOLD_L))
_d.point((mid, mid + 8), fill=rgba(GOLD))
for dx in (-2, 2):
    _d.point((mid + dx, mid + 6), fill=rgba(GOLD))


def crop(master, w, h):
    """Cat giua tranh mat banh theo kich thuoc khoi -> hai lop khoi lien mach."""
    W, H = round(w * K), round(h * K)

    def art(t):
        x, y = (N - W) // 2, (N - H) // 2
        return master.crop((x, y, x + W, y + H))
    return art


def side(d, t, W, H):
    """Canh ben: la gap tam giac kieu goi banh."""
    d.rectangle([0, 0, W, H], fill=LEAF_D)
    d.polygon([(0, 0), (W, 0), (W / 2, H * 0.48)], fill=LEAF, outline=LEAF_DD)
    d.polygon([(0, H), (W, H), (W / 2, H * 0.52)], fill="#468634", outline=LEAF_DD)
    if min(W, H) > 8:
        veins(d, W / 2, H * 0.46, W / 2, 2, 8, LEAF_L, LEAF_V)
        veins(d, W / 2, H * 0.54, W / 2, H - 2, 8, LEAF_L, LEAF_V)
        for s in (0, 1):
            x = s * (W - 1)
            d.polygon([(x, H * 0.2), (W / 2, H / 2), (x, H * 0.8)], fill="#35702c", outline=LEAF_DD)
            d.line([(x, H * 0.5), (W / 2, H * 0.5)], fill=LEAF_V)


def topleaf(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#468634")
    d.polygon([(0, 0), (W * 0.45, H / 2), (0, H)], fill=LEAF_D, outline=LEAF_DD)
    d.polygon([(W, 0), (W * 0.55, H / 2), (W, H)], fill=LEAF, outline=LEAF_DD)
    if min(W, H) > 8:
        veins(d, 3, H / 2, W - 3, H / 2, 9, "#64a040", LEAF_V)


# ================= met tre =================
def tray(d, t, img):
    c = 75.5
    d.ellipse([0, 0, 151, 151], fill=rgba("#b07c34"))
    d.ellipse([2, 2, 149, 149], fill=rgba("#e4b864"))
    d.ellipse([10, 10, 141, 141], fill=rgba("#d8a854"), outline=rgba("#8c5c24"), width=2)
    for y in range(12, 140, 4):
        for x in range(12, 140, 4):
            if (x + 2 - c) ** 2 + (y + 2 - c) ** 2 < 61 ** 2:
                over = ((x // 4) + (y // 4)) % 2
                d.rectangle([x, y, x + 3, y + 3], fill=rgba("#e8c070" if over else "#c8944a"))
                if over:
                    d.line([(x, y), (x + 3, y)], fill=rgba("#f8dc98"))
                else:
                    d.line([(x, y), (x, y + 3)], fill=rgba("#e0b464"))
    for i in range(52):
        a = TAU * i / 52
        d.line([(c + 68 * math.cos(a), c + 68 * S(a)), (c + 74 * math.cos(a + 0.07), c + 74 * S(a + 0.07))],
               fill=rgba("#a87430"), width=2)


def rim(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#c89448")
    for x in range(0, W, 5):
        d.line([(x, H), (x + 3, 0)], fill="#8c5c24")
        d.line([(x + 1, H), (x + 4, 0)], fill="#eccc80")


for i, (w, dp) in enumerate(((18.4, 5.4), (16.4, 10.0), (13.2, 13.2), (10.0, 16.4), (5.4, 18.4))):
    block("root", (0, 0.35 - i * 0.008, 0), (w, 0.7, dp), "#c89448", rim, up=lambda d, t, W, H: d.rectangle([0, 0, W, H], fill="#c89448"), ppu=3)
p.plane("root", (0, 0.76, 0), (19.0, 19.0), img_art(152, 152, tray), facing="y")

# ================= than banh =================
CY = 8.1
p.bone("bo", (0, 2.6, 0), "root")
p.bone("than", (0, CY - 3, 0), "bo")
for i, (w, h, dp) in enumerate(((10.0, 10.0, 4.0), (9.3, 9.3, 5.2))):
    block("than", (0, CY, 0), (w, h, dp), LEAF, side, up=topleaf, north=crop(FRONT, w, h), south=crop(BACK, w, h))


def lat_v(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAM)
    if W <= H:
        d.line([(0, 0), (0, H)], fill=BAM_L)
        d.line([(W - 1, 0), (W - 1, H)], fill=BAM_D)
        for y in range(5, H, 11):
            d.line([(1, y), (W - 2, y - 1)], fill=BAM_D)
    else:
        d.line([(0, 0), (W, 0)], fill=BAM_L)
        d.line([(0, H - 1), (W, H - 1)], fill=BAM_D)
        for x in range(7, W, 11):
            d.line([(x, 1), (x - 1, H - 2)], fill=BAM_D)


for x in (-3.0, 3.0):
    block("than", (x, CY, 0), (0.6, 10.3, 5.5), BAM, lat_v, ppu=6)
for y in (-3.0, 3.0):
    block("than", (0, CY + y, 0), (10.3, 0.6, 5.56), BAM, lat_v, ppu=6)


def knot(flip):
    def fn(d, t, img):
        for pts, col in ((((10, 19), (7, 10), (1, 3)), BAM), (((11, 19), (13, 9), (11, 0)), BAM_L), (((12, 19), (17, 13), (20, 6)), BAM)):
            d.line(pts, fill=rgba(BAM_D), width=4, joint="curve")
            d.line(pts, fill=rgba(col), width=2, joint="curve")
        d.ellipse([7, 15, 15, 21], fill=rgba(BAM), outline=rgba(BAM_D))
        d.line([(8, 19), (14, 17)], fill=rgba(BAM_D))
        d.line([(9, 17), (12, 16)], fill=rgba(BAM_L))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"anten_{n}", (s * 3.0, CY + 5.0, -0.3), "than")
    p.plane(b, (s * 3.0, CY + 6.3, -0.3), (2.6, 2.7), img_art(22, 22, knot(s > 0)))


# ================= bang do Tet =================
def band(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD)
    for x in range(4, W - 2, 8):
        d.polygon([(x, H // 2 - 2), (x + 2, H // 2), (x, H // 2 + 2), (x - 2, H // 2)], fill=GOLD_L)
        d.point((x + 4, H // 2), fill=RED_L)


block("than", (0, CY + 4.1, 0), (10.45, 1.15, 5.75), RED, band,
      up=lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill=RED), d.rectangle([1, 1, W - 2, H - 2], outline=GOLD),
                             [d.ellipse([x - 2, H // 2 - 2, x + 2, H // 2 + 2], fill=GOLD_L) for x in range(8, W - 4, 10)]), ppu=6)


def blossom(d, x, y, r, col, line, core=GOLD, turn=0.0):
    for i in range(5):
        a = TAU * i / 5 - TAU / 4 + turn
        cx, cy = x + r * 0.58 * math.cos(a), y + r * 0.58 * S(a)
        d.ellipse([cx - r * 0.52, cy - r * 0.52, cx + r * 0.52, cy + r * 0.52], fill=rgba(col), outline=rgba(line))
    d.ellipse([x - r * 0.42, y - r * 0.42, x + r * 0.42, y + r * 0.42], fill=rgba(col))
    d.ellipse([x - r * 0.3, y - r * 0.3, x + r * 0.3, y + r * 0.3], fill=rgba(core))


# hoa mai vang gan giua bang
p.plane("than", (0, CY + 4.2, -2.98), (2.1, 2.1),
        img_art(19, 19, lambda d, t, img: blossom(d, 9, 9.5, 8.6, "#ffe048", "#b86c10", "#f07018")))


def ribbon(d, t, img):
    sw = round(1.5 * S(TAU * t))
    for pts, col in ((((1, 3), (9, 6), (13 + sw, 20), (10 + sw, 18), (7 + sw, 21)), RED_D),
                     (((1, 2), (13, 2), (18 + sw, 13), (14 + sw, 12), (11 + sw, 16), (7, 8)), RED)):
        d.polygon(pts, fill=rgba(col), outline=rgba("#700c14"))
    d.line([(8, 5), (13 + sw, 11)], fill=rgba(GOLD))
    d.ellipse([0, 0, 7, 7], fill=rgba(RED_L), outline=rgba(RED_D))


p.plane("than", (6.45, CY + 3.0, 0.4), (2.6, 2.9), img_art(20, 22, ribbon, True))

# ================= mat =================
FZ = -2.66
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.4, CY + 0.6, FZ), "than")
    p.plane(f"eye_{n}", (s * 1.4, CY + 0.6, FZ - 0.02), (1.9, 2.1), eye("#7c3c14", "#e89038", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.4, CY + 0.6, FZ), "than")
    p.plane(f"lid_{n}", (s * 1.4, CY + 0.6, FZ - 0.05), (2.0, 2.2), lid(INK))


def cheek(d, t, img):
    d.ellipse([0, 0, 9, 5], fill=rgba("#ff7c80"))
    for x in (2, 5):
        d.line([(x, 4), (x + 2, 1)], fill=rgba("#ffc4bc"))


for s in (1, -1):
    p.plane("than", (s * 2.15, CY - 0.85, FZ - 0.01), (1.1, 0.68), img_art(10, 6, cheek))


def smile(d, t, img):
    d.line([(1, 1), (2, 3), (4, 4), (6, 3), (7, 1), (8, 3), (10, 4), (12, 3), (13, 1)], fill=rgba(INK), width=1)


def grin(d, t, img):
    d.chord([1, -7, 13, 9], 0, 180, fill=rgba("#7c1420"), outline=rgba(INK))
    d.chord([4, 4, 10, 10], 180, 360, fill=rgba("#ff7c88"))
    d.line([(1, 1), (13, 1)], fill=rgba(INK))


p.bone("mieng", (0, CY - 1.3, FZ), "than")
p.plane("mieng", (0, CY - 1.25, FZ - 0.03), (1.8, 0.8), img_art(15, 6, smile))
p.bone("mieng_ha", (0, CY - 1.3, FZ), "than")
p.plane("mieng_ha", (0, CY - 1.5, FZ - 0.04), (1.8, 1.3), img_art(15, 10, grin))


# ================= tay, chan =================
def stem(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#94bc48")
    d.line([(0, 0), (W, 0)], fill="#c8e478")
    d.line([(W // 2, 0), (W // 2, H)], fill="#b4d864")
    d.line([(W - 1, 0), (W - 1, H)], fill="#648c30")


def rice(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f4f0d8")
    for i in range(max(2, W * H // 7)):
        x, y = (i * 5 + i * i) % max(1, W - 1), (i * 3 + W) % max(1, H - 1)
        d.line([(x, y), (x + 1, y)], fill="#ffffff" if i % 2 else "#cccc9c")
    d.line([(0, H - 1), (W, H - 1)], fill="#c4c490")


def shoe(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    if W > 5 and H > 3:
        d.point((W // 2, H // 2), fill=GOLD_L)
        d.line([(W // 2 - 1, H // 2 + 1), (W // 2 + 1, H // 2 + 1)], fill=GOLD)


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 2.3, 3.3, 0), "bo")
    block(b, (s * 2.3, 2.45, 0), (1.3, 1.6, 1.3), "#94bc48", stem)
    block(b, (s * 2.3, 1.3, -0.45), (2.3, 1.0, 2.9), RED, shoe)
    b = p.bone(f"arm_{n}", (s * 5.1, CY - 0.6, 0), "than")
    block(b, (s * 5.55, CY - 1.55, 0), (1.05, 2.5, 1.05), "#94bc48", stem)
    block(b, (s * 5.7, CY - 3.25, 0), (1.55, 1.5, 1.55), "#f4f0d8", rice)


def lixi(d, t, img):
    d.rounded_rectangle([1, 0, 20, 27], 2, fill=rgba(RED), outline=rgba(GOLD), width=1)
    d.polygon([(2, 1), (19, 1), (11, 9)], fill=rgba(RED_L), outline=rgba(GOLD_D))
    d.ellipse([6, 10, 15, 19], fill=rgba(GOLD), outline=rgba(GOLD_L))
    d.rectangle([9, 13, 12, 16], fill=rgba(RED_D))
    for x in (4, 10, 16):
        d.line([(x, 23), (x + 1, 22), (x + 2, 23)], fill=rgba(GOLD_L))
    x = int((t * 2 % 1) * 40) - 12
    for y in range(1, 27):
        if 2 <= x + y // 3 <= 19:
            img.putpixel((x + y // 3, y), (255, 240, 200, 255))


p.plane("arm_l", (6.2, CY - 3.9, -0.95), (2.3, 3.0), img_art(22, 28, lixi, True))


# ================= mieng banh cat =================
def cut(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=LEAF_D)
    d.rectangle([2, 2, W - 3, H - 3], fill="#b4d488")  # nep xanh sat la
    d.rectangle([4, 4, W - 5, H - 5], fill="#f8f4dc")
    for i in range(70):
        x, y = 4 + (i * 7 + i * i) % (W - 9), 4 + (i * 11 + i // 3) % (H - 9)
        d.line([(x, y), (x + 1, y)], fill="#d4dca8" if i % 2 else "#ffffff")
    a = round(W * 0.23)
    d.rounded_rectangle([a, a, W - 1 - a, H - 1 - a], 4, fill="#ffd040", outline="#e8a818")
    for i in range(20):
        d.point((a + 2 + (i * 7) % (W - 2 * a - 4), a + 2 + (i * 5 + i // 2) % (H - 2 * a - 4)), fill="#fff090")
    b = round(W * 0.34)
    d.rounded_rectangle([b, b + 1, W - 1 - b, H - 2 - b], 3, fill="#d87468", outline="#a44440")
    d.line([(b + 1, H // 2 - 1), (W - b - 3, H // 2 + 1)], fill="#ffe4d0", width=2)
    d.point((b + 2, H - b - 4), fill="#38201c")
    d.point((W - b - 3, b + 3), fill="#38201c")


def wrapside(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=LEAF)
    veins(d, 1, H // 2, W - 2, H // 2, 5, LEAF_L, LEAF_V)
    d.rectangle([W // 2 - 1, 0, W // 2 + 1, H], fill=BAM)
    d.line([(W // 2 + 1, 0), (W // 2 + 1, H)], fill=BAM_D)


block("root", (-6.1, 2.55, -4.5), (3.9, 3.6, 1.9), LEAF, wrapside,
      north=draw(31, 29, cut), south=draw(31, 29, cut), ppu=5)


# ================= binh va canh dao =================
def china(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f4f6ff")
    d.line([(0, 0), (W, 0)], fill="#2c58b4")
    d.line([(0, H - 1), (W, H - 1)], fill="#2c58b4")
    if H > 5:
        for x in range(2, W + 2, 6):
            d.ellipse([x - 2, H // 2 - 2, x + 2, H // 2 + 2], outline="#3c70d0")
            d.point((x, H // 2), fill="#2c58b4")
            d.line([(x + 2, H // 2 + 2), (x + 4, H // 2 + 1)], fill="#78a0e4")


VX, VZ = 7.0, 3.4
block("root", (VX, 1.95, VZ), (2.7, 2.4, 2.7), "#f4f6ff", china, ppu=5)
block("root", (VX, 3.5, VZ), (1.4, 0.9, 1.4), "#f4f6ff", china, ppu=5)
block("root", (VX, 4.1, VZ), (2.0, 0.45, 2.0), "#2c58b4", china, ppu=5)


def peach(flip, envelope):
    def fn(d, t, img):
        for pts, w in ((((22, 87), (20, 70), (27, 55), (24, 40), (30, 24), (28, 6)), 4),
                       (((21, 68), (10, 58), (9, 44), (4, 35)), 3), (((26, 54), (37, 46), (39, 33)), 3),
                       (((25, 38), (14, 27), (15, 15)), 2), (((29, 27), (39, 18), (41, 10)), 2)):
            d.line(pts, fill=rgba("#5c3020"), width=w, joint="curve")
            d.line([(x - 1, y) for x, y in pts], fill=rgba("#946044"), width=1)
        for x, y, a in ((12, 62, 1), (33, 52, -1), (19, 29, 1), (33, 20, -1), (26, 68, -1)):
            d.ellipse([x - 3, y - 1, x + 3, y + 2], fill=rgba("#68ac3c"), outline=rgba("#2c6c24"))
        for x, y, r, tu in ((28, 7, 6, 0), (15, 15, 5.5, 0.4), (5, 35, 5.5, 0.2), (39, 33, 6, 0.6), (40, 11, 4.5, 0.1),
                            (10, 49, 4.5, 0.9), (31, 24, 5, 0.3), (22, 43, 4.5, 0.7), (34, 46, 4, 0.2), (19, 70, 4, 0.5)):
            blossom(d, x, y, r, "#ff88ac", "#d43c70", "#ffe060", tu)
        for x, y in ((3, 28), (21, 5), (43, 27), (18, 21), (36, 40), (8, 55), (26, 17)):
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=rgba("#f45888"), outline=rgba("#b42458"))
        if envelope:  # bao li xi nho treo canh
            sw = round(S(TAU * t))
            d.line([(37, 45), (37 + sw, 52)], fill=rgba(GOLD))
            d.rectangle([34 + sw, 52, 41 + sw, 62], fill=rgba(RED), outline=rgba(GOLD))
            d.ellipse([36 + sw, 55, 39 + sw, 58], fill=rgba(GOLD_L))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


p.bone("canh_dao", (VX, 4.2, VZ), "root")
p.plane("canh_dao", (VX + 0.4, 9.6, VZ), (6.0, 11.0), img_art(48, 88, peach(True, True), True))
p.plane("canh_dao", (VX, 9.6, VZ), (6.0, 11.0), img_art(48, 88, peach(False, False)), facing="x")


# ================= hieu ung =================
def petal(col):
    def fn(d, t, img):
        blossom(d, 6, 6.5, 6.2, col, "#d43c70" if col == "#ff98b8" else "#c87c10", "#ffe060" if col == "#ff98b8" else "#f07018", t * TAU / 5)
    return img_art(13, 13, fn, True)


for i, (c, col, sz) in enumerate((((-7.6, 12.6, -1.0), "#ff98b8", 1.7), ((-6.4, 16.2, 1.0), "#ffe048", 1.4), ((8.4, 16.4, -1.2), "#ff98b8", 1.3))):
    f = p.bone(f"float_hoa{i}", c, "root")
    p.plane(f, c, (sz, sz), petal(col), glow=True)
p.bone("float_sao", (-7.2, 9.0, -2), "root")
p.plane("float_sao", (-7.2, 9.0, -2), (1.5, 1.5), twinkle("#fff2a8"), glow=True)


def steam(d, t, img):
    """Hoi nep nong boc len, loang tron."""
    for i in range(3):
        u = (t + i / 3) % 1
        x, y = 12 + 4 * S(TAU * u + i * 2), 24 - 19 * u
        r = 2.2 + 2.6 * S(math.pi * u)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(246, 250, 255, 255), outline=(184, 200, 224, 255))


p.bone("float_hoi", (0, CY + 8, 0.6), "root")
p.plane("float_hoi", (0, CY + 8.2, 0.6), (3.6, 4.4), img_art(24, 30, steam, True), glow=True)


def burst(d, t, img):
    """Phao giay + xu vang bung ra quanh banh."""
    cols = (RED, GOLD, "#ff98b8", GOLD_L, "#8cdc58")
    for i in range(30):
        u = (t * 2 + i * 0.381) % 1
        a = TAU * (i * 0.618 % 1)
        r = 26 + 20 * u + (i % 4) * 2
        x, y = 48 + r * math.cos(a), 48 + r * S(a) * 0.85 + 10 * u * u
        c = rgba(cols[i % 5])
        if i % 5 == 1:
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=rgba(GOLD), outline=rgba(GOLD_D))
            d.rectangle([x - 1, y - 1, x, y], fill=rgba(RED_D))
        elif i % 5 == 4:
            d.polygon([(x, y - 3), (x + 1, y), (x, y + 3), (x - 1, y)], fill=rgba("#fff6c0"))
        elif i % 2:
            d.line([(x, y), (x + 3 * math.cos(a + 1.2), y + 3 * S(a + 1.2))], fill=c, width=2)
        else:
            d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=c)


p.bone("float_phao", (0, CY + 2, -1), "root")
p.plane("float_phao", (0, CY + 2.5, -3.6), (17, 17), img_art(96, 96, burst, True), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (9, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 120, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (40, 60, 40, 255)), (0, (255, 252, 232, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (-6.8, 14.5, -3), "root")
p.plane("float_tim", (-6.8, 14.5, -3), (3.6, 3.2), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-6.6, 15.0, -2), "root")
p.plane("float_zz", (-6.6, 15.0, -2), (4.0, 4.0), img_art(18, 18, zzz, True), glow=True)


# ================= chuyen dong =================
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "leg_l", "leg_r", "arm_l", "arm_r", "anten_l", "anten_r")
FX = ("float_phao", "float_tim", "float_zz")


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)
    p.animate(anim, "mieng_ha", "scale", lambda k: SHOW if on(k) else HIDE)


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in FX:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "float_hoi", "position", lambda k: (0, 0.2 * S(TAU * k), 0))
    p.animate(anim, "float_sao", "position", lambda k: (0, 0.6 * S(TAU * k + 2), 0))
    for i in range(3):
        p.animate(anim, f"float_hoa{i}", "position", lambda k, i=i: (0.5 * S(TAU * (k + i / 3)), 0.9 * S(TAU * (k + i / 3) + 1.6), 0))
    talk(anim, lambda k: False)

# cho: nhun banh, dung dua li xi, chop mat, lat ngoay, cuoi lac mot cai
p.animate("idle", "than", "position", lambda k: (0, 0.3 * abs(S(TAU * 2 * k)), 0))
p.animate("idle", "than", "rotation", lambda k: (0, 0, 22.5 if 0.64 < k < 0.72 else -22.5 if 0.76 < k < 0.84 else 0))
p.animate("idle", "arm_l", "rotation", lambda k: (0, 0, 22.5 if S(TAU * 2 * k) > 0.6 else 0))
p.animate("idle", "arm_r", "rotation", lambda k: (0, 0, -22.5 if S(TAU * 2 * k) > 0.6 else 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("idle", f"anten_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * round(S(TAU * 2 * k))))
blink("idle", lambda k: 0.3 < k < 0.34 or 0.64 < k < 0.84)
talk("idle", lambda k: 0.64 < k < 0.84)

# bay: nhay tung tung tren met, chan dap, tay dang
p.animate("fly", "bo", "position", lambda k: (0, 1.2 + 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "leg_l", "rotation", lambda k: (22.5 if S(TAU * 2 * k) > 0 else -22.5, 0, 0))
p.animate("fly", "leg_r", "rotation", lambda k: (-22.5 if S(TAU * 2 * k) > 0 else 22.5, 0, 0))
p.animate("fly", "arm_l", "rotation", lambda k: (0, 0, 45 + 22.5 * S(TAU * 2 * k)))
p.animate("fly", "arm_r", "rotation", lambda k: (0, 0, -45 - 22.5 * S(TAU * 2 * k)))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"anten_{n}", "rotation", lambda k, s=s: (22.5, 0, 0))

# vui: nhun lay da, nhay cao xoay mot vong, gio li xi, phao giay + xu vang
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.15) / 0.7)))
p.animate("happy", "bo", "position", lambda k: (0, 3.4 * air(k), 0))
p.animate("happy", "than", "position", lambda k: (0, -0.6 * win(k, 0.0, 0.18) - 0.6 * win(k, 0.82, 1.0), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.25) / 0.45)), 0))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, 135 * win(k, 0.08, 0.92)))
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, -135 * win(k, 0.08, 0.92)))
p.animate("happy", "float_phao", "scale", pop(0.2, 0.95))
p.animate("happy", "float_tim", "scale", pop(0.6, 0.98))
p.animate("happy", "float_hoi", "scale", lambda k: HIDE if 0.1 < k < 0.9 else SHOW)
blink("happy", lambda k: 0.14 < k < 0.86)
talk("happy", lambda k: 0.1 < k < 0.92)

# chao: nghieng nguoi chuc Tet, gio li xi, vay tay, nhay mat
lean = lambda k: win(k, 0.08, 0.9)
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, 90 * win(k, 0.42, 0.95)))
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, -(135 if int(k * 14) % 2 else 112.5) if 0.08 < k < 0.45 else -22.5 * win(k, 0.45, 0.9)))
p.animate("greet", "than", "rotation", lambda k: (0, 0, -22.5 if 0.5 < k < 0.82 else 0))
p.animate("greet", "than", "position", lambda k: (0, 0.5 * abs(S(TAU * 3 * k)), 0))
p.animate("greet", "eye_r", "scale", lambda k: HIDE if 0.45 < k < 0.8 else SHOW)
p.animate("greet", "lid_r", "scale", lambda k: SHOW if 0.45 < k < 0.8 else HIDE)
p.animate("greet", "eye_l", "scale", lambda k: SHOW)
p.animate("greet", "lid_l", "scale", lambda k: HIDE)
talk("greet", lambda k: 0.1 < k < 0.9)
p.animate("greet", "float_tim", "scale", pop(0.45, 0.95))

# ngu: ngoi bet xuong met, duoi chan ra truoc, nham mat, zz
p.animate("sleep", "bo", "position", lambda k: (0, -0.9, 0))
for n in ("l", "r"):
    p.animate("sleep", f"leg_{n}", "position", lambda k: (0, 0.9, -1.4))
p.animate("sleep", "than", "position", lambda k: (0, 0.2 * S(TAU * k), 0))
p.animate("sleep", "arm_l", "rotation", still)
p.animate("sleep", "float_hoi", "scale", lambda k: HIDE)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
blink("sleep", lambda k: True)

p.spawn_style, p.despawn_style = "pop", "rise"
p.save()

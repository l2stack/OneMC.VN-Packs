"""Dan Tranh Linh Am (su thi): cay dan tranh song nghieng mat dan ve phia nguoi xem, day va con nhan truot duoc,
mat o dau dan, hai ban tay nho deo mong gay, de hoa sen va dai lua am thanh.
Than dan la cac khoi nghieng cung 45 do quanh truc X: moi chuyen dong xoay cua than chi duoc quanh truc X."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(129, "dan_tranh", "Dan Tranh Linh Am", "[su thi] nhac cu",
        "Dan tranh biet hat: tu gay day bang hai tay nho, con nhan truot chinh am, de hoa sen, dai lua am thanh")

WOOD, WOOD_L, WOOD_D = "#bc7434", "#e8a860", "#9c5824"
LAC, LAC_L, LAC_D = "#8c2434", "#bc4048", "#581628"
GOLD, GOLD_L, GOLD_D = "#f4c048", "#fff0a4", "#b07820"
SILK, SILK_L, SILK_D = "#1c9c94", "#5cdcc4", "#0c6470"
PEARL = ("#c8f4ec", "#f4d8f4", "#d8e4ff", "#fff4d0")
SKIN, SKIN_D = "#ffdcb8", "#d89478"
INK = "#2c1420"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def flower(d, x, y, r, col, core=GOLD_L):
    for dx, dy in ((0, -1), (0.95, -0.3), (0.6, 0.8), (-0.6, 0.8), (-0.95, -0.3)):
        d.ellipse([x + dx * r - r * 0.65, y + dy * r - r * 0.65, x + dx * r + r * 0.65, y + dy * r + r * 0.65], fill=col)
    d.ellipse([x - r * 0.5, y - r * 0.5, x + r * 0.5, y + r * 0.5], fill=core)


# ---------------- chat lieu ----------------
def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD)
    for i, y in enumerate(range(2, H, 5)):
        pts = [(x, y + round(1.3 * S(x * 0.17 + i * 1.7))) for x in range(0, W + 4, 4)]
        d.line(pts, fill=(WOOD_D, "#b06c30")[i % 2])
    if W >= 6 and H >= 4:
        d.line([(0, 0), (W, 0)], fill=WOOD_L)


def rail(d, t, W, H):
    """Thanh dan son mai kham xa cu."""
    d.rectangle([0, 0, W, H], fill=LAC)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    if H >= 6 and W >= 8:
        for i, x in enumerate(range(4, W - 2, 8)):
            c = H / 2
            flower(d, x, c, 1.7, PEARL[i % 4])
            d.point((x + 4, c - 1), fill=PEARL[(i + 1) % 4])
            d.point((x + 4, c + 1), fill=GOLD)
    else:
        for x in range(1, W, 3):
            d.point((x, H // 2), fill=PEARL[x % 4])


def lacquer(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=LAC)
    d.line([(0, 0), (W, 0)], fill=LAC_L)
    d.line([(0, H - 1), (W, H - 1)], fill=LAC_D)
    if W >= 10 and H >= 10:
        d.rectangle([2, 2, W - 3, H - 3], outline=GOLD_D)
        flower(d, W / 2, H / 2, min(W, H) / 8, PEARL[1])
        for x, y in ((4, 4), (W - 5, 4), (4, H - 5), (W - 5, H - 5)):
            d.point((x, y), fill=PEARL[0])
    elif W >= 4 and H >= 4:
        d.point((W // 2, H // 2), fill=GOLD_L)


def belly(d, t, W, H):
    """Day dan: lo thoat am, hoa sen kham."""
    d.rectangle([0, 0, W, H], fill=LAC)
    if W < 12 or H < 12:
        return
    d.rectangle([1, 1, W - 2, H - 2], outline=GOLD)
    d.rectangle([3, 3, W - 4, H - 4], outline=LAC_D)
    cy = H / 2
    for x in (W * 0.18, W * 0.82):
        d.ellipse([x - 5, cy - 6, x + 5, cy + 6], fill="#2c0c18", outline=GOLD_L)
        d.ellipse([x - 3, cy - 4, x + 3, cy + 4], outline=GOLD_D)
    for a in (-2, -1, 0, 1, 2):
        ex, ey = W / 2 + a * 5.5, cy - 7 + abs(a) * 3
        d.polygon([(W / 2, cy + 6), (ex - 3, cy), (ex, ey), (ex + 3, cy)], fill=PEARL[1] if a % 2 == 0 else PEARL[0], outline=GOLD_D)
    d.arc([W / 2 - 14, cy + 1, W / 2 + 14, cy + 11], 0, 180, fill=GOLD_L, width=2)


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    if min(W, H) >= 3:
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        x = int((t * 2 % 1) * (W + H + 12)) - H - 6
        d.line([(x, H), (x + H, 0)], fill=GOLD_L, width=2)


gold.animated = True


def silk(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SILK)
    d.line([(0, 0), (W, 0)], fill=SILK_L)
    d.line([(0, H - 1), (W, H - 1)], fill=SILK_D)
    if W >= 4 and H >= 4:
        for i in range(max(1, W * H // 18)):
            x, y = (i * 7 + 2) % (W - 1), (i * 5 + 2) % (H - 1)
            d.point((x, y), fill=GOLD_L)


def cuff(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SILK)
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD_L)
    for x in range(2, W - 1, 3):
        d.point((x, H // 2), fill=GOLD_L)


def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, H - 1), (W, H - 1)], fill=SKIN_D)


def block(bone, c, sz, color, fn, rot=None, pivot=None, mat="soft", glow=False, faces=None):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    dims = {"north": px(w, h), "south": px(w, h), "east": px(dp, h), "west": px(dp, h), "up": px(w, dp), "down": px(w, dp)}
    art = {f: draw(*dims[f], (faces or {}).get(f, fn)) for f in dims}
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


# ---------------- ao sen + de hoa sen ----------------
LX = -0.9  # de sen nam giua chieu dai cay dan


def base_plane(c, sz, art, pivot=None, **kw):
    if pivot:
        kw["pivot"] = (pivot[0] + LX, pivot[1], pivot[2])
    p.plane("root", (c[0] + LX, c[1], c[2]), sz, art, **kw)


def base_block(c, sz, color, fn):
    block("root", (c[0] + LX, c[1], c[2]), sz, color, fn)


def water(d, t, img):
    c = 47.5
    d.ellipse([5, 5, 90, 90], fill=(72, 176, 200, 140))
    d.ellipse([14, 14, 81, 81], fill=(96, 204, 212, 170))
    for i in range(3):
        u = (t + i / 3) % 1
        r = 20 + 26 * u
        for a0 in range(0, 360, 72):
            d.arc([c - r, c - r, c + r, c + r], a0 + i * 24, a0 + i * 24 + 40, fill=(224, 252, 255, int(255 * (1 - u * 0.7))), width=2)
    for x, y, r in ((16, 30, 10), (76, 66, 11), (70, 20, 7)):
        d.pieslice([x - r, y - r * 0.9, x + r, y + r * 0.9], 30, 340, fill=(64, 148, 88, 255), outline=(160, 220, 128, 255))
        for a in (90, 180, 270):
            d.line([(x, y), (x + r * 0.7 * math.cos(math.radians(a)), y + r * 0.6 * S(math.radians(a)))], fill=(160, 220, 128, 255))


base_plane((0, 0.2, 0), (15, 15), img_art(96, 96, water, True), facing="y", glow=True)


def calyx(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#4c9c60")
    d.line([(0, 0), (W, 0)], fill="#a0dc84")
    for x in range(1, W, 4):
        d.polygon([(x - 2, H), (x, H // 3), (x + 2, H)], fill="#347848")


def pod(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f0d060")
    d.line([(0, 0), (W, 0)], fill="#fff6b0")
    d.line([(0, H - 1), (W, H - 1)], fill="#c09030")
    for x in range(2, W - 1, 4):
        for y in range(2, H - 1, 4):
            d.rectangle([x, y, x + 1, y + 1], fill="#8ca038")


base_block((0, 1.3, 0), (3.0, 2.0, 3.0), "#4c9c60", calyx)
base_block((0, 2.7, 0), (5.6, 1.2, 4.2), "#f0d060", pod)
base_block((0, 2.68, 0), (4.2, 1.16, 5.6), "#f0d060", pod)
base_block((0, 3.8, 0), (3.6, 1.2, 3.6), "#f0d060", pod)


def petal(w, h, deep=False):
    def fn(d, t, img):
        cx = (w - 1) / 2
        outline = [(cx, 0), (cx + w * 0.22, h * 0.14), (w - 1.5, h * 0.42), (w - 2.5, h * 0.72), (cx + w * 0.2, h - 1),
                   (cx - w * 0.2, h - 1), (1.5, h * 0.72), (0.5, h * 0.42), (cx - w * 0.22, h * 0.14)]
        base, tip = ("#f4709c", "#c83870") if deep else ("#ffb0cc", "#f05c94")
        d.polygon(outline, fill=rgba(base), outline=rgba(tip))
        d.polygon([(cx, 1), (cx + w * 0.17, h * 0.2), (cx, h * 0.34), (cx - w * 0.17, h * 0.2)], fill=rgba(tip))
        d.polygon([(cx - w * 0.2, h - 2), (cx, h * 0.45), (cx + w * 0.2, h - 2)], fill=rgba("#fff0e8"))
        for s in (-1, 0, 1):
            d.line([(cx + s, h - 3), (cx + s * w * 0.28, h * 0.4)], fill=rgba("#ffe4ee" if not s else tip))
    return fn


big = img_art(30, 30, petal(30, 30))
mid = img_art(28, 28, petal(28, 28, True))
# canh ngoai xoe 45 do
base_plane((0, 3.5, -2.2), (4.6, 4.4), big, rot=(-45, 0, 0), pivot=(0, 1.4, -2.2))
base_plane((0, 3.5, 2.2), (4.6, 4.4), big, rot=(45, 0, 0), pivot=(0, 1.4, 2.2))
for s in (1, -1):
    base_plane((s * 2.2, 3.5, 0), (4.6, 4.4), big, rot=(0, 0, -45 * s), pivot=(s * 2.2, 1.4, 0), facing="x")
    # canh cheo
    for z in (1, -1):
        base_plane((s * 2.75, 3.0, z * 2.75), (4.2, 3.8), mid, rot=(0, 45 * s * z, 0), pivot=(s * 2.75, 3.0, z * 2.75))
# canh trong om dai
for z in (1, -1):
    base_plane((0, 3.9, z * 2.6), (3.6, 3.6), mid, rot=(22.5 * z, 0, 0), pivot=(0, 2.1, z * 2.6))
    base_plane((z * 2.6, 3.9, 0), (3.6, 3.6), mid, rot=(0, 0, -22.5 * z), pivot=(z * 2.6, 2.1, 0), facing="x")

# ---------------- than dan (nghieng 45 do) ----------------
CY = 8.6
AX = (-1.0, CY, 0.0)  # truc dan
TILT = (-45, 0, 0)
p.bone("bo", AX, "root")
p.bone("than", AX, "bo")


def tb(bone, u, v, w, sz, color, fn, faces=None):
    block(bone, (u, CY + v, w), sz, color, fn, rot=TILT, pivot=AX, faces=faces)


tb("than", -3.0, 0.0, 0, (11.6, 1.5, 6.2), WOOD, wood, faces={"down": belly, "north": lacquer, "south": lacquer, "east": lacquer, "west": lacquer})
tb("than", -3.0, 0.9, 0, (11.4, 0.45, 4.9), WOOD, wood)
for w in (-3.25, 3.25):
    tb("than", -3.0, 0.1, w, (11.8, 2.0, 0.6), LAC, rail)
# ngua dan phia dau
tb("than", 2.1, 1.35, 0, (0.7, 0.9, 5.8), GOLD, gold)
# co noi dau dan
tb("than", 2.75, 0.1, 0, (0.8, 2.4, 7.2), GOLD, gold)
# duoi dan: nap son mai, mui cong len
tb("than", -9.0, 0.15, 0, (0.8, 2.3, 7.2), GOLD, gold)
tb("than", -9.75, 0.55, 0, (0.9, 1.9, 6.4), LAC, lacquer)
tb("than", -10.45, 1.25, 0, (0.8, 1.3, 5.2), LAC, lacquer)
tb("than", -10.9, 2.05, 0, (0.7, 0.8, 4.2), GOLD, gold)
# truc len day
for i, w in enumerate((-2.1, -0.7, 0.7, 2.1)):
    u = -8.35 + 0.18 * i
    tb("than", u, 1.55, w, (0.55, 1.05, 0.55), GOLD, gold)
    tb("than", u, 2.2, w, (0.85, 0.35, 0.35), LAC_D, lacquer)

NS = 7
WS = [-2.4 + 0.8 * i for i in range(NS)]
BU = [-6.0 + 0.95 * i for i in range(NS)]
SU0, SU1, SW = -8.3, 2.1, 5.6
PW, PH = 84, 45


def sx(u):
    return (u - SU0) / (SU1 - SU0) * (PW - 1)


def sy(w):
    return (w + SW / 2) / SW * (PH - 1)


def strings(d, t, img):
    for i, w in enumerate(WS):
        y = round(sy(w))
        d.line([(0, y + 1), (PW, y + 1)], fill=(64, 20, 16, 235))
        d.line([(0, y), (PW, y)], fill=(255, 250, 232, 255) if i % 3 else (150, 248, 232, 255))
        g = int(((t + i * 0.137) % 1) * PW)
        d.line([(g, y), (g + 3, y)], fill=(255, 255, 255, 255))


def quiver(d, t, img):
    step = int(t * 8)
    for i in ((step * 3) % NS, (step * 3 + 4) % NS):
        y = round(sy(WS[i]))
        for a, b in ((sx(BU[i]), PW - 1), (0, sx(BU[i]))):
            xs = [a + (b - a) * j / 12 for j in range(13)]
            for side in (1, -1):
                pts = [(x, y + side * 2.6 * S(math.pi * j / 12)) for j, x in enumerate(xs)]
                d.line([(x, yy + side) for x, yy in pts], fill=(120, 36, 40, 220))
                d.line(pts, fill=(255, 244, 120, 255))
        d.line([(0, y), (PW, y)], fill=(255, 255, 255, 255))


def day_plane(bone, v, art):
    p.plane(bone, (-3.1, CY + v, 0), (SU1 - SU0, SW), art, rot=TILT, pivot=AX, facing="y", glow=True)


day_plane("than", 2.0, img_art(PW, PH, strings, True))
p.bone("day_rung", (-3.1, CY + 2.0 * 0.707, -2.0 * 0.707), "than")
day_plane("day_rung", 2.04, img_art(PW, PH, quiver, True))


def nhan(d, t, img):
    d.polygon([(3, 0), (7, 0), (8, 4), (10, 13), (7, 13), (5, 8), (3, 13), (0, 13), (2, 4)], fill=(255, 252, 240, 255), outline=(60, 16, 20, 255))
    d.rectangle([3, 0, 7, 2], fill=rgba(GOLD), outline=(60, 16, 20, 255))
    d.rectangle([4, 4, 6, 5], fill=rgba(LAC_L))


nh = img_art(11, 14, nhan)
for i, (u, w) in enumerate(zip(BU, WS)):
    c = (u, CY + 1.75, w)
    p.bone(f"nhan{i}", c, "than")
    p.plane(f"nhan{i}", c, (1.15, 1.65), nh, rot=TILT, pivot=AX)


# ---------------- tua do ----------------
def tassel(phase):
    def fn(d, t, img):
        W, H = img.size
        sw = 2 * S(TAU * (t * 2 + phase))
        d.line([(W / 2, 0), (W / 2 + sw * 0.3, 7)], fill=rgba(GOLD), width=2)
        d.ellipse([W / 2 - 3 + sw * 0.3, 5, W / 2 + 3 + sw * 0.3, 11], fill=rgba("#58dcb8"), outline=rgba("#146c5c"))
        d.rectangle([W / 2 - 2 + sw * 0.4, 11, W / 2 + 2 + sw * 0.4, 14], fill=rgba(GOLD), outline=rgba(GOLD_D))
        for i in range(-3, 4):
            x = W / 2 + i * 1.1 + sw * 0.4
            d.line([(x, 14), (x + i * 0.6 + sw * 0.8, H - 1 - (i % 2) * 2)], fill=rgba("#e83c48" if i % 2 else "#a81c38"), width=2)
    return img_art(15, 32, fn, True)


for i, (w, v) in enumerate(((-2.9, -0.4), (2.9, -0.4))):
    y, z = CY + 0.707 * (v + w), 0.707 * (w - v)
    p.plane("than", (-10.0, y - 1.9, z), (1.8, 3.8), tassel(i * 0.4))

# ---------------- dau dan co mat ----------------
HX, HY = 5.5, 9.2
p.bone("head", (3.0, HY, 0), "than")


def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffeacc")
    for i, y in enumerate((2, H - 4)):
        d.line([(x, y + round(S(x * 0.5 + i * 2))) for x in range(W + 1)], fill="#fcd4a0")
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD)
    d.rectangle([1, 1, W - 2, H - 2], outline="#ffe890")
    for x, y in ((2, 2), (W - 3, 2), (2, H - 3), (W - 3, H - 3)):
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=LAC_L)


def medallion(d, t, W, H):
    lacquer(d, t, W, H)
    if W < 14 or H < 14:
        return
    cx, cy, r = W / 2, H / 2, min(W, H) / 2 - 3
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LAC_D, outline=GOLD_L)
    for i in range(8):
        a = TAU * i / 8
        d.polygon([(cx + 2 * math.cos(a - 1), cy + 2 * S(a - 1)), (cx + (r - 1) * math.cos(a), cy + (r - 1) * S(a)),
                   (cx + 2 * math.cos(a + 1), cy + 2 * S(a + 1))], fill=PEARL[i % 2], outline=GOLD_D)
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=GOLD_L)


block("head", (HX, HY, 0), (6.4, 5.0, 4.6), LAC, lacquer, faces={"south": medallion})
block("head", (HX, HY, 0), (5.2, 6.4, 4.4), LAC, lacquer, faces={"south": medallion})
block("head", (HX, HY - 0.02, 0), (5.2, 5.0, 5.8), LAC, lacquer, faces={"north": face, "south": medallion})
p.plane("head", (HX, HY - 0.02, -2.92), (5.2, 5.0), img_art(21, 20, lambda d, t, img: face(d, t, img.width - 1, img.height - 1)), glow=True)
# khan van + hoa sen cai dau


def turban(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SILK)
    d.line([(0, 0), (W, 0)], fill=SILK_L)
    for x in range(-H, W, 4):
        d.line([(x, H), (x + H, 0)], fill=SILK_D)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD)


block("head", (HX, 12.65, 0.1), (5.6, 0.9, 4.0), SILK, turban)
block("head", (HX, 12.67, 0.1), (4.2, 0.94, 5.2), SILK, turban)
block("head", (HX, 13.3, 0.2), (3.4, 0.5, 3.4), GOLD, gold)


def crown(d, t, img):
    for a, ln, col in ((165, 11, "#f05c94"), (15, 11, "#f05c94"), (130, 13, "#ff8cb4"), (50, 13, "#ff8cb4"), (90, 15, "#ffc4dc")):
        r = math.radians(a)
        ax, ay = math.cos(r), -S(r)
        x0, y0 = 14.5, 16
        d.polygon([(x0, y0), (x0 + ax * ln * 0.55 - ay * 3.6, y0 + ay * ln * 0.55 + ax * 3.6), (x0 + ax * ln, y0 + ay * ln),
                   (x0 + ax * ln * 0.55 + ay * 3.6, y0 + ay * ln * 0.55 - ax * 3.6)], fill=rgba(col), outline=rgba("#a82c60"))
    d.ellipse([11, 11, 18, 17], fill=rgba(GOLD_L), outline=rgba(GOLD_D))


cr = img_art(30, 18, crown)
p.plane("head", (HX, 14.7, -0.7), (5.0, 3.0), cr, glow=True)
p.plane("head", (HX, 14.7, -0.7), (3.8, 3.0), cr, facing="x", glow=True)
p.plane("head", (HX + 3.55, 9.6, -1.4), (1.8, 4.2), tassel(0.2))
p.plane("head", (HX + 3.45, 9.6, 0.6), (1.8, 4.2), tassel(0.6), facing="x")

FZ = -2.9
for s, n in ((1, "l"), (-1, "r")):
    ex = HX + s * 1.15
    p.bone(f"eye_{n}", (ex, 9.55, FZ - 0.03), "head")
    p.plane(f"eye_{n}", (ex, 9.55, FZ - 0.07), (1.55, 1.85), eye("#1c7c74", "#7cf4cc", INK), glow=True)
    p.bone(f"lid_{n}", (ex, 9.55, FZ - 0.09), "head")
    p.plane(f"lid_{n}", (ex, 9.55, FZ - 0.12), (1.65, 1.95), lid(INK))
    p.plane("head", (HX + s * 1.25, 10.9, FZ - 0.05), (1.2, 0.45), img_art(9, 3, lambda d, t, img, s=s: d.line(
        [(0, 0), (3, 0), (8, 2)] if s > 0 else [(0, 2), (5, 0), (8, 0)], fill=rgba("#a0582c"))))


def blush(d, t, img):
    d.ellipse([0, 0, 7, 4], fill=(255, 112, 120, 225))
    d.point((2, 1), fill=(255, 212, 216, 255))


bl = img_art(8, 5, blush)
for s in (1, -1):
    p.plane("head", (HX + s * 1.8, 8.35, FZ - 0.05), (0.95, 0.65), bl)
p.bone("mieng", (HX, 8.05, FZ - 0.05), "head")
p.plane("mieng", (HX, 8.05, FZ - 0.08), (1.3, 0.65), img_art(10, 5, lambda d, t, img: d.line([(1, 1), (3, 3), (6, 3), (8, 1)], fill=rgba("#8c2c38"))))
p.bone("float_mieng", (HX, 7.95, FZ - 0.06), "head")
p.plane("float_mieng", (HX, 7.9, FZ - 0.13), (1.35, 1.1), img_art(10, 8, lambda d, t, img: (
    d.chord([0, -5, 9, 7], 0, 180, fill=rgba("#7c1c38"), outline=rgba("#8c2c38")), d.ellipse([3, 4, 6, 6], fill=rgba("#ff8894")))))

# ---------------- hai ban tay ----------------
ARM_R, ARM_L = 0.6, -6.9  # tay gay gan dau dan, tay nhan phia kia con nhan


def mitt(d, t, W, H):
    skin(d, t, W, H)
    if W >= 6 and H >= 3:
        for x in (W // 3, 2 * W // 3):
            d.line([(x, H // 2), (x, H)], fill="#c07864")
        d.rectangle([0, 0, W - 1, H - 1], outline="#c88470")


def finger(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, 0), (0, H)], fill=SKIN_D)


def arm(n, x):
    b = p.bone(f"arm_{n}", (x, 11.2, 1.7), "than")
    block(b, (x, 11.15, 1.75), (1.4, 2.6, 1.4), SILK, silk)
    block(b, (x, 12.15, 0.45), (1.25, 1.1, 2.3), SILK, silk)
    block(b, (x, 12.0, -0.75), (2.05, 1.55, 0.55), SILK_L, cuff)
    t_ = p.bone(f"tay_{n}", (x, 11.7, -1.2), b)
    block(t_, (x, 11.5, -1.6), (2.0, 1.25, 1.1), SKIN, mitt, glow=True)
    for i, dx in enumerate((-0.68, 0.0, 0.68)):
        low = 0.2 * (i == 1)
        block(t_, (x + dx, 10.45 - low, -1.95), (0.52, 1.0, 0.55), SKIN, finger, glow=True)
        block(t_, (x + dx, 9.75 - low, -1.95), (0.36, 0.45, 0.38), GOLD, gold)
    block(t_, (x + (1.2 if n == "r" else -1.2), 11.15, -1.6), (0.55, 0.95, 0.6), SKIN, finger, glow=True)
    return b


arm("r", ARM_R)
arm("l", ARM_L)
# ban tay vay (xoe, long ban tay huong ra truoc)
VX = ARM_R - 0.55
p.bone("vay", (VX, 11.9, -1.3), "arm_r")


def palm(d, t, img):
    ink = rgba("#a85c4c")
    for x, y in ((5, 2), (10, 0), (15, 2)):
        d.rounded_rectangle([x - 2, y, x + 2, 14], radius=2, fill=rgba(SKIN), outline=ink)
        d.rectangle([x - 1, y + 1, x + 1, y + 3], fill=rgba(GOLD))
    d.polygon([(5, 13), (1, 9), (0, 12), (4, 18)], fill=rgba(SKIN), outline=ink)
    d.rounded_rectangle([3, 11, 17, 21], radius=4, fill=rgba(SKIN), outline=ink)
    d.rectangle([5, 10, 15, 13], fill=rgba(SKIN))
    d.arc([7, 14, 13, 19], 20, 160, fill=rgba(SKIN_D))


block("vay", (VX + 0.2, 12.6, -1.35), (1.5, 1.4, 0.55), SKIN, skin, glow=True)
p.plane("vay", (VX, 13.35, -1.7), (3.1, 3.4), img_art(20, 22, palm), glow=True)


# ---------------- dai lua am thanh ----------------
def note_shape(d, x, y, col, double=False, k=1):
    edge = (60, 20, 60, 255)
    for off, c in ((1, edge), (0, col)):
        X, Y = x + off, y + off
        d.ellipse([X, Y + 6 * k, X + 4 * k, Y + 9 * k], fill=c)
        d.line([(X + 4 * k, Y + 7 * k), (X + 4 * k, Y)], fill=c, width=max(1, k))
        if double:
            d.ellipse([X + 7 * k, Y + 5 * k, X + 11 * k, Y + 8 * k], fill=c)
            d.line([(X + 11 * k, Y + 6 * k), (X + 11 * k, Y - 1)], fill=c, width=max(1, k))
            d.line([(X + 4 * k, Y), (X + 11 * k, Y - 1)], fill=c, width=2)
        else:
            d.line([(X + 4 * k, Y), (X + 7 * k, Y + 3 * k)], fill=c, width=max(1, k))


def ribbon(d, t, path, width, base, hi, phase):
    top, bot, mid_ = [], [], []
    for i in range(41):
        u = i / 40
        x, y = path(u)
        y += 2.6 * S(TAU * (u * 2 - t + phase)) * S(math.pi * u) ** 0.3
        half = width * S(math.pi * (0.02 + 0.96 * u)) ** 0.8 * (0.65 + 0.35 * abs(math.cos(TAU * (u * 1.5 - t + phase))))
        top.append((x, y - half))
        bot.append((x, y + half))
        mid_.append((x, y - half * 0.3))
    for i in range(40):
        a = int(235 * min(1.0, 0.25 + 2.4 * S(math.pi * (i + 0.5) / 40)))
        fold = math.cos(TAU * ((i + 0.5) / 40 * 1.5 - t + phase))
        d.polygon([top[i], top[i + 1], bot[i + 1], bot[i]], fill=rgba(base if fold > 0 else hi, min(235, a)))
    d.line(mid_[2:-2], fill=(255, 255, 255, 220), width=1)


def path_a(u):
    return 3 + 138 * u, 40 - 24 * S(math.pi * u) - 9 * S(TAU * u * 1.5)


def ribbons(d, t, img):
    # hai dai lua uon chu S, xoan vao nhau
    ribbon(d, t, lambda u: (10 + 124 * u, 30 - 12 * S(math.pi * u) + 11 * S(TAU * u * 1.5 + 0.4)), 3.0, "#f46c98", "#ffc4dc", 0.45)
    ribbon(d, t, path_a, 4.4, "#38c4b4", "#a0f4e0", 0.0)
    for i, (u, col) in enumerate(((0.3, (255, 224, 104, 255)), (0.5, (255, 140, 190, 255)), (0.74, (144, 240, 224, 255)))):
        x, y = path_a(u + 0.04 * S(TAU * (t + i / 3)))
        note_shape(d, x - 3, max(1, y - 15 + 2 * S(TAU * (2 * t + i / 3))), col, i == 1)


p.bone("float_lua", (-0.5, 14.8, 4.2), "root")
p.plane("float_lua", (-0.5, 14.8, 4.2), (24, 12), img_art(144, 72, ribbons, True), glow=True)


def one_note(col, double=False):
    def fn(d, t, img):
        note_shape(d, 1, 2 + round(S(TAU * t * 2)), col, double)
    return img_art(14 if double else 10, 14, fn, True)


for i, (c, col, dbl) in enumerate((((-11.0, 14.6, -1.5), (255, 224, 104, 255), False), ((10.0, 15.2, -1.0), (144, 240, 224, 255), True))):
    f = p.bone(f"float_not{i}", c, "root")
    p.plane(f, c, (2.2 if not dbl else 3.0, 3.0), one_note(col, dbl), glow=True)
for i, c in enumerate(((-9.0, 4.0, -3.0), (9.6, 4.6, -2.0))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.6, 1.6), twinkle(("#fff2a8", "#d8fff4")[i]), glow=True)


# ---------------- hieu ung theo trang thai ----------------
def burst(d, t, img):
    W, H = img.size
    cols = ((255, 224, 104, 255), (255, 132, 184, 255), (144, 240, 224, 255), (196, 168, 255, 255))
    for i in range(8):
        a = TAU * (i / 8 + 0.04) + 0.1 * (i % 3)
        u = (t * 2 + i * 0.381) % 1
        r = 0.66 + 0.3 * u
        x, y = W / 2 + r * 43 * math.cos(a), H / 2 + r * 34 * S(a)
        note_shape(d, x - 4, y - 6, cols[i % 4], i % 3 == 0)
    for i, (x, y) in enumerate(((12, 20), (27, 66), (20, 47), (44, 8), (68, 72), (88, 18), (96, 55), (80, 38), (55, 78), (36, 28), (99, 74))):
        u = (t + i * 0.37) % 1
        xx, yy = x + 4 * S(TAU * (u + i / 5)), 4 + (y + u * (H - 10)) % (H - 10)
        an = TAU * (u + i * 0.29)
        k = 2.6 + (i % 3) * 0.7
        ax, ay = math.cos(an), S(an)
        d.polygon([(xx + ax * k * 1.4, yy + ay * k * 1.4), (xx - ay * k * 0.8, yy + ax * k * 0.8), (xx - ax * k, yy - ay * k),
                   (xx + ay * k * 0.8, yy - ax * k * 0.8)], fill=(255, 176, 208, 255), outline=(208, 64, 124, 255))


p.bone("float_no", (-0.5, 11, -4.2), "root")
p.plane("float_no", (-0.5, 11.5, -4.2), (24, 19), img_art(108, 86, burst, True), glow=True)


def chord(d, t, img):
    """Vong am toa ra tu cho gay."""
    for i in range(3):
        u = (t * 3 + i / 3) % 1
        r = 8 + 20 * u
        col = ((255, 244, 160), (144, 248, 224), (255, 168, 208))[i] + (int(255 * (1 - u * 0.75)),)
        for a0 in (200, -40):
            d.arc([31 - r, 33 - r, 33 + r, 35 + r], a0, a0 + 64, fill=(150, 44, 92, col[3]), width=4)
            d.arc([32 - r, 34 - r, 32 + r, 34 + r], a0 + 2, a0 + 62, fill=col, width=3)


p.bone("float_am", (ARM_R, 12, -3), "root")
p.plane("float_am", (ARM_R, 12.6, -3.2), (11, 11), img_art(64, 64, chord, True), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 120, 255))


p.bone("float_tim", (9.6, 14.4, -3), "root")
p.plane("float_tim", (9.6, 14.4, -3), (3.8, 3.3), img_art(16, 14, heart, True), glow=True)


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 40, 110, 255)), (0, (224, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_zz", (10.0, 15.2, -2), "root")
p.plane("float_zz", (10.0, 14.4, -2), (4.2, 4.2), img_art(18, 18, zzz, True), glow=True)


def moon(d, t, img):
    d.ellipse([2, 2, 25, 25], fill=(255, 232, 132, 255), outline=(220, 156, 48, 255))
    d.ellipse([9, -3, 31, 19], fill=(0, 0, 0, 0))
    d.line([(5, 14), (7, 16), (9, 14)], fill=(120, 72, 32, 255))


p.bone("float_trang", (-7.5, 15.4, 1), "root")
p.plane("float_trang", (-7.5, 15.4, 1), (4.2, 4.2), img_art(28, 28, moon), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "head", "arm_l", "arm_r", "tay_l", "tay_r", "mieng")
EXTRA = ("float_no", "float_am", "float_tim", "float_zz", "float_trang")


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "float_mieng", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


def vib(anim, on):
    p.animate(anim, "day_rung", "scale", lambda k: SHOW if on(k) else HIDE)


def pluck(anim, speed, depth):
    """Tay phai gay (nhun xuong), tay trai nhan rung."""
    p.animate(anim, "arm_r", "position", lambda k: (0.35 * S(TAU * k), -depth * max(0.0, S(TAU * speed * k)), 0))
    p.animate(anim, "arm_l", "position", lambda k: (0, -depth * 0.7 * max(0.0, -S(TAU * speed * k)), 0))


def bridges(anim, fn):
    for i in range(NS):
        p.animate(anim, f"nhan{i}", "position", lambda k, i=i: fn(k, i))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA + ("float_mieng",):
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "vay", "scale", lambda k: HIDE)
    p.animate(anim, "tay_r", "scale", lambda k: SHOW)
    p.animate(anim, "vay", "rotation", still)
    p.animate(anim, "float_lua", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
    p.animate(anim, "float_lua", "scale", lambda k: SHOW)
    for i in range(2):
        p.animate(anim, f"float_not{i}", "position", lambda k, i=i: (0.6 * S(TAU * (k + i / 2)), 0.9 * S(TAU * (2 * k + i / 2)), 0))
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 2)), 0))
    bridges(anim, lambda k, i: (0, 0, 0))
    vib(anim, lambda k: True)

# cho: tu dan, con nhan truot chinh am, chop mat, ngan nga
p.animate("idle", "bo", "position", lambda k: (0, 0.35 * S(TAU * k), 0))
pluck("idle", 6, 0.55)
bridges("idle", lambda k, i: (0.55 * S(TAU * 2 * k) * win((k + i * 0.04) % 1, 0.3, 0.75), 0, 0))
blink("idle", lambda k: 0.16 < k < 0.19 or 0.82 < k < 0.85)
talk("idle", lambda k: 0.48 < k < 0.68)

# di chuyen: chuc ra truoc, gay nhanh, hat
p.animate("fly", "root", "position", lambda k: (0, 1.0 + 0.8 * S(TAU * k), 0))
p.animate("fly", "bo", "rotation", lambda k: (22.5 if S(TAU * k) > 0.3 else 0, 0, 0))
pluck("fly", 3, 0.6)
bridges("fly", lambda k, i: (0.3 * S(TAU * (k + i / NS)), 0, 0))
talk("fly", lambda k: True)

# vui: bat len, lon mot vong quanh than dan, gay rao rat, hoa va not nhac bung ra
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.8)))
roll = lambda k: 360 * min(1.0, max(0.0, (k - 0.22) / 0.5))
p.animate("happy", "root", "position", lambda k: (0, 0, 0))
p.animate("happy", "root", "rotation", still)
p.animate("happy", "bo", "position", lambda k: (0, 5.0 * air(k) ** 0.6, 0))
p.animate("happy", "bo", "rotation", lambda k: (roll(k), 0, 0))
pluck("happy", 5, 0.7)
bridges("happy", lambda k, i: (0, 0.45 * air(k) * max(0.0, S(TAU * (4 * k - i / NS))), 0))
blink("happy", lambda k: True)
talk("happy", lambda k: True)
p.animate("happy", "float_no", "scale", pop(0.12, 0.98))
p.animate("happy", "float_lua", "position", lambda k: (0, 1.6 * air(k), 0))

# chao: gay mot hop am, cui chao roi vay tay
strum = lambda k: 0.06 < k < 0.34
bow = lambda k: 0.24 < k < 0.46
wave = lambda k: 0.46 < k < 0.94
p.animate("greet", "arm_r", "position", lambda k: (-1.1 + 2.2 * min(1.0, max(0.0, (k - 0.08) / 0.22)), -0.6, 0) if strum(k)
          else (0.1 * S(TAU * 5 * k), 1.3, -0.2) if wave(k) else (0, 0, 0))
p.animate("greet", "arm_l", "position", lambda k: (0, -0.4 if strum(k) else 0, 0))
p.animate("greet", "bo", "rotation", lambda k: (22.5 if bow(k) else 0, 0, 0))
p.animate("greet", "tay_r", "scale", lambda k: HIDE if wave(k) else SHOW)
p.animate("greet", "vay", "scale", lambda k: SHOW if wave(k) else HIDE)
p.animate("greet", "vay", "rotation", lambda k: (0, 0, (-22.5, 0, 22.5, 0)[int(k * 24) % 4]))
p.animate("greet", "float_am", "scale", pop(0.08, 0.46))
p.animate("greet", "float_tim", "scale", pop(0.52, 0.97))
blink("greet", lambda k: 0.22 < k < 0.48)
talk("greet", lambda k: wave(k))

# ngu: day im, dan ha xuong dai sen, tay buong, trang len
p.animate("sleep", "root", "position", lambda k: (0, 0, 0))
p.animate("sleep", "bo", "position", lambda k: (0, -0.5 + 0.25 * S(TAU * k), 0))
for n in ("l", "r"):
    p.animate("sleep", f"arm_{n}", "position", lambda k: (0, -0.35 + 0.08 * S(TAU * k), 0))
vib("sleep", lambda k: False)
p.animate("sleep", "float_lua", "scale", lambda k: HIDE)
for i in range(2):
    p.animate("sleep", f"float_not{i}", "scale", lambda k: HIDE)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_trang", "scale", lambda k: SHOW)
p.animate("sleep", "float_trang", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
blink("sleep", lambda k: True)
talk("sleep", lambda k: False)

p.spawn_style, p.despawn_style = "rise", "pop"
p.save()

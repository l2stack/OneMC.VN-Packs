"""May Game Thung (su thi): tu game thung co dien biet di. Man hinh vua la khuon mat vua chay tro "Hung Sao" tu ve
(be Giot Ngoc nhay qua cau gai, an sao), bang hieu neon, khe nhet xu, tay trai la nut bam khong lo, tay phai la can gat."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, flame

p = Pet(109, "may_game", "May Game Thung", "[su thi] may moc",
        "Tu game thung song: man hinh co mat va tro Hung Sao tu choi, bang neon, khe xu, tay can gat va tay nut bam")

INK = "#1c1238"
NAVY, NAVY_D, NAVY_L = "#34287c", "#221a54", "#5446ac"
PINK, CYAN, GOLD, GOLD_L = "#ff4f9e", "#3ce4e4", "#ffc233", "#fff0a0"
CHROME = "#c4cce0"

FONT = {"H": "x.x x.x xxx x.x x.x", "U": "x.x x.x x.x x.x xxx", "N": "xx. x.x x.x x.x x.x", "G": "xxx x.. x.x x.x xxx",
        "S": "xxx x.. xxx ..x xxx", "A": "xxx x.x xxx x.x x.x", "O": "xxx x.x x.x x.x xxx", "I": "xxx .x. .x. .x. xxx",
        "W": "x.x x.x x.x xxx x.x", "X": "x.x x.x .x. x.x x.x", "1": ".x. xx. .x. .x. xxx", "!": ".x. .x. .x. ... .x."}


def text(d, x, y, s, fill, k=1):
    for ch in s:
        if ch in FONT:
            for j, row in enumerate(FONT[ch].split()):
                for i, c in enumerate(row):
                    if c == "x":
                        d.rectangle([x + i * k, y + j * k, x + i * k + k - 1, y + j * k + k - 1], fill=fill)
        x += (4 if ch != " " else 2) * k


def star(d, x, y, r, fill, line=None):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        q = r if i % 2 == 0 else r * 0.45
        pts.append((x + q * math.cos(a), y + q * S(a)))
    d.polygon(pts, fill=fill, outline=line)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def block(bone, c, sz, color, fn, faces=None, rot=None, pivot=None, glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    dims = {"north": px(w, h), "south": px(w, h), "east": px(dp, h), "west": px(dp, h), "up": px(w, dp), "down": px(w, dp)}
    pick = {f: (faces or {}).get(f, fn) for f in dims}
    art = {f: pick[f] if pick[f].__code__.co_argcount == 1 else draw(*wh, pick[f], getattr(pick[f], "animated", False)) for f, wh in dims.items()}
    kw = {}
    if rot:
        kw = {"rot": rot, "pivot": pivot or c}
    p.box(bone, c, sz, color, art=art, glow=glow, **kw)


def solid(base, hi, lo):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        d.line([(0, 0), (W, 0)], fill=hi)
        d.line([(0, H - 1), (W, H - 1)], fill=lo)
        if W > 4:
            d.line([(0, 0), (0, H)], fill=hi)
            d.line([(W - 1, 1), (W - 1, H)], fill=lo)
    return fn


chrome = solid(CHROME, "#ffffff", "#7c84a8")
black = solid("#2a2040", "#5c5080", "#140c24")
pink = solid(PINK, "#ffa8d0", "#b42470")
gold = solid(GOLD, GOLD_L, "#c07818")
red = solid("#f03a4c", "#ff8c8c", "#a41c3c")
yellow = solid("#ffd42c", "#fff6a0", "#d8901c")


def navy(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=NAVY)
    for i in range(max(1, W * H // 26)):
        x, y = (i * 23 + H * 5) % max(1, W), (i * 13 + W * 3) % max(1, H)
        d.point((x, y), fill=("#8c7cf0", "#ff8cc4", "#74e8f4")[i % 3])
    d.line([(0, 0), (W, 0)], fill=NAVY_L)
    d.line([(0, H - 1), (W, H - 1)], fill=NAVY_D)


def neon(d, t, W, H):
    """Ong neon: day den chay."""
    d.rectangle([0, 0, W, H], fill=PINK)
    n = max(W, H)
    for i in range(-8, n + 8, 8):
        a = i + int(t * 8)
        box = [a, 0, a + 3, H] if W >= H else [0, a, W, a + 3]
        d.rectangle(box, fill="#fff0f8")


neon.animated = True


# ---------------- san neon ----------------
def floor(d, t, img):
    c = 47.5
    d.ellipse([1, 1, 94, 94], fill=(34, 22, 74, 235), outline=(60, 228, 228, 255), width=2)
    for x in range(8, 96, 10):
        h = math.sqrt(max(0, 45 ** 2 - (x - c) ** 2))
        d.line([(x, c - h), (x, c + h)], fill=(108, 84, 200, 255))
        d.line([(c - h, x), (c + h, x)], fill=(108, 84, 200, 255))
    r = 16 + 27 * t
    d.ellipse([c - r, c - r, c + r, c + r], outline=(255, 79, 158, int(255 * (1 - t * 0.5))), width=3)
    for i in range(16):
        a = TAU * i / 16
        on = (i + int(t * 8)) % 4 == 0
        x, y = c + 41 * math.cos(a), c + 41 * S(a)
        k = 2.4 if on else 1.4
        d.ellipse([x - k, y - k, x + k, y + k], fill=(255, 240, 160, 255) if on else (60, 228, 228, 255))


p.plane("root", (0, 0.15, 0), (16.5, 16.5), img_art(96, 96, floor, True), facing="y", glow=True)

p.bone("bo", (0, 2.4, 0), "root")
p.bone("than", (0, 2.4, 0), "bo")


# ---------------- chan: giay the thao ----------------
def shoe(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f03a4c")
    d.line([(0, 0), (W, 0)], fill="#ff9c9c")
    d.rectangle([0, H - 2, W, H], fill="#f8f4ff")
    for x in range(2, W - 1, 3):
        d.point((x, max(1, H // 3)), fill="#ffffff")


def lace(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f03a4c")
    for y in range(2, H - 2, 3):
        d.line([(W // 4, y), (W - W // 4, y + 1)], fill="#ffffff")
    d.rectangle([0, 0, W, 2], fill="#f8f4ff")


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 2.5, 2.4, 0.2), "bo")
    block(b, (s * 2.5, 1.9, 0.3), (1.5, 1.2, 1.5), CHROME, chrome)
    block(b, (s * 2.6, 0.95, -0.2), (2.6, 1.3, 3.3), "#f03a4c", shoe, faces={"up": lace})
    block(b, (s * 2.6, 0.75, -2.1), (2.2, 0.9, 0.7), "#f8f4ff", solid("#f8f4ff", "#ffffff", "#b8b0d8"))


# ---------------- than duoi: cua xu ----------------
def lower_front(d, t, W, H):
    navy(d, t, W, H)
    for x0, col in ((1, PINK), (4, CYAN)):
        for x, sg in ((x0, 1), (W - 1 - x0, -1)):
            d.line([(x, 1), (x, H - 8), (x + sg * 3, H - 2)], fill=col, width=2)


def lower_back(d, t, W, H):
    navy(d, t, W, H)
    for i, col in enumerate((PINK, GOLD, CYAN)):
        y = H - 3 - i * 3
        d.rectangle([0, y - 1, W, y], fill=col)
    star(d, 5, 5, 4, GOLD, "#a05c10")
    star(d, W - 6, 7, 3, CYAN, "#1c7c90")


block("than", (0, 2.8, 0.4), (9.3, 0.8, 6.2), "#2a2040", black)
block("than", (0, 5.9, 0.45), (8.8, 5.4, 5.7), NAVY, navy, faces={"north": lower_front, "south": lower_back})


def door(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#4c4468")
    d.rectangle([0, 0, W - 1, H - 1], outline="#c4cce0")
    for x, y in ((2, 2), (W - 3, 2), (2, H - 3), (W - 3, H - 3)):
        d.point((x, y), fill="#ffffff")
    glow = (255, 150, 40) if int(t * 4) % 2 else (255, 196, 70)
    for cx in (W // 4 + 1, W - W // 4 - 2):
        d.rectangle([cx - 3, 3, cx + 2, 12], fill=glow, outline="#8c3c10")
        d.line([(cx - 1, 5), (cx - 1, 10)], fill="#3c1408", width=2)
    text(d, W // 2 - 1, 5, "1", "#fff0a0")
    d.rectangle([W // 2 - 5, H - 6, W // 2 + 4, H - 3], fill="#1c1430", outline="#8c84ac")


door.animated = True
block("than", (0, 5.7, -2.55), (5.0, 4.2, 0.4), "#4c4468", chrome, faces={"north": door})
for x in (-1.25, 1.25):
    block("than", (x, 5.0, -2.88), (1.2, 0.5, 0.3), "#8c84ac", chrome)


# nap sau: quat tan nhiet
def hatch(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#4c4480")
    d.rectangle([0, 0, W - 1, H - 1], outline="#a89cdc")
    for y in range(3, H - 2, 3):
        d.line([(W // 2 + 3, y), (W - 3, y)], fill=INK)
    cx, cy, r = W // 4 + 2, H // 2, min(W // 4, H // 2 - 2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK, outline="#c4cce0")
    for i in range(3):
        a = 360 * t / 3 * 2 + i * 120
        d.pieslice([cx - r + 1, cy - r + 1, cx + r - 1, cy + r - 1], a, a + 55, fill="#3ce4e4")
    d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill="#ffffff")


hatch.animated = True
block("than", (0, 6.1, 3.4), (6.2, 3.2, 0.3), "#4c4480", chrome, faces={"south": hatch})


# ---------------- ban dieu khien ----------------
def deck_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#3c2c8c")
    for i in range(-H, W, 7):
        d.line([(i, H), (i + H, 0)], fill="#4c3ca4", width=2)
    d.rectangle([0, 0, W - 1, H - 1], outline=CYAN)


def deck_front(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=INK)
    for i, x in enumerate(range(1, W - 2, 4)):
        d.rectangle([x, 1, x + 1, H - 2], fill=(PINK, GOLD, CYAN)[(i + int(t * 6)) % 3])


deck_front.animated = True
block("than", (0, 9.2, -0.6), (8.9, 1.2, 8.0), "#3c2c8c", navy, faces={"up": deck_top, "north": deck_front})
block("than", (0, 9.75, -4.65), (9.1, 0.35, 0.4), PINK, neon, glow=True)
block("than", (0, 8.5, -4.45), (8.6, 0.3, 0.35), CHROME, chrome)

# can gat mini + 3 nut tren ban
p.bone("gat", (3.0, 9.8, -3.3), "than")
block("than", (3.0, 10.0, -3.3), (1.5, 0.35, 1.5), "#2a2040", black)
block("gat", (3.0, 10.55, -3.3), (0.35, 0.9, 0.35), CHROME, chrome)
block("gat", (3.0, 11.15, -3.3), (0.9, 0.8, 0.9), "#f03a4c", red)
for i, (x, z, col, fn) in enumerate(((-0.9, -3.0, "#ffd42c", yellow), (-2.3, -3.5, "#3ce4e4", solid(CYAN, "#c4ffff", "#1c94a8")),
                                     (-3.6, -3.0, "#f03a4c", red))):
    p.bone(f"nut{i}", (x, 9.8, z), "than")
    block("than", (x, 9.92, z), (1.2, 0.25, 1.2), "#2a2040", black)
    block(f"nut{i}", (x, 10.18, z), (0.85, 0.4, 0.85), col, fn, glow=True)


# ---------------- khoang man hinh ----------------
def upper_back(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=NAVY_D)
    cx = W // 2
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(34 + y * 3, 26 + y, 84 + y))
    d.ellipse([cx - 11, 5, cx + 11, 27], fill=GOLD)
    for i, y in enumerate((15, 19, 22, 25)):
        d.rectangle([0, y, W, y + i // 2], fill=(34 + y * 3, 26 + y, 84 + y))
    for i in range(12):
        x, y = (i * 13 + 3) % W, (i * 7 + 2) % 14 + 1
        if abs(x - cx) > 12:
            d.point((x, y), fill="#ffffff" if (i + int(t * 4)) % 3 else "#74e8f4")
    d.rectangle([0, H - 4, W, H], fill=INK)
    for x in range(-12, W + 12, 6):
        d.line([(x, H - 1), (cx + (x - cx) // 2, H - 4)], fill=PINK)
    d.line([(0, H - 4), (W, H - 4)], fill=CYAN)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY_L)


upper_back.animated = True
block("than", (0, 13.5, 0.75), (8.8, 7.4, 4.7), NAVY, navy, faces={"south": upper_back})
bezel = solid("#2a2040", "#5c5080", "#140c24")


def side_bezel(d, t, W, H):
    bezel(d, t, W, H)
    for i, y in enumerate(range(2, H - 1, 4)):
        d.point((W // 2, y), fill=(CYAN, PINK, GOLD)[(i + int(t * 6)) % 3])


side_bezel.animated = True
for s in (1, -1):
    block("than", (s * 3.95, 13.5, -1.85), (0.9, 7.35, 0.6), "#2a2040", bezel, faces={"north": side_bezel})
block("than", (0, 16.95, -1.85), (7.0, 0.5, 0.58), "#2a2040", bezel)
block("than", (0, 10.15, -1.85), (7.0, 0.7, 0.58), "#2a2040", bezel)


# ---------------- man hinh + tro choi Hung Sao (70 x 61 px) ----------------
def screen(d, t, img):
    W, H = img.size
    f = int(t * 8) % 8
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(120 + 130 * k), int(204 + 26 * k), int(255 - 30 * k)))
    # may xa
    for x, y in ((8, 6), (44, 3), (66, 14)):
        x = (x - f * 2) % 86 - 8
        for dx, dy, r in ((0, 1, 3), (4, 0, 4), (9, 1, 3)):
            d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=(255, 255, 255))
    gy = H - 6
    for x in range(-16, W + 16, 16):
        x0 = x - (f * 2) % 16
        d.ellipse([x0 - 9, gy - 7, x0 + 9, gy + 8], fill=(150, 220, 170))
    d.rectangle([0, gy, W, H], fill=(196, 108, 72))
    d.rectangle([0, gy, W, gy + 1], fill=(72, 190, 92))
    for x in range(-8, W + 8, 8):
        x0 = x - (f * 4) % 8
        d.rectangle([x0, gy + 3, x0 + 2, gy + 4], fill=(232, 156, 100))
    # cau gai tim
    for base in (60, 124):
        x = (base - 8 * f) % 72 - 2
        d.ellipse([x - 3, gy - 6, x + 3, gy], fill=(132, 68, 180), outline=(60, 24, 96))
        for dx, dy in ((0, -8), (-5, -6), (5, -6)):
            d.line([(x, gy - 3), (x + dx, gy + dy + 1)], fill=(60, 24, 96))
        d.point((x - 1, gy - 4), fill=(255, 255, 255))
        d.point((x + 1, gy - 4), fill=(255, 255, 255))
    # sao can an
    x = (28 - 8 * f) % 72 - 2
    if not 1 <= f <= 3:
        star(d, x, gy - 7, 4.2, (255, 208, 40), (160, 92, 16))
    hx = 16
    if f in (1, 2):
        for dx, dy in ((-6, -5), (0, -8), (7, -5), (-8, 1), (8, 1)):
            r = f
            px, py = hx + dx * r * 0.8, gy - 8 + dy * r * 0.7
            d.line([(px - 1, py), (px + 1, py)], fill=(255, 255, 255))
            d.line([(px, py - 1), (px, py + 1)], fill=(255, 196, 40))
    # be Giot Ngoc: giot thach xanh co choi la
    jump = {4: 6, 5: 10, 6: 7}.get(f, f % 2)
    y = gy - jump
    d.ellipse([hx - 5, y - 9, hx + 5, y], fill=(24, 188, 176), outline=(20, 80, 100))
    d.line([(hx, y - 9), (hx, y - 11)], fill=(20, 80, 100))
    d.ellipse([hx, y - 13, hx + 4, y - 11], fill=(92, 200, 72))
    for ex in (hx - 1, hx + 3):
        d.rectangle([ex, y - 6, ex, y - 4], fill=(20, 32, 60))
    d.point((hx - 3, y - 7), fill=(220, 255, 250))
    # diem so: tim + sao
    for i in range(3):
        x = 3 + i * 6
        d.polygon([(x, 3), (x + 1, 2), (x + 2, 3), (x + 3, 2), (x + 4, 3), (x + 4, 4), (x + 2, 6), (x, 4)], fill=(255, 72, 120))
    star(d, W - 17, 5, 3.6, (255, 208, 40), (160, 92, 16))
    text(d, W - 12, 3, "11" if f >= 1 else "1", (60, 36, 100))
    # vien CRT bo goc + soc quet
    for y in range(0, H, 3):
        for x in range(W):
            r, g, b, a = img.getpixel((x, y))
            img.putpixel((x, y), (r * 15 // 16, g * 15 // 16, b * 15 // 16, a))
    for cx, cy, sx, sy in ((0, 0, 1, 1), (W - 1, 0, -1, 1), (0, H - 1, 1, -1), (W - 1, H - 1, -1, -1)):
        for i, n in enumerate((4, 2, 1, 1)):
            d.line([(cx, cy + sy * i), (cx + sx * (n - 1), cy + sy * i)], fill=(42, 32, 64))


SZ = -1.63
p.plane("than", (0, 13.6, SZ), (7.0, 6.2), img_art(70, 62, screen, True), glow=True)

# ---- mat tren man hinh ----
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.55, 14.55, SZ - 0.05), "than")
    p.plane(f"eye_{n}", (s * 1.55, 14.55, SZ - 0.08), (1.65, 1.8), eye("#7c2cb4", "#ff8ce0", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.55, 14.55, SZ - 0.1), "than")
    p.plane(f"lid_{n}", (s * 1.55, 14.45, SZ - 0.12), (1.9, 2.0), lid(INK), glow=True)


def blush(d, t, img):
    d.ellipse([0, 0, 8, 4], fill=(255, 112, 150, 230))
    d.line([(2, 2), (3, 1)], fill=(255, 224, 232, 255))


for s in (1, -1):
    p.plane("than", (s * 2.6, 13.35, SZ - 0.05), (0.95, 0.55), img_art(9, 5, blush), glow=True)


def smile(d, t, img):
    d.line([(1, 1), (3, 3), (5, 1), (7, 3), (9, 1)], fill=(60, 24, 80, 255))


def open_mouth(d, t, img):
    d.chord([0, -5, 11, 7], 0, 180, fill=(140, 32, 84, 255), outline=(60, 24, 80, 255))
    d.ellipse([3, 4, 8, 7], fill=(255, 128, 160, 255))


p.bone("mieng", (0, 13.25, SZ - 0.06), "than")
p.plane("mieng", (0, 13.25, SZ - 0.08), (1.4, 0.65), img_art(11, 5, smile), glow=True)
p.bone("float_mieng", (0, 13.2, SZ - 0.1), "than")
p.plane("float_mieng", (0, 13.1, SZ - 0.13), (1.55, 1.05), img_art(12, 8, open_mouth), glow=True)


# man hinh ngu (toi, mat nham, trang khuyet)
def night(d, t, img):
    W, H = img.size
    d.rectangle([0, 0, W, H], fill=(26, 20, 62, 255))
    for i in range(22):
        x, y = (i * 29 + 7) % W, (i * 17 + 3) % (H - 14)
        if not (10 < y < 40 and 10 < x < 60):
            d.point((x, y), fill=(255, 255, 255, 255) if (i + int(t * 8)) % 4 else (120, 110, 190, 255))
    for cx in (19, 50):
        d.arc([cx - 7, 17, cx + 7, 29], 20, 160, fill=(116, 232, 244, 255), width=2)
    d.arc([31, 31, 39, 37], 20, 160, fill=(116, 232, 244, 255))
    for cx in (10, 59):
        d.ellipse([cx - 4, 32, cx + 4, 35], fill=(160, 70, 140, 255))
    d.ellipse([55, 3, 66, 14], fill=(255, 232, 132, 255))
    d.ellipse([52, 1, 62, 11], fill=(26, 20, 62, 255))
    gy = H - 6
    d.rectangle([0, gy, W, H], fill=(68, 46, 98, 255))
    d.line([(0, gy), (W, gy)], fill=(72, 140, 130, 255))
    br = int(t * 8) % 8 >= 4
    d.ellipse([11, gy - 7 + br, 23, gy], fill=(36, 140, 150, 255), outline=(16, 60, 90, 255))
    for ex in (16, 19):
        d.line([(ex - 1, gy - 3), (ex, gy - 3)], fill=(14, 30, 56, 255))
    for cx, cy, sx, sy in ((0, 0, 1, 1), (W - 1, 0, -1, 1), (0, H - 1, 1, -1), (W - 1, H - 1, -1, -1)):
        for i, n in enumerate((4, 2, 1, 1)):
            d.line([(cx, cy + sy * i), (cx + sx * (n - 1), cy + sy * i)], fill=(42, 32, 64, 255))


p.bone("float_dem", (0, 13.6, SZ - 0.16), "than")
p.plane("float_dem", (0, 13.6, SZ - 0.18), (7.0, 6.2), img_art(70, 62, night, True), glow=True)


# man hinh thang lon (dai duoi): phu len tro choi
def win_banner(d, t, img):
    W, H = img.size
    f = int(t * 8)
    d.rectangle([0, 0, W - 1, H - 1], fill=(52, 24, 104, 255), outline=(255, 240, 160, 255))
    for i in range(0, W, 6):
        d.rectangle([i + f % 2 * 3, 2, i + f % 2 * 3 + 1, 3], fill=(60, 228, 228, 255))
        d.rectangle([i + (1 - f % 2) * 3, H - 4, i + (1 - f % 2) * 3 + 1, H - 3], fill=(60, 228, 228, 255))
    col = (255, 212, 44, 255) if f % 2 else (255, 110, 176, 255)
    text(d, W // 2 - 11, 7, "WIN!", col if f % 4 < 2 else (255, 255, 255, 255), 2 if W > 60 else 1)
    for x in (10, W - 11):
        star(d, x, 12, 6 + f % 2, (255, 212, 44, 255), (160, 92, 16, 255))


p.bone("float_thang", (0, 11.8, SZ - 0.06), "than")
p.plane("float_thang", (0, 11.75, SZ - 0.1), (6.9, 2.4), img_art(69, 24, win_banner, True), glow=True)


# ---------------- bang hieu neon ----------------
def marquee(d, t, W, H):
    f = int(t * 8)
    d.rectangle([0, 0, W, H], fill="#2a1466")
    for i in range(12):
        a = TAU * (i / 12 + t / 12)
        d.polygon([(W / 2, H / 2), (W / 2 + 90 * math.cos(a), H / 2 + 90 * S(a)),
                   (W / 2 + 90 * math.cos(a + 0.22), H / 2 + 90 * S(a + 0.22))], fill="#44208c")
    x0, y0 = W // 2 - 29, H // 2 - 5
    text(d, x0 + 1, y0 + 1, "HUNG SAO", "#ff2c8c", 2)
    text(d, x0, y0, "HUNG SAO", "#ffffff" if f % 4 == 3 else "#ffe860", 2)
    k = 0
    for x in range(2, W - 2, 5):
        for y in (1, H - 3):
            d.rectangle([x, y, x + 1, y + 1], fill="#fff6b0" if (k + f) % 3 == 0 else "#c86c20")
        k += 1
    d.rectangle([0, 0, W - 1, H - 1], outline=CYAN)


marquee.animated = True


def marquee_back(d, t, W, H):
    navy(d, t, W, H)
    for i, col in enumerate((PINK, GOLD, CYAN)):
        d.rectangle([0, 3 + i * 3, W, 4 + i * 3], fill=col)
    cx = W // 2
    d.ellipse([cx - 7, 0, cx + 7, H - 1], fill=INK, outline="#c4cce0")
    star(d, cx, H // 2, 5.5, GOLD)


block("than", (0, 18.7, -0.05), (8.8, 3.0, 6.3), NAVY, navy, faces={"north": draw(70, 16, marquee, True), "south": marquee_back})
# hop den marquee: mat truoc rieng, net hon
p.plane("than", (0, 18.7, -3.23), (8.6, 2.8), img_art(70, 22, lambda d, t, img: marquee(d, t, 70, 22), True), glow=True)


def top_art(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=NAVY_D)
    d.rectangle([1, 1, W - 2, H - 2], outline=PINK)
    d.rectangle([3, 3, W - 4, H - 4], outline=CYAN)
    star(d, W / 2, H / 2, min(W, H) * 0.3, GOLD, "#a05c10")


block("than", (0, 20.45, 0), (9.4, 0.5, 6.8), PINK, neon, faces={"up": top_art, "down": black})

# dinh: ngoi sao vang xoay
block("than", (0, 20.95, 0), (2.0, 0.5, 2.0), CHROME, chrome)
block("than", (0, 21.45, 0), (0.45, 0.7, 0.45), CHROME, chrome)


def topper(d, t, img):
    star(d, 15.5, 16, 15, (255, 194, 51, 255), (150, 80, 12, 255))
    star(d, 15.5, 16, 9, (255, 236, 130, 255))
    for x in (12, 18):
        d.rectangle([x, 13, x + 1, 17], fill=(60, 28, 70, 255))
    d.arc([12, 15, 19, 21], 20, 160, fill=(60, 28, 70, 255))
    g = int(t * 8) % 8
    d.line([(8 + g, 10), (10 + g, 8)], fill=(255, 255, 255, 255))


p.bone("spin_sao", (0, 23.0, 0), "than")
p.plane("spin_sao", (0, 23.0, 0), (3.4, 3.4), img_art(32, 32, topper, True), glow=True)
p.plane("spin_sao", (0, 23.0, 0), (3.4, 3.4), img_art(32, 32, topper, True), facing="x", glow=True)


# ---------------- tam hong: hinh ve ben ----------------
def side_art(d, t, img):
    # x = 0 la phia sau, x = W la phia truoc; z: -4.9..3.7, y: 2.4..20.8
    def P(z, y):
        return ((3.7 - z) * 5, (20.8 - y) * 5)

    outline = [P(3.6, 20.7), P(-3.4, 20.7), P(-3.4, 17.2), P(-2.3, 16.4), P(-2.6, 11.2), P(-4.85, 10.0),
               P(-4.85, 8.5), P(-3.0, 7.8), P(-2.9, 2.45), P(3.6, 2.45)]
    d.polygon(outline, fill=(52, 40, 124, 255))
    # tia chop cau vong + ten lua sao
    for i, col in enumerate(((255, 79, 158, 255), (255, 194, 51, 255), (60, 228, 228, 255))):
        o = i * 1.0
        d.line([P(3.6, 8.6 - o), P(1.4, 10.4 - o), P(0.6, 9.2 - o), P(-2.6, 13.4 - o)], fill=col, width=4)
    cx, cy = P(0.5, 16.0)
    star(d, cx, cy, 11, (255, 194, 51, 255), (150, 80, 12, 255))
    star(d, cx, cy, 6, (255, 240, 160, 255))
    bx, by = P(0.4, 5.2)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(24, 188, 176, 255), outline=(150, 255, 240, 255))
    d.ellipse([bx - 1, by - 14, bx + 6, by - 9], fill=(120, 220, 80, 255))
    for ex in (bx - 3, bx + 3):
        d.rectangle([ex - 1, by - 3, ex, by + 1], fill=(20, 24, 60, 255))
    d.arc([bx - 3, by, bx + 3, by + 5], 20, 160, fill=(20, 24, 60, 255))
    for i, (z, y) in enumerate(((2.6, 18.8), (-1.6, 18.6), (2.4, 13.6), (-1.4, 12.6), (2.4, 3.8), (-1.8, 3.6), (2.8, 11.6))):
        x, yy = P(z, y)
        r = 1 + ((i + int(t * 8)) % 4 == 0)
        d.line([(x - r, yy), (x + r, yy)], fill=(255, 255, 255, 255))
        d.line([(x, yy - r), (x, yy + r)], fill=(255, 255, 255, 255))
    # vien nep nhua co den chay
    pts = outline + [outline[0]]
    d.line(pts, fill=(255, 79, 158, 255), width=3, joint="curve")
    n = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        s = (t * 8) % 8
        while s < L:
            x, y = x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L
            d.rectangle([x - 1, y - 1, x, y], fill=(255, 240, 248, 255))
            s += 8
            n += 1


for s in (1, -1):
    p.plane("than", (s * 4.5, 11.6, -0.6), (8.6, 18.4), img_art(43, 92, side_art, True), facing="x")


# ---------------- tay ----------------
def cable(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#3c3458")
    for y in range(1, H, 2):
        d.line([(0, y), (W, y)], fill="#8c80b4")


# tay trai (+x): nut bam khong lo
b = p.bone("arm_l", (4.6, 12.0, -0.8), "than")
block(b, (4.9, 12.0, -0.8), (0.9, 1.7, 1.7), CHROME, chrome)
block(b, (5.75, 11.55, -0.85), (1.3, 0.95, 0.95), "#3c3458", cable)
block(b, (6.55, 10.85, -0.9), (0.95, 1.2, 0.95), "#3c3458", cable)


def ring_face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CHROME)
    d.rectangle([2, 2, W - 3, H - 3], fill="#2a2040")


def dome_face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#ffd42c")
    d.line([(0, 0), (W, 0)], fill="#fff6a0")
    d.line([(0, H - 1), (W, H - 1)], fill="#d8901c")
    star(d, (W - 1) / 2, H / 2, min(W, H) * 0.38, "#ff7a1c")
    d.rectangle([2, 2, 3, 3], fill="#ffffff")


block(b, (6.9, 9.6, -1.0), (3.1, 2.2, 1.5), CHROME, chrome, faces={"north": ring_face, "south": ring_face})
block(b, (6.9, 9.6, -1.01), (2.2, 3.1, 1.48), CHROME, chrome, faces={"north": ring_face, "south": ring_face})
block(b, (6.9, 9.6, -2.0), (2.35, 1.6, 0.8), "#ffd42c", yellow, faces={"north": dome_face}, glow=True)
block(b, (6.9, 9.6, -2.01), (1.6, 2.35, 0.78), "#ffd42c", yellow, faces={"north": dome_face}, glow=True)


# tay phai (-x): can gat
def ball(d, t, W, H):
    red(d, t, W, H)
    d.rectangle([1, 1, max(1, W // 3), max(1, H // 4)], fill="#ffd0d0")


b = p.bone("arm_r", (-4.6, 12.0, -0.8), "than")
block(b, (-4.9, 12.0, -0.8), (0.9, 1.7, 1.7), CHROME, chrome)
block(b, (-5.75, 11.55, -0.85), (1.3, 0.95, 0.95), "#3c3458", cable)
block(b, (-6.75, 11.1, -0.9), (1.9, 0.7, 1.9), "#2a2040", black)
block(b, (-6.75, 11.75, -0.9), (1.2, 0.7, 1.2), "#2a2040", black)
block(b, (-6.75, 12.6, -0.9), (0.6, 1.3, 0.6), CHROME, chrome)
block(b, (-6.75, 14.1, -0.9), (2.5, 1.8, 1.9), "#f03a4c", ball)
block(b, (-6.75, 14.1, -0.9), (1.9, 2.5, 1.88), "#f03a4c", ball)
block(b, (-6.75, 14.1, -0.9), (1.88, 1.78, 2.5), "#f03a4c", ball)


# ---------------- do trang tri + hieu ung ----------------
def token(spin):
    def fn(d, t, img):
        w = max(2, round(9 * abs(math.cos(math.pi * (t + spin)))))
        d.ellipse([10 - w, 1, 10 + w, 19], fill=(255, 194, 51, 255), outline=(150, 80, 12, 255))
        if w > 5:
            d.ellipse([13 - w, 4, 7 + w, 16], outline=(255, 240, 160, 255))
            star(d, 10, 10, 4, (255, 240, 160, 255))
    return fn


for i, c in enumerate(((-7.2, 18.4, -1.5), (7.2, 16.0, -1.5))):
    f = p.bone(f"float_xu{i}", c, "root")
    p.plane(f, c, (2.0, 2.0), img_art(21, 21, token(i * 0.3), True), glow=True)
for i, c in enumerate(((6.4, 21.0, -1), (-5.6, 22.2, -1), (-7.6, 7.0, -2.5))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.5, 1.5), twinkle(("#fff2a8", "#8cf4f4", "#ff9ccc")[i]), glow=True)

# chong xu duoi san
for x, z, h in ((6.0, -3.4, 1.5), (7.0, -1.9, 0.9), (-6.4, -2.8, 0.7)):
    def coins(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=GOLD)
        for y in range(0, H, 2):
            d.line([(0, y), (W, y)], fill="#c07818")
        d.line([(1, 0), (1, H)], fill=GOLD_L)
    block("root", (x, 0.15 + h / 2, z), (1.4, h, 1.4), GOLD, coins,
          faces={"up": lambda d, t, W, H: (gold(d, t, W, H), star(d, W / 2 - 0.5, H / 2, min(W, H) * 0.35, GOLD_L))})


# xu roi vao khe (greet)
def coin_in(d, t, img):
    d.ellipse([1, 1, 14, 14], fill=(255, 194, 51, 255), outline=(150, 80, 12, 255))
    d.ellipse([4, 4, 11, 11], outline=(255, 240, 160, 255))
    text(d, 6, 5, "1", (150, 80, 12, 255))


p.bone("float_nap", (1.25, 5.0, -3.3), "than")
p.plane("float_nap", (1.25, 5.0, -3.3), (1.8, 1.8), img_art(16, 16, coin_in), glow=True)


def hello(d, t, img):
    d.rounded_rectangle([0, 0, 25, 17], 5, fill=(255, 255, 255, 255), outline=(52, 40, 124, 255))
    d.polygon([(16, 17), (22, 21), (21, 16)], fill=(255, 255, 255, 255), outline=(52, 40, 124, 255))
    d.line([(17, 17), (20, 17)], fill=(255, 255, 255, 255))
    text(d, 6, 4, "HI!", (255, 60, 140, 255), 1 if int(t * 8) % 4 < 2 else 1)


p.bone("float_hi", (6.6, 19.0, -3.4), "root")
p.plane("float_hi", (6.6, 19.0, -3.4), (4.8, 4.0), img_art(26, 22, hello, True), glow=True)


def burst(d, t, img):
    W, H = img.size
    for i in range(18):
        u = (t + i * 0.37) % 1
        side = -1 if i % 2 else 1
        x = W / 2 + side * (27 + (i % 5) * 4 + 10 * u)
        y = H * 0.78 - 58 * u + 46 * u * u - (i % 4) * 9
        w = max(1.0, 4 * abs(math.cos(TAU * (t + i / 7))))
        if i % 3:
            d.ellipse([x - w, y - 4, x + w, y + 4], fill=(255, 194, 51, 255), outline=(150, 80, 12, 255))
        else:
            star(d, x, y, 5, [(255, 79, 158, 255), (60, 228, 228, 255), (255, 240, 160, 255)][i // 3 % 3])


p.bone("float_phao", (0, 13, -3.6), "root")
p.plane("float_phao", (0, 13, -5.2), (22, 22), img_art(96, 96, burst, True), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 120, 255))


p.bone("float_tim", (-6.8, 19.0, -3), "root")
p.plane("float_tim", (-6.8, 19.0, -3), (4.0, 3.5), img_art(16, 14, heart, True), glow=True)


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 40, 110, 255)), (0, (224, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_zz", (-7.0, 19.0, -3), "root")
p.plane("float_zz", (-7.0, 19.0, -3), (4.6, 4.6), img_art(18, 18, zzz, True), glow=True)

# lua phan luc duoi giay khi bay
_jet = flame((255, 79, 158, 235), (255, 194, 51, 255), (255, 252, 220, 255), 16, 24)


def jet(t):
    return _jet(t).transpose(Image.FLIP_TOP_BOTTOM)


jet.animated = True
for s, n in ((1, "l"), (-1, "r")):
    f = p.bone(f"float_lua_{n}", (s * 2.6, 0.3, 0), f"leg_{n}")
    p.plane(f, (s * 2.6, -1.2, 0), (2.4, 3.2), jet, glow=True)
    p.plane(f, (s * 2.6, -1.2, 0), (2.4, 3.2), jet, facing="x", glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "arm_l", "arm_r", "leg_l", "leg_r", "gat", "nut0", "nut1", "nut2", "mieng")
HIDDEN = ("float_mieng", "float_dem", "float_thang", "float_nap", "float_hi", "float_phao", "float_tim", "float_zz",
          "float_lua_l", "float_lua_r")


def blink(anim, on_l, on_r=None):
    for n, on in (("l", on_l), ("r", on_r or on_l)):
        p.animate(anim, f"eye_{n}", "scale", lambda k, on=on: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k, on=on: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "float_mieng", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


def play(anim, speed):
    """Can gat lac, nut tren ban tu nhun."""
    p.animate(anim, "gat", "rotation", lambda k: (0, 0, 22.5 if S(TAU * speed * k) > 0.5 else (-22.5 if S(TAU * speed * k) < -0.5 else 0)))
    for i in range(3):
        p.animate(anim, f"nut{i}", "position", lambda k, i=i: (0, -0.25 if S(TAU * (speed * k + i / 3)) > 0.6 else 0, 0))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in HIDDEN:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    for i in range(2):
        p.animate(anim, f"float_xu{i}", "position", lambda k, i=i: (0, 0.7 * S(TAU * (k + i / 2)), 0))
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 3)), 0))

# cho: tu choi game, nhun nhe, chop mat
play("idle", 4)
p.animate("idle", "than", "position", lambda k: (0, 0.25 * S(TAU * 2 * k), 0))
blink("idle", lambda k: 0.18 < k < 0.22 or 0.78 < k < 0.82)
talk("idle", lambda k: 0.46 < k < 0.62)
p.animate("idle", "arm_l", "rotation", lambda k: (0, 0, 8 * S(TAU * 2 * k)))
p.animate("idle", "arm_r", "rotation", lambda k: (0, 0, -8 * S(TAU * 2 * k + 1)))

# bay: nghieng nguoi, giay phun lua
play("fly", 2)
p.animate("fly", "root", "position", lambda k: (0, 2.6 + 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "bo", "rotation", lambda k: (22.5, 0, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (-22.5 if S(TAU * 2 * k) > 0 else 0)))
    p.animate("fly", f"leg_{n}", "rotation", lambda k, s=s: (22.5, 0, 0))
    p.animate("fly", f"float_lua_{n}", "scale", lambda k, s=s: (1, 1 + 0.2 * S(TAU * 4 * k + s), 1))
blink("fly", lambda k: False)
talk("fly", lambda k: True)

# vui: trung giai doc dac - nhay, xoay, xu va sao ban ra
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.75)))
p.animate("happy", "root", "rotation", still)
p.animate("happy", "bo", "position", lambda k: (0, 3.2 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.2) / 0.4)), 0))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, (67.5 if int(k * 10) % 2 else 45) if 0.12 < k < 0.9 else 0))
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, -(45 if int(k * 10) % 2 else 22.5) if 0.12 < k < 0.9 else 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"leg_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 if 0.2 < k < 0.8 else 0))
blink("happy", lambda k: 0.08 < k < 0.93)
talk("happy", lambda k: True)
play("happy", 6)
p.animate("happy", "float_thang", "scale", lambda k: SHOW if 0.08 < k < 0.95 else HIDE)
p.animate("happy", "float_phao", "scale", pop(0.14, 0.97))
p.animate("happy", "float_tim", "scale", pop(0.3, 0.95))

# chao: nhet xu -> may giat minh bat sang -> nhay mat, vay can gat
wave = lambda k: 0.34 < k < 0.92
p.animate("greet", "float_nap", "scale", lambda k: SHOW if k < 0.3 else HIDE)
p.animate("greet", "float_nap", "position", lambda k: (0, 3.0 * max(0.0, 1 - k / 0.22), -1.2 * max(0.0, 1 - k / 0.22)) if k < 0.22
          else (0, 0, 1.2 * min(1.0, (k - 0.22) / 0.08)))
bump = lambda k: win(k, 0.24, 0.46)
p.animate("greet", "than", "scale", lambda k: (1 + 0.05 * bump(k), 1 - 0.06 * bump(k), 1 + 0.05 * bump(k)))
p.animate("greet", "bo", "position", lambda k: (0, 1.2 * S(math.pi * min(1.0, max(0.0, (k - 0.34) / 0.2))), 0))
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, (-45 if int(k * 12) % 2 else -22.5) if wave(k) else 0))
p.animate("greet", "arm_r", "position", lambda k: (0.3, 0.2, 0) if wave(k) else (0, 0, 0))
blink("greet", lambda k: False, lambda k: wave(k))
talk("greet", wave)
play("greet", 3)
p.animate("greet", "float_hi", "scale", pop(0.34, 0.95))
p.animate("greet", "float_tim", "scale", pop(0.5, 0.95))

# ngu: man hinh toi, trang khuyet, be Giot Ngoc cung ngu
p.animate("sleep", "float_dem", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
for n in ("l", "r"):
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: HIDE)
p.animate("sleep", "mieng", "scale", lambda k: HIDE)
p.animate("sleep", "than", "scale", lambda k: (1, 1 + 0.02 * S(TAU * k), 1))
p.animate("sleep", "root", "position", lambda k: (0, 0, 0))
p.animate("sleep", "arm_l", "rotation", lambda k: (0, 0, -22.5))
p.animate("sleep", "arm_r", "rotation", lambda k: (0, 0, 22.5 if False else 0))
p.animate("sleep", "spin_sao", "rotation", lambda k: (0, 0, 0))

p.spawn_style, p.despawn_style = "drop", "pop"
p.save()

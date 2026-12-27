"""Au Co (than thoai): Me Au Co chibi - tien nu nui cao, ao dai hong dieu theu sen, ao choang long hac,
vong hoa tren toc, xach lan tre dung boc trung (mot qua nut ra anh vang, be con lo dau), dung tren dinh nui
may phu, doi hac bay quanh, hoa van trong dong duoi chan."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, feather

p = Pet(82, "au_co", "Au Co", "[than thoai] nhan vat",
        "Me Au Co ao dai, ao choang long hac, vong hoa, lan tre boc trung nut anh vang, dinh nui may phu; "
        "vui thi tung canh, tram trung bay vong")

SKIN, SKIN_D = "#ffe2cc", "#f2c2aa"
HAIR, HAIR_L, HAIR_D = "#2a2044", "#6a58a4", "#16102a"
AO, AO_L, AO_D = "#d8305c", "#ff7490", "#981c48"
GOLD, GOLD_L, GOLD_D = "#f4c044", "#fff0a0", "#b47c20"
SILK, SILK_D = "#fbf6ee", "#d6cce0"
CRANE, CRANE_S, CRANE_K = "#f8faff", "#c4d2f0", "#283050"
ROCK, ROCK_L, ROCK_D = "#687894", "#8c9eb8", "#44506e"
MOSS, MOSS_L, MOSS_D = "#54a65c", "#8cd070", "#34784c"
BAM, BAM_L, BAM_D = "#cc9650", "#f0ca7e", "#8a5a2a"
JADE = "#40c8a0"
INK = "#2c1430"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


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


# ---------------- chat lieu ve tay ----------------
def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, H - 1), (W, H - 1)], fill=SKIN_D)


def hair(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=HAIR)
    for x in range(1, W, 3):
        d.line([(x, 0), (x + (x % 2), H)], fill=(HAIR_D, "#3c2e60", HAIR_D)[x % 3])
    d.line([(0, 1), (W, 1)], fill=HAIR_L)
    if H >= 10:  # vet bong toc
        for x in range(W):
            d.point((x, H // 4 + (1 if x % 4 < 2 else 0)), fill=HAIR_L)


def aodai(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=AO)
    for j, y in enumerate(range(2, H, 5)):
        for x in range(2 + (j % 2) * 3, W, 7):
            d.point([(x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)], fill=AO_L)
            d.point((x, y), fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=AO_D)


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
    for x in range(2, W, 3):
        d.line([(x, 0), (x, H)], fill="#e8e0ec")
    d.line([(0, H - 2), (W, H - 2)], fill=GOLD)
    d.line([(0, H - 1), (W, H - 1)], fill=SILK_D)


def shoe(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=AO_D)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, 1), (W, 1)], fill=GOLD)
    d.point([(W // 2, H // 2 + 1), (W // 2 - 1, H // 2 + 1), (W // 2 + 1, H // 2 + 1)], fill=GOLD_L)


def jade(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=JADE)
    d.line([(0, 0), (W, 0)], fill="#c0fce4")
    d.line([(0, H - 1), (W, H - 1)], fill="#208c70")


def plumage(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CRANE_S)
    for j, y in enumerate(range(-2, H + 3, 3)):
        for x in range((j % 2) * 2 - 2, W + 4, 5):
            d.rounded_rectangle([x, y - 2, x + 4, y + 3], 2, fill=CRANE, outline=CRANE_S)
    d.line([(0, H - 1), (W, H - 1)], fill="#9cacd8")


def rock(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ROCK)
    for x in range(0, W, 7):  # thớ da doc
        off = (x * 5) % 4
        d.polygon([(x + off, 0), (x + off + 3, 0), (x + off + 1, H)], fill=ROCK_L)
        d.line([(x + off + 4, 1), (x + off + 2, H)], fill=ROCK_D)
    for y in range(4, H, 5):
        for x in range((y * 3) % 7, W, 13):
            d.line([(x, y), (x + 4, y + 1)], fill=ROCK_D)
    for x in range(W):  # reu ru tu tren xuong
        h = (x * 5 + x // 3) % 3 - (1 if x % 13 < 5 else 0) + (2 if x % 17 == 4 else 0)
        if h >= 0:
            d.line([(x, 0), (x, min(H - 1, h))], fill=MOSS)
    d.line([(0, 0), (W, 0)], fill=MOSS_L)
    d.line([(0, H - 1), (W, H - 1)], fill=ROCK_D)


def moss(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=MOSS)
    for i in range(W * H // 12):
        x, y = (i * 13 + i // 4) % max(1, W), (i * 7 + i // 9) % max(1, H)
        d.point((x, y), fill=(MOSS_L, MOSS_D)[i % 2])
    for i in range(max(1, W * H // 130)):
        x, y = (i * 23 + 3) % max(1, W), (i * 11 + 2) % max(1, H)
        d.polygon([(x - 3, y), (x - 1, y - 2), (x + 3, y - 1), (x + 2, y + 2), (x - 2, y + 2)], fill=ROCK_L)
        d.line([(x - 2, y + 2), (x + 2, y + 2)], fill=ROCK_D)
    for i in range(W * H // 150):
        x, y = 2 + (i * 29) % max(1, W - 4), 2 + (i * 17) % max(1, H - 4)
        d.point([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fill=("#ffb4cc", "#ffffff")[i % 2])
        d.point((x, y), fill="#ffd23c")


def pine(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=MOSS_D)
    for x in range(0, W, 3):
        d.line([(x, 0), (x + 1, H)], fill="#28604c")
        d.point((x + 1, H - 1), fill=MOSS_L)
    d.line([(0, 0), (W, 0)], fill=MOSS_L)


def bark(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#7c5038")
    d.line([(1, 0), (1, H)], fill="#a87050")


def weave(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAM_D)
    for j, y in enumerate(range(0, H, 3)):
        for x in range(-((j % 2) * 3), W, 6):
            d.rectangle([x, y, x + 4, y + 1], fill=BAM)
            d.line([(x + 1, y), (x + 3, y)], fill=BAM_L)


def cane(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAM)
    d.line([(0, 0), (W, 0)], fill=BAM_L)
    long = max(W, H)
    for i in range(2, long, 4):
        if W >= H:
            d.line([(i, 0), (i + 1, H)], fill=BAM_D)
        else:
            d.line([(0, i), (W, i + 1)], fill=BAM_D)


def eggpaint(base, hi, low, dot):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        d.line([(1, 1), (1, max(1, H // 2))], fill=hi)
        d.line([(0, 0), (W, 0)], fill=hi)
        d.line([(0, H - 1), (W, H - 1)], fill=low)
        d.line([(W - 1, 0), (W - 1, H)], fill=low)
        for x, y in ((3, 3), (W - 3, H // 2), (W // 2, H - 3)):
            d.point((x, y), fill=dot)
    return fn


eggfn = eggpaint("#ffe4b4", "#fffdf2", "#cc9458", "#d89858")
eggpink = eggpaint("#ffb0bc", "#fff0f2", "#d0687c", "#e87c90")
eggmint = eggpaint("#e8b478", "#ffe0b4", "#a87040", "#b88050")


def goldegg(d, t, W, H):
    k = 0.5 + 0.5 * S(TAU * t * 2)
    d.rectangle([0, 0, W, H], fill=(255, int(204 + 30 * k), int(96 + 70 * k), 255))
    d.line([(0, 0), (W, 0)], fill="#fffce0")
    d.line([(0, H - 2), (W, H - 2)], fill="#f0a030")
    for x in range(0, W, 3):
        d.point((x, H // 2 + (x // 3) % 2), fill="#fff8d0")


goldegg.animated = True


# ---------------- trong dong duoi dat ----------------
def drum(size, gold_c, soft, veil):
    def art(t):
        ss = 2
        W = size * ss
        img = Image.new("RGBA", (W, W))
        d = ImageDraw.Draw(img)
        c, R = W / 2, W / 2 - 2

        def at(r, a):
            return (c + r * math.cos(a), c + r * S(a))

        d.ellipse([c - R, c - R, c + R, c + R], fill=veil, outline=gold_c, width=ss * 2)
        for r, col in ((0.9, soft), (0.62, gold_c), (0.56, soft), (0.3, gold_c)):
            d.ellipse([c - R * r, c - R * r, c + R * r, c + R * r], outline=col, width=ss)
        for i in range(48):
            a = TAU * i / 48
            d.line([at(R * 0.91, a), at(R * 0.96, a + 0.05)], fill=gold_c, width=ss)
        for i in range(14):  # sao giua mat trong
            a = TAU * i / 14
            d.polygon([at(R * 0.13, a - TAU / 28), at(R * 0.29, a), at(R * 0.13, a + TAU / 28)], fill=gold_c)
        d.ellipse([c - R * 0.13, c - R * 0.13, c + R * 0.13, c + R * 0.13], fill=gold_c)
        for i in range(8):  # chim Lac bay nguoc kim dong ho
            a = -TAU * (i + t) / 8
            d.polygon([at(R * 0.76, a - 0.2), at(R * 0.79, a), at(R * 0.88, a + 0.12), at(R * 0.77, a + 0.09),
                       at(R * 0.66, a + 0.16), at(R * 0.72, a + 0.01)], fill=gold_c)
            d.line([at(R * 0.76, a - 0.2), at(R * 0.73, a - 0.32)], fill=gold_c, width=ss)
        return img.resize((size, size), Image.BOX)
    art.animated = True
    return art


p.plane("root", (0, 0.12, 0), (19, 19), drum(104, (255, 208, 96, 255), (255, 236, 168, 255), (60, 150, 160, 110)), facing="y", glow=True)

# ---------------- dinh nui ----------------
for c, sz in (((0, 0.9, 0.2), (10.2, 1.6, 6.0)), ((0, 0.88, 0.2), (6.6, 1.56, 9.0)),
              ((0.2, 2.4, 0.1), (8.0, 1.5, 4.8)), ((0.2, 2.38, 0.1), (5.4, 1.46, 6.8)),
              ((0, 3.75, 0), (6.6, 1.3, 3.8)), ((0, 3.73, 0), (4.6, 1.26, 5.4))):
    block("root", c, sz, ROCK, rock, up=moss)


def spire(x, z, tiers):
    """Mom nui nhon: chong khoi thu dan len dinh."""
    y = 0.15
    for h, w, dx in tiers:
        block("root", (x + dx, y + h / 2, z), (w, h, w * 0.9), ROCK, rock, up=moss)
        y += h - 0.02


spire(-6.0, 2.2, ((2.8, 2.8, 0), (1.9, 2.0, 0.15)))
spire(6.4, 2.8, ((3.0, 2.6, 0), (2.4, 1.8, -0.1), (2.0, 1.1, 0.1), (1.0, 0.55, 0.15)))
spire(5.6, -2.6, ((1.7, 1.8, 0), (1.1, 1.0, 0.2)))
spire(-5.4, -3.0, ((1.2, 1.9, 0), (0.8, 1.1, -0.2)))
# cay thong tren mom da
PX, PZ = -5.85, 2.2
block("root", (PX, 5.35, PZ), (0.55, 1.4, 0.55), "#7c5038", bark)
for y, w in ((6.1, 3.0), (7.1, 2.2), (8.0, 1.3)):
    block("root", (PX, y, PZ), (w, 0.65, w * 0.75), MOSS_D, pine)
    block("root", (PX, y - 0.02, PZ), (w * 0.7, 0.61, w), MOSS_D, pine)


def flowers(d, t, img):
    sw = S(TAU * t)
    for i, (x, y, col) in enumerate(((6, 9, "#ff8cb0"), (15, 5, "#ffffff"), (23, 10, "#ffb0c8"))):
        x += sw * (1 if i % 2 else -1)
        d.line([(x, y), (13 + i * 2, 17)], fill=rgba("#3c8c4c"))
        for a in range(5):
            u = TAU * a / 5 - TAU / 4
            qx, qy = x + 2.6 * math.cos(u), y + 2.6 * S(u)
            d.ellipse([qx - 2, qy - 2, qx + 2, qy + 2], fill=rgba(col))
        d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=rgba("#ffc820"))
    d.polygon([(8, 17), (3, 13), (13, 16)], fill=rgba(MOSS))
    d.polygon([(18, 17), (27, 14), (15, 16)], fill=rgba(MOSS_L))


p.plane("root", (3.4, 3.9, -3.2), (2.6, 1.7), img_art(29, 18, flowers, True))
p.plane("root", (-2.6, 2.3, -4.55), (2.4, 1.5), img_art(29, 18, flowers, True))


# ---------------- may mu ----------------
def mist_puff(d, x, y, r):
    for grow, col in ((1.4, (156, 180, 228, 255)), (0, (250, 253, 255, 255))):
        for dx, dy, k in ((-1.25, 0.25, 0.65), (-0.45, -0.2, 0.95), (0.55, -0.05, 0.85), (1.3, 0.3, 0.55), (0.1, 0.35, 0.8)):
            rr = r * k + grow
            d.ellipse([x + dx * r - rr, y + dy * r - rr, x + dx * r + rr, y + dy * r + rr], fill=col)


def mistbank(w, h, seed):
    def fn(d, t, img):
        sw = S(TAU * (t + seed))
        mist_puff(d, w * 0.33 + sw * 1.5, h * 0.55, h * 0.3)
        mist_puff(d, w * 0.68 - sw * 1.5, h * 0.66, h * 0.24)
        d.arc([w * 0.2 + sw, h * 0.4, w * 0.45 + sw, h * 0.8], 180, 340, fill=(180, 204, 240, 255))
        d.line([(3 + sw * 2, h - 2), (w * 0.4, h - 2)], fill=(232, 240, 255, 220))
        d.line([(w * 0.55, h - 3), (w - 4 - sw * 2, h - 3)], fill=(232, 240, 255, 220))
    return img_art(w, h, fn, True)


for i, (x, y, z, w, h) in enumerate(((-4.6, 1.5, -5.4, 6.4, 2.8), (6.4, 2.0, -2.6, 5.4, 2.4), (-6.6, 2.6, 3.8, 5.6, 2.4), (3.4, 1.8, 5.6, 7.0, 3.0))):
    f = p.bone(f"float_mu{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (w, h), mistbank(int(w * 7), int(h * 7), i * 0.27), glow=True)
def puff(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#fafdff")
    d.line([(0, H - 1), (W, H - 1)], fill="#a8c0e8")
    d.line([(0, H - 2), (W, H - 2)], fill="#ccdcf6")
    for x in range(2, W - 2, 7):
        d.arc([x, H // 2 - 2, x + 5, H // 2 + 3], 180, 340, fill="#c0d4f4")


for s, n in ((1, "l"), (-1, "r")):
    f = p.bone(f"float_mux{n}", (s * 6.1, 1.3, -0.4), "root")
    # cuon may tron: ba khoi long nhau
    block(f, (s * 6.1, 1.2, -0.4), (1.7, 0.8, 2.4), "#fafdff", puff, glow=True)
    block(f, (s * 6.1, 1.18, -0.4), (1.1, 0.76, 3.4), "#fafdff", puff, glow=True)
    block(f, (s * 6.1, 1.6, -0.7), (1.2, 1.1, 1.4), "#fafdff", puff, glow=True)

# ---------------- chan: quan lua trang + hai theu ----------------
p.bone("bo", (0, 4.4, 0), "root")
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 1.0, 6.8, 0), "bo")
    block(b, (s * 1.0, 4.65, -0.45), (1.3, 0.55, 2.0), AO_D, shoe)
    block(b, (s * 1.0, 4.95, -1.55), (0.7, 0.55, 0.45), GOLD, gold)
    block(b, (s * 1.02, 5.6, 0), (1.85, 1.4, 1.95), SILK, silk)
    block(b, (s * 0.95, 6.6, 0), (1.6, 0.8, 1.7), SILK, silk)

# ---------------- than: ao dai ----------------
p.bone("than", (0, 6.8, 0), "bo")
block("than", (0, 7.3, 0), (3.7, 1.0, 2.35), AO, aodai)
block("than", (0, 8.3, 0), (3.1, 1.2, 2.1), AO, aodai)
block("than", (0, 9.6, 0), (3.6, 1.5, 2.35), AO, aodai)
block("than", (0, 9.55, 0), (3.0, 1.46, 2.7), AO, aodai)
block("than", (0, 10.55, 0), (3.0, 0.5, 2.0), AO, aodai)
block("than", (0, 7.95, 0), (3.3, 0.45, 2.3), GOLD, gold)
block("than", (0, 10.95, 0), (1.55, 0.5, 1.45), AO, gold)


def bodice(d, t, img):
    d.line([(14, 0), (16, 4), (25, 8), (28, 16)], fill=rgba(GOLD_L), width=1)
    d.line([(14, 1), (16, 5), (24, 9), (27, 16)], fill=rgba(GOLD_D), width=1)
    for x, y in ((15, 2), (19, 6), (24, 8), (27, 13)):
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=rgba(JADE), outline=rgba(GOLD_L))
    for dx, dy in ((-4, 1), (4, 1), (0, 0)):
        x, y = 9 + dx * 0.9, 9 + dy
        d.polygon([(9, 14), (x - 2.5, y), (x + dx * 0.3, y - 4), (x + 2.5, y)], fill=rgba("#ffd0dc"), outline=rgba("#ff7c9c"))
    d.arc([3, 9, 15, 17], 20, 160, fill=rgba(MOSS_L), width=2)


p.plane("than", (0, 9.2, -1.37), (3.0, 1.75), img_art(30, 18, bodice))


def flap(back):
    def fn(d, t, img):
        W, H = img.size
        sw = 2 * S(TAU * t + (1.5 if back else 0))
        L = [(5, 0), (W - 6, 0), (W - 4 + sw * 0.5, H * 0.5), (W - 2 + sw, H - 3), (W / 2 + sw, H - 1), (1 + sw, H - 3), (3 + sw * 0.5, H * 0.5)]
        d.polygon(L, fill=rgba(AO), outline=rgba(GOLD))
        d.line([(7, 1), (6 + sw * 0.6, H * 0.55), (4 + sw, H - 5), (W / 2 + sw, H - 3), (W - 5 + sw, H - 5), (W - 7 + sw * 0.6, H * 0.55), (W - 8, 1)], fill=rgba(AO_L))
        cx, cy = W / 2 + sw * 0.7, H - 11
        for dx in (-6, 6, -3, 3, 0):
            d.polygon([(cx, cy + 5), (cx + dx - 2.5, cy), (cx + dx * 1.15, cy - 5 + abs(dx) * 0.3), (cx + dx + 2.5, cy)], fill=rgba("#ffdce4"), outline=rgba("#f8648c"))
        d.ellipse([cx - 2, cy + 2, cx + 2, cy + 5], fill=rgba(GOLD_L))
        d.arc([cx - 10, cy + 1, cx + 10, cy + 8], 20, 160, fill=rgba(MOSS_L), width=2)
        for x, y in ((W / 2 - 5, 8), (W / 2 + 5, 13), (W / 2 - 1, 18)):
            d.point([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fill=rgba("#ffc0cc"))
            d.point((x, y), fill=rgba(GOLD_L))
    return fn


p.plane("than", (0, 6.35, -1.48), (3.5, 3.6), img_art(34, 35, flap(False), True))
p.plane("than", (0, 6.35, 1.48), (3.5, 3.6), img_art(34, 35, flap(True), True))

# ---------------- ao choang long hac ----------------
p.bone("ao", (0, 10.4, 1.5), "than")


def cape(d, t, img):
    W, H = img.size
    sw = S(TAU * t)
    line = rgba("#7484b8")
    for side in (-1, 1):
        for i in range(5, -1, -1):  # long bay dai, dau den
            u = i / 5
            root = (W / 2 + side * (4 + 19 * u), 6 + 7 * u)
            ang = 270 + side * (2 + 44 * u + 3 * sw * u)
            feather(d, root, ang, 42 - 6 * u, 5.0, rgba(CRANE), rgba(CRANE_K), line)
        for i in range(5, -1, -1):  # long giua
            u = i / 5
            root = (W / 2 + side * (3 + 19 * u), 4 + 7 * u)
            ang = 270 + side * (2 + 46 * u + 2 * sw * u)
            feather(d, root, ang, 28 - 5 * u, 4.6, rgba(CRANE), rgba("#94a8dc"), line)
        for i in range(4, -1, -1):  # long vai
            u = i / 4
            root = (W / 2 + side * (2 + 19 * u), 2 + 7 * u)
            ang = 270 + side * (4 + 50 * u)
            feather(d, root, ang, 16 - 3 * u, 4.2, rgba("#ffffff"), rgba("#ffd8e8"), line)
    d.polygon([(W / 2 - 22, 9), (W / 2 - 10, 0), (W / 2 + 10, 0), (W / 2 + 22, 9), (W / 2, 14)], fill=rgba(CRANE), outline=line)
    d.line([(W / 2 - 20, 9), (W / 2, 13), (W / 2 + 20, 9)], fill=rgba(GOLD), width=2)
    d.ellipse([W / 2 - 3, 9, W / 2 + 3, 15], fill=rgba(JADE), outline=rgba(GOLD_L))


p.plane("ao", (0, 8.2, 1.9), (14.6, 7.8), img_art(98, 52, cape, True))


def cape_side(flip):
    def fn(d, t, img):
        sw = S(TAU * t)
        for i, (x, ang, ln) in enumerate(((8, 262, 34), (13, 282, 30), (11, 272, 22), (7, 255, 18))):
            feather(d, (x, 2 + i), ang + sw * 3, ln, 4.4, rgba(CRANE), rgba((CRANE_K, CRANE_K, "#8c9cd0", CRANE_S)[i]), rgba("#8494c4"))
        d.ellipse([3, 0, 17, 9], fill=rgba(CRANE), outline=rgba("#8494c4"))
        d.line([(4, 7), (16, 7)], fill=rgba(GOLD), width=2)
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s in (1, -1):
    p.plane("ao", (s * 2.45, 8.0, 1.1), (3.2, 6.0), img_art(20, 40, cape_side(False), True), facing="x")
    # vai long xep tang
    block("than", (s * 1.95, 10.75, 0.15), (1.6, 0.65, 2.7), CRANE, plumage)
    block("than", (s * 2.4, 10.35, 0.35), (1.2, 0.6, 2.4), CRANE, plumage)
    block("than", (s * 2.2, 11.2, 0.35), (1.0, 0.45, 1.8), CRANE, plumage)
block("than", (0, 10.55, 1.3), (4.4, 0.9, 0.8), CRANE, plumage)


def necklace(d, t, img):
    d.arc([2, -12, 27, 7], 20, 160, fill=rgba(GOLD), width=2)
    k = 1 if (t * 2) % 1 < 0.5 else 0
    d.ellipse([11, 4 - k, 18, 11 - k], fill=rgba(JADE), outline=rgba(GOLD_L))
    d.point((13, 6 - k), fill=(255, 255, 255, 255))


p.plane("than", (0, 10.25, -1.45), (2.7, 1.2), img_art(30, 13, necklace, True), glow=True)

# ---------------- tay ----------------
# tay trai (+x) xach lan, tay phai (-x) buong / vay chao
b = p.bone("arm_l", (2.0, 10.1, 0), "than")
block(b, (2.3, 9.5, 0), (1.15, 1.7, 1.3), AO, aodai)
block(b, (2.9, 8.95, -0.35), (1.2, 1.05, 1.5), AO, aodai)
block(b, (3.35, 8.85, -0.9), (1.3, 0.95, 1.1), GOLD, gold)
block(b, (3.95, 8.8, -1.25), (1.0, 0.95, 1.05), SKIN, skin)
b = p.bone("arm_r", (-2.0, 10.1, 0), "than")
block(b, (-2.4, 9.35, 0), (1.15, 1.8, 1.3), AO, aodai)
block(b, (-2.75, 7.95, -0.1), (1.25, 1.5, 1.45), AO, aodai)
block(b, (-2.75, 7.15, -0.1), (1.42, 0.35, 1.62), GOLD, gold)
block(b, (-2.8, 6.4, -0.15), (1.2, 1.05, 1.15), SKIN, skin)


def sleeve(d, t, img):
    sw = 1.5 * S(TAU * t)
    d.polygon([(8, 0), (15, 2), (11 + sw, 14), (5 + sw, 22), (1 + sw, 17), (4, 8)], fill=rgba(AO_L), outline=rgba(GOLD))
    d.line([(9, 3), (5 + sw, 17)], fill=rgba("#ffc0cc"))
    d.point([(9, 9), (7, 13)], fill=rgba(GOLD_L))


p.plane("arm_r", (-3.3, 7.9, 0.75), (1.5, 2.4), img_art(16, 24, sleeve, True))

# ---------------- lan tre + boc trung ----------------
p.bone("lan", (4.55, 8.7, -1.3), "arm_l")
LX, LZ = 4.7, -1.3
block("lan", (LX, 5.35, LZ), (3.9, 1.6, 2.6), BAM, weave)
block("lan", (LX, 5.33, LZ), (3.1, 1.56, 3.3), BAM, weave)
block("lan", (LX, 4.4, LZ), (2.9, 0.4, 2.2), BAM_D, cane)
for dz in (-1.65, 1.65):
    block("lan", (LX, 6.3, LZ + dz), (3.3, 0.45, 0.45), BAM, cane)
for dx in (-1.95, 1.95):
    block("lan", (LX + dx, 6.32, LZ), (0.45, 0.47, 2.8), BAM, cane)
    block("lan", (LX + dx, 7.55, LZ), (0.36, 2.2, 0.4), BAM, cane)
    block("lan", (LX + dx, 6.3, LZ), (0.6, 0.6, 0.6), AO, aodai)
block("lan", (LX, 8.75, LZ), (4.3, 0.36, 0.45), BAM, cane)


def oval(base, hi, low, line="#70401c"):
    def art(t):
        img = Image.new("RGBA", (15, 19))
        d = ImageDraw.Draw(img)

        def shape(g, dx, dy, col):
            pts = []
            for i in range(28):
                a = TAU * i / 28
                taper = 1 - 0.13 * max(0, -S(a))  # dinh thon hon day
                pts.append((7 + dx + (6.6 - g) * math.cos(a) * taper, 9.3 + dy + (8.7 - g) * S(a)))
            d.polygon(pts, fill=rgba(col))

        shape(-0.2, 0, 0, line)
        shape(1.1, 0, 0, low)
        shape(2.0, -0.6, -0.8, base)
        d.ellipse([4, 4, 6, 8], fill=rgba(hi))
        d.point([(9, 12), (6, 14), (10, 7)], fill=rgba(low))
        return img
    return art


OVAL = {eggfn: oval("#ffeccc", "#ffffff", "#e8c088"), eggpink: oval("#ffbcc8", "#fff4f6", "#e8788c", "#8c3048"),
        eggmint: oval("#eebc80", "#fff0d8", "#c88850")}


def egg(bone, x, y, z, s=1.0, fn=eggfn):
    block(bone, (x, y - 0.1 * s, z), (0.8 * s, 1.1 * s, 0.8 * s), "#ffecc8", fn)
    p.plane(bone, (x, y, z), (1.35 * s, 1.75 * s), OVAL[fn])
    p.plane(bone, (x, y, z), (1.2 * s, 1.75 * s), OVAL[fn], facing="x")


egg("lan", LX + 0.7, 7.15, LZ + 0.75, 1.1, eggpink)
egg("lan", LX - 0.75, 7.15, LZ + 0.85, 1.1, eggfn)
egg("lan", LX + 1.2, 6.85, LZ - 0.75, 1.05, eggmint)
egg("lan", LX - 1.35, 6.8, LZ - 0.55, 1.0, eggpink)
# qua trung than: nua duoi co dinh, nap vo bat len khi be no
EX, EY, EZ = LX - 0.1, 6.85, LZ - 1.0
def shell(top):
    """Vo trung vang: nua tren / nua duoi theo duong rang cua."""
    def art(t):
        img = Image.new("RGBA", (19, 24))
        d = ImageDraw.Draw(img)
        k = 0.5 + 0.5 * S(TAU * t * 2)
        for g, col in ((0, "#8c4c10"), (1.2, "#f0a830"), (2.4, "#ffd45c")):
            d.ellipse([g, g, 18 - g, 23 - g], fill=rgba(col))
        d.ellipse([4, 4, 12, 17], fill=(255, int(226 + 24 * k), int(130 + 80 * k), 255))
        d.ellipse([5, 5, 7, 9], fill=(255, 255, 255, 255))
        cut_line = [(0, 11), (3, 9), (6, 12), (9, 9), (12, 12), (15, 9), (18, 11)]
        mask = Image.new("L", img.size, 0)
        ImageDraw.Draw(mask).polygon(cut_line + ([(18, 0), (0, 0)] if top else [(18, 23), (0, 23)]), fill=255)
        img.putalpha(Image.composite(img.getchannel("A"), mask, mask))
        ImageDraw.Draw(img).line(cut_line, fill=rgba("#c87c20"))
        return img
    art.animated = True
    return art


SHELL_TOP, SHELL_LOW = shell(True), shell(False)
block("lan", (EX, EY - 0.3, EZ), (0.9, 0.8, 0.8), "#ffd870", goldegg, glow=True)
p.plane("lan", (EX, EY + 0.1, EZ - 0.45), (1.75, 2.2), SHELL_LOW, glow=True)
p.plane("lan", (EX, EY + 0.1, EZ), (1.5, 2.2), SHELL_LOW, facing="x", glow=True)
p.bone("nap", (EX, EY + 0.3, EZ), "lan")
p.plane("nap", (EX, EY + 0.1, EZ - 0.46), (1.75, 2.2), SHELL_TOP, glow=True)
p.plane("nap", (EX, EY + 0.1, EZ), (1.5, 2.2), SHELL_TOP, facing="x", glow=True)


def cloth(d, t, img):
    d.polygon([(0, 0), (33, 0), (31, 5), (27, 3), (23, 9), (17, 14), (11, 9), (7, 3), (3, 5)], fill=rgba("#fff4e4"), outline=rgba("#d8a878"))
    d.line([(2, 2), (31, 2)], fill=rgba(AO))
    d.polygon([(17, 5), (20, 8), (17, 11), (14, 8)], fill=rgba(AO), outline=rgba(GOLD))


p.plane("lan", (LX, 5.55, LZ - 1.72), (3.3, 1.45), img_art(34, 15, cloth))


def crack(d, t, img):
    pts = [(1, 9), (4, 6), (7, 10), (9, 5), (12, 9), (15, 6)]
    d.line(pts, fill=rgba("#fffbe0"), width=3)
    d.line(pts, fill=rgba("#a85c14"), width=1)
    d.line([(9, 5), (8, 1)], fill=rgba("#a85c14"))
    d.line([(7, 10), (8, 13)], fill=rgba("#a85c14"))


p.bone("nut", (EX, EY, EZ - 0.55), "lan")
p.plane("nut", (EX, EY + 0.1, EZ - 0.52), (1.5, 1.3), img_art(16, 14, crack), glow=True)


def burst(d, t, img):
    c = 23.5
    k = abs(S(TAU * t * 2))
    for i in range(10):
        a = TAU * (i + t * 2) / 10
        r0, r1 = 11, 17 + (6 if i % 2 else 2) * (0.6 + 0.4 * k)
        d.polygon([(c + r0 * math.cos(a - 0.14), c + r0 * S(a - 0.14)), (c + r1 * math.cos(a), c + r1 * S(a)),
                   (c + r0 * math.cos(a + 0.14), c + r0 * S(a + 0.14))], fill=(255, 250, 190, 255), outline=(240, 140, 20, 255))
    for i in range(5):
        a = TAU * (i / 5 - t)
        x, y = c + 19 * math.cos(a), c + 19 * S(a)
        d.point([(x, y), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fill=(255, 255, 255, 255))


p.bone("float_hao", (EX, EY + 0.2, EZ), "root")
p.plane("float_hao", (EX, EY + 0.3, EZ - 1.05), (5.4, 5.4), img_art(48, 48, burst, True), glow=True)

# be con trong trung
p.bone("be", (EX, EY + 0.4, EZ), "lan")
block("be", (EX, EY + 1.25, EZ - 0.05), (1.35, 1.2, 1.15), SKIN, skin)
block("be", (EX, EY + 1.95, EZ), (1.2, 0.35, 1.05), HAIR, hair)
block("be", (EX + 0.1, EY + 2.3, EZ), (0.35, 0.4, 0.35), HAIR, hair)


def babyface(d, t, img):
    for x in (2, 8):
        d.rectangle([x, 3, x + 1, 5], fill=rgba(INK))
        d.point((x, 3), fill=(255, 255, 255, 255))
    for x in (0, 10):
        d.line([(x, 7), (x + 1, 7)], fill=rgba("#ff8898"))
    d.chord([4, 4, 7, 8], 0, 180, fill=rgba("#a03858"))


p.plane("be", (EX, EY + 1.2, EZ - 0.65), (1.3, 1.1), img_art(12, 10, babyface))

# ---------------- dau ----------------
p.bone("head", (0, 11.1, 0), "than")
block("head", (0, 13.5, 0), (5.6, 4.7, 4.8), SKIN, skin)
block("head", (0, 15.85, 0.15), (6.1, 1.2, 5.3), HAIR, hair)
block("head", (0, 16.6, 0.3), (5.0, 0.55, 4.3), HAIR, hair)
block("head", (0, 13.6, 2.5), (6.1, 5.0, 1.0), HAIR, hair)
block("head", (0, 13.8, 2.8), (5.0, 4.2, 0.9), HAIR, hair)
for s in (1, -1):
    block("head", (s * 2.98, 13.7, 0.55), (0.6, 4.3, 4.2), HAIR, hair)
# bui toc cao
block("head", (0, 17.45, 0.9), (2.8, 1.5, 2.4), HAIR, hair)
block("head", (0, 17.45, 0.9), (2.2, 1.45, 3.0), HAIR, hair)
block("head", (0, 18.45, 0.9), (1.8, 0.8, 1.8), HAIR, hair)
block("head", (0, 17.05, 0.9), (3.1, 0.45, 3.1), GOLD, gold)
# suoi toc dai sau lung
for y, z, w, h in ((11.0, 2.65, 3.6, 1.8), (9.5, 2.75, 2.8, 1.6), (8.15, 2.85, 2.0, 1.4)):
    block("head", (0, y, z), (w, h, 0.85), HAIR, hair)
block("head", (0, 9.0, 2.8), (3.0, 0.45, 1.15), AO, gold)


def hairtail(d, t, img):
    W, H = img.size
    sw = 2 * S(TAU * t)
    for i, (dx, ln) in enumerate(((-6, H - 5), (0, H - 1), (6, H - 7))):
        x = W / 2 + dx * 0.5
        d.polygon([(x - 4, 0), (x + 4, 0), (x + dx * 0.8 + sw + 2, ln * 0.6), (x + dx + sw * 1.4, ln), (x + dx * 0.4 + sw - 3, ln * 0.55)], fill=rgba(HAIR), outline=rgba(HAIR_D))
        d.line([(x, 1), (x + dx * 0.5 + sw * 0.7, ln * 0.55), (x + dx + sw * 1.3, ln - 3)], fill=rgba(HAIR_L))


p.plane("head", (0, 6.6, 2.95), (3.0, 2.8), img_art(24, 23, hairtail, True))

FZ = -2.4


def bangs(d, t, img):
    sw = S(TAU * t)
    d.polygon([(0, 0), (45, 0), (45, 15), (41, 9), (37, 11), (32, 5), (24, 3), (22, 1), (20, 3), (13, 5), (8, 11), (4, 9), (0, 15)], fill=rgba(HAIR), outline=rgba(HAIR_D))
    for a, b in (((20, 1), (8, 7)), ((25, 1), (37, 7)), ((4, 2), (3, 8)), ((41, 2), (42, 8))):
        d.line([a, (b[0] + sw, b[1])], fill=rgba(HAIR_L))


p.plane("head", (0, 14.85, FZ - 0.14), (5.9, 2.2), img_art(46, 17, bangs, True))


def sidelock(flip):
    def fn(d, t, img):
        sw = 1.5 * S(TAU * t)
        d.polygon([(2, 0), (10, 0), (9 + sw * 0.4, 18), (8 + sw, 30), (4 + sw, 39), (5 + sw * 0.6, 26), (2, 14)], fill=rgba(HAIR), outline=rgba(HAIR_D))
        d.line([(5, 2), (5 + sw * 0.5, 20), (6 + sw, 31)], fill=rgba(HAIR_L))
        d.rectangle([2, 20, 9, 22], fill=rgba(AO), outline=rgba(GOLD_D))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s in (1, -1):
    p.plane("head", (s * 3.0, 12.2, FZ - 0.05), (1.3, 4.8), img_art(12, 40, sidelock(s > 0), True))


def earring(d, t, img):
    sw = round(S(TAU * t * 2))
    d.line([(4, 0), (4 + sw, 6)], fill=rgba(GOLD))
    d.ellipse([2 + sw, 5, 7 + sw, 10], fill=rgba(JADE), outline=rgba(GOLD_L))
    d.line([(4 + sw, 11), (4 + sw, 14)], fill=rgba(GOLD_L))


for s in (1, -1):
    p.plane("head", (s * 3.45, 11.7, -1.6), (0.9, 1.6), img_art(9, 16, earring, True), glow=True)


# ---------------- vong hoa ----------------
def bloom(col, deep, core="#ffd23c", leaf=True):
    def art(t):
        ss = 3
        W = 19
        img = Image.new("RGBA", (W * ss, W * ss))
        d = ImageDraw.Draw(img)
        c = W * ss / 2
        if leaf:
            for a in (25, 155, 270):
                u = math.radians(a)
                feather(d, (c, c), a, c - 2, 3.4 * ss, rgba(MOSS_L), rgba(MOSS), rgba(MOSS_D))
        for grow, fc in ((ss, deep), (0, col)):
            for i in range(5):
                u = TAU * i / 5 - TAU / 4
                x, y = c + 4.4 * ss * math.cos(u), c + 4.4 * ss * S(u)
                r = 3.4 * ss + grow
                d.ellipse([x - r, y - r, x + r, y + r], fill=rgba(fc))
        for i in range(5):
            u = TAU * i / 5 - TAU / 4
            d.line([(c, c), (c + 4.6 * ss * math.cos(u), c + 4.6 * ss * S(u))], fill=rgba(deep), width=ss)
        d.ellipse([c - 2.6 * ss, c - 2.6 * ss, c + 2.6 * ss, c + 2.6 * ss], fill=rgba(core), outline=rgba("#c87814"), width=ss)
        d.rectangle([c - ss, c - ss, c, c], fill=(255, 255, 255, 255))
        return img.resize((W, W), Image.BOX).point(lambda v: v)
    return art


PINKF = bloom("#ff8cb4", "#d83c74")
WHITEF = bloom("#fff8fc", "#e89cc0")
YELF = bloom("#ffe05c", "#e09414", "#ff7c3c")
REDF = bloom("#ff5468", "#b81c40")
# day la + nu quanh dau
block("head", (0, 16.45, -2.45), (6.3, 0.55, 0.55), MOSS, pine)
block("head", (0, 16.45, 2.95), (6.3, 0.55, 0.55), MOSS, pine)
for s in (1, -1):
    block("head", (s * 3.2, 16.45, 0.25), (0.55, 0.55, 5.4), MOSS, pine)
for x, y, sz, fl in ((0, 17.0, 2.5, REDF), (-1.85, 16.8, 2.0, WHITEF), (1.85, 16.8, 2.0, YELF),
                     (-3.05, 16.45, 1.6, PINKF), (3.05, 16.45, 1.6, PINKF)):
    p.plane("head", (x, y, -2.85 - (0.04 if x == 0 else 0) - abs(x) * 0.012), (sz, sz), fl, glow=True)
for x, y, sz, fl in ((0, 16.3, 2.6, PINKF), (-2.0, 16.55, 2.0, YELF), (2.0, 16.55, 2.0, WHITEF)):
    p.plane("head", (x, y, 3.32 + (0.03 if x == 0 else 0)), (sz, sz), fl)
for s in (1, -1):
    for z, sz, fl in ((-1.3, 1.9, WHITEF if s > 0 else YELF), (0.6, 1.6, PINKF), (2.3, 1.8, YELF if s > 0 else WHITEF)):
        p.plane("head", (s * 3.52, 16.55, z), (sz, sz), fl, facing="x")
# cum hoa cai sau bui toc
p.plane("head", (0, 17.7, 2.45), (2.2, 2.2), REDF, glow=True)


def comb(d, t, img):
    """No lua, tram ngoc va day tua ru sau gay."""
    k = S(TAU * t)
    for s_ in (-1, 1):
        d.polygon([(22, 9), (22 + s_ * 8, 14), (22 + s_ * (14 + k), 31), (22 + s_ * 9, 28), (22 + s_ * (6 + k), 33), (22 + s_ * 2, 13)], fill=rgba(AO), outline=rgba(GOLD))
        d.polygon([(22, 9), (22 + s_ * 20, 1), (22 + s_ * 19, 15)], fill=rgba(AO_L), outline=rgba(GOLD))
        d.line([(22 + s_ * 3, 9), (22 + s_ * 15, 7)], fill=rgba("#ffc0cc"))
    for i, x in enumerate((15, 22, 29)):
        sw = k * (1 if i % 2 else -1)
        ln = 27 if i == 1 else 22
        d.line([(22, 10), (x, 15), (x + sw, ln)], fill=rgba(GOLD))
        d.ellipse([x + sw - 2, ln - 2, x + sw + 2, ln + 2], fill=rgba(JADE if i == 1 else "#ff8cb4"), outline=rgba(GOLD_L))
    for a in range(0, 360, 45):
        u = math.radians(a)
        x, y = 22 + 6 * math.cos(u), 9 + 6 * S(u)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.ellipse([18, 5, 26, 13], fill=rgba(JADE), outline=rgba(GOLD_L), width=2)
    d.point((20, 7), fill=(255, 255, 255, 255))


p.plane("head", (0, 13.3, 3.33), (5.4, 4.2), img_art(45, 35, comb, True), glow=True)
for s in (1, -1):
    p.plane("head", (s * 2.2, 14.9, 3.34), (1.5, 1.5), WHITEF if s > 0 else PINKF)

def sidepin(flip):
    """Tram long hac ben toc: hoa, hai long trang dau den, chuoi ngoc."""
    def fn(d, t, img):
        sw = S(TAU * t)
        for ang, ln in ((292 + 3 * sw, 25), (250 + 3 * sw, 21)):
            feather(d, (14, 9), ang, ln, 3.6, rgba(CRANE), rgba(CRANE_K), rgba("#7484b8"))
        d.line([(14, 9), (13 + sw, 28)], fill=rgba(GOLD))
        for y, col in ((17, JADE), (23, "#ff8cb4"), (29, JADE)):
            x = 14 + sw * (y - 9) / 20 - 1
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=rgba(col), outline=rgba(GOLD_L))
        for i in range(5):
            u = TAU * i / 5 - TAU / 4
            x, y = 14 + 5 * math.cos(u), 9 + 5 * S(u)
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=rgba("#ff8cb4"), outline=rgba("#d83c74"))
        d.ellipse([11, 6, 17, 12], fill=rgba(GOLD), outline=rgba(GOLD_D))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s in (1, -1):
    p.plane("head", (s * 3.33, 13.4, 1.2), (3.2, 3.8), img_art(29, 34, sidepin(s < 0), True), facing="x", glow=True)

# ---------------- mat ----------------
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.3, 12.95, FZ - 0.03), "head")
    p.plane(f"eye_{n}", (s * 1.3, 12.95, FZ - 0.06), (1.5, 1.75), eye("#8c3420", "#ffb050", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.3, 12.95, FZ - 0.08), "head")
    p.plane(f"lid_{n}", (s * 1.3, 12.95, FZ - 0.1), (1.6, 1.85), lid(INK))
    p.plane("head", (s * 1.35, 14.12, FZ - 0.05), (1.3, 0.4), img_art(10, 3, lambda d, t, img, s=s: d.line(
        [(0, 1), (4, 0), (9, 1)] if s > 0 else [(0, 1), (5, 0), (9, 1)], fill=rgba("#4c2c48"))))


def blush(d, t, img):
    d.ellipse([0, 0, 7, 4], fill=(255, 128, 140, 215))
    d.point((2, 1), fill=(255, 212, 216, 255))


for s in (1, -1):
    p.plane("head", (s * 2.1, 11.95, FZ - 0.05), (0.95, 0.65), img_art(8, 5, blush))


def mark(d, t, img):
    for x, y in ((3, 1), (1, 3), (5, 3), (2, 5), (4, 5)):
        d.rectangle([x - 1, y - 1, x, y], fill=rgba("#f03c64"))
    d.point((3, 3), fill=rgba(GOLD_L))


p.plane("head", (0, 14.3, FZ - 0.2), (0.7, 0.7), img_art(7, 7, mark), glow=True)
p.bone("mieng", (0, 11.7, FZ - 0.05), "head")
p.plane("mieng", (0, 11.7, FZ - 0.07), (1.0, 0.5), img_art(8, 4, lambda d, t, img: d.line([(1, 1), (3, 2), (5, 2), (6, 1)], fill=rgba("#c0405c"))))
p.bone("float_mieng", (0, 11.65, FZ - 0.06), "head")
p.plane("float_mieng", (0, 11.55, FZ - 0.11), (1.05, 0.8), img_art(10, 7, lambda d, t, img: (
    d.chord([0, -4, 9, 6], 0, 180, fill=rgba("#902c48"), outline=rgba("#c0405c")), d.ellipse([3, 3, 6, 5], fill=rgba("#ff8894")))))


# ---------------- canh hac xoe ----------------
def openwing(flip):
    def fn(d, t, img):
        root = (4, 33)
        for i, (ang, ln) in enumerate(((68, 34), (53, 46), (39, 52), (25, 51), (11, 46), (-3, 38), (-18, 29))):
            feather(d, root, ang, ln, 5.0, rgba(CRANE), rgba(CRANE_K if i < 5 else "#8c9cd0"), rgba("#7c8cc0"))
        for ang, ln in ((60, 24), (45, 28), (30, 29), (15, 27), (0, 23), (-15, 18)):
            feather(d, root, ang, ln, 4.4, rgba(CRANE), rgba(CRANE_S), rgba("#94a4d4"))
        for ang, ln in ((48, 15), (28, 17), (8, 15)):
            feather(d, root, ang, ln, 3.6, rgba("#ffffff"), rgba("#ffe0ec"), rgba("#c4a4cc"))
        d.ellipse([root[0] - 3, root[1] - 4, root[0] + 5, root[1] + 4], fill=rgba(GOLD), outline=rgba(GOLD_D))
        d.ellipse([root[0] - 1, root[1] - 2, root[0] + 3, root[1] + 2], fill=rgba(JADE))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


# world +x = ben trai anh nhin tu truoc
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"float_canh_{n}", (s * 1.8, 9.8, 2.1), "than")
    p.plane(b, (s * 6.4, 12.0, 2.1), (10.4, 9.6), img_art(58, 54, openwing(s > 0)), glow=True)


# ---------------- doi hac bay quanh ----------------
def crane(flip, phase):
    def fn(d, t, img):
        w = S(TAU * (t * 2 + phase))  # nhip vo canh
        line = rgba("#5c6c9c")
        # canh xa
        d.polygon([(20, 17), (15, 17 - 13 * w), (10, 18 - 15 * w), (27, 18)], fill=rgba(CRANE_S), outline=line)
        # chan duoi sau
        d.line([(16, 21), (2, 24)], fill=rgba("#c85464"))
        d.line([(17, 22), (4, 27)], fill=rgba("#c85464"))
        # duoi den
        d.polygon([(17, 17), (7, 18), (9, 22), (18, 22)], fill=rgba(CRANE_K))
        d.ellipse([14, 15, 30, 23], fill=rgba(CRANE), outline=line)
        # co + dau
        d.line([(28, 18), (33, 15), (37, 11)], fill=line, width=5)
        d.line([(28, 18), (33, 15), (37, 11)], fill=rgba(CRANE), width=3)
        d.line([(31, 18), (37, 13)], fill=rgba(CRANE_K))
        d.ellipse([35, 8, 41, 14], fill=rgba(CRANE), outline=line)
        d.rectangle([37, 8, 39, 9], fill=rgba("#f0344c"))
        d.point((39, 11), fill=rgba("#101828"))
        d.line([(41, 12), (47, 14)], fill=rgba("#e8a830"), width=2)
        # canh gan
        tip = 19 - 16 * w
        d.polygon([(27, 18), (21, 19 - 9 * w), (15, tip), (10, tip + 3), (14, 19 - 6 * w), (17, 20)], fill=rgba(CRANE), outline=line)
        d.polygon([(15, tip), (10, tip + 3), (14, 19 - 9 * w)], fill=rgba(CRANE_K))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for i in range(2):
    b = p.bone(f"float_hac{i}", (0, 12.0, 0), "root")
    p.plane(b, (0, 12.0, 0), (5.6, 4.0) if i == 0 else (4.6, 3.3), img_art(49, 35, crane(i == 1, i * 0.4), True), glow=True)


# ---------------- hieu ung ----------------
def petals(d, t, img):
    W, H = img.size
    for i in range(18):
        u = (t + i * 0.618) % 1
        x = 5 + (i * 37) % (W - 10) + 4 * S(TAU * (u + i * 0.13))
        y = 3 + u * (H - 8)
        if abs(x - W / 2) < 20 and H * 0.2 < y < H * 0.62:
            continue  # chua mat
        a = TAU * (u * 2 + i * 0.3)
        col = ("#ff94b8", "#ffd0e0", "#ffe05c")[i % 3]
        dx, dy = 2.6 * math.cos(a), 2.6 * S(a)
        d.polygon([(x + dx, y + dy), (x - dy * 0.6, y + dx * 0.6), (x - dx, y - dy), (x + dy * 0.6, y - dx * 0.6)], fill=rgba(col), outline=rgba("#d8548c"))


p.bone("float_canhhoa", (0, 11.0, -4.6), "root")
p.plane("float_canhhoa", (0, 11.5, -4.6), (17, 20), img_art(90, 106, petals, True), glow=True)

def halo(t):
    """Vanh trong dong rong ruot: chi vien, tia va chim Lac."""
    W = 192
    img = Image.new("RGBA", (W, W))
    d = ImageDraw.Draw(img)
    c, R = W / 2, W / 2 - 2
    gc, soft = (255, 196, 64, 255), (255, 236, 160, 255)

    def at(r, a):
        return (c + r * math.cos(a), c + r * S(a))

    for r, col, wd in ((0.99, gc, 4), (0.91, soft, 2), (0.66, gc, 3), (0.61, soft, 2)):
        d.ellipse([c - R * r, c - R * r, c + R * r, c + R * r], outline=col, width=wd)
    for i in range(36):
        a = TAU * (i + t) / 36
        d.line([at(R * 0.92, a), at(R * 0.98, a + 0.07)], fill=gc, width=3)
    for i in range(8):
        a = -TAU * (i + t) / 8
        d.polygon([at(R * 0.78, a - 0.2), at(R * 0.81, a), at(R * 0.9, a + 0.12), at(R * 0.79, a + 0.09),
                   at(R * 0.68, a + 0.16), at(R * 0.74, a + 0.01)], fill=gc)
        d.line([at(R * 0.78, a - 0.2), at(R * 0.75, a - 0.32)], fill=gc, width=3)
        d.polygon([at(R * 0.6, a + 0.28), at(R * 0.5, a + 0.39), at(R * 0.6, a + 0.5)], fill=soft)
    return img.resize((96, 96), Image.BOX)


halo.animated = True
p.bone("float_dong", (0, 13.0, 4.4), "root")
p.plane("float_dong", (0, 13.0, 4.4), (17, 17), halo, glow=True)

def aura(col):
    def art(t):
        img = Image.new("RGBA", (21, 25))
        d = ImageDraw.Draw(img)
        d.ellipse([0, 0, 20, 24], fill=rgba("#fff0a0", 110))
        egg_img = col(t)
        img.alpha_composite(egg_img, (3, 3))
        return img
    return art


for i in range(6):  # tram trung bay vong
    b = p.bone(f"float_trung{i}", (0, 10.0, 0), "root")
    kind = (eggfn, eggpink, eggmint)[i % 3]
    block(b, (0, 9.95, 0), (0.8, 1.2, 0.8), "#ffecc8", kind, glow=True)
    p.plane(b, (0, 10.0, 0), (2.1, 2.5), aura(OVAL[kind]), glow=True)
    p.plane(b, (0, 10.0, 0), (1.3, 1.9), OVAL[kind], facing="x", glow=True)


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
        for off, col in ((1, (60, 40, 110, 255)), (0, (240, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (-6.0, 16.5, -3), "root")
p.plane("float_tim", (-6.0, 16.5, -3), (4.2, 3.7), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-5.4, 17.5, -3), "root")
p.plane("float_zz", (-5.4, 17.5, -3), (4.6, 4.6), img_art(18, 18, zzz, True), glow=True)


def moon(d, t, img):
    k = 1 + 0.6 * S(TAU * t)
    d.ellipse([4 - k, 4 - k, 27 + k, 27 + k], fill=(255, 240, 160, 60))
    d.ellipse([6, 6, 25, 25], fill=rgba("#ffe880"), outline=rgba("#e0a830"))
    d.ellipse([12, 2, 31, 21], fill=(0, 0, 0, 0))
    d.point([(25, 22), (24, 22), (26, 22), (25, 21), (25, 23)], fill=(255, 255, 255, 255))


p.bone("float_trang", (6.4, 19.0, 1.0), "root")
p.plane("float_trang", (6.4, 19.0, 1.0), (4.2, 4.2), img_art(32, 32, moon, True), glow=True)


def cloudride(d, t, img):
    W, H = img.size
    sw = S(TAU * t * 2)
    mist_puff(d, W * 0.28, H * 0.5 + sw, H * 0.3)
    mist_puff(d, W * 0.72, H * 0.55 - sw, H * 0.28)
    mist_puff(d, W * 0.5, H * 0.62, H * 0.32)


p.bone("float_van", (0, 5.0, -2.2), "root")
p.plane("float_van", (0, 5.3, -2.4), (8.4, 2.6), img_art(64, 20, cloudride, True), glow=True)

for i, c in enumerate(((-7.6, 13.0, -1), (7.8, 14.6, 0), (-3.6, 20.0, 1), (7.4, 3.8, -4))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.5, 1.5), twinkle(("#fff2b0", "#ffffff", "#ffd0e0", "#c8f4ff")[i]), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "head", "ao", "arm_l", "arm_r", "leg_l", "leg_r", "lan", "nap", "be", "mieng")
EXTRA = ("float_tim", "float_zz", "float_canhhoa", "float_dong", "float_trang", "float_van")
MIST = ("float_mu0", "float_mu1", "float_mu2", "float_mu3", "float_muxl", "float_muxr")


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k, on=on: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k, on=on: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "float_mieng", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


def wings(anim, on, flap_z):
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"float_canh_{n}", "scale", lambda k: SHOW if on(k) else HIDE)
        p.animate(anim, f"float_canh_{n}", "rotation", lambda k, s=s: (0, 0, s * flap_z(k)))


def cranes(anim, speed, radius, dy=0.0):
    def hi(k):  # hac lon bay cao tren dau
        a = TAU * speed * k + 0.5
        return (radius * math.cos(a), 6.6 + dy + 0.9 * S(2 * a), radius * 0.7 * S(a))

    def lo(k):  # hac nho: vong truoc thap, vong sau cao, khong che mat
        a = TAU * speed * k + 3.55
        return (radius * 1.08 * math.cos(a), -3.6 + dy + 5.0 * S(a), radius * 0.72 * S(a))

    p.animate(anim, "float_hac0", "position", hi)
    p.animate(anim, "float_hac1", "position", lo)


def crack_at(anim, on):
    """on(k): trung nut, ruc sang."""
    p.animate(anim, "nut", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "float_hao", "scale", lambda k: (0.8 + 0.2 * abs(S(TAU * 4 * k)),) * 3 if on(k) else HIDE)


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "than", "position", lambda k: (0, 0.25 * S(TAU * 2 * k), 0))
    wings(anim, lambda k: False, lambda k: 0)
    for n in ("l", "r"):
        p.animate(anim, f"float_canh_{n}", "position", still)
    p.animate(anim, "float_mieng", "position", still)
    p.animate(anim, "float_hao", "position", lambda k: (0, 0.25 * S(TAU * 2 * k), 0))
    p.animate(anim, "be", "scale", lambda k: HIDE)
    crack_at(anim, lambda k: False)
    for i, name in enumerate(MIST):
        p.animate(anim, name, "position", lambda k, i=i: (0.6 * S(TAU * (k + i / 6)), 0.2 * S(TAU * (2 * k + i / 6)), 0))
    for i in range(4):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * (k + i / 4)), 0))
    for i in range(6):
        p.animate(anim, f"float_trung{i}", "position", still)
        p.animate(anim, f"float_trung{i}", "scale", lambda k: HIDE)
    cranes(anim, 1, 9.0)
    talk(anim, lambda k: False)

# cho: nhin lan trung, trung than khe nut toa sang, me mim cuoi
watch = lambda k: win(k, 0.42, 0.86)
p.animate("idle", "head", "position", lambda k: (-0.35 * watch(k), -0.15 * watch(k), -0.2 * watch(k)))
p.animate("idle", "arm_l", "position", lambda k: (0, 0.6 * watch(k), -0.3 * watch(k)))
crack_at("idle", lambda k: 0.48 < k < 0.82)
p.animate("idle", "float_hao", "position", lambda k: (0, 0.6 * watch(k) + 0.25 * S(TAU * 2 * k), -0.3 * watch(k)))
p.animate("idle", "nap", "position", lambda k: (0, 0.25 if 0.56 < k < 0.76 and int(k * 25) % 2 else 0, 0))
blink("idle", lambda k: 0.18 < k < 0.21 or 0.9 < k < 0.93)
talk("idle", lambda k: 0.6 < k < 0.8)

# di chuyen: xoe canh hac, cuoi may bay
p.animate("fly", "bo", "position", lambda k: (0, 2.0 + 0.7 * S(TAU * 2 * k), 0))
p.animate("fly", "than", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "than", "position", lambda k: (0, 0.3 * S(TAU * 2 * k + 0.8), 0))
p.animate("fly", "leg_l", "position", lambda k: (0, 0.5, 0.5 + 0.3 * S(TAU * 2 * k)))
p.animate("fly", "leg_r", "position", lambda k: (0, 0.5, 0.5 - 0.3 * S(TAU * 2 * k)))
wings("fly", lambda k: True, lambda k: 22.5 * round(S(TAU * 3 * k) * 1.3) - 0.0)
p.animate("fly", "float_van", "scale", lambda k: SHOW)
p.animate("fly", "float_van", "position", lambda k: (0, 1.0 + 0.7 * S(TAU * 2 * k), 0))
cranes("fly", 2, 10.0, 0.5)
talk("fly", lambda k: True)

# vui: bay len xoay mot vong, tung canh, mat trong dong hien sau lung, tram trung bay vong
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.06) / 0.88)))
p.animate("happy", "bo", "position", lambda k: (0, 2.6 * air(k), 0))
p.animate("happy", "than", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.1) / 0.3)), 0))
wings("happy", lambda k: 0.4 <= k < 0.93, lambda k: 22.5 if int(k * 10) % 2 else 0)
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, -112.5 if 0.42 < k < 0.9 else 0))
p.animate("happy", "arm_r", "position", lambda k: (0, 0, -0.8 * win(k, 0.4, 0.92)))
p.animate("happy", "float_dong", "scale", lambda k: (max(0.01, min(1.0, (k - 0.3) / 0.18, (0.97 - k) / 0.1)),) * 3)
p.animate("happy", "float_dong", "position", lambda k: (0, 2.2 * air(k), 0))
p.animate("happy", "float_canhhoa", "scale", pop(0.12, 0.96))
p.animate("happy", "float_tim", "scale", pop(0.55, 0.95))
for i in range(6):
    def orbit(k, i=i):
        a = TAU * (i / 6 + 0.75 * k)
        r = 8.6 * min(1.0, max(0.0, (k - 0.08) / 0.25, ), max(0.0, (0.97 - k) / 0.12))
        return (r * math.cos(a), -2.2 + 3.0 * air(k) + 0.6 * S(2 * a), r * 0.8 * S(a))
    p.animate("happy", f"float_trung{i}", "position", orbit)
    p.animate("happy", f"float_trung{i}", "scale", pop(0.08, 0.97))
crack_at("happy", lambda k: 0.42 < k < 0.9)  # sau khi xoay xong
p.animate("happy", "float_hao", "position", lambda k: (0, 2.6 * air(k) + 0.25 * S(TAU * 2 * k), 0))
blink("happy", lambda k: 0.16 < k < 0.82)
talk("happy", lambda k: True)
cranes("happy", 2, 10.0, 1.5)

# chao: cui chao, trung no, be con lo dau, me vay tay
bow = lambda k: 0.06 < k < 0.24
wave = lambda k: 0.42 < k < 0.9
hatch = lambda k: win(k, 0.28, 0.94)
p.animate("greet", "than", "rotation", lambda k: (22.5 if bow(k) else 0, 0, 0))
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, (-90 if int(k * 12) % 2 else -112.5) if wave(k) else 0))
p.animate("greet", "arm_r", "position", lambda k: (-0.2, 0, -0.7) if wave(k) else (0, 0, 0))
crack_at("greet", lambda k: 0.27 < k < 0.9)
p.animate("greet", "nap", "position", lambda k: (-1.7 * hatch(k), 1.0 * hatch(k), -0.3 * hatch(k)))
p.animate("greet", "be", "scale", lambda k: (max(0.01, hatch(k)),) * 3)
p.animate("greet", "be", "position", lambda k: (0, 0.35 * hatch(k) + 0.25 * abs(S(TAU * 4 * k)) * hatch(k), -0.3 * hatch(k)))
p.animate("greet", "float_tim", "scale", pop(0.5, 0.95))
p.animate("greet", "float_canhhoa", "scale", pop(0.4, 0.96))
blink("greet", bow)
talk("greet", wave)

# ngu: thu mat, nghieng dau, may phu len, trang khuyet
p.animate("sleep", "bo", "position", lambda k: (0, -0.15, 0))
p.animate("sleep", "than", "position", lambda k: (0, -0.25 + 0.15 * S(TAU * k), 0))
p.animate("sleep", "head", "position", lambda k: (-0.4, -0.4, -0.25))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_trang", "scale", lambda k: SHOW)
p.animate("sleep", "float_trang", "position", lambda k: (0, 0.4 * S(TAU * k), 0))
p.animate("sleep", "float_van", "scale", lambda k: SHOW)
p.animate("sleep", "float_van", "position", lambda k: (0.4 * S(TAU * k), -0.1, 0))
p.animate("sleep", "float_hao", "position", lambda k: (0, -0.4 + 0.15 * S(TAU * k), 0))
p.animate("sleep", "float_hao", "scale", lambda k: (0.45 + 0.15 * S(TAU * k),) * 3)
blink("sleep", lambda k: True)
cranes("sleep", 1, 8.4, -2.0)

p.spawn_style, p.despawn_style = "rise", "ascend"
p.save()

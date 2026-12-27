"""Gau Truc Do (thuong): gau truc do ngoi tha chan tren goc phong, om lat tao can do, duoi xu khoang vong,
quang khan len xanh, la phong roi quanh; vui thi gio hai tay, tung lat tao; ngu thi quan duoi lam chan."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(113, "gau_truc_do", "Gau Truc Do", "[thuong] con vat",
        "Gau truc do ma trang ngoi goc phong om lat tao, duoi xu khoang vong, la phong roi; ngu thi quan duoi lam chan")

RUST, RUST_L, RUST_D = "#d9571f", "#f27c30", "#a83a18"
CREAM, CREAM_D = "#fff0d8", "#e8c49c"
CHOC, CHOC_L, CHOC_D = "#4a2420", "#6e3a30", "#2e1416"
TEAL, TEAL_L, TEAL_D = "#2c9c94", "#5cc8b8", "#1a6c70"
BARK, BARK_L, BARK_D = "#86552f", "#a87444", "#56331f"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


# ---------------- chat lieu ve tay ----------------
def furry(base, light, dark):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        rng = random.Random(W * 31 + H * 7 + len(base))
        for _ in range(W * H // 14):
            x, y = rng.randrange(W), rng.randrange(H)
            d.line([(x, y), (x, y + 1 + rng.randrange(2))], fill=light if rng.random() < 0.5 else dark)
        d.line([(0, 0), (W, 0)], fill=light)
        d.line([(0, H - 1), (W, H - 1)], fill=dark)
    return fn


rust = furry(RUST, RUST_L, "#c24a1a")
choc = furry(CHOC, CHOC_L, CHOC_D)
cream = furry(CREAM, "#ffffff", CREAM_D)


def block(bone, c, sz, fn, faces=None, color=RUST):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    dims = {"north": (w, h), "south": (w, h), "east": (dp, h), "west": (dp, h), "up": (w, dp), "down": (w, dp)}
    art = {f: draw(*px(*dims[f]), (faces or {}).get(f, fn)) for f in dims}
    p.box(bone, c, sz, color, art=art)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


def maple(d, cx, cy, r, fill, line, vein, ang=0):
    """La phong 5 thuy co cuong."""
    pts = []
    for a, k in ((-90, 1.0), (-62, 0.45), (-28, 0.9), (0, 0.45), (22, 0.72), (62, 0.3), (90, 0.36),
                 (118, 0.3), (158, 0.72), (180, 0.45), (208, 0.9), (242, 0.45)):
        q = math.radians(a + ang)
        pts.append((cx + r * k * math.cos(q), cy + r * k * S(q)))
    d.polygon(pts, fill=rgba(fill), outline=rgba(line))
    for a in (-90, -28, 208):
        q = math.radians(a + ang)
        d.line([(cx, cy), (cx + r * 0.6 * math.cos(q), cy + r * 0.6 * S(q))], fill=rgba(vein))
    q = math.radians(90 + ang)
    d.line([(cx, cy), (cx + r * 0.95 * math.cos(q), cy + r * 0.95 * S(q))], fill=rgba(line))


LEAVES = (("#e8402c", "#8c1c18", "#ffa070"), ("#ff8c1c", "#b04c0c", "#ffd070"), ("#ffc428", "#b87c08", "#fff0a0"))


# ---------------- goc phong va nen ----------------
def litter(d, t, img):
    d.ellipse([10, 12, 85, 84], fill=(92, 64, 40, 90))
    rng = random.Random(5)
    for i in range(30):
        a, r = TAU * i / 30 + rng.uniform(-0.2, 0.2), rng.uniform(27, 41)
        col = LEAVES[rng.randrange(3)]
        maple(d, 48 + r * math.cos(a), 48 + r * S(a), rng.uniform(4.5, 7.5), col[0], col[1], col[2], rng.uniform(0, 360))


p.plane("root", (0, 0.15, 0), (17, 17), img_art(96, 96, litter), facing="y")


def bark(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BARK)
    rng = random.Random(W * 3 + H)
    for x in range(1, W, 4):
        x0 = x + rng.randrange(2)
        d.line([(x0, 0), (x0 + rng.randrange(-1, 2), H)], fill=BARK_D)
        d.line([(x0 + 1, rng.randrange(H // 2 + 1)), (x0 + 1, H - rng.randrange(H // 3 + 1))], fill=BARK_L)
    d.line([(0, 0), (W, 0)], fill="#f0c480")
    d.line([(0, 1), (W, 1)], fill="#c89058")
    for x in range(0, W, 3):
        h = rng.randrange(1, 4) if x % 9 < 6 else 0
        if h:
            d.rectangle([x, H - h, x + 2, H], fill="#6c9430")
            d.point((x + 1, H - h), fill="#a4cc48")


def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#e4b270")


block("root", (0, 2.0, 0), (10.6, 4.0, 7.0), bark, {"up": wood}, BARK)
block("root", (0, 2.0, 0), (7.0, 3.98, 10.0), bark, {"up": wood}, BARK)
block("root", (0, 1.98, 0), (9.2, 3.94, 8.8), bark, {"up": wood}, BARK)


def rings(d, t, img):
    d.ellipse([2, 2, 45, 45], fill=rgba("#e8b874"), outline=rgba("#b07c44"))
    for r, col in ((18, "#c89058"), (14, "#c89058"), (10, "#b87c48"), (6, "#c89058"), (2, "#8c5830")):
        d.ellipse([24 - r, 23 - r * 0.95, 24 + r, 23 + r * 0.95], outline=rgba(col))
    d.line([(24, 23), (41, 31)], fill=rgba("#8c5830"))
    d.line([(24, 23), (12, 39)], fill=rgba("#a87040"))


p.plane("root", (0, 4.03, 0), (9.0, 8.8), img_art(48, 48, rings), facing="y")
for c, sz in (((5.6, 0.8, -1.6), (1.8, 1.6, 2.2)), ((-5.6, 0.7, 1.4), (1.8, 1.4, 2.0)), ((-1.6, 0.7, 5.3), (2.4, 1.4, 1.6))):
    block("root", c, sz, bark, color=BARK)


def sprig(d, t, img):
    d.line([(31, 34), (20, 22), (15, 12)], fill=rgba(BARK_D), width=2)
    d.line([(24, 26), (10, 27)], fill=rgba(BARK_D))
    maple(d, 14, 10, 10, *LEAVES[0], -15)
    maple(d, 9, 27, 9, *LEAVES[1], -60)
    maple(d, 27, 17, 7, *LEAVES[2], 25)


p.plane("root", (-6.6, 3.6, -0.6), (4.4, 4.6), img_art(34, 36, sprig))


def cap(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#e83c30")
    d.line([(0, 0), (W, 0)], fill="#ff8468")
    for x, y in ((1, 2), (W - 3, 1), (W // 2, H - 2)):
        d.rectangle([x, y, x + 1, y], fill="#fff4e0")


def stalk(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    d.line([(W - 1, 0), (W - 1, H)], fill=CREAM_D)


block("root", (5.3, 0.8, -4.6), (0.8, 1.6, 0.8), stalk, color=CREAM)
block("root", (5.3, 1.9, -4.6), (2.2, 0.9, 2.2), cap, color="#e83c30")

# ---------------- than ----------------
p.bone("bo", (0, 4.0, 0), "root")
p.bone("than", (0, 4.0, 0.2), "bo")


def belly(d, t, W, H):
    choc(d, t, W, H)
    for x in range(W // 4, W - W // 4, 3):
        d.line([(x, 0), (x + 1, 2)], fill=CHOC_L)


def back(d, t, W, H):
    rust(d, t, W, H)
    maple(d, W / 2, H * 0.55, min(W, H) * 0.42, "#ffc860", "#8c2c10", "#e88820")


def flank(d, t, W, H):
    rust(d, t, W, H)
    d.polygon([(0, H), (0, H * 0.55), (W * 0.2, H * 0.7), (W * 0.35, H * 0.6), (W * 0.5, H), ], fill=CHOC)


block("than", (0, 6.7, 0.3), (6.0, 5.4, 4.8), rust, {"north": belly, "south": back})
block("than", (0, 6.1, 0.3), (7.0, 4.2, 3.8), rust, {"north": belly, "south": rust})


def knit(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=TEAL)
    for x in range(0, W, 3):
        d.line([(x, 1), (x + 1, H // 2), (x, H - 2)], fill=TEAL_D)
    d.line([(0, 0), (W, 0)], fill=TEAL_L)
    d.line([(0, H // 2), (W, H // 2)], fill="#fff0d8")
    d.line([(0, H - 1), (W, H - 1)], fill=TEAL_D)


block("than", (0, 9.35, 0.0), (7.0, 1.2, 5.6), knit, color=TEAL)


def scarf_tail(d, t, img):
    sw = round(1.4 * S(TAU * t))
    for x0, x1, ln in ((2, 9, 22), (11, 17, 17)):
        d.polygon([(x0 + 1, 0), (x1, 0), (x1 + sw, ln), (x0 + sw, ln)], fill=rgba(TEAL), outline=rgba(TEAL_D))
        d.line([(x0 + sw, ln - 4), (x1 + sw - 1, ln - 4)], fill=rgba(CREAM), width=2)
        for x in range(x0 + 1, x1, 2):
            d.line([(x + sw, ln + 1), (x + sw, ln + 3)], fill=rgba(TEAL_L))


p.plane("than", (-1.6, 7.9, 2.95), (2.6, 3.4), img_art(20, 27, scarf_tail, True))

# ---------------- chan tha truoc goc ----------------
def sole(d, t, W, H):
    choc(d, t, W, H)
    d.ellipse([W * 0.24, H * 0.46, W * 0.76, H * 0.88], fill="#f09098")
    for x, y in ((0.14, 0.2), (0.4, 0.1), (0.68, 0.18)):
        d.rectangle([W * x, H * y, W * x + 1, H * y + 1], fill="#f09098")


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 2.3, 5.4, -1.8), "bo")
    block(b, (s * 2.5, 5.1, -3.2), (2.2, 2.0, 3.0), choc, color=CHOC)
    block(b, (s * 2.55, 3.9, -5.15), (2.5, 2.6, 1.5), choc, {"north": sole}, CHOC)

# ---------------- dau ----------------
h = p.bone("head", (0, 9.8, 0), "than")
HC = (0, 12.7, -0.4)


def face(d, t, W, H):
    """Mat truoc 8.4 x 6.2: may trang, ma trang, vet nau keo tu mat xuong mep."""
    rust(d, t, W, H)
    u, v = W / 8.4, H / 6.2
    at = lambda x, y: ((x + 4.2) * u, (15.8 - y) * v)

    def poly(pts, col):
        for s in (1, -1):
            d.polygon([at(s * x, y) for x, y in pts], fill=col)

    for s in (1, -1):
        x, y = at(s * 2.0, 14.65)
        d.ellipse([x - 1.0 * u, y - 0.55 * v, x + 1.0 * u, y + 0.55 * v], fill=CREAM)
    poly([(4.3, 12.7), (2.9, 11.9), (2.5, 10.9), (1.0, 11.6), (0.8, 9.5), (4.3, 9.5)], CREAM)
    poly([(1.0, 12.0), (1.7, 11.7), (2.9, 10.5), (3.0, 9.6), (2.0, 9.9), (1.2, 10.9)], "#8c2c14")
    d.line([at(0, 15.8), at(0, 14.2)], fill=RUST_L, width=2)


def crown(d, t, W, H):
    rust(d, t, W, H)
    d.line([(W // 2, 0), (W // 2, H)], fill=RUST_D, width=2)


def head_back(d, t, W, H):
    rust(d, t, W, H)
    for y, k in ((0.62, 0.3), (0.76, 0.22)):
        d.line([(W * (0.5 - k), H * y), (W * 0.5, H * (y + 0.1)), (W * (0.5 + k), H * y)], fill=RUST_D, width=2)
    for x in (0.2, 0.8):
        d.ellipse([W * x - 3, H * 0.34, W * x + 3, H * 0.52], fill=CREAM_D)


def cheek(front):
    """Mat ben dau: ma trang o nua duoi, phia truoc."""
    def fn(d, t, W, H):
        rust(d, t, W, H)
        f = (lambda x: x * W) if front == 0 else (lambda x: W - x * W)
        d.polygon([(f(0), H * 0.45), (f(0.35), H * 0.55), (f(0.5), H * 0.5), (f(0.55), H * 0.72),
                   (f(0.8), H * 0.8), (f(0.7), H), (f(0), H)], fill=CREAM)
    return fn


def side_front(d, t, W, H):
    rust(d, t, W, H)
    d.rectangle([0, H * 0.45, W, H], fill=CREAM)
    for x in range(0, W, 3):
        d.line([(x, H * 0.45), (x + 1, H * 0.34)], fill=CREAM)


# east = mat +X: mep truoc nam ben phai anh; west = mat -X: mep truoc ben trai
sides = {"east": cheek(1), "west": cheek(0)}
block(h, HC, (8.4, 6.2, 5.8), rust, {"north": face, "south": head_back, "up": crown, **sides})
block(h, (0, 12.0, -0.3), (9.8, 4.4, 4.4), rust, {"north": side_front, "south": head_back, **sides})
block(h, (0, 12.9, -0.2), (6.8, 7.0, 4.6), rust, {"south": head_back, "up": crown, "north": crown})


def muzzle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    d.line([(0, 0), (W, 0)], fill="#ffffff")
    c = W // 2
    d.polygon([(c - 3, 1), (c + 2, 1), (c + 2, 2), (c, 4), (c - 1, 4), (c - 3, 2)], fill=CHOC_D)
    d.point((c - 2, 1), fill="#b87870")
    d.line([(c - 1, 4), (c - 1, 5)], fill=CHOC)
    d.line([(c - 4, 5), (c - 3, 6), (c - 2, 6), (c - 1, 5), (c, 6), (c + 1, 6), (c + 2, 5)], fill=CHOC)


block(h, (0, 10.85, -3.6), (3.6, 2.2, 0.9), cream, {"north": muzzle}, CREAM)

for s, n in ((1, "l"), (-1, "r")):
    e = p.bone(f"eye_{n}", (s * 1.95, 12.9, -3.34), "head")
    p.plane(e, (s * 1.95, 12.9, -3.34), (2.2, 2.4), eye("#5c2c14", "#c8742c", edge="#2a0c10"))
    l = p.bone(f"lid_{n}", (s * 1.95, 12.9, -3.36), "head")
    p.plane(l, (s * 1.95, 12.9, -3.36), (2.2, 2.4), lid("#3c100c"))


def blush(d, t, img):
    d.ellipse([0, 0, 9, 5], fill=rgba("#ff7884", 220))
    for x in (2, 5):
        d.line([(x, 4), (x + 2, 1)], fill=rgba("#ffc0c0"))


def tuft(flip):
    def fn(d, t, img):
        d.polygon([(0, 1), (9, 4), (19, 3), (13, 8), (18, 13), (11, 13), (13, 19), (0, 17)], fill=rgba(CREAM), outline=rgba("#c89878"))
        d.line([(0, 2), (0, 16)], fill=rgba(CREAM))
        d.line([(2, 9), (9, 10)], fill=rgba(CREAM_D))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "l"), (-1, "r")):
    p.plane(h, (s * 3.25, 11.35, -3.33), (1.5, 0.8), img_art(10, 6, blush))
    # world +x = ben trai anh, nen chum long ben +x phai lat
    p.plane(h, (s * 5.6, 11.3, -1.2), (2.2, 2.8), img_art(20, 20, tuft(s > 0)))


def ear_front(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    d.polygon([(W * 0.18, H), (W * 0.3, H * 0.22), (W * 0.7, H * 0.22), (W * 0.82, H)], fill="#9c3418")
    for x in (0.34, 0.5, 0.64):
        d.line([(W * x, H), (W * x, H * 0.55)], fill=CREAM)


def ear_back(d, t, W, H):
    choc(d, t, W, H)
    d.line([(0, 0), (W, 0)], fill=CREAM, width=2)
    d.line([(0, 0), (0, H)], fill=CREAM)
    d.line([(W - 1, 0), (W - 1, H)], fill=CREAM)


def ear_tip(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    d.line([(0, 0), (W, 0)], fill="#ffffff")


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"ear_{n}", (s * 3.4, 15.4, 0), "head")
    block(b, (s * 3.7, 16.1, -0.4), (3.2, 2.2, 1.5), ear_tip, {"north": ear_front, "south": ear_back}, CREAM)
    block(b, (s * 4.15, 17.65, -0.4), (1.9, 1.1, 1.3), ear_tip, {"south": ear_back}, CREAM)


def clip(d, t, img):
    maple(d, 14, 14, 13, *LEAVES[2], 24)


p.plane(h, (-2.3, 16.4, -2.95), (2.8, 2.8), img_art(28, 28, clip))
p.plane(h, (2.0, 16.5, 2.2), (2.6, 2.6), img_art(28, 28, clip))

# ---------------- tay om tao ----------------
def paw(d, t, W, H):
    choc(d, t, W, H)
    for x in (W // 3, 2 * W // 3):
        d.line([(x, H // 2), (x, H)], fill="#a86860")


def pad(d, t, W, H):
    choc(d, t, W, H)
    d.ellipse([W * 0.25, H * 0.42, W * 0.75, H * 0.9], fill="#f09098")
    for x in (0.14, 0.42, 0.7):
        d.rectangle([W * x, H * 0.14, W * x + 1, H * 0.14 + 1], fill="#f09098")


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"arm_{n}", (s * 3.3, 8.4, -0.8), "than")
    block(b, (s * 3.55, 7.7, -2.2), (1.8, 1.9, 3.4), choc, color=CHOC)
    block(b, (s * 3.0, 7.3, -4.45), (1.7, 1.6, 1.5), paw, color=CHOC)
    u = p.bone(f"up_{n}", (s * 3.3, 8.4, -1.6), "than")
    block(u, (s * 4.1, 8.5, -2.1), (2.2, 1.8, 1.8), choc, color=CHOC)
    block(u, (s * 5.25, 9.8, -2.6), (1.8, 2.6, 1.8), choc, color=CHOC)
    block(u, (s * 5.7, 11.6, -2.9), (2.3, 2.0, 1.9), choc, {"north": pad}, CHOC)

# ---------------- lat tao ----------------
p.bone("tao", (0, 7.4, -3.9), "root")


def apple(d, t, img):
    """Nua lat tao: vo do cong o duoi, thit kem, hat nau, mot vet can goc tren."""
    d.pieslice([1, -30, 52, 29], 0, 180, fill=rgba("#e0242c"), outline=rgba("#7c0c18"))
    d.pieslice([5, -26, 48, 24], 0, 180, fill=rgba("#fff2b8"))
    d.line([(5, 0), (48, 0)], fill=rgba("#fffbe0"), width=2)
    d.arc([15, -12, 38, 14], 15, 165, fill=rgba("#e8cc78"))
    for x, a in ((21, 1), (32, -1)):
        d.polygon([(x, 4), (x + 2 - a * 2, 9), (x - a * 2, 11), (x - 2 - a * 2, 9)], fill=rgba("#6c3018"))
        d.point((x - a * 2, 8), fill=rgba("#c88050"))
    d.line([(26, 0), (27, 3)], fill=rgba("#8c6830"), width=2)
    for x, y, r in ((5, 0, 4), (10, -1, 4)):
        d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=rgba("#f0d888"))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(0, 0, 0, 0))
    d.arc([1, -30, 52, 29], 8, 45, fill=rgba("#ff8478"), width=2)


def flesh(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#fff2b8")


def peel(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#d01c28")
    d.line([(0, 0), (W, 0)], fill="#ff7468")
    for x in range(2, W, 5):
        d.point((x, H // 2), fill="#ffd060")


for cx, cy, w, hh in ((0.45, 8.6, 4.5, 1.2), (0.0, 7.4, 4.8, 1.2), (0.0, 6.4, 3.0, 0.8)):
    block("tao", (cx, cy, -3.9), (w, hh, 1.0), peel, {"north": flesh, "south": flesh, "up": flesh}, "#d01c28")
for z, fl in ((-4.44, False), (-3.36, True)):
    p.plane("tao", (0, 7.45, z), (6.8, 3.8), img_art(54, 30, apple))

# ---------------- duoi xu khoang vong ----------------
TAIL = ((0.6, 5.3, 3.0), (2.3, 5.2, 3.8), (4.0, 5.3, 4.0), (5.6, 6.0, 3.7), (6.6, 7.4, 3.4),
        (6.9, 9.0, 3.3), (6.8, 10.7, 3.2), (6.3, 12.2, 3.1), (5.5, 13.4, 3.0))
SIZE = (2.7, 3.0, 3.3, 3.6, 3.9, 4.0, 3.8, 3.3, 2.3)


def ring_rust(d, t, W, H):
    furry(RUST, RUST_L, "#b84018")(d, t, W, H)


def ring_pale(d, t, W, H):
    furry("#ffd498", CREAM, "#e8a860")(d, t, W, H)


def ring_tip(d, t, W, H):
    furry("#6c2818", "#8c3c20", CHOC_D)(d, t, W, H)


for i, (c, sz) in enumerate(zip(TAIL, SIZE)):
    fn = ring_tip if i == 8 else ring_pale if i % 2 else ring_rust
    b = p.bone(f"tail{i}", c, "bo")
    d3 = (sz - 0.25 if i % 2 else sz)
    block(b, c, (d3, d3, d3), fn, color=RUST)


# ---------------- la roi, tim, zzz ----------------
def falling(col):
    def fn(d, t, img):
        maple(d, 13, 12, 12, *col, 30 * S(TAU * t))
    return fn


LEAF = ((8.6, 13.0, -2.0, 0.00), (-8.2, 11.0, -1.0, 0.22), (-6.4, 12.0, 3.6, 0.55), (8.0, 10.0, 2.0, 0.64), (-9.0, 10.0, -3.6, 0.80))
for i, (x, y, z, ph) in enumerate(LEAF):
    b = p.bone(f"float_la{i}", (x, y, z), "root")
    p.plane(b, (x, y, z), (2.4, 2.4), img_art(26, 26, falling(LEAVES[i % 3]), True))


def heart(d, t, img):
    d.ellipse([1, 1, 7, 7], fill=rgba("#ff5c78"))
    d.ellipse([7, 1, 13, 7], fill=rgba("#ff5c78"))
    d.polygon([(1, 5), (13, 5), (7, 12)], fill=rgba("#ff5c78"))
    d.rectangle([3, 3, 4, 4], fill=rgba("#ffd0d8"))


p.bone("float_tim", (-7.4, 16.0, -2), "root")
p.plane("float_tim", (-7.4, 16.0, -2), (2.4, 2.2), img_art(15, 13, heart))
p.plane("float_tim", (-9.2, 14.2, -2), (1.5, 1.4), img_art(15, 13, heart))
p.bone("float_sao", (7.6, 16.6, -1), "root")
p.plane("float_sao", (7.6, 16.6, -1), (2.0, 2.0), twinkle("#ffd84c"), glow=True)
p.plane("float_sao", (-7.8, 17.4, 0), (1.6, 1.6), twinkle("#ffd84c"), glow=True)


def zz(d, t, img):
    for x, y, s in ((1, 14, 7), (9, 7, 5), (15, 1, 4)):
        for dx, dy, col in ((1, 1, "#4c5c9c"), (0, 0, "#ffffff")):
            d.line([(x + dx, y + dy), (x + s + dx, y + dy), (x + dx, y + s + dy), (x + s + dx, y + s + dy)], fill=rgba(col), width=1)


p.bone("float_zz", (-7.4, 16.4, -2), "root")
p.plane("float_zz", (-7.4, 16.4, -2), (3.6, 3.8), img_art(22, 23, zz))

# ================= animation =================
HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)
ANIM = ("idle", "fly", "happy", "greet", "sleep")


def win(k, a, b, r=0.08):
    return max(0.0, min(1.0, (k - a) / r, (b - k) / r))


def pop(a, b):
    return lambda k: SHOW if a < k < b else HIDE


ZERO = lambda k: (0, 0, 0)
for an in ANIM:
    for bn in ["arm_l", "arm_r", "up_l", "up_r", "leg_l", "leg_r"] + [f"tail{i}" for i in range(9)]:
        p.animate(an, bn, "rotation", ZERO)
        p.animate(an, bn, "position", ZERO)
    for n in "lr":
        p.animate(an, f"up_{n}", "scale", lambda k: HIDE)
        p.animate(an, f"arm_{n}", "scale", lambda k: SHOW)
    p.animate(an, "than", "position", ZERO)
    p.animate(an, "head", "position", ZERO)
    p.animate(an, "bo", "position", ZERO)
    p.animate(an, "tao", "position", ZERO)
    p.animate(an, "float_tim", "scale", lambda k: HIDE)
    p.animate(an, "float_zz", "scale", lambda k: HIDE)
    p.animate(an, "float_sao", "scale", lambda k: HIDE)


def blink(an, cond):
    for n in "lr":
        p.animate(an, f"eye_{n}", "scale", lambda k: HIDE if cond(k) else SHOW)
        p.animate(an, f"lid_{n}", "scale", lambda k: SHOW if cond(k) else HIDE)


def leaves(an, cycles, swirl=1.0):
    for i, (x, y, z, ph) in enumerate(LEAF):
        def q(k, ph=ph):
            return (k * cycles + ph) % 1

        def pos(k, y=y, q=q, i=i):
            u = q(k)
            return (swirl * 0.9 * S(TAU * 2 * u + i), (16.5 - 14.0 * u) - y, 0.6 * S(TAU * u + i))

        def scale(k, q=q):
            v = max(0.01, min(1.0, q(k) * 7, (1 - q(k)) * 7))
            return (v, v, v)

        p.animate(an, f"float_la{i}", "position", pos)
        p.animate(an, f"float_la{i}", "scale", scale)


def wag(an, amp, beats, lift=0.0):
    """Duoi dua: dot cang xa goc dich cang nhieu, cac dot ke nhau van chong len nhau."""
    for i in range(9):
        g = (i / 8) ** 1.4
        p.animate(an, f"tail{i}", "position",
                  lambda k, i=i, g=g: (amp * g * S(TAU * beats * k - i * 0.25), lift * g, 0.3 * amp * g * S(TAU * beats * k - i * 0.4)))


def both(an, fn):
    """Than gau va lat tao nhun cung nhau."""
    p.animate(an, "bo", "position", fn)
    p.animate(an, "tao", "position", fn)


# idle: dung dua chan, vay duoi, gam tao hai lan
nib = lambda k: win(k, 0.52, 0.86, 0.04) * (1 if int(k * 32) % 2 else 0)
p.animate("idle", "head", "position", lambda k: (0, -0.55 * win(k, 0.5, 0.88, 0.05) - 0.3 * nib(k), 0))
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 * (win(k, 0.08, 0.22, 0.03) - win(k, 0.26, 0.4, 0.03)), 0))
for s, n in ((1, "l"), (-1, "r")):
    p.animate("idle", f"leg_{n}", "position", lambda k, s=s: (0, 0.45 * max(0, s * S(TAU * 2 * k)), -0.45 * max(0, s * S(TAU * 2 * k))))
wag("idle", 0.9, 1)
leaves("idle", 1)

# bay: nhun, duoi bay phap phoi, la cuon
both("fly", lambda k: (0, 0.6 * S(TAU * k), 0))
for s, n in ((1, "l"), (-1, "r")):
    p.animate("fly", f"leg_{n}", "position", lambda k, s=s: (0, 0.3 + 0.5 * s * S(TAU * k), -0.4 * s * S(TAU * k)))
p.animate("fly", "head", "rotation", ZERO)
wag("fly", 1.1, 1, 0.7)
leaves("fly", 1, 1.8)
p.animate("fly", "float_sao", "scale", lambda k: SHOW)

# vui: nhay len gio hai tay (dang doa dang yeu), tung lat tao sang ben roi bat lai
up = lambda k: 0.14 < k < 0.82
hop = lambda k: 2.0 * abs(S(TAU * (k - 0.14) / 0.68)) if up(k) else 0.0
toss = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.1) / 0.76)))
p.animate("happy", "root", "rotation", ZERO)
p.animate("happy", "root", "position", ZERO)
p.animate("happy", "bo", "position", lambda k: (0, hop(k), 0))
p.animate("happy", "tao", "position", lambda k: (7.6 * min(1.0, 1.7 * toss(k)), 7.5 * toss(k), 0))
p.animate("happy", "tao", "rotation", lambda k: (0, 0, 360 * min(1.0, max(0.0, (k - 0.2) / 0.56))))
for n in "lr":
    p.animate("happy", f"up_{n}", "scale", lambda k: SHOW if up(k) else HIDE)
    p.animate("happy", f"arm_{n}", "scale", lambda k: HIDE if up(k) else SHOW)
    p.animate("happy", f"up_{n}", "position", lambda k: (0, 0.4 if int(k * 16) % 2 else 0, 0))
    p.animate("happy", f"leg_{n}", "position", lambda k: (0, 0.5 if up(k) else 0, -0.4 if up(k) else 0))
p.animate("happy", "head", "rotation", lambda k: (0, 0, 22.5 * (win(k, 0.2, 0.45, 0.04) - win(k, 0.52, 0.78, 0.04))))
blink("happy", up)
wag("happy", 1.3, 3, 0.4)
leaves("happy", 2, 1.8)
p.animate("happy", "float_tim", "scale", pop(0.2, 0.92))
p.animate("happy", "float_tim", "position", lambda k: (0, 1.0 * k, 0))
p.animate("happy", "float_sao", "scale", lambda k: SHOW)

# chao: gio mot tay vay, nghieng dau, nhay mot mat, tha tim
wave = lambda k: 0.16 < k < 0.86
p.animate("greet", "up_r", "scale", lambda k: SHOW if wave(k) else HIDE)
p.animate("greet", "arm_r", "scale", lambda k: HIDE if wave(k) else SHOW)
p.animate("greet", "up_r", "position", lambda k: (0.6 if int(k * 14) % 2 else -0.1, 0.3 if int(k * 14) % 2 else 0, 0))
p.animate("greet", "head", "rotation", lambda k: (0, 0, -22.5 * win(k, 0.2, 0.82, 0.06)))
wink = lambda k: 0.42 < k < 0.72
p.animate("greet", "eye_r", "scale", lambda k: HIDE if wink(k) else SHOW)
p.animate("greet", "lid_r", "scale", lambda k: SHOW if wink(k) else HIDE)
p.animate("greet", "eye_l", "scale", lambda k: SHOW)
p.animate("greet", "lid_l", "scale", lambda k: HIDE)
p.animate("greet", "float_tim", "scale", pop(0.34, 0.92))
p.animate("greet", "float_tim", "position", lambda k: (0, 1.0 * k, 0))
both("greet", lambda k: (0, 0.6 * win(k, 0.1, 0.3, 0.1), 0))
wag("greet", 1.2, 2)
leaves("greet", 1)

# ngu: quan duoi truoc bung lam chan, guc dau
WRAP = ((1.4, 5.3, 3.2), (3.3, 5.2, 3.0), (5.0, 5.2, 1.6), (5.6, 5.2, -0.5), (5.3, 5.2, -2.7),
        (3.9, 5.1, -4.6), (2.0, 5.0, -5.5), (0.0, 5.0, -5.7), (-1.9, 5.1, -5.6))
for i, (a, b) in enumerate(zip(TAIL, WRAP)):
    d3 = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
    p.animate("sleep", f"tail{i}", "position", lambda k, d3=d3: (-d3[0], d3[1] + 0.12 * S(TAU * k), d3[2]))
for n in "lr":
    p.animate("sleep", f"leg_{n}", "position", lambda k: (0, 0, 0.3))
p.animate("sleep", "head", "position", lambda k: (0, -0.6 + 0.2 * S(TAU * k), 0))
p.animate("sleep", "head", "rotation", lambda k: (0, 0, 22.5))
p.animate("sleep", "than", "position", lambda k: (0, 0.15 * S(TAU * k), 0))
blink("sleep", lambda k: True)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "position", lambda k: (0, 0.6 * S(TAU * k), 0))
for i, (x, y, z, ph) in enumerate(LEAF):
    p.animate("sleep", f"float_la{i}", "position", lambda k, y=y, i=i, ph=ph: (0.7 * S(TAU * k + i), (16.5 - 14.0 * ((k * 0.25 + ph) % 1)) - y, 0))
    p.animate("sleep", f"float_la{i}", "scale", lambda k, ph=ph: SHOW if i % 2 == 0 else HIDE)

p.spawn_style, p.despawn_style = "drop", "rise"
p.save()

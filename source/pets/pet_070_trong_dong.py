"""Trong Dong Linh (su thi): trong dong Dong Son co hon, than phinh - eo - chan loe, hoa van thuyen va vong
tron tiep tuyen, mat troi 14 canh tren mat trong va vong hao quang sau lung, hai dui tu go, chim Lac bay quanh."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, cloud

p = Pet(70, "trong_dong", "Trong Dong Linh", "[su thi] do vat",
        "Linh trong dong Dong Son: tu go dui danh nhip, song am lan toa, chim Lac luon quanh, mat troi 14 canh toa sang")

BRZ, BRZ_L, BRZ_D = "#c08c38", "#f0c868", "#8c5c1c"
GOLD, TEAL, TEAL_L = "#ffd860", "#2c9c84", "#68d8b8"


def patina(d, W, H, seed):
    for i in range(max(1, W * H // 90)):
        x, y = (i * 37 + seed * 11) % max(1, W), (i * 23 + seed * 7) % max(1, H)
        d.point((x, y), fill=TEAL)
        if i % 2 == 0:
            d.point((x + 1, y), fill=TEAL_L)


def bronze(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BRZ)
    d.line([(0, 0), (W, 0)], fill=BRZ_L)
    patina(d, W, H, W + H)


def band(kind):
    def fn(d, t, W, H):
        bronze(d, t, W, H)
        if min(W, H) < 5:
            return
        if kind in ("boat", "ring"):
            d.rectangle([0, 2, W, H - 3], fill="#1c6c60")
            for x in range(1, W, 5):
                d.point((x, 2 + (x * 7) % max(1, H - 5)), fill=TEAL)
        d.line([(0, 1), (W, 1)], fill=GOLD)
        d.line([(0, H - 2), (W, H - 2)], fill=BRZ_D)
        mid = H // 2
        if kind == "tooth":
            for x in range(0, W, 4):
                d.polygon([(x, H - 3), (x + 2, max(2, H - 6)), (x + 4, H - 3)], fill=GOLD)
        elif kind == "ring":  # vong tron tiep tuyen
            for x in range(3, W - 2, 7):
                d.ellipse([x - 2, mid - 2, x + 2, mid + 2], outline=GOLD)
                d.point((x, mid), fill=GOLD)
                d.line([(x + 2, mid - 2), (x + 5, mid + 2)], fill=GOLD)
        elif kind == "boat":  # thuyen va nguoi mu long chim
            y = max(4, H - 5)
            d.arc([1, y - 7, W - 2, y + 2], 20, 160, fill=GOLD, width=2)
            for x in range(6, W - 5, 7):
                d.line([(x, y - 2), (x, y - 6)], fill=GOLD, width=2)
                d.line([(x, y - 6), (x - 3, y - 9)], fill=GOLD)
                d.line([(x, y - 6), (x + 2, y - 9)], fill="#ff7458")
                d.line([(x, y - 4), (x + 3, y - 5)], fill=GOLD)
    return fn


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


def ring_of(bone, y0, y1, w, fn):
    """Mot vanh tron ghep tu ba khoi cheo nhau."""
    y, h = (y0 + y1) / 2, y1 - y0
    block(bone, (0, y, 0), (w, h, w * 0.6), BRZ, fn, up=bronze)
    block(bone, (0, y, 0), (w * 0.6, h - 0.03, w), BRZ, fn, up=bronze)
    block(bone, (0, y, 0), (w * 0.84, h - 0.06, w * 0.84), BRZ, fn, up=bronze)


p.bone("bo", (0, 8.0, 0), "root")
p.bone("than", (0, 2.0, 0), "bo")
ring_of("than", 2.0, 3.2, 11.6, band("tooth"))
ring_of("than", 3.2, 4.4, 10.0, band("ring"))
ring_of("than", 4.4, 7.6, 8.4, band("boat"))
ring_of("than", 7.6, 8.6, 10.2, band("ring"))


def tang(d, t, W, H):
    bronze(d, t, W, H)
    if min(W, H) >= 8:
        d.line([(0, H - 2), (W, H - 2)], fill=GOLD)
        for x in range(1, W, 3):
            d.point((x, H - 4), fill=GOLD)


ring_of("than", 8.6, 12.4, 11.6, tang)
ring_of("than", 12.4, 13.2, 10.4, band("ring"))
ring_of("than", 13.2, 13.9, 12.0, band("tooth"))


def sun(d, c, R, glow_t=None):
    """Mat trong: sao 14 canh, vong cham, chim Lac cach dieu."""
    for r, col in ((R, GOLD), (R * 0.86, BRZ_L), (R * 0.62, GOLD), (R * 0.45, BRZ_L)):
        d.ellipse([c - r, c - r, c + r, c + r], outline=col)
    for i in range(36):
        a = TAU * i / 36
        d.point((c + R * 0.93 * math.cos(a), c + R * 0.93 * S(a)), fill=GOLD)
    for i in range(6):  # chim bay nguoc chieu kim dong ho
        a = TAU * i / 6 - (glow_t or 0) * TAU / 6
        x, y = c + R * 0.74 * math.cos(a), c + R * 0.74 * S(a)
        tx, ty = -S(a), math.cos(a)
        d.line([(x - tx * R * 0.14, y - ty * R * 0.14), (x + tx * R * 0.1, y + ty * R * 0.1)], fill=GOLD, width=2)
        d.line([(x, y), (x + math.cos(a) * R * 0.1, y + S(a) * R * 0.1)], fill=TEAL_L, width=1)
        d.line([(x, y), (x - math.cos(a) * R * 0.1, y - S(a) * R * 0.1)], fill=TEAL_L, width=1)
    pts = []
    for i in range(28):
        a = TAU * i / 28 - math.pi / 2
        r = R * 0.44 if i % 2 == 0 else R * 0.17
        pts.append((c + r * math.cos(a), c + r * S(a)))
    d.polygon(pts, fill=(255, 226, 112, 255), outline=(176, 112, 24, 255))
    d.ellipse([c - R * 0.1, c - R * 0.1, c + R * 0.1, c + R * 0.1], fill=(255, 252, 224, 255))


def top_face(d, t, img):
    d.ellipse([0, 0, 47, 47], fill=(150, 104, 36, 255), outline=(255, 216, 96, 255), width=2)
    sun(d, 23.5, 21, t)


p.plane("than", (0, 13.95, 0), (11.2, 11.2), img_art(48, 48, top_face, True), facing="y")
# coc tren vanh mat trong
for x, z in ((4.4, 4.4), (-4.4, 4.4), (4.4, -4.4), (-4.4, -4.4)):
    block("than", (x, 14.2, z), (1.0, 0.8, 1.0), TEAL, lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill=TEAL), d.line([(0, 0), (W, 0)], fill=TEAL_L)))
# quai trong hai ben
for s in (1, -1):
    for c, sz in (((s * 6.2, 9.8, 0), (1.0, 0.7, 2.6)), ((s * 6.5, 8.6, 0), (0.7, 2.6, 0.9)), ((s * 5.9, 7.5, 0), (1.6, 0.7, 2.6))):
        block("than", c, sz, BRZ, bronze)

# ---------------- khuon mat ----------------
FZ = -5.8


def glow_face(d, t, img):
    d.rounded_rectangle([0, 0, 51, 33], radius=15, fill=(232, 184, 92, 255), outline=(255, 216, 96, 255), width=2)
    d.rounded_rectangle([4, 3, 47, 30], radius=12, fill=(244, 204, 120, 255))


p.plane("than", (0, 10.55, FZ - 0.02), (6.8, 4.5), img_art(52, 34, glow_face))


def emblem(d, t, img):
    d.ellipse([0, 0, 39, 39], fill=(28, 108, 96, 255), outline=(255, 216, 96, 255), width=2)
    sun(d, 19.5, 17, t)


p.plane("than", (0, 10.5, -FZ + 0.06), (5.6, 5.6), img_art(40, 40, emblem, True))
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.7, 11.0, FZ - 0.04), "than")
    p.plane(f"eye_{n}", (s * 1.7, 11.0, FZ - 0.08), (2.1, 2.4), eye("#14806c", "#70f8d0", "#38200c"), glow=True)
    p.bone(f"lid_{n}", (s * 1.7, 11.0, FZ - 0.1), "than")
    p.plane(f"lid_{n}", (s * 1.7, 11.0, FZ - 0.13), (2.2, 2.45), lid("#38200c"))
    p.plane("than", (s * 1.8, 12.45, FZ - 0.14), (1.9, 0.65), img_art(12, 4, lambda d, t, img, s=s: d.line(
        [(1, 3 if s < 0 else 1), (6, 0), (10, 1 if s < 0 else 3)], fill=(108, 64, 20, 255), width=2)))


def blush(d, t, img):
    d.ellipse([0, 0, 7, 4], fill=(240, 96, 72, 225))
    d.point((2, 1), fill=(255, 180, 160, 255))


for s in (1, -1):
    p.plane("than", (s * 2.85, 9.6, FZ - 0.07), (1.2, 0.85), img_art(8, 5, blush))
p.bone("mieng", (0, 9.55, FZ - 0.04), "than")
p.plane("mieng", (0, 9.55, FZ - 0.09), (2.0, 0.9), img_art(13, 6, lambda d, t, img: d.line([(1, 1), (4, 3), (8, 3), (11, 1)], fill=(56, 32, 12, 255), width=1)))
p.bone("float_mieng", (0, 9.45, FZ - 0.06), "than")
p.plane("float_mieng", (0, 9.4, FZ - 0.11), (2.1, 1.6), img_art(12, 9, lambda d, t, img: (
    d.chord([0, -4, 11, 8], 0, 180, fill=(108, 32, 32, 255), outline=(56, 32, 12, 255)), d.ellipse([3, 5, 8, 7], fill=(255, 128, 112, 255)))))


# ---------------- tua do treo quai ----------------
def tassel(d, t, img):
    sway = round(1.4 * S(TAU * t * 2))
    d.line([(6, 0), (6, 4)], fill=(255, 216, 96, 255))
    d.ellipse([4, 3, 8, 7], fill=(255, 216, 96, 255), outline=(176, 112, 24, 255))
    for i in range(-3, 4):
        d.line([(6 + i // 2, 7), (6 + i + sway, 18 - abs(i) // 2)], fill=(224, 48, 56, 255) if i % 2 else (255, 96, 88, 255))


for s in (1, -1):
    p.plane("than", (s * 6.6, 5.4, -0.4), (2.6, 4.0), img_art(13, 20, tassel, True))


# ---------------- dui danh trong ----------------
def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#7c3c1c")
    d.line([(0, 0), (0, H)], fill="#b06834")
    for y in range(3, H, 6):
        d.line([(0, y), (W, y)], fill="#ffd860")


def wrap(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#e03440")
    d.line([(0, 0), (W, 0)], fill="#ff7468")
    d.line([(0, H // 2), (W, H // 2)], fill="#ffd860")


HX, HY = 7.9, 11.0
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"arm_{n}", (s * HX, HY, -1.6), "bo")
    ang = (0, 0, s * 22.5)
    pv = (s * HX, HY, -1.6)
    block(b, (s * HX, HY + 2.0, -1.6), (0.75, 4.4, 0.75), "#7c3c1c", wood, rot=ang, pivot=pv)
    block(b, (s * HX, HY + 4.6, -1.6), (1.7, 1.7, 1.7), "#e03440", wrap, rot=ang, pivot=pv)
    block(b, (s * HX, HY - 0.1, -1.6), (1.8, 1.6, 1.7), BRZ_L, band("ring"))
    block(b, (s * (HX - 0.75), HY + 0.5, -1.9), (0.7, 0.8, 1.2), BRZ_L, bronze)


# ---------------- vong hao quang sau lung ----------------
def halo(d, t, img):
    c = 47.5
    for i in range(14):
        a = TAU * i / 14 - math.pi / 2 + t * TAU / 14
        for da, r, col in ((0, 47, (255, 224, 112, 255)), (TAU / 28, 41, (104, 216, 184, 230))):
            b = a + da
            d.polygon([(c + 36 * math.cos(b - 0.1), c + 36 * S(b - 0.1)), (c + r * math.cos(b), c + r * S(b)),
                       (c + 36 * math.cos(b + 0.1), c + 36 * S(b + 0.1))], fill=col)
    d.ellipse([c - 37, c - 37, c + 37, c + 37], outline=(255, 216, 96, 255), width=2)
    d.ellipse([c - 29, c - 29, c + 29, c + 29], outline=(240, 200, 104, 230), width=1)
    for i in range(24):
        a = TAU * i / 24 - t * TAU / 12
        x, y = c + 33 * math.cos(a), c + 33 * S(a)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], outline=(255, 232, 144, 255))


p.bone("float_hao", (0, 11.5, 6.6), "bo")
p.plane("float_hao", (0, 11.5, 6.8), (19, 19), img_art(96, 96, halo, True), glow=True)


# ---------------- may lanh do chan trong ----------------
MAY = (((0, 1.5, -5.6), (11.0, 4.4)), ((6.4, 1.2, -1.0), (7.0, 3.4)), ((-6.4, 1.0, 0.6), (7.6, 3.6)), ((0.6, 1.6, 6.2), (10.0, 4.0)))
for i, (c, sz) in enumerate(MAY):
    f = p.bone(f"float_may{i}", c, "root")
    p.plane(f, c, sz, cloud("#f8f4ff", "#c8c0f0", "#8474c4", 40, 18), glow=True)


# ---------------- chim Lac ----------------
def bird(flip):
    def fn(d, t, img):
        up = S(TAU * t * 4)
        body, edge = (232, 180, 72, 255), (124, 76, 20, 255)
        d.polygon([(14, 12), (13 - 3, 12 - 8 * up), (8, 11 - 9 * up), (19, 11)], fill=(104, 216, 184, 255), outline=edge)
        d.ellipse([11, 10, 22, 15], fill=body, outline=edge)
        d.line([(12, 12), (1, 10)], fill=body, width=2)
        d.line([(12, 13), (2, 15)], fill=(104, 216, 184, 255), width=2)
        d.line([(21, 11), (24, 8)], fill=body, width=2)
        d.ellipse([22, 5, 27, 9], fill=body, outline=edge)
        d.line([(27, 7), (33, 9)], fill=edge, width=1)
        d.line([(23, 5), (18, 2)], fill=(255, 224, 112, 255))
        d.line([(24, 5), (21, 1)], fill=(255, 224, 112, 255))
        d.point((25, 6), fill=(20, 12, 8, 255))
        d.polygon([(16, 12), (14, 12 + 8 * up), (11, 13 + 8 * up), (19, 13)], fill=(255, 224, 112, 255), outline=edge)
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


CH = (0, 17.6, 0)
for i in range(2):
    for suf, flip in (("a", False), ("b", True)):
        f = p.bone(f"float_chim{i}{suf}", CH, "root")
        p.plane(f, CH, (5.6, 3.8), img_art(35, 24, bird(flip), True), glow=True)


# ---------------- song am va hieu ung ----------------
def ripple(d, t, img):
    for i in range(3):
        u = (t * 4 + i / 3) % 1
        r = 8 + 23 * u
        d.ellipse([32 - r, 32 - r, 32 + r, 32 + r], outline=(255, 244, 176, int(255 * (1 - u))), width=2)


p.bone("float_song", (0, 14.4, 0), "bo")
p.plane("float_song", (0, 14.5, 0), (18, 18), img_art(64, 64, ripple, True), glow=True, facing="y")


def boom(d, t, img):
    for i in range(14):
        a = TAU * i / 14 + 0.22
        u = (t * 4 + (i % 2) / 2) % 1
        r = 36 + 7 * u
        d.line([(48 + r * math.cos(a), 48 + r * S(a)), (48 + (r + 5) * math.cos(a), 48 + (r + 5) * S(a))],
               fill=(255, 244, 170, 255) if i % 2 else (112, 232, 200, 255), width=2)


p.bone("float_boom", (0, 11, -2), "bo")
p.plane("float_boom", (0, 11, -3), (23, 23), img_art(96, 96, boom, True), glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 72, 104, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 40, 110, 255)), (0, (224, 244, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (-9.0, 17, -3), "root")
p.plane("float_tim", (-9.0, 17, -3), (4.4, 3.8), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-8.0, 15.5, -5), "root")
p.plane("float_zz", (-8.0, 15.5, -5), (4.8, 4.8), img_art(18, 18, zzz, True), glow=True)
for i, c in enumerate(((10.0, 4.6, -2), (-10.5, 7.0, 0), (6.5, 20.0, 2))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.8, 1.8), twinkle(("#fff2a8", "#b8ffe8", "#ffffff")[i]), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def orbit(anim, speed=1.0, lift=0.0):
    for i in range(2):
        for suf in ("a", "b"):
            def pos(k, i=i):
                a = TAU * (k * speed + i / 2)
                # the gioi: x = 10 cos, z = 7 sin (x ghi am)
                return (-10.0 * math.cos(a), lift + 0.9 * S(2 * a) - 1.2 * max(0.0, S(a)), 7.0 * S(a))

            def vis(k, i=i, suf=suf):
                a = TAU * (k * speed + i / 2)
                toward_right_of_image = S(a) > 0  # dao x/dt < 0 <=> chim bay ve -x (ben phai anh)
                return SHOW if (suf == "a") == toward_right_of_image else HIDE

            p.animate(anim, f"float_chim{i}{suf}", "position", pos)
            p.animate(anim, f"float_chim{i}{suf}", "scale", vis)


def strike(anim, side, fn):
    """fn(k): 0 = nghi, 1 = go xuong, -1 = vung cao."""
    s = 1 if side == "l" else -1
    p.animate(anim, f"arm_{side}", "rotation", lambda k: (0, 0, s * 22.5 * fn(k)))
    p.animate(anim, f"arm_{side}", "position", lambda k: (0, 0.5 * max(0.0, -fn(k)), 0))


def beats(n, phase=0.0):
    def fn(k):
        u = (k * n + phase) % 1
        return -1 if 0.3 < u < 0.55 else (1 if 0.55 <= u < 0.75 else 0)
    return fn


def thump(anim, n, amt=1.0):
    on = lambda k: (k * n) % 1 > 0.55 and (k * n) % 1 < 0.72
    p.animate(anim, "than", "scale", lambda k: (1 + 0.045 * amt, 1 - 0.05 * amt, 1 + 0.045 * amt) if on(k) else (1, 1 + 0.008 * S(TAU * k), 1))


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in ("root", "bo", "than", "body", "arm_l", "arm_r", "mieng"):
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    p.animate(anim, "float_mieng", "position", still)
    for name in ("float_hao", "float_song", "float_boom"):
        p.animate(anim, name, "position", still)
    p.animate(anim, "float_hao", "scale", lambda k: (1 + 0.02 * S(TAU * 2 * k),) * 3)
    for name in ("float_mieng", "float_tim", "float_zz", "float_song", "float_boom"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    for i in range(4):
        p.animate(anim, f"float_may{i}", "position", lambda k, i=i: (0.45 * S(TAU * (k + i / 4)), 0.2 * S(TAU * (2 * k + i / 4)), 0))
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.7 * S(TAU * (k + i / 3)), 0))
    p.animate(anim, "bo", "position", lambda k: (0, 0.4 * S(TAU * k), 0))
    orbit(anim)

# cho: tu go hai nhip thong tha, song am nho
strike("idle", "l", beats(2, 0.0))
strike("idle", "r", beats(2, 0.5))
thump("idle", 4, 0.5)
p.animate("idle", "float_song", "scale", lambda k: (0.75, 0.75, 0.75) if (k * 4) % 1 > 0.55 else HIDE)

# bay: nghieng nguoi ra truoc, go don dap, chim bay nhanh
p.animate("fly", "bo", "position", lambda k: (0, 1.4 + 1.0 * S(TAU * 2 * k), 0))
p.animate("fly", "bo", "rotation", lambda k: (22.5, 0, 0))
strike("fly", "l", beats(4, 0.0))
strike("fly", "r", beats(4, 0.5))
thump("fly", 8, 0.8)
p.animate("fly", "float_song", "scale", lambda k: SHOW)
orbit("fly", 2.0)

# vui: nhay len xoay mot vong, trong don hoi, song am bung
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.8)))
p.animate("happy", "bo", "position", lambda k: (0, 4.0 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.3) / 0.45)), 0))
strike("happy", "l", beats(6, 0.0))
strike("happy", "r", beats(6, 0.5))
thump("happy", 12)
p.animate("happy", "float_boom", "scale", pop(0.1, 0.94))
p.animate("happy", "float_song", "scale", pop(0.1, 0.94))
p.animate("happy", "float_tim", "scale", pop(0.2, 0.95))
p.animate("happy", "float_hao", "scale", lambda k: (1 + 0.14 * air(k),) * 3)
orbit("happy", 2.0, 1.0)
for n in ("l", "r"):
    p.animate("happy", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("happy", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("happy", "mieng", "scale", lambda k: HIDE)
p.animate("happy", "float_mieng", "scale", lambda k: SHOW)

# chao: giang cao ca hai dui roi go mot tieng BOONG
big = lambda k: -1 if 0.1 < k < 0.4 else (1 if 0.4 <= k < 0.58 else 0)
strike("greet", "l", big)
strike("greet", "r", big)
p.animate("greet", "bo", "position", lambda k: (0, 1.2 if 0.15 < k < 0.4 else 0, 0))
p.animate("greet", "than", "scale", lambda k: (1.14, 0.86, 1.14) if 0.4 <= k < 0.5 else ((0.95, 1.07, 0.95) if 0.5 <= k < 0.6 else SHOW))
for name in ("float_boom", "float_song"):
    p.animate("greet", name, "scale", pop(0.4, 0.85))
p.animate("greet", "float_hao", "scale", lambda k: (1.14,) * 3 if 0.4 <= k < 0.6 else SHOW)
p.animate("greet", "float_mieng", "scale", lambda k: SHOW if 0.4 <= k < 0.88 else HIDE)
p.animate("greet", "mieng", "scale", lambda k: HIDE if 0.4 <= k < 0.88 else SHOW)
for n in ("l", "r"):
    p.animate("greet", f"eye_{n}", "scale", lambda k: HIDE if 0.4 <= k < 0.8 else SHOW)
    p.animate("greet", f"lid_{n}", "scale", lambda k: SHOW if 0.4 <= k < 0.8 else HIDE)

# ngu: dui guc len mat trong, hao quang thu nho, chim dau tren vanh
p.animate("sleep", "bo", "position", lambda k: (0, -0.6 + 0.3 * S(TAU * k), 0))
p.animate("sleep", "than", "scale", lambda k: (1 + 0.015 * S(TAU * k), 1 - 0.02 * S(TAU * k), 1 + 0.015 * S(TAU * k)))
strike("sleep", "l", lambda k: 1)
strike("sleep", "r", lambda k: 1)
p.animate("sleep", "float_hao", "scale", lambda k: (0.82 + 0.02 * S(TAU * k),) * 3)
for i, x in enumerate((3.0, -3.0)):
    for suf in ("a", "b"):
        p.animate("sleep", f"float_chim{i}{suf}", "position", lambda k, x=x: (-x, -2.6, 1.0))
        p.animate("sleep", f"float_chim{i}{suf}", "scale", lambda k, i=i, suf=suf: SHOW if (suf == "a") == (i == 0) else HIDE)
for n in ("l", "r"):
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "rise", "comet"
p.save()

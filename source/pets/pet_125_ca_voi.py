"""Ca Voi Dao May (huyen thoai): ca voi troi xanh tham mot khoi lien, bung nhat co ranh, lung cong mot hon dao
ti hon (co, cay tron, can nha mai do), dau phun chum sao, vay va duoi vay, lo lung tren bien may.
Mat nam tren hai goc ma xoay 45 do nen nhin truoc va nhin ngang deu thay mat."""
import math
import random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle

p = Pet(125, "ca_voi", "Ca Voi Dao May", "[huyen thoai] thu",
        "Ca voi troi xanh tham cong dao nho co cay va nha mai do, phun chum sao, vay duoi vay vay tren bien may")

INK = "#0e1a48"
BLUES = ("#3c86dc", "#2e68c6", "#2450a8", "#1b388a", "#16286c")
BELLY, BELLY_M, BELLY_D = "#eafcff", "#c2ecfc", "#7cb4ea"
RIM = "#86d0f8"
GOLD, GOLD_L = "#ffd25a", "#fff4b4"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


# ---------------- da ca voi: to theo toa do that nen cac khoi lien thanh mot than ----------------
def mouth_y(z):
    return 9.7 + (-6 - z) * 0.13 if z < -6 else 9.7 + ((z + 6) / 2.4) ** 2 * 1.0


def belly_y(z):
    if z < -3.6:
        return mouth_y(z)
    if z < 0:
        u = (z + 3.6) / 3.6
        return 10.7 - 0.8 * u * u * (3 - 2 * u)
    return 9.9 + max(0.0, z - 1.5) * 0.36 + max(0.0, z - 6) * 0.12


_r = random.Random(125)
STARS = [(_r.uniform(-5.7, 5.7), _r.uniform(11.8, 15.8), _r.uniform(-6, 9), i) for i in range(46)]
# chom sao ve tren hai suon (z, y)
CHOM = ((-3.0, 13.9), (-1.7, 12.7), (-0.1, 13.3), (1.4, 12.2), (3.0, 13.1), (4.3, 12.6))


def seg_dist(px, py, a, b):
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    dx, dy = bx - ax, by - ay
    u = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - u * dx, py - ay - u * dy)


BAYER = ((0.1, 0.6), (0.85, 0.35))


def skin_color(x, y, z, face, i, j, t):
    side = face in ("east", "west")
    front = face == "north"
    yb = belly_y(z)
    if front and z < -7:  # mieng cuoi nhin tu truoc
        k = min(1.0, abs(x) / 3.7) ** 2
        line = 9.75 + 0.45 * k
        if abs(y - line) < 0.17:
            return INK
        yb = line
    elif z < -3.5 and face not in ("up", "down") and abs(y - mouth_y(z)) < 0.19:
        return INK
    if face == "down" or y < yb:
        g = (x * 0.95 + 20) % 1 if face in ("down", "north", "south") else ((yb - y) * 1.05 + 0.55) % 1
        if side:  # mat hong bi do bong: dung tong sang va ranh dam hon de khong ra mau xam
            g = ((yb - y) * 0.8 + 0.6) % 1
            return "#5494e4" if g < 0.24 else "#a8e0ff" if g < 0.4 else "#d4f6ff"
        if g < 0.27:
            return BELLY_D
        if g < 0.45:
            return BELLY_M
        return BELLY if y > yb - 2.6 else BELLY_M
    if face != "up":
        if y < yb + 0.3:
            return RIM
        if front and abs(z) > 7 and ((abs(x) - 2.65) / 0.75) ** 2 + ((y - 10.95) / 0.42) ** 2 < 1:
            return "#ff8cb4"
        if side:
            for q in CHOM:
                d = math.hypot(z - q[0], y - q[1])
                if d < 0.22:
                    return "#ffffff"
                if d < 0.45 and abs(z - q[0]) < 0.14 + 0.16 * S(TAU * (t + q[0] / 7)) ** 2 or \
                        d < 0.45 and abs(y - q[1]) < 0.14:
                    return GOLD_L
            for a, b in zip(CHOM, CHOM[1:]):
                if seg_dist(z, y, a, b) < 0.1:
                    return "#6cacf0"
    # sao li ti
    for sx, sy, sz, n in STARS:
        near = (abs(x - sx) < 0.17 and abs(z - sz) < 0.17) if face == "up" else \
            (abs(y - sy) < 0.17 and abs((z - sz) if side else (x - sx)) < 0.17)
        if near:
            return (("#ffffff", "#9cd8ff", "#6cacf0", "#4c8cdc")[(n + int(t * 4)) % 4])
    if face == "up":
        v = abs(x) / 5.6
        level = 3.7 - 2.4 * v ** 2
        if abs(((z * 0.55 + abs(x) * 0.35) % 2.2) - 1.1) < 0.12 and abs(x) > 2.2:
            level -= 1.2
    else:
        top = 15.9 - max(0.0, z - 3) * 0.12
        level = max(0.0, min(1.0, (y - yb - 0.2) / max(1.5, top - yb - 0.6))) * 3.6
    lo = int(level)
    if level - lo > BAYER[j % 2][i % 2]:
        lo += 1
    return BLUES[max(0, min(4, lo))]


def coat(c, size, face):
    (cx, cy, cz), (w, h, dp) = c, size

    def fn(d, t, W, H):
        for i in range(W):
            u = (i + 0.5) / W
            for j in range(H):
                v = (j + 0.5) / H
                if face == "north":
                    x, y, z = cx + w / 2 - u * w, cy + h / 2 - v * h, cz - dp / 2
                elif face == "south":
                    x, y, z = cx - w / 2 + u * w, cy + h / 2 - v * h, cz + dp / 2
                elif face == "east":
                    x, y, z = cx + w / 2, cy + h / 2 - v * h, cz + dp / 2 - u * dp
                elif face == "west":
                    x, y, z = cx - w / 2, cy + h / 2 - v * h, cz - dp / 2 + u * dp
                elif face == "up":
                    x, y, z = cx - w / 2 + u * w, cy + h / 2, cz - dp / 2 + v * dp
                else:
                    x, y, z = cx - w / 2 + u * w, cy - h / 2, cz + dp / 2 - v * dp
                d.point((i, j), fill=skin_color(x, y, z, face, i, j, t))
    return fn


def whale(bone, c, size):
    w, h, dp = size
    dims = {"north": (w, h), "south": (w, h), "east": (dp, h), "west": (dp, h), "up": (w, dp), "down": (w, dp)}
    art = {f: draw(max(3, round(a * 3.6)), max(3, round(b * 3.6)), coat(c, size, f), animated=True)
           for f, (a, b) in dims.items()}
    p.box(bone, c, size, BLUES[2], art=art)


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


# ---------------- than: cac khoi chong cheo cho tron ----------------
p.groups["body"]["origin"] = [0, 11, -2]
whale("body", (0, 11.0, -3.0), (10.0, 7.4, 9.0))
whale("body", (0, 10.8, -2.9), (11.4, 5.2, 7.4))
whale("body", (0, 11.05, -3.0), (8.6, 8.8, 8.4))
whale("body", (0, 11.1, -2.8), (7.6, 9.4, 7.8))
whale("body", (0, 10.95, -7.75), (8.6, 7.2, 0.9))
whale("body", (0, 10.7, -8.1), (7.4, 6.4, 1.4))
whale("body", (0, 10.55, -9.1), (5.2, 4.4, 0.9))
whale("body", (0, 11.2, 2.4), (8.4, 6.6, 3.2))
whale("body", (0, 11.25, 2.1), (6.0, 8.0, 3.0))
# cuong duoi thon dan va vong len
TAIL = (((0, 11.55, 4.9), (6.2, 5.4, 2.6)), ((0, 12.2, 6.9), (4.4, 4.0, 2.4)),
        ((0, 13.1, 8.6), (3.0, 3.0, 2.2)), ((0, 14.1, 9.9), (2.2, 2.5, 1.8)))
for i, (c, sz) in enumerate(TAIL):
    p.bone(f"tail{i}", c, "body")
    whale(f"tail{i}", c, sz)


# ---------------- thuy duoi: hai thuy xoe chu V, nhin ngang hien thanh mai cheo vong len ----------------
def lobe_skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BLUES[1])
    for x in range(2, W, 4):
        d.line([(x, 1), (x + 1, H)], fill=BLUES[2])
    d.line([(0, 0), (W, 0)], fill=RIM)


def fluke(flip):
    def fn(d, t, img):
        pts = [(1, 3), (9, 1), (19, 3), (27, 8), (31, 17), (32, 24), (26, 19), (19, 16), (12, 17), (6, 19), (1, 17)]
        d.polygon(pts, fill=rgba(BLUES[1]), outline=rgba(INK))
        d.line([(2, 4), (10, 2), (19, 4), (26, 9), (30, 17)], fill=rgba(RIM), width=2)
        for q in ((28, 17), (21, 13), (13, 14), (5, 15)):
            d.line([(3, 8), q], fill=rgba(BLUES[3]))
        for x, y in ((10, 7), (17, 10), (23, 11), (8, 12)):
            d.point((x, y), fill=(255, 255, 255, 255))
        d.line([(6, 18), (12, 16), (19, 15), (26, 18), (31, 23)], fill=rgba(GOLD))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


FL = (0, 14.7, 10.7)
p.bone("tail4", FL, "body")
whale("tail4", (0, 14.75, 10.9), (2.0, 1.9, 1.8))
for s in (1, -1):
    kw = {"rot": (0, 0, s * 45), "pivot": FL}
    for dx, dz, w, h, dp in ((1.9, 0.5, 2.8, 1.3, 2.4), (3.9, 1.2, 2.0, 1.0, 2.2), (5.2, 2.2, 1.2, 0.7, 1.6)):
        block("tail4", (s * dx, FL[1], FL[2] + dz), (w, h, dp), BLUES[1], lobe_skin, **kw)
    p.plane("tail4", (s * 3.5, FL[1] + 0.67, FL[2] + 1.45), (7.0, 5.6), img_art(34, 27, fluke(s < 0)), facing="y", **kw)


# ---------------- mat: ma xoay 45 do ----------------
def cheek(d, t, W, H):
    for y in range(H):
        d.line([(0, y), (W, y)], fill=BLUES[2 if y < H * 0.3 else 1])
        if y > H * 0.72:
            for x in range(y % 2, W, 2):
                d.point((x, y), fill=BLUES[0])
    for x, y in ((2, 2), (W - 3, H // 3), (3, H - 4)):
        if 0 <= x < W and 0 <= y < H:
            d.point((x, y), fill="#9cd8ff")


def rimmed(base):
    """Mat co vien sang de noi tren da xanh tham."""
    def art(t):
        img = Image.new("RGBA", (15, 16))
        img.alpha_composite(base(t), (2, 2))
        a = img.getchannel("A").load()
        out = img.copy()
        for x in range(15):
            for y in range(16):
                if not a[x, y] and any(0 <= x + i < 15 and 0 <= y + j < 16 and a[x + i, y + j]
                                       for i in (-1, 0, 1) for j in (-1, 0, 1)):
                    out.putpixel((x, y), rgba("#d4f4ff"))
        return out
    return art


def brow(d, t, img):
    d.arc([1, 1, 14, 9], 200, 340, fill=rgba(RIM), width=2)


for s, n in ((1, "l"), (-1, "r")):
    rot = (0, -s * 45, 0)
    c = (s * 4.3, 11.85, -7.25)
    nx, nz = s * 0.7071, -0.7071
    block("body", c, (3.5, 3.9, 1.2), BLUES[1], cheek, rot=rot)
    at = lambda dist, y, c=c, nx=nx, nz=nz: (c[0] + nx * dist, y, c[2] + nz * dist)
    p.bone(f"eye_{n}", at(0.65, 11.8), "body")
    p.plane(f"eye_{n}", at(0.65, 11.8), (3.35, 3.6), rimmed(eye("#1c74dc", "#90ecff", INK)), rot=rot, pivot=at(0.65, 11.8), glow=True)
    p.bone(f"lid_{n}", at(0.69, 11.8), "body")
    p.plane(f"lid_{n}", at(0.69, 11.8), (3.1, 3.4), lid("#e4f8ff"), rot=rot, pivot=at(0.69, 11.8))
    p.plane("body", at(0.66, 13.9), (2.4, 0.8), img_art(16, 6, brow), rot=rot, pivot=at(0.66, 13.9))


# ---------------- vay nguc ----------------
def finskin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BLUES[0])
    d.line([(0, 0), (W, 0)], fill="#c4ecff")
    for i in range(W * H // 28):
        x, y = (i * 7 + 2) % max(1, W), 2 + (i * 5) % max(1, H - 3)
        d.point((x, y), fill=RIM if i % 3 else "#ffffff")


def flipper(flip):
    """Vay nguc nhon vuot ra sau (nhin tu tren): anh x = tu goc ra dau vay, anh y = tu truoc ra sau."""
    def fn(d, t, img):
        lead = [(0, 1), (6, 1), (12, 3), (19, 8), (25, 14), (29, 20), (32, 27)]
        trail = [(28, 25), (22, 21), (15, 18), (8, 17), (0, 18)]
        d.polygon(lead + trail, fill=rgba(BLUES[0]), outline=rgba(INK))
        d.line([(x, y + 1) for x, y in lead[:-1]], fill=rgba("#d4f4ff"), width=2)
        d.line([(1, 16), (9, 15), (16, 16), (23, 20), (29, 25)], fill=rgba(BLUES[2]), width=2)
        for q in ((13, 14), (20, 17), (26, 23)):
            d.line([(2, 9), q], fill=rgba(BLUES[1]))
        for x, y in ((9, 6), (15, 9), (20, 13), (25, 19), (7, 11)):
            d.point((x, y), fill=(255, 255, 255, 255))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


for s, n in ((1, "l"), (-1, "r")):
    pv = (s * 5.3, 9.6, -2.4)
    b = p.bone(f"wing_{n}", pv, "body")
    kw = {"rot": (0, 0, -s * 45), "pivot": pv}
    for dx, z, w, h, dp in ((1.2, -2.3, 2.4, 0.9, 2.4), (3.0, -1.45, 1.8, 0.7, 1.9), (4.4, -0.6, 1.3, 0.5, 1.2)):
        block(b, (pv[0] + s * dx, pv[1], z), (w, h, dp), BLUES[0], finskin, **kw)
    p.plane(b, (pv[0] + s * 3.2, pv[1] + 0.47, -1.3), (6.6, 5.6), img_art(33, 28, flipper(s < 0)), facing="y", **kw)


# ---------------- dao tren lung ----------------
def grass(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#62c450")
    for i in range(W * H // 6):
        x, y = (i * i * 7 + i * 13 + 1) % max(1, W), (i * 11 + 3) % max(1, H)
        d.point((x, y), fill=("#8ce064", "#44a044", "#8ce064", "#62c450")[i % 4])
    for i in range(W * H // 70):
        x, y = (i * 17 + 4) % max(1, W - 1), (i * i * 5 + 7) % max(1, H - 1)
        d.point((x, y), fill=("#ffffff", "#ffd23c", "#ff8cb4")[i % 3])


def soil(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#9c6a44")
    for i in range(W * H // 5):
        x, y = (i * 11 + i * i) % max(1, W), (i * 7 + 2) % max(1, H)
        d.point((x, y), fill="#7a4c30" if i % 3 else "#c09060")
    d.line([(0, 0), (W, 0)], fill="#62c450")
    for x in range(0, W, 3):
        d.line([(x, 0), (x, 1 + (x % 2))], fill="#62c450")


def rock(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#a4b0c4")
    d.line([(0, 0), (W, 0)], fill="#e4ecf8")
    d.line([(0, H - 1), (W, H - 1)], fill="#6c7894")


block("body", (0, 15.85, -0.7), (7.6, 0.8, 5.6), "#62c450", soil, up=grass)
block("body", (0, 15.87, -0.7), (6.0, 0.8, 7.2), "#62c450", soil, up=grass)
block("body", (0.2, 15.2, 2.8), (4.4, 0.7, 1.6), "#9c6a44", soil)
block("body", (-1.3, 16.55, 0.4), (4.4, 0.7, 4.0), "#62c450", soil, up=grass)
for x, y, z, w in ((3.1, 16.5, 1.2, 0.9), (-2.9, 16.45, -3.2, 0.8), (2.5, 16.45, 2.1, 0.6)):
    block("body", (x, y, z), (w, w * 0.8, w), "#a4b0c4", rock)


# can nha
def wall(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#fff0d4")
    d.line([(0, 0), (W, 0)], fill="#c88c60")
    d.line([(0, H - 1), (W, H - 1)], fill="#c4a07c")
    for x in (0, W - 1):
        d.line([(x, 0), (x, H)], fill="#a06c48")


def facade(d, t, W, H):
    wall(d, t, W, H)
    g = 0.5 + 0.5 * S(TAU * t)
    lit = (255, int(196 + 50 * g), 80)
    if W >= 8 and H >= 6:
        d.rectangle([2, H - 7, 5, H - 1], fill="#8c4c30", outline="#5c2c18")
        d.point((4, H - 4), fill=GOLD_L)
        d.rectangle([W - 6, 2, W - 3, 5], fill=lit, outline="#8c4c30")


facade.animated = True


def sidewall(d, t, W, H):
    wall(d, t, W, H)
    g = 0.5 + 0.5 * S(TAU * t + 1)
    if W >= 8 and H >= 6:
        x = W // 2 - 2
        d.rectangle([x, 2, x + 3, 5], fill=(255, int(196 + 50 * g), 80), outline="#8c4c30")
        d.line([(x + 2, 2), (x + 2, 5)], fill="#8c4c30")


sidewall.animated = True


def roof(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#e4503c")
    for y in range(2, H, 3):
        d.line([(0, y), (W, y)], fill="#ac2c2c")
    for x in range(1, W, 4):
        d.line([(x, 0), (x, H)], fill="#c83c30")
    d.line([(0, 0), (W, 0)], fill="#ff8c6c")


def gable(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#fff0d4")
    d.line([(0, 0), (W, 0)], fill="#ff8c6c")


HX, HZ = -1.55, 0.5
hw, hh, hd = 2.9, 2.2, 3.0
px4 = lambda a, b: (round(a * 4.5), round(b * 4.5))
p.box("body", (HX, 18.0, HZ), (hw, hh, hd), "#fff0d4", art={
    "north": draw(*px4(hw, hh), facade, animated=True), "south": draw(*px4(hw, hh), sidewall, animated=True),
    "east": draw(*px4(hd, hh), sidewall, animated=True), "west": draw(*px4(hd, hh), sidewall, animated=True),
    "up": draw(*px4(hw, hd), wall), "down": draw(*px4(hw, hd), wall)})
block("body", (HX, 19.35, HZ), (3.8, 0.6, 3.6), "#e4503c", roof)
block("body", (HX, 19.93, HZ), (2.7, 0.6, 3.7), "#e4503c", roof)
block("body", (HX, 20.48, HZ), (1.5, 0.55, 3.8), "#e4503c", roof)
block("body", (HX - 0.9, 20.7, HZ + 0.9), (0.65, 1.3, 0.65), "#a4b0c4", rock)


# cay tron
def bark(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c5a34")
    for x in range(1, W, 2):
        d.line([(x, 0), (x, H)], fill="#6c4028")
    d.line([(0, 0), (0, H)], fill="#b07c48")


def leaves(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#3ca85c")
    for i in range(W * H // 4):
        x, y = (i * i * 3 + i * 13 + 1) % max(1, W), (i * 7 + 2) % max(1, H)
        col = ("#2c8450", "#6cd068", "#3ca85c") if y > H // 3 else ("#6cd068", "#a4ec80", "#3ca85c")
        d.line([(x, y), (x + 1, y)], fill=col[i % 3])
    for i in range(W * H // 45):
        x, y = (i * 23 + 3) % max(1, W - 2), (i * 11 + 4) % max(1, H - 2)
        d.rectangle([x, y, x + 1, y + 1], fill="#ff6c88")
        d.point((x, y), fill="#ffd0dc")


TX, TZ = 2.15, -2.1
block("body", (TX, 17.3, TZ), (0.75, 2.2, 0.75), "#8c5a34", bark)
block("body", (TX, 19.4, TZ), (3.4, 2.2, 2.6), "#3ca85c", leaves)
block("body", (TX, 19.4, TZ), (2.6, 2.3, 3.4), "#3ca85c", leaves)
block("body", (TX, 20.0, TZ), (2.4, 2.4, 2.4), "#3ca85c", leaves)


def flowers(d, t, img):
    sw = round(S(TAU * t))
    for i, (x, h) in enumerate(((3, 7), (8, 10), (13, 6), (18, 9))):
        d.line([(x, 13), (x + sw, 13 - h)], fill=rgba("#3c9444"))
        col = ("#ffffff", "#ff8cb4", "#ffd23c", "#c49cff")[i]
        d.ellipse([x + sw - 2, 11 - h, x + sw + 2, 15 - h], fill=rgba(col))
        d.point((x + sw, 13 - h), fill=rgba("#f4a020"))
    for x in range(1, 21, 2):
        d.line([(x, 13), (x + 1, 10)], fill=rgba("#62c450"))


p.plane("body", (1.2, 16.8, -4.25), (3.2, 2.1), img_art(22, 14, flowers, True))


def fence(d, t, img):
    for y in (4, 8):
        d.line([(0, y), (img.width, y)], fill=rgba("#e8c49c"))
    for x in range(1, img.width, 5):
        d.rectangle([x, 2, x + 1, 11], fill=rgba("#fff0d4"), outline=rgba("#b08058"))


for s in (1, -1):
    p.plane("body", (s * 3.75, 16.85, 0.2), (4.4, 1.3), img_art(31, 12, fence), facing="x")


def vines(d, t, img):
    sw = S(TAU * t)
    for i, (x, h) in enumerate(((3, 9), (10, 14), (19, 7), (27, 12))):
        d.line([(x, 0), (x + 1, h * 0.5), (x + sw, h)], fill=rgba("#3c9444"))
        for y in range(2, h, 4):
            d.point((x + 2, y), fill=rgba("#8ce064"))
            d.point((x - 1, y + 2), fill=rgba("#62c450"))
        d.point((x + sw, h), fill=rgba("#ff8cb4"))


for s in (1, -1):
    p.plane("body", (s * 5.08, 14.3, -1.4), (5.0, 2.4), img_art(32, 16, vines, True), facing="x")


# ---------------- tia phun sao ----------------
def star(d, x, y, r, col, a0=0.0):
    pts = []
    for i in range(10):
        a = a0 - TAU / 4 + TAU * i / 10
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * S(a)))
    d.polygon(pts, fill=rgba(col), outline=rgba("#c4801c" if col == GOLD else "#4c8cd8"))


def spout(d, t, img):
    W, H = img.size
    wob = S(TAU * t * 2)
    cx = W / 2
    d.polygon([(cx - 3, H - 1), (cx + 3, H - 1), (cx + 1.5 + wob, H - 15), (cx - 1.5 + wob, H - 15)], fill=(132, 214, 255, 240))
    d.line([(cx, H - 1), (cx + wob, H - 17)], fill=(240, 252, 255, 255), width=2)
    for s in (1, -1):
        pts = [(cx + wob, H - 15), (cx + s * 4, H - 22 - wob * s), (cx + s * 9, H - 21), (cx + s * 12, H - 15)]
        d.line(pts, fill=(132, 214, 255, 255), width=3, joint="curve")
        d.line(pts, fill=(240, 252, 255, 255), width=1)
    star(d, cx + wob, 8 - wob, 7.5, GOLD, 0.25 * wob)
    d.ellipse([cx + wob - 1.5, 6 - wob, cx + wob + 1.5, 9 - wob], fill=rgba(GOLD_L))
    for i, (col, r) in enumerate((("#ffffff", 3.6), (GOLD, 4.2), ("#a8ecff", 3.4), (GOLD, 3.6))):
        u = (t + i / 4) % 1
        s = -1 if i % 2 else 1
        x = cx + s * (7 + 6 * u + (i // 2) * 1.5)
        y = 8 + 20 * u * u + (i // 2) * 4
        star(d, x, y, r * (1 - 0.35 * u), col, u * 2 * s)
    for i in range(7):
        u = (t * 2 + i * 0.618) % 1
        x, y = cx + (i - 3) * 4.4, 4 + 22 * u + abs(i - 3)
        d.point((x, y), fill=(255, 255, 255, 255))


SP = (0, 15.7, -5.9)
p.bone("float_phun", SP, "body")
p.plane("float_phun", (0, 19.9, -5.9), (7.8, 8.6), img_art(36, 40, spout, True), glow=True)
p.plane("float_phun", (0, 19.9, -5.9), (5.6, 8.6), img_art(36, 40, spout, True), facing="x", glow=True)


# ---------------- bien may ----------------
def puff(seed, fill, shade, line):
    def fn(d, t, img):
        W, H = img.size
        k = S(TAU * (t + seed / 5))
        blobs = ((0.2, 0.66, 0.22), (0.4, 0.46 + 0.03 * k, 0.3), (0.64, 0.5 - 0.03 * k, 0.27), (0.82, 0.68, 0.2), (0.52, 0.7, 0.28))
        if seed % 2:
            blobs = tuple((1 - x, y, r) for x, y, r in blobs)
        for grow, col in ((1.4, line), (0, fill)):
            for x, y, r in blobs:
                rr = r * H + grow
                d.ellipse([x * W - rr, y * H - rr, x * W + rr, y * H + rr], fill=rgba(col))
        # day may toi nhe va mot net cuon
        for x in range(W):
            for y in range(int(H * 0.72), H):
                if img.getpixel((x, y)) == rgba(fill):
                    img.putpixel((x, y), rgba(shade))
        cx = W * (0.62 if seed % 2 == 0 else 0.34)
        d.arc([cx - 6, H * 0.36, cx + 6, H * 0.36 + 11], 150, 70, fill=rgba(shade), width=2)
    return fn


WHITE = ("#ffffff", "#d4e8fc", "#86a8dc")
PINKC = ("#fff0f8", "#ecd0f0", "#a890d0")
BLUEC = ("#cce2fc", "#a8c6f4", "#6488cc")
p.bone("float_may", (0, 2.5, 0), "root")
for i, (x, y, z, w, h, col) in enumerate((
        (-4.6, 2.9, -6.0, 8.6, 4.4, WHITE), (4.8, 2.4, -5.2, 8.0, 4.0, PINKC), (0.4, 1.8, -7.6, 7.0, 3.4, BLUEC),
        (0, 2.8, 1.0, 11.0, 5.0, BLUEC), (-4.8, 2.5, 7.4, 7.6, 3.8, PINKC), (4.4, 3.0, 8.4, 8.6, 4.4, WHITE))):
    p.plane("float_may", (x, y, z), (w, h), img_art(round(w * 5), round(h * 5), puff(i, *col), True), glow=True)
for i, (x, z, w, col) in enumerate(((-6.0, -2.4, 8.4, BLUEC), (6.0, -1.8, 9.0, WHITE), (-5.6, 4.6, 8.0, WHITE),
                                    (5.6, 5.0, 7.4, PINKC))):
    p.plane("float_may", (x, 2.6 + 0.3 * (i % 2), z), (w, 4.2), img_art(round(w * 5), 21, puff(i + 1, *col), True), facing="x", glow=True)


# ---------------- sao bay quanh ----------------
def bigstar(col, phase):
    def fn(d, t, img):
        k = S(TAU * (t + phase))
        star(d, 8, 8, 6.2 + 1.3 * k, col, 0.3 * k)
        d.point((7, 6), fill=(255, 255, 255, 255))
        d.point((8, 6), fill=(255, 255, 255, 255))
    return fn


p.bone("spin", (0, 8, 0), "root")
for i, (col, y) in enumerate(((GOLD, 8.5), ("#a8ecff", 6.2), (GOLD, 7.0), ("#ffd0e8", 9.4))):
    a = TAU * i / 4 + 0.6
    c = (11.2 * math.cos(a), y, 11.2 * S(a) + 0.5)
    f = p.bone(f"float_quanh{i}", c, "spin")
    p.plane(f, c, (2.2, 2.2), img_art(17, 17, bigstar(col, i / 4), True), glow=True)
for i, c in enumerate(((-9.0, 19.0, -3), (8.4, 21.5, 4), (8.8, 15.5, -7), (-7.0, 20.0, 8))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.9, 1.9), twinkle((GOLD_L, "#c8f4ff")[i % 2]), glow=True)


# ---------------- hieu ung theo trang thai ----------------
def burst(d, t, img):
    """Phao hoa sao khi vui."""
    W, H = img.size
    cx, cy = W / 2, H / 2
    for i in range(14):
        u = (t * 2 + i * 0.618) % 1
        a = TAU * i / 14
        r = 14 + 28 * u
        x, y = cx + r * math.cos(a), cy + r * S(a) * 0.9
        star(d, x, y, 5.5 - 2.5 * u, (GOLD, "#ffffff", "#a8ecff", "#ffd0e8")[i % 4], u * 3)
        d.line([(cx + (r - 9) * math.cos(a), cy + (r - 9) * S(a) * 0.9), (cx + (r - 5) * math.cos(a), cy + (r - 5) * S(a) * 0.9)],
               fill=(255, 244, 180, 220))


p.bone("float_no", (0, 22.5, -4), "root")
p.plane("float_no", (0, 22.5, -4), (15, 13), img_art(96, 84, burst, True), glow=True)
p.plane("float_no", (0, 22.5, -4), (13, 13), img_art(84, 84, burst, True), facing="x", glow=True)


def heart(d, t, img):
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if c == "o" else (255, 92, 136, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (24, 40, 116, 255)), (0, (255, 255, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (-9.0, 20.0, -9), "root")
p.plane("float_tim", (-9.0, 20.0, -9), (4.6, 4.0), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-7.0, 20.5, -10), "root")
p.plane("float_zz", (-7.0, 20.5, -10), (5.0, 5.0), img_art(18, 18, zzz, True), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def swim(anim, beat, amp):
    """Duoi quat len xuong kieu ca voi: tung dot dich len xuong, lech pha."""
    for i, f in enumerate((0.2, 0.5, 0.85, 1.15, 1.4)):
        p.animate(anim, f"tail{i}", "rotation", still)
        p.animate(anim, f"tail{i}", "position", lambda k, i=i, f=f: (0, amp * f * S(TAU * beat * k - 0.45 * i), 0))


def flap(anim, beat):
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"wing_{n}", "position", still)
        p.animate(anim, f"wing_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * round(S(TAU * beat * k - 0.5))))


for anim, (beat, amp) in {"idle": (1, 0.6), "fly": (2, 1.0), "happy": (3, 1.1), "greet": (2, 0.7), "sleep": (1, 0.22)}.items():
    p.animate(anim, "root", "rotation", still)
    p.animate(anim, "root", "position", still)
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "body", "position", lambda k, a=amp: (0, 0.9 * min(1.0, a) * S(TAU * k), 0))
    swim(anim, beat, amp)
    flap(anim, beat)
    p.animate(anim, "float_may", "position", lambda k: (0, 0.35 * S(TAU * k - 1.4), 0))
    p.animate(anim, "float_phun", "position", still)
    for name in ("float_phun", "float_no", "float_tim", "float_zz"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    for name in ("float_no", "float_tim", "float_zz"):
        p.animate(anim, name, "position", still)
    p.animate(anim, "spin", "rotation", lambda k, v=2 if anim == "happy" else 1: (0, 360 * v * k, 0))
    for i in range(4):
        p.animate(anim, f"float_quanh{i}", "position", lambda k, i=i: (0, 0.8 * S(TAU * (2 * k + i / 4)), 0))
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.7 * S(TAU * (k + i / 4)), 0))


def jet(a, b, top=1.0):
    """Tia phun moc len tu lo tho roi xep xuong."""
    def fn(k):
        v = max(0.0, min(1.0, (k - a) / 0.1, (b - k) / 0.1))
        return (top * v, top * v, top * v) if v > 0 else HIDE
    return fn


# cho: dap duoi nhe, chop mat, phun chum sao
p.animate("idle", "float_phun", "scale", jet(0.48, 0.92))
blink("idle", lambda k: 0.18 < k < 0.22 or 0.62 < k < 0.66)
# bay: nhap nho, vay quat manh, thinh thoang phun tia nho
p.animate("fly", "body", "position", lambda k: (0, 1.0 + 1.2 * S(TAU * k), 0))
p.animate("fly", "float_may", "position", lambda k: (0, -0.6 + 0.3 * S(TAU * 2 * k), 0))
p.animate("fly", "float_phun", "scale", jet(0.3, 0.7, 0.7))
blink("fly", lambda k: 0.8 < k < 0.84)
# vui: lao vot len khoi may, chia mom len troi, phun pho sao
jump = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.8)))
p.animate("happy", "body", "position", lambda k: (0, 5.0 * jump(k), 0))
p.animate("happy", "body", "rotation", lambda k: (-22.5 if 0.16 < k < 0.5 else 22.5 if 0.68 < k < 0.82 else 0, 0, 0))
p.animate("happy", "float_phun", "scale", jet(0.34, 0.94, 1.25))
p.animate("happy", "float_phun", "position", still)
p.animate("happy", "float_no", "scale", pop(0.38, 0.95))
p.animate("happy", "float_no", "position", lambda k: (0, 7.0 * jump(k), 0))
p.animate("happy", "float_tim", "scale", pop(0.12, 0.6))
p.animate("happy", "float_tim", "position", lambda k: (0, 4.0 * jump(k), 0))
blink("happy", lambda k: 0.22 < k < 0.8)
# chao: gio vay trai vay vay, nhay mat phai, phun sao va tim
hi = lambda k: 0.1 < k < 0.9
p.animate("greet", "wing_l", "rotation", lambda k: (0, 0, (45, 67.5)[int(k * 12) % 2]) if hi(k) else (0, 0, 0))
p.animate("greet", "wing_l", "position", lambda k: (-0.3, 0.3, 0) if hi(k) else (0, 0, 0))
p.animate("greet", "body", "position", lambda k: (0, 0.9 * S(TAU * k) + 1.0 * win(k, 0.15, 0.85), 0))
wink = lambda k: 0.3 < k < 0.72
p.animate("greet", "eye_r", "scale", lambda k: HIDE if wink(k) else SHOW)
p.animate("greet", "lid_r", "scale", lambda k: SHOW if wink(k) else HIDE)
p.animate("greet", "eye_l", "scale", lambda k: SHOW)
p.animate("greet", "lid_l", "scale", lambda k: HIDE)
p.animate("greet", "float_phun", "scale", jet(0.4, 0.92))
p.animate("greet", "float_tim", "scale", pop(0.15, 0.85))
# ngu: ha xuong nam tren may, nham mat
p.animate("sleep", "body", "position", lambda k: (0, -2.0 + 0.3 * S(TAU * k), 0))
p.animate("sleep", "float_may", "position", lambda k: (0, 0.25 * S(TAU * k), 0))
for n in ("l", "r"):
    p.animate("sleep", f"wing_{n}", "rotation", still)
blink("sleep", lambda k: True)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "position", lambda k: (0, 0.5 * S(TAU * k), 0))

p.spawn_style, p.despawn_style = "rise", "pop"
p.save()

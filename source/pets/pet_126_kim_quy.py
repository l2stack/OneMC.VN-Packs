"""Kim Quy Ho Guom (huyen thoai): rua than vang mai vom, long may bac dai, cong guom Thuan Thien chuoi ngoc
phat sang; boi tren mat ho co sen no, phia sau la Thap Rua ti hon."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from art import eye, lid, twinkle
from fx import rising

p = Pet(126, "kim_quy", "Kim Quy Ho Guom", "[huyen thoai] thu",
        "Rua than vang cong guom chuoi ngoc tren ho sen truoc Thap Rua: guom bay len toa sang, nhay khoi ho tung nuoc; ngu thi rut dau vao mai")

INK = "#3a2008"
SKIN, SKIN_L, SKIN_D = (196, 190, 98), (230, 222, 140), (132, 128, 58)
BELLY, BELLY_D = (255, 232, 172), (222, 174, 96)
GOLD, GOLD_L, GOLD_D, GOLD_X = (242, 180, 40), (255, 230, 124), (176, 112, 20), (112, 62, 12)
JADE, JADE_L, JADE_D = (44, 176, 128), (164, 244, 204), (16, 108, 84)


def a_(c, a=255):
    return c[:3] + (a,)


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


# ---------------- to mau theo toa do the gioi (van mai lien mach qua nhieu khoi) ----------------
def solid(bone, c, sz, fn, dens=3, animated=False, glow=False):
    """fn(x, y, z, face, t, u, v) -> mau; u, v = 0..1 tren mat."""
    lo = [c[i] - sz[i] / 2 for i in range(3)]
    hi = [c[i] + sz[i] / 2 for i in range(3)]

    def face(name):
        du, dv = {"north": (0, 1), "south": (0, 1), "east": (2, 1), "west": (2, 1), "up": (0, 2), "down": (0, 2)}[name]
        w, h = max(3, round(sz[du] * dens)), max(3, round(sz[dv] * dens))

        def art(t):
            img = Image.new("RGBA", (w, h))
            px = img.load()
            for j in range(h):
                v = (j + 0.5) / h
                for i in range(w):
                    u = (i + 0.5) / w
                    ax = lambda k, s: lo[k] + (hi[k] - lo[k]) * s
                    if name == "north":
                        q = (ax(0, 1 - u), ax(1, 1 - v), lo[2])
                    elif name == "south":
                        q = (ax(0, u), ax(1, 1 - v), hi[2])
                    elif name == "east":
                        q = (hi[0], ax(1, 1 - v), ax(2, 1 - u))
                    elif name == "west":
                        q = (lo[0], ax(1, 1 - v), ax(2, u))
                    elif name == "up":
                        q = (ax(0, u), hi[1], ax(2, v))
                    else:
                        q = (ax(0, u), lo[1], ax(2, 1 - v))
                    col = fn(q[0], q[1], q[2], name, t, u, v)
                    px[i, j] = a_(col, col[3] if len(col) > 3 else 255)
            return img
        art.animated = animated
        return art

    p.box(bone, c, sz, "#f0b428", art={f: face(f) for f in ("north", "south", "east", "west", "up", "down")}, glow=glow)


# ---------------- mai rua ----------------
CZ = 1.2
SEEDS = [(0, 11.2, -1.4), (0, 11.4, 1.3), (0, 10.9, 4.0),
         (0, 8.6, -3.9), (0, 7.6, 6.3)]
for s in (1, -1):
    SEEDS += [(s * 3.5, 9.6, -2.3), (s * 4.0, 9.7, 0.3), (s * 3.9, 9.5, 2.9), (s * 3.2, 9.0, 5.1),
              (s * 5.3, 6.6, -1.2), (s * 5.3, 6.6, 1.9), (s * 5.0, 6.5, 4.6), (s * 3.5, 6.6, -3.9), (s * 2.6, 6.6, 6.4)]


def scute(x, y, z, face, t, u, v):
    d = sorted((math.dist((x, y, z), q), i) for i, q in enumerate(SEEDS))
    d1, gap = d[0][0], d[1][0] - d[0][0]
    h = (y - 5.4) / 6.0
    base = mix(GOLD_D, GOLD, h * 2.2)
    if gap < 0.34:
        col = GOLD_X
    elif gap < 0.72:
        col = mix(base, GOLD_L, 0.75)
    else:
        col = mix(base, GOLD_L, 0.25 * h)
        if int(d1 * 1.5) % 2:
            col = mix(col, GOLD_D, 0.22)
        if d1 < 0.55:
            col = mix(GOLD_L, (255, 252, 220), 0.3)
    if face == "up" and gap >= 0.34:
        col = mix(col, (255, 244, 180), 0.1)
    shine = abs((x * 0.7 + y + z * 0.5) - (t * 40 - 8))
    if shine < 1.4:
        col = mix(col, (255, 255, 232), 0.55 * (1 - shine / 1.4))
    return col


def marginal(x, y, z, face, t, u, v):
    a = math.atan2(z - CZ, x) / TAU * 18
    f = a % 1
    top = (y - 4.3) / 1.4
    if face == "up":
        col = mix(GOLD, GOLD_L, 0.45)
        if f < 0.14 or f > 0.86:
            col = GOLD_D
        return col
    if face == "down":
        return mix(BELLY_D, GOLD_D, 0.5)
    col = mix(GOLD_D, GOLD_L, top * 1.1)
    if f < 0.1 or f > 0.9:
        col = GOLD_X
    elif abs(f - 0.5) < 0.2 and 0.22 < top < 0.66:
        col = JADE_L if (int(a) + int(t * 6)) % 6 == 0 else JADE if abs(f - 0.5) < 0.12 else JADE_D
    if top > 0.82:
        col = (255, 240, 164)
    elif top < 0.14:
        col = GOLD_X
    return col


def belly(x, y, z, face, t, u, v):
    col = mix(BELLY_D, BELLY, (y - 3.2) / 1.2)
    if face == "down":
        col = BELLY if int((z + 20) / 2) % 2 else mix(BELLY, BELLY_D, 0.35)
        if abs(x) < 0.3 or (z % 2) < 0.34:
            col = BELLY_D
        return col
    k = (z if face in ("east", "west") else x) % 1.8
    if k < 0.34:
        col = BELLY_D
    return col


p.bone("bo", (0, 1.0, 0), "root")
p.bone("than", (0, 5.0, CZ), "bo")


def dome(y, h, w, dp, fn, notch, animated=True, dz=0.0):
    """Tang mai tron: hai khoi bat cheo."""
    solid("than", (0, y, CZ + dz), (w, h, dp - notch), fn, animated=animated)
    solid("than", (0, y - 0.015, CZ + dz), (w - notch, h - 0.03, dp), fn, animated=animated)


dome(3.95, 1.1, 8.8, 9.2, belly, 1.8, False)
dome(5.0, 1.4, 11.8, 12.0, marginal, 2.8)
dome(6.5, 1.7, 10.6, 10.6, scute, 2.6)
dome(8.1, 1.6, 9.2, 9.2, scute, 2.6)
dome(9.45, 1.2, 7.4, 7.4, scute, 2.2)
dome(10.4, 0.8, 5.0, 5.2, scute, 1.6)
solid("than", (0, 11.0, CZ), (2.6, 0.5, 3.0), scute, animated=True)


# ---------------- de guom: dai sen vang tren dinh mai ----------------
def petals(cols, edge, n=5):
    def fn(d, t, img):
        W, H = img.size
        for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)):
            k = (i - (n - 1) / 2) / ((n - 1) / 2)
            tx, ty = W / 2 + k * (W / 2 - 2), 1 + abs(k) * H * 0.35
            bx = W / 2 + k * W * 0.16
            half = W * 0.15
            pts = [(bx - half * 0.6, H - 1), (bx - half + k * 2, H * 0.6), (tx, ty), (bx + half + k * 2, H * 0.6), (bx + half * 0.6, H - 1)]
            d.polygon(pts, fill=a_(cols[abs(i - (n - 1) // 2) % 2]), outline=a_(edge))
            d.line([(bx, H - 3), ((bx + tx) / 2, (H + ty) / 2)], fill=a_(cols[2]))
    return fn


CRADLE = img_art(30, 16, petals((GOLD_L, GOLD, (255, 252, 224)), GOLD_X))
p.plane("than", (0, 11.85, 0.35), (4.2, 2.2), CRADLE, glow=True)
p.plane("than", (0, 11.85, 2.05), (4.2, 2.2), CRADLE, glow=True)
for s in (1, -1):
    p.plane("than", (s * 1.35, 11.8, CZ), (2.4, 2.0), img_art(18, 14, petals((GOLD_L, GOLD, (255, 252, 224)), GOLD_X, 3)), facing="x", glow=True)

# ---------------- guom Thuan Thien ----------------
GZ = CZ
p.bone("spin_kiem", (0, 15.5, GZ), "than")


def blade(x, y, z, face, t, u, v):
    col = mix((128, 224, 236), (236, 255, 255), 1 - abs(u - 0.5) * 2.2)
    if abs(u - 0.5) < 0.12:
        col = (255, 255, 255)
    if u < 0.14 or u > 0.86:
        col = (60, 160, 196)
    if face in ("north", "south") and 0.3 < u < 0.7 and (y * 1.4) % 2 < 0.55 and 12.4 < y < 16.2:
        col = GOLD
    s = abs(y - (10 + ((t * 2) % 1) * 9))
    if s < 0.8:
        col = mix(col, (255, 255, 255), 1 - s / 0.8)
    return col


solid("spin_kiem", (0, 14.4, GZ), (1.3, 5.6, 0.45), blade, dens=4, animated=True, glow=True)
solid("spin_kiem", (0, 11.25, GZ), (0.7, 0.8, 0.4), blade, dens=4, animated=True, glow=True)


def jade(x, y, z, face, t, u, v):
    col = mix(JADE_D, JADE_L, 1 - (u + v) * 0.62)
    if (y * 2.2 + (x + z) * 0.9) % 1.2 < 0.3:
        col = mix(col, JADE_D, 0.55)
    if u < 0.34 and v < 0.34:
        col = (232, 255, 244)
    return col


def gild(x, y, z, face, t, u, v):
    col = mix(GOLD_L, GOLD_D, v * 0.9 + u * 0.25)
    if abs(x) < 0.45 and face in ("north", "south"):
        col = JADE_L if abs(x) < 0.2 else JADE
    if abs((u + v) - ((t * 2) % 1) * 3) < 0.2:
        col = (255, 255, 236)
    return col


solid("spin_kiem", (0, 17.45, GZ), (3.0, 0.6, 0.9), gild, dens=4, animated=True)
for s in (1, -1):
    solid("spin_kiem", (s * 1.75, 17.2, GZ), (0.55, 0.7, 0.7), gild, dens=4, animated=True)
solid("spin_kiem", (0, 18.75, GZ), (0.85, 2.0, 0.85), jade, dens=5)
solid("spin_kiem", (0, 17.95, GZ), (1.15, 0.4, 1.15), gild, dens=4, animated=True)
solid("spin_kiem", (0, 19.95, GZ), (1.45, 0.45, 1.45), gild, dens=4, animated=True)
solid("spin_kiem", (0, 20.65, GZ), (1.1, 1.0, 1.1), jade, dens=5)


def tassel(d, t, img):
    sw = 2.2 * S(TAU * t)
    d.line([(3, 0), (8, 4), (9 + sw * 0.4, 10)], fill=a_((200, 40, 40)), width=1)
    d.ellipse([7 + sw * 0.4, 9, 11 + sw * 0.4, 13], fill=a_(GOLD_L), outline=a_(GOLD_X))
    for i in range(5):
        x = 7 + i + sw * 0.4
        d.line([(x, 13), (x + (i - 2) * 0.7 + sw * 0.7, 23 - (i % 2) * 2)], fill=a_((232, 56, 48) if i % 2 else (176, 24, 36)))


p.plane("spin_kiem", (1.35, 19.05, GZ), (2.0, 3.6), img_art(14, 24, tassel, True))


def aura(d, t, img):
    W, H = img.size
    c = W / 2
    for gx, al in ((11, 45), (8, 70), (5, 100)):
        k = gx + 0.8 * S(TAU * t * 2)
        for side in (-1, 1):
            d.polygon([(c + side * 3.4, 4), (c + side * k * 0.75, H * 0.3), (c + side * k, H * 0.62), (c + side * 3.4, H - 5)], fill=(150, 240, 255, al))
    for i in range(7):
        u = (t + i * 0.143) % 1
        x, y = c + (5 + (i * 3) % 6) * (1 if i % 2 else -1), H - 6 - u * (H - 12)
        r = 1 + 1.2 * S(math.pi * u)
        d.line([(x - r, y), (x + r, y)], fill=(240, 255, 255, 255))
        d.line([(x, y - r), (x, y + r)], fill=(240, 255, 255, 255))


p.plane("spin_kiem", (0, 14.3, GZ), (6.0, 7.0), img_art(30, 36, aura, True), glow=True)
p.plane("spin_kiem", (0, 14.3, GZ), (5.0, 7.0), img_art(26, 36, aura, True), facing="x", glow=True)


# ---------------- co va dau ----------------
HY, HZ = 9.7, -6.4
p.bone("head", (0, 7.4, -4.0), "than")


def skin_col(x, y, z):
    col = mix(SKIN_D, SKIN_L, (y - 6.0) / 7.0)
    n = math.sin(x * 4.1 + z * 2.3) * math.sin(y * 3.7 - z * 3.1)
    if n > 0.55:
        col = mix(col, SKIN_D, 0.55)
    elif n < -0.68:
        col = mix(col, SKIN_L, 0.55)
    return col


def neck(x, y, z, face, t, u, v):
    if y < 7.0 or (face == "down"):
        return mix(BELLY_D, BELLY, 0.8 if (z * 1.6) % 1 > 0.3 else 0.1)
    col = skin_col(x, y, z)
    if (z + y * 0.5) % 1.1 < 0.28:
        col = mix(col, SKIN_D, 0.6)
    return col


def headskin(x, y, z, face, t, u, v):
    col = skin_col(x, y, z)
    if face == "north":
        col = mix(SKIN, SKIN_L, 0.3 + (y - 8) * 0.18)
        if y > HY + 1.9 and abs(x) > 0.9:
            col = mix(col, SKIN_D, 0.3)
    if y < 8.4 and face != "up":
        col = mix(BELLY, BELLY_D, 0.15 if (x * 1.5) % 1 > 0.2 else 0.7)
    if face == "up" and abs(x) < 0.5:
        col = mix(GOLD_L, GOLD, (z * 1.3) % 1)
    if face in ("east", "west"):
        dd = math.dist((y, z), (HY + 0.1, HZ + 0.7))
        if dd < 1.25:
            col = GOLD_X if dd > 0.95 else GOLD_L if dd > 0.62 else JADE_D if dd > 0.45 else JADE_L
        elif y > HY + 1.55:
            col = GOLD if (z * 1.4 + y) % 1.1 > 0.3 else GOLD_D
        elif y > 8.4 and (int(y * 1.6) + int((z + 20) * 1.6)) % 2 == 0 and z > HZ:
            col = mix(col, SKIN_D, 0.45)
    if face == "south" and y > 8.4:
        if abs(x) < 0.45:
            col = GOLD if (y * 1.5) % 1 > 0.3 else GOLD_D
        elif (abs(x) + y * 0.9) % 1.2 < 0.3:
            col = mix(col, SKIN_D, 0.6)
    if face in ("south", "up") and math.dist((x, y, z), (0, HY + 2.2, HZ + 1.8)) < 1.3:
        col = GOLD_L if math.dist((x, y, z), (0, HY + 2.2, HZ + 1.8)) < 0.7 else GOLD_D
    return col


solid("head", (0, 7.55, -4.4), (3.8, 3.2, 2.6), neck)
solid("head", (0, 8.4, -5.5), (3.4, 2.6, 2.0), neck)
solid("head", (0, HY, HZ), (5.4, 4.6, 4.4), headskin, dens=4)
solid("head", (0, HY + 0.1, HZ + 0.1), (4.4, 5.6, 3.8), headskin, dens=4)
solid("head", (0, HY - 0.5, HZ + 0.15), (6.4, 3.0, 3.4), headskin, dens=4)
FZ = HZ - 2.2


def muzzle(x, y, z, face, t, u, v):
    col = mix((214, 178, 84), (250, 226, 140), (y - 7.6) / 1.6)
    if v < 0.16 and face != "down":
        col = (255, 240, 170)
    if v > 0.82:
        col = mix(col, GOLD_D, 0.5)
    return col


solid("head", (0, 8.35, FZ - 0.45), (3.6, 1.6, 1.1), muzzle, dens=4)
solid("head", (0, 9.05, FZ - 0.35), (2.4, 0.6, 0.9), muzzle, dens=4)


def mouth(d, t, img):
    for x in (6, 13):
        d.rectangle([x, 1, x + 1, 2], fill=a_(GOLD_X))
    d.line([(2, 6), (5, 8), (8, 9), (11, 9), (14, 8), (17, 6)], fill=a_(GOLD_X), width=1)


p.bone("mieng", (0, 8.4, FZ - 1.03), "head")
p.plane("mieng", (0, 8.45, FZ - 1.03), (3.4, 2.0), img_art(20, 12, mouth))


def mouth_open(d, t, img):
    for x in (6, 13):
        d.rectangle([x, 1, x + 1, 2], fill=a_(GOLD_X))
    d.chord([4, 2, 15, 11], 0, 180, fill=a_((140, 40, 48)), outline=a_(GOLD_X))
    d.ellipse([7, 8, 12, 10], fill=a_((255, 128, 128)))


p.bone("float_mieng", (0, 8.4, FZ - 1.08), "head")
p.plane("float_mieng", (0, 8.45, FZ - 1.08), (3.4, 2.0), img_art(20, 12, mouth_open))

# mat
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.45, 10.35, FZ - 0.05), "head")
    p.plane(f"eye_{n}", (s * 1.45, 10.35, FZ - 0.07), (1.7, 1.85), eye("#a85a08", "#ffd040", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.45, 10.35, FZ - 0.09), "head")
    p.plane(f"lid_{n}", (s * 1.45, 10.35, FZ - 0.11), (1.8, 1.95), lid(INK))


def blush(d, t, img):
    d.ellipse([0, 0, 8, 4], fill=(246, 124, 84, 215))
    d.point((2, 1), fill=(255, 216, 196, 255))


for s in (1, -1):
    p.plane("head", (s * 2.2, 9.15, FZ - 0.06), (1.1, 0.65), img_art(9, 5, blush))


def mark(d, t, img):
    k = abs(S(TAU * t))
    d.ellipse([2, 2, 10, 10], fill=a_(GOLD), outline=a_(GOLD_X))
    d.polygon([(6, 2), (9, 6), (6, 10), (3, 6)], fill=a_(mix(JADE, JADE_L, k)), outline=a_(JADE_D))
    d.point((5, 5), fill=(255, 255, 255, 255))
    for x, y in ((0, 6), (12, 6), (6, 0)):
        d.point((x, y), fill=a_(GOLD_L, int(255 * k)))


p.plane("head", (0, 11.75, FZ + 0.22), (1.5, 1.5), img_art(13, 13, mark, True), glow=True)


def brow(flip):
    """Long may bac rat dai: vat ngang tren mat roi ru xuong ngoai hai ma (ve cho ben trai anh)."""
    def fn(d, t, img):
        sw = 1.4 * S(TAU * t)
        line, fill, hi = (138, 112, 84), (246, 242, 228), (255, 255, 255)
        outer = [(39, 7), (34, 2), (25, 0), (16, 2), (9, 7), (5 - sw * 0.3, 15), (4 - sw * 0.7, 25), (1 - sw, 37),
                 (8 - sw * 0.7, 31), (10 - sw * 0.4, 22), (12, 16), (13 - sw * 0.5, 24), (16 - sw * 0.5, 17), (18, 11),
                 (25, 7), (32, 7), (37, 10)]
        d.polygon(outer, fill=a_(fill), outline=a_(line))
        d.line([(36, 6), (30, 3), (20, 3), (12, 8), (8 - sw * 0.3, 18), (6 - sw * 0.8, 29)], fill=a_(hi), width=1)
        d.line([(32, 5), (22, 6), (15, 11), (13 - sw * 0.4, 19)], fill=a_((210, 198, 170)), width=1)
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return fn


# anh nhin tu truoc: +x nam ben trai anh
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"may_{n}", (s * 1.0, 11.8, FZ - 0.14), "head")
    p.plane(b, (s * 2.95, 10.0, FZ - 0.16), (5.0, 4.9), img_art(40, 39, brow(s < 0), True))


def brow_side(d, t, img):
    """Long may vat nguoc ra sau (truoc mat nam ben phai anh)."""
    sw = 1.3 * S(TAU * t)
    d.polygon([(33, 5), (27, 1), (18, 1), (10, 4), (5, 10), (3 + sw * 0.5, 17), (0 + sw, 25), (8 + sw * 0.7, 19), (11 + sw * 0.3, 12),
               (12 + sw * 0.6, 18), (16 + sw * 0.4, 10), (23, 6), (29, 7), (33, 9)], fill=a_((246, 242, 228)), outline=a_((138, 112, 84)))
    d.line([(31, 5), (22, 3), (13, 6), (7, 12), (4 + sw * 0.7, 20)], fill=(255, 255, 255, 255))


for s, n in ((1, "l"), (-1, "r")):
    p.plane(f"may_{n}", (s * 3.3, 10.5, FZ + 2.0), (4.4, 3.4), img_art(34, 26, brow_side, True), facing="x")


def beard(d, t, img):
    sw = 1.5 * S(TAU * (t + 0.25))
    line, fill = (146, 122, 96), (240, 236, 222)
    d.polygon([(2, 0), (18, 0), (17, 7), (14 + sw * 0.5, 13), (13 + sw, 21), (10 + sw * 0.7, 15), (8 + sw, 18), (6 + sw * 0.4, 11), (3, 7)], fill=a_(fill), outline=a_(line))
    for x in (6, 10, 14):
        d.line([(x, 2), (x + sw * 0.5 - (x - 10) * 0.2, 11)], fill=a_((206, 196, 172)))


p.plane("head", (0, 6.5, FZ - 0.85), (2.4, 2.6), img_art(21, 23, beard, True))


# ---------------- chan va duoi ----------------
def limb(x, y, z, face, t, u, v):
    col = skin_col(x, y + 3.0, z)
    row, k = int((y + 10) * 1.9), (x + z) * 1.5
    if (k + row * 0.5) % 1 < 0.28 or (y * 1.9 + 19) % 1 < 0.22:
        col = mix(col, SKIN_D, 0.65)
    return col


def anklet(x, y, z, face, t, u, v):
    col = mix(GOLD_L, GOLD_D, v)
    if (x + z) % 1.3 < 0.45 and 0.2 < v < 0.8:
        col = JADE_L if v < 0.5 else JADE
    return col


def foot(x, y, z, face, t, u, v):
    col = skin_col(x, y + 4.0, z)
    if face == "up" and (x * 1.6) % 1 < 0.25:
        col = mix(col, SKIN_D, 0.6)
    if face != "up" and v > 0.66:
        col = SKIN_D
    return col


def claws(d, t, img):
    W, H = img.size
    for x in (1, 8, 15):
        d.polygon([(x, 0), (x + 5, 0), (x + 4, 4), (x + 2, H - 1), (x + 1, 4)], fill=a_((255, 238, 180)), outline=a_(GOLD_X))


CLAW = img_art(21, 8, claws)
for s, n in ((1, "l"), (-1, "r")):
    for kind, z, dz, x in (("paw", -2.8, -0.8, 5.1), ("leg", 5.0, 0.3, 5.0)):
        b = p.bone(f"{kind}_{n}", (s * 4.2, 4.6, z), "than")
        solid(b, (s * x, 3.6, z + dz * 0.4), (2.6, 2.4, 2.8), limb)
        solid(b, (s * (x + 0.15), 2.75, z + dz * 0.6), (2.9, 0.55, 3.1), anklet, dens=4)
        solid(b, (s * (x + 0.3), 1.85, z + dz), (3.0, 1.3, 3.5), foot)
        p.plane(b, (s * (x + 0.3), 1.6, z + dz - 1.78), (2.8, 1.1), CLAW)
p.bone("tail", (0, 4.6, 6.8), "than")
solid("tail", (0, 4.3, 7.5), (2.0, 1.4, 1.8), limb)
solid("tail", (0, 4.1, 8.7), (1.1, 0.9, 1.2), limb)


solid("tail", (0, 4.0, 9.6), (0.6, 0.55, 0.8), gild, dens=5, animated=True)

# ---------------- ho Guom ----------------
def lake(d, t, img):
    W = img.size[0]
    c = W / 2 - 0.5
    d.ellipse([1, 1, W - 2, W - 2], fill=(36, 128, 134, 235), outline=(172, 238, 220, 255))
    d.ellipse([7, 7, W - 8, W - 8], fill=(46, 148, 146, 240))
    d.ellipse([20, 20, W - 21, W - 21], fill=(70, 168, 150, 245))
    for i in range(3):
        u = (t + i / 3) % 1
        r = 18 + 28 * u
        for a0 in range(0, 360, 60):
            d.arc([c - r, c - r, c + r, c + r], a0 + i * 23, a0 + i * 23 + 34, fill=(202, 250, 232, int(255 * (1 - u * 0.7))), width=2)
    for i in range(12):
        a = TAU * i / 12 + 0.2
        r = 30 + (i * 7) % 17
        x, y = c + r * math.cos(a), c + r * S(a)
        k = 1 + 2.5 * abs(S(math.pi * (t + i * 0.37)))
        d.line([(x - k, y), (x + k, y)], fill=(255, 226, 120, 255))
    # la sen
    for x, y, r, ang in ((15, 30, 8, 30), (82, 66, 9, 200), (26, 80, 7, 300), (80, 27, 6, 120), (48, 89, 5, 250), (12, 58, 4, 80)):
        d.pieslice([x - r, y - r, x + r, y + r], ang + 25, ang + 355, fill=(84, 168, 72, 255), outline=(36, 96, 52, 255))
        for k in range(1, 6):
            a = math.radians(ang + 25 + k * 55)
            d.line([(x, y), (x + (r - 2) * math.cos(a), y + (r - 2) * S(a))], fill=(148, 212, 104, 255))


p.plane("root", (0, 0.45, 0), (22, 22), img_art(96, 96, lake, True), facing="y")


def lotus(x, z, sc, bud=False):
    def fn(d, t, img):
        W, H = img.size
        pink, pink_l, edge = (246, 128, 168), (255, 196, 214), (170, 48, 104)
        if bud:
            d.line([(W / 2, H), (W / 2, H - 9)], fill=a_((64, 136, 60)), width=2)
            d.polygon([(W / 2, 3), (W / 2 + 7, 12), (W / 2 + 4, H - 8), (W / 2 - 4, H - 8), (W / 2 - 7, 12)], fill=a_(pink), outline=a_(edge))
            d.polygon([(W / 2, 4), (W / 2 + 3, 12), (W / 2, H - 9), (W / 2 - 3, 12)], fill=a_(pink_l))
        else:
            petals((pink_l, pink, (255, 236, 242)), edge)(d, t, img)
            d.ellipse([W / 2 - 4, H - 8, W / 2 + 4, H - 3], fill=a_((255, 214, 64)), outline=a_((180, 120, 20)))
    art = img_art(24, 18, fn)
    w, h = 3.4 * sc, 2.55 * sc
    p.plane("root", (x, 0.45 + h / 2, z), (w, h), art, glow=True)
    p.plane("root", (x, 0.45 + h / 2, z), (w, h), art, facing="x", glow=True)


lotus(-8.0, -4.6, 1.0)
lotus(8.3, -3.6, 0.85, True)
lotus(-6.6, 7.0, 0.8, True)
lotus(1.6, 9.7, 0.7)

# ---------------- Thap Rua ----------------
TX, TZ = 8.5, 4.4
STONE, STONE_D, STONE_L = (214, 200, 164), (150, 134, 108), (244, 234, 200)


def stone(kind):
    def fn(x, y, z, face, t, u, v):
        col = mix(STONE_D, STONE_L, 0.55 + 0.45 * (0.5 - v))
        if (int(y * 3.1) + int((x + z) * 1.7)) % 5 == 0:
            col = mix(col, STONE_D, 0.45)
        if face == "up":
            return mix(STONE, (110, 150, 84), 0.4 if (x * 2 + z * 3) % 3 < 1 else 0)
        if v < 0.14:
            return STONE_L
        if v > 0.88:
            return STONE_D
        n = {3: 3, 2: 2, 1: 1}[kind]
        f = (u * n) % 1
        dx = (f - 0.5) / 0.32
        top = 0.3 + 0.2 * dx * dx
        if abs(dx) < 1 and top < v < 0.82:
            col = (255, 220, 112) if (kind == 1 or (int(u * n) == n // 2 and t % 1 < 0.75)) else (72, 56, 52)
        elif abs(dx) < 1.25 and top - 0.1 < v < 0.82:
            col = STONE_D
        return col
    return fn


def isle(x, y, z, face, t, u, v):
    if face == "up":
        return (104, 160, 76) if (x * 2.3 + z * 3.1) % 2 < 1.3 else (138, 188, 90)
    col = (124, 112, 96) if (int(x * 2) + int(z * 2) + int(y * 3)) % 3 else (156, 142, 118)
    return (92, 148, 72) if v < 0.3 else col


def roof(x, y, z, face, t, u, v):
    col = (156, 92, 68) if ((x + z) * 2.6) % 1 < 0.6 else (108, 60, 52)
    if face != "up" and v > 0.6:
        col = GOLD
    return col


def tower(y, sz, fn, **kw):
    k = 1.16
    solid("root", (TX, 1.4 + (y - 1.4) * k, TZ), (sz[0], sz[1] * k, sz[2]), fn, **kw)


solid("root", (TX, 0.95, TZ), (4.6, 1.0, 3.8), isle)
solid("root", (TX, 0.93, TZ), (3.6, 0.96, 4.6), isle)
tower(3.0, (3.4, 3.1, 2.6), stone(3), dens=5, animated=True)
tower(4.75, (3.9, 0.4, 3.1), stone(3), dens=4)
tower(6.1, (2.7, 2.3, 2.1), stone(2), dens=5, animated=True)
tower(7.45, (3.1, 0.4, 2.5), stone(2), dens=4)
tower(8.5, (1.9, 1.7, 1.5), stone(1), dens=5)
tower(9.55, (2.6, 0.4, 2.1), roof, dens=5)
tower(9.95, (1.6, 0.4, 1.3), roof, dens=5)
tower(10.45, (0.45, 0.6, 0.45), gild, animated=True)


def eaves(d, t, img):
    d.polygon([(0, 1), (5, 6), (16, 3), (27, 6), (31, 1), (28, 9), (4, 9)], fill=a_((132, 74, 60)), outline=a_((84, 44, 40)))
    d.line([(4, 9), (28, 9)], fill=a_(GOLD))
    d.ellipse([14, 0, 18, 4], fill=a_(GOLD_L), outline=a_(GOLD_X))


p.plane("root", (TX, 11.32, TZ - 1.08), (3.6, 1.2), img_art(32, 11, eaves))
p.plane("root", (TX, 11.32, TZ + 1.08), (3.6, 1.2), img_art(32, 11, eaves))


# ---------------- hieu ung ----------------
def rays(d, t, img):
    W = img.size[0]
    c = W / 2 - 0.5
    for i in range(12):
        a = TAU * (i + t * 2) / 12
        r = c * (0.98 if i % 2 else 0.74)
        d.polygon([(c + 6 * math.cos(a - 0.45), c + 6 * S(a - 0.45)), (c + r * math.cos(a), c + r * S(a)), (c + 6 * math.cos(a + 0.45), c + 6 * S(a + 0.45))], fill=(255, 222, 96, 150))
    d.ellipse([c - 8, c - 8, c + 8, c + 8], fill=(255, 246, 180, 120))
    d.ellipse([c - 12, c - 12, c + 12, c + 12], outline=(255, 236, 140, 210), width=1)


p.bone("float_hao", (0, 17.6, GZ + 0.7), "than")
p.plane("float_hao", (0, 17.6, GZ + 0.7), (8.6, 8.6), img_art(56, 56, rays, True), glow=True)


def burst(d, t, img):
    W = img.size[0]
    c = W / 2 - 0.5
    for i in range(16):
        a = TAU * (i + t) / 16
        r = c * (1.0 if i % 2 else 0.72)
        d.polygon([(c + 27 * math.cos(a - 0.13), c + 27 * S(a - 0.13)), (c + r * math.cos(a), c + r * S(a)), (c + 27 * math.cos(a + 0.13), c + 27 * S(a + 0.13))], fill=(255, 216, 84, 170))
    for rr, col, w in ((0.6, (255, 244, 170, 255), 2), (0.74, (120, 240, 210, 255), 1)):
        r = c * rr
        for a0 in range(0, 360, 30):
            d.arc([c - r, c - r, c + r, c + r], a0 + t * 60, a0 + t * 60 + 18, fill=col, width=w)


p.bone("float_no", (0, 13.0, 6.6), "root")
p.plane("float_no", (0, 13.0, 6.6), (22, 22), img_art(96, 96, burst, True), glow=True)


def splash(d, t, img):
    """Cot nuoc tung len hai ben."""
    W, H = img.size
    for side in (-1, 1):
        for i, (off, ht) in enumerate(((22, 40), (31, 30), (40, 20))):
            x = W / 2 + side * off
            h = ht * (0.8 + 0.2 * S(TAU * (t * 2 + i / 3)))
            d.polygon([(x - 6, H - 2), (x - 2 + side * 2, H - h * 0.65), (x + side * 7, H - h), (x + 3 + side * 2, H - h * 0.6), (x + 6, H - 2)], fill=(120, 218, 224, 230), outline=(36, 128, 150, 255))
            d.line([(x, H - 4), (x + side * 2, H - h * 0.6), (x + side * 6, H - h + 2)], fill=(232, 255, 252, 255), width=2)
    for i in range(18):
        u = (t * 2 + i * 0.137) % 1
        side = -1 if i % 2 else 1
        x = W / 2 + side * (14 + 32 * u + (i % 3) * 3)
        y = H - 8 - (H - 16) * S(math.pi * u * 0.85) + (i % 4) * 2
        r = 2.8 - 1.4 * u
        d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 252, 250, 255), outline=(44, 140, 160, 255))


p.bone("float_toe", (0, 0.6, -5.5), "root")
p.plane("float_toe", (0, 3.6, -5.6), (19, 6.2), img_art(100, 40, splash, True), glow=True)
p.bone("float_toe2", (0, 0.6, 4.0), "root")
p.plane("float_toe2", (0, 3.6, 7.6), (19, 6.2), img_art(100, 40, splash, True), glow=True)


def wake(d, t, img):
    W, H = img.size
    for side in (-1, 1):
        for i in range(4):
            u = (t * 2 + i / 4) % 1
            x = W / 2 + side * (13 + 12 * u)
            y = 6 + u * (H - 16)
            d.arc([x - 7, y - 3, x + 7, y + 7], 190 if side < 0 else 250, 290 if side < 0 else 350, fill=(232, 255, 252, int(255 * (1 - u * 0.6))), width=2)
            d.ellipse([x + side * 5 - 1, y - 3, x + side * 5 + 1, y - 1], fill=(240, 255, 255, int(255 * (1 - u))))


p.bone("float_song", (0, 1.0, 1.0), "root")
p.plane("float_song", (0, 1.0, 1.0), (20, 20), img_art(64, 64, wake, True), facing="y", glow=True)


def pillar(d, t, img):
    W, H = img.size
    for half, al in ((11, 60), (7, 100), (3, 170)):
        d.polygon([(W / 2 - half * 0.5, H - 1), (W / 2 - half, 0), (W / 2 + half, 0), (W / 2 + half * 0.5, H - 1)], fill=(255, 240, 150, al))
    for i in range(9):
        u = (t * 2 + i * 0.111) % 1
        x, y = W / 2 + ((i * 5) % 17 - 8), H - u * (H - 4) - 2
        d.line([(x - 2, y), (x + 2, y)], fill=(255, 255, 230, 255))
        d.line([(x, y - 2), (x, y + 2)], fill=(255, 255, 230, 255))


p.bone("float_cot", (0, 12.0, GZ + 0.4), "root")
p.plane("float_cot", (0, 19.0, GZ + 0.45), (6.4, 14), img_art(30, 64, pillar, True), glow=True)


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
        for off, col in ((1, (40, 30, 90, 255)), (0, (255, 248, 214, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


p.bone("float_tim", (-8.4, 13.4, -2.0), "root")
p.plane("float_tim", (-8.4, 13.4, -2.0), (3.8, 3.3), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-8.8, 14.0, -1.0), "root")
p.plane("float_zz", (-8.8, 14.0, -1.0), (4.2, 4.2), img_art(18, 18, zzz, True), glow=True)

for i, c in enumerate(((-8.0, 15.0, 0), (7.2, 16.5, -2), (-5.0, 20.0, 3))):
    f = p.bone(f"float_sao{i}", c, "root")
    p.plane(f, c, (1.6, 1.6), twinkle(("#ffe47c", "#ffffff", "#9cf4d0")[i]), glow=True)

rising(p, 8, ["#ffd44c", "#fff2a8", "#7ce8c0"], 9.0, 1.4, 11.0, 0.55)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.1, (b - k) / 0.1))


BONES = ("root", "bo", "than", "body", "head", "paw_l", "paw_r", "leg_l", "leg_r", "tail", "spin_kiem", "mieng",
         "may_l", "may_r")
EXTRA = ("float_no", "float_toe", "float_toe2", "float_song", "float_cot", "float_tim", "float_zz", "float_mieng")


def blink(anim, on):
    for n in ("l", "r"):
        p.animate(anim, f"eye_{n}", "scale", lambda k: HIDE if on(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k: SHOW if on(k) else HIDE)


def talk(anim, on):
    p.animate(anim, "float_mieng", "scale", lambda k: SHOW if on(k) else HIDE)
    p.animate(anim, "mieng", "scale", lambda k: HIDE if on(k) else SHOW)


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in EXTRA:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "float_mieng", "position", still)
    p.animate(anim, "float_hao", "position", still)
    p.animate(anim, "float_hao", "scale", lambda k: (0.9 + 0.1 * S(TAU * 2 * k),) * 3)
    p.animate(anim, "bo", "position", lambda k: (0, 0.35 * S(TAU * k), 0))
    p.animate(anim, "spin_kiem", "position", lambda k: (0, 0.35 * S(TAU * 2 * k + 1.2), 0))
    p.animate(anim, "float_hao", "position", lambda k: (0, 0.35 * S(TAU * 2 * k + 1.2), 0))
    for i in range(3):
        p.animate(anim, f"float_sao{i}", "position", lambda k, i=i: (0, 0.7 * S(TAU * (k + i / 3)), 0))

# cho: rua gat gu, nghieng dau ngam ho, guom nhap nho, vay duoi
look = lambda k: win(k, 0.28, 0.66)
p.animate("idle", "head", "position", lambda k: (-0.6 * look(k), 0.25 * S(TAU * 2 * k) + 0.4 * look(k), -0.6 * look(k)))
p.animate("idle", "tail", "rotation", lambda k: (0, 22.5 if 0.2 < k < 0.32 or 0.7 < k < 0.82 else -22.5 if 0.45 < k < 0.57 else 0, 0))
p.animate("idle", "paw_r", "rotation", lambda k: (-22.5 if 0.72 < k < 0.86 else 0, 0, 0))
blink("idle", lambda k: 0.14 < k < 0.17 or 0.8 < k < 0.83)
talk("idle", lambda k: 0.45 < k < 0.6)

# boi: nang len khoi mat ho, chan quat nuoc, vet song
stroke = lambda k, ph: (-22.5, 0, 0) if S(TAU * 2 * k + ph) > 0.35 else (22.5, 0, 0) if S(TAU * 2 * k + ph) < -0.35 else (0, 0, 0)
p.animate("fly", "bo", "position", lambda k: (0, 1.0 + 0.6 * S(TAU * 2 * k), 0))
for b, ph in (("paw_l", 0), ("paw_r", math.pi), ("leg_l", math.pi), ("leg_r", 0)):
    p.animate("fly", b, "rotation", lambda k, ph=ph: stroke(k, ph))
p.animate("fly", "head", "position", lambda k: (0, -0.4 + 0.25 * S(TAU * 2 * k + 0.8), -0.9))
p.animate("fly", "tail", "rotation", lambda k: (0, 22.5 if S(TAU * 2 * k) > 0 else -22.5, 0))
p.animate("fly", "float_song", "scale", lambda k: SHOW)
p.animate("fly", "float_toe2", "scale", lambda k: (0.55, 0.55, 0.55))
p.animate("fly", "float_hao", "scale", lambda k: (0.6, 0.6, 0.6))
talk("fly", lambda k: True)

# vui: phong khoi ho, xoay mot vong, guom vut len xoay tit, vang hao quang va cot nuoc
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.84))) ** 0.8
spin = lambda a, b, k: min(1.0, max(0.0, (k - a) / (b - a)))
p.animate("happy", "bo", "position", lambda k: (0, 3.0 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * spin(0.2, 0.7, k), 0))
p.animate("happy", "spin_kiem", "position", lambda k: (0, 2.2 * win(k, 0.12, 0.9), 0))
p.animate("happy", "spin_kiem", "rotation", lambda k: (0, -720 * spin(0.15, 0.82, k), 0))
p.animate("happy", "float_hao", "position", lambda k: (0, 2.2 * win(k, 0.12, 0.9), 0))
p.animate("happy", "float_hao", "scale", lambda k: (1 + 0.45 * win(k, 0.12, 0.9),) * 3)
for b, sgn in (("paw_l", -45), ("paw_r", -45), ("leg_l", 45), ("leg_r", 45)):
    p.animate("happy", b, "rotation", lambda k, sgn=sgn: (sgn if 0.18 < k < 0.8 else 0, 0, 0))
p.animate("happy", "head", "position", lambda k: (0, 0.7 * air(k), -0.5 * air(k)))
p.animate("happy", "tail", "rotation", lambda k: (0, 22.5 if int(k * 12) % 2 else -22.5, 0))
p.animate("happy", "float_no", "scale", pop(0.18, 0.88))
p.animate("happy", "float_toe", "scale", pop(0.06, 0.55))
p.animate("happy", "float_toe2", "scale", pop(0.66, 0.99))
p.animate("happy", "float_tim", "scale", pop(0.55, 0.95))
p.animate("happy", "float_tim", "position", lambda k: (0, 2.0 * spin(0.55, 0.95, k), 0))
blink("happy", lambda k: 0.2 < k < 0.82)
talk("happy", lambda k: 0.06 < k < 0.94)

# chao: cui dau kinh can, roi dang guom len cot sang va vay chan
bow = lambda k: win(k, 0.04, 0.36)
lift = lambda k: win(k, 0.36, 0.94)
wave = lambda k: 0.46 < k < 0.9
p.animate("greet", "head", "position", lambda k: (0, -0.6 * bow(k) + 0.4 * lift(k), -0.7 * bow(k)))
p.animate("greet", "bo", "position", lambda k: (0, 1.9 if 0.12 < k < 0.3 else 0.35 * S(TAU * k), 0))
p.animate("greet", "than", "rotation", lambda k: (22.5 if 0.12 < k < 0.3 else 0, 0, 0))
p.animate("greet", "spin_kiem", "position", lambda k: (0, 3.6 * lift(k), 0))
p.animate("greet", "spin_kiem", "rotation", lambda k: (0, 360 * spin(0.4, 0.66, k), 0))
p.animate("greet", "float_hao", "position", lambda k: (0, 3.6 * lift(k), 0))
p.animate("greet", "float_hao", "scale", lambda k: (1 + 0.4 * lift(k),) * 3)
p.animate("greet", "float_cot", "scale", lambda k: (min(1.0, max(0.01, (k - 0.38) / 0.12, 0.01)), 1, 1) if 0.4 < k < 0.9 else HIDE)
p.animate("greet", "paw_r", "position", lambda k: (0.4, 1.2, -0.6) if wave(k) else (0, 0, 0))
p.animate("greet", "paw_r", "rotation", lambda k: ((-45 if int(k * 14) % 2 else -67.5) if wave(k) else 0, 0, 0))
p.animate("greet", "float_tim", "scale", pop(0.66, 0.97))
p.animate("greet", "float_tim", "position", lambda k: (0, 1.6 * spin(0.66, 0.97, k), 0))
blink("greet", lambda k: 0.1 < k < 0.34)
talk("greet", wave)

# ngu: rut dau vao mai, chan co lai, guom lang xuong, ho yen
p.animate("sleep", "bo", "position", lambda k: (0, -0.45 + 0.2 * S(TAU * k), 0))
p.animate("sleep", "head", "position", lambda k: (0, -1.5 + 0.2 * S(TAU * k + 0.8), 2.7))
for b, v in (("paw_l", (0.8, 0.4, 0.7)), ("paw_r", (-0.8, 0.4, 0.7)), ("leg_l", (0.8, 0.4, -0.7)), ("leg_r", (-0.8, 0.4, -0.7))):
    p.animate("sleep", b, "position", lambda k, v=v: v)
p.animate("sleep", "spin_kiem", "position", lambda k: (0, -0.8 + 0.15 * S(TAU * k), 0))
p.animate("sleep", "float_hao", "position", lambda k: (0, -0.8, 0))
p.animate("sleep", "float_hao", "scale", lambda k: (0.45 + 0.05 * S(TAU * k),) * 3)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
blink("sleep", lambda k: True)
talk("sleep", lambda k: False)

p.spawn_style, p.despawn_style = "rise", "comet"
p.save()

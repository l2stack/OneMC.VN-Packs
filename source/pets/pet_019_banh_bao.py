"""Banh Bao Xung Tre (thuong): banh bao ma hong ngoi trong xung tre, nap xung lam non, hoi nong bay len."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, cloud

p = Pet(19, "banh_bao", "Banh Bao Xung Tre", "[thuong] thuc an",
        "Banh bao trang xep nep ma hong ngoi trong xung tre lot la, nap xung lam non, cap dua sau lung, hoi nong bay len")

DOUGH, DOUGH_D, DOUGH_L, FOLD = "#fbf0dc", "#ecd8b4", "#fffaf0", "#ddc08e"
BAM, BAM_D, BAM_L, BAND, STITCH = "#dcae60", "#b07c38", "#f3d190", "#8a5626", "#ffe9b8"
LEAF, LEAF_D, RED, INK = "#6fae4c", "#457a32", "#d9443c", "#2a1a14"


# ---------------- tranh ----------------
def dough_base(d, W, H):
    d.rectangle([0, 0, W, H], fill=DOUGH)
    d.line([(0, 0), (W, 0)], fill=DOUGH_L)
    d.line([(0, H - 1), (W, H - 1)], fill=DOUGH_D)
    for i in range(W * H // 40):
        x, y = (i * i * 11 + i * 23 + 5) % W, (i * 7 + i // 2 * 3 + 2) % H     # rai hat khong thang hang
        d.point((x, y), fill=DOUGH_L if i % 2 else "#f4e3c6")


def dough(d, t, W, H):
    dough_base(d, W, H)


def face(d, t, W, H):
    dough_base(d, W, H)
    cx = W // 2
    for x in (3, W - 9):                                                  # ma hong co gach
        d.ellipse([x, 6, x + 5, 10], fill="#ffadab")
        for k in (1, 3):
            d.line([(x + k, 9), (x + k + 1, 7)], fill="#f2817f")
    d.line([(cx - 3, 8), (cx - 1, 10), (cx, 9), (cx + 1, 10), (cx + 3, 8)], fill=INK)   # mieng meo


def folds(d, t, W, H):
    """Nep banh mem chum ve dinh."""
    dough_base(d, W, H)
    cx = W / 2
    for i in (-2, -1, 1, 2):
        top_x, bot_x = cx + i * W * 0.1, cx + i * W * 0.2
        d.line([(top_x, 0), ((top_x + bot_x) / 2 + i, H * 0.45), (bot_x, H - 2)], fill=FOLD)
        d.line([(top_x + 1, 0), ((top_x + bot_x) / 2 + i + 1, H * 0.45), (bot_x + 1, H - 3)], fill=DOUGH_L)


def swirl(d, t, W, H):
    """Mat tren cac bac: tam nep xoan tu dinh banh (tinh theo toa do that, 4 px = 1 don vi)."""
    d.rectangle([0, 0, W, H], fill=DOUGH)
    cx, cy = W / 2, H / 2
    for i in range(8):
        a = TAU * i / 8 + 0.2
        pts = [(cx + r * math.cos(a + r * 0.045), cy + r * math.sin(a + r * 0.045)) for r in range(4, 30, 3)]
        d.line(pts, fill="#dfc594", width=2)
        d.line([(x + 1.5, y) for x, y in pts], fill=DOUGH_L)
    d.rectangle([0, 0, W - 1, H - 1], outline=DOUGH_L)


def pleat(face, level):
    """Mat ben cua mot bac: net nep cheo dung cho duong xoan di qua, noi tiep tu dinh xuong."""
    def fn(d, t, W, H):
        dough_base(d, W, H)
        half = W / 2
        for i in range(8):
            a = TAU * i / 8 + 0.2 + 0.17 * level
            c, sn = math.cos(a), math.sin(a)
            k = half / max(abs(c), abs(sn))
            x, z = c * k, sn * k
            on = {"north": z <= -half + 0.01, "south": z >= half - 0.01, "east": x >= half - 0.01, "west": x <= -half + 0.01}[face]
            if on:
                u = {"north": half - x, "south": x + half, "east": half - z, "west": z + half}[face]
                d.line([(u + 1, 0), (u - 1, H - 1)], fill="#dfc594", width=2)
                d.line([(u + 3, 0), (u + 1, H - 1)], fill=DOUGH_L)
    return fn


def stamp(d, t, W, H):
    """Sau lung: con dau do."""
    dough_base(d, W, H)
    cx, cy = W // 2, H // 2
    for i in range(5):
        a = TAU * i / 5 - math.pi / 2
        x, y = cx + 3.4 * math.cos(a), cy + 3.4 * math.sin(a)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=RED)
    d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill="#ffd66a")


def bamboo(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAM)
    for x in range(0, W, 5):
        d.line([(x, 0), (x, H)], fill=BAM_D)
        d.line([(x + 1, 0), (x + 1, H)], fill=BAM_L)
    for y0 in (1, H - 4):
        d.rectangle([0, y0, W, y0 + 2], fill=BAND)
        for x in range(2, W, 5):
            d.line([(x, y0), (x + 1, y0 + 2)], fill=STITCH)


def rim(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAND)
    d.line([(0, 0), (W, 0)], fill=BAM_D)
    for x in range(1, W, 4):
        d.line([(x, 0), (x + 2, H - 1)], fill=STITCH)


def leaf_floor(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAM_D)
    d.ellipse([1, 1, W - 2, H - 2], fill=LEAF, outline=LEAF_D)
    d.line([(2, H // 2), (W - 3, H // 2)], fill=LEAF_D)
    for x in range(6, W - 4, 6):
        d.line([(x, H // 2), (x + 5, H // 2 - 9)], fill=LEAF_D)
        d.line([(x, H // 2), (x + 5, H // 2 + 9)], fill=LEAF_D)


def woven(d, t, W, H):
    """Nan tre dan cheo tren nap."""
    for y in range(0, H, 3):
        for x in range(0, W, 3):
            d.rectangle([x, y, x + 2, y + 2], fill=BAM if (x // 3 + y // 3) % 2 else BAM_L)
            d.point((x + 2, y + 2), fill=BAM_D)
    d.rectangle([0, 0, W - 1, H - 1], outline=BAND)


def red_dot(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=DOUGH_L)
    d.ellipse([1, 1, W - 2, H - 2], fill=RED)
    d.point((2, 2), fill="#ffb0a8")


# ---------------- xung tre (than) ----------------
p.groups["body"]["origin"] = [0, 2, 0]
bm = draw(44, 16, bamboo)
p.box("body", (0, 4, 0), (11.4, 4, 7.4), BAM, art={"north": bm, "south": bm, "east": draw(30, 16, bamboo), "west": draw(30, 16, bamboo),
                                               "up": draw(44, 30, leaf_floor)})
p.box("body", (0, 4.01, 0), (7.4, 4, 11.4), BAM, art={"north": draw(30, 16, bamboo), "south": draw(30, 16, bamboo), "east": bm, "west": bm,
                                                  "up": draw(30, 44, leaf_floor)})
diag = draw(36, 16, bamboo)
p.box("body", (0, 3.98, 0), (9, 3.94, 9), BAM, rot=(0, 45, 0), art={f: diag for f in ("north", "south", "east", "west")})
rm = draw(30, 4, rim)
for z in (-5.55, 5.55):
    p.box("body", (0, 6.35, z), (7.5, 0.8, 0.75), BAND, art={f: rm for f in ("north", "south", "up", "down")})
for x in (-5.55, 5.55):
    p.box("body", (x, 6.35, 0), (0.75, 0.8, 7.5), BAND, art={f: rm for f in ("east", "west", "up", "down")})
for sx in (1, -1):
    for sz in (1, -1):
        p.box("body", (sx * 4.6, 6.33, sz * 4.6), (2.7, 0.76, 0.75), BAND, rot=(0, 45 * sx * sz, 0), art={f: rm for f in ("north", "south", "up")})

# ---------------- banh bao ----------------
p.bone("head", (0, 6, 0), "body")
low, low2 = draw(36, 8, dough), draw(30, 8, dough)
p.box("head", (0, 7, 0), (9, 2, 7.6), DOUGH, art={"north": low, "south": low, "east": low2, "west": low2})
p.box("head", (0, 7.01, 0), (7.6, 2, 9), DOUGH, art={"north": low2, "south": low2, "east": low, "west": low})
front, side = draw(34, 13, face), draw(34, 13, dough)
p.box("head", (0, 9.5, 0), (8.4, 3.2, 9.8), DOUGH, art={"north": front, "south": draw(34, 13, stamp), "east": draw(39, 13, dough),
                                                     "west": draw(39, 13, dough), "up": draw(34, 39, swirl)})
p.box("head", (0, 9.49, 0), (9.8, 3.18, 8.4), DOUGH, art={"north": side, "south": side, "east": side, "west": side, "up": draw(39, 34, swirl)})
for level, (y, w, h) in enumerate(((14.75, 3.9, 0.6), (14.1, 5.6, 0.8), (13.3, 7.1, 0.9), (12.45, 8.3, 0.9), (11.55, 9.2, 1))):
    art = {f: draw(int(w * 4), max(4, int(h * 5)), pleat(f, level)) for f in ("north", "south", "east", "west")}
    art["up"] = draw(int(w * 4), int(w * 4), swirl)
    p.box("head", (0, y, 0), (w, h, w), DOUGH, art=art)
for i, (dx, dz, sx, sz, ry) in enumerate(((1, 0, 2, 0.8, 0), (0.7, 0.7, 2, 0.8, -45), (0, 1, 0.8, 2, 0), (-0.7, 0.7, 0.8, 2, -45),
                                          (-1, 0, 2, 0.8, 0), (-0.7, -0.7, 2, 0.8, -45), (0, -1, 0.8, 2, 0), (0.7, -0.7, 0.8, 2, -45))):
    p.box("head", (dx * 1.45, 15.1 + (i % 2) * 0.12, dz * 1.45), (sx, 0.6, sz), DOUGH_L if i % 2 else DOUGH_D, rot=(0, ry, 0))
p.box("head", (0, 15.55, 0), (1.5, 1, 1.5), DOUGH_L, art={"up": draw(6, 6, red_dot)})
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.15, 10.1, -4.92), "head")
    p.plane(f"eye_{n}", (s * 2.15, 10.1, -4.93), (2, 2.15), eye("#4a2a1e", "#c8865a", INK))
    p.bone(f"lid_{n}", (s * 2.15, 10.1, -4.96), "head")
    p.plane(f"lid_{n}", (s * 2.15, 10.1, -4.97), (2, 2.15), lid(INK))
    a = p.bone(f"arm_{n}", (s * 4.7, 8.6, -1.6), "head")
    p.box(a, (s * 5.4, 8.5, -1.8), (1.6, 1.7, 1.8), DOUGH, art={f: draw(7, 7, dough) for f in ("north", "south", "east", "west", "up", "down")})
    p.box(a, (s * 6.25, 8.5, -1.8), (0.5, 1.1, 1.2), DOUGH_D)

# ---------------- cap dua sau lung ----------------
for s, z in ((1, 5.3), (-1, 5.85)):
    piv = (0, 12.2, z)
    p.box("head", (0, 12.2, z), (0.55, 9, 0.55), "#a5603a", mat="wood", rot=(0, 0, s * 22.5))
    p.box("head", (0, 16.5, z), (0.68, 1.6, 0.68), RED, rot=(0, 0, s * 22.5), pivot=piv)
    p.box("head", (0, 15.5, z), (0.72, 0.35, 0.72), "#ffd66a", mat="gold", rot=(0, 0, s * 22.5), pivot=piv)

# ---------------- nap xung lam non ----------------
p.bone("float_nap", (4.6, 16.6, 0.5), "root")
wv = draw(24, 24, woven)
ed = draw(24, 4, rim)
for dims in ((6, 0.85, 4), (4, 0.9, 6)):
    p.box("float_nap", (4.6, 16.6, 0.5), dims, BAM, rot=(0, 0, -22.5), art={"up": wv, "down": wv, "north": ed, "south": ed, "east": ed, "west": ed})
p.box("float_nap", (4.6, 17.35, 0.5), (4.2, 0.7, 4.2), BAM_L, rot=(0, 0, -22.5), pivot=(4.6, 16.6, 0.5), art={"up": draw(16, 16, woven), "north": ed, "south": ed, "east": ed, "west": ed})
p.box("float_nap", (4.6, 18.05, 0.5), (1.3, 0.8, 1.3), BAND, mat="wood", rot=(0, 0, -22.5), pivot=(4.6, 16.6, 0.5))

# ---------------- hoi nong, dam may hoi ----------------
puff = cloud("#ffffff", "#ffffff", "#dceaf4", 26, 15)
STEAM = ((-7.2, 8.5, -1.5), (7.4, 7.5, 1.5), (-2.5, 16.5, 2.5))
for i, (x, y, z) in enumerate(STEAM):
    b = p.bone(f"float_hoi{i}", (x, y, z), "root")
    p.plane(b, (x, y, z), (4.6, 2.7), puff)
base = p.bone("float_may", (0, 1, 0), "root")
big = cloud("#ffffff", "#e8f1f8", "#aac2d6", 48, 22)
p.plane(base, (0, 0.9, -5.9), (13, 4), big)
p.plane(base, (0, 0.9, 5.9), (13, 4), big)
p.plane(base, (-5.9, 0.9, 0), (13, 4), big, facing="x")
p.plane(base, (5.9, 0.9, 0), (13, 4), big, facing="x")


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


def jiggle(beats, amp):
    return lambda k: (1 + amp * S(TAU * beats * k), 1 - 1.3 * amp * S(TAU * beats * k), 1 + amp * S(TAU * beats * k))


def steam(i, speed):
    def pos(k):
        f = (k * speed + i / 3) % 1
        return (0.8 * S(TAU * f), 6 * f, 0)

    def size(k):
        f = (k * speed + i / 3) % 1
        v = max(0.01, S(math.pi * f) * (0.7 + 0.5 * f))
        return (v, v, v)
    return pos, size


for anim, speed in (("idle", 2), ("fly", 2), ("happy", 3), ("greet", 1), ("sleep", 1)):
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "head", "rotation", still)
    for n in ("l", "r"):
        p.animate(anim, f"arm_{n}", "rotation", still)
    for i in range(3):
        pos, size = steam(i, speed)
        p.animate(anim, f"float_hoi{i}", "position", pos)
        p.animate(anim, f"float_hoi{i}", "scale", size)
    p.animate(anim, "float_may", "scale", lambda k: (0.01, 0.01, 0.01))
    p.animate(anim, "float_nap", "position", lambda k, sp=speed: (0, 0.6 * S(TAU * k * sp), 0))
    p.animate(anim, "float_nap", "rotation", still)
# cho: banh nhun nhay, ngo nghieng
p.animate("idle", "head", "scale", jiggle(2, 0.035))
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 if 0.16 < k < 0.34 else -22.5 if 0.58 < k < 0.76 else 0, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("idle", f"arm_{n}", "position", lambda k, s=s: (0, 0.3 * S(TAU * 2 * k + s), 0))
# bay: cuoi may hoi, vay tay
p.animate("fly", "float_may", "scale", lambda k: (1 + 0.06 * S(TAU * 4 * k), 1 + 0.12 * S(TAU * 4 * k + 1), 1 + 0.06 * S(TAU * 4 * k)))
p.animate("fly", "body", "position", lambda k: (0, 0.8 * S(TAU * 2 * k), 0))
p.animate("fly", "head", "scale", jiggle(4, 0.04))
p.animate("fly", "float_nap", "position", lambda k: (0, 1.2 + 0.7 * S(TAU * 4 * k), 1.0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (45, 22.5, 0, 22.5)[int(k * 16) % 4]))
# vui: banh nhay khoi xung, nap bat cao
p.animate("happy", "head", "position", lambda k: (0, 4.5 * abs(S(TAU * k)), 0))
p.animate("happy", "head", "scale", lambda k: (1 - 0.08 * S(TAU * 4 * k), 1 + 0.1 * S(TAU * 4 * k), 1 - 0.08 * S(TAU * 4 * k)))
p.animate("happy", "float_nap", "position", lambda k: (0, 6 * S(math.pi * k), 0))
p.animate("happy", "float_nap", "rotation", lambda k: (0, 0, 22.5 if 0.25 < k < 0.75 else 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (45 if 0.1 < k < 0.9 else 0)))
# chao: nhac non, vay tay phai, cui nhe
lift = lambda k: min(1.0, 2 * S(math.pi * k))
p.animate("greet", "float_nap", "position", lambda k: (0, 3 * lift(k), 0))
p.animate("greet", "float_nap", "rotation", lambda k: (0, 0, -22.5 if 0.25 < k < 0.75 else 0))
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, -(22.5, 67.5)[int(k * 8) % 2] if 0.15 < k < 0.85 else 0))
p.animate("greet", "head", "scale", lambda k: (1 + 0.05 * lift(k), 1 - 0.08 * lift(k), 1 + 0.05 * lift(k)))
# ngu: banh xep xuong, up nap xung lam mu ngu (truc x cua position bi dao dau)
p.animate("sleep", "head", "scale", lambda k: (1.05 + 0.01 * S(TAU * k), 0.9 + 0.025 * S(TAU * k), 1.05 + 0.01 * S(TAU * k)))
p.animate("sleep", "float_nap", "position", lambda k: (4.6, -1.1 + 0.2 * S(TAU * k), -0.5))
p.animate("sleep", "float_nap", "rotation", lambda k: (0, 0, 22.5))
p.spawn_style, p.despawn_style = "drop", "rise"
p.save()

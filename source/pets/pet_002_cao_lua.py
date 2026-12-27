"""Cao Lua Ba Duoi (su thi): ho ly ngoi may lua, ba duoi xu dau chay lua, chuong do, den ho hoa."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, mandala, twinkle, flame
from fx import rising

p = Pet(2, "cao_lua", "Cao Lua Ba Duoi", "[su thi] con vat",
        "Ho ly lua chibi: mat vien son, ba duoi xu dau chay lua, no chuong, den ho hoa bay quanh, tran hoa lua")

FUR, FUR_D, CREAM, CREAM_D = "#ee7b2e", "#b4501c", "#fff0d6", "#f0cfa0"
DARK, RED, RED_D, GOLD, GOLD_D = "#4a2418", "#d8343c", "#8c1c2c", "#ffcb45", "#a86e14"
FIRE, HOT, CORE = "#ff6a1e", "#ffb02e", "#fff2a0"


def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FUR)
    for x in range(1, W, 5):                                        # soi long dinh dau
        d.line([(x, 0), (x + 1, 2 + x % 3)], fill="#ffa04a")
    cx = W // 2
    # mat na trang hai ben ma, chua song mui
    d.polygon([(0, 13), (6, 16), (cx - 4, 21), (cx - 3, H), (0, H)], fill=CREAM)
    d.polygon([(W - 1, 13), (W - 7, 16), (cx + 3, 21), (cx + 2, H), (W - 1, H)], fill=CREAM)
    for x0, x1 in ((3, 13), (W - 4, W - 14)):                       # cham may
        xm = (x0 + x1) // 2
        d.ellipse([xm - 2, 3, xm + 2, 5], fill=CREAM)
    for x0, step in ((1, 1), (W - 2, -1)):                          # vet son do duoi duoi mat
        d.line([(x0, 17), (x0 + 4 * step, 19)], fill=RED)
        d.line([(x0, 20), (x0 + 3 * step, 21)], fill=RED)
    for x in (4, W - 9):                                            # ma hong
        d.ellipse([x, 21, x + 4, 23], fill="#ffaaa0")
    d.polygon([(cx - 1, 1), (cx + 1, 5), (cx, 9), (cx - 2, 6)], fill=RED)   # an lua tren tran
    d.polygon([(cx - 4, 4), (cx - 2, 8), (cx - 3, 9)], fill=RED)
    d.polygon([(cx + 3, 4), (cx + 1, 8), (cx + 2, 9)], fill=RED)
    d.point((cx - 1, 6), fill=CORE)


def cheek(front_left):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=FUR)
        for x in range(1, W, 4):
            d.line([(x, 0), (x, 2 + x % 3)], fill="#ffa04a")
        a, b = (0, W - 1) if front_left else (W - 1, 0)
        d.polygon([(a, 13), ((a + b) // 2, 19), (b, H - 3), (b, H), (a, H)], fill=CREAM)
        d.line([(a, 17), ((a * 3 + b) // 4, 18)], fill=RED)
    return fn


def muzzle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    cx = W // 2
    d.polygon([(cx - 3, 0), (cx + 2, 0), (cx, 3), (cx - 1, 3)], fill=DARK)
    d.point((cx - 1, 1), fill="#9a6a5a")
    d.line([(cx - 1, 3), (cx - 1, 5)], fill=DARK)
    d.line([(cx - 4, 5), (cx - 2, 6), (cx - 1, 5), (cx, 6), (cx + 2, 5)], fill=DARK)
    d.point((cx - 1, 7), fill="#ff7f8c")


def ear_front(d, t, W, H):
    d.polygon([(0, H), (W // 2, 0), (W - 1, H)], fill=FUR)
    d.polygon([(W // 2 - 3, 1), (W // 2, 0), (W // 2 + 2, 1), (W // 2 + 3, 5), (W // 2 - 4, 5)], fill=DARK)
    d.polygon([(3, H), (W // 2, 6), (W - 4, H)], fill=CREAM)
    d.polygon([(W // 2 - 2, H), (W // 2, 10), (W // 2 + 1, H)], fill="#ff9f8a")


def ruff(d, t, W, H):
    d.polygon([(0, 0), (W - 1, 0), (W - 1, H * 0.4), (W * 0.8, H * 0.55), (W * 0.72, H * 0.8), (W * 0.6, H * 0.68),
               (W * 0.5, H - 1), (W * 0.4, H * 0.68), (W * 0.28, H * 0.8), (W * 0.2, H * 0.55), (0, H * 0.4)], fill=CREAM)
    for x in (0.3, 0.5, 0.7):
        d.line([(W * x, H * 0.2), (W * x, H * 0.6)], fill=CREAM_D)


def bow(d, t, W, H):
    cx = W // 2
    for s in (-1, 1):
        d.polygon([(cx, 3), (cx + s * 8, 0), (cx + s * 8, 7)], fill=RED, outline=RED_D)
        d.line([(cx + s, 4), (cx + s * 5, H - 1)], fill=RED, width=2)
    d.rectangle([cx - 2, 2, cx + 2, 5], fill=GOLD, outline=GOLD_D)


def bell(d, t, W, H):
    d.ellipse([0, 0, W - 1, H - 1], fill=GOLD, outline=GOLD_D)
    d.line([(1, H // 2), (W - 2, H // 2)], fill=GOLD_D)
    d.rectangle([W // 2 - 1, H // 2 + 1, W // 2, H - 2], fill=DARK)
    d.point((2, 2), fill="#fff6c0")


tip_big, tip_small = flame(FIRE, HOT, CORE, 20, 26), flame(FIRE, HOT, CORE, 14, 18, 1)
foxfire = flame(FIRE, HOT, CORE, 12, 16, 2)


def crossed(bone, c, size, art, glow=True):
    for ry in (45, -45):
        p.plane(bone, c, size, art, (0, ry, 0), glow=glow)


# ---------------- than ----------------
p.box("body", (0, 10, 1), (5.4, 5, 6.6), FUR, mat="fur")
p.box("body", (0, 7.7, 1), (4.2, 0.8, 5.6), CREAM, mat="fur")
p.box("body", (0, 10, -2.55), (3.8, 3.8, 0.6), CREAM, mat="fur")
p.plane("body", (0, 10.3, -3.0), (5.8, 4.6), draw(23, 18, ruff))
p.box("body", (0, 12.55, -1.2), (5.2, 0.8, 3), RED, mat="cloth")
p.plane("body", (0, 11.6, -3.25), (5.2, 3), draw(21, 12, bow))
bl = p.bone("float_chuong", (0, 11.2, -3.4), "body")
p.box(bl, (0, 10.5, -3.6), (1.5, 1.5, 1), GOLD, mat="gold", art={"north": draw(9, 9, bell)})

# ---------------- dau ----------------
p.bone("head", (0, 13, -1.5), "body")
p.box("head", (0, 16.3, -2), (8.4, 6.6, 6), FUR, mat="fur", art={"north": draw(34, 27, face), "east": draw(24, 27, cheek(False)), "west": draw(24, 27, cheek(True))})
p.box("head", (0, 14.3, -5.9), (3.4, 2.2, 2), CREAM, mat="fur", art={"north": draw(14, 9, muzzle)})
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.25, 16.4, -5.03), "head")
    p.plane(f"eye_{n}", (s * 2.25, 16.4, -5.05), (2.5, 2.7), eye("#ff8a1e", "#ffe25a", DARK, slit=True))
    p.bone(f"lid_{n}", (s * 2.25, 16.4, -5.06), "head")
    p.plane(f"lid_{n}", (s * 2.25, 16.4, -5.08), (2.5, 2.7), lid(DARK))
    # chum long ma
    p.box("head", (s * 4.5, 14.6, -2.6), (1.2, 2.2, 2.6), CREAM, mat="fur", rot=(0, 0, s * 22.5))
    p.box("head", (s * 5.3, 14.1, -2.4), (0.9, 1.1, 1.8), CREAM, mat="fur", rot=(0, 0, s * 45))
    # tai lon
    ear = p.bone(f"ear_{n}", (s * 2.8, 19.4, -1.6), "head")
    front = draw(18, 22, ear_front)
    p.plane(ear, (s * 3.2, 22.1, -2.25), (4.2, 5.2), front)
    p.box(ear, (s * 3.2, 20.4, -1.6), (3.2, 1.8, 1.1), FUR, mat="fur")
    p.box(ear, (s * 3.3, 21.9, -1.6), (2.1, 1.4, 1), FUR, mat="fur")
    p.box(ear, (s * 3.4, 23.2, -1.6), (1.1, 1.3, 0.9), DARK, mat="fur")
    p.box(ear, (s * 4.6, 19.9, -1.6), (0.35, 1.3, 1.3), RED, mat="cloth")
    ts = p.bone(f"anten_tua{n}", (s * 4.8, 19.4, -1.8), "head")
    p.box(ts, (s * 4.85, 18.5, -1.9), (0.35, 1.6, 0.35), GOLD, mat="gold")
    p.box(ts, (s * 4.85, 17.4, -1.9), (0.8, 0.9, 0.8), RED, mat="cloth")
    for z, kind in ((-1.4, "paw"), (3.3, "leg")):
        b = p.bone(f"{kind}_{n}", (s * 1.9, 8.4, z), "body")
        p.box(b, (s * 1.95, 7, z), (1.9, 3, 2.1), FUR, mat="fur")
        p.box(b, (s * 1.95, 5.2, z - 0.15), (1.7, 1.6, 1.9), DARK, mat="fur")
        p.box(b, (s * 1.95, 4.5, z - 0.5), (2, 1, 2.5), DARK, mat="fur",
              art={"north": pix(["kkkkkkk", "kwkwkwk"], k=DARK, w=CREAM_D)})
        p.box(b, (s * 1.95, 6, z), (2.1, 0.45, 2.3), GOLD, mat="gold")

def hip_mark(d, t, W, H):
    cx = W // 2
    d.polygon([(cx, 0), (cx + 3, H // 2), (cx + 1, H - 2), (cx - 2, H - 2), (cx - 3, H // 2)], fill=RED)
    d.polygon([(cx, 4), (cx + 1, H // 2 + 1), (cx - 1, H - 3), (cx - 2, H // 2 + 1)], fill=CORE)
    for s in (-1, 1):
        d.polygon([(cx + s * 3, 5), (cx + s * 5, H // 2 + 1), (cx + s * 3, H - 3)], fill=RED)


for s in (1, -1):
    p.plane("body", (s * 2.76, 10.2, 2.4), (3, 3.4), draw(12, 14, hip_mark), (0, 90, 0))
    p.box("body", (s * 1.3, 12.9, 1), (0.9, 0.4, 5.4), RED, mat="cloth")
p.box("body", (0, 13.1, 3.2), (3.6, 0.7, 0.9), GOLD, mat="gold")
p.plane("body", (0, 12, 4.4), (4.6, 2.8), draw(21, 12, bow))

# ---------------- ba duoi xu ----------------
for i, sx in enumerate((0, 1, -1)):
    lift = 2.2 if sx == 0 else 0
    seg = (  # (tam, kich thuoc, mau, nghieng quanh z)
        ((sx * 1.6, 11.2, 5.2), (2.2, 2.2, 2.4), FUR_D),
        ((sx * 3.6, 12.6 + lift * 0.4, 6.6), (3.2, 3.2, 2.8), FUR),
        ((sx * 5.6, 14.6 + lift * 0.8, 7.2), (4, 4, 3.2), FUR),
        ((sx * 6.8, 17.4 + lift, 7.2), (3.6, 3.4, 3), FUR),
        ((sx * 7.0, 19.8 + lift, 7.0), (2.8, 2, 2.4), CREAM),
    )
    parent = "body"
    for j, (c, size, col) in enumerate(seg):
        name = f"tail{i}{'abcde'[j]}"
        p.bone(name, (c[0] - sx * 1.0, c[1] - size[1] / 2, c[2] - 0.6), parent)
        p.box(name, c, size, col, mat="fur", rot=(0, 0, -sx * 22.5) if j in (1, 2) else (0, 0, 0))
        parent = name
    tip = (sx * 7.1, 23 + lift, 7)
    crossed(parent, tip, (4.6, 6), tip_big)
    p.plane(parent, (sx * 7.1, 21.4 + lift, 5.4), (3, 3.8), tip_small, glow=True)

# ---------------- ho hoa, den long, tran ----------------
p.bone("spin", (0, 12, 0), "root")
for i in range(3):
    a = TAU * i / 3 + math.pi / 2
    c = (11.5 * math.cos(a), 12 + i * 3, 11.5 * S(a))
    f = p.bone(f"float{i}", c, "spin")
    crossed(f, c, (3.2, 4.4), foxfire)
    p.box(f, (c[0], c[1] - 1.2, c[2]), (1.1, 1.1, 1.1), CORE, mat="glow", glow=True)
p.bone("circle", (0, 2, 0), "root")
p.plane("circle", (0, 2, 0), (17, 17), mandala(46, HOT, "#ff7a3a", 6, (255, 140, 40, 55)), facing="y", glow=True)
for i, (x, z) in enumerate(((-3.6, -2.6), (3.8, -1.8), (0.4, 4.2))):
    f = p.bone(f"float_dom{i}", (x, 2.6, z), "root")
    crossed(f, (x, 3.6, z), (2.4, 3.2), flame(FIRE, HOT, CORE, 10, 13, i))
for i, (x, y, z) in enumerate(((-8.5, 22, -2), (8.8, 9, -4), (-9, 7, 3))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.2, 2.2), twinkle(CORE), glow=True)
rising(p, 9, (CORE, HOT, FIRE), 7.5, 3, 18, 0.65)

# ---------------- chuyen dong ----------------
for anim, (beat, amp) in {"idle": (2, 1.0), "fly": (2, 1.7), "happy": (4, 2.0), "greet": (3, 1.6), "sleep": (1, 0.35)}.items():
    for i, sx in enumerate((0, 1, -1)):
        for j, c in enumerate("abcde"):
            p.animate(anim, f"tail{i}{c}", "position", lambda k, i=i, j=j, a=amp, b=beat: (0.2 * a * j ** 0.7 * S(TAU * b * k / 2 * 1 - j * 0.6 + i * 2), 0.08 * a * S(TAU * b * k - j), 0))
    p.animate(anim, "float_chuong", "position", lambda k, a=amp, b=beat: (0.45 * a * S(TAU * b * k), 0, 0))
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"anten_tua{n}", "position", lambda k, s=s, a=amp: (0.3 * a * S(TAU * 2 * k + s), 0, 0))
    p.animate(anim, "circle", "scale", lambda k, a=amp: (1 + 0.06 * a * S(TAU * 2 * k), 1, 1 + 0.06 * a * S(TAU * 2 * k)))
    p.animate(anim, "spin", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, t * k, 0))
    for i in range(3):
        p.animate(anim, f"float{i}", "position", lambda k, i=i, a=amp: (0, 1.4 * a * S(TAU * 2 * k + i * 2), 0))
        p.animate(anim, f"float_dom{i}", "scale", lambda k, i=i: (1 + 0.2 * S(TAU * 3 * k + i * 2),) * 3)
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 if 0.14 < k < 0.34 else -22.5 if 0.56 < k < 0.76 else 0, 0))
p.animate("greet", "head", "rotation", lambda k: (0, 0, 22.5 if 0.25 < k < 0.75 else 0))
p.animate("happy", "head", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.4 else -22.5 if 0.6 < k < 0.8 else 0))
p.animate("happy", "body", "position", lambda k: (0, 2.4 * abs(S(TAU * 2 * k)), 0))
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 22.5))
p.spawn_style, p.despawn_style = "comet", "pop"
p.save()

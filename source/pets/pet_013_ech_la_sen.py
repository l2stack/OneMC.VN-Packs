"""Ech La Sen (thuong): ech chibi ngoi tren la sen co nu hoa, doi non la, tui ken keu, chuon chuon."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, moving

p = Pet(13, "ech_la_sen", "Ech La Sen", "[thuong] con vat",
        "Ech xanh ma phinh ngoi tren la sen: non la sen, nu hoa, chuon chuon, giot nuoc, vong nuoc lan")

SKIN, SKIN_D, SKIN_L, BELLY, BELLY_D, INK = "#7ccf4a", "#4f9a35", "#a6e470", "#eaf6b8", "#c8dc8a", "#1c2414"
LEAF, LEAF_D, VEIN, PINK, PINK_D, GOLD = "#3f8f5a", "#2a6a42", "#6fbf7a", "#ff9ec4", "#d8608a", "#ffd45e"


def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    for x, y in ((3, 3), (7, 2), (W - 6, 3), (W - 9, 1), (W // 2, 2)):
        d.ellipse([x, y, x + 1, y + 1], fill=SKIN_D)
    d.rectangle([0, 9, W, H], fill=BELLY)
    d.line([(3, 6), (6, 8), (W - 7, 8), (W - 4, 6)], fill=INK)          # mieng rong
    d.point((W // 2 - 3, 5), fill=INK)
    d.point((W // 2 + 2, 5), fill=INK)
    for x in (2, W - 7):
        d.ellipse([x, 7, x + 4, 9], fill="#ff8f9c")


def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    for x, y, r in ((0.2, 0.3, 2), (0.65, 0.2, 1.4), (0.8, 0.6, 2.2), (0.4, 0.55, 1)):
        d.ellipse([W * x - r, H * y - r, W * x + r, H * y + r], fill=SKIN_D)
        d.point((W * x - 1, H * y - 1), fill=SKIN_L)


def pad(t):
    """La sen tron: gan toa, khia chu V, giot nuoc lap lanh."""
    W = 44
    img = Image.new("RGBA", (W, W))
    d = ImageDraw.Draw(img)
    c = W / 2 - 0.5
    d.pieslice([0, 0, W - 1, W - 1], 112, 68 + 360, fill=LEAF, outline=LEAF_D)
    d.pieslice([3, 3, W - 4, W - 4], 112, 68 + 360, outline="#52a86a")
    for i in range(11):
        a = math.radians(112 + 316 * (i + 0.5) / 11)
        d.line([(c, c), (c + 19 * math.cos(a), c + 19 * S(a))], fill=VEIN)
    for i, (x, y) in enumerate(((11, 14), (31, 28), (27, 9))):
        d.ellipse([x, y, x + 3, y + 3], fill="#bfe9ff", outline="#6fb8d8")
        if S(TAU * (t + i / 3)) > 0.4:
            d.point((x + 1, y + 1), fill="#ffffff")
    return img


pad.animated = True


def ripple(t):
    W = 52
    img = Image.new("RGBA", (W, W))
    d = ImageDraw.Draw(img)
    c = W / 2
    for k in (0, 0.5):
        f = (t + k) % 1
        r = 15 + 10 * f
        d.ellipse([c - r, c - r, c + r, c + r], outline=(170, 225, 250, int(230 * (1 - f) + 10)))
    return img


ripple.animated = True


def leaf_hat(d, t, W, H):
    c = W / 2 - 0.5
    d.ellipse([0, 0, W - 1, H - 1], fill=LEAF, outline=LEAF_D)
    for i in range(9):
        a = TAU * i / 9
        d.line([(c, c), (c + c * math.cos(a), c + c * S(a))], fill=VEIN)
    d.ellipse([c - 2, c - 2, c + 2, c + 2], fill=GOLD, outline=LEAF_D)


def wing(t):
    img = Image.new("RGBA", (16, 12))
    d = ImageDraw.Draw(img)
    squash = abs(S(TAU * t * 2)) * 2
    for x0, x1 in ((0, 7), (8, 15)):
        d.ellipse([x0, 1 + squash, x1, 5], fill=(215, 240, 255, 190), outline=(150, 190, 235, 235))
        d.ellipse([x0 + 1, 6, x1 - 1, 11 - squash], fill=(215, 240, 255, 170), outline=(150, 190, 235, 220))
    return img


wing.animated = True


def petal(d, t, W, H):
    d.polygon([(W / 2, 0), (W - 1, H * 0.6), (W / 2, H - 1), (0, H * 0.6)], fill=PINK, outline=PINK_D)
    d.line([(W / 2, 2), (W / 2, H - 3)], fill="#ffd6e8")


belly = pix(["bbbbbbbbbbbb", "bddbbbbbbddb", "bbbbbbbbbbbb", "bbbddddddbbb", "bbbbbbbbbbbb"], b=BELLY, d=BELLY_D)
sk = draw(20, 16, skin)

# ---------------- than ----------------
p.box("body", (0, 9.6, 0), (8.4, 5.4, 6.4), SKIN, mat="skin", art={"north": draw(25, 16, face), "east": sk, "west": sk, "south": sk, "up": draw(25, 19, skin)})
p.box("body", (0, 7.6, -3.25), (5.2, 1.6, 0.25), BELLY, art={"north": belly})
sac = p.bone("float_keu", (0, 8.2, -3.4), "body")
p.box(sac, (0, 7.5, -3.7), (3.6, 1.5, 0.9), "#fdfbd0", mat="skin")
for s, n in ((1, "l"), (-1, "r")):
    p.box("body", (s * 2.5, 12.9, -1.5), (3.4, 3, 3.2), SKIN, mat="skin")
    p.bone(f"eye_{n}", (s * 2.5, 13.1, -3.15), "body")
    p.plane(f"eye_{n}", (s * 2.5, 13.1, -3.17), (2.7, 2.9), eye("#3a7a2a", "#d8f060", INK))
    p.bone(f"lid_{n}", (s * 2.5, 13.1, -3.19), "body")
    p.plane(f"lid_{n}", (s * 2.5, 13.1, -3.2), (2.7, 2.9), lid(INK))
    p.box("body", (s * 4.6, 8, 0.8), (2, 2.4, 4.4), SKIN_D, mat="skin")            # dui sau
    p.box("body", (s * 5, 6.6, -1.6), (2.4, 0.8, 2.6), SKIN, mat="skin")
    for dx in (-0.8, 0, 0.8):
        p.box("body", (s * 5 + dx, 6.45, -3.1), (0.6, 0.55, 0.6), SKIN_L)
    a = p.bone(f"arm_{n}", (s * 2.8, 9, -2.8), "body")
    p.box(a, (s * 2.9, 7.6, -3.1), (1.5, 2.6, 1.5), SKIN, mat="skin")
    p.box(a, (s * 2.9, 6.4, -3.6), (2.2, 0.7, 2), SKIN_L)
# ong tre deo lung co nu sen
p.box("body", (0, 9.6, 3.9), (6.4, 2, 2), "#b9a256", mat="wood", rot=(0, 0, 22.5))
for dx in (-2.2, 2.2):
    p.box("body", (dx, 9.6 + dx * 0.414, 3.9), (0.6, 2.4, 2.4), LEAF_D, mat="leaf", rot=(0, 0, 22.5))
for ry in (45, -45):
    p.plane("body", (3.5, 12.6, 3.9), (2.4, 3.4), draw(9, 14, petal), (0, ry, 0))
# non la sen co cuong
h = p.bone("anten", (0, 12.3, 0.8), "body")
p.box(h, (0, 14, 1), (0.5, 3.6, 0.5), SKIN_D, mat="leaf")
p.plane(h, (0, 15.9, 1), (7.4, 7.4), draw(27, 27, leaf_hat), (-22.5, 0, 0), (0, 15.9, 1), facing="y")

# ---------------- la sen, nu hoa, chuon chuon, vong nuoc ----------------
p.bone("float_la", (0, 5.8, 0), "root")
p.plane("float_la", (0, 5.9, 0), (15, 15), pad, facing="y")
p.box("float_la", (0, 5.5, 0), (8, 0.5, 8), LEAF_D, mat="leaf")
bud = draw(9, 14, petal)
p.box("float_la", (5.4, 6.8, 3), (1.6, 1.8, 1.6), PINK, mat="soft")
for ry in (45, -45):
    p.plane("float_la", (5.4, 8, 3), (2.4, 3.6), bud, (0, ry, 0))
for dx, rz in ((-1.2, 22.5), (1.2, -22.5)):
    p.plane("float_la", (5.4 + dx * 0.8, 7.4, 2.9), (1.8, 2.8), bud, (0, 0, rz))
p.bone("circle", (0, 4.6, 0), "root")
p.plane("circle", (0, 4.6, 0), (19, 19), ripple, facing="y")
p.bone("spin", (0, 12, 0), "root")
fl = p.bone("float_cc", (9.5, 15, 0), "spin")
p.box(fl, (9.5, 15, 0), (0.8, 0.8, 1.2), "#e8603a", mat="crystal")
p.box(fl, (9.5, 15, 1.6), (0.5, 0.5, 2.2), "#ffb03a", mat="crystal")
p.box(fl, (9.5, 15.1, -1), (1.2, 1.1, 0.9), "#3ac8d8", mat="crystal")
p.plane(fl, (9.5, 15.6, 0.2), (4.6, 3.4), wing, facing="y")

# ---------------- chuyen dong ----------------
for anim, (beat, amp) in {"idle": (3, 1.0), "fly": (2, 1.3), "happy": (4, 1.6), "greet": (4, 1.6), "sleep": (1, 0.5)}.items():
    p.animate(anim, "float_keu", "scale", lambda k, n=beat, a=amp: (1 + 0.45 * a * max(0, S(TAU * n * k)), 1 + 0.6 * a * max(0, S(TAU * n * k)), 1 + 0.5 * a * max(0, S(TAU * n * k))))
    p.animate(anim, "anten", "position", lambda k, a=amp: (0.35 * a * S(TAU * k), 0.25 * a * S(TAU * 2 * k), 0))
    p.animate(anim, "anten", "rotation", lambda k: (0, 0, 0))
    p.animate(anim, "float_la", "position", lambda k, a=amp: (0, 0.3 * a * S(TAU * k), 0))
    p.animate(anim, "body", "scale", lambda k, a=amp: (1 + 0.025 * a * S(TAU * 2 * k), 1 - 0.035 * a * S(TAU * 2 * k), 1 + 0.025 * a * S(TAU * 2 * k)))
    p.animate(anim, "spin", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, -t * k, 0))
    p.animate(anim, "float_cc", "position", lambda k, a=amp: (0, 2 * a * S(TAU * 3 * k), 0))
p.animate("happy", "body", "position", lambda k: (0, 5 * abs(S(TAU * k)), 0))
p.animate("greet", "arm_l", "rotation", lambda k: (-22.5 - 45 * min(1, 3 * S(math.pi * k)), 0, 22.5 * S(TAU * 3 * k) * (0.2 < k < 0.8)))
p.animate("greet", "arm_l", "position", lambda k: (2.6 * S(math.pi * k), 1.0 * S(math.pi * k), -0.8 * S(math.pi * k)))
p.animate("greet", "body", "rotation", lambda k: (0, 0, 22.5 if 0.3 < k < 0.7 else 0))
p.spawn_style, p.despawn_style = "drop", "rise"
p.save()

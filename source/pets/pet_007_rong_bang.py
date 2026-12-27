"""Rong Bang Con (su thi): rong chibi vay bang ngoi trong vo trung no, canh mang, sung pha le, hoi lanh."""
import math
from PIL import Image, ImageDraw, ImageOps
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, mandala, twinkle, cloud, moving, sweep
from fx import rising

p = Pet(7, "rong_bang", "Rong Bang Con", "[su thi] huyen thoai",
        "Rong con vay bang trong vo trung nut, canh mang tinh the, sung pha le, hoi lanh, hoa tuyet va tru bang")

SKIN, SKIN_D, SKIN_L, BELLY, BELLY_D = "#5fb4e6", "#2f6fae", "#a6e4ff", "#ffe6b8", "#e8b878"
HORN, ICE, WHITE, INK = "#b9f2ff", "#dffaff", "#ffffff", "#13233f"
SHELL, SHELL_D, SPOT, SPOT_D = "#f6f1e4", "#cfc4ae", "#c9b9e8", "#9c86cc"


def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    cx = W // 2
    for x, y in ((cx - 9, 2), (cx - 3, 1), (cx + 3, 2), (cx - 6, 5), (cx, 4), (cx + 6, 5)):   # vay tran
        d.arc([x - 1, y - 2, x + 4, y + 3], 10, 170, fill=SKIN_D)
        d.arc([x, y - 2, x + 3, y + 1], 20, 160, fill=SKIN_L)
    d.polygon([(cx - 1, 7), (cx + 1, 10), (cx - 1, 13), (cx - 3, 10)], fill=ICE, outline=SKIN_D)   # ngoc tran
    for x in (2, W - 7):
        d.ellipse([x, 18, x + 4, 20], fill="#ff9fc0")
    d.rectangle([0, H - 3, W, H], fill=SKIN_L)


def snout(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, 0), (W, 0)], fill=SKIN_L)
    for x in (4, W - 6):
        d.ellipse([x, 2, x + 1, 4], fill=INK)
    d.line([(2, 6), (4, 7), (W - 5, 7), (W - 3, 6)], fill=INK)
    d.point((5, 8), fill=WHITE)
    d.point((W - 6, 8), fill=WHITE)
    d.rectangle([0, H - 1, W, H], fill=BELLY)


def belly(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BELLY)
    for y in range(2, H, 3):
        d.line([(0, y), (W, y)], fill=BELLY_D)
        d.line([(1, y + 1), (W - 2, y + 1)], fill="#fff6dc")


def scaled(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    for row in range(H // 3 + 1):
        for col in range(W // 5 + 2):
            x, y = col * 5 - (row % 2) * 2, row * 3
            d.arc([x, y - 2, x + 4, y + 2], 0, 180, fill=SKIN_D)
            d.point((x + 2, y), fill=SKIN_L)


def head_side(front_left):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=SKIN)
        a, b = (0, 1) if front_left else (W - 1, -1)
        for x, y in ((11, 3), (16, 6), (8, 7), (13, 11), (18, 13), (15, 17)):
            px = a + b * x
            d.arc([px - 2, y - 2, px + 2, y + 2], 10, 170, fill=SKIN_D)
            d.point((px, y - 1), fill=SKIN_L)
        d.rectangle([0, H - 3, W, H], fill=SKIN_L)
        d.line([(a, H - 8), (a + b * 6, H - 7)], fill=SKIN_D)
        d.ellipse([a + b * 2 - 2, H - 7, a + b * 2 + 2, H - 5], fill="#ff9fc0")
    return fn


def head_back(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    cx = W // 2
    d.polygon([(cx - 4, 0), (cx + 4, 0), (cx + 1, H - 3), (cx - 2, H - 3)], fill=SKIN_D)
    for y in range(3, H - 4, 5):
        d.polygon([(cx, y - 2), (cx + 2, y + 1), (cx, y + 3), (cx - 2, y + 1)], fill=ICE)
    for x, y in ((5, 5), (10, 11), (6, 17), (W - 6, 5), (W - 11, 11), (W - 7, 17)):
        d.arc([x - 2, y - 2, x + 2, y + 2], 10, 170, fill=SKIN_D)
        d.point((x, y - 1), fill=SKIN_L)
    d.rectangle([0, H - 3, W, H], fill=SKIN_L)


def shell_art(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SHELL)
    d.line([(0, H - 1), (W, H - 1)], fill=SHELL_D)
    d.line([(0, H - 2), (W, H - 2)], fill=SHELL_D)
    for x, y, r in ((0.18, 0.4, 3), (0.62, 0.62, 2.4), (0.85, 0.25, 2), (0.4, 0.2, 1.4)):
        d.ellipse([W * x - r, H * y - r, W * x + r, H * y + r], fill=SPOT, outline=SPOT_D)
        d.point((W * x - 1, H * y - 1), fill=WHITE)
    d.line([(W * 0.45, H), (W * 0.5, H * 0.65), (W * 0.44, H * 0.5), (W * 0.52, H * 0.3)], fill=SPOT_D)


def tooth(d, t, W, H):
    d.polygon([(0, H), (0, H - 2), (W // 2, 0), (W - 1, H - 2), (W - 1, H)], fill=SHELL, outline=SHELL_D)
    d.line([(1, H - 1), (W - 2, H - 1)], fill=SHELL)


def wing(mirror):
    def art(t):
        w, h = 34, 30
        img = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(img)
        root, elbow = (2, 20), (14, 4)
        tips = [(33, 1), (32, 14), (26, 23), (16, 28)]
        web = [root, elbow, tips[0], (27, 9), tips[1], (24, 15), tips[2], (16, 20), tips[3], (8, 22)]
        d.polygon(web, fill=(143, 216, 245, 235))
        d.polygon([elbow, tips[0], (27, 9), tips[1], (20, 12)], fill=(184, 236, 255, 235))
        for tip in tips:
            d.line([elbow, tip], fill=SKIN_D, width=2)
            d.point(tip, fill=WHITE)
        d.line([root, elbow], fill=SKIN_D, width=3)
        d.line([root, elbow], fill=SKIN)
        for a, b in zip(tips, tips[1:]):
            d.line([a, ((a[0] + b[0]) // 2 - 2, (a[1] + b[1]) // 2 - 2), b], fill=(255, 255, 255, 220))
        d.polygon([(elbow[0] - 2, elbow[1]), (elbow[0] - 1, 0), (elbow[0] + 2, elbow[1])], fill=ICE, outline=SKIN_D)
        img = sweep(img, t)
        return ImageOps.mirror(img) if mirror else img
    return moving(art)


def icicle(d, t, W, H):
    d.polygon([(W / 2, 0), (W - 1, H * 0.6), (W / 2, H - 1), (0, H * 0.6)], fill="#8fd8f5", outline=SKIN_D)
    d.polygon([(W / 2, 1), (1, H * 0.6), (W / 2, H * 0.7)], fill=ICE)
    d.line([(W / 2, 2), (W / 2, H - 3)], fill=WHITE)


def flake(seed):
    def art(t):
        img = Image.new("RGBA", (13, 13))
        d = ImageDraw.Draw(img)
        for i in range(6):
            a = TAU * i / 6 + t * TAU / 6
            end = (6 + 6 * math.cos(a), 6 + 6 * S(a))
            d.line([(6, 6), end], fill=ICE)
            mx, my = 6 + 3.6 * math.cos(a), 6 + 3.6 * S(a)
            for da in (0.9, -0.9):
                d.line([(mx, my), (mx + 2 * math.cos(a + da), my + 2 * S(a + da))], fill="#9fe6ff")
        d.point((6, 6), fill=WHITE)
        return img
    return moving(art)


scale_side = draw(22, 18, scaled)
belly_art = draw(14, 16, belly)

# ---------------- than ----------------
p.box("body", (0, 10, 0.5), (6, 5, 5.6), SKIN, mat="scale", art={"east": scale_side, "west": scale_side, "south": draw(22, 18, scaled)})
p.box("body", (0, 9.8, -2.45), (4, 4.2, 0.5), BELLY, art={"north": belly_art})
# nua vo trung: mep rang cua bang tranh trong suot
p.box("body", (0, 5.5, 0.3), (8, 0.9, 8), SHELL)
front, flank = draw(35, 13, shell_art), draw(31, 13, shell_art)
for dx, dz, w, dp, art_f, face_ in ((0, -4, 8.8, 0.8, front, "north"), (0, 4.6, 8.8, 0.8, front, "south"),
                                    (4, 0.3, 0.8, 7.8, flank, "east"), (-4, 0.3, 0.8, 7.8, flank, "west")):
    p.box("body", (dx, 7.2, dz), (w, 3, dp), SHELL, art={face_: art_f})
jag = draw(8, 9, tooth)
for i, x in enumerate((-3.2, -1.1, 1.1, 3.2)):
    h = 2.2 if i % 2 else 1.3
    p.plane("body", (x, 8.7 + h / 2, -4.38), (2.2, h), jag)
    p.plane("body", (x, 8.7 + (3.5 - h) / 2, 4.98), (2.2, 3.5 - h), jag)
    for s in (1, -1):
        p.plane("body", (s * 4.38, 8.7 + h / 2, x + 0.3), (2.2, h), jag, (0, 90, 0))
chip = p.bone("float_manh", (6.4, 4, -4), "root")                    # manh vo vo ra
p.box(chip, (6.4, 4, -4), (2.2, 1.8, 0.5), SHELL, rot=(0, 0, 22.5), art={"north": front})
chip2 = p.bone("float_manh2", (-6.8, 3, -2), "root")
p.box(chip2, (-6.8, 3, -2), (1.6, 1.4, 0.45), SHELL, rot=(0, 45, -22.5), art={"north": flank})

# ---------------- dau ----------------
p.bone("head", (0, 12.5, -0.5), "body")
p.box("head", (0, 16, -0.8), (8.6, 6.8, 6.6), SKIN, mat="scale", art={"north": draw(34, 27, face), "east": draw(22, 22, head_side(False)), "west": draw(22, 22, head_side(True)), "south": draw(29, 23, head_back)})
p.box("head", (0, 14.2, -4.9), (4.6, 2.5, 1.8), SKIN, art={"north": draw(18, 10, snout)})
p.box("head", (0, 12.75, -4.7), (4, 0.5, 1.8), BELLY)
hat = p.bone("anten_vo", (1.6, 19.4, -1), "head")                    # manh vo doi tren dau
p.box(hat, (1.8, 20, -1.2), (4.2, 1.1, 3.8), SHELL, rot=(0, 0, -22.5), art={"north": flank, "south": flank, "up": draw(16, 15, shell_art)})
p.plane(hat, (1.3, 19.5, -3.2), (3.8, 1.3), jag, (0, 0, -22.5))
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.45, 16.5, -4.13), "head")
    p.plane(f"eye_{n}", (s * 2.45, 16.5, -4.15), (2.7, 3), eye("#2aa8e8", "#a8f4ff", INK))
    p.bone(f"lid_{n}", (s * 2.45, 16.5, -4.16), "head")
    p.plane(f"lid_{n}", (s * 2.45, 16.5, -4.18), (2.7, 3), lid(INK))
    # sung pha le ba dot
    p.box("head", (s * 2.9, 20, 0.6), (1.5, 2, 1.5), HORN, mat="crystal", rot=(22.5, 0, 0))
    p.box("head", (s * 2.9, 21.6, 1.6), (1.1, 1.8, 1.1), ICE, mat="crystal", rot=(45, 0, 0), glow=True)
    p.box("head", (s * 2.9, 22.4, 2.9), (0.7, 0.7, 1.6), WHITE, mat="crystal", rot=(22.5, 0, 0), glow=True)
    ear = p.bone(f"ear_{n}", (s * 4.2, 15.8, 0), "head")
    for j, (h, dy) in enumerate(((4.4, 0.9), (3.6, -0.5), (2.6, -1.7))):
        p.plane(ear, (s * (5.1 - j * 0.1), 16 + dy, 0.3 + j * 0.5), (1.5, h), draw(7, 16, icicle), (0, 0, -s * (45 + j * 22.5 if j < 1 else 67.5)), glow=True)
    # canh mang
    w = p.bone(f"wing_{n}", (s * 2.6, 11.8, 3), "body")
    root = (s * 2.6, 12, 3.2)
    p.plane(w, (s * 8.4, 15, 3.2), (12.5, 11), wing(mirror=s > 0), (0, -s * 22.5, 0), root)
    # tay om vien vo
    a = p.bone(f"paw_{n}", (s * 2.2, 10.6, -2.4), "body")
    p.box(a, (s * 2.7, 9.9, -3.3), (1.6, 1.6, 2.4), SKIN, mat="scale")
    p.box(a, (s * 2.7, 9.6, -4.7), (1.9, 1.5, 1.1), SKIN, art={"north": pix(["sssssss", "sssssss", "wsswssw", "wsswssw"], s=SKIN, w=WHITE)})
# gai lung
for i, (bone, y, z, sz) in enumerate((("head", 20.1, 0.9, 1.5), ("head", 18.2, 2.5, 1.4), ("body", 13, 3.5, 1.3), ("body", 10.8, 3.7, 1.1))):
    p.box(bone, (0, y, z), (0.8, sz, sz), ICE, mat="crystal", rot=(45, 0, 0), glow=True)

# ---------------- duoi vat ra ngoai vo ----------------
parent = "body"
for i, (c, w) in enumerate((((3.4, 9.6, 4.4), 2.8), ((5.6, 8.8, 5.2), 2.4), ((7.6, 9.2, 4.4), 1.9), ((8.8, 10.4, 3.2), 1.5))):
    name = f"tail{i}"
    p.bone(name, (c[0] - 1, c[1] - 0.5, c[2]), parent)
    p.box(name, c, (w, w, w), SKIN, mat="scale")
    p.box(name, (c[0], c[1] + w / 2, c[2]), (0.6, 0.9, 0.9), ICE, mat="crystal", rot=(0, 0, 0), glow=True)
    parent = name
for ry in (45, -45):
    p.plane(parent, (9.2, 13, 2.8), (3, 5), draw(9, 17, icicle), (0, ry, 0), glow=True)

# ---------------- hoi lanh, hoa tuyet, tru bang, tran ----------------
br = p.bone("float_hoi", (0, 13.4, -6.4), "head")
p.plane(br, (0, 13, -8.2), (7, 4.4), cloud("#e8fbff", "#a9e4f8", "#7cc8e8", 28, 18), glow=True)
p.animate("idle", "float_hoi", "scale", lambda k: (max(0.01, S(math.pi * (k - 0.55) / 0.3)) if 0.55 < k < 0.85 else 0.01,) * 3)
for i, (x, y, z, sz) in enumerate(((-10, 15, -2, 4.6), (9.5, 20, 0, 3.6), (-7, 23, 3, 3), (10.5, 6, -4, 3.2))):
    f = p.bone(f"float{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (sz, sz), flake(i), glow=True)
crystal_art = draw(11, 24, icicle)
for i, (x, z, h) in enumerate(((-8.5, 1, 7), (8, 6.5, 5.6), (-5, 7, 4.4), (8.8, -3.5, 3.6))):
    for ry in (45, -45):
        p.plane("root", (x, 2 + h / 2, z), (h * 0.46, h), crystal_art, (0, ry, 0), glow=True)
p.bone("circle", (0, 2, 0), "root")
p.plane("circle", (0, 2, 0), (20, 20), mandala(54, "#9fe6ff", WHITE, 6, (150, 220, 255, 60)), facing="y", glow=True)
for i, (x, y, z) in enumerate(((8.6, 13, -5), (-8.5, 8, -5), (5, 24, 2))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.2, 2.2), twinkle(ICE), glow=True)
rising(p, 8, (WHITE, ICE, "#9fe6ff"), 9, 3, 18, 0.55)

# ---------------- chuyen dong ----------------
for anim, (beat, amp) in {"idle": (2, 1.0), "fly": (4, 2.0), "happy": (4, 2.2), "greet": (3, 1.5), "sleep": (1, 0.35)}.items():
    for n in "lr":
        p.animate(anim, f"wing_{n}", "rotation", lambda k: (0, 0, 0))
        p.animate(anim, f"wing_{n}", "scale", lambda k, b=beat, a=amp: (1 - 0.14 * a * (0.5 - 0.5 * math.cos(TAU * b * k)), 1 + 0.05 * a * S(TAU * b * k), 1))
        p.animate(anim, f"wing_{n}", "position", lambda k, b=beat, a=amp: (0, 0.5 * a * S(TAU * b * k), 0))
    for i in range(4):
        p.animate(anim, f"tail{i}", "position", lambda k, i=i, a=amp: (0, 0.28 * a * S(TAU * 2 * k - i), 0.22 * a * S(TAU * 2 * k - i * 0.9)))
    p.animate(anim, "circle", "scale", lambda k, a=amp: (1 + 0.05 * a * S(TAU * 2 * k), 1, 1 + 0.05 * a * S(TAU * 2 * k)))
    p.animate(anim, "float_manh", "position", lambda k, a=amp: (0, 0.9 * S(TAU * k), 0))
    p.animate(anim, "float_manh2", "position", lambda k, a=amp: (0, 0.7 * S(TAU * k + 2), 0))
    p.animate(anim, "anten_vo", "position", lambda k, a=amp: (0, 0.3 * a * abs(S(TAU * 2 * k)), 0))
    p.animate(anim, "anten_vo", "rotation", lambda k: (0, 0, 0))
    if anim not in ("idle", "greet"):
        p.animate(anim, "float_hoi", "scale", lambda k: (0.01, 0.01, 0.01))
# chao: khe miệng phun hoi lanh; vui: nhoai ra khoi vo
p.animate("greet", "float_hoi", "scale", lambda k: (max(0.01, 1.5 * S(math.pi * (k - 0.3) / 0.55)) if 0.3 < k < 0.85 else 0.01,) * 3)
p.animate("greet", "head", "rotation", lambda k: (-22.5 if 0.12 < k < 0.3 else 0, 0, 22.5 if 0.86 < k else 0))
p.animate("happy", "head", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.4 else -22.5 if 0.6 < k < 0.8 else 0))
p.animate("happy", "body", "position", lambda k: (0, 2.6 * abs(S(TAU * 2 * k)), 0))
p.animate("idle", "head", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.42 else 0))
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 22.5))
p.animate("sleep", "head", "position", lambda k: (0, -1.2 + 0.3 * S(TAU * k), 0))
p.spawn_style, p.despawn_style = "pop", "rise"
p.save()

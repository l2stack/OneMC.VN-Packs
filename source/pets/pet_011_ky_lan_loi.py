"""Ky Lan Loi Dinh (huyen thoai): lan vay ngoc, gac vang, bom lua dien, trong sam, may duoi mong."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, mandala, twinkle, bolt, flame, cloud
from fx import rising

p = Pet(11, "ky_lan_loi", "Ky Lan Loi Dinh", "[huyen thoai] thu",
        "Ky lan vay ngoc lam, gac vang re nhanh, bom lua dien, trong sam xoay, long chau, may duoi mong, tran loi phap")

SKIN, SKIN_D, SCALE, BELLY, BELLY_D = "#2c6c94", "#1b3f66", "#4ba7c4", "#ffe9bd", "#e0b86e"
GOLD, GOLD_D, GOLD_L, RED, RED_D = "#ffc93a", "#a86e14", "#fff0a0", "#d8453c", "#8e2430"
CYAN, CYAN_L, BLUE, WHITE, INK = "#4fd8ff", "#dffcff", "#2f7be0", "#ffffff", "#10223c"


def scales(W, H, base=SKIN, lite=SCALE, dark=SKIN_D):
    img = Image.new("RGBA", (W, H), base)
    d = ImageDraw.Draw(img)
    for row in range(-1, H // 4 + 2):
        for col in range(-1, W // 6 + 2):
            x, y = col * 6 + (row % 2) * 3, row * 4
            d.pieslice([x, y - 3, x + 6, y + 5], 0, 180, fill=base, outline=dark)
            d.arc([x + 1, y - 2, x + 5, y + 3], 40, 140, fill=lite)
    return img


def scale_art(W, H, belly=False):
    def art(t):
        img = scales(W, H)
        d = ImageDraw.Draw(img)
        if belly:  # yem bung xep lop o mat duoi
            d.rectangle([0, H - 4, W, H], fill=BELLY)
            for x in range(2, W, 4):
                d.line([(x, H - 4), (x, H)], fill=BELLY_D)
        d.line([(0, 0), (W, 0)], fill=SCALE)
        return img
    return art


def face(d, t, W, H):
    img = scales(W, H)
    d._image.paste(img, (0, 0))
    d.rectangle([4, 7, W - 5, H], fill=SKIN)
    for s0, s1 in ((3, 13), (W - 4, W - 14)):                       # long may lua vang
        d.polygon([(s0, 1), (s1, 7), (s1, 9), (s0, 5)], fill=GOLD, outline=GOLD_D)
    cx = W // 2
    d.polygon([(cx, 1), (cx + 4, 6), (cx, 11), (cx - 4, 6)], fill=GOLD, outline=GOLD_D)   # an loi tren tran
    d.polygon([(cx + 1, 3), (cx - 2, 7), (cx, 7), (cx - 1, 10), (cx + 2, 5), (cx, 5)], fill=CYAN_L)
    d.rectangle([2, H - 4, W - 3, H], fill=SCALE)


def snout_front(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SCALE)
    d.line([(0, 0), (W, 0)], fill="#8fd8e8")
    for x in (3, W - 6):
        d.ellipse([x, 2, x + 2, 4], fill=INK)
    d.rectangle([0, H - 5, W, H], fill=BELLY)
    d.line([(1, H - 5), (W - 2, H - 5)], fill=INK)
    for x in (3, W - 5):
        d.polygon([(x, H - 4), (x + 2, H - 4), (x + 1, H - 1)], fill=WHITE)


def plate(d, t, W, H):
    """Giap vang khac loi van."""
    d.polygon([(0, 0), (W - 1, 0), (W - 1, H * 0.55), (W // 2, H - 1), (0, H * 0.55)], fill=GOLD, outline=GOLD_D)
    d.line([(1, 1), (W - 2, 1)], fill=GOLD_L)
    cx, cy = W // 2, H // 2 - 1
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=BLUE, outline=GOLD_D)
    d.point((cx - 1, cy - 1), fill=CYAN_L)
    for dx in (-6, 6):
        d.line([(cx + dx, 3), (cx + dx // 2, 6), (cx + dx, 8)], fill=GOLD_D)


def drum(d, t, W, H):
    d.ellipse([0, 0, W - 1, H - 1], fill=RED_D)
    d.ellipse([1, 1, W - 2, H - 2], fill=GOLD)
    d.ellipse([2, 2, W - 3, H - 3], fill=BELLY)
    cx, cy = W / 2 - 0.5, H / 2 - 0.5
    for i in range(3):                                              # tam dai cuc xoay
        a = TAU * i / 3 + t * TAU / 3
        d.pieslice([cx - 4, cy - 4, cx + 4, cy + 4], math.degrees(a), math.degrees(a) + 60, fill=RED)
    d.ellipse([cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5], fill=GOLD_D)
    for i in range(10):
        a = TAU * i / 10
        d.point((cx + (W / 2 - 2) * math.cos(a), cy + (H / 2 - 2) * S(a)), fill=GOLD_D)


drum_art = draw(14, 14, drum, animated=True)
mane = [flame(BLUE, CYAN, CYAN_L, 16, 22, i) for i in range(3)]

# ---------------- than ----------------
p.box("body", (0, 10.8, 2), (6.4, 5.4, 8.6), SKIN, art={"east": scale_art(26, 16, True), "west": scale_art(26, 16, True),
                                                        "up": scale_art(19, 26), "south": scale_art(19, 16)})
p.box("body", (0, 7.95, 2), (4.8, 0.6, 7.6), BELLY, mat="soft")
p.box("body", (0, 11.6, -2.7), (5.8, 5.8, 2), SKIN, art={"north": scale_art(17, 17), "east": scale_art(6, 17), "west": scale_art(6, 17)})
for i in range(4):                                                   # yem uc xep lop
    p.box("body", (0, 8.8 + i * 1.15, -3.85 - (0.12 if i % 2 else 0)), (3.8 - i * 0.35, 0.95, 0.4), BELLY if i % 2 else BELLY_D)
for s in (1, -1):
    for z in (-1.4, 5.0):                                            # giap vai, giap hong
        p.box("body", (s * 3.35, 11.6, z), (0.35, 3.8, 3.4), GOLD, mat="gold",
              art={"east" if s > 0 else "west": draw(17, 19, plate)})
for i, z in enumerate((-1.2, 0.8, 2.8, 4.8)):                        # vay lung vang
    p.box("body", (0, 13.9, z), (0.9, 1.5, 1.3), GOLD, mat="gold")
    p.box("body", (0, 14.8, z + 0.3), (0.55, 0.7, 0.7), GOLD_L, mat="crystal", glow=True)

# ---------------- co, dau ----------------
p.bone("head", (0, 13.5, -2.8), "body")
p.box("head", (0, 14.4, -3.6), (4, 3.6, 3.4), SKIN, mat="scale")
p.box("head", (0, 18.2, -4.6), (8, 6.4, 5.8), SKIN, mat="scale", art={"north": draw(32, 26, face)})
p.box("head", (0, 16.2, -8.2), (4.8, 2.8, 1.8), SCALE, art={"north": draw(19, 11, snout_front)})
p.box("head", (0, 14.65, -7.6), (4.2, 0.7, 2.4), BELLY)
p.box("head", (0, 17.75, -8.3), (2, 0.6, 1.4), GOLD, mat="gold")
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.2, 19, -7.55), "head")
    p.plane(f"eye_{n}", (s * 2.2, 18.9, -7.56), (2.5, 2.7), eye("#ffb400", "#fff27a", INK, slit=True), glow=True)
    p.bone(f"lid_{n}", (s * 2.2, 19, -7.57), "head")
    p.plane(f"lid_{n}", (s * 2.2, 18.9, -7.58), (2.5, 2.7), lid(GOLD_L))
    p.box("head", (s * 2.5, 16.6, -7.6), (0.9, 1.4, 1.2), GOLD, mat="gold")
    # tai vay ca
    ear = p.bone(f"ear_{n}", (s * 4, 19.4, -3.6), "head")
    p.box(ear, (s * 4.9, 20, -3.4), (2, 1.4, 0.5), SKIN, mat="scale")
    p.box(ear, (s * 6.1, 20.5, -3.4), (1, 0.8, 0.45), CYAN, mat="crystal", glow=True)
    # gac vang re nhanh
    p.box("head", (s * 2.2, 22.4, -4), (1.1, 2.4, 1.1), GOLD_D, mat="gold")
    p.box("head", (s * 2.8, 24.4, -4), (0.95, 2.2, 0.95), GOLD, mat="gold", rot=(0, 0, -s * 22.5))
    p.box("head", (s * 3.9, 26.2, -4), (0.75, 2.2, 0.75), GOLD_L, mat="gold", rot=(0, 0, -s * 45))
    p.box("head", (s * 1.8, 25.3, -4), (0.7, 2.2, 0.7), GOLD_L, mat="gold", rot=(0, 0, s * 22.5))
    p.box("head", (s * 4.2, 24.3, -4), (1.8, 0.65, 0.65), GOLD, mat="gold", rot=(0, 0, s * 22.5))
    p.box("head", (s * 2.7, 24.5, -3), (0.6, 2, 0.6), GOLD, mat="gold", rot=(45, 0, 0))
    p.box("head", (s * 5.3, 27.4, -4), (0.6, 0.6, 0.6), CYAN_L, mat="crystal", glow=True, rot=(0, 0, 45))
    # rau rong uon
    w = p.bone(f"anten_{n}", (s * 2.2, 16.6, -8.8), "head")
    for c, size in (((3.3, 16.3, -8.9), (2.2, 0.4, 0.4)), ((4.9, 16.7, -8.6), (1.6, 0.35, 0.35)), ((6, 17.7, -8.1), (0.3, 1.8, 0.3))):
        p.box(w, (s * c[0], c[1], c[2]), size, GOLD_L, mat="gold", glow=True)
    p.box(w, (s * 6, 18.9, -7.9), (0.6, 0.6, 0.6), CYAN_L, mat="crystal", glow=True)
    # ma long
    p.plane("head", (s * 4.6, 16.2, -5.2), (3.2, 3.8), mane[1 if s > 0 else 2], (0, 0, s * -22.5), glow=True)
# bom lua dien: tam tranh doc song lung dau-co, hai lop
for i, (y, z, w, h) in enumerate(((23.2, -3.0, 5.6, 5.4), (21.0, -1.0, 6.4, 6.4), (17.8, -0.4, 6.0, 6.0), (15.4, 0.4, 5.0, 5.0))):
    b = p.bone(f"mane{i}", (0, y - h / 2, z), "head")
    for ry in (45, -45):
        p.plane(b, (0, y, z), (w, h), mane[i % 3], (0, ry, 0), glow=True)
    p.box(b, (0, y - h * 0.28, z), (0.5, h * 0.5, 1.6), CYAN, mat="energy", glow=True)

# ---------------- chan ----------------
cl = cloud()
for s, n in ((1, "l"), (-1, "r")):
    for z, kind in ((-1.8, "paw"), (5.2, "leg")):
        b = p.bone(f"{kind}_{n}", (s * 2.3, 9.4, z), "body")
        p.box(b, (s * 2.45, 8.2, z), (2.3, 3.2, 2.8), SKIN, mat="scale")
        p.box(b, (s * 2.45, 5.9, z), (1.7, 2, 1.8), SKIN_D, mat="scale")
        p.box(b, (s * 2.45, 6.85, z - 0.1), (2.1, 0.55, 2.2), GOLD, mat="gold")
        p.box(b, (s * 2.45, 4.45, z - 0.25), (2.1, 1.2, 2.4), GOLD_D, mat="gold")
        p.box(b, (s * 2.45, 4.2, z - 1.55), (1.5, 0.7, 0.3), GOLD_L, mat="gold")
        p.plane(b, (s * 2.45, 6.6, z + 1.9), (2.4, 3.4), mane[2], glow=True)
        c = p.bone(f"float_may{n}{kind}", (s * 2.8, 2.6, z), "root")
        p.box(c, (s * 2.8, 2.7, z), (2.8, 1.1, 2.6), "#eef4ff", mat="soft")
        p.plane(c, (s * 2.8, 3.0, z - 1.45), (5, 3), cl)
        p.plane(c, (s * 2.8, 2.2, z), (4.8, 4.4), cl, facing="y")

# ---------------- duoi ----------------
parent = "body"
for i, (y, z, w) in enumerate(((11.8, 7.0, 2.3), (12.8, 8.6, 1.9), (14.4, 9.7, 1.6), (16.2, 9.9, 1.4))):
    name = f"tail{i}"
    p.bone(name, (0, y - 0.8, z - 0.8), parent)
    p.box(name, (0, y, z), (w, w + 0.4, w), SKIN, mat="scale")
    p.box(name, (0, y, z + w / 2), (0.6, 0.9, 0.7), GOLD, mat="gold")
    parent = name
tip = flame(BLUE, CYAN, CYAN_L, 22, 26, 1)
for ry in (45, -45):
    p.plane(parent, (0, 20, 10.2), (7.5, 8.5), tip, (0, ry, 0), glow=True)

# ---------------- trong sam, long chau, set ----------------
p.bone("drums", (0, 16, 7), "body")
for i in range(6):
    a = math.radians(90 + 60 * i)
    x, y = 11 * math.cos(a), 16 + 11 * S(a)
    d = p.bone(f"float_trong{i}", (x, y, 7), "drums")
    p.box(d, (x, y, 7), (3, 3, 1.2), RED, art={"north": drum_art, "south": drum_art})
    p.plane(d, (x, y, 6.35), (4, 4), drum_art)
p.bone("halo", (0, 16, 7.6), "body")
p.plane("halo", (0, 16, 7.8), (22, 22), mandala(58, GOLD, CYAN, 6, (90, 190, 255, 35)), glow=True)
pearl = p.bone("float_chau", (-8, 11, -6), "root")
p.box(pearl, (-8, 10.6, -6), (2, 2, 2), CYAN, mat="crystal", glow=True)
p.plane(pearl, (-8, 10.6, -7.1), (5, 5), mandala(22, GOLD_L, CYAN_L, 4, (120, 220, 255, 60)), glow=True)
for i, (x, y, z, h) in enumerate(((10, 23, -2, 9), (-10.5, 15, 0, 8), (8.5, 7, 4, 6), (-8, 25, 3, 7))):
    b = p.bone(f"float_set{i}", (x, y, z), "root")
    p.plane(b, (x, y, z), (h * 0.47, h), bolt(CYAN_L, CYAN, i * 3), glow=True)
p.bone("circle", (0, 0.8, 1), "root")
p.plane("circle", (0, 0.8, 1), (20, 20), mandala(54, CYAN, GOLD_L, 8, (80, 200, 255, 40)), facing="y", glow=True)
for i, (x, y, z) in enumerate(((-9, 6, -6), (9.5, 17, -5), (-6, 29, 0), (5, 28, -3))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.4, 2.4), twinkle(CYAN_L if i % 2 else GOLD_L), glow=True)
rising(p, 8, (CYAN_L, GOLD_L, CYAN), 8, 2, 16, 0.6)

# ---------------- chuyen dong ----------------
for anim, (beat, amp) in {"idle": (2, 1.0), "fly": (2, 1.6), "happy": (4, 1.8), "greet": (2, 1.2), "sleep": (1, 0.35)}.items():
    for i in range(4):
        p.animate(anim, f"mane{i}", "scale", lambda k, i=i, a=amp, b=beat: (1 + 0.1 * a * S(TAU * b * 2 * k - i), 1 + 0.16 * a * S(TAU * b * 2 * k - i * 1.3), 1))
        p.animate(anim, f"mane{i}", "rotation", lambda k: (0, 0, 0))
    for i in range(6):
        p.animate(anim, f"float_trong{i}", "scale", lambda k, i=i, a=amp: (1 + 0.28 * a * max(0, S(TAU * (2 * k - i / 6))) ** 4,) * 3)
        p.animate(anim, f"float_trong{i}", "position", lambda k, i=i: (0, 0.35 * S(TAU * 2 * k + i), 0))
    p.animate(anim, "halo", "scale", lambda k, a=amp: (1 + 0.04 * a * S(TAU * 4 * k),) * 3)
    p.animate(anim, "float_chau", "position", lambda k, a=amp: (1.6 * a * S(TAU * k), 1.2 * a * S(TAU * 2 * k), 0))
    p.animate(anim, "circle", "scale", lambda k, a=amp: (1 + 0.06 * a * S(TAU * 2 * k), 1, 1 + 0.06 * a * S(TAU * 2 * k)))
    for i in range(4):
        p.animate(anim, f"float_set{i}", "scale", lambda k, i=i, a=amp: (1.1, 1.1, 1.1) if (int(k * 16) * 5 + i * 3) % 7 < 4 else (0.01, 0.01, 0.01))
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"anten_{n}", "position", lambda k, s=s, a=amp: (0, 0.35 * a * S(TAU * 2 * k + s), 0))
        p.animate(anim, f"anten_{n}", "rotation", lambda k: (0, 0, 0))
        for kind in ("paw", "leg"):
            p.animate(anim, f"float_may{n}{kind}", "scale", lambda k, ph=s + (kind == "leg") * 1.6, a=amp: (1 + 0.12 * a * S(TAU * 3 * k + ph), 1 - 0.08 * a * S(TAU * 3 * k + ph), 1 + 0.12 * a * S(TAU * 3 * k + ph)))
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 if 0.12 < k < 0.34 else -22.5 if 0.52 < k < 0.74 else 0, 0))
p.animate("greet", "head", "rotation", lambda k: (22.5 if 0.2 < k < 0.45 or 0.6 < k < 0.82 else 0, 0, 0))
p.animate("greet", "paw_r", "rotation", lambda k: (-45 if 0.15 < k < 0.85 else -22.5 if 0.05 < k < 0.95 else 0, 0, 0))
p.animate("greet", "paw_r", "position", lambda k: (0, 1.0 * S(math.pi * k) + 0.6 * S(TAU * 4 * k) * S(math.pi * k), -0.8 * S(math.pi * k)))
p.animate("happy", "body", "rotation", lambda k: (-22.5 if 0.2 < k < 0.8 else 0, 0, 0))
p.animate("happy", "head", "rotation", lambda k: (22.5 if 0.3 < k < 0.7 else 0, 0, 0))
for n in "lr":
    p.animate("happy", f"paw_{n}", "rotation", lambda k, s=1 if n == "l" else -1: (-45 if 0.2 < k < 0.8 and S(TAU * 3 * k) * s > 0 else -22.5 if 0.15 < k < 0.85 else 0, 0, 0))
p.animate("fly", "paw_l", "rotation", lambda k: (45, 0, 0))
p.animate("fly", "paw_r", "rotation", lambda k: (45, 0, 0))
p.animate("fly", "leg_l", "rotation", lambda k: (45, 0, 0))
p.animate("fly", "leg_r", "rotation", lambda k: (45, 0, 0))
for i in range(4):
    p.animate("fly", f"tail{i}", "position", lambda k, i=i: (0.5 * i * S(TAU * k - i * 0.8), 0, 0))
p.spawn_style, p.despawn_style = "comet", "rise"
p.save()

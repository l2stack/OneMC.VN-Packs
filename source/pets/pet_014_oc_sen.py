"""Oc Sen Mang Nha (thuong): oc sen ngoc lam, vo xoan ve tay, can nha go co cua so sang va khoi."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, cloud, moving, twinkle

p = Pet(14, "oc_sen", "Oc Sen Mang Nha", "[thuong] con vat",
        "Oc sen lam mem mai, vo xoan ve tay co reu, cong nha nho mai ngoi, cua so sang, ong khoi nha khoi, nam va hoa moc tren vo")

BODY, BODY_D, BODY_L, BELLY, INK = "#8fd0c4", "#5aa89e", "#bfeadf", "#d9f2e6", "#22161c"
SHELL, SHELL_D, SHELL_L, ROOF, ROOF_D, WALL, WOOD = "#d9894a", "#9a5428", "#f8c884", "#b8434f", "#7e2836", "#fdf0d5", "#7a4a2a"


def spiral(flip):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=(0, 0, 0, 0))
        d.ellipse([0, 0, W - 1, H - 1], fill=SHELL, outline=SHELL_D)
        cx, cy = W / 2 + (-2 if flip else 2), H / 2 + 1
        pts = []
        for i in range(110):
            a = i * 0.17
            r = 0.8 + i * (W * 0.46) / 110
            pts.append((cx + (-r if flip else r) * math.cos(a), cy + r * S(a)))
        d.line(pts, fill=SHELL_D, width=2)
        d.line([(x, y - 1.6) for x, y in pts], fill=SHELL_L)
        d.arc([2, 2, W - 3, H - 3], 200, 300, fill="#fff0cc", width=2)
    return fn


def ridge(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SHELL)
    for y in range(1, H, 4):
        d.line([(0, y), (W, y)], fill=SHELL_D)
        d.line([(0, y + 1), (W, y + 1)], fill=SHELL_L)
    for x, y in ((2, 3), (W - 5, H - 6), (W // 2, 8)):
        d.ellipse([x, y, x + 3, y + 2], fill="#7ab04a")


def house_front(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WALL)
    d.rectangle([0, 0, W - 1, H - 1], outline=WOOD)
    d.line([(0, 4), (W, 4)], fill=WOOD)
    d.rectangle([W // 2 - 2, H - 7, W // 2 + 1, H], fill=WOOD, outline="#4a2a16")
    d.point((W // 2, H - 4), fill="#ffd45e")
    glow = int(215 + 40 * S(TAU * t))
    for x in (2, W - 5):
        d.rectangle([x, 6, x + 2, 8], fill=(255, glow, 100), outline=WOOD)
    d.ellipse([W // 2 - 1, 1, W // 2 + 1, 3], fill="#9fe0ff", outline=WOOD)


house_front.animated = True


def house_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WALL)
    d.rectangle([0, 0, W - 1, H - 1], outline=WOOD)
    d.line([(0, 4), (W, 4)], fill=WOOD)
    d.rectangle([W // 2 - 2, 6, W // 2 + 2, 9], fill="#ffd96a", outline=WOOD)
    d.line([(W // 2, 6), (W // 2, 9)], fill=WOOD)
    d.line([(W // 2 - 3, 10), (W // 2 + 3, 10)], fill="#5c9e4a")
    d.point((W // 2 - 2, 10), fill="#ff8aa8")
    d.point((W // 2 + 1, 10), fill="#ff8aa8")


def tiles(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ROOF)
    for row in range(H // 3 + 1):
        for col in range(W // 4 + 2):
            x, y = col * 4 - (row % 2) * 2, row * 3
            d.arc([x, y - 2, x + 3, y + 2], 0, 180, fill=ROOF_D)
            d.point((x + 1, y), fill="#d8606a")


def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BODY)
    d.line([(0, 0), (W, 0)], fill=BODY_L)
    for x in (1, W - 6):
        d.ellipse([x, H - 8, x + 4, H - 6], fill="#ff8f9c")
    cx = W // 2
    d.line([(cx - 3, H - 6), (cx - 1, H - 4), (cx, H - 4), (cx + 2, H - 6)], fill=INK)
    d.rectangle([0, H - 2, W, H], fill=BELLY)


def body_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BODY)
    for x, y in ((4, 2), (11, 4), (19, 2), (26, 5), (32, 3)):
        d.ellipse([x, y, x + 2, y + 1], fill=BODY_D)
    d.line([(0, H - 2), (W, H - 2)], fill=BELLY)
    d.line([(0, H - 1), (W, H - 1)], fill=BELLY)
    d.line([(0, 0), (W, 0)], fill=BODY_L)


flower = pix([".p.p.", "ppypp", ".yyy.", "ppypp", ".p.p."], p="#ff9ec4", y="#ffd45e")


# ---------------- than oc ----------------
p.box("body", (0, 6.6, 0), (5.4, 2.6, 11), BODY, mat="skin", art={"east": draw(34, 8, body_side), "west": draw(34, 8, body_side)})
p.box("body", (0, 5.1, 0), (6.2, 0.6, 11.8), BELLY, mat="soft")
p.box("body", (0, 6.3, 6.3), (3.8, 1.8, 2), BODY, mat="skin")
p.bone("tail0", (0, 6, 7), "body")
p.box("tail0", (0, 5.9, 8.1), (2.4, 1.2, 1.9), BODY, mat="skin")
p.box("tail0", (0, 5.6, 9.5), (1.2, 0.7, 1.2), BODY_L)
# co va dau
p.bone("head", (0, 7.5, -4), "body")
p.box("head", (0, 9.9, -4.9), (6.2, 5.4, 4.6), BODY, mat="skin", art={"north": draw(19, 16, face)})
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.7, 10.8, -7.23), "head")
    p.plane(f"eye_{n}", (s * 1.7, 10.8, -7.25), (2.2, 2.4), eye("#1f8a7a", "#a8fff0", INK))
    p.bone(f"lid_{n}", (s * 1.7, 10.8, -7.27), "head")
    p.plane(f"lid_{n}", (s * 1.7, 10.8, -7.29), (2.2, 2.4), lid(INK))
    a = p.bone(f"anten_{n}", (s * 1.7, 12.5, -5), "head")
    p.box(a, (s * 1.9, 14, -5), (0.7, 3, 0.7), BODY, mat="skin", rot=(0, 0, -s * 22.5))
    p.box(a, (s * 2.55, 15.8, -5), (1.6, 1.6, 1.6), BELLY, mat="soft")
    p.box(a, (s * 2.55, 15.8, -5.85), (0.7, 0.7, 0.2), "#ff8f9c")

# ---------------- vo xoan ----------------
rd = draw(15, 20, ridge)
p.box("body", (0, 11.3, 2), (5, 6.8, 7.8), SHELL, art={"north": rd, "south": rd, "up": draw(15, 23, ridge)})
p.box("body", (0, 11.3, 2), (4.6, 8.2, 6), SHELL, art={"north": rd, "south": rd, "up": draw(14, 18, ridge)})
p.plane("body", (2.7, 11.3, 2), (8.6, 8.6), draw(30, 30, spiral(False)), (0, 90, 0))
p.plane("body", (-2.7, 11.3, 2), (8.6, 8.6), draw(30, 30, spiral(True)), (0, 90, 0))

# ---------------- can nha ----------------
hf, hs, tl = draw(13, 11, house_front, animated=True), draw(12, 11, house_side), draw(16, 18, tiles)
p.box("body", (0, 16.9, 2), (4.2, 3.4, 3.8), WALL, art={"north": hf, "south": hs, "east": hs, "west": hs})
for s in (1, -1):
    p.box("body", (s * 1.3, 19.3, 2), (3.4, 0.6, 4.8), ROOF, rot=(0, 0, -s * 45), art={"up": tl})
p.box("body", (0, 19.3, 2), (1.9, 1.3, 3.8), WALL)
p.box("body", (0, 20.6, 2), (0.9, 0.6, 5), ROOF_D, mat="wood")
p.box("body", (1.4, 20.3, 3.2), (1, 2.4, 1), "#8a8a96", mat="metal")
p.box("body", (1.4, 21.6, 3.2), (1.35, 0.4, 1.35), "#5a5a66", mat="metal")
# nam, hoa, cay tren vo
p.box("body", (-1.6, 16, 5), (0.6, 1.3, 0.6), WALL)
p.box("body", (-1.6, 16.9, 5), (1.8, 0.8, 1.8), ROOF, mat="soft")
p.box("body", (-1.6, 17.45, 5), (1, 0.4, 1), ROOF)
p.plane("body", (1.7, 16.2, -0.5), (1.6, 1.6), flower)
p.box("body", (1.7, 15.4, -0.45), (0.3, 1, 0.3), "#5c9e4a", mat="leaf")
puff = cloud("#ffffff", "#dfe4f0", "#b8c0d4", 14, 11)
for i in range(3):
    g = p.bone(f"float{i}", (1.4, 22.5, 3.2), "body")
    p.plane(g, (1.4, 22.5, 3.2), (2.4, 1.9), puff)
    for anim, n in (("idle", 2), ("fly", 1), ("happy", 3), ("greet", 2), ("sleep", 1)):
        p.animate(anim, g, "position", lambda k, i=i, n=n: (1.4 * S(math.pi * ((k * n + i / 3) % 1)), 4.5 * ((k * n + i / 3) % 1), 0))
        p.animate(anim, g, "scale", lambda k, i=i, n=n: (max(0.01, 1.3 * S(math.pi * ((k * n + i / 3) % 1))),) * 3)
for i, (x, y, z) in enumerate(((-7.5, 17, -3), (8, 9, -4))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (1.8, 1.8), twinkle("#e8fff6"), glow=True)

# ---------------- chuyen dong: bo nhap nho, hai mat con do theo ----------------
for anim, (beat, amp) in {"idle": (2, 1.0), "fly": (3, 1.3), "happy": (4, 1.8), "greet": (2, 1.2), "sleep": (1, 0.4)}.items():
    p.animate(anim, "body", "scale", lambda k, n=beat, a=amp: (1, 1 - 0.02 * a * S(TAU * n * k), 1 + 0.03 * a * S(TAU * n * k)))
    p.animate(anim, "head", "position", lambda k, n=beat, a=amp: (0, 0.2 * a * S(TAU * n * k - 1), -0.4 * a * S(TAU * n * k)))
    for n_, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"anten_{n_}", "rotation", lambda k: (0, 0, 0))
        p.animate(anim, f"anten_{n_}", "position", lambda k, s=s, a=amp: (0.35 * a * S(TAU * 2 * k + s), 0.3 * a * S(TAU * 3 * k + s), 0))
    p.animate(anim, "tail0", "position", lambda k, a=amp: (0.35 * a * S(TAU * 2 * k), 0, 0))
p.animate("greet", "head", "rotation", lambda k: (0, 0, 22.5 if 0.18 < k < 0.4 else -22.5 if 0.6 < k < 0.82 else 0))
p.animate("happy", "body", "position", lambda k: (0, 2.4 * abs(S(TAU * 2 * k)), 0))
p.animate("happy", "head", "rotation", lambda k: (-22.5 if 0.2 < k < 0.8 else 0, 0, 0))
p.animate("sleep", "head", "position", lambda k: (0, -1.4 + 0.2 * S(TAU * k), 1.2))
p.spawn_style, p.despawn_style = "rise", "drop"
p.save()

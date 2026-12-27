"""Tieu Hanh Tinh Vanh Dai (su thi): hanh tinh khi soc chay, vanh dai bang xoay, mu ngu, mat trang, ve tinh, sao choi."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, mandala, twinkle, flame, moving
from fx import rising

p = Pet(9, "hanh_tinh", "Tieu Hanh Tinh Vanh Dai", "[su thi] thien the",
        "Hanh tinh khi ngu gat: soc may chay, mat bao do, vanh dai bang xoay, mu ngu sao, mat trang cuoi, ve tinh, sao choi")

ORANGE, CREAM, RUST, PEACH, ROSE = "#f29b4b", "#ffd99a", "#c4623a", "#ffb866", "#e07a4a"
RING_A, RING_B, RING_C, INK = "#9fd6e8", "#6f8fd0", "#e8d8ff", "#2a1a2e"
NIGHT, NIGHT_D, GOLD, GOLD_L = "#4a3aa8", "#2e2270", "#ffd34d", "#fff2b0"


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def band(base, stripe, lite, seed, w, h, storm=False):
    """Soc may khi: chu ky 8 px, truot 1 px moi frame nen hanh tinh nhu dang tu quay."""
    def art(t):
        img = Image.new("RGBA", (w, h), base)
        px = img.load()
        shift = int(round(t * 8)) % 8
        for x in range(w):
            u = (x + shift + seed * 3) % 8
            wave = (0, 0, 1, 1, 1, 0, -1, -1)[u]
            for y in range(h):
                v = y + wave
                if v % 5 == 2:
                    px[x, y] = rgb(stripe) + (255,)
                elif v % 5 == 4 and u < 5:
                    px[x, y] = rgb(lite) + (255,)
        if storm:
            d = ImageDraw.Draw(img)
            cx = (w // 2 + shift * 2) % (w + 8) - 4
            d.ellipse([cx - 4, h // 2 - 3, cx + 4, h // 2 + 2], fill="#b8403a", outline="#ffcf9a")
            d.arc([cx - 2, h // 2 - 2, cx + 2, h // 2 + 1], 0, 270, fill="#ffcf9a")
        return img
    return moving(art)


def ice_ring(size):
    """Vanh dai nhieu dai, lom dom da bang, xoay ngay trong texture."""
    def art(t):
        img = Image.new("RGBA", (size, size))
        d = ImageDraw.Draw(img)
        c = size / 2 - 0.5
        for r0, r1, col in ((0.66, 0.73, RING_B), (0.75, 0.86, RING_A), (0.88, 0.9, RING_C), (0.93, 1.0, RING_B)):
            for k in range(int((r1 - r0) * c) + 1):
                r = r0 * c + k
                d.ellipse([c - r, c - r, c + r, c + r], outline=col)
        for i in range(48):
            a = TAU * (i / 48 + t / 8)
            r = c * (0.69 + (i * 7 % 10) / 34)
            x, y = c + r * math.cos(a), c + r * S(a)
            big = i % 6 == 0
            d.rectangle([x, y, x + (1 if big else 0), y + (1 if big else 0)], fill="#ffffff" if i % 2 else "#4b5f9a")
        return img
    return moving(art)


def mouth(d, t, W, H):
    d.line([(1, 2), (3, 4), (W - 4, 4), (W - 2, 2)], fill=INK)
    d.polygon([(4, 5), (W - 5, 5), (W // 2, 7)], fill="#ff8a9a")
    d.point((W // 2 - 2, 5), fill="#ffffff")


blush = pix([".pppp.", "pppppp", ".pppp."], p="#ff7f8c")


def moon_face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#dcdce6")
    for x, y, r in ((2, 2, 2), (W - 3, H - 3, 1.5), (W - 2, 2, 1)):
        d.ellipse([x - r, y - r, x + r, y + r], fill="#a9a9bd")
    d.line([(3, 6), (4, 5), (5, 6)], fill=INK)
    d.line([(8, 6), (9, 5), (10, 6)], fill=INK)
    d.line([(5, 9), (6, 10), (7, 10), (8, 9)], fill=INK)


def moon_side(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#dcdce6")
    for x, y, r in ((3, 3, 2), (W - 4, H - 4, 2.4), (W - 3, 3, 1), (4, H - 3, 1)):
        d.ellipse([x - r, y - r, x + r, y + r], fill="#a9a9bd", outline="#c4c4d4")


def solar(d, t, W, H):
    d.rectangle([0, 0, W - 1, H - 1], fill="#2d57b8", outline="#cfd6e0")
    for x in range(3, W, 3):
        d.line([(x, 1), (x, H - 2)], fill="#1a3478")
    d.line([(1, H // 2), (W - 2, H // 2)], fill="#1a3478")
    at = int(t * (W + 6)) - 3
    d.line([(at, 1), (at - 3, H - 2)], fill="#a8d4ff")


def cap_band(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=NIGHT)
    for x in range(2, W, 6):
        d.point((x, H // 2), fill=GOLD_L)
        for q in ((x - 1, H // 2), (x + 1, H // 2), (x, H // 2 - 1), (x, H // 2 + 1)):
            d.point(q, fill=GOLD)
    d.line([(0, H - 1), (W, H - 1)], fill="#ffffff")


# ---------------- qua cau ----------------
layers = ((7.3, 1.2, 5.2, RUST, ROSE, ORANGE, False), (8.6, 1.4, 7.8, ORANGE, RUST, PEACH, False),
          (10.2, 1.8, 9.4, CREAM, PEACH, "#fff0cc", False), (12.4, 2.6, 10.2, PEACH, ORANGE, CREAM, False),
          (14.5, 1.6, 9.4, ROSE, RUST, ORANGE, True), (16.1, 1.6, 7.8, CREAM, PEACH, "#fff0cc", False),
          (17.4, 1.0, 5.2, ORANGE, RUST, PEACH, False))
for i, (y, h, w, base, stripe, lite, storm) in enumerate(layers):
    wp, hp = int(w * 3), max(3, int(h * 3))
    arts = {f: band(base, stripe, lite, i + j * 2, wp, hp, storm and j == 0) for j, f in enumerate(("south", "east", "west"))}
    if i != 3:
        arts["north"] = band(base, stripe, lite, i + 1, wp, hp, storm)
    p.box("body", (0, y, 0), (w, h, w), base, art=arts)
p.box("body", (0, 18.2, 0), (3, 0.6, 3), PEACH)
p.box("body", (0, 6.5, 0), (3, 0.5, 3), RUST)

# ---------------- mat ----------------
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.3, 12.5, -5.15), "body")
    p.plane(f"eye_{n}", (s * 2.3, 12.4, -5.16), (2.8, 3.1), eye("#c4621a", "#ffd86a", INK))
    p.bone(f"lid_{n}", (s * 2.3, 12.5, -5.18), "body")
    p.plane(f"lid_{n}", (s * 2.3, 12.4, -5.19), (2.8, 3.1), lid(INK))
    p.plane("body", (s * 4, 11, -5.14), (1.8, 0.9), blush)
p.plane("body", (0, 10.9, -5.14), (2.8, 2), draw(11, 8, mouth))

# ---------------- mu ngu ----------------
cap = p.bone("anten_mu", (0, 18.4, 0), "body")
p.box(cap, (0, 18.9, 0), (6.2, 1.2, 6.2), NIGHT, mat="cloth", art={f: draw(19, 5, cap_band) for f in ("north", "south", "east", "west")})
p.box(cap, (0.4, 20.1, 0), (4.6, 1.3, 4.6), NIGHT, mat="cloth")
p.box(cap, (1.4, 21.3, 0), (3.2, 1.3, 3.2), NIGHT, mat="cloth", rot=(0, 0, -22.5))
tip = p.bone("float_chop", (2.6, 22, 0), "anten_mu")
p.box(tip, (3.1, 22.2, 0), (2.4, 1.6, 2), NIGHT_D, mat="cloth", rot=(0, 0, -45))
p.box(tip, (4.6, 21.2, 0), (1.3, 1.9, 1.3), NIGHT_D, mat="cloth")
p.box(tip, (4.6, 19.7, 0), (1.5, 1.5, 1.5), GOLD, mat="glow", rot=(0, 0, 45), glow=True)
for ry in (0, 90):
    p.plane(tip, (4.6, 19.7, 0), (3.4, 3.4), twinkle(GOLD_L), (0, ry, 0), glow=True)

# ---------------- vanh dai bang ----------------
p.bone("tilt", (0, 10.6, 0), "body")
p.plane("tilt", (0, 10.6, 0), (23, 23), ice_ring(72), (-22.5, 0, 0), (0, 10.6, 0), facing="y", glow=True)
p.bone("spin_dai", (0, 10.6, 0), "tilt")
for i in range(7):                                                   # da bang troi trong vanh
    a = TAU * i / 7
    x, z = 9.6 * math.cos(a), 9.6 * S(a)
    y = 10.6 + z * math.tan(math.radians(22.5))
    b = p.bone(f"float_da{i}", (x, y, z), "spin_dai")
    sz = 0.9 + (i % 3) * 0.35
    p.box(b, (x, y, z), (sz, sz, sz), RING_C if i % 2 else RING_A, mat="crystal", rot=(0, 45, 0))

# ---------------- mat trang, ve tinh, sao choi, quy dao ----------------
p.bone("spin", (0, 12, 0), "root")
m = p.bone("float0", (12, 18, 0), "spin")
side = draw(12, 12, moon_side)
p.box(m, (12, 18, 0), (3.8, 3.8, 3.8), "#dcdce6", art={"north": draw(13, 13, moon_face), "south": side, "east": side, "west": side, "up": side})
p.plane(m, (12, 18, 0.2), (6.4, 6.4), mandala(24, "#cfd2ff", GOLD_L, 6, (200, 200, 255, 35)), glow=True)
v = p.bone("float1", (-12, 8, 0), "spin")
p.box(v, (-12, 8, 0), (1.8, 2, 1.8), "#cfd6e0", mat="metal")
p.box(v, (-12, 8, -1.05), (0.9, 0.9, 0.3), "#62e8ff", mat="glow", glow=True)
panel = draw(13, 7, solar, animated=True)
for d in (-2.7, 2.7):
    p.box(v, (-12 + d * 0.55, 8, 0), (1.4, 0.3, 0.3), "#8a93a6", mat="metal")
    p.plane(v, (-12 + d * 1.15, 8, 0), (3.6, 2), panel)
p.box(v, (-12, 9.6, 0), (0.25, 1.4, 0.25), "#8a93a6", mat="metal")
p.box(v, (-12, 10.5, 0), (0.6, 0.6, 0.6), "#ff5a5a", mat="glow", glow=True)
c = p.bone("float2", (-6, 23, 3), "root")
p.box(c, (-6, 23, 3), (1.6, 1.6, 1.6), GOLD_L, mat="glow", rot=(0, 0, 45), glow=True)
tail = flame("#ff8a3a", "#ffc850", "#fff6c0", 11, 22)
for ry in (45, -45):
    p.plane(c, (-9, 23, 3), (3.6, 7), tail, (0, 0, 90) if ry > 0 else (90, 0, 0), (-9, 23, 3), glow=True)
p.bone("circle", (0, 2, 0), "root")
p.plane("circle", (0, 2, 0), (21, 21), mandala(54, "#8fb4ff", GOLD_L, 8, (120, 140, 255, 35)), facing="y", glow=True)
for i, (x, y, z, col) in enumerate(((10, 5, -4, GOLD_L), (-10.5, 17, -3, "#cfe8ff"), (8, 25, 3, "#ffd0f0"), (-8, 3.5, -5, "#cfe8ff"), (3, 26, -2, GOLD_L))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.4, 2.4), twinkle(col), glow=True)
rising(p, 8, (GOLD_L, RING_A, "#ffd0f0"), 9, 2.5, 17, 0.55)

# ---------------- chuyen dong ----------------
for anim, (turns, amp) in {"idle": (1, 1.0), "fly": (1, 1.6), "happy": (2, 2.2), "greet": (1, 1.5), "sleep": (0, 0.4)}.items():
    p.animate(anim, "spin_dai", "rotation", lambda k, t=turns: (0, 360 * t * k, 0))
    p.animate(anim, "spin", "rotation", lambda k, t=turns: (0, 360 * t * k, 0))
    p.animate(anim, "tilt", "rotation", lambda k: (0, 0, 0))
    p.animate(anim, "tilt", "scale", lambda k, a=amp: (1 + 0.04 * a * S(TAU * 2 * k), 1, 1 + 0.04 * a * S(TAU * 2 * k + 1.6)))
    p.animate(anim, "tilt", "position", lambda k, a=amp: (0, 0.35 * a * S(TAU * k), 0))
    for i in range(7):
        p.animate(anim, f"float_da{i}", "position", lambda k, i=i, a=amp: (0, 0.5 * a * S(TAU * 3 * k + i * 2), 0))
    p.animate(anim, "float0", "position", lambda k, a=amp: (0, 1.6 * a * S(TAU * 2 * k), 0))
    p.animate(anim, "float1", "position", lambda k, a=amp: (0, 1.6 * a * S(TAU * 2 * k + math.pi), 0))
    p.animate(anim, "float2", "position", lambda k, a=amp: (11 * (k % 0.5) * 2 - 4, -1.6 * (k % 0.5), 0) if a > 0.5 else (0, 0.3 * S(TAU * k), 0))
    p.animate(anim, "float_chop", "position", lambda k, a=amp: (0.5 * a * S(TAU * 2 * k), 0.25 * a * S(TAU * 4 * k), 0))
    p.animate(anim, "anten_mu", "rotation", lambda k: (0, 0, 0))
    p.animate(anim, "body", "scale", lambda k, a=amp: (1 + 0.025 * a * S(TAU * 2 * k), 1 - 0.025 * a * S(TAU * 2 * k), 1 + 0.025 * a * S(TAU * 2 * k)))
p.animate("happy", "body", "position", lambda k: (0, 3 * abs(S(TAU * 2 * k)), 0))
p.animate("greet", "body", "rotation", lambda k: (0, 0, 22.5 if 0.18 < k < 0.4 else -22.5 if 0.58 < k < 0.8 else 0))
p.animate("sleep", "body", "rotation", lambda k: (0, 0, 22.5))
p.animate("sleep", "anten_mu", "position", lambda k: (0, -0.6 + 0.3 * S(TAU * k), 0))
p.spawn_style, p.despawn_style = "comet", "ascend"
p.save()

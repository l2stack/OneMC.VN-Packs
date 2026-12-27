"""Nam Den Long (thuong): nam mu do chibi, mat tron, khan choang, xach den long giay co lua."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, twinkle, flame

p = Pet(3, "nam_den_long", "Nam Den Long", "[thuong] thuc vat",
        "Nam mu do dom kem, mat long lanh, khan la, ba lo vo oc, xach den long co lua, bao tu phat sang")

CAP, CAP_D, DOT, STEM, STEM_D, INK = "#d23e52", "#8e2338", "#fff1c9", "#f6e3c4", "#d2b28e", "#2a1a22"
IRON, GOLD, LEAF, LEAF_D, WOOD = "#3b3340", "#e6b24a", "#6bb455", "#3f7a34", "#8a5a34"


def dots(seed, rim=True):
    """Da mu: dom kem tron co vien sang, vien mu sam."""
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=CAP)
        for x in range(0, W, 5):
            d.point((x + seed % 3, (x * 3 + seed) % max(2, H - 1)), fill="#e8637a")
        spots = ((0.18, 0.45, 0.2), (0.62, 0.3, 0.14), (0.85, 0.65, 0.17), (0.4, 0.8, 0.1))
        for i, (x, y, r) in enumerate(spots):
            x = (x + seed * 0.27) % 1
            rr = max(1.5, r * H)
            d.ellipse([x * W - rr, y * H - rr, x * W + rr, y * H + rr], fill=DOT, outline="#f3c99a")
            d.point((x * W - 1, y * H - 1), fill="#ffffff")
        if rim:
            d.line([(0, H - 1), (W, H - 1)], fill=CAP_D)
    return fn


def gills(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#f0cfa8")
    c = W / 2 - 0.5
    for i in range(28):
        a = TAU * i / 28
        d.line([(c, c), (c + W * math.cos(a), c + W * S(a))], fill="#c9976c")
    d.rectangle([0, 0, W - 1, H - 1], outline=CAP_D)


def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=STEM)
    d.rectangle([0, 0, W, 3], fill=STEM_D)                           # bong mu
    for x in (2, W - 6):
        d.ellipse([x, 12, x + 3, 14], fill="#f59a96")
    cx = W // 2
    d.line([(cx - 3, 13), (cx - 2, 15), (cx + 1, 15), (cx + 2, 13)], fill=INK)
    d.point((cx - 1, 14), fill="#ff8a96")
    d.point((cx, 14), fill="#ff8a96")
    d.line([(0, H - 1), (W, H - 1)], fill=STEM_D)


def scarf(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=LEAF)
    for x in range(0, W, 4):
        d.line([(x, 0), (x + 2, H // 2), (x, H)], fill=LEAF_D)
    d.line([(0, 0), (W, 0)], fill="#9fd880")


def leaf(d, t, W, H):
    d.polygon([(0, H // 2), (W * 0.35, 0), (W - 1, H // 2), (W * 0.35, H - 1)], fill=LEAF, outline=LEAF_D)
    d.line([(1, H // 2), (W - 3, H // 2)], fill="#a8e088")
    for x in range(3, W - 4, 3):
        d.line([(x, H // 2), (x + 2, H // 2 - 2)], fill=LEAF_D)
        d.line([(x, H // 2), (x + 2, H // 2 + 2)], fill=LEAF_D)


def paper(d, t, W, H):
    glow = 0.5 + 0.5 * S(TAU * 2 * t)
    d.rectangle([0, 0, W, H], fill=(255, int(196 + 30 * glow), 80, 255))
    d.ellipse([2, 2, W - 3, H - 3], fill=(255, int(228 + 20 * glow), 140, 255))
    for x in range(0, W, 3):
        d.line([(x, 0), (x, H)], fill="#e8963a")
    d.line([(0, 0), (W, 0)], fill="#c0392b")
    d.line([(0, H - 1), (W, H - 1)], fill="#c0392b")


paper.animated = True


def shell(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WOOD)
    d.arc([1, 1, W - 2, H - 2], 0, 300, fill=DOT)
    d.arc([3, 3, W - 4, H - 4], 0, 280, fill=DOT)


# ---------------- than, mat ----------------
p.box("body", (0, 9, 0), (7.2, 7, 6.2), STEM, mat="soft", art={"north": draw(22, 21, face)})
p.box("body", (0, 5.3, 0), (5.8, 0.8, 5), STEM_D)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.85, 9.6, -3.13), "body")
    p.plane(f"eye_{n}", (s * 1.85, 9.6, -3.15), (2.2, 2.5), eye("#8a3a2a", "#ffb08a", INK))
    p.bone(f"lid_{n}", (s * 1.85, 9.6, -3.17), "body")
    p.plane(f"lid_{n}", (s * 1.85, 9.6, -3.19), (2.2, 2.5), lid(INK))
    leg = p.bone(f"leg_{n}", (s * 1.6, 5.4, 0), "body")
    p.box(leg, (s * 1.6, 4, 0), (2, 2.2, 2.2), STEM)
    p.box(leg, (s * 1.6, 2.8, -0.45), (2.4, 1.3, 3.1), WOOD, mat="wood")
# khan la co duoi
band = draw(23, 4, scarf)
p.box("body", (0, 6.6, 0), (7.6, 1.2, 6.6), LEAF, mat="cloth", art={f: band for f in ("north", "south", "east", "west")})
kn = p.bone("tail0", (2.6, 6.4, -3.4), "body")
p.plane(kn, (3.1, 5.2, -3.45), (1.6, 3), draw(6, 10, scarf), (0, 0, 22.5), (2.6, 6.4, -3.45))
# ba lo vo oc
p.box("body", (0, 8.4, 4), (4.2, 4.2, 1.8), WOOD, mat="wood", art={"south": draw(13, 13, shell)})

# ---------------- mu ----------------
p.bone("head", (0, 12.5, 0), "body")
under = draw(26, 24, gills)
p.box("head", (0, 13, 0), (13.2, 1.2, 12.2), CAP_D, art={"down": under})
for y, h, w, dp, seed in ((14.6, 2.2, 12.2, 11.2, 0), (16.7, 2, 10, 9.2, 1), (18.3, 1.3, 6.8, 6.4, 2)):
    front, flank = draw(int(w * 2.5), int(h * 3) + 1, dots(seed, seed == 0)), draw(int(dp * 2.5), int(h * 3) + 1, dots(seed + 2, seed == 0))
    top = draw(int(w * 2), int(dp * 2), dots(seed + 1, False))
    p.box("head", (0, y, 0), (w, h, dp), CAP, art={"north": front, "south": front, "east": flank, "west": flank, "up": top})
# mam la
p.bone("anten", (0, 19, 0), "head")
p.box("anten", (0, 20, 0), (0.5, 2.2, 0.5), LEAF_D, mat="leaf")
leaf_art = draw(15, 9, leaf)
p.plane("anten", (1.9, 21.2, 0), (3.8, 2.3), leaf_art, (0, 0, 22.5), (0, 21, 0))
p.plane("anten", (-1.6, 20.7, 0), (3, 1.8), leaf_art, (0, 0, 157.5 - 180), (0, 21, 0))

# ---------------- tay + den long ----------------
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 3.6, 10, 0), "body")
    p.box(a, (s * 4.3, 8.7, -0.3), (1.4, 3, 1.5), STEM)
lan = p.bone("lantern", (-4.6, 7.2, -0.8), "arm_r")
glass = draw(9, 10, paper, animated=True)
p.box(lan, (-4.6, 6.5, -1.2), (0.3, 1.5, 0.3), IRON, mat="metal")
p.box(lan, (-4.6, 5.6, -1.2), (2.2, 0.5, 2.2), IRON, mat="metal")
p.box(lan, (-4.6, 5.15, -1.2), (3, 0.5, 3), GOLD, mat="gold")
p.box(lan, (-4.6, 3.6, -1.2), (2.7, 2.6, 2.7), "#ffd45e", mat="glow", glow=True, art={f: glass for f in ("north", "south", "east", "west")})
p.box(lan, (-4.6, 2.05, -1.2), (3, 0.5, 3), GOLD, mat="gold")
p.plane(lan, (-4.6, 0.9, -1.2), (1.2, 1.8), flame("#ff6a2a", "#ffc23a", "#fff6c0", 8, 12))

# ---------------- bao tu ----------------
p.bone("spin", (0, 12, 0), "root")
for i, col in enumerate(("#fff1c9", "#c8ffb0", "#ffd45e", "#fff1c9")):
    a = TAU * i / 4 + 0.75
    c = (10 * math.cos(a), 8 + 3.2 * i, 10 * S(a))
    f = p.bone(f"float{i}", c, "spin")
    p.plane(f, c, (2.2, 2.2), twinkle(col), glow=True)

# ---------------- chuyen dong: den dung dua, mu nhun ----------------
for anim, (hops, amp) in {"idle": (2, 1.0), "fly": (2, 1.4), "happy": (4, 1.6), "greet": (3, 1.2), "sleep": (1, 0.4)}.items():
    p.animate(anim, "lantern", "position", lambda k, a=amp: (0.45 * a * S(TAU * k), 0, 0.35 * a * S(TAU * 2 * k)))
    p.animate(anim, "head", "scale", lambda k, n=hops, a=amp: (1 + 0.05 * a * S(TAU * n * k), 1 - 0.07 * a * S(TAU * n * k), 1 + 0.05 * a * S(TAU * n * k)))
    p.animate(anim, "anten", "position", lambda k, a=amp: (0.4 * a * S(TAU * k), -0.5 * a * max(0, S(TAU * 2 * k)), 0))
    p.animate(anim, "anten", "rotation", lambda k: (0, 0, 0))
    p.animate(anim, "tail0", "position", lambda k, a=amp: (0.3 * a * S(TAU * 2 * k), 0.2 * a * S(TAU * k), 0))
    p.animate(anim, "spin", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, t * k, 0))
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, 22.5 + 112.5 * min(1, 3 * S(math.pi * k)) + 22.5 * S(TAU * 3 * k) * (0.2 < k < 0.8)))
p.animate("greet", "arm_l", "position", lambda k: (0.6 * S(math.pi * k), 0.4 * S(math.pi * k), -2.4 * min(1, 3 * S(math.pi * k))))
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, -112.5 * S(math.pi * k)))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, 112.5 * S(math.pi * k)))
p.animate("happy", "body", "position", lambda k: (0, 2.6 * abs(S(TAU * 2 * k)), 0))
p.animate("sleep", "head", "rotation", lambda k: (0, 0, 22.5))
p.spawn_style, p.despawn_style = "rise", "rise"
p.save()

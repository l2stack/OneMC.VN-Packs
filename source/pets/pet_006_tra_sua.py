"""Ly Tra Sua (thuong): ly nhua trong, tran chau, nhan giay, nap vom, kem xoan, ong hut soc."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, twinkle, moving

p = Pet(6, "tra_sua", "Ly Tra Sua", "[thuong] thuc an",
        "Ly tra sua co mat: tran chau nay, nhan giay trai tim, nap trong, kem xoan rac com, ong hut soc, da va tran chau bay quanh")

TEA, TEA_D, MILK, FOAM, FOAM_D, LID = "#dca36c", "#b07a46", "#f2d3a8", "#fff6e6", "#ecd3ae", "#dff2fb"
STRAW, STRAW_D, PEARL, INK, PINK, CREAM = "#ef5da8", "#b83a7c", "#3a2418", "#2a1a14", "#ff8f9f", "#fffaf0"


def cup(front):
    """Than ly: tra sua chuyen lop sua, tran chau lo lung, vet bong nhua, nhan giay."""
    def art(t):
        W, H = 22, 27
        img = Image.new("RGBA", (W, H), TEA)
        d = ImageDraw.Draw(img)
        for y in range(H):
            wave = 9 + 2.2 * S(TAU * (t + y / 30))
            m = min(1, max(0, (y - wave) / 8))
            d.line([(0, y), (W, y)], fill=(int(242 - 40 * m), int(211 - 58 * m), int(168 - 66 * m)))
        for x in range(W):
            d.line([(x, 0), (x, 1 + 1.2 * S(TAU * (x / 11 + t)))], fill=FOAM)
        for i, (x, y) in enumerate(((2, 22), (7, 23), (12, 22), (17, 23), (4, 18), (10, 19), (15, 18))):
            y += int(round(1.3 * S(TAU * (t + i / 3))))
            if front:
                continue
            d.ellipse([x, y, x + 3, y + 3], fill=PEARL)
            d.point((x + 1, y + 1), fill="#9a7460")
        d.line([(2, 3), (2, H - 6)], fill=(255, 255, 255, 190))
        d.line([(3, 3), (3, 9)], fill=(255, 255, 255, 140))
        if front:
            d.rectangle([2, 7, W - 3, 24], fill=CREAM, outline=PINK)
            for x in (4, W - 5):
                d.point((x, 7), fill=STRAW)
                d.point((x, 23), fill=STRAW)
        return img
    return moving(art)


def lid_art(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=(223, 242, 251, 235))
    d.line([(0, 0), (W, 0)], fill="#ffffff")
    d.line([(0, H - 1), (W, H - 1)], fill="#9cc8de")
    for x in range(3, W, 5):
        d.line([(x, 1), (x, H - 2)], fill="#c2e2f2")


def cream(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=FOAM)
    for x in range(-4, W, 5):
        d.line([(x, H), (x + 5, 0)], fill=FOAM_D, width=1)
    for i, col in enumerate((STRAW, "#7fd8c0", "#ffd45e", "#9a8cf0")):
        d.point(((i * 7 + 2) % W, (i * 3 + 1) % H), fill=col)
        d.point(((i * 5 + 8) % W, (i * 2 + 2) % H), fill=col)


def stripes(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=STRAW)
    for y in range(-W, H, 7):
        d.polygon([(0, y + W), (W, y), (W, y + 3), (0, y + W + 3)], fill=CREAM)
    d.line([(1, 0), (1, H)], fill="#ff9ed0")
    d.line([(W - 1, 0), (W - 1, H)], fill=STRAW_D)


mouth = pix(["k.....k", ".kkkkk.", ".kpppk.", "..kkk.."], k=INK, p="#ff7a8a")
blush = pix([".pp.", "pppp", ".pp."], p=PINK)
ice = pix(["wwwwwb", "wlllbb", "wllllb", "wllwlb", "wlllbb", "bbbbbb"], w="#ffffff", l="#c8eeffd0", b="#7fc4ea")

# ---------------- than ly (thuon dan xuong duoi) ----------------
glass_front, glass_side = cup(True), cup(False)
p.box("body", (0, 8, 0), (6.6, 3.4, 6.6), TEA_D, art={f: draw(20, 10, lambda d, t, W, H: (d.rectangle([0, 0, W, H], fill=TEA_D), [d.ellipse([x, 4 + x % 3, x + 3, 7 + x % 3], fill=PEARL) for x in range(1, W - 3, 4)], d.line([(2, 0), (2, H)], fill="#e8b888"))) for f in ("north", "south", "east", "west")})
p.box("body", (0, 12.6, 0), (7.4, 5.8, 7.4), TEA, art={"north": glass_front, "south": glass_side, "east": glass_side, "west": glass_side})
p.box("body", (0, 15.8, 0), (8, 0.8, 8), FOAM, mat="soft")
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.7, 12.9, -3.75), "body")
    p.plane(f"eye_{n}", (s * 1.7, 12.9, -3.77), (2.1, 2.3), eye("#7a3a1e", "#ffb080", INK))
    p.bone(f"lid_{n}", (s * 1.7, 12.9, -3.79), "body")
    p.plane(f"lid_{n}", (s * 1.7, 12.9, -3.8), (2.1, 2.3), lid(INK))
    p.plane("body", (s * 2.55, 11.4, -3.78), (1.2, 0.85), blush)
    a = p.bone(f"arm_{n}", (s * 3.7, 11.4, 0), "body")
    p.box(a, (s * 4.3, 10.2, 0), (1.2, 2.6, 1.4), TEA_D)
    p.box(a, (s * 4.35, 8.7, 0), (1.5, 1.2, 1.6), CREAM)
    leg = p.bone(f"leg_{n}", (s * 1.6, 6.4, 0), "body")
    p.box(leg, (s * 1.6, 5.2, 0), (1.5, 2.4, 1.5), TEA_D)
    p.box(leg, (s * 1.6, 3.8, -0.4), (2, 1, 2.5), STRAW)
    p.box(leg, (s * 1.6, 3.3, -0.4), (2.2, 0.3, 2.7), CREAM)
p.plane("body", (0, 11.3, -3.78), (1.9, 1.1), mouth)

def sticker(d, t, W, H):
    d.ellipse([0, 0, W - 1, H - 1], fill=CREAM, outline=PINK)
    cx = W // 2
    for x in (cx - 3, cx + 3):
        d.ellipse([x - 2, 4, x + 2, 8], fill=STRAW)
    d.polygon([(cx - 5, 7), (cx + 5, 7), (cx, H - 4)], fill=STRAW)
    d.point((cx - 3, 5), fill="#ffd0e8")


p.plane("body", (0, 13.4, 3.82), (3.6, 3.6), draw(15, 15, sticker))

# ---------------- nap, kem xoan, ong hut ----------------
p.bone("head", (0, 16.2, 0), "body")
band = draw(26, 4, lid_art)
p.box("head", (0, 16.7, 0), (8.8, 1, 8.8), LID, art={f: band for f in ("north", "south", "east", "west")})
cr = draw(19, 4, cream)
for y, w, dx in ((17.8, 6.6, 0), (19, 5, 0.2), (20.1, 3.4, -0.1), (21, 1.9, 0.3), (21.7, 0.9, 0.7)):
    p.box("head", (dx, y, 0), (w, 1.2 if w > 1 else 0.8, w), FOAM, art={f: cr for f in ("north", "south", "east", "west", "up")})
p.box("head", (-1.8, 19.2, -2), (1.5, 1.5, 1.5), "#e8384a", mat="crystal", rot=(0, 45, 0))
p.box("head", (-1.8, 20.3, -2), (0.25, 0.9, 0.25), "#5c9e4a", mat="leaf", rot=(0, 0, 22.5))
p.bone("anten", (1.6, 17.5, 0.6), "head")
st = draw(5, 30, stripes)
p.box("anten", (2.8, 21.3, 0.6), (1.3, 8, 1.3), STRAW, rot=(0, 0, -22.5), art={f: st for f in ("north", "south", "east", "west")})
p.box("anten", (4.42, 25.2, 0.6), (1.6, 0.6, 1.6), STRAW_D, rot=(0, 0, -22.5))

# ---------------- tran chau, da, sao ----------------
p.bone("spin", (0, 12, 0), "root")
for i in range(6):
    a = TAU * i / 6 + 0.55
    c = (8.6 * math.cos(a), (5.4, 7.6, 19.6)[i % 3], 8.6 * S(a))
    f = p.bone(f"float{i}", c, "spin")
    if i % 2:
        p.box(f, c, (1.8, 1.8, 1.8), "#c8eeff", rot=(0, 45, 0), art={s: ice for s in ("north", "south", "east", "west", "up")})
    else:
        p.box(f, c, (1.3, 1.3, 1.3), PEARL, mat="crystal")
for i, (x, y, z) in enumerate(((-7.5, 20, -3), (8, 17, -4))):
    s_ = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(s_, (x, y, z), (2, 2), twinkle("#fff0c0"), glow=True)

# ---------------- chuyen dong ----------------
for anim, (n, a) in {"idle": (2, 1.0), "fly": (3, 1.4), "happy": (4, 2.0), "greet": (2, 1.3), "sleep": (1, 0.4)}.items():
    p.animate(anim, "head", "position", lambda k, n=n, a=a: (0.3 * a * S(TAU * n * k), 0.35 * a * max(0, S(TAU * 2 * n * k)), 0))
    p.animate(anim, "anten", "position", lambda k, n=n, a=a: (0.35 * a * S(TAU * n * k + 1.6), 0, 0))
    p.animate(anim, "anten", "rotation", lambda k: (0, 0, 0))
    p.animate(anim, "body", "scale", lambda k, n=n, a=a: (1 + 0.025 * a * S(TAU * n * k), 1 - 0.035 * a * S(TAU * n * k), 1 + 0.025 * a * S(TAU * n * k)))
    p.animate(anim, "spin", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, t * k, 0))
    for i in range(6):
        p.animate(anim, f"float{i}", "position", lambda k, i=i, a=a: (0, 1.1 * a * S(TAU * 2 * k + i * 2), 0))
p.animate("happy", "head", "position", lambda k: (0, 3.5 * S(math.pi * k) * abs(S(TAU * 2 * k)), 0))
p.animate("happy", "body", "position", lambda k: (0, 2.2 * abs(S(TAU * 2 * k)), 0))
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, 22.5 + 112.5 * min(1, 3 * S(math.pi * k)) + 22.5 * S(TAU * 3 * k) * (0.2 < k < 0.8)))
p.animate("greet", "arm_l", "position", lambda k: (0.6 * S(math.pi * k), 0, -2.2 * min(1, 3 * S(math.pi * k))))
p.animate("greet", "body", "rotation", lambda k: (0, 0, 22.5 if 0.3 < k < 0.7 else 0))
p.animate("sleep", "body", "rotation", lambda k: (0, 0, 22.5))
p.spawn_style, p.despawn_style = "drop", "pop"
p.save()

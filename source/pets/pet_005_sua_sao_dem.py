"""Sua Sao Dem (thuong): sua phat sang trong mo, mu dinh trang khuyet, xuc tu ren gon song."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw, pix
from art import eye, lid, twinkle, moving

p = Pet(5, "sua_sao_dem", "Sua Sao Dem", "[thuong] sinh vat bien",
        "Sua phat sang dom sao, vien ren luon song, mat long lanh, mu trang khuyet, rem lua va sau xuc tu nhieu dot")

BELL, BELL_D, RIM, GLOW, INK = "#5fc8e8", "#2f7fb8", "#b4f0fa", "#f0feff", "#14304a"
VIOLET, PINK, MOON, MOON_D, MOON_L = "#9a8cf0", "#ff9ec4", "#ffd257", "#c8922a", "#fff0a8"


def bell(top):
    """Vom sua: chuyen mau, gan toa, dom sang nhay theo nhip."""
    def art(t):
        W, H = (24, 24) if top else (30, 13)
        img = Image.new("RGBA", (W, H), BELL)
        d = ImageDraw.Draw(img)
        if top:
            c = W / 2 - 0.5
            for i in range(8):
                a = TAU * i / 8
                d.line([(c, c), (c + W * math.cos(a), c + W * S(a))], fill="#86daf0", width=2)
            d.ellipse([c - 4, c - 4, c + 4, c + 4], fill=RIM)
            d.ellipse([c - 2, c - 2, c + 2, c + 2], fill=GLOW)
        else:
            for y in range(H):
                m = y / (H - 1)
                d.line([(0, y), (W, y)], fill=(int(126 - 50 * m), int(216 - 50 * m), int(240 - 20 * m)))
            for x in range(3, W, 7):
                d.line([(x, 0), (x, H - 3)], fill="#9fe4f4")
            d.line([(0, H - 1), (W, H - 1)], fill=BELL_D)
        for i in range(6):
            x, y = (i * 11 + 3) % (W - 2) + 1, (i * 7 + 2) % max(1, H - 4) + 1
            if S(TAU * (t + i / 6)) > 0.2:
                d.point((x, y), fill=GLOW)
                if S(TAU * (t + i / 6)) > 0.8:
                    for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        d.point(q, fill=RIM)
        return img
    return moving(art)


def frill(t):
    """Vien ren duoi vom, gon song."""
    W, H = 34, 9
    img = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 2], fill=RIM)
    for x in range(W):
        y = 4.5 + 2.2 * S(TAU * (x / 8.5 + t))
        d.line([(x, 2), (x, y)], fill=(180, 240, 250, 215))
        d.point((x, y), fill=GLOW)
        if x % 4 == 0:
            d.point((x, min(H - 1, y + 2)), fill=VIOLET)
    return img


frill.animated = True


def veil(t):
    W, H = 14, 34
    img = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        cx = W / 2 + 2.6 * S(TAU * (y / 14 - t))
        half = max(0.6, (1 - y / H) * 4)
        d.line([(cx - half, y), (cx + half, y)], fill=(154, 140, 240, int(205 - 110 * y / H)))
        d.point((cx - half, y), fill=(225, 215, 255, 235))
    return img


veil.animated = True


def crescent(d, t, W, H):
    d.ellipse([1, 1, W - 2, H - 2], fill=MOON, outline=MOON_D)
    d.ellipse([6, -2, W + 3, H - 7], fill=(0, 0, 0, 0))
    d.arc([3, 3, W - 4, H - 4], 90, 190, fill=MOON_L)


mouth = pix(["k...k", ".kkk.", "..p.."], k=INK, p="#ff8aa0")
blush = pix([".pp.", "pppp", ".pp."], p=PINK)

# ---------------- vom ----------------
body_side = bell(False)
p.box("body", (0, 14.4, 0), (10, 4.2, 10), BELL, glow=True, art={f: body_side for f in ("north", "south", "east", "west")})
p.box("body", (0, 17.2, 0), (8.2, 1.6, 8.2), BELL, glow=True, art={"up": bell(True)})
p.box("body", (0, 18.5, 0), (5.2, 1.2, 5.2), "#8ce0f2", glow=True, art={"up": bell(True)})
p.box("body", (0, 12, 0), (10.8, 0.8, 10.8), RIM, glow=True)
p.box("body", (0, 11.2, 0), (7, 0.9, 7), BELL_D)
for dz, ry in ((-5.45, 0), (5.45, 0)):
    p.plane("body", (0, 10.7, dz), (11, 2.9), frill, (0, ry, 0), glow=True)
for s in (1, -1):
    p.plane("body", (s * 5.45, 10.7, 0), (11, 2.9), frill, (0, 90, 0), glow=True)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.3, 14.3, -5.05), "body")
    p.plane(f"eye_{n}", (s * 2.3, 14.3, -5.07), (2.5, 2.7), eye("#2a86d8", "#a8ecff", INK))
    p.bone(f"lid_{n}", (s * 2.3, 14.3, -5.09), "body")
    p.plane(f"lid_{n}", (s * 2.3, 14.3, -5.1), (2.5, 2.7), lid(INK))
    p.plane("body", (s * 3.9, 13.1, -5.08), (1.3, 0.9), blush)
p.plane("body", (0, 13, -5.08), (1.6, 1), mouth)
p.plane("body", (0, 14.6, 5.1), (3.4, 3.4), draw(19, 19, crescent), (0, 0, -22.5), glow=True)
for s in (1, -1):
    p.plane("body", (s * 3.4, 15.2, 5.1), (1.6, 1.6), twinkle(MOON_L), glow=True)
# trang khuyet doi dau
m = p.bone("float0", (0, 21.6, 0), "body")
p.plane(m, (0, 22, 0), (5.2, 5.2), draw(19, 19, crescent), (0, 0, 22.5), glow=True)
p.plane(m, (1.3, 22.7, -0.1), (1.8, 1.8), twinkle(MOON_L), glow=True)

# ---------------- xuc tu ren + tua nhieu dot ----------------
for i, (x, z) in enumerate(((-1.8, -1.8), (1.8, 1.8))):
    b = p.bone(f"tail{i}", (x, 11, z), "body")
    for ry in (45, -45):
        p.plane(b, (x, 6.6, z), (2.8, 8.8), veil, (0, ry, 0), glow=True)
for i in range(6):
    a = TAU * i / 6 + 0.5
    x, z = 4 * math.cos(a), 4 * S(a)
    parent = "body"
    for j in range(4):
        name = f"tent{i}_{j}"
        y = 11 - 2 * j
        p.bone(name, (x, y, z), parent)
        w = 1.2 - 0.22 * j
        p.box(name, (x, y - 1, z), (w, 2.05, w), (BELL, "#86daf0", RIM, GLOW)[j], mat="crystal", glow=j > 1)
        parent = name
    p.box(parent, (x, 3, z), (1, 1, 1), PINK if i % 2 else VIOLET, mat="glow", rot=(0, 45, 0), glow=True)

# ---------------- sao ----------------
p.bone("spin", (0, 12, 0), "root")
for i, col in enumerate((MOON_L, "#cfe8ff", PINK, MOON_L)):
    a = TAU * i / 4 + 0.75
    c = (10 * math.cos(a), 7 + 3.4 * i, 10 * S(a))
    f = p.bone(f"float_sao{i}", c, "spin")
    p.plane(f, c, (2.4, 2.4), twinkle(col), glow=True)

# ---------------- boi: vom co bop, xuc tu gon (dich chuyen nen muot) ----------------
for anim, (beats, amp) in {"idle": (3, 1.0), "fly": (2, 1.5), "happy": (4, 1.8), "greet": (3, 1.3), "sleep": (1, 0.45)}.items():
    p.animate(anim, "body", "scale", lambda k, n=beats, a=amp: (1 + 0.06 * a * S(TAU * n * k), 1 - 0.08 * a * S(TAU * n * k), 1 + 0.06 * a * S(TAU * n * k)))
    p.animate(anim, "float0", "position", lambda k, a=amp: (0, 0.6 * a * S(TAU * 2 * k), 0))
    p.animate(anim, "spin", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, t * k, 0))
    for i in range(2):
        p.animate(anim, f"tail{i}", "position", lambda k, i=i, a=amp: (0.4 * a * S(TAU * k + i * 3), 0, 0.4 * a * S(TAU * 2 * k + i)))
    for i in range(6):
        t = TAU * i / 6 + 0.5
        for j in range(4):
            def wave(k, n=beats, a=amp, j=j, t=t, fly=anim == "fly"):
                f = 0.34 * a * S(TAU * n * k - 0.9 * j)
                return (f * math.cos(t), 0, f * S(t) + (0.45 if fly else 0))
            p.animate(anim, f"tent{i}_{j}", "rotation", lambda k: (0, 0, 0))
            p.animate(anim, f"tent{i}_{j}", "position", wave)
p.animate("greet", "tent3_0", "position", lambda k: (1.6 * S(math.pi * k) * S(TAU * 3 * k), 2.4 * S(math.pi * k), -2 * S(math.pi * k)))
p.animate("greet", "body", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.4 else -22.5 if 0.6 < k < 0.8 else 0))
p.animate("happy", "body", "position", lambda k: (0, 2.8 * abs(S(TAU * 2 * k)), 0))
p.animate("sleep", "body", "rotation", lambda k: (0, 0, 22.5))
p.spawn_style, p.despawn_style = "pop", "ascend"
p.save()

"""Dong Ho Cat Thoi Gian (su thi): khung dong cham khac, kinh trong, cat vang chay, mat dong ho sau lung, qua lac."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, mandala, twinkle, feather, moving, sweep
from fx import rising, LOOPS

p = Pet(12, "dong_ho_cat", "Dong Ho Cat Thoi Gian", "[su thi] do vat co thuat",
        "Dong ho cat canh vang, mot mat, cat chay, banh rang quay, mat dong ho kim chay, qua lac, so la ma phat sang")

BRASS, BRASS_D, BRASS_L, WOOD, WOOD_D = "#d9a441", "#8a5e1e", "#ffe08a", "#6a3a26", "#43241a"
SAND, SAND_D, SAND_L, GEM, GEM_L, INK = "#ffd76a", "#e89c34", "#fff4b8", "#b46bff", "#e8ccff", "#1d1430"


def cap_side(d, t, W, H):
    """Vien go op dong: day la van xoan va dinh ngoc."""
    d.rectangle([0, 0, W, H], fill=WOOD)
    for x in range(0, W, 3):
        d.point((x, H // 2 + (x // 3) % 2), fill="#86503a")
    d.line([(0, 0), (W, 0)], fill=BRASS_L)
    d.line([(0, H - 1), (W, H - 1)], fill=BRASS_D)
    for x in range(4, W - 2, 8):
        d.arc([x - 3, 0, x + 1, H], 270, 90, fill=BRASS)
        d.arc([x + 1, 0, x + 5, H], 90, 270, fill=BRASS)
    cx = W // 2
    d.polygon([(cx, 0), (cx + 3, H // 2), (cx, H - 1), (cx - 3, H // 2)], fill=GEM, outline=BRASS_L)


def cap_top(d, t, W, H):
    d.rectangle([0, 0, W - 1, H - 1], fill=BRASS, outline=BRASS_D)
    c = W / 2 - 0.5
    d.ellipse([3, 3, W - 4, H - 4], outline=BRASS_L)
    d.ellipse([7, 7, W - 8, H - 8], outline=BRASS_D)
    for i in range(12):
        a = TAU * i / 12
        d.line([(c + 8 * math.cos(a), c + 8 * S(a)), (c + 11 * math.cos(a), c + 11 * S(a))], fill=WOOD_D)


def glass(upper):
    """Bau kinh: thuon vao eo, trong suot, vet loang sang chay."""
    def art(t):
        W, H = 30, 24
        img = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(img)
        pts = [(2, 0), (W - 3, 0), (W - 3, 9), (W // 2 + 3, H - 1), (W // 2 - 4, H - 1), (2, 9)]
        if not upper:
            pts = [(x, H - 1 - y) for x, y in pts]
        d.polygon(pts, fill=(190, 232, 255, 60))
        d.line(pts + [pts[0]], fill=(225, 246, 255, 215))
        at = int(t * (W + H)) - 4
        for y in range(H):
            for x in (at - y, at - y + 1):
                if 0 <= x < W and img.getpixel((x, y))[3]:
                    img.putpixel((x, y), (255, 255, 255, 140))
        d.line([(5, 2 if upper else H - 3), (5, 8 if upper else H - 9)], fill=(255, 255, 255, 230))
        return img
    return moving(art)


def sand(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SAND)
    for x in range(W):
        for y in range(H):
            h = (x * 7 + y * 13 + x * y) % 11
            if h == 0:
                d.point((x, y), fill=SAND_L)
            elif h < 3:
                d.point((x, y), fill=SAND_D)


def stream(t):
    img = Image.new("RGBA", (5, 20))
    d = ImageDraw.Draw(img)
    step = int(round(t * 8)) % 4
    for y in range(20):
        if (y - step) % 4 != 3:
            d.point((2, y), fill=SAND)
        if (y - step) % 4 == 0:
            d.point((1 + (y % 2) * 2, y), fill=SAND_L)
    return img


stream.animated = True


def gear(teeth, size):
    def art(t):
        ss = 3
        W = size * ss
        img = Image.new("RGBA", (W, W))
        d = ImageDraw.Draw(img)
        c = W / 2
        a0 = t * TAU / teeth
        pts = []
        for i in range(teeth * 4):
            a = a0 + TAU * i / (teeth * 4)
            r = c - ss if i % 4 in (0, 1) else c * 0.74
            pts.append((c + r * math.cos(a), c + r * S(a)))
        d.polygon(pts, fill=BRASS, outline=BRASS_D)
        d.ellipse([c * 0.4, c * 0.4, W - c * 0.4, W - c * 0.4], fill=BRASS_D)
        d.ellipse([c * 0.52, c * 0.52, W - c * 0.52, W - c * 0.52], fill=(0, 0, 0, 0))
        for i in range(4):
            a = a0 + TAU * i / 4
            d.line([(c, c), (c + c * 0.58 * math.cos(a), c + c * 0.58 * S(a))], fill=BRASS_L, width=ss * 2)
        d.ellipse([c - c * 0.2, c - c * 0.2, c + c * 0.2, c + c * 0.2], fill=GEM, outline=BRASS_L, width=ss)
        out = img.resize((size, size), Image.LANCZOS)
        out.putalpha(out.getchannel("A").point(lambda v: 0 if v < 100 else 255))
        return out
    return moving(art)


def clock(t):
    """Mat dong ho sau lung: vach gio, kim phut chay mot vong moi chu ky."""
    ss, size = 3, 60
    W = size * ss
    img = Image.new("RGBA", (W, W))
    d = ImageDraw.Draw(img)
    c, R = W / 2, W / 2 - ss

    def at(r, a):
        return (c + r * math.cos(a - TAU / 4), c + r * S(a - TAU / 4))

    d.ellipse([c - R, c - R, c + R, c + R], fill=(150, 110, 230, 45), outline=BRASS, width=ss * 2)
    d.ellipse([c - R * 0.82, c - R * 0.82, c + R * 0.82, c + R * 0.82], outline=GEM_L, width=ss)
    for i in range(60):
        a = TAU * i / 60
        if i % 5 == 0:
            d.line([at(R * 0.82, a), at(R * 0.95, a)], fill=BRASS_L, width=ss * (3 if i % 15 == 0 else 2))
        else:
            d.point(at(R * 0.9, a), fill=GEM_L)
    for a, r, w, col in ((t * TAU, R * 0.95, ss, GEM_L), (t * TAU / 12 + 1.2, R * 0.86, ss * 2, BRASS_L)):
        d.line([at(0, 0), at(r, a)], fill=col, width=w)
    out = img.resize((size, size), Image.LANCZOS)
    out.putalpha(out.getchannel("A").point(lambda v: 0 if v < 30 else v))
    return out


clock.animated = True


def numeral(text):
    def art(t):
        img = Image.new("RGBA", (15, 13))
        d = ImageDraw.Draw(img)
        glow = int(150 + 105 * abs(S(math.pi * t * 2)))
        x = (15 - len(text) * 4) // 2
        for ch in text:
            lines = {"I": [((1, 2), (1, 10))], "V": [((0, 2), (1, 10)), ((2, 2), (1, 10))],
                     "X": [((0, 2), (2, 10)), ((2, 2), (0, 10))]}[ch]
            for a, b in lines:
                d.line([(x + a[0] + 1, a[1] + 1), (x + b[0] + 1, b[1] + 1)], fill=(60, 20, 100, 220))
                d.line([(x + a[0], a[1]), (x + b[0], b[1])], fill=(232, 204, 255, glow))
            x += 4
        d.line([(1, 0), (13, 0)], fill=BRASS_L)
        d.line([(1, 12), (13, 12)], fill=BRASS_L)
        return img
    return moving(art)


def wing(mirror):
    from PIL import ImageOps

    def art(t):
        img = Image.new("RGBA", (30, 30))
        d = ImageDraw.Draw(img)
        for ang, ln in zip((62, 42, 22, 2, -18), (27, 29, 27, 22, 17)):
            feather(d, (3, 20), ang, ln, 3.2, "#fff4d0", "#e8b04a", "#9a6d24")
        for ang, ln in zip((45, 20, -5), (16, 17, 13)):
            feather(d, (3, 20), ang, ln, 2.8, "#ffffff", "#ffe6a8", "#c99a48")
        d.ellipse([0, 17, 6, 23], fill=GEM, outline=BRASS_D)
        img = sweep(img, t)
        return ImageOps.mirror(img) if mirror else img
    return moving(art)


def pendulum(d, t, W, H):
    d.line([(W // 2, 0), (W // 2, H - 10)], fill=BRASS_D, width=2)
    d.ellipse([0, H - 11, W - 1, H - 1], fill=BRASS, outline=BRASS_D)
    d.arc([2, H - 9, W - 3, H - 3], 180, 300, fill=BRASS_L)
    d.polygon([(W // 2, H - 9), (W // 2 + 3, H - 6), (W // 2, H - 3), (W // 2 - 3, H - 6)], fill=GEM)


def mouth(d, t, W, H):
    d.line([(1, 1), (3, 3), (5, 1), (7, 3), (9, 1)], fill=INK)


side, top = draw(31, 6, cap_side), draw(30, 30, cap_top)
g_up, g_low, s_art = glass(True), glass(False), draw(17, 8, sand)
p.bone("glass", (0, 12, 0), "body")
for y, sign in ((19.6, 1), (4.4, -1)):
    p.box("glass", (0, y, 0), (10.4, 1.8, 10.4), WOOD, mat="wood", art={**{f: side for f in ("north", "south", "east", "west")}, "up": top, "down": top})
    p.box("glass", (0, y + sign * 1.2, 0), (8.4, 0.6, 8.4), BRASS, mat="gold")
    p.box("glass", (0, y + sign * 1.8, 0), (5, 0.6, 5), BRASS_L, mat="gold")
    p.box("glass", (0, y + sign * 2.7, 0), (2.2, 1.4, 2.2), GEM, mat="crystal", rot=(0, 45, 0), glow=True)
for x in (-4.5, 4.5):
    for z in (-4.5, 4.5):
        p.box("glass", (x, 12, z), (0.8, 13.4, 0.8), BRASS_D, mat="gold")
        for y, w in ((7, 1.4), (12, 1.7), (17, 1.4)):
            p.box("glass", (x, y, z), (w, 0.9, w), BRASS, mat="gold")
        p.box("glass", (x, 12, z), (1.1, 2.6, 1.1), BRASS_L, mat="gold")
# cat
sa = {f: s_art for f in ("north", "south", "east", "west", "up")}
p.box("glass", (0, 15.5, 0), (5.6, 1.6, 5.6), SAND, art=sa, glow=True)
p.box("glass", (0, 14.1, 0), (3.4, 1.3, 3.4), SAND, art=sa, glow=True)
p.box("glass", (0, 13, 0), (1.4, 1, 1.4), SAND_D, glow=True)
p.box("glass", (0, 6.2, 0), (6, 1.8, 6), SAND, art=sa, glow=True)
p.box("glass", (0, 7.8, 0), (3.8, 1.4, 3.8), SAND, art=sa, glow=True)
p.box("glass", (0, 9, 0), (1.8, 1.1, 1.8), SAND_L, glow=True)
for ry in (45, -45):
    p.plane("glass", (0, 10.6, 0), (1.2, 4.6), stream, (0, ry, 0), glow=True)
# kinh bon mat (sau cung de cat hien qua kinh)
for y, art_f in ((15.6, g_up), (8.4, g_low)):
    p.plane("glass", (0, y, -3.9), (8, 6.6), art_f)
    p.plane("glass", (0, y, 3.9), (8, 6.6), art_f)
    for s in (1, -1):
        p.plane("glass", (s * 3.9, y, 0), (8, 6.6), art_f, (0, 90, 0))
# mat tren bau kinh
p.box("glass", (0, 16.6, -3.95), (3.6, 3.4, 0.15), "#fffaf0")
for s in (1, -1):
    p.box("glass", (s * 1.95, 16.6, -4.0), (0.35, 3.6, 0.35), BRASS, mat="gold")
p.box("glass", (0, 18.45, -4.0), (4.2, 0.35, 0.35), BRASS, mat="gold")
p.box("glass", (0, 14.75, -4.0), (4.2, 0.35, 0.35), BRASS, mat="gold")
p.bone("eye", (0, 16.6, -4.1), "glass")
p.plane("eye", (0, 16.6, -4.12), (3, 3.3), eye("#8a4ae0", "#f0c8ff", INK))
p.bone("lid", (0, 16.6, -4.14), "glass")
p.plane("lid", (0, 16.6, -4.16), (3, 3.3), lid(INK))
p.plane("glass", (0, 14, -4.05), (2.6, 1.3), draw(11, 6, mouth))

# ---------------- canh, banh rang, mat dong ho, qua lac ----------------
for s, n in ((1, "l"), (-1, "r")):
    w = p.bone(f"wing_{n}", (s * 5, 14, 3), "body")
    p.plane(w, (s * 10, 17, 3.4), (11, 11), wing(mirror=s > 0), (0, -s * 22.5, 0), (s * 5, 14, 3.4))
    g = p.bone(f"float_rang{n}", (s * 9, 8, 0), "body")
    p.plane(g, (s * 9, 8, -0.3), (6, 6), gear(8, 26), (0, 0, 0))
    p.plane(g, (s * 11.4, 4.8, 0.4), (3.8, 3.8), gear(6, 18))
p.bone("halo", (0, 13, 6), "body")
p.plane("halo", (0, 13, 6.2), (23, 23), clock, glow=True)
pen = p.bone("tail0", (0, 2.6, 0), "glass")
p.plane(pen, (0, 0.2, -0.2), (3.2, 5.6), draw(13, 23, pendulum))
p.bone("spin", (0, 12, 0), "root")
for i, text in enumerate(("I", "III", "V", "VII", "IX", "XI")):
    a = TAU * i / 6 + 0.52
    c = (12.5 * math.cos(a), 8 + (i % 2) * 9, 12.5 * S(a))
    f = p.bone(f"float{i}", c, "spin")
    p.plane(f, c, (3.6, 3.1), numeral(text), glow=True)
p.bone("circle", (0, 0.6, 0), "root")
p.plane("circle", (0, 0.6, 0), (19, 19), mandala(50, BRASS_L, GEM_L, 12, (255, 200, 90, 40)), facing="y", glow=True)
for i, (x, y, z) in enumerate(((-7, 23, -3), (8, 22.5, 2), (-9, 2.5, -5), (9, 3, -4))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.2, 2.2), twinkle(SAND_L if i % 2 else GEM_L), glow=True)
rising(p, 8, (SAND_L, SAND, GEM_L), 8, 2, 18, 0.55)

# ---------------- chuyen dong ----------------
for anim, (beat, amp) in {"idle": (2, 1.0), "fly": (4, 1.8), "happy": (4, 2.0), "greet": (3, 1.5), "sleep": (1, 0.3)}.items():
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"wing_{n}", "rotation", lambda k: (0, 0, 0))
        p.animate(anim, f"wing_{n}", "scale", lambda k, b=beat, a=amp: (1 - 0.14 * a * (0.5 - 0.5 * math.cos(TAU * b * k)), 1 + 0.05 * a * S(TAU * b * k), 1))
        p.animate(anim, f"wing_{n}", "position", lambda k, b=beat, a=amp: (0, 0.5 * a * S(TAU * b * k), 0))
        p.animate(anim, f"float_rang{n}", "position", lambda k, s=s, a=amp: (0, 0.8 * a * S(TAU * 2 * k + s), 0))
    p.animate(anim, "tail0", "rotation", lambda k, a=amp: (0, 0, 22.5 * round(S(TAU * 2 * k) * min(1, a))))
    p.animate(anim, "halo", "scale", lambda k, a=amp: (1 + 0.04 * a * S(TAU * 4 * k),) * 3)
    p.animate(anim, "spin", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, -t * k, 0))
    for i in range(6):
        p.animate(anim, f"float{i}", "position", lambda k, i=i, a=amp: (0, 1.2 * a * S(TAU * 2 * k + i), 0))
    p.animate(anim, "circle", "scale", lambda k, a=amp: (1 + 0.05 * a * S(TAU * 2 * k), 1, 1 + 0.05 * a * S(TAU * 2 * k)))
    p.animate(anim, "glass", "position", lambda k, a=amp: (0, 0.3 * a * S(TAU * 2 * k), 0))
# vui: dong ho lat tron mot vong; chao: nghieng qua lai
p.animate("happy", "glass", "rotation", lambda k: (0, 0, 360 * k * k * (3 - 2 * k)))
p.animate("greet", "glass", "rotation", lambda k: (0, 0, 22.5 if 0.18 < k < 0.38 else -22.5 if 0.58 < k < 0.78 else 0))
p.animate("sleep", "glass", "rotation", lambda k: (0, 0, 22.5))
p.spawn_style, p.despawn_style = "ascend", "pop"
p.save()

"""Sach Phep Biet Bay (su thi): sach da bi an, mot mat tren gay, trang ve tran phap phat sang, but long ngong."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, mandala, twinkle, flame, feather, moving, sweep
from fx import rising

p = Pet(8, "sach_phep", "Sach Phep Biet Bay", "[su thi] do vat",
        "Sach da bia do boc vang, mat than tren gay, trang ve tran phap song, ngoc sach nhan vat, but long, nen va chu co")

COVER, DEEP, GOLD, GOLD_D, GOLD_L = "#8a2f4c", "#531830", "#f2c14e", "#97681a", "#fff0ac"
PAGE, EDGE, INK, RUNE, RUNE_L, RIBBON = "#fdf3da", "#d2bd8e", "#6b5844", "#2fd8c8", "#c8fff6", "#3fb27f"


def page_text(seed):
    """Trang giay: dong chu co, chu cai dau dong to, hinh ve phep phat sang theo nhip."""
    def art(t):
        W, H = 23, 31
        img = Image.new("RGBA", (W, H), PAGE)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W - 1, H - 1], outline=EDGE)
        gutter = W - 3 if seed == 0 else 2
        d.line([(gutter, 1), (gutter, H - 2)], fill="#eadbb4")
        glow = 0.5 + 0.5 * S(TAU * (t + seed * 0.5))
        col = (int(47 + 130 * glow), int(216 + 35 * glow), int(200 + 45 * glow))
        if seed == 0:
            d.rectangle([3, 3, 8, 8], fill=COVER, outline=GOLD)          # chu cai trang tri
            d.line([(5, 4), (5, 7)], fill=GOLD_L)
            d.line([(5, 4), (7, 5), (5, 6)], fill=GOLD_L)
            for y in (4, 6, 8):
                d.line([(10, y), (19 - y % 3, y)], fill=INK)
            for y in range(11, H - 2, 2):
                x = 3
                k = 0
                while x < W - 5:
                    n = 2 + (x * 3 + y + k) % 4
                    d.line([(x, y), (min(x + n, W - 5), y)], fill=INK if (y + k) % 5 else "#a2486a")
                    x += n + 2
                    k += 1
        else:
            cx, cy, R = 12, 12, 8
            d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col)
            d.ellipse([cx - R + 2, cy - R + 2, cx + R - 2, cy + R - 2], outline="#1a9a92")
            pts = [(cx + (R - 2) * math.cos(TAU * (i / 5 + t / 5) - TAU / 4), cy + (R - 2) * S(TAU * (i / 5 + t / 5) - TAU / 4)) for i in range(5)]
            d.line([pts[i] for i in (0, 2, 4, 1, 3, 0)], fill=col)
            d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=RUNE_L)
            for y in (23, 25, 27):
                d.line([(4, y), (W - 4 - y % 5, y)], fill=INK)
        return img
    return moving(art)


def leather(d, t, W, H):
    """Bia sau: da do, vien vang, huy hieu trang khuyet."""
    d.rectangle([0, 0, W, H], fill=COVER)
    for x in range(0, W, 3):
        for y in range((x // 3) % 2, H, 4):
            d.point((x, y), fill="#9c3a58")
    d.rectangle([1, 1, W - 2, H - 2], outline=GOLD_D)
    d.rectangle([3, 3, W - 4, H - 4], outline=GOLD)
    cx, cy = W // 2, H // 2
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=GOLD)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=GOLD)
    d.ellipse([cx - 2, cy - 7, cx + 8, cy + 3], fill=COVER)
    for x, y in ((5, 5), (W - 6, 5), (5, H - 6), (W - 6, H - 6)):
        d.polygon([(x, y - 2), (x + 2, y), (x, y + 2), (x - 2, y)], fill=GOLD_L, outline=GOLD_D)


def corner(d, t, W, H):
    d.rectangle([0, 0, W - 1, H - 1], fill=GOLD, outline=GOLD_D)
    d.line([(1, 1), (W - 2, 1)], fill=GOLD_L)
    d.polygon([(W // 2, 1), (W - 2, H // 2), (W // 2, H - 2), (1, H // 2)], fill="#d8345c", outline=GOLD_D)
    d.point((W // 2 - 1, H // 2 - 1), fill="#ffd0dc")


def spine(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=DEEP)
    for y in (2, H - 4):
        d.rectangle([0, y, W, y + 1], fill=GOLD)
    for y in range(8, H - 8, 7):
        cx = W // 2
        d.polygon([(cx, y - 2), (cx + 2, y), (cx, y + 2), (cx - 2, y)], fill=GOLD)


def glyph(seed):
    def art(t):
        img = Image.new("RGBA", (15, 15))
        d = ImageDraw.Draw(img)
        shapes = (((3, 2), (11, 2), (4, 12), (12, 12)), ((7, 1), (2, 12), (12, 5), (2, 5), (12, 12), (7, 1)),
                  ((3, 3), (11, 3), (7, 7), (3, 11), (11, 11)), ((7, 1), (7, 13), (3, 9), (11, 5), (7, 1)))[seed % 4]
        d.ellipse([0, 0, 14, 14], outline=(47, 216, 200, int(90 + 120 * abs(S(TAU * (t + seed / 4))))))
        d.line(shapes, fill=RUNE, width=2)
        d.line(shapes, fill=RUNE_L, width=1)
        return img
    return moving(art)


def quill(t):
    img = Image.new("RGBA", (24, 36))
    d = ImageDraw.Draw(img)
    feather(d, (5, 30), 68, 30, 5.6, "#f4f0ff", "#8f6ae0", "#5a3fa8", GOLD)
    d.line([(1, 35), (7, 27)], fill=GOLD_D, width=2)
    d.point((1, 35), fill="#2a1a40")
    return sweep(img, t)


quill.animated = True


def ribbon(d, t, W, H):
    d.polygon([(1, 0), (W - 2, 0), (W - 2, H - 1), (W // 2, H - 6), (1, H - 1)], fill=RIBBON, outline="#22704d")
    d.line([(3, 1), (3, H - 6)], fill="#8fe0b4")
    d.ellipse([W // 2 - 2, H // 2 - 2, W // 2 + 1, H // 2 + 1], fill=GOLD)


def loose_page(d, t, W, H):
    d.polygon([(1, 0), (W - 1, 1), (W - 2, H - 1), (0, H - 3)], fill=PAGE, outline=EDGE)
    for y in range(3, H - 3, 2):
        d.line([(2, y), (W - 3 - (y % 3), y)], fill=INK)
    d.ellipse([W // 2 - 2, H // 2, W // 2 + 2, H // 2 + 4], outline=RUNE)


# ---------------- gay sach + mat ----------------
p.box("body", (0, 11, 0.8), (2.6, 11.6, 2.4), DEEP, art={"north": draw(8, 35, spine), "south": draw(8, 35, spine)})
p.box("body", (0, 18.4, -0.1), (4.6, 4.6, 2), GOLD, mat="gold")
p.box("body", (0, 21.1, -0.1), (2.4, 0.9, 1.5), GOLD_L, mat="gold")
p.box("body", (0, 22.2, -0.1), (1.2, 1.4, 1.2), "#d8345c", mat="crystal", rot=(0, 0, 45), glow=True)
p.box("body", (0, 18.4, -1.15), (3.6, 3.6, 0.3), "#f7f2ff")
p.bone("eye", (0, 18.4, -1.33), "body")
p.plane("eye", (0, 18.4, -1.34), (3, 3.3), eye("#19b8a8", "#b8fff2", "#22111a", slit=True), glow=True)
p.bone("lid", (0, 18.4, -1.36), "body")
p.plane("lid", (0, 18.4, -1.37), (3, 3.3), lid("#22111a"))
for s in (1, -1):  # canh vang hai ben mat
    for j in range(3):
        p.box("body", (s * (2.8 + j * 0.9), 18.6 + j * 0.8, 0), (1.3, 0.7, 0.6), GOLD if j < 2 else GOLD_L, mat="gold", rot=(0, 0, s * 22.5))

# ---------------- hai nua bia + trang ----------------
back = draw(27, 36, leather)
cn = draw(7, 7, corner)
for s, n in ((1, "l"), (-1, "r")):
    w = p.bone(f"wing_{n}", (s * 1.2, 11, 0.8), "body")
    p.box(w, (s * 5.5, 11, 1.4), (8.8, 11.8, 0.8), COVER, art={"south": back})
    p.box(w, (s * 5.1, 11, 0.45), (7.8, 10.6, 1.1), EDGE, art={"north": page_text(0 if s < 0 else 1)})
    p.box(w, (s * 4.8, 11, -0.15), (7, 10.4, 0.2), PAGE, art={"north": page_text(0 if s < 0 else 1)})
    for y in (16.3, 5.7):
        p.box(w, (s * 9.4, y, 1.1), (1.9, 1.9, 1.6), GOLD, mat="gold", art={"north": cn, "south": cn})
    p.box(w, (s * 9.95, 11, 1.4), (0.7, 2, 1.1), GOLD, mat="gold")
    p.box(w, (s * 10.55, 11, 1.4), (0.5, 0.9, 0.8), RUNE_L, mat="crystal", glow=True)
# trang dang lat
page = p.bone("page", (0, 11, -0.3), "body")
leaf = draw(18, 30, loose_page)
p.box(page, (0, 11, -3.4), (0.2, 9.8, 6), PAGE, art={"east": leaf, "west": leaf})
# day danh dau
t = p.bone("tail0", (-1, 5.4, 0.2), "body")
p.plane(t, (-1, 2.6, -0.4), (1.9, 6.2), draw(9, 28, ribbon))
t2 = p.bone("tail1", (1.1, 5.4, 0.2), "body")
p.plane(t2, (1.1, 3.4, -0.2), (1.6, 4.6), draw(9, 22, ribbon))

# ---------------- tran phap noi tren trang, chu co, but, muc, nen ----------------
p.bone("halo", (0, 13, 3), "body")
p.plane("halo", (0, 13, 3.2), (23, 23), mandala(58, RUNE, GOLD_L, 8, (60, 220, 200, 38)), glow=True)
p.bone("spin", (0, 12, 0), "root")
for i in range(6):
    a = TAU * i / 6 + 0.55
    c = (12 * math.cos(a), 7 + (i % 3) * 5, 12 * S(a))
    f = p.bone(f"float{i}", c, "spin")
    p.plane(f, c, (3.6, 3.6), glyph(i), glow=True)
q = p.bone("float_but", (10.5, 17, -4), "root")
p.plane(q, (10.5, 18, -4), (6, 9), quill, (0, 0, -22.5), (10.5, 18, -4))
ink = p.bone("float_muc", (-10, 7, -4), "root")
p.box(ink, (-10, 6.4, -4), (3, 2.8, 3), "#2b2350", mat="crystal")
p.box(ink, (-10, 8.1, -4), (1.8, 0.7, 1.8), GOLD, mat="gold")
p.box(ink, (-10, 8.75, -4), (1.2, 0.7, 1.2), "#7a5232", mat="wood")
p.box(ink, (-10, 6.4, -5.55), (1.6, 1.4, 0.15), RUNE_L, mat="glow", glow=True)
fire = flame("#ff7a1e", "#ffc23a", "#fff6c0", 9, 13)
for i, (x, y, z) in enumerate(((-9.5, 15, 3), (9.5, 4, 2), (-4.5, 2.2, -6))):
    c = p.bone(f"float_nen{i}", (x, y, z), "root")
    p.box(c, (x, y, z), (1.2, 2.6, 1.2), "#f3ead2", mat="soft")
    p.box(c, (x, y - 1.5, z), (2, 0.5, 2), GOLD, mat="gold")
    for ry in (45, -45):
        p.plane(c, (x, y + 2.3, z), (1.6, 2.4), fire, (0, ry, 0), glow=True)
loose = draw(14, 20, loose_page)
for i, (x, y, z, rz) in enumerate(((-6.5, 23, 1, 22.5), (6.8, 24, 2, -22.5), (4.5, 1.8, -3, 45))):
    lp = p.bone(f"float_giay{i}", (x, y, z), "root")
    p.plane(lp, (x, y, z), (3.2, 4.4), loose, (0, 0, rz))
p.bone("circle", (0, 0.4, 0), "root")
p.plane("circle", (0, 0.4, 0), (19, 19), mandala(50, GOLD, RUNE, 6, (240, 200, 90, 45)), facing="y", glow=True)
for i, (x, y, z) in enumerate(((-8, 2.5, -6), (8.5, 10, -6), (0, 26, 0), (-11, 20, -2))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.2, 2.2), twinkle(RUNE_L if i % 2 else GOLD_L), glow=True)
rising(p, 9, (RUNE_L, GOLD_L, RUNE), 8, 6, 17, 0.6)

# ---------------- chuyen dong: bia vo canh, trang lat lien tuc ----------------
# (nhip vo, goc nen, bien do co, so trang lat)
for anim, (beat, base, amp, flips) in {"idle": (2, 22.5, 0.12, 2), "fly": (4, 22.5, 0.3, 1), "happy": (4, 22.5, 0.35, 4),
                                       "greet": (2, 0, 0.18, 3), "sleep": (1, 67.5, 0.05, 0)}.items():
    for s, n in ((1, "l"), (-1, "r")):
        p.animate(anim, f"wing_{n}", "rotation", lambda k, s=s, b=base: (0, s * b, 0))
        p.animate(anim, f"wing_{n}", "scale", lambda k, f=beat, a=amp: (1 - a * (0.5 - 0.5 * math.cos(TAU * f * k)), 1, 1))
    p.animate(anim, "page", "rotation", lambda k, f=flips: (0, -67.5 * math.cos(math.pi * ((k * f) % 1)) if f else 0, 0))
    a = beat / 2
    p.animate(anim, "halo", "scale", lambda k, a=a: (1 + 0.04 * a * S(TAU * 2 * k),) * 3)
    p.animate(anim, "spin", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, t * k, 0))
    for i in range(6):
        p.animate(anim, f"float{i}", "position", lambda k, i=i, a=a: (0, 1.1 * a * S(TAU * 2 * k + i), 0))
    p.animate(anim, "float_but", "position", lambda k, a=a: (1.2 * a * S(TAU * 3 * k), 1.0 * a * abs(S(TAU * 6 * k)), 0))
    p.animate(anim, "float_muc", "position", lambda k, a=a: (0, 0.9 * a * S(TAU * k + 2), 0))
    for i in range(3):
        p.animate(anim, f"float_giay{i}", "position", lambda k, i=i, a=a: (0.8 * S(TAU * k + i * 2), 1.4 * a * S(TAU * 2 * k + i), 0))
        p.animate(anim, f"float_giay{i}", "scale", lambda k, i=i: (abs(math.cos(TAU * k + i)) * 0.7 + 0.3, 1, 1))
        p.animate(anim, f"float_nen{i}", "position", lambda k, i=i: (0, 0.6 * S(TAU * k + i * 2), 0))
    p.animate(anim, "tail0", "position", lambda k, a=a: (0.4 * a * S(TAU * 2 * k), 0, 0))
    p.animate(anim, "tail1", "position", lambda k, a=a: (0.3 * a * S(TAU * 2 * k - 1.4), 0, 0))
p.animate("sleep", "page", "scale", lambda k: (1, 1, 0.3))
p.animate("greet", "body", "rotation", lambda k: (22.5 if 0.2 < k < 0.45 or 0.6 < k < 0.82 else 0, 0, 0))
p.animate("happy", "body", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.4 else -22.5 if 0.6 < k < 0.8 else 0))
p.spawn_style, p.despawn_style = "ascend", "drop"
p.save()

"""Heo Dat (thuong): heo dat su hong ve hoa sen, khe bo xu tren lung, deo dong tien vang, ngoi tren chieu Tet voi li xi,
hoa mai va cai bua go (thinh thoang liec sang ma toat mo hoi). Vui thi xoay tron, mua xu."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw

p = Pet(39, "heo_dat", "Heo Dat", "[thuong] do vat",
        "Heo dat su hong ve hoa sen: an xu, liec cai bua ma toat mo hoi, lac mong di bo, xoay tron mua xu, ngu chay bong bong mui")

GLAZE, GLAZE_D, GLAZE_L, SHINE = "#f8849c", "#d85878", "#ffacbc", "#fff0f4"
GOLD, GOLD_D, GOLD_L = "#ffc840", "#b87c18", "#fff0a0"
RED, RED_D = "#dc3c44", "#a02030"
INK, LEAF, LEAF_D = "#3c1824", "#64b450", "#3c8838"


def lotus(a, y, cy=7.6, k=1.0):
    """Hoa sen ve tay: a la truc ngang cua mat. Canh sau ve truoc, canh giua de len."""
    a, y = a / k, (y - cy) / k
    hit = None
    for ox, oy, rx, ry, tilt, fill, tip in ((-2.25, -0.4, 0.8, 1.7, -1.0, "#ff6c8c", "#d82c58"), (2.25, -0.4, 0.8, 1.7, 1.0, "#ff6c8c", "#d82c58"),
                                            (-1.3, 0.25, 0.9, 2.1, -0.5, "#ffc0d0", "#ff6c8c"), (1.3, 0.25, 0.9, 2.1, 0.5, "#ffc0d0", "#ff6c8c"),
                                            (0, 0.5, 1.05, 2.45, 0, "#fffafa", "#ff88a4")):
        u, v = a - ox, y - oy
        u, v = u * math.cos(tilt) - v * S(tilt), u * S(tilt) + v * math.cos(tilt)
        if abs(v) < ry:
            edge = rx * (1 - (v / ry) ** 2) ** 0.8
            if abs(u) < edge:
                hit = "#8c1034" if abs(u) > edge - 0.34 else tip if v > ry * 0.45 else fill
    if hit:
        return hit
    if -2.4 < y < -1.5 and abs(a) < 3.6 - (-1.5 - y) * 1.6:
        return LEAF_D if y < -1.95 else LEAF
    if abs(a) < 0.5 and -1.7 < y < -1.2:
        return GOLD
    return None


def glaze(ax, cx, cy, w, h, deco=None):
    """Men su: toi dan xuong duoi, vet bong, vien vang; toa do that de cac khoi chong nhau khop mau."""
    def fn(d, t, W, H):
        for px in range(W):
            for py in range(H):
                a = cx - w / 2 + (px + 0.5) / W * w
                y = cy + h / 2 - (py + 0.5) / H * h
                c = GLAZE_L if y > 11.4 else GLAZE if y > 5.4 else GLAZE_D
                if ax == "front" and ((abs(a) - 3.5) / 0.95) ** 2 + ((y - 8.3) / 0.65) ** 2 < 1:
                    c = "#ff5c80"
                if 4.55 < y < 5.05:
                    c = GOLD if y > 4.75 else GOLD_D
                if deco:
                    c = deco(a, y) or c
                d.point((px, py), fill=c)
        if ax == "front":
            return
        g = int(W * (0.16 + 0.04 * S(TAU * t)))
        for dx, top, bot in ((g, 0.12, 0.42), (g + 3, 0.16, 0.26)):
            d.line([(dx, int(H * top)), (dx, int(H * bot))], fill=SHINE)
            d.line([(dx + 1, int(H * top)), (dx + 1, int(H * bot))], fill=SHINE)
    fn.animated = True
    return fn


def top_glaze(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GLAZE_L)
    for x, y in ((W // 5, H // 5), (W * 3 // 4, H * 2 // 3), (W // 3, H * 3 // 4)):
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=SHINE)
    d.rectangle([1, 1, W - 2, H - 2], outline=GLAZE)


def under(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GLAZE_D)
    d.ellipse([W // 3, H // 3, W * 2 // 3, H * 2 // 3], fill="#b4805c", outline=GLAZE_D)


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    d.line([(W - 1, 0), (W - 1, H)], fill=GOLD_D)


def red(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.line([(0, 0), (W, 0)], fill="#ff7a80")
    d.line([(0, H - 1), (W, H - 1)], fill=RED_D)


def pink(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GLAZE)
    d.line([(0, 0), (W, 0)], fill=GLAZE_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GLAZE_D)


def snout(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GLAZE_L)
    d.rectangle([0, 0, W - 1, H - 1], outline=GLAZE_D)
    d.line([(2, 2), (W // 3, 2)], fill=SHINE)
    for x in (W // 2 - 4, W // 2 + 3):
        d.ellipse([x - 1, H // 2 - 2, x + 2, H // 2 + 3], fill=RED_D)


def wood(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#c48c54")
    for i in range(W * H // 8):
        x, y = (i * 7 + 2) % W, (i * 5 + i // 2) % H
        d.line([(x, y), (x + 2, y)], fill="#94602c" if i % 3 == 0 else "#dcac74")


# ---------------- tranh ----------------
def eye_art(t):
    img = Image.new("RGBA", (9, 10))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 8, 9], fill=(60, 24, 36, 255))
    d.rectangle([1, 2, 3, 4], fill=(255, 255, 255, 255))
    d.point((6, 7), fill=(255, 255, 255, 255))
    return img


def lid_art(t):
    img = Image.new("RGBA", (9, 10))
    d = ImageDraw.Draw(img)
    d.line([(1, 7), (3, 4), (5, 4), (7, 7)], fill=(60, 24, 36, 255), width=2)
    return img


def mouth_art(t):
    img = Image.new("RGBA", (14, 6))
    d = ImageDraw.Draw(img)
    d.line([(1, 0), (3, 3), (5, 4), (8, 4), (10, 3), (12, 0)], fill=(60, 24, 36, 255), width=1)
    d.rectangle([6, 4, 8, 5], fill=(255, 120, 130, 255))
    return img


def coin(phase):
    def art(t):
        img = Image.new("RGBA", (11, 11))
        d = ImageDraw.Draw(img)
        half = max(1.2, abs(math.cos(math.pi * (t * 2 + phase))) * 5)
        d.ellipse([5 - half, 0, 5 + half, 10], fill=(255, 200, 64, 255), outline=(160, 104, 20, 255))
        if half > 2.5:
            d.ellipse([5 - half * 0.6, 2, 5 + half * 0.6, 8], outline=(255, 240, 160, 255))
            d.rectangle([4, 4, 6, 6], fill=(160, 104, 20, 255))
        return img
    art.animated = True
    return art


def flat_coin(t):
    img = Image.new("RGBA", (11, 11))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 10, 10], fill=(255, 200, 64, 255), outline=(160, 104, 20, 255))
    d.ellipse([2, 2, 8, 8], outline=(255, 240, 160, 255))
    d.rectangle([4, 4, 6, 6], fill=(160, 104, 20, 255))
    return img


def pendant(t):
    img = Image.new("RGBA", (22, 20))
    d = ImageDraw.Draw(img)
    d.line([(0, 0), (8, 5)], fill=(220, 60, 68, 255), width=2)
    d.line([(21, 0), (13, 5)], fill=(220, 60, 68, 255), width=2)
    d.ellipse([5, 3, 16, 14], fill=(255, 200, 64, 255), outline=(160, 104, 20, 255))
    d.ellipse([7, 5, 14, 12], outline=(255, 240, 160, 255))
    d.rectangle([9, 7, 12, 10], fill=(160, 32, 48, 255))
    sway = round(S(TAU * t * 2))
    for x in (9, 11, 13):
        d.line([(x, 15), (x - 1 + sway, 19)], fill=(220, 60, 68, 255))
    d.rectangle([9, 14, 12, 15], fill=(160, 32, 48, 255))
    return img


pendant.animated = True


def mat_art(t):
    img = Image.new("RGBA", (48, 48))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([2, 2, 45, 45], 6, fill=(214, 52, 62, 235), outline=(150, 24, 44, 255))
    d.rounded_rectangle([5, 5, 42, 42], 4, outline=(255, 200, 64, 255))
    d.rounded_rectangle([7, 7, 40, 40], 3, outline=(255, 200, 64, 255))
    for x, y in ((10, 10), (37, 10), (10, 37), (37, 37)):
        for i in range(5):
            a = TAU * i / 5
            d.ellipse([x + 2.4 * math.cos(a) - 1.5, y + 2.4 * S(a) - 1.5, x + 2.4 * math.cos(a) + 1.5, y + 2.4 * S(a) + 1.5], fill=(255, 220, 80, 255))
        d.point((x, y), fill=(200, 100, 20, 255))
    for r in (14, 11):
        d.ellipse([24 - r, 24 - r, 24 + r, 24 + r], outline=(236, 120, 70, 255))
    return img


def envelope(t):
    img = Image.new("RGBA", (12, 17))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 11, 16], fill=(220, 56, 64, 255), outline=(255, 200, 64, 255))
    d.polygon([(1, 1), (10, 1), (6, 6), (5, 6)], fill=(176, 36, 52, 255), outline=(255, 200, 64, 255))
    d.ellipse([3, 7, 8, 12], fill=(255, 200, 64, 255), outline=(160, 104, 20, 255))
    return img


def mai(t):
    """Canh hoa mai vang."""
    img = Image.new("RGBA", (30, 40))
    d = ImageDraw.Draw(img)
    for a, b in (((15, 39), (14, 26)), ((14, 26), (8, 16)), ((8, 16), (9, 6)), ((14, 26), (21, 17)), ((21, 17), (20, 11)), ((8, 16), (3, 13))):
        d.line([a, b], fill=(120, 76, 44, 255), width=2)
    sway = round(S(TAU * t))
    for x, y in ((9, 7), (21, 12), (5, 17), (21, 24), (12, 22)):
        x += sway if y < 16 else 0
        for i in range(5):
            a = TAU * i / 5 - 1.57
            px, py = x + 3.1 * math.cos(a), y + 3.1 * S(a)
            d.ellipse([px - 1.9, py - 1.9, px + 1.9, py + 1.9], fill=(255, 220, 56, 255))
        d.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=(240, 130, 24, 255))
    for x, y in ((12, 11), (25, 16), (17, 25)):
        d.ellipse([x - 1, y - 1, x + 2, y + 2], fill=(176, 208, 80, 255))
    return img


mai.animated = True


def sweat(t):
    img = Image.new("RGBA", (9, 12))
    d = ImageDraw.Draw(img)
    d.polygon([(4, 0), (8, 7), (6, 11), (2, 11), (0, 7)], fill=(140, 216, 255, 255), outline=(56, 140, 220, 255))
    d.rectangle([2, 7, 3, 8], fill=(255, 255, 255, 255))
    return img


def bubble(t):
    img = Image.new("RGBA", (14, 14))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 13, 13], fill=(196, 236, 255, 190), outline=(104, 180, 236, 255))
    d.rectangle([3, 3, 5, 4], fill=(255, 255, 255, 255))
    d.point((3, 5), fill=(255, 255, 255, 255))
    return img


def spark(t):
    img = Image.new("RGBA", (11, 11))
    d = ImageDraw.Draw(img)
    r = 3 + 2 * S(TAU * t * 2)
    d.polygon([(5, 5 - r), (6, 4), (5 + r, 5), (6, 6), (5, 5 + r), (4, 6), (5 - r, 5), (4, 4)], fill=(255, 240, 160, 255))
    return img


spark.animated = True


def heart(t):
    img = Image.new("RGBA", (16, 14))
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if ch == "o" else (255, 72, 110, 255))
    return img


heart.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (90, 30, 60, 255)), (0, (255, 255, 255, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def block(bone, c, sz, color, north=None, south=None, side=None, up=None, down=None, mat="soft"):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {}
    if north:
        art["north"] = draw(*px(w, h), north)
    if south:
        art["south"] = draw(*px(w, h), south)
    if side:
        art["east"] = art["west"] = draw(*px(dp, h), side)
    if up:
        art["up"] = draw(*px(w, dp), up)
    if down:
        art["down"] = draw(*px(w, dp), down)
    p.box(bone, c, sz, color, art=art or None, mat=mat)


def around(bone, c, sz, color, fn, mat="soft"):
    block(bone, c, sz, color, north=fn, south=fn, side=fn, up=fn, down=fn, mat=mat)


# ---------------- than heo (khoi tron ghep tu 4 hop) ----------------
p.groups["body"]["origin"] = [0, 6, 0]
for c, sz in (((0, 8, 0), (11, 8, 11)), ((0, 8, 0), (12.6, 5.8, 8.6)), ((0, 8, 0), (8.6, 9.6, 8.6)), ((0, 8, 0), (8.6, 5.8, 12.6))):
    w, h, dp = sz
    block("body", c, sz, GLAZE, north=glaze("front", 0, c[1], w, h), south=glaze("back", 0, c[1], w, h, lambda a, y: lotus(a, y, 8, 1.15)),
          side=glaze("side", 0, c[1], dp, h, lambda a, y: lotus(a, y, 8, 1.1)), up=top_glaze, down=under)
# khe bo xu
around("body", (0, 12.9, 0), (5.2, 0.3, 2), GOLD, gold)
p.box("body", (0, 13.07, 0), (3.8, 0.1, 0.7), INK)
# mui
p.bone("mui", (0, 7.9, -6.3), "body")
block("mui", (0, 7.9, -7.05), (4.6, 3.1, 1.5), GLAZE_L, north=snout, side=pink, up=pink, down=pink)
p.plane("body", (0, 5.7, -6.33), (3.4, 1.45), mouth_art)
p.plane("body", (0, 3.9, -6.55), (4.4, 4), pendant)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.75, 10.1, -6.32), "body")
    p.plane(f"eye_{n}", (s * 2.75, 10.05, -6.33), (1.7, 1.9), eye_art)
    p.bone(f"lid_{n}", (s * 2.75, 10.1, -6.36), "body")
    p.plane(f"lid_{n}", (s * 2.75, 10.05, -6.37), (1.85, 2.05), lid_art)
    # tai
    e = p.bone(f"ear_{n}", (s * 3.4, 12.4, -2.6), "body")
    for x, y, w, h, dp in ((3.6, 13.2, 3.2, 1.6, 1.8), (4.0, 14.5, 2.4, 1.1, 1.5), (4.4, 15.45, 1.4, 0.8, 1.2)):
        around(e, (s * x, y, -2.6), (w, h, dp), GLAZE, pink)
    for x, y, w, h in ((3.6, 13.3, 1.7, 1.5), (4.0, 14.5, 1.1, 0.95)):
        around(e, (s * x, y, -2.6 - 0.95), (w, h, 0.2), GOLD, gold, "gold")
    # chan
    for i, z in enumerate((-3.3, 3.3)):
        b = p.bone(f"leg_{n}{i}", (s * 3.5, 4, z), "body")
        around(b, (s * 3.7, 2.8, z), (2.8, 2.4, 2.8), GLAZE, pink)
        around(b, (s * 3.7, 1.55, z), (3.1, 0.8, 3.1), GOLD, gold, "gold")
# duoi xoan
tl = p.bone("tail", (0, 10.6, 6.3), "body")
for x, y, z, w in ((0, 10.7, 6.6, 1.2), (0.7, 11.1, 7.1, 1.1), (0.7, 12.0, 7.3, 1.0), (-0.1, 12.4, 7.4, 0.95), (-0.6, 11.8, 7.5, 0.85), (-0.2, 11.4, 7.7, 0.7)):
    around(tl, (x, y, z), (w, w, w), GLAZE, pink)

# ---------------- chieu Tet, li xi, xu, hoa mai, bua ----------------
p.bone("circle", (0, 1.1, 0), "root")
p.plane("circle", (0, 1.1, 0), (23, 23), mat_art, facing="y")
for x, z, w, h in ((-7.6, -5.4, 3, 4.2), (-6, -7.2, 2.6, 3.7), (6.6, 6.8, 3, 4.2)):
    p.plane("circle", (x, 1.2 + (x % 1) * 0.05, z), (w, h), envelope, facing="y")
for x, z in ((3.6, -8.2), (6, -7), (-8.4, 1.4)):
    p.plane("circle", (x, 1.3, z), (2.2, 2.2), flat_coin, facing="y")
for x, z, n in ((-8, -1.8, 4), (-7.6, 4.4, 3), (8.2, -5, 2)):
    for k in range(n):
        p.box("circle", (x + (k % 2) * 0.15, 1.35 + k * 0.45, z), (1.7, 0.4, 1.7), GOLD if k % 2 else GOLD_D, mat="gold")
    p.plane("circle", (x + ((n - 1) % 2) * 0.15, 1.35 + (n - 1) * 0.45 + 0.22, z), (1.7, 1.7), flat_coin, facing="y")
p.bone("anten_mai", (-9, 1, 3), "root")
p.plane("anten_mai", (-9, 7, 3), (8.4, 11.2), mai)
around("root", (-9, 1.9, 3), (2.6, 1.8, 2.6), "#3c6cb4", gold, "gold")
p.bone("bua", (9.6, 1.2, -2), "root")
around("bua", (9.6, 3.9, -2), (1.05, 5.6, 1.05), "#94602c", wood, "wood")
around("bua", (9.6, 1.7, -2), (1.35, 1.1, 1.35), RED, red, "soft")
around("bua", (9.6, 7.9, -2), (4.8, 2.5, 2.6), "#c48c54", wood, "wood")
for x in (7.3, 11.9):
    around("bua", (x, 7.9, -2), (0.9, 2.8, 2.9), RED, red, "soft")

# ---------------- xu roi, mo hoi, bong bong, tim, Zzz ----------------
N = 6
for i in range(N):
    f = p.bone(f"float_xu{i}", (0, 19, 0), "root")
    p.plane(f, (0, 19, 0), (2.6, 2.6), coin(i / N), glow=True)
p.bone("float_moh", (5.6, 13.4, -5), "root")
p.plane("float_moh", (5.6, 13.4, -5), (1.8, 2.4), sweat)
p.bone("float_bong", (1.6, 7.6, -8), "root")
p.plane("float_bong", (2.9, 7.6, -8), (3.2, 3.2), bubble)
p.bone("float_tim", (-7.5, 17, -4), "root")
p.plane("float_tim", (-7.5, 17, -4), (4.6, 4), heart, glow=True)
p.bone("float_zz", (-6.5, 15.5, -5), "root")
p.plane("float_zz", (-6.5, 15.5, -5), (4.8, 4.8), zzz, glow=True)
for i, (x, y, z) in enumerate(((8.6, 15, -2), (-8.4, 12, -5), (7, 6, -8))):
    f = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (2.2, 2.2), spark, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def drop(t0, dur, x=0.0, y0=7.0):
    """Xu roi vao khe."""
    u = lambda k: (k - t0) / dur
    pos = lambda k: (x * (1 - min(1, max(0, u(k)))), y0 - (y0 + 5.6) * min(1.0, max(0.0, u(k))) ** 2, 0)
    scale = lambda k: (max(0.01, min(1.0, u(k) * 6, (1 - u(k)) * 7)),) * 3 if 0 < u(k) < 1 else HIDE
    return pos, scale


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    p.animate(anim, "root", "rotation", still)
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "body", "position", still)
    p.animate(anim, "body", "scale", lambda k: (1 + 0.01 * S(TAU * 2 * k), 1 + 0.018 * S(TAU * 2 * k), 1 + 0.01 * S(TAU * 2 * k)))
    p.animate(anim, "mui", "position", lambda k: (0, 0, 0))
    p.animate(anim, "tail", "position", lambda k: (0.3 * S(TAU * 4 * k), 0, 0))
    p.animate(anim, "bua", "position", still)
    for n in ("l", "r"):
        p.animate(anim, f"ear_{n}", "rotation", still)
        p.animate(anim, f"eye_{n}", "position", still)
        for i in range(2):
            p.animate(anim, f"leg_{n}{i}", "position", still)
    for i in range(N):
        p.animate(anim, f"float_xu{i}", "position", still)
        p.animate(anim, f"float_xu{i}", "scale", lambda k: HIDE)
    for name in ("float_moh", "float_bong", "float_tim", "float_zz"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "float_moh", "position", still)

# cho: an hai dong xu, roi liec cai bua (ben phai) ma toat mo hoi, run run
for i, t0 in ((0, 0.04), (1, 0.3)):
    pos, sc = drop(t0, 0.18)
    p.animate("idle", f"float_xu{i}", "position", pos)
    p.animate("idle", f"float_xu{i}", "scale", sc)
scared = lambda k: 0.62 < k < 0.9
p.animate("idle", "body", "position", lambda k: (0.18 * (int(k * 64) % 2 * 2 - 1) if scared(k) else 0, -0.35 if 0.22 < k < 0.27 or 0.48 < k < 0.53 else 0, 0))
for n in ("l", "r"):
    p.animate("idle", f"eye_{n}", "position", lambda k: (-0.32 if scared(k) else 0, 0, 0))
    p.animate("idle", f"ear_{n}", "rotation", lambda k, s=1 if n == "l" else -1: (0, 0, -s * 22.5 if scared(k) or 0.23 < k < 0.3 else 0))
p.animate("idle", "float_moh", "scale", pop(0.62, 0.92))
p.animate("idle", "float_moh", "position", lambda k: (0, -2.2 * min(1, max(0, (k - 0.66) / 0.24)), 0))
# di: lach cach bon chan, nhun nhay
step = lambda k: S(TAU * 4 * k)
p.animate("fly", "body", "position", lambda k: (0, 1.1 * abs(step(k)), 0))
for n, s in (("l", 1), ("r", -1)):
    for i in range(2):
        d = s * (1 if i == 0 else -1)
        p.animate("fly", f"leg_{n}{i}", "position", lambda k, d=d: (0, 0.8 * max(0, d * step(k)) - 1.1 * abs(step(k)) * (d * step(k) < 0), -0.9 * d * step(k)))
    p.animate("fly", f"ear_{n}", "rotation", lambda k: (22.5 if step(k) > 0 else 0, 0, 0))
# vui: nhay xoay tron, mua xu
turn = lambda k: min(1.0, max(0.0, (k - 0.1) / 0.55))
p.animate("happy", "body", "rotation", lambda k: (0, 360 * turn(k), 0))
p.animate("happy", "body", "position", lambda k: (0, 5 * S(math.pi * turn(k)) + (1.6 * abs(S(TAU * 3 * (k - 0.65))) if k > 0.65 else 0), 0))
for i in range(N):
    a = TAU * i / N + 0.4
    t0 = 0.08 + 0.1 * i
    u = lambda k, t0=t0: ((k - t0) / 0.34)
    p.animate("happy", f"float_xu{i}", "position", lambda k, a=a, u=u: (10 * math.cos(a), 6 - 20 * min(1.0, max(0.0, u(k))) ** 1.6, 8 * S(a)))
    p.animate("happy", f"float_xu{i}", "scale", lambda k, u=u: (max(0.01, min(1.0, u(k) * 6, (1 - u(k)) * 5)),) * 3 if 0 < u(k) < 1 else HIDE)
p.animate("happy", "float_tim", "scale", pop(0.55, 0.98))
# chao: cui dau hai lan, ve tai, khit mui
bow = lambda k: 0.2 < k < 0.38 or 0.55 < k < 0.73
p.animate("greet", "body", "rotation", lambda k: (22.5 if bow(k) else 0, 0, 0))
p.animate("greet", "body", "position", lambda k: (0, 1.3 if bow(k) else 0, 0))
p.animate("greet", "mui", "position", lambda k: (0.3 * S(TAU * 8 * k), 0, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("greet", f"ear_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * (int(k * 12) % 2)) if 0.1 < k < 0.9 else (0, 0, 0))
p.animate("greet", "float_tim", "scale", pop(0.15, 0.9))
pos, sc = drop(0.62, 0.28)
p.animate("greet", "float_xu0", "position", pos)
p.animate("greet", "float_xu0", "scale", sc)
# ngu: co chan, phong bong bong mui
p.animate("sleep", "body", "position", lambda k: (0, -1.2 + 0.2 * S(TAU * k), 0))
for n in ("l", "r"):
    for i in range(2):
        p.animate("sleep", f"leg_{n}{i}", "position", lambda k: (0, 1.1, 0))
    p.animate("sleep", f"ear_{n}", "rotation", lambda k, s=1 if n == "l" else -1: (0, 0, -s * 22.5))
p.animate("sleep", "float_bong", "scale", lambda k: (0.35 + 0.75 * S(math.pi * ((k * 2) % 1)),) * 3)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "drop", "rise"
p.save()

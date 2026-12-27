"""May Gap Thu (su thi): may gap thu bong song. Tu hong co mat cuoi o bung, can dieu khien, long kinh day thu bong,
can gap chay that (ha, kep gau, nhac len, tha xuong lo), bien LUCKY nhap nhay, sao xoay. Vui: trung lon mua xu va giay mau."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, sweep

p = Pet(54, "may_gap_thu", "May Gap Thu", "[su thi] may moc",
        "May gap thu bong song: can gap tu gap gau bong, bien LUCKY nhap nhay, mat cuoi o bung, trung lon mua xu va giay mau")

PINK, PINK_D, PINK_L = "#ff6cac", "#c83c7c", "#ffb0d4"
CYAN, CYAN_D, CYAN_L = "#40d8e8", "#1c98b0", "#b4f8ff"
YELLOW, YELLOW_D, YELLOW_L = "#ffd848", "#c89018", "#fff4a8"
CREAM, CREAM_D = "#fff4e4", "#ecd4bc"
METAL, METAL_D, METAL_L = "#b8c0d8", "#6c7498", "#eef2ff"
INK = "#341430"


# ---------------- than tu ----------------
def side_art(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=PINK)
    d.line([(0, 0), (0, H)], fill=PINK_L)
    d.line([(W - 1, 0), (W - 1, H)], fill=PINK_D)
    for x in range(-H, W, 9):                                                             # soc cheo
        d.line([(x, H), (x + H, 0)], fill=PINK_L, width=2)
    cx, cy = W // 2, H // 2
    r = min(W, H) * 0.3
    pts = [(cx + (r if i % 2 == 0 else r * 0.45) * math.cos(TAU * i / 10 - math.pi / 2),
            cy + (r if i % 2 == 0 else r * 0.45) * S(TAU * i / 10 - math.pi / 2)) for i in range(10)]
    d.polygon(pts, fill=YELLOW, outline=YELLOW_D)


def belly(d, t, W, H):
    """Mat truoc duoi: nen kem vien hong (mat + mieng la plane rieng), ma hong."""
    d.rectangle([0, 0, W, H], fill=PINK)
    d.rounded_rectangle([3, 2, W - 4, H - 3], 4, fill=CREAM, outline=PINK_D)
    cx = W // 2
    for s in (1, -1):
        d.ellipse([cx + s * 15 - 3, H // 2, cx + s * 15 + 3, H // 2 + 3], fill="#ff98a8")
    d.point((5, 4), fill=YELLOW)
    d.point((W - 6, 4), fill=YELLOW)


def back_art(d, t, W, H):
    side_art(d, t, W, H)
    d.rectangle([W // 2 - 8, H - 12, W // 2 + 8, H - 5], fill=METAL_D)
    for x in range(W // 2 - 6, W // 2 + 7, 3):
        d.line([(x, H - 11), (x, H - 6)], fill=INK)


def trim(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CYAN)
    d.line([(0, 0), (W, 0)], fill=CYAN_L)
    d.line([(0, H - 1), (W, H - 1)], fill=CYAN_D)
    for x in range(2, W - 1, 5):
        d.point((x, H // 2), fill="#ffffff")


def post(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CYAN)
    d.line([(0, 0), (0, H)], fill=CYAN_L)
    d.line([(W - 1, 0), (W - 1, H)], fill=CYAN_D)
    k = int(t * 8)
    for i, y in enumerate(range(2, H - 1, 4)):                                            # den chay doc cot
        d.rectangle([0, y, W, y + 1], fill=YELLOW_L if (i + k) % 3 == 0 else CYAN_D)


post.animated = True


def floor(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c5cd0")
    for x in range(0, W, 8):
        for y in range(0, H, 8):
            if (x + y) // 8 % 2:
                d.rectangle([x, y, x + 7, y + 7], fill="#a474e4")


def backwall(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#4c2c84")
    for y in range(H):
        if y > H * 0.55:
            d.line([(0, y), (W, y)], fill="#6c3c9c")
    rnd = random.Random(7)
    for i in range(16):
        x, y = rnd.randrange(2, W - 2), rnd.randrange(2, H - 2)
        if (t + i * 0.13) % 1 < 0.6:
            d.line([(x - 1, y), (x + 1, y)], fill=YELLOW_L)
            d.line([(x, y - 1), (x, y + 1)], fill=YELLOW_L)
        else:
            d.point((x, y), fill=CYAN_L)
    d.arc([W // 2 - 12, 4, W // 2 + 12, 28], 180, 360, fill=PINK_L, width=2)
    d.arc([W // 2 - 8, 8, W // 2 + 8, 24], 180, 360, fill=CYAN_L, width=2)


backwall.animated = True


def marquee(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=PINK_D)
    d.rectangle([3, 3, W - 4, H - 4], fill=INK)
    k = int(t * 8)
    cols = (YELLOW_L, CYAN_L, PINK_L)
    font = {"L": ("#...", "#...", "#...", "#...", "#...", "#...", "####"),
            "U": ("#..#", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."),
            "C": (".###", "#...", "#...", "#...", "#...", "#...", ".###"),
            "K": ("#..#", "#..#", "#.#.", "##..", "#.#.", "#..#", "#..#"),
            "Y": ("#..#", "#..#", "#..#", ".##.", ".#..", ".#..", ".#..")}
    for i, ch in enumerate("LUCKY"):
        x0 = W // 2 - 14 + i * 6
        y0 = H // 2 - 3 - (1 if (i + k) % 5 == 0 else 0)
        col = cols[(i + k) % 3]
        for j, row in enumerate(font[ch]):
            for m, c in enumerate(row):
                if c == "#":
                    d.point((x0 + m, y0 + j), fill=col)
    n = 0
    for x in range(1, W - 1, 4):                                                          # bong den vien
        for y in (0, H - 2):
            d.rectangle([x, y, x + 1, y + 1], fill=YELLOW_L if (n + k) % 2 else "#ff9c3c")
            n += 1


marquee.animated = True


def roof(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CYAN)
    d.rectangle([0, 0, W - 1, H - 1], outline=CYAN_L)
    d.rectangle([3, 3, W - 4, H - 4], outline=CYAN_D)
    for x, y in ((6, 6), (W - 7, 6), (6, H - 7), (W - 7, H - 7)):
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=YELLOW)


def shelf(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=YELLOW)
    d.line([(0, 0), (W, 0)], fill=YELLOW_L)
    d.line([(0, H - 1), (W, H - 1)], fill=YELLOW_D)
    for x in range(1, W, 6):
        d.line([(x, H - 2), (x + 3, 1)], fill=YELLOW_L)


def solid(color, light, dark):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=color)
        d.line([(0, 0), (W, 0)], fill=light)
        d.line([(0, H - 1), (W, H - 1)], fill=dark)
        d.rectangle([1, 1, max(1, W // 3), max(1, H // 3)], fill=light)
    return fn


def door(t):
    img = Image.new("RGBA", (20, 9))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, 19, 8], 2, fill=(52, 20, 48, 255), outline=(108, 116, 152, 255))
    d.rectangle([2, 2, 17, 6], fill=(184, 192, 216, 255))
    d.line([(3, 3), (16, 3)], fill=(238, 242, 255, 255))
    d.text((7, 0), "", fill=(0, 0, 0, 0))
    return img


# ---------------- mat ----------------
def hole(t):
    img = Image.new("RGBA", (12, 12))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 11, 11], fill=(52, 20, 48, 255), outline=(255, 216, 72, 255))
    d.rectangle([2, 2, 9, 9], outline=(24, 8, 28, 255))
    return img


def smile(t):
    img = Image.new("RGBA", (14, 8))
    d = ImageDraw.Draw(img)
    d.line([(2, 2), (4, 4), (6, 5), (8, 5), (9, 4), (11, 2)], fill=(116, 30, 70, 255), width=1)
    return img


def laugh(t):
    img = Image.new("RGBA", (14, 10))
    d = ImageDraw.Draw(img)
    d.pieslice([1, -8, 12, 8], 0, 180, fill=(150, 36, 80, 255), outline=(100, 24, 60, 255))
    d.ellipse([5, 4, 9, 7], fill=(255, 130, 150, 255))
    return img


# ---------------- kinh, can gap ----------------
def glass(w, h, phase):
    def art(t):
        img = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, w - 1, h - 1], fill=(190, 240, 255, 26), outline=(220, 250, 255, 210))
        d.line([(4, h - 8), (w // 3, 4)], fill=(255, 255, 255, 120), width=2)
        d.line([(8, h - 6), (w // 3 + 3, 6)], fill=(255, 255, 255, 80))
        g = int(((t + phase) % 1) * (w + h + 20)) - 10
        d.line([(g, 0), (g - h // 2, h)], fill=(255, 255, 255, 70), width=2)
        return img
    art.animated = True
    return art


def claw(closed):
    def art(t):
        img = Image.new("RGBA", (20, 16))
        d = ImageDraw.Draw(img)
        line = (92, 100, 132, 255)
        lit = (232, 238, 255, 255)
        d.rectangle([7, 0, 12, 4], fill=(255, 216, 72, 255), outline=(150, 100, 16, 255))
        spread = 4 if closed else 9
        tip = 2 if closed else 8
        for s in (-1, 1):
            pts = [(10 + s * 2, 4), (10 + s * spread, 9), (10 + s * tip, 14)]
            d.line(pts, fill=line, width=3)
            d.line(pts, fill=lit, width=1)
        d.line([(10, 4), (10, 9)], fill=line, width=2)
        return img
    return art


def rod(t):
    img = Image.new("RGBA", (3, 16))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 2, 15], fill=(108, 116, 152, 255))
    for y in range(0, 16, 3):
        d.line([(0, y), (2, y + 1)], fill=(238, 242, 255, 255))
    return img


# ---------------- thu bong ----------------
def plush_face(mouth="#7c3454", nose=None):
    def art(t):
        img = Image.new("RGBA", (10, 9))
        d = ImageDraw.Draw(img)
        for x in (1, 7):
            d.rectangle([x, 1, x + 1, 3], fill=(52, 20, 48, 255))
            d.point((x, 1), fill=(255, 255, 255, 255))
        if nose:
            d.ellipse([2, 4, 7, 8], fill=nose)
            d.rectangle([4, 4, 5, 5], fill=(92, 40, 40, 255))
        else:
            d.line([(3, 6), (4, 7), (5, 7), (6, 6)], fill=mouth)
        d.point((0, 5), fill=(255, 130, 150, 255))
        d.point((9, 5), fill=(255, 130, 150, 255))
        return img
    return art


def fuzz(base, light, dark):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        rnd = random.Random(W * 7 + H)
        for _ in range(W * H // 8):
            d.point((rnd.randrange(W), rnd.randrange(H)), fill=light if rnd.random() < 0.5 else dark)
    return fn


def coin(phase):
    def art(t):
        img = Image.new("RGBA", (12, 12))
        d = ImageDraw.Draw(img)
        k = 0.3 + 0.7 * abs(math.cos(math.pi * (t * 3 + phase)))
        d.ellipse([6 - 5 * k, 1, 6 + 5 * k, 11], fill=(255, 216, 72, 255), outline=(170, 112, 16, 255))
        d.line([(6, 3), (6, 9)], fill=(255, 250, 180, 255), width=max(1, int(2 * k)))
        return img
    art.animated = True
    return art


def confetti(seed):
    def art(t):
        img = Image.new("RGBA", (40, 40))
        d = ImageDraw.Draw(img)
        rnd = random.Random(seed)
        cols = ((255, 108, 172, 255), (64, 216, 232, 255), (255, 216, 72, 255), (150, 230, 90, 255), (180, 130, 255, 255))
        for i in range(22):
            x0, y0 = rnd.randrange(40), rnd.random()
            u = (y0 + t * 2) % 1
            x = x0 + 3 * S(TAU * (u * 2 + i * 0.17))
            y = u * 39
            if (i + int(t * 12)) % 2:
                d.rectangle([x, y, x + 2, y + 1], fill=cols[i % 5])
            else:
                d.rectangle([x, y, x + 1, y + 2], fill=cols[i % 5])
        return img
    art.animated = True
    return art


def mini_bear(t):
    img = Image.new("RGBA", (16, 16))
    d = ImageDraw.Draw(img)
    line, fur = (120, 68, 32, 255), (214, 140, 76, 255)
    for x in (2, 10):
        d.ellipse([x, 0, x + 4, 4], fill=fur, outline=line)
    d.ellipse([2, 2, 13, 12], fill=fur, outline=line)
    d.ellipse([3, 10, 12, 15], fill=fur, outline=line)
    d.ellipse([5, 7, 10, 11], fill=(255, 232, 200, 255))
    for x in (5, 9):
        d.rectangle([x, 5, x + 1, 6], fill=(52, 20, 48, 255))
    d.rectangle([7, 8, 8, 8], fill=(52, 20, 48, 255))
    return img


def heart(t):
    img = Image.new("RGBA", (16, 14))
    for x, y, rows in ((0, 4, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 255, 255, 255) if ch == "o" else (255, 72, 128, 255))
    return img


heart.animated = True


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (80, 24, 90, 255)), (0, (255, 232, 248, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def dim(t):
    img = Image.new("RGBA", (44, 14), (30, 10, 50, 170))
    return img


def top_star(t):
    img = Image.new("RGBA", (24, 24))
    d = ImageDraw.Draw(img)
    pts = [(12 + (11.5 if i % 2 == 0 else 5) * math.cos(TAU * i / 10 - math.pi / 2),
            12.5 + (11.5 if i % 2 == 0 else 5) * S(TAU * i / 10 - math.pi / 2)) for i in range(10)]
    d.polygon(pts, fill=(255, 216, 72, 255), outline=(180, 110, 16, 255))
    d.polygon([(12, 5), (14, 10), (12, 12), (9, 10)], fill=(255, 250, 190, 255))
    d.rectangle([9, 13, 10, 15], fill=(110, 40, 20, 255))
    d.rectangle([14, 13, 15, 15], fill=(110, 40, 20, 255))
    return sweep(img, (t * 2) % 1, 3, 100)


top_star.animated = True


def block(bone, c, sz, color, north=None, south=None, side=None, up=None, down=None, mat="soft", glow=False):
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
    p.box(bone, c, sz, color, art=art or None, mat=mat, glow=glow)


def around(bone, c, sz, color, fn, mat="soft", glow=False):
    block(bone, c, sz, color, north=fn, south=fn, side=fn, up=fn, down=fn, mat=mat, glow=glow)


# ---------------- chan ----------------
p.groups["body"]["origin"] = [0, 2, 0]
for s, n in ((1, "l"), (-1, "r")):
    lg = p.bone(f"leg_{n}", (s * 2.8, 2.2, 0), "root")
    around(lg, (s * 2.8, 0.9, -0.5), (3, 1.6, 4), "#8c5cd0", solid("#8c5cd0", "#b48cf0", "#5c3494"))
    around(lg, (s * 2.8, 2.0, 0), (1.8, 0.9, 1.8), METAL, solid(METAL, METAL_L, METAL_D), "metal")

# ---------------- tu duoi ----------------
block("body", (0, 5.6, 0), (10.4, 6.6, 8.4), PINK, north=belly, south=back_art, side=side_art, up=floor, down=side_art)
around("body", (0, 2.55, 0), (11, 0.7, 9), CYAN, trim)
block("body", (0, 9.1, 0), (11, 0.7, 9), CYAN, north=trim, south=trim, side=trim, up=floor, down=trim)
p.plane("body", (0, 3.6, -4.27), (4.6, 2.1), door)
p.plane("body", (-2.8, 9.5, -1.6), (3.2, 3.2), hole, facing="y")
# mat o bung
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.2, 6.8, -4.22), "body")
    p.plane(f"eye_{n}", (s * 2.2, 6.75, -4.26), (2.2, 2.45), eye("#c82c7c", "#ff9cd0", INK), glow=True)
    p.bone(f"lid_{n}", (s * 2.2, 6.8, -4.28), "body")
    p.plane(f"lid_{n}", (s * 2.2, 6.75, -4.31), (2.25, 2.5), lid(INK), glow=True)
p.bone("mieng", (0, 5.55, -4.22), "body")
p.plane("mieng", (0, 5.55, -4.27), (2.8, 1.6), smile)
p.bone("float_mieng", (0, 5.45, -4.24), "body")
p.plane("float_mieng", (0, 5.35, -4.3), (2.8, 2), laugh)

# ban dieu khien
block("body", (0, 9.5, -4.9), (10.4, 0.8, 1.8), YELLOW, north=shelf, side=shelf, up=shelf, down=shelf)
j = p.bone("can", (-2.8, 9.9, -5.0), "body")
around(j, (-2.8, 10.6, -5.0), (0.45, 1.4, 0.45), METAL, solid(METAL, METAL_L, METAL_D), "metal")
around(j, (-2.8, 11.6, -5.0), (1.2, 1.2, 1.2), "#ff3c50", solid("#ff3c50", "#ff9ca8", "#b41830"), "gloss")
for x, c, li, dk in ((0.9, "#40d8e8", CYAN_L, CYAN_D), (2.4, "#8ce05c", "#c8ff9c", "#4ca030"), (3.9, "#ff6cac", PINK_L, PINK_D)):
    around("body", (x, 10.15, -5.0), (1.0, 0.55, 1.0), c, solid(c, li, dk), "gloss")
# tay gang
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 5.2, 6.4, 0), "body")
    around(a, (s * 6.0, 6.2, -0.2), (1.8, 0.9, 0.9), METAL, solid(METAL, METAL_L, METAL_D), "metal")
    around(a, (s * 7.4, 6.1, -0.4), (1.9, 2.0, 1.8), CREAM, solid(CREAM, "#ffffff", CREAM_D))
    around(a, (s * 6.9, 7.3, -0.6), (0.8, 0.9, 0.8), CREAM, solid(CREAM, "#ffffff", CREAM_D))

# ---------------- long kinh ----------------
for sx in (1, -1):
    for sz_ in (1, -1):
        around("body", (sx * 4.85, 14.6, sz_ * 3.85), (0.8, 10.4, 0.8), CYAN, post)
block("body", (0, 14.6, 3.9), (9, 10.4, 0.5), "#4c2c84", north=backwall, south=back_art)
p.plane("body", (0, 14.6, -4.0), (8.9, 10.3), glass(36, 41, 0.0))
p.plane("body", (-4.9, 14.6, 0), (6.9, 10.3), glass(28, 41, 0.33), facing="x")
p.plane("body", (4.9, 14.6, 0), (6.9, 10.3), glass(28, 41, 0.66), facing="x")


# thu bong nam tren san
def plush(bone, c, w, base, light, dark, face, extra=None):
    x, y, z = c
    around(bone, (x, y, z), (w, w * 0.82, w * 0.8), base, fuzz(base, light, dark))
    p.plane(bone, (x, y, z - w * 0.4 - 0.04), (w * 0.86, w * 0.75), face)
    if extra == "ears":
        for s in (1, -1):
            around(bone, (x + s * w * 0.34, y + w * 0.5, z), (w * 0.3, w * 0.3, w * 0.3), base, fuzz(base, light, dark))
    if extra == "long":
        for s in (1, -1):
            around(bone, (x + s * w * 0.22, y + w * 0.75, z), (w * 0.24, w * 0.75, w * 0.22), base, fuzz(base, light, dark))


plush("body", (-2.6, 10.55, 1.7), 2.6, "#fff0f4", "#ffffff", "#ecc8d4", plush_face(), "long")
plush("body", (2.9, 10.45, 1.9), 2.4, "#ffd848", "#fff4a8", "#d8a018", plush_face(nose=(255, 140, 40, 255)))
plush("body", (0.2, 10.5, 2.2), 2.4, "#8ce05c", "#c8ff9c", "#4ca030", plush_face(), "ears")
plush("body", (-2.1, 10.3, 0.4), 2.0, "#b48cf0", "#dcc4ff", "#7c54c0", plush_face())
plush("body", (3.2, 10.3, -1.6), 2.0, "#64d4f0", "#c0f4ff", "#2c98c0", plush_face())
# gau bi gap
GX, GY, GZ = 0.6, 10.7, -0.8
p.bone("float_gau", (GX, GY, GZ), "body")
plush("float_gau", (GX, GY, GZ), 2.7, "#d88c4c", "#f4b478", "#a86028", plush_face(nose=(255, 232, 200, 255)), "ears")
# can gap: ray, xe, day, kep
around("body", (0, 19.3, 0), (8.8, 0.35, 0.5), METAL, solid(METAL, METAL_L, METAL_D), "metal")
HY = 18.7
p.bone("xe", (0, HY, -0.5), "body")
around("xe", (0, HY, -0.5), (1.8, 0.9, 1.8), YELLOW, solid(YELLOW, YELLOW_L, YELLOW_D))
p.bone("day", (0, HY - 0.4, -0.6), "xe")
p.plane("day", (0, HY - 1.6, -0.6), (0.5, 2.4), rod)
p.bone("kep", (0, HY - 3.4, -0.7), "xe")
for name, closed in (("float_mo", False), ("float_dong", True)):
    b = p.bone(name, (0, HY - 3.4, -0.7), "kep")
    p.plane(b, (0, HY - 3.8, -0.75), (3.8, 3.0), claw(closed))
    p.plane(b, (0, HY - 3.8, -0.75), (3.8, 3.0), claw(closed), facing="x")

# ---------------- bien hieu, noc ----------------
around("body", (0, 20.1, 0), (11, 0.8, 9), CYAN, trim)
block("body", (0, 22.0, 0), (10.4, 3.2, 8.4), PINK, north=marquee, south=marquee, side=side_art, up=roof, down=roof, glow=True)
around("body", (0, 23.9, 0), (11, 0.7, 9), CYAN, trim)
around("body", (0, 24.6, 0), (7, 0.8, 5.6), PINK, solid(PINK, PINK_L, PINK_D))
for sx in (1, -1):
    for sz_ in (1, -1):
        p.box("body", (sx * 4.8, 24.7, sz_ * 3.8), (1.1, 1.1, 1.1), YELLOW_L, rot=(0, 45, 0), mat="crystal", glow=True)
p.bone("toi", (0, 22, -4.3), "body")
p.plane("toi", (0, 22, -4.33), (10.3, 3.1), dim)
st = p.bone("spin_sao", (0, 27.2, 0), "body")
around(st, (0, 25.6, 0), (0.45, 1.4, 0.45), METAL, solid(METAL, METAL_L, METAL_D), "metal")
p.plane(st, (0, 28.0, 0), (4.6, 4.6), top_star, glow=True)

# ---------------- xu, giay mau, hieu ung ----------------
for i, (x, y, z) in enumerate(((-9.5, 14, -3), (9.5, 18, -2), (-8.5, 23, 2), (9, 8, -4), (-9, 7, -5), (8.5, 26, 1))):
    f = p.bone(f"float_xu{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (2.4, 2.4), coin(i / 6), glow=True)
for i, (x, z) in enumerate(((-8, -5), (8, -4))):
    f = p.bone(f"float_giay{i}", (x, 22, z), "root")
    p.plane(f, (x, 22, z), (10, 10), confetti(i + 3), glow=True)
p.bone("float_thuong", (0, 3.6, -5.5), "body")
p.plane("float_thuong", (0, 3.6, -5.6), (3.4, 3.4), mini_bear, glow=True)
for i, (x, y, z) in enumerate(((-10.5, 25, 1), (10.5, 23, -3), (10, 3, -6))):
    f = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (2.2, 2.2), twinkle(YELLOW_L if i % 2 else CYAN_L), glow=True)
p.bone("float_tim", (-9.5, 19, -5), "root")
p.plane("float_tim", (-9.5, 19, -5), (4.8, 4.2), heart, glow=True)
p.bone("float_zz", (-9, 14, -5), "root")
p.plane("float_zz", (-9, 14, -5), (5, 5), zzz, glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def lerp(k, pts):
    """Noi suy cac moc (k, x, y, z) theo toa do the gioi; tra ve keyframe (x dao dau)."""
    if k <= pts[0][0]:
        v = pts[0][1:]
    elif k >= pts[-1][0]:
        v = pts[-1][1:]
    else:
        for a, b in zip(pts, pts[1:]):
            if a[0] <= k <= b[0]:
                u = (k - a[0]) / max(1e-6, b[0] - a[0])
                v = tuple(a[i] + (b[i] - a[i]) * u for i in (1, 2, 3))
                break
    return (-v[0], v[1], v[2])


# can gap: di toi gau -> ha -> kep -> nhac -> ra lo (goc trai truoc) -> tha
DROP = 2.7
CAR = ((0.0, 0, 0, 0), (0.1, 0.6, 0, -0.3), (0.5, 0.6, 0, -0.3), (0.64, -2.8, 0, -1.0), (0.84, -2.8, 0, -1.0), (0.96, 0, 0, 0))
CLAW = ((0.14, 0, 0, 0), (0.28, 0, -DROP, 0), (0.36, 0, -DROP, 0), (0.48, 0, 0, 0))
ROD = ((0.14, 1.0), (0.28, 2.1), (0.36, 2.1), (0.48, 1.0))


def rod_scale(k):
    v = ROD[0][1]
    for (a, x), (b, y) in zip(ROD, ROD[1:]):
        if a <= k <= b:
            v = x + (y - x) * (k - a) / (b - a)
    if k > ROD[-1][0]:
        v = ROD[-1][1]
    return (1, v, 1)


BEAR = ((0.34, 0, 0, 0), (0.36, 0, 0.3, 0), (0.48, 0, 2.7, -0.2), (0.5, 0, 2.7, -0.2), (0.64, -3.4, 2.7, -0.8), (0.73, -3.4, 2.7, -0.8),
        (0.84, -3.4, -0.6, -0.8))

for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in ("root", "body", "arm_l", "arm_r", "leg_l", "leg_r", "can", "xe", "kep", "day", "mieng"):
        p.animate(anim, b, "rotation", still)
    for b in ("body", "arm_l", "arm_r", "leg_l", "leg_r", "can", "xe", "kep", "day", "mieng", "float_mieng", "float_mo", "float_dong", "float_gau", "float_thuong"):
        p.animate(anim, b, "position", still)
    p.animate(anim, "body", "position", lambda k: (0, 0.25 * abs(S(TAU * 2 * k)), 0))
    p.animate(anim, "body", "scale", lambda k: (1, 1 + 0.008 * S(TAU * 2 * k), 1))
    p.animate(anim, "mieng", "scale", lambda k: SHOW)
    p.animate(anim, "float_mo", "scale", lambda k: SHOW)
    p.animate(anim, "float_dong", "scale", lambda k: HIDE)
    p.animate(anim, "float_gau", "scale", lambda k: SHOW)
    for name in ("float_mieng", "float_tim", "float_zz", "float_thuong", "float_giay0", "float_giay1", "toi"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "spin_sao", "rotation", lambda k, t=2 if anim in ("fly", "happy") else 1: (0, 360 * t * k, 0))
    for i in range(6):
        p.animate(anim, f"float_xu{i}", "position", lambda k, i=i: (0, 1.5 * S(TAU * (2 * k + i / 6)), 0))
        p.animate(anim, f"float_xu{i}", "scale", lambda k: (0.8, 0.8, 0.8))

# cho: mot luot gap tron ven
p.animate("idle", "xe", "position", lambda k: lerp(k, CAR))
p.animate("idle", "kep", "position", lambda k: lerp(k, CLAW))
p.animate("idle", "day", "scale", rod_scale)
p.animate("idle", "float_mo", "scale", lambda k: HIDE if 0.34 < k < 0.73 else SHOW)
p.animate("idle", "float_dong", "scale", lambda k: SHOW if 0.34 < k < 0.73 else HIDE)
p.animate("idle", "float_gau", "position", lambda k: (0, 0, 0) if k > 0.9 else lerp(k, BEAR))
p.animate("idle", "float_gau", "scale", lambda k: HIDE if 0.85 < k < 0.9 else ((min(1.0, (k - 0.9) * 14 + 0.2),) * 3 if 0.9 <= k < 0.96 else SHOW))
p.animate("idle", "float_thuong", "scale", pop(0.84, 0.99))
p.animate("idle", "can", "rotation", lambda k: (0, 0, 22.5 if k < 0.1 else (-22.5 if 0.5 < k < 0.64 else 0)))
p.animate("idle", "float_mieng", "scale", lambda k: SHOW if 0.84 < k < 0.99 else HIDE)
p.animate("idle", "mieng", "scale", lambda k: HIDE if 0.84 < k < 0.99 else SHOW)
# di: lach bach hai chan, thu rung lac, can gap dong dua
step = lambda k: S(TAU * 2 * k)
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"leg_{n}", "position", lambda k, s=s: (0, 1.3 * max(0, s * step(k)), 0))
    p.animate("fly", f"leg_{n}", "rotation", lambda k, s=s: (-22.5 if s * step(k) > 0.5 else 0, 0, 0))
    p.animate("fly", f"arm_{n}", "rotation", lambda k, s=s: (22.5 * s * round(step(k)), 0, 0))
p.animate("fly", "body", "position", lambda k: (0, 0.9 * abs(step(k)), 0))
p.animate("fly", "body", "rotation", lambda k: (0, 22.5 * round(step(k)), 0))
p.animate("fly", "kep", "rotation", lambda k: (0, 0, -22.5 * round(S(TAU * 2 * k - 1))))
# vui: trung lon: nhay, can gap xoay, xu va giay mau
jump = lambda k: abs(S(TAU * 3 * k)) if 0.08 < k < 0.92 else 0
p.animate("happy", "body", "position", lambda k: (0, 2.4 * jump(k), 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"leg_{n}", "position", lambda k: (0, 1.6 * jump(k), 0))
    p.animate("happy", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, s * (45 if int(k * 12) % 2 else 67.5)))
p.animate("happy", "kep", "rotation", lambda k: (0, 720 * k, 0))
p.animate("happy", "can", "rotation", lambda k: (0, 0, 22.5 * round(S(TAU * 6 * k))))
p.animate("happy", "float_mieng", "scale", lambda k: SHOW)
p.animate("happy", "mieng", "scale", lambda k: HIDE)
p.animate("happy", "float_giay0", "scale", pop(0.1, 0.98))
p.animate("happy", "float_giay1", "scale", pop(0.2, 0.98))
p.animate("happy", "float_thuong", "scale", pop(0.3, 0.95))
p.animate("happy", "float_thuong", "position", lambda k: (0, 1.5 * abs(S(TAU * 4 * k)), -1.5))
p.animate("happy", "float_tim", "scale", pop(0.3, 0.95))
for i in range(6):
    p.animate("happy", f"float_xu{i}", "scale", lambda k: (1.3, 1.3, 1.3))
    p.animate("happy", f"float_xu{i}", "position", lambda k, i=i: (0, 3 - 9 * ((k * 2 + i / 6) % 1), 0))
# chao: vay gang tay, nghieng minh
hi = lambda k: 0.1 < k < 0.9
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, (22.5, 67.5)[int(k * 12) % 2]) if hi(k) else (0, 0, 0))
p.animate("greet", "arm_l", "position", lambda k: (-0.6, 1.2, -3.6) if hi(k) else (0, 0, 0))
p.animate("greet", "body", "rotation", lambda k: (0, 22.5 if 0.3 < k < 0.7 else 0, 0))
p.animate("greet", "body", "position", lambda k: (0, 0.9 * abs(S(TAU * 3 * k)), 0))
p.animate("greet", "float_mieng", "scale", lambda k: SHOW if hi(k) else HIDE)
p.animate("greet", "mieng", "scale", lambda k: HIDE if hi(k) else SHOW)
p.animate("greet", "float_tim", "scale", pop(0.15, 0.9))
# ngu: tat bien, ngoi xuong, nham mat
p.animate("sleep", "body", "position", lambda k: (0, -1.2 + 0.15 * S(TAU * k), 0))
p.animate("sleep", "toi", "scale", lambda k: SHOW)
for n, s in (("l", 1), ("r", -1)):
    p.animate("sleep", f"arm_{n}", "rotation", lambda k, s=s: (0, 0, -s * 45))
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "spin_sao", "rotation", still)
for i in range(6):
    p.animate("sleep", f"float_xu{i}", "scale", lambda k: HIDE)
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "pop", "comet"
p.save()

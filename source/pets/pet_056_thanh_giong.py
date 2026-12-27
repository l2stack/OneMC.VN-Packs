"""Thanh Giong (than thoai): trang si mu sat giap do cuoi ngua sat phun lua, tay cam tre dang nga. Bom va duoi lua,
vo lua, ao choang bay, vong lua duoi chan, la tre xoay quanh. Phi nuoc dai, chom vo, bay ve troi khi bien mat."""
import math, random
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, mandala, flame, sweep

p = Pet(56, "thanh_giong", "Thanh Giong", "[than thoai] nhan vat",
        "Trang si mu sat giap do cuoi ngua sat phun lua, cam tre dang nga, bom duoi vo lua, ao choang bay, chom vo vung tre")

IRON, IRON_D, IRON_L = "#6e789e", "#353b5a", "#b8c4e4"
EMBER, EMBER_L = "#ff7020", "#ffd050"
GOLD, GOLD_D, GOLD_L = "#ffc440", "#a86c10", "#fff0a0"
RED, RED_D, RED_L = "#d02830", "#801024", "#ff6050"
SKIN, SKIN_D = "#ffd8b4", "#e8ac84"
HAIR, HAIR_L = "#241820", "#54384c"
BAM, BAM_D, BAM_L = "#e8c84c", "#a8822c", "#fff09c"
INK = "#1c0c14"


# ---------------- ve ----------------
def iron(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=IRON)
    d.line([(0, 0), (W, 0)], fill=IRON_L)
    d.line([(0, 0), (0, H)], fill=IRON_L)
    d.line([(0, H - 1), (W, H - 1)], fill=IRON_D)
    d.line([(W - 1, 0), (W - 1, H)], fill=IRON_D)
    glow = EMBER_L if S(TAU * t * 2) > 0.3 else EMBER
    if H >= 10:                                                                            # khe tam giap ruc lua
        y = H // 2
        d.line([(1, y + 1), (W // 3, y - 1), (W * 2 // 3, y + 2), (W - 2, y)], fill=IRON_D, width=3)
        d.line([(1, y + 1), (W // 3, y - 1), (W * 2 // 3, y + 2), (W - 2, y)], fill=glow, width=1)
    for x in range(2, W - 2, 5):
        for y in (2, H - 3):
            d.point((x, y), fill=GOLD_L)
            d.point((x, y + 1), fill=IRON_D)


iron.animated = True


def plate(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=IRON)
    d.rectangle([0, 0, W - 1, H - 1], outline=IRON_D)
    d.line([(1, 1), (W - 2, 1)], fill=IRON_L)
    d.point((2, H // 2), fill=GOLD_L)
    d.point((W - 3, H // 2), fill=GOLD_L)


def horse_front(d, t, W, H):
    plate(d, t, W, H)
    cx = W // 2
    d.polygon([(cx - 2, 0), (cx + 2, 0), (cx + 1, H - 4), (cx, H - 2), (cx - 1, H - 4)], fill=GOLD, outline=GOLD_D)
    d.ellipse([cx - 1, 2, cx + 1, 4], fill=RED_L)


def muzzle(d, t, W, H):
    plate(d, t, W, H)
    glow = "#ffd050" if S(TAU * t * 3) > 0 else "#ff6818"
    for s in (1, -1):
        cx = W // 2 + s * 3
        d.ellipse([cx - 2, 2, cx + 1, 5], fill=glow, outline=IRON_D)
    d.line([(2, H - 3), (W - 3, H - 3)], fill=IRON_D)
    for x in range(3, W - 3, 2):
        d.point((x, H - 2), fill=GOLD_L)


muzzle.animated = True


def gold(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
    for x in range(2, W - 1, 4):
        d.point((x, H // 2), fill=RED)


def saddle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD)
    if min(W, H) < 8:
        return
    d.rectangle([2, 2, W - 3, H - 3], outline=RED_D)
    cx, cy = W // 2, H // 2
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=GOLD, outline=GOLD_D)
    d.point((cx, cy), fill=RED)


def armor(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED)
    for j, y in enumerate(range(0, H, 3)):                                                 # vay giap
        for x in range(-2 + (j % 2) * 2, W, 4):
            d.arc([x, y - 2, x + 4, y + 2], 0, 180, fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=RED_L)


def chest(d, t, W, H):
    armor(d, t, W, H)
    cx, cy = W // 2, H // 2 - 1
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD, outline=GOLD_D)
    for i in range(10):                                                                    # ngoi sao mat troi
        a = TAU * i / 10
        d.line([(cx, cy), (cx + 5 * math.cos(a), cy + 5 * S(a))], fill=GOLD_L)
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=RED_L if S(TAU * t * 2) > 0 else RED, outline=GOLD_D)
    d.line([(2, 0), (cx - 4, cy - 4)], fill=GOLD, width=2)
    d.line([(W - 3, 0), (cx + 4, cy - 4)], fill=GOLD, width=2)


chest.animated = True


def cloth(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=RED_D)
    d.line([(1, 0), (1, H)], fill=RED)
    d.line([(0, H - 2), (W, H - 2)], fill=GOLD)


def skin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.line([(0, H - 1), (W, H - 1)], fill=SKIN_D)


def hair(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=HAIR)
    rnd = random.Random(W * 3 + H)
    for _ in range(W // 2):
        x = rnd.randrange(W)
        d.line([(x, 1), (x + rnd.randint(-1, 1), H - 2)], fill=HAIR_L)


def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    cx = W // 2
    d.polygon([(0, 0), (W, 0), (W, 7), (W - 3, 4), (W - 7, 6), (cx + 4, 3), (cx, 7), (cx - 3, 3), (7, 6), (3, 4), (0, 7)], fill=HAIR)
    for s in (1, -1):
        d.line([(cx + s * 3, 9), (cx + s * 6, 7), (cx + s * 10, 7)], fill=HAIR, width=2)     # may ngai
        d.ellipse([cx + s * 9 - 2, H - 7, cx + s * 9 + 2, H - 5], fill="#ff9c84")
        d.line([(0 if s < 0 else W - 1, 6), (0 if s < 0 else W - 1, H - 8)], fill=HAIR, width=3)
    d.point((cx, H - 8), fill=SKIN_D)


def helm(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=IRON)
    d.line([(0, 1), (W, 1)], fill=IRON_L)
    d.rectangle([0, H - 3, W, H - 1], fill=GOLD)
    for x in range(1, W, 4):
        d.point((x, H - 2), fill=RED)
    for x in range(W // 5, W, max(5, W // 5)):
        d.line([(x, 2), (x, H - 4)], fill=IRON_D)
        d.line([(x + 1, 2), (x + 1, H - 4)], fill=IRON_L)


def helm_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=IRON)
    d.rectangle([1, 1, W - 2, H - 2], outline=IRON_L)
    d.line([(W // 2, 0), (W // 2, H)], fill=GOLD, width=2)
    d.line([(0, H // 2), (W, H // 2)], fill=GOLD, width=2)


def emblem(t):
    img = Image.new("RGBA", (18, 14))
    d = ImageDraw.Draw(img)
    d.polygon([(9, 0), (12, 4), (17, 3), (15, 9), (9, 13), (3, 9), (1, 3), (6, 4)], fill=(255, 196, 64, 255), outline=(150, 90, 10, 255))
    d.ellipse([6, 4, 12, 10], fill=(208, 40, 48, 255), outline=(255, 240, 160, 255))
    d.point((8, 6), fill=(255, 200, 190, 255))
    return sweep(img, t % 1, 3, 100)


emblem.animated = True


def bamboo(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAM)
    d.line([(0, 0), (0, H)], fill=BAM_L)
    d.line([(W - 1, 0), (W - 1, H)], fill=BAM_D)
    d.line([(W // 2, 2), (W // 2, H - 3)], fill="#f8e070")


def node(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BAM_D)
    d.line([(0, 0), (W, 0)], fill=BAM_L)


def leaves(flip, phase):
    def art(t):
        img = Image.new("RGBA", (28, 22))
        d = ImageDraw.Draw(img)
        sway = 1.5 * S(TAU * (t * 2 + phase))
        for ex, ey in ((27, 3), (24, 14), (17, 20), (19, 0)):
            ey2 = ey + sway * (ex / 27)
            mx, my = (1 + ex) / 2, (11 + ey2) / 2
            dx, dy = ex - 1, ey2 - 11
            n = math.hypot(dx, dy) or 1
            px_, py_ = -dy / n * 2.6, dx / n * 2.6
            d.polygon([(1, 11), (mx + px_, my + py_), (ex, ey2), (mx - px_, my - py_)], fill=(110, 196, 70, 255), outline=(40, 110, 40, 255))
            d.line([(1, 11), (ex - 2, ey2)], fill=(200, 240, 120, 255))
        return img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
    art.animated = True
    return art


def leaf_one(phase):
    def art(t):
        img = Image.new("RGBA", (16, 12))
        d = ImageDraw.Draw(img)
        k = S(TAU * (t * 2 + phase))
        d.polygon([(0, 8), (6, 2 + k), (15, 3 - k), (9, 9 - k)], fill=(232, 200, 76, 255), outline=(150, 100, 20, 255))
        d.line([(1, 8), (14, 3 - k)], fill=(255, 244, 160, 255))
        return img
    art.animated = True
    return art


def cape(t):
    img = Image.new("RGBA", (36, 34))
    d = ImageDraw.Draw(img)
    wave = lambda y: 2.2 * S(TAU * (t * 2 + y / 26)) * (y / 33)
    left = [(8 - y * 0.2 + wave(y), y) for y in range(0, 31, 3)]
    right = [(27 + y * 0.2 + wave(y + 6), y) for y in range(30, -1, -3)]
    hem = [(x + wave(30), 33 - (3 if i % 2 else 0)) for i, x in enumerate(range(3, 34, 4))]
    d.polygon(left + hem + right, fill=(208, 40, 48, 255), outline=(128, 16, 36, 255))
    for x0 in (12, 18, 24):
        d.line([(x0 + (x0 - 18) * 0.02 * y + wave(y + x0), y) for y in range(2, 30, 3)], fill=(150, 20, 40, 255))
        d.line([(x0 + 2 + (x0 - 18) * 0.02 * y + wave(y + x0), y) for y in range(3, 29, 3)], fill=(255, 96, 80, 255))
    d.line([(x + wave(28), 28 - (3 if i % 2 else 0)) for i, x in enumerate(range(3, 34, 4))], fill=(255, 196, 64, 255))
    d.rectangle([8, 0, 27, 2], fill=(255, 196, 64, 255))
    return img


cape.animated = True


def breath(t):
    """Lua phun: goc o mep phai, lan ve mep trai."""
    img = Image.new("RGBA", (30, 18))
    d = ImageDraw.Draw(img)
    for col, grow, ln in (((232, 56, 16, 255), 1.0, 29), ((255, 140, 32, 255), 0.68, 23), ((255, 232, 120, 255), 0.36, 15)):
        top, bot = [], []
        for i in range(0, ln + 1, 2):
            u = i / ln
            half = 1.2 + 7.4 * grow * S(math.pi * min(1.0, u * 0.82 + 0.02))
            j = 1.6 * S(TAU * (t * 5 + u * 1.7)) * u
            top.append((29 - i, 9 - half + j))
            bot.append((29 - i, 9 + half + j))
        d.polygon(top + bot[::-1], fill=col)
    for i in range(7):
        u = (t * 3 + i / 7) % 1
        d.rectangle([28 - u * 28, 9 + ((i * 5) % 13 - 6) * u, 29 - u * 28, 10 + ((i * 5) % 13 - 6) * u], fill=(255, 220, 90, 255))
    return img.transpose(Image.FLIP_LEFT_RIGHT)


breath.animated = True


def shock(t):
    img = Image.new("RGBA", (64, 64))
    d = ImageDraw.Draw(img)
    for i in range(3):
        u = (t * 3 + i / 3) % 1
        r = 8 + 23 * u
        d.ellipse([32 - r, 32 - r, 32 + r, 32 + r], outline=(255, int(230 - 150 * u), 40, int(255 - 180 * u)), width=2)
    return img


shock.animated = True


def smile(t):
    img = Image.new("RGBA", (10, 6))
    d = ImageDraw.Draw(img)
    d.line([(1, 2), (3, 3), (6, 3), (8, 1)], fill=(130, 46, 36, 255))
    return img


def shout(t):
    img = Image.new("RGBA", (10, 8))
    d = ImageDraw.Draw(img)
    d.pieslice([0, -5, 9, 7], 0, 180, fill=(120, 30, 34, 255), outline=(80, 16, 20, 255))
    d.rectangle([2, 1, 7, 2], fill=(255, 250, 244, 255))
    d.rectangle([3, 5, 6, 5], fill=(255, 120, 120, 255))
    return img


def zzz(t):
    img = Image.new("RGBA", (18, 18))
    d = ImageDraw.Draw(img)
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (100, 28, 20, 255)), (0, (255, 236, 180, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)
    return img


zzz.animated = True


def block(bone, c, sz, color, fn, north=None, south=None, up=None, side=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), north or fn), "south": draw(*px(w, h), south or fn), "east": draw(*px(dp, h), side or fn),
           "west": draw(*px(dp, h), side or fn), "up": draw(*px(w, dp), up or fn), "down": draw(*px(w, dp), fn)}
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow)


def fire(seed, w, h):
    return flame("#e83810", "#ff8c20", "#ffe878", w, h, seed)


# ---------------- mat dat: vong lua, may lua ----------------
p.bone("circle", (0, 0.3, 1), "root")
p.plane("circle", (0, 0.3, 1.5), (26, 26), mandala(64, "#ff9428", "#ffe070", 10, (255, 120, 30, 46)), facing="y", glow=True)


def puff(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#fff0c8")
    d.rectangle([0, H * 0.55, W, H], fill="#ffc060")
    d.line([(0, H - 1), (W, H - 1)], fill="#f07820")
    for x in range(2, W - 3, 7):
        d.arc([x, H * 0.25, x + 6, H * 0.75], 20, 160, fill="#ffb050")


for i, (x, z) in enumerate(((-7.8, -3.4), (7.8, -3.0), (-7.4, 8.0), (7.6, 7.6))):
    c = p.bone(f"float_may{i}", (x, 1.2, z), "root")
    for dx, dy, w, h, dp in ((0, 0, 3.0, 1.5, 2.4), (-1.8, -0.25, 1.7, 1.1, 1.8), (1.8, -0.3, 1.9, 1.0, 1.8), (0.2, 0.9, 1.7, 0.9, 1.4)):
        block(c, (x + dx, 1.2 + dy, z), (w, h, dp), "#fff0c8", puff, glow=True)

# ---------------- ngua sat ----------------
p.groups["body"]["origin"] = [0, 6, 6]
for c, sz in (((0, 9.0, 2.0), (6.4, 4.4, 10.0)), ((0, 9.0, 2.0), (5.0, 5.6, 9.6)), ((0, 9.2, -2.4), (6.8, 5.2, 3.4)), ((0, 9.1, 6.4), (7.0, 5.4, 3.6))):
    block("body", c, sz, IRON, iron, mat="metal")
block("body", (0, 9.4, -4.25), (4.2, 3.4, 0.6), GOLD, gold, mat="gold")
p.plane("body", (0, 9.6, -4.62), (4.0, 3.1), emblem, glow=True)
# yen cuong
block("body", (0, 11.8, 2.2), (7.2, 0.6, 5.4), RED, saddle, mat="cloth")
for s in (1, -1):
    block("body", (s * 3.65, 10.0, 2.2), (0.5, 3.4, 4.8), RED, saddle, mat="cloth")
    block("body", (s * 3.6, 9.0, 6.4), (0.4, 1.8, 2.6), GOLD, gold, mat="gold")

for name, x, z in (("leg_fl", 2.3, -2.4), ("leg_fr", -2.3, -2.4), ("leg_bl", 2.3, 6.4), ("leg_br", -2.3, 6.4)):
    b = p.bone(name, (x, 7.4, z), "body")
    block(b, (x, 5.6, z), (2.4, 3.6, 2.6), IRON, plate, mat="metal")
    block(b, (x, 3.8, z), (2.6, 0.7, 2.6), GOLD, gold, mat="gold")
    block(b, (x, 2.6, z), (1.7, 2.6, 1.8), IRON, plate, mat="metal")
    block(b, (x, 0.9, z - 0.2), (2.4, 1.3, 2.6), GOLD, gold, mat="gold")
    f = p.bone(f"float_vo_{name}", (x, 1.0, z), b)
    p.plane(f, (x, 1.7, z - 1.62), (3.4, 2.8), fire(len(name) + int(x) + int(z), 14, 12), glow=True)
    p.plane(f, (x + (1.32 if x > 0 else -1.32), 1.7, z), (3.4, 2.8), fire(int(z) + 9, 14, 12), facing="x", glow=True)

# co va dau ngua
co = p.bone("co", (0, 10.6, -2.8), "body")
block(co, (0, 11.4, -3.9), (3.8, 3.4, 3.2), IRON, iron, mat="metal")
block(co, (0, 13.2, -5.1), (3.4, 3.2, 3.0), IRON, iron, mat="metal")
block(co, (0, 14.4, -5.9), (3.2, 2.6, 2.6), IRON, plate, mat="metal")
dn = p.bone("dau_ngua", (0, 14, -5.4), co)
block(dn, (0, 14.9, -7.1), (4.8, 4.2, 3.6), IRON, plate, north=horse_front, mat="metal")
block(dn, (0, 13.0, -9.6), (3.2, 2.6, 2.4), IRON, plate, north=muzzle, mat="metal")
block(dn, (0, 17.15, -7.6), (1.5, 0.5, 2.8), GOLD, gold, mat="gold")
block(dn, (0, 14.45, -9.7), (1.0, 0.4, 2.3), GOLD, gold, mat="gold")
block(dn, (0, 12.7, -8.65), (4.2, 0.7, 0.5), GOLD, gold, mat="gold")


def fire_eye(flip):
    def art(t):
        img = Image.new("RGBA", (10, 8))
        d = ImageDraw.Draw(img)
        glow = (255, 244, 150, 255) if S(TAU * t * 2) > 0 else (255, 190, 50, 255)
        d.polygon([(0, 0), (9, 3), (8, 6), (3, 7), (0, 4)], fill=glow, outline=(192, 48, 8, 255))
        d.rectangle([4, 3, 5, 5], fill=(150, 20, 10, 255))
        d.point((3, 3), fill=(255, 255, 255, 255))
        return img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
    art.animated = True
    return art


for s in (1, -1):
    p.plane(dn, (s * 1.45, 15.7, -8.96), (1.8, 1.5), fire_eye(s < 0), glow=True)
for s in (1, -1):
    block(dn, (s * 1.7, 17.7, -6.2), (0.9, 1.9, 0.8), IRON, plate, mat="metal")
    block(dn, (s * 1.7, 18.9, -6.2), (0.45, 0.6, 0.45), GOLD, gold, mat="gold")
    block(dn, (s * 2.55, 14.8, -7.0), (0.4, 1.5, 2.0), GOLD, gold, mat="gold")
    p.plane(dn, (s * 2.8, 14.9, -7.1), (1.4, 1.0), twinkle("#fff2a0"), facing="x", glow=True)
# bom lua
bom = p.bone("float_bom", (0, 12.6, -3), co)
p.plane(bom, (0, 14.6, -2.9), (5.0, 6.4), fire(3, 20, 26), facing="x", glow=True)
p.plane(bom, (0, 13.0, -1.7), (4.4, 4.6), fire(5, 18, 18), facing="x", glow=True)
for s in (1, -1):
    p.plane(bom, (s * 2.7, 14.2, -3.6), (2.8, 5.0), fire(7 + s, 10, 16), glow=True)
# lua phun
ph = p.bone("float_phun", (0, 12.8, -10.9), dn)
p.plane(ph, (0, 12.7, -14.1), (7.0, 4.4), breath, facing="x", glow=True)
# duoi lua
tl = p.bone("tail", (0, 10.4, 8.4), "body")
block(tl, (0, 10.6, 8.6), (1.8, 1.8, 1.0), GOLD, gold, mat="gold")
p.plane(tl, (0, 13.4, 10.3), (6.0, 8.6), fire(11, 24, 34), facing="x", rot=(-45, 0, 0), pivot=(0, 10.6, 8.8), glow=True)
p.plane(tl, (0, 12.6, 10.3), (4.0, 6.4), fire(12, 16, 26), rot=(-45, 0, 0), pivot=(0, 10.6, 8.8), glow=True)

# ---------------- Thanh Giong ----------------
to = p.bone("torso", (0, 12.2, 2.2), "body")
block(to, (0, 14.6, 2.2), (4.8, 4.6, 3.2), RED, armor, north=chest, mat="metal")
block(to, (0, 12.4, 2.2), (5.2, 0.8, 3.6), GOLD, gold, mat="gold")
block(to, (0, 17.0, 2.2), (2.2, 0.8, 2.2), SKIN, skin)
for s in (1, -1):
    block(to, (s * 3.0, 16.4, 2.2), (2.0, 1.3, 2.8), IRON, plate, mat="metal")
    block(to, (s * 3.2, 15.6, 2.2), (1.9, 0.4, 2.9), GOLD, gold, mat="gold")
    # chan nguoi cuoi
    block(to, (s * 3.0, 12.3, 1.2), (2.2, 1.6, 3.6), RED, cloth, mat="cloth")
    block(to, (s * 4.45, 11.2, -0.1), (1.5, 3.0, 1.6), RED, cloth, mat="cloth")
    block(to, (s * 4.45, 9.1, -0.4), (1.8, 1.5, 2.6), IRON, plate, mat="metal")
    block(to, (s * 4.45, 10.0, -0.3), (1.9, 0.4, 2.0), GOLD, gold, mat="gold")
p.bone("cape", (0, 16.8, 4.0), to)
p.plane("cape", (0, 12.6, 4.15), (9.0, 8.5), cape)

p.bone("head", (0, 17.2, 2.2), to)
HY, HZ = 20.4, 1.8
block("head", (0, HY, HZ), (7.4, 5.8, 5.6), SKIN, hair, north=skin)
block("head", (0, HY, HZ + 0.1), (6.4, 6.6, 5.4), SKIN, hair, north=skin)
block("head", (0, HY, HZ - 0.15), (6.8, 6.2, 5.9), SKIN, hair, north=face)
FZ = HZ - 0.15 - 2.95
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.6, 20.1, FZ - 0.02), "head")
    p.plane(f"eye_{n}", (s * 1.6, 20.0, FZ - 0.06), (2.1, 2.3), eye("#b02818", "#ffa040", INK), glow=True)
    p.bone(f"lid_{n}", (s * 1.6, 20.1, FZ - 0.08), "head")
    p.plane(f"lid_{n}", (s * 1.6, 20.0, FZ - 0.11), (2.15, 2.35), lid(INK))
p.bone("mieng", (0, 18.2, FZ - 0.02), "head")
p.plane("mieng", (0, 18.2, FZ - 0.07), (2.0, 1.2), smile)
p.bone("float_mieng", (0, 18.1, FZ - 0.04), "head")
p.plane("float_mieng", (0, 18.05, FZ - 0.1), (2.1, 1.7), shout)
# toc sau
block("head", (0, 18.2, HZ + 2.9), (5.6, 3.0, 1.0), HAIR, hair)
block("head", (0, 21.4, HZ + 3.25), (7.2, 3.0, 0.6), RED, armor, mat="metal")
block("head", (0, 19.7, HZ + 3.3), (7.4, 0.5, 0.7), GOLD, gold, mat="gold")
p.plane("head", (0, 21.5, HZ + 3.6), (3.4, 2.7), emblem, glow=True)
block("head", (0, 19.0, HZ + 3.55), (2.0, 0.8, 0.5), RED, saddle, mat="cloth")
block("head", (0, 16.9, HZ + 3.3), (2.4, 2.4, 0.8), HAIR, hair)
for s in (1, -1):
    block("head", (s * 3.65, 19.8, HZ - 2.0), (0.6, 2.8, 1.6), SKIN, skin)
    block("head", (s * 4.0, 20.2, HZ - 1.5), (0.4, 1.1, 0.8), SKIN_D, skin)
    block("head", (s * 3.75, 20.9, HZ + 1.5), (0.6, 4.0, 2.8), RED, armor, mat="metal")
    block("head", (s * 3.8, 18.8, HZ + 1.5), (0.7, 0.5, 3.0), GOLD, gold, mat="gold")
# mu sat
block("head", (0, 23.6, HZ), (8.0, 1.9, 6.6), IRON, helm, up=helm_top, mat="metal")
block("head", (0, 25.0, HZ), (6.4, 1.2, 5.4), IRON, plate, up=helm_top, mat="metal")
block("head", (0, 26.0, HZ), (4.4, 1.0, 3.8), IRON, plate, up=helm_top, mat="metal")
block("head", (0, 26.9, HZ), (1.6, 1.0, 1.6), GOLD, gold, mat="gold")
for s in (1, -1):
    block("head", (s * 3.85, 21.6, HZ - 0.6), (0.6, 2.6, 2.6), IRON, plate, mat="metal")
    block("head", (s * 3.9, 20.0, HZ - 0.6), (0.6, 0.7, 1.8), GOLD, gold, mat="gold")
p.plane("head", (0, 23.9, HZ - 3.36), (3.4, 2.7), emblem, glow=True)
pl = p.bone("float_ngu", (0, 27.2, HZ), "head")
p.plane(pl, (0, 29.2, HZ + 0.3), (3.4, 4.6), flame("#a80c28", "#e82c30", "#ff8c50", 14, 18, 2), facing="x")
p.plane(pl, (0, 29.2, HZ), (3.0, 4.6), flame("#a80c28", "#e82c30", "#ff8c50", 12, 18, 4))

# tay
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 3.0, 16.0, 2.0), to)
    block(a, (s * 3.5, 14.8, 1.6), (1.5, 2.4, 1.6), RED, armor, mat="cloth")
    block(a, (s * 3.8, 13.2, 0.9), (1.6, 1.6, 1.9), IRON, plate, mat="metal")
    block(a, (s * 3.9, 12.9, -0.3), (1.3, 1.3, 1.3), SKIN, skin)
vay = p.bone("float_vay", (3.4, 16.2, 1.8), to)
block(vay, (4.9, 16.3, 1.0), (3.0, 1.5, 1.5), RED, armor, mat="cloth")
block(vay, (6.6, 17.5, 0.6), (1.6, 2.6, 1.7), IRON, plate, mat="metal")
block(vay, (6.6, 19.0, 0.5), (1.8, 0.5, 1.9), GOLD, gold, mat="gold")
block(vay, (6.65, 20.0, 0.5), (1.5, 1.6, 1.4), SKIN, skin)
block(vay, (5.7, 20.2, 0.5), (0.6, 0.8, 0.8), SKIN, skin)
# tre dang nga (tay phai)
TX, TZ = -5.0, -0.3
tre = p.bone("tre", (TX + 0.4, 12.9, TZ), "arm_r")
y = 9.0
for i, ln in enumerate((3.4, 3.8, 3.8, 3.6, 3.2)):
    block(tre, (TX - 0.1 * i, y + ln / 2, TZ), (0.95 - 0.06 * i, ln, 0.95 - 0.06 * i), BAM, bamboo, mat="gloss")
    block(tre, (TX - 0.1 * i, y + ln + 0.1, TZ), (1.25 - 0.06 * i, 0.4, 1.25 - 0.06 * i), BAM_D, node, mat="gloss")
    y += ln + 0.3
p.plane(tre, (TX - 3.6, y - 0.4, TZ), (6.4, 5.0), leaves(True, 0.0))
p.plane(tre, (TX + 2.0, y - 3.4, TZ - 0.1), (4.6, 3.6), leaves(False, 0.4))
p.plane(tre, (TX - 3.0, y - 7.4, TZ + 0.1), (4.8, 3.8), leaves(True, 0.7))

# ---------------- hieu ung ----------------
p.bone("spin", (0, 14, 2), "root")
for i in range(5):
    a = TAU * i / 5 + 0.3
    c = (13.0 * math.cos(a), (5, 21, 9, 26, 15)[i], 2 + 13.0 * S(a))
    f = p.bone(f"float_la{i}", c, "spin")
    p.plane(f, c, (3.2, 2.4), leaf_one(i / 5), glow=True)
for i, (x, y_, z) in enumerate(((-10, 24, 1), (10, 28, -2), (9, 6, -8), (-9, 8, -7), (6, 31, 5))):
    f = p.bone(f"float_tan{i}", (x, y_, z), "root")
    p.plane(f, (x, y_, z), (2.2, 2.2), twinkle("#ffe070" if i % 2 else "#ff9030"), glow=True)
p.bone("float_song", (0, 0.6, 1), "root")
p.plane("float_song", (0, 0.6, 1), (34, 34), shock, facing="y", glow=True)
p.bone("float_zz", (-8, 23, -5), "root")
p.plane("float_zz", (-8, 23, -5), (5, 5), zzz, glow=True)

LEGS = ("leg_fl", "leg_fr", "leg_bl", "leg_br")


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


BONES = ("root", "body", "torso", "head", "arm_l", "arm_r", "tre", "co", "dau_ngua", "tail", "cape", "mieng", "circle") + LEGS
for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
    for b in BONES[1:-5] + LEGS + ("float_bom", "float_phun", "float_ngu", "float_mieng", "float_vay") + tuple(f"float_vo_{n}" for n in LEGS):
        p.animate(anim, b, "position", still)
    p.animate(anim, "body", "position", lambda k: (0, 0.25 * S(TAU * 2 * k), 0))
    p.animate(anim, "cape", "rotation", lambda k: (22.5, 0, 0))
    p.animate(anim, "mieng", "scale", lambda k: SHOW)
    for name in ("float_mieng", "float_phun", "float_song", "float_zz", "float_vay"):
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "float_bom", "scale", lambda k: (1, 1 + 0.08 * S(TAU * 4 * k), 1))
    for n in LEGS:
        p.animate(anim, f"float_vo_{n}", "scale", lambda k: (0.85, 0.85, 0.85))
    p.animate(anim, "spin", "rotation", lambda k, t=2 if anim in ("fly", "happy") else 1: (0, 360 * t * k, 0))
    for i in range(5):
        p.animate(anim, f"float_la{i}", "position", lambda k, i=i: (0, 1.2 * S(TAU * (2 * k + i / 5)), 0))
    for i in range(4):
        p.animate(anim, f"float_may{i}", "position", lambda k, i=i: (0.4 * S(TAU * (k + i / 4)), 0, 0))

# cho: cao vo, khit hoi phun lua; Giong nhin quanh
paw = lambda k: 0.12 < k < 0.4
p.animate("idle", "leg_fl", "rotation", lambda k: ((-45 if int(k * 16) % 2 else -22.5) if paw(k) else 0, 0, 0))
breathing = lambda k: 0.56 < k < 0.8
p.animate("idle", "co", "rotation", lambda k: (22.5 if breathing(k) else 0, 0, 0))
p.animate("idle", "float_phun", "scale", pop(0.58, 0.8))
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 if 0.15 < k < 0.35 else (-22.5 if 0.84 < k < 0.96 else 0), 0))
p.animate("idle", "tail", "rotation", lambda k: (0, 22.5 * round(S(TAU * 2 * k)), 0))
# phi: nuoc dai, nguoi chom toi, tre gio cao, ao bay
g = lambda k: S(TAU * 2 * k)
p.animate("fly", "body", "position", lambda k: (0, 1.6 * abs(g(k)), 0))
p.animate("fly", "body", "rotation", lambda k: (22.5 * round(S(TAU * 2 * k + 1.2) * 0.6), 0, 0))
for name, lag, sgn in (("leg_fl", 0.0, -1), ("leg_fr", 0.6, -1), ("leg_bl", 0.0, 1), ("leg_br", 0.6, 1)):
    p.animate("fly", name, "rotation", lambda k, lag=lag, s=sgn: (s * (45 if S(TAU * 2 * k - lag) > 0.3 else (-22.5 if S(TAU * 2 * k - lag) < -0.3 else 0)), 0, 0))
p.animate("fly", "torso", "rotation", lambda k: (22.5, 0, 0))
p.animate("fly", "head", "rotation", lambda k: (-22.5, 0, 0))
p.animate("fly", "cape", "rotation", lambda k: (67.5 if S(TAU * 4 * k) > 0 else 45, 0, 0))
p.animate("fly", "co", "rotation", lambda k: (22.5 * max(0, round(g(k))), 0, 0))
p.animate("fly", "tre", "rotation", lambda k: (0, 0, 22.5))
p.animate("fly", "float_mieng", "scale", lambda k: SHOW)
p.animate("fly", "mieng", "scale", lambda k: HIDE)
for n in LEGS:
    p.animate("fly", f"float_vo_{n}", "scale", lambda k: (1.35, 1.35, 1.35))
# vui: chom vo, vung tre, phun lua, song lua
rear = lambda k: 0.14 < k < 0.84
p.animate("happy", "body", "rotation", lambda k: (-22.5 if rear(k) else 0, 0, 0))
for name, odd in (("leg_fl", 0), ("leg_fr", 1)):
    p.animate("happy", name, "rotation", lambda k, o=odd: ((-67.5 if (int(k * 12) + o) % 2 else -22.5) if rear(k) else 0, 0, 0))
for name in ("leg_bl", "leg_br"):
    p.animate("happy", name, "rotation", lambda k: (22.5 if rear(k) else 0, 0, 0))
p.animate("happy", "torso", "rotation", lambda k: (22.5 if rear(k) else 0, 0, 0))
p.animate("happy", "arm_r", "position", lambda k: (0.6, 2.6 if rear(k) else 0, 0))
p.animate("happy", "tre", "rotation", lambda k: (0, 0, (45 if int(k * 10) % 2 else 0) if rear(k) else 0))
p.animate("happy", "arm_l", "rotation", lambda k: (-45 if rear(k) else 0, 0, 22.5 if rear(k) else 0))
p.animate("happy", "co", "rotation", lambda k: (67.5 if rear(k) else 0, 0, 0))
p.animate("happy", "float_phun", "scale", pop(0.35, 0.82))
p.animate("happy", "float_song", "scale", pop(0.3, 0.98))
p.animate("happy", "float_mieng", "scale", lambda k: SHOW if rear(k) else HIDE)
p.animate("happy", "mieng", "scale", lambda k: HIDE if rear(k) else SHOW)
for i in range(5):
    p.animate("happy", f"float_tan{i}", "scale", lambda k: (1.8, 1.8, 1.8))
# chao: vay tay, ngua cui dau, nhac mot vo
hi = lambda k: 0.1 < k < 0.9
p.animate("greet", "arm_l", "scale", lambda k: HIDE if hi(k) else SHOW)
p.animate("greet", "float_vay", "scale", lambda k: SHOW if hi(k) else HIDE)
p.animate("greet", "float_vay", "rotation", lambda k: (0, 0, (-22.5, 0)[int(k * 10) % 2]))
p.animate("greet", "co", "rotation", lambda k: (22.5 if 0.3 < k < 0.7 else 0, 0, 0))
p.animate("greet", "leg_fr", "rotation", lambda k: (-45 if 0.3 < k < 0.7 else 0, 0, 0))
p.animate("greet", "head", "rotation", lambda k: (0, 0, 22.5 if 0.3 < k < 0.7 else 0))
p.animate("greet", "float_mieng", "scale", lambda k: SHOW if hi(k) else HIDE)
p.animate("greet", "mieng", "scale", lambda k: HIDE if hi(k) else SHOW)
# ngu: ngua quy, lua nho lai, Giong guc dau
p.animate("sleep", "body", "position", lambda k: (0, -3.2 + 0.2 * S(TAU * k), 0))
for name in LEGS:
    p.animate("sleep", name, "scale", lambda k: (1.04, 0.46, 1.04))
    p.animate("sleep", f"float_vo_{name}", "scale", lambda k: HIDE)
p.animate("sleep", "co", "rotation", lambda k: (45, 0, 0))
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 22.5))
p.animate("sleep", "cape", "rotation", still)
p.animate("sleep", "float_bom", "scale", lambda k: (0.55, 0.5 + 0.05 * S(TAU * k), 0.55))
p.animate("sleep", "tail", "scale", lambda k: (0.8, 0.7, 0.8))
for n in ("l", "r"):
    p.animate("sleep", f"eye_{n}", "scale", lambda k: HIDE)
    p.animate("sleep", f"lid_{n}", "scale", lambda k: SHOW)
p.animate("sleep", "spin", "rotation", lambda k: (0, 45 * S(TAU * k), 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)

p.spawn_style, p.despawn_style = "comet", "ascend"
p.save()

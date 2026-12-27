"""Nguyet Than Lien Hoa (than thoai): tien nu cung trang, chibi, ve tay bang pixel."""
import math
from PIL import Image, ImageDraw, ImageOps
from petkit import Pet, S, TAU
from paint import draw, pix
from fx import rising

p = Pet(10, "nguyet_than", "Nguyet Than Lien Hoa", "[than thoai] nhan vat",
        "Tien nu cung trang: bui toc vong, vay thieu trang ba tang, dai lua, canh long vu, vang trang xoay, toa sen, tho ngoc")

SKIN, SKIN_D = "#ffe3d2", "#f4bfa6"
H0, H1, H2, H3 = "#2c2752", "#4a4284", "#6a60ae", "#c9c2ff"  # toc tim dem: vien, toi, nen, sang
WHITE, LAV, PURPLE = "#fbf9ff", "#cfc6f4", "#6a4fc4"
LAV_D, GOLD, GOLD_D, GOLD_L, CYAN, PINK, PINK_D = "#9a8cd8", "#ffcf4d", "#b97f1e", "#fff0a8", "#7fe6ff", "#ffa9d0", "#e0649f"


def mix(a, b, m):
    a, b = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return tuple(int(x + (y - x) * m) for x, y in zip(a, b))


# ---------------- tranh ----------------
def face(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SKIN)
    d.rectangle([0, 0, W, 8], fill=SKIN_D)                        # bong toc mai
    for x in (3, W - 10):                                          # ma hong co gach
        d.ellipse([x, 23, x + 6, 27], fill="#ffb3b0")
        for k in (1, 3, 5):
            d.point((x + k, 25), fill="#ee7f8c")
    for x0, x1 in ((5, 12), (W - 13, W - 6)):                      # long may
        d.line([(x0, 11), (x0 + 2, 10), (x1, 10)], fill=H1)
    d.point((W // 2, 23), fill=SKIN_D)                             # mui
    d.line([(W // 2 - 2, 27), (W // 2 - 1, 28), (W // 2, 28), (W // 2 + 1, 27)], fill="#c8485f")
    d.line([(W // 2 - 1, 29), (W // 2, 29)], fill="#ff8f9e")
    d.rectangle([0, H - 2, W, H], fill=SKIN_D)


eye = pix(["..kkkkkkk..",
           ".kkkkkkkkk.",
           "kkwwkdddkkk",
           "kwwwwdddddk",
           "kwwwppppddk",
           "kddpppppddk",
           "kddpppppddk",
           ".dvvpppvvd.",
           ".dvvvvvvvd.",
           ".lvvwwvvvl.",
           "..llvvvll..",
           "...lllll..."], k="#241741", d="#4a2f8c", p="#2b1560", v="#8f62f0", l="#d9a8ff", w="#ffffff")

lid = pix(["...........",
           "...........",
           "...........",
           "...........",
           "...........",
           "...kkkkk...",
           ".kkk...kkk.",
           "kk.......kk",
           "k.........k",
           "...........",
           "...........",
           "..........."], k="#241741")


def strands(d, W, top, bottom, step=4, phase=0):
    """Cac lon toc nhon dau, co soi toi va soi sang."""
    for i, x in enumerate(range(0, W, step)):
        yb = bottom - (i * 5 + phase) % 7
        d.polygon([(x, top), (x + step, top), (x + step - 1, yb - 5), (x + step // 2, yb), (x, yb - 6)], fill=H2)
        d.line([(x, top), (x, yb - 7)], fill=H1)
        d.line([(x + step // 2, top + 3), (x + step // 2, yb - 3)], fill=H1 if i % 2 else H2)
        d.point((x + step // 2, yb), fill=H0)


def shine(d, x0, x1, y, amp=1.6, gap=9):
    for x in range(x0, x1):
        yy = y + int(amp * S(x * 0.55))
        if x % gap not in (0, 1):
            d.point((x, yy), fill=H3)
            d.point((x, yy + 1), fill=H3 if x % 3 == 0 else H2)


def bangs(d, t, W, H):
    d.rectangle([0, 0, W - 1, 4], fill=H2)
    for x0, x1, y, lean in ((0, 6, 15, -1), (5, 12, 11, -1), (10, 17, 8, -1), (15, 20, 12, 0), (18, 25, 8, 1), (24, 31, 11, 1), (30, 36, 15, 1)):
        tip = ((x0 + x1) // 2 + lean, y)
        d.polygon([(x0, 3), (x1, 3), tip], fill=H2)
        d.line([(x0, 3), tip], fill=H1)
    shine(d, 2, W - 2, 3, 1.4)
    d.line([(0, 0), (W, 0)], fill=H1)


def hair_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=H2)
    for i in range(-3, 4):                                         # lon toc toa tu ngoi
        d.line([(W / 2, 1), (W / 2 + i * W / 6, H / 2), (W / 2 + i * W / 5.2, H)], fill=H1)
    for r in (0.34, 0.36):
        d.arc([W * (0.5 - r), H * (0.5 - r), W * (0.5 + r), H * (0.5 + r)], 30, 150, fill=H3)


def hair_side(front_at_left):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=H2)
        for x in range(1, W, 4):
            d.line([(x, 0), (x, H - 3 - x % 3)], fill=H1)
        for x in range(W):                                         # duoi toc: nhon dan, ho nhe phia mat
            far = x / W if front_at_left else 1 - x / W
            cut = int((1 - far) * 9) + (x * 5) % 4
            d.line([(x, H - cut), (x, H)], fill=(0, 0, 0, 0))
            d.point((x, H - cut - 1), fill=H0)
        shine(d, 0, W, 6, 1.5, 7)
    return fn


def hair_back(d, t, W, H):
    d.rectangle([2, 0, W - 3, H // 2], fill=H2)
    strands(d, W, H // 4, H - 1, 6, 2)
    d.rectangle([2, 0, W - 3, H // 4], fill=H2)
    for x in range(2, W - 2, 6):
        d.line([(x, 0), (x + 1, H // 2)], fill=H1)
    shine(d, 3, W - 3, H // 5, 2, 8)


def lock(d, t, W, H):
    d.polygon([(0, 0), (W - 1, 0), (W - 1, H * 0.6), (W // 2, H - 1), (0, H * 0.7)], fill=H2)
    d.line([(0, 0), (0, H * 0.7), (W // 2, H - 1)], fill=H1)
    d.line([(W // 2, 3), (W // 2, H - 6)], fill=H1)
    d.line([(W - 2, 2), (W - 2, H * 0.55)], fill=H3)
    d.rectangle([0, int(H * 0.52), W - 1, int(H * 0.52) + 2], fill=GOLD)
    d.point((W // 2, int(H * 0.52) + 1), fill=CYAN)


def loop(d, t, W, H):
    d.ellipse([0, 0, W - 1, H - 1], fill=H1)
    d.ellipse([1, 1, W - 2, H - 2], fill=H2)
    d.arc([3, 3, W - 4, H - 4], 190, 320, fill=H3, width=1)
    d.ellipse([W * 0.28, H * 0.28, W * 0.72, H * 0.78], fill=(0, 0, 0, 0), outline=H0)
    d.rectangle([W * 0.3, H - 4, W * 0.7, H - 1], fill=GOLD)


def crescent(d, t, W, H):
    d.ellipse([1, -8, W - 2, H - 2], fill=GOLD_D)
    d.ellipse([2, -7, W - 3, H - 3], fill=GOLD)
    d.arc([4, -7, W - 5, H - 5], 40, 140, fill=GOLD_L)
    d.ellipse([3, -11, W - 4, H - 7], fill=(0, 0, 0, 0))
    cx = W // 2
    d.polygon([(cx, H - 11), (cx + 3, H - 8), (cx, H - 5), (cx - 3, H - 8)], fill=CYAN, outline=GOLD_L)


def tassel(d, t, W, H):
    d.line([(W // 2, 0), (W // 2, H - 9)], fill=GOLD)
    for y in (2, 6):
        d.rectangle([W // 2 - 1, y, W // 2 + 1, y + 1], fill=PINK)
    d.ellipse([0, H - 10, W - 1, H - 6], fill=CYAN)
    for x in range(W):
        d.line([(x, H - 6), (x, H - 1 - x % 2)], fill=PINK if x % 2 else PINK_D)


def feather(d, root, ang, length, width, base, tip, line):
    a = math.radians(ang)
    ax, ay = math.cos(a), -S(a)

    def pts(s0, s1):
        up, dn = [], []
        for i in range(9):
            s = s0 + (s1 - s0) * i / 8
            half = width * S(math.pi * (0.08 + 0.86 * s)) ** 0.7
            x, y = root[0] + ax * length * s, root[1] + ay * length * s
            up.append((x - ay * half, y + ax * half))
            dn.append((x + ay * half, y - ax * half))
        return up + dn[::-1]

    d.polygon(pts(0.05, 1), fill=tip, outline=line)
    d.polygon(pts(0.05, 0.7), fill=base)
    d.line([root, (root[0] + ax * length * 0.82, root[1] + ay * length * 0.82)], fill="#ffffff")


def wing_art(upper, mirror):
    w, h = (48, 48) if upper else (38, 32)

    def art(t):
        img = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(img)
        if upper:
            root = (3, 34)
            for ang, ln in zip((-22, -8, 6, 20, 34, 48, 62), (30, 37, 43, 46, 44, 40, 33)):   # long bay ngoai
                feather(d, root, ang, ln, 3.7, "#b9cbff", "#8a70e0", "#5a47ab")
            for ang, ln in zip((-14, 2, 18, 34, 50, 66), (22, 27, 31, 33, 30, 25)):          # long giua
                feather(d, root, ang, ln, 3.4, "#eef2ff", "#93ccff", "#7d86d8")
            for ang, ln in zip((-4, 18, 40, 62), (14, 19, 21, 17)):                           # long phu
                feather(d, root, ang, ln, 3.2, "#ffffff", "#ffd9ee", "#b9a2e8")
        else:
            root = (3, 6)
            for ang, ln in zip((8, -10, -28, -46, -64), (31, 35, 33, 28, 22)):
                feather(d, root, ang, ln, 3.1, "#cfdcff", "#b888ea", "#6a54b8")
            for ang, ln in zip((-4, -30, -55), (20, 19, 14)):
                feather(d, root, ang, ln, 2.9, "#ffffff", "#ffd0ea", "#b9a2e8")
        d.ellipse([root[0] - 3, root[1] - 3, root[0] + 3, root[1] + 3], fill=GOLD, outline=GOLD_D)
        d.point(root, fill=CYAN)
        px = img.load()                                             # vet sang quet qua canh
        at = t * (w + h) * 1.6 - 10
        for y in range(h):
            for x in range(w):
                r, g, b, al = px[x, y]
                if al and abs(x + y - at) < 4:
                    lit = 1 - abs(x + y - at) / 4
                    px[x, y] = (min(255, int(r + 110 * lit)), min(255, int(g + 110 * lit)), min(255, int(b + 60 * lit)), al)
        return ImageOps.mirror(img) if mirror else img
    art.animated = True
    return art


def mandala(size, main, soft, spokes, veil):
    """Vang trang / tran phap: doi xung `spokes` canh nen xoay 360/spokes la lien mach."""
    def art(t):
        ss = 3
        W = size * ss
        img = Image.new("RGBA", (W, W))
        d = ImageDraw.Draw(img)
        c, R = W / 2, W / 2 - 2
        base = t * TAU / spokes

        def at(r, a):
            return (c + r * math.cos(a), c + r * S(a))

        def dot(q, r, col):
            d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=col)

        d.ellipse([c - R * 0.74, c - R * 0.74, c + R * 0.74, c + R * 0.74], fill=veil)
        d.ellipse([c - R * 0.82, c - R * 0.82, c + R * 0.82, c + R * 0.82], outline=main, width=ss * 2)
        d.ellipse([c - R * 0.62, c - R * 0.62, c + R * 0.62, c + R * 0.62], outline=soft, width=ss)
        for i in range(spokes):
            a = base + TAU * i / spokes
            h = math.pi / spokes
            d.polygon([at(R * 0.82, a - h * 0.35), at(R, a), at(R * 0.82, a + h * 0.35), at(R * 0.7, a)], fill=main)
            dot(at(R * 0.9, a + h), ss * 1.6, soft)
            d.line([at(R * 0.62, a), at(R * 0.42, a + h), at(R * 0.62, a + 2 * h)], fill=soft, width=ss)
        out = img.resize((size, size), Image.LANCZOS)
        out.putalpha(out.getchannel("A").point(lambda v: 0 if v < 24 else v))
        return out
    art.animated = True
    return art


def scarf(t):
    """Dai lua tien uon luon vong tu hai ben hong len sau dau."""
    W, H = 64, 48
    img = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    pts = []
    for i in range(97):
        s = i / 96
        x = W * (0.05 + 0.9 * s) + 3.2 * S(TAU * (2 * s + t)) * (1 - S(math.pi * s))
        y = H * (0.86 - 0.74 * S(math.pi * s) ** 0.8) + 2.8 * S(TAU * (2.5 * s - t))
        pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        s = i / 96
        r = 0.9 + 1.8 * abs(S(TAU * (1.5 * s - t / 2)))
        m = 0.5 + 0.5 * S(TAU * (s + t))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(int(130 + 125 * m), int(215 - 60 * m), 255, 200))
    d.line(pts, fill=(255, 255, 255, 235), width=1)
    return img


scarf.animated = True


def robe_front(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=WHITE)
    d.polygon([(3, 0), (W - 4, 0), (W // 2, H * 0.55)], fill=SKIN)           # co ao giao linh
    d.line([(1, 0), (W // 2 + 2, H * 0.72)], fill=PURPLE, width=2)
    d.line([(W - 2, 0), (W // 2 - 1, H * 0.62)], fill=PURPLE, width=2)
    d.line([(3, 0), (W // 2 + 2, H * 0.64)], fill=GOLD)
    d.ellipse([W // 2 - 2, H * 0.52, W // 2 + 1, H * 0.52 + 3], fill=CYAN, outline=GOLD_D)
    d.line([(0, H - 1), (W, H - 1)], fill=LAV_D)
    for x in (1, W - 2):
        d.line([(x, 3), (x, H - 2)], fill=LAV)


def skirt(tier):
    def fn(d, t, W, H):
        top, bot = ((WHITE, LAV), (WHITE, "#b9aaf0"), ("#efeaff", "#9d86e4"))[tier]
        for y in range(H):
            d.line([(0, y), (W, y)], fill=mix(top, bot, y / max(1, H - 1)))
        for x in range(2, W, 4):                                     # nep vay
            d.line([(x, 1), (x, H - 1)], fill=LAV_D if tier else LAV)
            d.line([(x + 1, 1), (x + 1, H - 1)], fill=WHITE)
        d.line([(0, H - 3), (W, H - 3)], fill=GOLD)
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        for x in range(1, W, 4):
            d.point((x, H - 2), fill=PURPLE)
            d.point((x + 1, H - 2), fill=CYAN)
        if tier == 2:                                                # theu trang khuyet
            for cx in (W // 4, 3 * W // 4):
                d.ellipse([cx - 2, H - 9, cx + 2, H - 5], fill=GOLD_L)
                d.ellipse([cx - 1, H - 10, cx + 3, H - 6], fill=mix(top, bot, 0.55))
    return fn


def apron(d, t, W, H):
    d.polygon([(1, 0), (W - 2, 0), (W - 1, H - 6), (W // 2, H - 1), (0, H - 6)], fill=PURPLE, outline=GOLD)
    d.line([(W // 2, 1), (W // 2, H - 8)], fill=LAV)
    for y in (4, 11, 18):
        if y < H - 6:
            d.polygon([(W // 2, y - 2), (W // 2 + 2, y), (W // 2, y + 2), (W // 2 - 2, y)], fill=GOLD_L)
    d.ellipse([W // 2 - 1, H - 6, W // 2 + 1, H - 4], fill=CYAN)


def drape(d, t, W, H):
    d.polygon([(0, 0), (W - 1, 0), (W - 1, H - 4), (W // 2, H - 1), (0, H - 8)], fill=(214, 204, 255, 215))
    d.line([(0, H - 8), (W // 2, H - 1), (W - 1, H - 4)], fill=GOLD)
    for x in (2, W - 3):
        d.line([(x, 1), (x, H - 8)], fill=(255, 255, 255, 235))


def lotus(petals, r_in, r_out, base, tip, edge, rot=0.0):
    def fn(d, t, W, H):
        c = W / 2
        for i in range(petals):
            a = TAU * i / petals + rot
            h = math.pi / petals * 1.25

            def at(r, da):
                return (c + r * c * math.cos(a + da), c + r * c * S(a + da))

            d.polygon([at(r_in, -h), at((r_in + r_out) / 2, -h * 0.9), at(r_out, 0), at((r_in + r_out) / 2, h * 0.9), at(r_in, h)],
                      fill=base, outline=edge)
            d.polygon([at(r_out * 0.72, -h * 0.4), at(r_out * 0.98, 0), at(r_out * 0.72, h * 0.4)], fill=tip)
            d.line([at(r_in, 0), at(r_out * 0.7, 0)], fill="#fff2f8")
        d.ellipse([c - r_in * c, c - r_in * c, c + r_in * c, c + r_in * c], fill="#ffe27a", outline=GOLD_D)
    return fn


def twinkle(color):
    def art(t):
        img = Image.new("RGBA", (11, 11))
        d = ImageDraw.Draw(img)
        r = 2 + 3 * abs(S(math.pi * t))
        d.polygon([(5, 5 - r), (6, 4), (5 + r, 5), (6, 6), (5, 5 + r), (4, 6), (5 - r, 5), (4, 4)], fill=color)
        d.point((5, 5), fill="#ffffff")
        return img
    art.animated = True
    return art


# ---------------- than ----------------
p.box("body", (0, 11.5, 0), (4.4, 3.8, 2.8), WHITE, mat="cloth", art={"north": draw(18, 16, robe_front)})
p.box("body", (0, 9.75, 0), (4.3, 1.1, 3), PURPLE, mat="cloth")
p.box("body", (0, 10.35, 0), (4.5, 0.25, 3.15), GOLD, mat="gold")
p.box("body", (0, 9.75, -1.6), (1.3, 1.3, 0.3), CYAN, mat="crystal", glow=True)
for s in (1, -1):                                                    # giap vai hinh canh sen
    p.box("body", (s * 2.45, 13.15, 0), (1.5, 0.7, 3.2), LAV, mat="cloth")
    p.box("body", (s * 2.6, 13.55, 0), (1.1, 0.35, 2.6), GOLD, mat="gold")
p.box("body", (0, 13.6, 0), (1.5, 0.6, 1.5), SKIN, mat="skin")
# vay ba tang loe dan
for tier, (y, h, w, dp) in enumerate(((8.4, 1.7, 4.9, 3.7), (6.7, 1.8, 6.1, 4.9), (4.8, 2.1, 7.5, 6.2))):
    b = p.bone(f"skirt{tier}", (0, y + h / 2, 0), "body" if tier == 0 else f"skirt{tier - 1}")
    front = draw(int(w * 3), int(h * 3) + 2, skirt(tier))
    flank = draw(int(dp * 3), int(h * 3) + 2, skirt(tier))
    p.box(b, (0, y, 0), (w, h, dp), LAV, mat="cloth", art={"north": front, "south": front, "east": flank, "west": flank})
apr = p.bone("apron", (0, 9.4, -1.9), "body")
p.plane(apr, (0, 6.6, -3.35), (2.4, 5.8), draw(9, 22, apron))
for s, n in ((1, "l"), (-1, "r")):                                   # hai nho lo duoi vay
    p.box("skirt2", (s * 1.2, 3.25, -0.6), (1.3, 1, 2.2), GOLD, mat="gold")
    p.box("skirt2", (s * 1.2, 3.35, -1.85), (0.6, 0.6, 0.5), PINK)

# ---------------- tay: tay ao rong, tay phai nang trang ----------------
sleeve = draw(10, 18, drape)
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 2.4, 12.8, 0), "body")
    p.box(a, (s * 2.95, 11.7, 0), (1.3, 2.2, 1.5), WHITE, mat="cloth")
    p.box(a, (s * 3.2, 10.1, 0), (1.9, 1.4, 2.1), LAV, mat="cloth")
    p.box(a, (s * 3.25, 9.25, 0), (2.1, 0.45, 2.3), GOLD, mat="gold")
    p.box(a, (s * 3.25, 8.6, -0.2), (1, 1, 1.1), SKIN, mat="skin")
    p.plane(a, (s * 3.9, 7.6, 0.9), (2.6, 4.6), sleeve)
orb = p.bone("orb", (-3.6, 7.4, -1.6), "arm_r")
p.box(orb, (-3.6, 7.3, -1.7), (1.8, 1.8, 1.8), "#fff6c8", mat="glow", glow=True)
p.plane(orb, (-3.6, 7.3, -2.72), (3.6, 3.6), mandala(18, GOLD, CYAN, 6, (255, 246, 200, 70)), glow=True)

# ---------------- dau ----------------
p.bone("head", (0, 13.8, 0), "body")
p.box("head", (0, 17.9, 0), (9, 8.2, 8), SKIN, mat="skin", art={"north": draw(36, 33, face)})
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.1, 16.9, -4.06), "head")
    p.plane(f"eye_{n}", (s * 2.1, 16.9, -4.08), (2.75, 3), eye)
    p.bone(f"lid_{n}", (s * 2.1, 16.9, -4.08), "head")
    p.plane(f"lid_{n}", (s * 2.1, 16.9, -4.1), (2.75, 3), lid)
# vo toc om sat dau
p.box("head", (0, 22.45, 0.2), (9.8, 1.1, 9), H2, mat="hair", art={"up": draw(30, 27, hair_top)})
p.box("head", (0, 23.15, 0.4), (8, 0.5, 7), H2, mat="hair", art={"up": draw(24, 21, hair_top)})
# east: anh trai = phia sau; west: anh trai = phia mat
p.box("head", (4.75, 18.0, 0.7), (0.6, 8.2, 7.8), H2, mat="hair", art={"east": draw(24, 26, hair_side(False))})
p.box("head", (-4.75, 18.0, 0.7), (0.6, 8.2, 7.8), H2, mat="hair", art={"west": draw(24, 26, hair_side(True))})
p.box("head", (0, 17.9, 4.35), (9.8, 8.4, 0.8), H2, mat="hair", art={"south": draw(30, 27, hair_back)})
p.plane("head", (0, 20.9, -4.3), (9.8, 4), draw(37, 16, bangs))
locks = draw(8, 34, lock)
loops = draw(17, 20, loop)
tassels = draw(5, 18, tassel)
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"lock_{n}", (s * 4.6, 18.5, -3.4), "head")
    p.plane(b, (s * 4.55, 14.3, -4.15), (1.9, 8.6), locks)
    p.box("head", (s * 4.95, 18.9, -3.2), (0.9, 1.5, 0.9), GOLD, mat="gold")
    p.box("head", (s * 5.5, 18.9, -3.2), (0.3, 0.8, 0.8), CYAN, mat="crystal", glow=True)
    # bui toc vong (phi tien ke) + tram
    lp = p.bone(f"loop_{n}", (s * 3.2, 22.6, 1), "head")
    p.plane(lp, (s * 3.7, 25.1, 1), (4.6, 5.4), loops)
    p.box("head", (s * 3.2, 23.2, 1), (2.2, 1.5, 2.2), H2, mat="hair")
    p.box("head", (s * 3.2, 23.2, -0.2), (1.1, 1.1, 0.4), GOLD, mat="gold")
    p.box("head", (s * 3.2, 23.2, -0.45), (0.55, 0.55, 0.2), PINK, mat="crystal", glow=True)
    ts = p.bone(f"tassel_{n}", (s * 5.1, 22.6, -1.4), "head")
    p.plane(ts, (s * 5.25, 20.3, -1.6), (1.5, 4.8), tassels)
p.plane("head", (0, 23.4, -4.35), (6, 4.2), draw(23, 16, crescent), glow=True)
# toc dai sau lung: hai dot uon theo gio
h1 = p.bone("hair_a", (0, 15, 4.6), "head")
back1, edge1 = draw(36, 24, hair_back), draw(6, 24, lock)
p.box(h1, (0, 12.2, 4.9), (10, 7, 1.2), H2, art={"north": back1, "south": back1, "east": edge1, "west": edge1, "up": draw(6, 6, hair_top), "down": draw(1, 1, lambda *_: None)})
h2 = p.bone("hair_b", (0, 10, 4.9), "hair_a")
back2, edge2 = draw(30, 22, hair_back), draw(5, 22, lock)
none = draw(1, 1, lambda *_: None)
p.box(h2, (0, 7.7, 5.3), (8.4, 6.4, 1), H2, art={"north": back2, "south": back2, "east": edge2, "west": edge2, "up": none, "down": none})

# ---------------- sau lung: tram trang sau dau, no that lung, dai that dai ----------------
p.plane("head", (0, 21.2, 4.82), (5.4, 4), draw(23, 16, crescent), glow=True)
for s in (1, -1):
    p.plane("head", (s * 3.1, 19.4, 4.86), (1.5, 4.8), draw(5, 18, tassel), (0, 0, s * 22.5))
    p.box("body", (s * 1.5, 10, 2), (2.2, 1.5, 0.7), PURPLE, mat="cloth", rot=(0, 0, s * 22.5))
    p.box("body", (s * 2.5, 10.4, 2), (0.6, 1.7, 0.8), GOLD, mat="gold", rot=(0, 0, s * 22.5))
    p.plane("apron", (s * 0.9, 6.6, 3.3), (1.7, 6), draw(9, 22, apron))
p.box("body", (0, 10, 2.15), (1.3, 1.3, 0.8), CYAN, mat="crystal", rot=(0, 0, 45), glow=True)

# ---------------- lua, canh, vang trang ----------------
p.bone("scarf", (0, 13, 3), "body")
p.plane("scarf", (0, 11.6, 3.1), (21, 15.5), scarf, glow=True)
for upper, y, w, h in ((True, 17.8, 14.5, 14.5), (False, 9.2, 11.5, 9.5)):
    for s, n in ((1, "l"), (-1, "r")):
        name = f"wing_{n}{0 if upper else 1}"
        p.bone(name, (s * 2.2, 13 if upper else 11.4, 6), "body")
        root = (s * 2.2, y, 5.6 if upper else 5.8)
        p.plane(name, (s * (2.2 + w / 2), y, root[2]), (w, h), wing_art(upper, mirror=s > 0), (0, -s * 22.5, 0), root)
p.bone("halo", (0, 19, 7), "body")
p.plane("halo", (0, 20, 7.1), (19, 19), mandala(52, GOLD, GOLD_L, 8, (255, 236, 170, 70)), glow=True)

# ---------------- toa sen, tran phap, tho ngoc, sao ----------------
p.bone("lotus", (0, 2.2, 0), "root")
p.plane("lotus", (0, 1.9, 0), (14, 14), draw(44, 44, lotus(10, 0.34, 1.0, PINK, PINK_D, "#c9508a")), facing="y")
p.plane("lotus", (0, 2.45, 0), (10.6, 10.6), draw(34, 34, lotus(8, 0.36, 1.0, "#ffd3e8", PINK, PINK_D, 0.4)), facing="y")
for i in range(8):
    a = TAU * i / 8
    x, z = 3.9 * math.cos(a), 3.9 * S(a)
    size = (1.9, 1.3, 0.5) if i % 4 == 2 else (0.5, 1.3, 1.9) if i % 4 == 0 else (1.3, 1.1, 1.3)
    p.box("lotus", (x, 2.9, z), size, PINK)
p.box("lotus", (0, 1.3, 0), (4.4, 0.8, 4.4), "#4fb98d", mat="leaf")
p.bone("circle", (0, 0.4, 0), "root")
p.plane("circle", (0, 0.4, 0), (19, 19), mandala(52, CYAN, "#c9b8ff", 8, (130, 220, 255, 45)), facing="y", glow=True)

p.bone("spin_tho", (0, 12, 0), "root")
rb = p.bone("float_tho", (10.2, 9, 0), "spin_tho")
p.box(rb, (10.2, 8.4, 0), (2.4, 2, 2.6), WHITE, mat="fur")
p.box(rb, (10.2, 10.1, -0.5), (2.2, 1.9, 2), WHITE, mat="fur",
      art={"north": pix(["wwwwwwww", "wrwwwwrw", "wrwwwwrw", "pwwnnwwp", "wwwwwwww"], w=WHITE, r="#d8385c", p="#ffb3c8", n="#e9879e")})
ear = pix(["ww", "wp", "wp", "wp", "wp", "ww"], w=WHITE, p="#ffb3c8")
for dx in (-0.55, 0.55):
    p.box(rb, (10.2 + dx, 12, -0.3), (0.7, 2, 0.5), WHITE, mat="fur", art={"north": ear})
p.box(rb, (10.2, 8.4, 1.6), (0.9, 0.9, 0.7), WHITE, mat="fur")
for i, (x, y, z, col) in enumerate(((-9.5, 22, 1, GOLD_L), (9, 24.5, 3, CYAN), (-11, 8, -2, PINK), (7.5, 4.5, -6, GOLD_L), (-6, 27, 4, "#c9b8ff"))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.6, 2.6), twinkle(col), glow=True)
rising(p, 8, (PINK, GOLD_L, CYAN, PINK), 8, 2.5, 17, 0.7)

# ---------------- chuyen dong rieng ----------------
for anim, (beat, amp) in {"idle": (2, 1.0), "fly": (2, 1.8), "happy": (4, 1.7), "greet": (2, 1.2), "sleep": (1, 0.45)}.items():
    fly = anim == "fly"
    for upper, ph in ((True, 0.0), (False, -0.9)):
        for n in "lr":
            name = f"wing_{n}{0 if upper else 1}"
            p.animate(anim, name, "rotation", lambda k: (0, 0, 0))     # khong xoay (tranh giat), chi khep mo
            p.animate(anim, name, "scale", lambda k, b=beat, a=amp, ph=ph: (1 - 0.13 * a * (0.5 - 0.5 * math.cos(TAU * b * k + ph)), 1 + 0.03 * a * S(TAU * b * k + ph), 1))
            p.animate(anim, name, "position", lambda k, b=beat, a=amp, ph=ph: (0, 0.45 * a * S(TAU * b * k + ph), 0))
    p.animate(anim, "scarf", "position", lambda k, a=amp: (0, 0.5 * a * S(TAU * k - 1), 0))
    p.animate(anim, "hair_a", "position", lambda k, a=amp, f=fly: (0.3 * a * S(TAU * k), 0, 0.9 if f else 0))
    p.animate(anim, "hair_b", "position", lambda k, a=amp, f=fly: (0.55 * a * S(TAU * k - 1.2), 1.2 if f else 0.15 * S(TAU * 2 * k), 1.2 if f else 0))
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"lock_{n}", "position", lambda k, s=s, a=amp: (0.22 * a * S(TAU * k + s), 0, 0))
        p.animate(anim, f"tassel_{n}", "position", lambda k, s=s, a=amp: (0.35 * a * S(TAU * 2 * k + s), 0, 0))
        p.animate(anim, f"loop_{n}", "scale", lambda k, a=amp: (1 + 0.04 * a * S(TAU * 2 * k), 1 - 0.03 * a * S(TAU * 2 * k), 1))
    p.animate(anim, "apron", "position", lambda k, a=amp, f=fly: (0.2 * a * S(TAU * 2 * k), 0, -0.4 if f else 0))
    for t in (1, 2):
        p.animate(anim, f"skirt{t}", "scale", lambda k, t=t, a=amp: (1 + 0.035 * a * S(TAU * 2 * k - t), 1, 1 + 0.035 * a * S(TAU * 2 * k - t)))
    p.animate(anim, "orb", "position", lambda k, a=amp: (0, 0.5 * a * S(TAU * 2 * k), 0))
    p.animate(anim, "lotus", "position", lambda k: (0, 0.35 * S(TAU * k - 0.8), 0))
    p.animate(anim, "circle", "scale", lambda k, a=amp: (1 + 0.05 * a * S(TAU * 2 * k), 1, 1 + 0.05 * a * S(TAU * 2 * k)))
    p.animate(anim, "spin_tho", "rotation", lambda k, t=0 if anim == "sleep" else 360: (0, t * k, 0))
    p.animate(anim, "float_tho", "position", lambda k, a=amp: (0, 2.2 * abs(S(TAU * 3 * k)) * a, 0))

# tu the tay: moi anim mot dang (boi so 22.5 nen trong game khong bi lech)
p.animate("idle", "arm_l", "rotation", lambda k: (0, 0, 22.5))
p.animate("idle", "arm_r", "rotation", lambda k: (-22.5, 0, -22.5))
p.animate("fly", "arm_l", "rotation", lambda k: (45, 0, 45))
p.animate("fly", "arm_r", "rotation", lambda k: (45, 0, -45))
p.animate("sleep", "arm_l", "rotation", lambda k: (-22.5, 0, 0))
p.animate("sleep", "arm_r", "rotation", lambda k: (-22.5, 0, 0))
p.animate("sleep", "head", "rotation", lambda k: (22.5, 0, 0))
p.animate("greet", "arm_r", "rotation", lambda k: (-22.5, 0, -22.5))
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, 22.5 + 112.5 * min(1, 4 * S(math.pi * k)) + 22.5 * S(TAU * 3 * k) * (0.2 < k < 0.8)))
p.animate("greet", "head", "rotation", lambda k: (0, 0, 22.5 if 0.25 < k < 0.75 else 0))
p.animate("happy", "arm_l", "rotation", lambda k: (0, 0, 22.5 + 112.5 * S(math.pi * k)))
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, -22.5 - 112.5 * S(math.pi * k)))
p.animate("happy", "orb", "position", lambda k: (0, 3 * S(math.pi * k), 0))
p.animate("happy", "orb", "scale", lambda k: (1 + 0.6 * S(math.pi * k),) * 3)
p.animate("happy", "halo", "scale", lambda k: (1 + 0.18 * S(math.pi * k),) * 3)
# tay gio len phai dua ra truoc dau to moi thay
up = lambda k: min(1.0, 3 * S(math.pi * k))
p.animate("greet", "arm_l", "position", lambda k: (1.6 * up(k), 0.8 * up(k), -4 * up(k)))
for n, sx in (("l", 1), ("r", -1)):
    p.animate("happy", f"arm_{n}", "position", lambda k, sx=sx: (1.6 * sx * up(k), 0.8 * up(k), -4 * up(k)))
p.animate("idle", "head", "rotation", lambda k: (0, 0, 0))
p.animate("idle", "head", "position", lambda k: (0.35 * S(TAU * k), 0.3 * S(TAU * 2 * k - 1), 0))
p.spawn_style, p.despawn_style = "rise", "ascend"
p.save()

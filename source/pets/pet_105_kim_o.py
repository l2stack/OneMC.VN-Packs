"""Kim O Thai Duong (huyen thoai): qua vang ba chan cua mat troi, long den anh cham vien canh vang,
ba chan ro rang bam canh dau Phu Tang, sau lung la vang thai duong boc lua."""
import math
from PIL import Image, ImageDraw, ImageOps
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, twinkle, feather, sweep

p = Pet(105, "kim_o", "Kim O Thai Duong", "[huyen thoai] thu",
        "Qua vang ba chan: long den anh cham, canh vien vang, vang thai duong boc lua sau lung, dau canh dau Phu Tang; vui thi muoi mat troi con cung hien")

C = math.cos
INK, INK2, NAVY, SHEEN, TEAL = "#1c1830", "#27213f", "#24285a", "#4a50a4", "#2c7490"
GOLD, GOLD_L, GOLD_D, AMBER, ORANGE, RED = "#ffc638", "#fff2a8", "#a4640e", "#ff9a1e", "#f8641c", "#cc2c1c"
BARK, BARK_D, BARK_L = "#7c4c30", "#4c2a1c", "#a87048"


def rgba(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def block(bone, c, sz, color, fn, faces=None, mat="soft", glow=False):
    px = lambda a, b: (max(3, round(a * 4)), max(3, round(b * 4)))
    w, h, dp = sz
    art = {"north": draw(*px(w, h), fn), "south": draw(*px(w, h), fn), "east": draw(*px(dp, h), fn),
           "west": draw(*px(dp, h), fn), "up": draw(*px(w, dp), fn), "down": draw(*px(w, dp), fn)}
    art.update(faces or {})
    p.box(bone, c, sz, color, art=art, mat=mat, glow=glow)


def img_art(w, h, fn, animated=False):
    def art(t):
        img = Image.new("RGBA", (w, h))
        fn(ImageDraw.Draw(img), t, img)
        return img
    art.animated = animated
    return art


# ---------------- chat lieu long / vang / vo cay ----------------
def scallops(d, W, H, base, edge, tip, step=7, rise=4):
    d.rectangle([0, 0, W, H], fill=base)
    for row in range(H // rise + 2):
        for col in range(W // step + 2):
            x, y = col * step - (row % 2) * (step // 2), row * rise
            d.arc([x, y - rise, x + step, y + 2], 10, 170, fill=edge)
            if (col + row) % 3 == 0:
                d.point((x + step // 2, y + 1), fill=tip)


def plume(d, t, W, H):
    scallops(d, W, H, INK, SHEEN, GOLD_D)


def plume2(d, t, W, H):
    scallops(d, W, H, INK2, "#3c3c80", TEAL)


def wingfur(d, t, W, H):
    scallops(d, W, H, NAVY, "#5c68c0", GOLD, 6, 3)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD)


def legskin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=AMBER)
    d.line([(0, 0), (0, H)], fill=GOLD_L)
    for y in range(1, H, 3):
        d.line([(0, y), (W, y)], fill=GOLD_D)


def footskin(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)


def toe(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 1), (W, 1)], fill=GOLD_D)
    d.rectangle([0, H - 2, W, H], fill="#38140c")


def bark(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=BARK)
    for i in range(max(2, W * H // 14)):
        x, y = (i * 11) % max(1, W), (i * 7) % max(1, H)
        d.line([(x, y), (x + 3, y)], fill=BARK_D if i % 3 else BARK_L)
    d.line([(0, H - 1), (W, H - 1)], fill=BARK_D)


# ---------------- vang thai duong ----------------
def sun_art(N, back=False):
    """12 tia lua doi xung: xoay dung 1/12 vong moi chu ky nen lien mach."""
    def art(t):
        ss = 2
        W = N * ss
        img = Image.new("RGBA", (W, W))
        d = ImageDraw.Draw(img)
        c, R = W / 2, W / 2 - 2
        base = t * TAU / 12

        def at(r, a):
            return (c + r * C(a), c + r * S(a))

        def disc(r, fill=None, outline=None, width=1):
            d.ellipse([c - r, c - r, c + r, c + r], fill=fill, outline=outline, width=width)

        def flames(r0, r1, half, off, col, curl):
            for i in range(12):
                a = base + off + TAU * i / 12
                d.polygon([at(r0, a - half), at(r0 + (r1 - r0) * 0.45, a - half * 0.45 + curl * 0.5),
                           at(r1, a + curl), at(r0 + (r1 - r0) * 0.5, a + half * 0.55 + curl * 0.3), at(r0, a + half)], fill=col)

        k = S(TAU * t)
        flames(R * 0.6, R * (0.95 + 0.05 * k), 0.26, 0, rgba(RED), 0.2)
        flames(R * 0.6, R * (0.86 - 0.05 * k), 0.25, TAU / 24, rgba(ORANGE), 0.16)
        flames(R * 0.6, R * (0.79 + 0.04 * k), 0.2, 0.02, rgba(GOLD), 0.14)
        if back:  # nhin tu sau: chi con vanh lua, de lo lung chim
            hole = R * 0.56
            disc(R * 0.68, outline=rgba(AMBER), width=int(R * 0.1))
            disc(R * 0.69, outline=rgba(GOLD_L), width=ss)
            disc(hole + ss, outline=rgba(GOLD_D), width=ss * 2)
            px = img.load()
            for y in range(W):
                for x in range(W):
                    if (x + 0.5 - c) ** 2 + (y + 0.5 - c) ** 2 < hole * hole:
                        px[x, y] = (0, 0, 0, 0)
        else:
            for r, col in ((0.68, "#e8501c"), (0.645, "#ffb02a"), (0.55, "#ffcc3c"), (0.45, "#ffe060"), (0.33, "#ffee94"), (0.2, "#fffad0")):
                disc(R * r, fill=rgba(col))
            disc(R * 0.6, outline=rgba("#c4700c"), width=ss)
            disc(R * 0.49, outline=rgba("#c4700c"), width=ss)
            for i in range(24):  # rang cua trong dong
                a = -base + TAU * i / 24
                d.polygon([at(R * 0.5, a - 0.09), at(R * 0.59, a), at(R * 0.5, a + 0.09)], fill=rgba("#d8780c"))
            for i in range(12):
                q = at(R * 0.4, base + TAU * i / 12)
                d.ellipse([q[0] - ss * 1.4, q[1] - ss * 1.4, q[0] + ss * 1.4, q[1] + ss * 1.4], fill=rgba("#f8a01c"))
        out = img.resize((N, N), Image.BOX)
        out.putalpha(out.getchannel("A").point(lambda v: 0 if v < 100 else 255))
        return out
    art.animated = True
    return art


def dusk_art(N):
    def art(t):
        img = Image.new("RGBA", (N, N))
        d = ImageDraw.Draw(img)
        c, R = N / 2, N / 2 - 1
        for i in range(12):
            a = TAU * (i + t) / 12
            d.polygon([(c + R * 0.6 * C(a - 0.2), c + R * 0.6 * S(a - 0.2)), (c + R * 0.92 * C(a), c + R * 0.92 * S(a)),
                       (c + R * 0.6 * C(a + 0.2), c + R * 0.6 * S(a + 0.2))], fill=rgba("#8c3060"))
        for r, col in ((0.68, "#a83c50"), (0.6, "#d0584c"), (0.46, "#ec7c48"), (0.3, "#ffa850")):
            d.ellipse([c - R * r, c - R * r, c + R * r, c + R * r], fill=rgba(col))
        d.ellipse([c - R * 0.54, c - R * 0.54, c + R * 0.54, c + R * 0.54], outline=rgba("#ffb470"))
        return img
    art.animated = True
    return art


def two_sided(bone, c, w, h, front, back, glow=True):
    p._add(bone, c, (w, h, 0.02), (0, 0, 0), None, {"north": ("art", front), "south": ("art", back, "flip")}, glow)


SUN = (0, 13.6, 4.7)
p.bone("float_nhat", SUN, "root")
two_sided("float_nhat", SUN, 20.0, 20.0, sun_art(96), sun_art(96, True))
p.bone("float_hoang", SUN, "root")
two_sided("float_hoang", SUN, 17.0, 17.0, dusk_art(48), sun_art(48, True))


def rays(d, t, img):
    c = 47.5
    for i in range(24):
        a = TAU * (i + t * 2) / 24
        ln = 46 if i % 2 == 0 else 38
        d.polygon([(c + 24 * C(a - 0.06), c + 24 * S(a - 0.06)), (c + ln * C(a), c + ln * S(a)),
                   (c + 24 * C(a + 0.06), c + 24 * S(a + 0.06))], fill=rgba(GOLD_L if i % 2 == 0 else GOLD, 235))


p.bone("float_quang", SUN, "root")
p.plane("float_quang", (0, 13.6, 4.95), (27, 27), img_art(96, 96, rays, True), glow=True)


# ---------------- bien binh minh + goc dau Phu Tang ----------------
def sea(d, t, img):
    c = 39.5
    d.ellipse([3, 3, 76, 76], fill=(255, 150, 50, 120), outline=(255, 230, 130, 255), width=2)
    for i in range(3):
        r = 9 + 27 * ((t + i / 3) % 1)
        for a0 in range(0, 360, 45):
            d.arc([c - r, c - r, c + r, c + r], a0 + i * 15, a0 + i * 15 + 27, fill=(255, 240, 160, 255), width=2)
    d.ellipse([28, 28, 51, 51], fill=(255, 208, 80, 200))


p.plane("root", (0, 0.1, 0), (13.5, 13.5), img_art(80, 80, sea, True), facing="y", glow=True)
block("root", (0.5, 0.65, 0.35), (3.0, 1.1, 2.4), BARK, bark)
block("root", (-1.3, 0.45, -0.2), (1.8, 0.7, 1.1), BARK_D, bark)
block("root", (2.3, 0.4, 0.5), (1.6, 0.6, 1.0), BARK_D, bark)
block("root", (0.3, 1.7, 0.35), (1.9, 1.2, 1.7), BARK, bark)
block("root", (-0.15, 2.7, 0.25), (1.6, 1.1, 1.5), BARK, bark)
block("root", (0, 3.7, 0), (10.4, 1.4, 1.6), BARK, bark)
for s in (1, -1):
    block("root", (s * 5.9, 3.95, 0), (1.8, 1.1, 1.25), BARK, bark)
    block("root", (s * 7.2, 4.35, 0), (1.3, 0.8, 0.85), BARK, bark)
    block("root", (s * 8.0, 4.95, 0), (0.6, 0.9, 0.55), BARK_L, bark)


def leaf(flip, tilt=0, light="#74c044", dark="#3c8430"):
    """La dau: hinh tim, mep rang cua, gan la."""
    def fn(d, t, img):
        pts = [(12, 4), (16, 1), (19, 4), (19, 6), (22, 8), (21, 10), (23, 13), (20, 14), (20, 17), (16, 17),
               (13, 21), (11, 23), (9, 19), (6, 18), (6, 15), (2, 14), (4, 11), (2, 8), (5, 7), (5, 3), (9, 2)]
        d.polygon(pts, fill=rgba(light), outline=rgba("#1c4c20"))
        d.polygon([(12, 4), (16, 1), (19, 4), (19, 6), (22, 8), (21, 10), (23, 13), (20, 14), (20, 17), (16, 17), (11, 23)], fill=rgba(dark), outline=rgba("#1c4c20"))
        d.line([(12, 4), (11, 22)], fill=rgba("#c8ec80"))
        for y in (8, 12, 16):
            d.line([(12, y + 2), (6, y - 2)], fill=rgba("#c8ec80"))
            d.line([(12, y + 2), (18, y - 2)], fill=rgba("#a0d860"))
        out = img.rotate(tilt, resample=Image.NEAREST)
        img.paste(out.transpose(Image.FLIP_LEFT_RIGHT) if flip else out)
    return img_art(25, 25, fn)


for i, (x, y, z, sz, tl, fl) in enumerate((
        (7.0, 5.4, -0.55, 2.7, 70, False), (8.0, 3.6, 0.1, 2.5, -30, False), (5.6, 2.7, -0.85, 2.6, 10, False),
        (5.0, 5.0, 0.9, 2.3, 40, False))):
    for s in (1, -1):
        p.plane("root", (s * x, y + (0.2 if s < 0 else 0), z), (sz, sz), leaf(s > 0 if not fl else s < 0, tl))


def berry(d, t, img):
    d.line([(6, 0), (6, 4)], fill=rgba("#2c6428"), width=2)
    for x, y, col in ((4, 5, "#d02c4c"), (8, 5, "#8c1c58"), (2, 8, "#8c1c58"), (6, 8, "#d02c4c"), (10, 8, "#641448"),
                      (4, 11, "#641448"), (8, 11, "#a81c50"), (6, 14, "#8c1c58")):
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=rgba(col), outline=rgba("#340a28"))
        d.point((x - 1, y - 1), fill=rgba("#ffa0b4"))


bim = img_art(13, 17, berry)
for x, y in ((3.6, 2.3), (-3.6, 2.3), (6.8, 1.9)):
    p.plane("root", (x, y, -0.95), (1.5, 2.0), bim)

# ---------------- than chim ----------------
p.bone("bo", (0, 4.4, 0), "root")

# ba chan: trai, giua, phai — tach han nhau
for n, x, z in (("l", 2.45, 0.0), ("m", 0.0, -0.25), ("r", -2.45, 0.0)):
    b = p.bone(f"leg_{n}", (x, 8.0, z), "bo")
    block(b, (x, 7.45, z), (1.35, 1.3, 1.45), INK2, plume2)
    block(b, (x, 5.95, z), (0.8, 2.1, 0.85), AMBER, legskin)
    block(b, (x, 4.68, -0.3), (1.65, 0.5, 1.5), GOLD, footskin)
    for dx in (-0.6, 0.0, 0.6):
        block(b, (x + dx, 4.15 - (0.2 if dx == 0 else 0), -1.05), (0.42, 1.35, 0.45), GOLD, toe)

p.bone("than", (0, 8.0, 0), "bo")


def backf(d, t, W, H):
    scallops(d, W, H, INK, SHEEN, GOLD_D)
    cx, cy = W / 2, H * 0.45
    for i in range(8):
        a = TAU * i / 8
        d.polygon([(cx + 3 * C(a - 0.5), cy + 3 * S(a - 0.5)), (cx + 8 * C(a), cy + 8 * S(a)), (cx + 3 * C(a + 0.5), cy + 3 * S(a + 0.5))], fill=GOLD)
    d.ellipse([cx - 4, cy - 4, cx + 3, cy + 3], fill=AMBER, outline=GOLD_D)
    d.ellipse([cx - 2, cy - 2, cx + 1, cy + 1], fill=GOLD_L)


def breast(d, t, W, H):
    scallops(d, W, H, INK2, SHEEN, TEAL, 6, 3)


block("than", (0, 10.5, 0.2), (6.0, 4.4, 5.0), INK, plume)
block("than", (0, 10.55, 0.2), (4.8, 5.5, 4.2), INK, plume)
block("than", (0, 10.2, 0.4), (4.8, 4.2, 6.2), INK, plume, {"north": draw(19, 17, breast), "south": draw(19, 17, backf)})


def collar(d, t, img):
    """Vong co vang va boi mat troi."""
    d.line([(1, 1), (6, 6), (14, 10), (20, 11), (26, 10), (34, 6), (39, 1)], fill=rgba(GOLD_D), width=5, joint="curve")
    d.line([(1, 1), (6, 6), (14, 10), (20, 11), (26, 10), (34, 6), (39, 1)], fill=rgba(GOLD), width=3, joint="curve")
    for x, y in ((7, 6), (13, 9), (27, 9), (33, 6)):
        d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=rgba(RED))
    cx, cy = 20, 19
    for i in range(10):
        a = TAU * (i + t) / 10
        d.polygon([(cx + 5 * C(a - 0.35), cy + 5 * S(a - 0.35)), (cx + 10 * C(a), cy + 10 * S(a)), (cx + 5 * C(a + 0.35), cy + 5 * S(a + 0.35))], fill=rgba(AMBER), outline=rgba(GOLD_D))
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=rgba(GOLD), outline=rgba(GOLD_D))
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=rgba(RED), outline=rgba(GOLD_L))
    d.point((cx - 1, cy - 1), fill=rgba(GOLD_L))


p.plane("than", (0, 10.85, -2.77), (4.6, 3.45), img_art(40, 30, collar, True), glow=True)


def bellyfringe(d, t, img):
    for i, x in enumerate(range(0, 40, 5)):
        d.polygon([(x, 0), (x + 6, 0), (x + 3, 9 - i % 2 * 3)], fill=rgba(INK2), outline=rgba("#4a50a4"))
        d.point((x + 3, 7 - i % 2 * 3), fill=rgba(GOLD))


p.plane("than", (0, 8.0, -2.55), (5.4, 1.35), img_art(40, 10, bellyfringe))

# ---------------- duoi quat ----------------
p.bone("tail", (0, 9.6, 3.0), "than")
block("tail", (0, 9.3, 4.0), (3.4, 1.5, 2.2), INK2, plume2)
block("tail", (0, 8.6, 5.6), (2.8, 1.0, 2.0), INK2, wingfur)


def fan(top):
    def fn(d, t, img):
        root = (23, 2)
        for ang, ln in ((-138, 24), (-42, 24), (-122, 28), (-58, 28), (-106, 30), (-74, 30), (-90, 32)):
            feather(d, root, ang, ln, 4.2, NAVY, GOLD, GOLD, "#8c9ce8")
    return img_art(46, 36, fn)


p.plane("tail", (0, 8.45, 7.0), (7.6, 6.0), fan(True), facing="y")
p.plane("tail", (0, 6.9, 6.1), (7.0, 5.4), fan(False))


# ---------------- canh ----------------
def wing(mirror):
    """Canh xoe vien vang: long bay den cham dau vang, long giua, long phu; goc o canh trai."""
    def art(t):
        img = Image.new("RGBA", (66, 52))
        d = ImageDraw.Draw(img)
        root = (6, 22)
        for ang, ln in zip((-66, -51, -36, -22, -8, 6, 20, 34), (27, 33, 40, 48, 56, 59, 53, 40)):
            feather(d, root, ang, ln, 4.4, INK, GOLD, GOLD, "#7884d8")
        for ang, ln in zip((-56, -38, -18, 2, 20, 40), (21, 28, 36, 40, 35, 24)):
            feather(d, root, ang, ln, 3.9, NAVY, "#3c48a0", AMBER, "#8c9ce8")
        for ang, ln in zip((-40, -12, 16, 42), (17, 24, 24, 16)):
            feather(d, root, ang, ln, 3.5, INK2, TEAL, GOLD, GOLD_L)
        d.ellipse([1, 16, 13, 28], fill=GOLD, outline=GOLD_D)
        d.ellipse([4, 19, 10, 25], fill=RED, outline=GOLD_L)
        img = sweep(img, t, 4, 70)
        return ImageOps.mirror(img) if mirror else img
    art.animated = True
    return art


def primaries(mirror):
    """Nhin ngang: long canh xuoi ra sau, vien vang (goc o phia truoc-tren)."""
    def fn(d, t, img):
        root = (5, 7)
        for ang, ln in ((-50, 22), (-38, 30), (-27, 36), (-16, 38), (-6, 33)):
            feather(d, root, ang, ln, 3.8, NAVY, GOLD, GOLD, "#8c9ce8")
        for ang, ln in ((-42, 18), (-24, 23), (-8, 21)):
            feather(d, root, ang, ln, 3.3, INK2, TEAL, AMBER, GOLD_L)
        d.ellipse([1, 2, 10, 11], fill=rgba(GOLD), outline=rgba(GOLD_D))
        d.ellipse([3, 4, 8, 9], fill=rgba(RED))
        if mirror:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return img_art(42, 30, fn)


for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"wing_{n}", (s * 2.8, 12.0, 0.8), "than")
    block(b, (s * 3.35, 11.5, 0.4), (1.3, 2.7, 3.2), NAVY, wingfur)
    block(b, (s * 3.55, 10.1, 1.1), (0.9, 1.7, 3.0), NAVY, wingfur)
    p.plane(b, (s * 6.9, 11.4, 1.1), (10.0, 7.9), wing(s > 0))
    # ben +x nhin tu ngoai (mat east): truoc (-z) nam ben trai anh
    p.plane(b, (s * 4.2, 9.9, 2.0), (6.2, 4.4), primaries(s < 0), facing="x")

# ---------------- dau ----------------
p.bone("head", (0, 12.8, 0), "than")
FZ = -3.1


def face(d, t, W, H):
    scallops(d, W, H, INK, "#343070", INK2, 7, 4)
    cx = W / 2
    for s in (1, -1):
        ex, ey = cx + s * 9.3, 12
        d.ellipse([ex - 7.5, ey - 8, ex + 6.5, ey + 7], fill=GOLD_D)
        d.ellipse([ex - 6.5, ey - 7, ex + 5.5, ey + 6], fill=GOLD)
        d.ellipse([ex - 5.5, ey - 6, ex + 4.5, ey + 5], fill=INK)
        d.line([(ex + s * 6, ey - 3), (cx + s * 18, ey - 7)], fill=GOLD, width=2)
        d.line([(ex + s * 6, ey + 1), (cx + s * 18, ey - 1)], fill=AMBER)


def headside(front_left):
    def fn(d, t, W, H):
        scallops(d, W, H, INK, SHEEN, GOLD_D)
        a, b = (0, 1) if front_left else (W - 1, -1)
        d.line([(a, 7), (a + b * 8, 7), (a + b * 17, 3)], fill=GOLD, width=2)
        d.line([(a, 10), (a + b * 7, 11), (a + b * 13, 9)], fill=AMBER)
    return fn


def headback(d, t, W, H):
    scallops(d, W, H, INK, SHEEN, TEAL)
    cx = W // 2
    for dx, h in ((-6, 9), (0, 15), (6, 9)):
        d.polygon([(cx + dx - 3, 0), (cx + dx + 3, 0), (cx + dx + 1, h - 4), (cx + dx, h)], fill=GOLD, outline=GOLD_D)


# mat truoc khoi chinh 6.0 x 4.6 (36 x 28 px)
block("head", (0, 15.2, -0.6), (6.0, 4.6, 5.0), INK, plume,
      {"north": draw(36, 28, face), "east": draw(20, 18, headside(True)), "west": draw(20, 18, headside(False))})
block("head", (0, 15.35, -0.6), (4.8, 5.3, 4.4), INK, plume)
block("head", (0, 14.7, -0.45), (6.7, 3.2, 3.9), INK, plume, {"east": draw(16, 13, headside(True)), "west": draw(16, 13, headside(False))})
block("head", (0, 15.2, 1.85), (4.8, 4.0, 0.9), INK, plume, {"south": draw(19, 16, headback)})


def ruff(flip):
    """Chum long ma nhon chia ra ngoai."""
    def fn(d, t, img):
        sw = S(TAU * t)
        for pts in (((12, 2), (1, 3 + sw), (12, 9)), ((12, 7), (0, 12 + sw), (12, 14)), ((12, 12), (3, 20 + sw), (12, 18))):
            d.polygon(pts, fill=rgba(INK), outline=rgba("#4a50a4"))
            d.point(pts[1], fill=rgba(GOLD))
            d.line([pts[1], (11, (pts[0][1] + pts[2][1]) // 2)], fill=rgba(GOLD_D))
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return img_art(13, 22, fn, True)


for s in (1, -1):
    p.plane("head", (s * 3.95, 13.9, -1.6), (2.0, 3.3), ruff(s > 0))


def crest_side(flip):
    def fn(d, t, img):
        sw = 1.5 * S(TAU * t)
        for ang, ln, root in ((62, 17, (6, 25)), (40, 27, (9, 26)), (19, 29, (12, 27))):
            feather(d, root, ang + sw * 2, ln, 3.6, INK, GOLD, GOLD_D, AMBER)
        if flip:
            img.paste(img.transpose(Image.FLIP_LEFT_RIGHT))
    return img_art(42, 30, fn, True)


# mao nhin ngang: quet ra sau
p.plane("head", (0, 19.1, 0.3), (5.6, 4.0), crest_side(False), facing="x")


def crest_front(d, t, img):
    sw = 1.5 * S(TAU * t)
    for ang, ln in ((148, 14), (32, 14), (122, 18), (58, 18), (90, 23)):
        feather(d, (20, 25), ang + sw * 2, ln, 3.4, INK, GOLD, GOLD_D, AMBER)


p.plane("head", (0, 19.2, -1.0), (5.6, 3.9), img_art(40, 28, crest_front, True))


def diadem(d, t, img):
    cx, cy = 7.5, 7.5
    for i in range(8):
        a = TAU * (i + t * 2) / 8
        d.polygon([(cx + 3 * C(a - 0.45), cy + 3 * S(a - 0.45)), (cx + 7.5 * C(a), cy + 7.5 * S(a)), (cx + 3 * C(a + 0.45), cy + 3 * S(a + 0.45))], fill=rgba(GOLD))
    d.ellipse([3, 3, 12, 12], fill=rgba(AMBER), outline=rgba(GOLD_L))
    d.ellipse([6, 6, 9, 9], fill=rgba("#fffbe0"))


p.plane("head", (0, 17.35, FZ - 0.08), (1.9, 1.9), img_art(16, 16, diadem, True), glow=True)


# mo qua: day, nhon, khoam xuong
def beakf(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.line([(0, 0), (W, 0)], fill=GOLD_L)
    d.line([(W // 2, 0), (W // 2, max(0, H - 3))], fill=GOLD_L)
    d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)


def beakside(front_left):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=GOLD)
        d.line([(0, 0), (W, 0)], fill=GOLD_L)
        d.line([(0, H - 1), (W, H - 1)], fill=GOLD_D)
        x = W - 2 if front_left else 1
        d.point((x, 1), fill="#5c2c08")
    return fn


block("head", (0, 14.0, -3.7), (2.1, 1.15, 1.3), GOLD, beakf, {"east": draw(5, 5, beakside(True)), "west": draw(5, 5, beakside(False))})
block("head", (0, 13.9, -4.75), (1.45, 0.95, 1.0), GOLD, beakf)
block("head", (0, 13.65, -5.5), (0.8, 0.9, 0.6), AMBER, footskin)
block("head", (0, 13.22, -5.65), (0.36, 0.45, 0.36), GOLD_D, footskin)


def lower(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#e07a14")
    d.line([(0, 0), (W, 0)], fill="#6c2c08")


p.bone("jaw", (0, 13.2, -3.1), "head")
block("jaw", (0, 13.15, -3.7), (1.65, 0.5, 1.3), AMBER, lower)
block("jaw", (0, 13.15, -4.65), (1.0, 0.45, 0.7), AMBER, lower)
block("jaw", (0, 13.42, -3.6), (0.9, 0.2, 1.0), RED, lambda d, t, W, H: d.rectangle([0, 0, W, H], fill="#ff5868"))

for s, n in ((1, "l"), (-1, "r")):
    c = (s * 1.55, 15.55, FZ - 0.06)
    p.bone(f"eye_{n}", c, "head")
    p.plane(f"eye_{n}", c, (1.8, 1.95), eye("#e05800", "#ffd830", "#4c2000"), glow=True)
    p.bone(f"lid_{n}", c, "head")
    p.plane(f"lid_{n}", (c[0], c[1], FZ - 0.1), (1.8, 1.95), lid(GOLD_L), glow=True)


def blush(d, t, img):
    d.ellipse([0, 0, 8, 4], fill=(255, 110, 70, 235))
    for x in (2, 4, 6):
        d.line([(x, 1), (x - 1, 3)], fill=(255, 200, 150, 255))


bl = img_art(9, 5, blush)
for s in (1, -1):
    p.plane("head", (s * 2.3, 13.85, FZ - 0.05), (1.2, 0.7), bl)


# ---------------- hieu ung ----------------
def heart(d, t, img):
    for x, y, rows in ((0, 5, (".##.##.", "#oo####", "#######", ".#####.", "..###..", "...#...")), (10, 0, (".#.#.", "#o###", "#####", ".###.", "..#.."))):
        dy = round(S(TAU * (t * 2 + x / 16)))
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != "." and 0 <= y + j + dy < 14:
                    img.putpixel((x + k, y + j + dy), (255, 244, 200, 255) if ch == "o" else (255, 80, 72, 255))


def zzz(d, t, img):
    for i, (x, y, s) in enumerate(((1, 11, 5), (7, 6, 4), (12, 1, 3))):
        dy = round(S(TAU * (t + i / 3)))
        for off, col in ((1, (60, 24, 60, 255)), (0, (255, 232, 170, 255))):
            d.line([(x + off, y + dy + off), (x + s + off, y + dy + off), (x + off, y + s + dy + off), (x + s + off, y + s + dy + off)], fill=col)


def caw(d, t, img):
    k = int(t * 8) % 2
    for i, r in enumerate((5, 9, 13)):
        d.arc([14 - r, 8 - r + k, 14 + r, 8 + r + k], 140, 220, fill=rgba(GOLD_D), width=3)
        d.arc([14 - r, 8 - r + k, 14 + r, 8 + r + k], 142, 218, fill=rgba(GOLD_L if i != k else GOLD), width=1)


def mini_sun(d, t, img):
    for i in range(8):
        a = TAU * (i + t * 2) / 8
        d.polygon([(8 + 4.5 * C(a - 0.4), 8 + 4.5 * S(a - 0.4)), (8 + 8 * C(a), 8 + 8 * S(a)), (8 + 4.5 * C(a + 0.4), 8 + 4.5 * S(a + 0.4))], fill=rgba(ORANGE))
    d.ellipse([3, 3, 13, 13], fill=rgba(GOLD), outline=rgba(AMBER))
    d.ellipse([5, 5, 10, 10], fill=rgba(GOLD_L))
    for x in (6, 10):
        d.point((x, 8), fill=rgba("#7c3000"))
    d.point((8, 10), fill=rgba("#c45010"))


def gfeather(d, t, img):
    feather(d, (2, 17), 55 + 18 * S(TAU * t), 17, 3.6, GOLD, AMBER, GOLD_D, "#fffbe0")


p.bone("float_tim", (6.6, 18.0, -3), "root")
p.plane("float_tim", (6.6, 18.0, -3), (3.8, 3.3), img_art(16, 14, heart, True), glow=True)
p.bone("float_zz", (-5.8, 18.0, -3), "root")
p.plane("float_zz", (-5.8, 18.0, -3), (4.2, 4.2), img_art(18, 18, zzz, True), glow=True)
p.bone("float_keu", (5.0, 13.6, -4.6), "root")
p.plane("float_keu", (5.0, 13.6, -4.6), (2.4, 3.0), img_art(14, 18, caw, True), glow=True)

# chin mat troi con (cung Kim O thanh muoi mat troi trong truyen Phu Tang): hien khi vui
ms = img_art(17, 17, mini_sun, True)
SUNS = []
for i in range(9):
    a = math.radians(-24 + i * 28.5)
    c = (11.4 * C(a), 11.8 + 10.2 * S(a), -0.6)
    b = p.bone(f"float_con{i}", c, "root")
    p.plane(b, c, (2.3, 2.3), ms, glow=True)
    SUNS.append(b)

# long vu vang roi
gf = img_art(20, 20, gfeather, True)
FEATH = ((7.8, 15.0, -2.6), (-8.2, 12.0, -2.0), (6.2, 8.0, -3.4))
for i, c in enumerate(FEATH):
    b = p.bone(f"float_long{i}", c, "root")
    p.plane(b, c, (2.2, 2.2), gf, glow=True)

# dom nang boc len quanh canh
DOM = ((8.6, 5.6, -1.4), (-8.8, 6.8, -0.6), (7.0, 16.6, 0.6), (-7.4, 16.0, -1.4), (4.6, 1.6, -3.4), (-5.2, 2.6, -2.8))
for i, c in enumerate(DOM):
    b = p.bone(f"float_dom{i}", c, "root")
    p.plane(b, c, (1.4, 1.4), twinkle(("#fff2a8", "#ffc638", "#ff9a40")[i % 3]), glow=True)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE, SHOW = (0.01, 0.01, 0.01), (1, 1, 1)


def pop(a, b):
    return lambda k: (max(0.01, min(1.0, (k - a) / 0.07, (b - k) / 0.07)),) * 3


def win(k, a, b):
    return max(0.0, min(1.0, (k - a) / 0.08, (b - k) / 0.08))


BONES = ("root", "bo", "than", "body", "head", "tail", "jaw", "leg_l", "leg_m", "leg_r", "wing_l", "wing_r")
HIDDEN = ["float_hoang", "float_quang", "float_tim", "float_zz", "float_keu"] + SUNS


def wings(anim, fn):
    """fn(k) = goc nang canh (do); duong = nang len."""
    p.animate(anim, "wing_l", "rotation", lambda k: (0, 0, fn(k)))
    p.animate(anim, "wing_r", "rotation", lambda k: (0, 0, -fn(k)))


def blink(anim, on, eyes=("l", "r")):
    for n in ("l", "r"):
        o = on if n in eyes else (lambda k: False)
        p.animate(anim, f"eye_{n}", "scale", lambda k, o=o: HIDE if o(k) else SHOW)
        p.animate(anim, f"lid_{n}", "scale", lambda k, o=o: SHOW if o(k) else HIDE)


def jaw(anim, on):
    p.animate(anim, "jaw", "position", lambda k: (0, -0.6 if on(k) else 0, 0))


def motes(anim, speed, height=2.6):
    for i in range(len(DOM)):
        f = lambda k, ph=(i * 0.618) % 1: (k * speed + ph) % 1
        p.animate(anim, f"float_dom{i}", "position", lambda k, f=f: (0, height * f(k), 0))
        p.animate(anim, f"float_dom{i}", "scale", lambda k, f=f: (max(0.01, S(math.pi * f(k))),) * 3)


def feathers(anim, speed):
    for i in range(3):
        f = lambda k, ph=i / 3: (k * speed + ph) % 1
        p.animate(anim, f"float_long{i}", "position", lambda k, f=f, i=i: (0.8 * S(TAU * f(k) + i), 2.0 - 5.0 * f(k), 0))
        p.animate(anim, f"float_long{i}", "scale", lambda k, f=f: (max(0.01, min(1.0, 3 * S(math.pi * f(k)))),) * 3)


for anim in ("idle", "fly", "happy", "greet", "sleep"):
    for b in BONES:
        p.animate(anim, b, "rotation", still)
        p.animate(anim, b, "position", still)
    for name in HIDDEN:
        p.animate(anim, name, "position", still)
        p.animate(anim, name, "scale", lambda k: HIDE)
    p.animate(anim, "than", "position", lambda k: (0, 0.22 * S(TAU * 2 * k), 0))
    p.animate(anim, "float_nhat", "position", lambda k: (0, 0.3 * S(TAU * k), 0))
    p.animate(anim, "float_nhat", "scale", lambda k: SHOW)

# cho: canh xoe ha, giua chu ky vuon canh cao va keu "qua" mot tieng
stretch = lambda k: 0.34 < k < 0.66
wings("idle", lambda k: 0 if stretch(k) else -22.5 if (0.28 < k <= 0.34 or 0.66 <= k < 0.72) else -22.5)
p.animate("idle", "wing_l", "rotation", lambda k: (0, 0, 22.5 if stretch(k) else -22.5))
p.animate("idle", "wing_r", "rotation", lambda k: (0, 0, -22.5 if stretch(k) else 22.5))
p.animate("idle", "head", "position", lambda k: (0, 0.3 * win(k, 0.34, 0.66), 0))
jaw("idle", lambda k: 0.46 < k < 0.6)
p.animate("idle", "float_keu", "scale", pop(0.45, 0.63))
p.animate("idle", "float_nhat", "scale", lambda k: (1 + 0.04 * S(TAU * 2 * k),) * 3)
blink("idle", lambda k: 0.16 < k < 0.19 or 0.84 < k < 0.87)
motes("idle", 1)
feathers("idle", 1)

# bay: roi canh, chui nguoi, vo canh manh, ba chan thu ve sau
p.animate("fly", "root", "position", lambda k: (0, 0.8 + 0.7 * S(TAU * k), 0))
p.animate("fly", "bo", "position", lambda k: (0, 1.8 + 0.6 * S(TAU * k + 1.2), 0))
p.animate("fly", "than", "rotation", lambda k: (22.5, 0, 0))
wings("fly", lambda k: (22.5, 45, 22.5, 0, -22.5, -45, -22.5, 0)[int(k * 16) % 8])
for n in ("l", "m", "r"):
    p.animate("fly", f"leg_{n}", "rotation", lambda k: (22.5, 0, 0))
    p.animate("fly", f"leg_{n}", "position", lambda k: (0, -0.1, 0.5))
p.animate("fly", "tail", "position", lambda k: (0, 0.3 * S(TAU * 2 * k), 0))
blink("fly", lambda k: False)
jaw("fly", lambda k: 0.55 < k < 0.8)
motes("fly", 2, 3.5)
feathers("fly", 1)

# vui: nhay khoi canh xoay mot vong, vo canh, mat troi boc tia, chin mat troi con hien ra
air = lambda k: S(math.pi * min(1.0, max(0.0, (k - 0.08) / 0.84)))
p.animate("happy", "bo", "position", lambda k: (0, 3.0 * air(k), 0))
p.animate("happy", "bo", "rotation", lambda k: (0, 360 * min(1.0, max(0.0, (k - 0.2) / 0.5)), 0))
wings("happy", lambda k: (45 if int(k * 10) % 2 else 0) if 0.08 < k < 0.92 else -22.5)
p.animate("happy", "float_nhat", "position", lambda k: (0, 2.0 * air(k), 0))
p.animate("happy", "float_nhat", "scale", lambda k: (1 + 0.16 * air(k),) * 3)
p.animate("happy", "float_quang", "scale", pop(0.12, 0.94))
p.animate("happy", "float_quang", "position", lambda k: (0, 2.0 * air(k), 0))
for i, b in enumerate(SUNS):
    p.animate("happy", b, "scale", pop(0.14 + 0.045 * min(i, 8 - i), 0.95))
    p.animate("happy", b, "position", lambda k, i=i: (0, 0.5 * S(TAU * (2 * k + i / 9)), 0))
blink("happy", lambda k: 0.2 < k < 0.82)
jaw("happy", lambda k: 0.12 < k < 0.9)
motes("happy", 3, 4.0)
feathers("happy", 2)

# chao: cui dau, nang chan giua len vay, nhay mot mat, canh ben vay
bow = lambda k: 0.08 < k < 0.28
wave = lambda k: 0.36 < k < 0.9
p.animate("greet", "than", "rotation", lambda k: (22.5 if bow(k) else 0, 0, 0))
p.animate("greet", "leg_m", "rotation", lambda k: ((-67.5 if int(k * 14) % 2 else -45) if wave(k) else 0, 0, 0))
p.animate("greet", "leg_m", "position", lambda k: (0, 0.4, -0.5) if wave(k) else (0, 0, 0))
p.animate("greet", "wing_l", "rotation", lambda k: (0, 0, (45 if int(k * 10) % 2 else 22.5) if wave(k) else 22.5 if bow(k) else -22.5))
p.animate("greet", "wing_r", "rotation", lambda k: (0, 0, -22.5 if bow(k) else 22.5))
blink("greet", bow)
for n in ("eye", "lid"):
    p.animate("greet", f"{n}_l", "scale", lambda k, n=n: (SHOW if n == "lid" else HIDE) if bow(k) or 0.5 < k < 0.78 else (HIDE if n == "lid" else SHOW))
jaw("greet", lambda k: 0.4 < k < 0.56 or 0.64 < k < 0.8)
p.animate("greet", "float_keu", "scale", pop(0.38, 0.66))
p.animate("greet", "float_tim", "scale", pop(0.6, 0.96))
motes("greet", 2)
feathers("greet", 1)

# ngu: hoang hon, mat troi lan thap, chim xep canh rut co
p.animate("sleep", "than", "position", lambda k: (0, -1.1 + 0.15 * S(TAU * k), 0))
p.animate("sleep", "head", "position", lambda k: (-0.3, -0.7 + 0.1 * S(TAU * k - 0.8), -0.2))
wings("sleep", lambda k: -45)
p.animate("sleep", "float_nhat", "scale", lambda k: HIDE)
p.animate("sleep", "float_hoang", "scale", lambda k: SHOW)
p.animate("sleep", "float_hoang", "position", lambda k: (0, -2.4 + 0.25 * S(TAU * k), 0))
p.animate("sleep", "float_zz", "scale", lambda k: SHOW)
p.animate("sleep", "float_zz", "position", lambda k: (0, 0.5 * S(TAU * k), 0))
blink("sleep", lambda k: True)
jaw("sleep", lambda k: False)
motes("sleep", 0.5 if False else 1, 1.4)
for i in range(3):
    p.animate("sleep", f"float_long{i}", "scale", lambda k: HIDE)

p.spawn_style, p.despawn_style = "rise", "ascend"
p.save()

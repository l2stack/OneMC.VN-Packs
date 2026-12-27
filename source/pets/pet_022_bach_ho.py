"""Bach Ho Kim Phong (huyen thoai): ho trang giap vang, canh gio, kim luan bay quanh, loc xoay duoi chan."""
import math
from PIL import Image, ImageDraw, ImageOps
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, flame, twinkle, moving
from fx import rising

p = Pet(22, "bach_ho", "Bach Ho Kim Phong", "[huyen thoai] thu",
        "Ho trang van den an vuong, giap vang ngoc lam, nanh va rau, duoi khoanh den chop lua vang, canh gio, kim luan bay, loc duoi chan")

WHITE, SHADE, LIGHT = "#f6f4ee", "#d3d0d8", "#ffffff"
STRIPE, STRIPE_L, INK = "#2e2a38", "#565064", "#1a1620"
GOLD, GOLD_D, GOLD_L, BLUE, BLUE_L = "#f2c350", "#9c6c1c", "#fff0ac", "#3aa8f0", "#c4ecff"
PINK, PINK_D, CREAM, RED = "#ffa8b4", "#d8687e", "#fff3dc", "#c83848"


# ---------------- long ----------------
def fur(d, W, H, base=WHITE):
    d.rectangle([0, 0, W, H], fill=base)
    for i in range(W * H // 22):
        x, y = (i * i * 7 + i * 17 + 3) % W, (i * 5 + i // 3 * 7 + 1) % H
        d.line([(x, y), (x, y + 1)], fill=SHADE if i % 3 == 0 else LIGHT)


def stripe(d, x, y, dx, dy, w):
    """Van nhon: goc rong w tai (x, y), mui o (x+dx, y+dy)."""
    n = math.hypot(dx, dy) or 1
    px, py = -dy / n * w / 2, dx / n * w / 2
    d.polygon([(x + px, y + py), (x + dx * 0.55 + px * 0.8, y + dy * 0.55 + py * 0.8), (x + dx, y + dy),
               (x + dx * 0.5 - px * 0.3, y + dy * 0.5 - py * 0.3), (x - px, y - py)], fill=STRIPE)


def white(d, t, W, H):
    fur(d, W, H)


def side(d, t, W, H):
    fur(d, W, H)
    for i, u in enumerate((0.16, 0.42, 0.68, 0.9)):
        stripe(d, W * u, 0, -W * 0.06 if i % 2 else W * 0.05, H * (0.68 if i % 2 else 0.55), 5)
        if i % 2 == 0:
            stripe(d, W * u + 5, H - 1, -2, -H * 0.3, 3)
    d.rectangle([0, H - 3, W, H], fill=CREAM)


def back(d, t, W, H):
    fur(d, W, H)
    for i, v in enumerate((0.12, 0.34, 0.58, 0.82)):
        y = H * v
        stripe(d, 0, y, W * 0.42, 2 if i % 2 else -2, 5)
        stripe(d, W - 1, y + 2, -W * 0.42, -2 if i % 2 else 2, 5)


def rear(d, t, W, H):
    fur(d, W, H)
    for v in (0.3, 0.62):
        stripe(d, 0, H * v, W * 0.36, 3, 4)
        stripe(d, W - 1, H * v, -W * 0.36, 3, 4)


def face(d, t, W, H):
    fur(d, W, H)
    cx = W // 2
    for y, half in ((2, 5), (5, 4), (8, 6)):                                        # an "vuong"
        d.rectangle([cx - half, y, cx + half - 1, y + 1], fill=STRIPE)
    d.rectangle([cx - 1, 2, cx, 9], fill=STRIPE)
    for x0, s in ((0, 1), (W - 1, -1)):
        stripe(d, x0 + 7 * s, 0, 2 * s, 9, 3)
        stripe(d, x0, 9, 8 * s, 1, 4)
        stripe(d, x0, 19, 7 * s, -1, 4)
        stripe(d, x0, 25, 6 * s, -3, 3)
        d.ellipse([cx - s * 14 - 2, 19, cx - s * 14 + 1, 21], fill="#ffbcc6")
    for x0, x1 in ((5, 13), (W - 6, W - 14)):                                       # may nhiu oai ve
        d.line([(x0, 8), (x1, 10)], fill=GOLD, width=2)


def head_side(flip):
    def fn(d, t, W, H):
        fur(d, W, H)
        def X(u):
            return u * W if not flip else W - 1 - u * W
        s = -1 if flip else 1
        for u, v, du, dv in ((0.98, 0.18, -0.55, 0.06), (0.98, 0.46, -0.48, 0.02), (0.98, 0.72, -0.42, -0.08), (0.45, 0.0, -0.06, 0.34)):
            stripe(d, X(u), H * v, du * W * s, dv * H, 4)
    return fn


def muzzle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=CREAM)
    cx = W // 2
    d.polygon([(cx - 4, 1), (cx + 3, 1), (cx + 1, 4), (cx - 2, 4)], fill=PINK_D, outline=INK)
    d.point((cx - 2, 2), fill=PINK)
    d.line([(cx - 1, 4), (cx - 1, 6)], fill=INK)
    d.line([(cx - 6, 7), (cx - 4, 8), (cx - 1, 6), (cx + 2, 8), (cx + 4, 7)], fill=INK)
    for x in (2, 4, W - 3, W - 5):
        d.point((x, 4), fill=SHADE)
        d.point((x, 6), fill=SHADE)


def mouth(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#7c1f34")
    d.ellipse([W * 0.2, H * 0.3, W * 0.8, H * 1.2], fill="#f07088")


def paw(d, t, W, H):
    fur(d, W, H)
    for x in (W // 3, 2 * W // 3):
        d.line([(x, H // 3), (x, H)], fill=STRIPE_L)


def leg(d, t, W, H):
    fur(d, W, H)
    stripe(d, 0, H * 0.22, W * 0.62, 2, 3)
    stripe(d, W - 1, H * 0.45, -W * 0.45, 1, 2)


def whisker(mirror):
    def art(t):
        img = Image.new("RGBA", (16, 12))
        d = ImageDraw.Draw(img)
        for i, (y0, y1) in enumerate(((3, 0), (5, 5), (7, 11))):
            dy = round(S(TAU * (t + i * 0.3)))
            d.line([(0, y0), (7, (y0 + y1) // 2 - 1), (15, y1 + dy)], fill=(255, 255, 255, 255))
        return ImageOps.mirror(img) if mirror else img
    return moving(art)


def saddle(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=GOLD)
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD_D, width=2)
    cx, cy = W // 2, H // 2
    for r, col in ((8, GOLD_D), (6, GOLD_L)):
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], outline=col)
    g = 0.5 + 0.5 * S(TAU * t)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=BLUE, outline=GOLD_D)
    d.point((cx - 1, cy - 1), fill=(int(196 + 59 * g), 250, 255, 255))
    for x, y in ((3, 3), (W - 5, 3), (3, H - 5), (W - 5, H - 5)):
        d.rectangle([x, y, x + 1, y + 1], fill=BLUE_L)


def wind_wing(mirror):
    """Canh gio: ba dai cuon xoan trang-lam vien vang, anh sang chay doc."""
    def art(t):
        ss = 2
        W, H = 44, 34
        img = Image.new("RGBA", (W * ss, H * ss))
        d = ImageDraw.Draw(img)
        for i, (x1, y1, r) in enumerate(((40, 7, 6), (38, 18, 5), (30, 27, 4))):
            pts = []
            for k in range(25):
                s = k / 24
                pts.append(((2 + (x1 - 2 - r) * s) * ss, (22 + (y1 - r - 22) * s ** 0.7 + 1.2 * S(TAU * (s - t) + i)) * ss))
            ex, ey = pts[-1][0] / ss, pts[-1][1] / ss
            for k in range(1, 19):
                a = -math.pi / 2 + TAU * 0.85 * k / 18
                rr = r * (1 - 0.55 * k / 18)
                pts.append(((ex + rr * math.cos(a)) * ss, (ey + r + rr * S(a)) * ss))
            for j in range(len(pts) - 1):
                s = j / len(pts)
                w = max(2, int((5.5 - i) * ss * (0.35 + S(math.pi * min(1, s * 0.9 + 0.1)))))
                d.line(pts[j:j + 2], fill=GOLD, width=w + ss)
                d.ellipse([pts[j][0] - w / 2, pts[j][1] - w / 2, pts[j][0] + w / 2, pts[j][1] + w / 2], fill=GOLD)
            for j in range(len(pts) - 1):
                s = j / len(pts)
                w = max(1, int((4.3 - i) * ss * (0.3 + S(math.pi * min(1, s * 0.9 + 0.1)))))
                glint = (s - t * 1.5) % 0.5 < 0.08
                col = (255, 255, 255, 255) if glint else (190, 232, 255, 235) if i % 2 else (232, 248, 255, 245)
                d.line(pts[j:j + 2], fill=col, width=w)
                d.ellipse([pts[j][0] - w / 2, pts[j][1] - w / 2, pts[j][0] + w / 2, pts[j][1] + w / 2], fill=col)
        img = img.resize((W, H), Image.BOX)
        img.putalpha(img.getchannel("A").point(lambda v: 0 if v < 60 else v))
        return ImageOps.mirror(img) if mirror else img
    return moving(art)


def chakram(t):
    """Kim luan: vong vang sau luoi cong, xoay."""
    ss, size = 3, 24
    W = size * ss
    img = Image.new("RGBA", (W, W))
    d = ImageDraw.Draw(img)
    c = W / 2

    def P(r, a):
        return (c + r * math.cos(a), c + r * S(a))

    for i in range(6):
        a = TAU * (i + t * 2) / 6
        d.polygon([P(c * 0.6, a - 0.25), P(c * 0.99, a + 0.55), P(c * 0.82, a + 0.1), P(c * 0.62, a + 0.45)],
                  fill=(255, 240, 172, 255), outline=(156, 108, 28, 255))
    d.ellipse([c * 0.32, c * 0.32, c * 1.68, c * 1.68], outline=(242, 195, 80, 255), width=ss * 3)
    d.ellipse([c * 0.54, c * 0.54, c * 1.46, c * 1.46], outline=(58, 168, 240, 230), width=ss)
    d.ellipse([c - ss * 2, c - ss * 2, c + ss * 2, c + ss * 2], fill=(196, 236, 255, 255))
    for i in range(3):
        a = TAU * (i - t) / 3
        d.line([P(ss * 2, a), P(c * 0.42, a)], fill=(242, 195, 80, 255), width=ss)
    out = img.resize((size, size), Image.LANCZOS)
    out.putalpha(out.getchannel("A").point(lambda v: 0 if v < 50 else v))
    return out


chakram.animated = True


def vortex(t):
    """Loc xoay duoi chan."""
    ss, size = 3, 56
    W = size * ss
    img = Image.new("RGBA", (W, W))
    d = ImageDraw.Draw(img)
    c, R = W / 2, W / 2 - ss
    d.ellipse([c - R, c - R, c + R, c + R], fill=(200, 236, 255, 40))
    for arm in range(5):
        pts = []
        for k in range(30):
            s = k / 29
            a = TAU * (arm / 5 + t / 5 * 1) + s * 3.4
            r = R * (0.16 + 0.8 * s)
            pts.append((c + r * math.cos(a), c + r * S(a)))
        for j in range(29):
            s = j / 29
            col = (255, 255, 255, int(250 - 90 * s)) if arm % 2 else (242, 200, 90, int(250 - 90 * s))
            d.line(pts[j:j + 2], fill=col, width=max(ss, int((1 - s) * ss * 4)))
    d.ellipse([c - R, c - R, c + R, c + R], outline=(150, 215, 255, 220), width=ss)
    out = img.resize((size, size), Image.LANCZOS)
    out.putalpha(out.getchannel("A").point(lambda v: 0 if v < 30 else v))
    return out


vortex.animated = True

# ---------------- than ----------------
p.groups["body"]["origin"] = [0, 8, 1]
sd = draw(36, 26, side)
p.box("body", (0, 9, 1), (7.4, 6.4, 9), WHITE, art={"east": sd, "west": sd, "up": draw(30, 36, back), "south": draw(30, 26, rear),
                                                "north": draw(30, 26, white), "down": draw(30, 36, white)})
p.box("body", (0, 9.2, 3.2), (8.2, 5.4, 3.8), WHITE, art={"east": draw(16, 22, side), "west": draw(16, 22, side),
                                                     "up": draw(33, 16, back), "south": draw(33, 22, rear)})       # mong no
p.box("body", (0, 8.3, -3.8), (5.6, 3.6, 1.2), CREAM, mat="fur")                                                  # long uc
for x, y, rz in ((-1.6, 6.3, -22.5), (0, 5.9, 45), (1.6, 6.3, 22.5)):
    p.box("body", (x, y, -4), (1.3, 1.3, 0.9), CREAM, mat="fur", rot=(0, 0, rz))
# vong co vang + ngoc lam
p.box("body", (0, 9.75, -4.3), (8.2, 0.9, 0.9), GOLD, mat="gold")
p.box("body", (0, 9, -4.75), (1.9, 1.9, 0.5), GOLD_L, mat="gold", rot=(0, 0, 45))
p.box("body", (0, 9, -5.1), (1.05, 1.05, 0.4), BLUE, mat="crystal", rot=(0, 0, 45), glow=True)
for s in (1, -1):
    p.box("body", (s * 4, 9.75, -1.9), (0.7, 0.9, 4.2), GOLD, mat="gold")
    # giap vai
    p.box("body", (s * 4.25, 11.7, -1.2), (1.2, 1.4, 3.6), GOLD, mat="gold")
    p.box("body", (s * 4.6, 10.5, -1.2), (0.8, 1.4, 3), GOLD_D, mat="gold", rot=(0, 0, s * 22.5))
    p.box("body", (s * 4.95, 11.8, -1.2), (0.45, 0.9, 1.2), BLUE, mat="crystal", glow=True)
    p.box("body", (s * 4.3, 12.9, -1.9), (0.8, 1.6, 0.8), GOLD_L, mat="gold", rot=(0, 0, -s * 22.5))
    p.box("body", (s * 4.3, 12.8, -0.2), (0.7, 1.3, 0.7), GOLD_L, mat="gold", rot=(0, 0, -s * 45))
# yen giap + gai lung
sad = draw(22, 22, saddle, animated=True)
p.box("body", (0, 12.4, 1), (5.4, 0.7, 5), GOLD, art={"up": sad})
for s in (1, -1):
    p.box("body", (s * 3.85, 11.2, 1), (0.45, 2.4, 3.4), RED, mat="cloth")
    p.box("body", (s * 3.95, 10, 1), (0.5, 0.5, 3.6), GOLD, mat="gold")
    p.box("body", (s * 4.15, 9.4, 1), (0.35, 0.8, 0.8), BLUE, mat="crystal", rot=(45, 0, 0), glow=True)
for i, (z, h) in enumerate(((0, 1.8), (1.8, 2.3), (3.6, 1.8))):
    p.box("body", (0, 13.1 + h / 4, z + 0.4), (0.55, h, 1), GOLD_L, mat="metal", rot=(45, 0, 0))

# ---------------- dau ----------------
p.bone("head", (0, 11, -3), "body")
hw = draw(26, 30, head_side(False))
p.box("head", (0, 13.6, -5), (9, 7.6, 6.6), WHITE, art={"north": draw(36, 30, face), "east": draw(26, 30, head_side(False)),
                                                    "west": draw(26, 30, head_side(True)), "up": draw(36, 26, back),
                                                    "south": draw(36, 30, rear)})
for s in (1, -1):                                                                       # tum long ma
    for y, z, ln, rz in ((12.6, -5.6, 1.5, 22.5), (11.3, -5.2, 2, -22.5), (13.8, -4.4, 1, 45)):
        p.box("head", (s * (4.4 + ln / 2), y, z), (ln, 0.9, 1.6), WHITE, mat="fur", rot=(0, 0, s * rz))
    p.box("head", (s * 5, 11.9, -4.9), (1.1, 1, 1.3), STRIPE, mat="fur", rot=(0, 0, s * 45))
p.box("head", (0, 11.65, -8.6), (4.8, 2.5, 1.2), CREAM, art={"north": draw(19, 10, muzzle), "up": draw(19, 5, white)})
p.box("head", (0, 12.95, -8.9), (1.5, 0.7, 0.6), PINK_D)
for s in (1, -1):
    p.box("head", (s * 1.45, 10.1, -8.95), (0.5, 0.95, 0.45), LIGHT)                     # nanh
    wk = p.bone(f"anten_rau{'l' if s > 0 else 'r'}", (s * 2.3, 11.8, -9), "head")
    p.plane(wk, (s * 4.4, 11.8, -9), (4.2, 3.2), whisker(mirror=s < 0))
p.bone("jaw", (0, 10.5, -6.2), "head")
p.box("jaw", (0, 9.9, -8), (3.4, 0.9, 2), CREAM, art={"up": draw(13, 8, mouth)})
for s in (1, -1):
    p.box("jaw", (s * 1.1, 10.45, -8.7), (0.35, 0.55, 0.35), LIGHT)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.25, 14.1, -8.32), "head")
    p.plane(f"eye_{n}", (s * 2.25, 14.05, -8.33), (2.6, 2.6), eye("#1f9ae8", "#b8f0ff", INK, slit=True))
    p.bone(f"lid_{n}", (s * 2.25, 14.1, -8.36), "head")
    p.plane(f"lid_{n}", (s * 2.25, 14.05, -8.37), (2.6, 2.6), lid(INK))
    e = p.bone(f"ear_{n}", (s * 3.2, 17.2, -4.6), "head")
    p.box(e, (s * 3.3, 18, -4.6), (2.8, 1.6, 1.2), WHITE, art={"south": draw(11, 6, lambda d, t, W, H: (
        d.rectangle([0, 0, W, H], fill=STRIPE), d.ellipse([W // 2 - 2, 1, W // 2 + 1, 3], fill=WHITE)))})
    p.box(e, (s * 3.3, 19.1, -4.6), (1.8, 0.8, 1.1), STRIPE, mat="fur")
    p.box(e, (s * 3.3, 18, -5.25), (1.5, 1.2, 0.2), PINK)
    p.box(e, (s * 4.3, 18.3, -4.6), (0.4, 0.4, 1.4), GOLD, mat="gold")
p.box("head", (0, 17.55, -7.4), (3.4, 0.6, 1.4), GOLD, mat="gold")                       # mu mien
p.box("head", (0, 18.3, -7.8), (1.2, 1.2, 0.5), GOLD_L, mat="gold", rot=(0, 0, 45))
p.box("head", (0, 18.3, -8.15), (0.65, 0.65, 0.3), BLUE, mat="crystal", rot=(0, 0, 45), glow=True)
for s in (1, -1):
    p.box("head", (s * 1.6, 18.2, -7.5), (0.55, 1.3, 0.55), GOLD_L, mat="gold", rot=(0, 0, -s * 22.5))

# ---------------- chan ----------------
lg = draw(12, 16, leg)
for name, s, z, front in (("paw_l", 1, -2.3, True), ("paw_r", -1, -2.3, True), ("leg_l", 1, 3.9, False), ("leg_r", -1, 3.9, False)):
    b = p.bone(name, (s * 3, 6.6, z), "body")
    w = 2.7 if front else 3.1
    p.box(b, (s * 3, 4.6, z), (w, 4.4, w + 0.2), WHITE, art={f: lg for f in ("north", "south", "east", "west")})
    p.box(b, (s * 3, 1.95, z - 0.5), (w + 0.4, 1.7, w + 1), WHITE, art={"north": draw(13, 7, paw), "up": draw(13, 15, paw),
                                                                     "east": draw(15, 7, white), "west": draw(15, 7, white),
                                                                     "down": draw(13, 15, lambda d, t, W, H: (
                                                                         fur(d, W, H), d.ellipse([3, 5, 9, 11], fill=PINK)))})
    p.box(b, (s * 3, 3.25, z), (w + 0.3, 0.8, w + 0.45), GOLD, mat="gold")
    p.box(b, (s * 3, 3.25, z - (w + 0.6) / 2), (0.7, 0.7, 0.3), BLUE, mat="crystal", rot=(0, 0, 45), glow=True)
    for dx in (-0.9, 0, 0.9):
        p.box(b, (s * 3 + dx, 1.45, z - 0.55 - (w + 1) / 2), (0.45, 0.6, 0.5), GOLD_L, mat="gold")

# ---------------- duoi ----------------
TAIL = ((10.2, 6), (10.7, 7.2), (11.6, 8.1), (12.8, 8.7), (14.1, 9), (15.4, 9), (16.7, 8.7), (17.8, 8), (18.6, 7), (19, 5.8))
for i, (y, z) in enumerate(TAIL):
    b = p.bone(f"tail{i}", (0, y, z), "body")
    w = 2 - i * 0.04
    if i in (2, 5, 8):
        p.box(b, (0, y, z), (w, w, w), STRIPE, mat="fur")
    else:
        p.box(b, (0, y, z), (w, w, w), WHITE, mat="fur")
    if i in (4, 7):
        p.box(b, (0, y, z), (w + 0.25, 0.55, w + 0.25), GOLD, mat="gold")
tip = p.bone("tail10", (0, 19, 5.8), "body")
fl = flame("#f2a030", "#ffd860", "#fffbe0", 16, 22)
for fc in ("z", "x"):
    p.plane(tip, (0, 20.6, 5), (4, 5.5), fl, (22.5, 0, 0), (0, 19, 5.8), glow=True, facing=fc)

# ---------------- canh gio ----------------
for s, n in ((1, "l"), (-1, "r")):
    w = p.bone(f"wing_{n}", (s * 4, 12, 1.4), "body")
    p.plane(w, (s * 10, 15, 1.8), (13, 10), wind_wing(mirror=s < 0), glow=True)

# ---------------- kim luan, loc, sao, hat ----------------
p.bone("spin", (0, 10, 0), "root")
for i in range(3):
    a = TAU * i / 3 + 0.5
    c = (13.5 * math.cos(a), 4 + 2 * i, 13.5 * S(a))
    f = p.bone(f"float{i}", c, "spin")
    p.plane(f, c, (4.6, 4.6), chakram, glow=True)
    p.plane(f, c, (4.6, 4.6), chakram, glow=True, facing="x")
p.bone("circle", (0, 0.3, 0.5), "root")
p.plane("circle", (0, 0.3, 0.5), (23, 23), vortex, facing="y", glow=True)
for i, (x, y, z) in enumerate(((-11, 21, -2), (12, 22, 1), (-10, 5, -6), (9, 25, 4))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.3, 2.3), twinkle(GOLD_L), glow=True)
rising(p, 9, (GOLD_L, LIGHT, BLUE_L), 10, 1, 18, 0.6)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


FEET = ("paw_l", "paw_r", "leg_l", "leg_r")
for anim, (beat, amp) in {"idle": (2, 1.0), "fly": (3, 1.7), "happy": (4, 2.0), "greet": (2, 1.2), "sleep": (1, 0.3)}.items():
    sleep = anim == "sleep"
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "body", "scale", lambda k, b=beat: (1 + 0.012 * S(TAU * b * k), 1 + 0.02 * S(TAU * b * k), 1))
    p.animate(anim, "head", "rotation", still)
    for name in FEET:
        p.animate(anim, name, "rotation", still)
    for n in ("l", "r"):
        p.animate(anim, f"ear_{n}", "rotation", still)
        p.animate(anim, f"anten_rau{n}", "rotation", still)
        p.animate(anim, f"wing_{n}", "rotation", still)
    for i in range(11):
        u = (i + 1) / 11
        p.animate(anim, f"tail{i}", "rotation", still)
        p.animate(anim, f"tail{i}", "position", lambda k, u=u, a=amp, b=beat: (1.7 * a * u ** 1.6 * S(TAU * b * k / 2 - u * 3), 0, 0))
    p.animate(anim, "spin", "rotation", lambda k, t=0 if sleep else 360 * (2 if anim in ("fly", "happy") else 1): (0, t * k, 0))
    for i in range(3):
        p.animate(anim, f"float{i}", "position", lambda k, i=i, a=amp: (0, 1.3 * a * S(TAU * 2 * k + i * 2), 0))
    p.animate(anim, "circle", "scale", lambda k, a=amp: (1 + 0.05 * a * S(TAU * 2 * k), 1, 1 + 0.05 * a * S(TAU * 2 * k)))
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"wing_{n}", "scale", lambda k, a=amp, b=beat: (1 - 0.1 * a * (0.5 - 0.5 * math.cos(TAU * b * k)), 1 + 0.05 * a * S(TAU * b * k), 1))
        p.animate(anim, f"wing_{n}", "position", lambda k, a=amp, b=beat: (0, 0.6 * a * S(TAU * b * k), 0))
# cho: nhin quanh, giat tai, nhac chan
p.animate("idle", "head", "rotation", lambda k: (0, 22.5 if 0.16 < k < 0.34 else -22.5 if 0.58 < k < 0.76 else 0, 0))
p.animate("idle", "ear_l", "rotation", lambda k: (0, 0, -22.5 if 0.42 < k < 0.48 else 0))
p.animate("idle", "ear_r", "rotation", lambda k: (0, 0, 22.5 if 0.86 < k < 0.92 else 0))
p.animate("idle", "head", "position", lambda k: (0, 0.3 * S(TAU * 2 * k), 0))
# bay: phi nuoc dai, canh vo
step = lambda k, seq: seq[int(k * 3 * len(seq)) % len(seq)]
p.animate("fly", "paw_l", "rotation", lambda k: (step(k, (-45, -22.5, 0, -22.5)), 0, 0))
p.animate("fly", "paw_r", "rotation", lambda k: (step(k, (-22.5, 0, -22.5, -45)), 0, 0))
p.animate("fly", "leg_l", "rotation", lambda k: (step(k, (45, 22.5, 0, 22.5)), 0, 0))
p.animate("fly", "leg_r", "rotation", lambda k: (step(k, (22.5, 0, 22.5, 45)), 0, 0))
p.animate("fly", "body", "position", lambda k: (0, 1 * S(TAU * 3 * k), 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"wing_{n}", "rotation", lambda k, s=s: (0, 0, s * step(k, (22.5, 0, -22.5, 0))))
    p.animate("fly", f"ear_{n}", "rotation", lambda k: (22.5, 0, 0))
# vui: nhay, ngua co gam
p.animate("happy", "body", "position", lambda k: (0, 3.2 * abs(S(TAU * 2 * k)), 0))
p.animate("happy", "head", "rotation", lambda k: (-22.5 if 0.2 < k < 0.8 else 0, 0, 0))
p.animate("happy", "jaw", "rotation", lambda k: (22.5 if 0.2 < k < 0.8 and int(k * 16) % 2 else 0, 0, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"wing_{n}", "rotation", lambda k, s=s: (0, 0, s * 22.5 * round(S(TAU * 4 * k))))
# chao: gam mot tieng roi vay chan truoc
roar = lambda k: 0.1 < k < 0.45
p.animate("greet", "head", "rotation", lambda k: (-22.5, 0, 0) if roar(k) else (0, 0, -22.5 if 0.55 < k < 0.85 else 0))
p.animate("greet", "jaw", "rotation", lambda k: (45 if roar(k) else 0, 0, 0))
p.animate("greet", "circle", "scale", lambda k: (1 + 0.3 * S(math.pi * min(1, k / 0.55)), 1, 1 + 0.3 * S(math.pi * min(1, k / 0.55))))
p.animate("greet", "paw_r", "rotation", lambda k: (-90 if 0.55 < k < 0.88 else -45 if 0.48 < k < 0.94 else 0, 0, 0))
p.animate("greet", "paw_r", "position", lambda k: (0, 0.9 + 0.7 * S(TAU * 8 * k), -0.6) if 0.55 < k < 0.88 else (0, 0, 0))
# ngu: nam phuc, duoi chan ra truoc, goi dau
p.animate("sleep", "body", "position", lambda k: (0, -2.6 + 0.15 * S(TAU * k), 0))
for name in FEET:      # chan thu ngan duoi bung, hai chan truoc duoi ra mot chut
    p.animate("sleep", name, "position", lambda k, z=-1.7 if name.startswith("paw") else 0.4: (0, 2.3, z))
p.animate("sleep", "head", "position", lambda k: (0, -2 + 0.25 * S(TAU * k), -0.5))
p.animate("sleep", "head", "rotation", lambda k: (0, 0, 22.5))
for n, s in (("l", 1), ("r", -1)):
    p.animate("sleep", f"ear_{n}", "rotation", lambda k, s=s: (0, 0, -s * 22.5))
    p.animate("sleep", f"wing_{n}", "scale", lambda k: (0.6, 0.55 + 0.02 * S(TAU * k), 1))
    p.animate("sleep", f"wing_{n}", "position", lambda k, s=s: (s * 2.5, -2.5, 0.6))
p.spawn_style, p.despawn_style = "comet", "comet"
p.save()

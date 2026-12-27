"""Meo Tam The Thung Giay (thuong): meo con tho dau khoi thung carton, hai tay bam mep, duoi vat ra sau, cuon len ben canh."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid

p = Pet(21, "meo_thung", "Meo Tam The Thung Giay", "[thuong] con vat",
        "Meo tam the ngoi trong thung carton dan bang keo, deo chuong do, tay bam mep thung, cuon len do, bong bong mo thay ca")

FUR, FUR_D, FUR_L = "#fbf6ee", "#ddd2c4", "#ffffff"
ORA, ORA_D, BLK, BLK_L = "#f09a3e", "#c4701f", "#3a3038", "#5a4d58"
PINK, PINK_D, INK = "#ff9fae", "#d9677c", "#2a1a1e"
CARD, CARD_D, CARD_L, TAPE, TAPE_D = "#c9965c", "#9a6c3a", "#e0b47c", "#f0d99a", "#cbb06a"
RED, GOLD, YARN, YARN_D, YARN_L = "#e0444c", "#f6c84c", "#5fa8e0", "#3a74b0", "#a8d8ff"


# ---------------- tranh meo ----------------
def fur(d, W, H, base=FUR, shade=FUR_D):
    d.rectangle([0, 0, W, H], fill=base)
    for i in range(W * H // 24):
        x, y = (i * i * 7 + i * 13 + 3) % W, (i * 5 + i // 3 * 7 + 1) % H
        d.line([(x, y), (x, y + 1)], fill=shade if i % 3 == 0 else FUR_L if base == FUR else base)


def white(d, t, W, H):
    fur(d, W, H)


def face(d, t, W, H):
    fur(d, W, H)
    cx = W // 2
    d.polygon([(0, 0), (13, 0), (12, 5), (13, 11), (8, 17), (0, 15)], fill=ORA)            # mang cam ben trai
    d.polygon([(W - 1, 0), (W - 11, 0), (W - 9, 6), (W - 1, 9)], fill=BLK)                 # mang den ben phai
    for x in (2, 6):
        d.line([(x, 1), (x + 1, 5)], fill=ORA_D)
    for x0, s in ((0, 1), (W - 1, -1)):                                                    # rau
        d.line([(x0, 17), (x0 + 5 * s, 18)], fill=FUR_D)
        d.line([(x0, 21), (x0 + 5 * s, 20)], fill=FUR_D)
    for x in (4, W - 8):
        d.ellipse([x, 18, x + 3, 20], fill="#ffc0c6")
    d.polygon([(cx - 2, 16), (cx + 1, 16), (cx, 18), (cx - 1, 18)], fill=PINK_D)          # mui
    d.line([(cx - 3, 20), (cx - 2, 21), (cx - 1, 19), (cx, 19), (cx + 1, 21), (cx + 2, 20)], fill=INK)


def patches(spots):
    """Long trang co mang mau (x, y, rx, ry, mau) theo ti le mat."""
    def fn(d, t, W, H):
        fur(d, W, H)
        for x, y, rx, ry, col in spots:
            d.ellipse([(x - rx) * W, (y - ry) * H, (x + rx) * W, (y + ry) * H], fill=col)
            d.ellipse([(x - rx * 0.55) * W, (y - ry * 0.8) * H, (x + rx * 0.3) * W, (y - ry * 0.3) * H],
                      fill=ORA_D if col == ORA else BLK_L)
    return fn


def toes(d, t, W, H):
    fur(d, W, H)
    for x in (W // 3, 2 * W // 3):
        d.line([(x, H // 2), (x, H)], fill=FUR_D)
    d.line([(0, H - 1), (W, H - 1)], fill=FUR_D)


def beans(d, t, W, H):
    """Dem thit hong duoi long ban tay."""
    fur(d, W, H)
    d.ellipse([W * 0.25, H * 0.45, W * 0.75, H * 0.85], fill=PINK)
    for x in (0.2, 0.42, 0.66):
        d.ellipse([W * x, H * 0.12, W * x + 2, H * 0.12 + 2], fill=PINK)


# ---------------- tranh thung ----------------
def cardboard(d, W, H):
    d.rectangle([0, 0, W, H], fill=CARD)
    for y in range(2, H, 4):
        for x in range((y % 8) // 2, W, 7):
            d.line([(x, y), (x + 2, y)], fill=CARD_L)
    d.rectangle([0, 0, W - 1, H - 1], outline=CARD_D)
    d.line([(1, 1), (W - 2, 1)], fill=CARD_L)


def box_front(d, t, W, H):
    cardboard(d, W, H)
    cx = W // 2
    d.rectangle([cx - 4, 0, cx + 3, 6], fill=TAPE, outline=TAPE_D)                          # bang keo
    px, py = cx - 1, 16                                                                    # dau chan meo
    d.ellipse([px - 4, py - 1, px + 4, py + 5], fill=CARD_D)
    for dx, dy in ((-6, -3), (-2, -6), (3, -6), (6, -3)):
        d.ellipse([px + dx - 1, py + dy - 1, px + dx + 1, py + dy + 2], fill=CARD_D)


def box_side(kind):
    def fn(d, t, W, H):
        cardboard(d, W, H)
        cx, cy = W // 2, H // 2
        if kind == "heart":
            d.polygon([(cx - 6, cy - 2), (cx - 3, cy - 5), (cx, cy - 2), (cx + 3, cy - 5), (cx + 6, cy - 2), (cx, cy + 6)],
                      fill=RED, outline="#8c2430")
            d.point((cx - 3, cy - 2), fill="#ffb0b4")
        else:                                                                              # mui ten "dung thang"
            for x in (cx - 5, cx + 4):
                d.line([(x, cy + 5), (x, cy - 4)], fill=CARD_D, width=2)
                d.polygon([(x - 3, cy - 2), (x + 1, cy - 7), (x + 4, cy - 2)], fill=CARD_D)
            d.line([(cx - 9, cy + 8), (cx + 9, cy + 8)], fill=CARD_D, width=2)
    return fn


def box_back(d, t, W, H):
    cardboard(d, W, H)
    cx = W // 2
    d.rectangle([cx - 4, 0, cx + 3, H], fill=TAPE, outline=TAPE_D)
    d.rectangle([4, 6, 15, 14], fill="#fff6e4", outline=CARD_D)                             # nhan gui hang
    for y, ln in ((8, 8), (10, 6), (12, 7)):
        d.line([(6, y), (6 + ln, y)], fill=CARD_D)
    d.rectangle([12, 11, 13, 13], fill=RED)


def inside(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8a5f32")
    for x in range(3, W, 6):
        d.line([(x, 0), (x, H)], fill="#74502a")


def flap(d, t, W, H):
    cardboard(d, W, H)
    d.line([(1, H // 2), (W - 2, H // 2)], fill=CARD_D)


def yarn(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=YARN)
    for i in range(-H, W, 3):
        d.line([(i, 0), (i + H, H)], fill=YARN_D if i % 2 else YARN_L)
    for i in range(2, W + H, 7):
        d.line([(i, 0), (i - H, H)], fill=YARN_D)


def thread(d, t, W, H):
    d.line([(W - 1, H - 2), (W * 0.75, H * 0.45), (W * 0.45, H - 1), (W * 0.2, H * 0.55), (0, H - 3)], fill=YARN, width=1)


def bubble(kind):
    def art(t):
        img = Image.new("RGBA", (24, 22))
        d = ImageDraw.Draw(img)
        d.ellipse([2, 0, 22, 16], fill=(255, 255, 255, 240), outline=(150, 170, 200, 255))
        d.ellipse([3, 16, 7, 19], fill=(255, 255, 255, 240), outline=(150, 170, 200, 255))
        d.ellipse([0, 20, 2, 21], fill=(255, 255, 255, 240))
        if kind == "fish":
            sw = 1 if S(TAU * t * 2) > 0 else -1
            d.ellipse([7, 5, 17, 11], fill="#ff9c4a", outline="#c4601f")
            d.polygon([(16, 8), (20, 4 + sw), (20, 12 + sw)], fill="#ff9c4a", outline="#c4601f")
            d.point((9, 7), fill=INK)
        else:
            k = 1 if S(TAU * t * 2) > 0 else 0
            d.polygon([(6 - k, 7), (9, 3 - k), (12, 6), (15, 3 - k), (18 + k, 7), (12, 14 + k)], fill=RED)
            d.point((9, 6), fill="#ffc0c4")
        return img
    art.animated = True
    return art


# ---------------- thung ----------------
p.groups["body"]["origin"] = [0, 2, 0]
ins = draw(40, 24, inside)
p.box("body", (0, 2.3, 0), (10, 0.6, 9), CARD, art={"up": draw(40, 36, inside)})
p.box("body", (0, 5, -4.25), (10, 6, 0.5), CARD, art={"north": draw(40, 24, box_front), "south": ins})
p.box("body", (0, 5, 4.25), (10, 6, 0.5), CARD, art={"south": draw(40, 24, box_back), "north": ins})
p.box("body", (4.75, 5, 0), (0.5, 6, 8), CARD, art={"east": draw(32, 24, box_side("heart")), "west": draw(32, 24, inside)})
p.box("body", (-4.75, 5, 0), (0.5, 6, 8), CARD, art={"west": draw(32, 24, box_side("up")), "east": draw(32, 24, inside)})
ff, fs = draw(38, 12, flap), draw(34, 12, flap)
p.box("body", (0, 8, -6.1), (9.6, 0.35, 3.2), CARD, rot=(-45, 0, 0), pivot=(0, 8, -4.5), art={"up": ff, "down": ff})
p.box("body", (0, 8, 6.1), (9.6, 0.35, 3.2), CARD, rot=(45, 0, 0), pivot=(0, 8, 4.5), art={"up": ff, "down": ff})
for s in (1, -1):
    p.box("body", (s * 6.5, 8, 0), (3, 0.34, 8.6), CARD, rot=(0, 0, -s * 22.5), pivot=(s * 5, 8, 0), art={"up": draw(12, 34, flap), "down": draw(12, 34, flap)})
# than meo trong thung
p.box("body", (0, 5.6, 0.2), (8, 5.6, 7), FUR, art={f: draw(28, 22, white) for f in ("north", "south", "east", "west")}
      | {"up": draw(32, 28, patches([(0.75, 0.7, 0.3, 0.3, ORA), (0.2, 0.75, 0.22, 0.25, BLK)]))})

# ---------------- dau meo ----------------
p.bone("head", (0, 8.6, 0), "body")
p.box("head", (0, 11.5, -0.6), (8, 6.4, 6.4), FUR, art={
    "north": draw(32, 26, face),
    "south": draw(32, 26, patches([(0.2, 0.25, 0.32, 0.4, BLK), (0.75, 0.55, 0.36, 0.42, ORA)])),
    "east": draw(26, 26, patches([(0.75, 0.25, 0.4, 0.4, ORA)])),
    "west": draw(26, 26, patches([(0.3, 0.2, 0.35, 0.34, BLK), (0.8, 0.75, 0.25, 0.25, ORA)])),
    "up": draw(32, 26, patches([(0.8, 0.5, 0.32, 0.55, ORA), (0.18, 0.4, 0.26, 0.45, BLK)]))})
for s in (1, -1):                                                                          # long ma xu
    for y, ln in ((10.5, 0.9), (9.5, 1.4)):
        p.box("head", (s * (3.9 + ln / 2), y, -2.3), (ln, 0.7, 1.2), FUR, mat="fur", rot=(0, 0, -s * 22.5))
p.box("head", (0, 10.2, -3.95), (3.2, 1.3, 0.35), FUR, mat="fur", art={"north": draw(13, 5, lambda d, t, W, H: (
    d.rectangle([0, 0, W, H], fill=FUR_L), d.polygon([(W // 2 - 2, 0), (W // 2 + 1, 0), (W // 2, 2), (W // 2 - 1, 2)], fill=PINK_D),
    d.line([(W // 2 - 3, 3), (W // 2 - 2, 4), (W // 2 - 1, 2), (W // 2, 2), (W // 2 + 1, 4), (W // 2 + 2, 3)], fill=INK)))})
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.95, 11.85, -3.82), "head")
    p.plane(f"eye_{n}", (s * 1.95, 11.85, -3.83), (2.3, 2.45), eye("#3f9e52" if s > 0 else "#d99a1e", "#d4f58a" if s > 0 else "#ffe27a", INK, slit=True))
    p.bone(f"lid_{n}", (s * 1.95, 11.85, -3.86), "head")
    p.plane(f"lid_{n}", (s * 1.95, 11.85, -3.87), (2.3, 2.45), lid(INK))
    col, cd = (ORA, ORA_D) if s > 0 else (BLK, BLK_L)
    e = p.bone(f"ear_{n}", (s * 2.8, 14.6, -0.6), "head")
    p.box(e, (s * 2.8, 15.25, -0.6), (2.6, 1.3, 1.5), col, mat="fur")
    p.box(e, (s * 3.1, 16.4, -0.6), (1.7, 1.1, 1.3), col, mat="fur")
    p.box(e, (s * 3.4, 17.35, -0.6), (0.85, 0.85, 1.1), col, mat="fur")
    p.box(e, (s * 2.8, 15.35, -1.42), (1.4, 1.2, 0.2), PINK)
    p.box(e, (s * 3.05, 16.3, -1.3), (0.7, 0.8, 0.2), PINK_D)
# vong co chuong
p.box("head", (0, 8.55, -0.6), (8.3, 0.7, 6.7), RED, mat="cloth")
bell = p.bone("anten_chuong", (0, 8.4, -4.1), "head")
p.box(bell, (0, 8.35, -4.45), (1.5, 1.5, 1.1), GOLD, mat="gold")
p.box(bell, (0, 8.1, -5.05), (0.75, 0.22, 0.15), INK)
p.box(bell, (0, 8.75, -5.05), (1.5, 0.22, 0.15), "#fff0a0", mat="gold")

# ---------------- tay bam mep thung ----------------
pw = draw(9, 6, toes)
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"paw_{n}", (s * 2.6, 8.4, -3.6), "body")
    p.box(b, (s * 2.6, 8.55, -4.6), (2.3, 1.3, 2), FUR, art={"north": pw, "up": draw(9, 8, toes), "down": draw(9, 8, beans),
                                                          "east": draw(8, 6, white), "west": draw(8, 6, white)})
    p.box(b, (s * 2.6, 7.6, -5.4), (2.1, 1, 0.6), FUR, art={"north": pw, "south": draw(9, 4, beans)})

# ---------------- duoi ----------------
TAIL = ((2.4, 8, 3.5, 2.1), (3, 8.8, 4, 2.05), (3.7, 9.6, 4.4, 2), (4.4, 10.5, 4.6, 1.95), (4.9, 11.5, 4.65, 1.9),
        (5.25, 12.5, 4.55, 1.85), (5.35, 13.5, 4.35, 1.8), (5.15, 14.5, 4.1, 1.7), (4.6, 15.2, 3.9, 1.6))
for i, (x, y, z, w) in enumerate(TAIL):
    b = p.bone(f"tail{i}", (x, y, z), "body")
    col = ORA if (i // 2) % 2 == 0 else FUR
    p.box(b, (x, y, z), (w, w, w), BLK if i == len(TAIL) - 1 else col, mat="fur")

# ---------------- cuon len ----------------
ball = p.bone("float_len", (-8.6, 2.6, -3.5), "root")
ya = draw(12, 12, yarn)
for dims in ((3, 3, 3), (3.7, 2, 2), (2, 3.7, 2), (2, 2, 3.7)):
    p.box(ball, (-8.6, 2.6, -3.5), dims, YARN, art={f: ya for f in ("north", "south", "east", "west", "up", "down")})
p.plane("body", (-6.4, 1.75, -4.3), (4.8, 2), draw(20, 8, thread))

# ---------------- bong bong suy nghi ----------------
mo = p.bone("float_mo", (-6.5, 17, -1), "root")
p.plane(mo, (-6.5, 18, -1), (6, 5.5), bubble("fish"))
tim = p.bone("float_tim", (-6.5, 17, -1.2), "root")
p.plane(tim, (-6.5, 18, -1.2), (6, 5.5), bubble("heart"))


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE = lambda k: (0.01, 0.01, 0.01)
for anim, (beat, amp) in {"idle": (2, 1.0), "fly": (3, 1.6), "happy": (4, 1.8), "greet": (2, 1.0), "sleep": (1, 0.35)}.items():
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "head", "rotation", still)
    p.animate(anim, "float_mo", "scale", HIDE)
    p.animate(anim, "float_tim", "scale", HIDE)
    for n, s in (("l", 1), ("r", -1)):
        p.animate(anim, f"paw_{n}", "rotation", still)
        p.animate(anim, f"ear_{n}", "rotation", still)
    for i in range(len(TAIL)):
        u = (i + 1) / len(TAIL)
        p.animate(anim, f"tail{i}", "rotation", still)
        p.animate(anim, f"tail{i}", "position", lambda k, u=u, a=amp, b=beat: (1.1 * a * u ** 1.5 * S(TAU * b * k / 2 - u * 2.5), 0, 0))
    p.animate(anim, "anten_chuong", "rotation", lambda k, a=amp, b=beat: (0, 0, 22.5 * round(S(TAU * b * 2 * k)) if a >= 1.6 else 0))
    p.animate(anim, "float_len", "position", lambda k, a=amp, b=beat: (0.5 * a * S(TAU * b * k / 2), 0.9 * a * abs(S(TAU * b * k / 2)), 0))
    p.animate(anim, "head", "scale", lambda k, b=beat: (1 + 0.012 * S(TAU * b * k), 1 + 0.018 * S(TAU * b * k), 1 + 0.012 * S(TAU * b * k)))
# cho: giat tai, nghieng dau, nhoi tay
p.animate("idle", "head", "rotation", lambda k: (0, 0, 22.5 if 0.2 < k < 0.42 else 0) if k < 0.55 else (0, 22.5 if 0.62 < k < 0.82 else 0, 0))
p.animate("idle", "ear_l", "rotation", lambda k: (0, 0, -22.5 if 0.5 < k < 0.56 or 0.62 < k < 0.68 else 0))
p.animate("idle", "ear_r", "rotation", lambda k: (0, 0, 22.5 if 0.06 < k < 0.12 else 0))
for n, ph in (("l", 0), ("r", math.pi)):
    p.animate("idle", f"paw_{n}", "position", lambda k, ph=ph: (0, 0.45 * max(0, S(TAU * 4 * k + ph)), 0))
# bay: thung nhun, tai cup sau
p.animate("fly", "body", "position", lambda k: (0, 1.3 * abs(S(TAU * 2 * k)), 0))
p.animate("fly", "head", "position", lambda k: (0, 0.5 * S(TAU * 4 * k - 1), 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("fly", f"ear_{n}", "rotation", lambda k: (22.5, 0, 0))
# vui: nhoai len cao, hai tay gio, tim
up = lambda k: abs(S(TAU * 2 * k))
p.animate("happy", "head", "position", lambda k: (0, 3.2 * up(k), 0))
p.animate("happy", "float_tim", "scale", lambda k: (max(0.01, min(1, 3 * S(math.pi * k))),) * 3)
p.animate("happy", "float_tim", "position", lambda k: (0, 2 * k, 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("happy", f"paw_{n}", "position", lambda k, s=s: (-s * 0.8 * up(k), 3.4 * up(k), -0.3))
# chao: vay tay phai, nghieng dau, tim
w = lambda k: min(1.0, 3 * S(math.pi * k))
p.animate("greet", "paw_r", "position", lambda k: (1.4 * w(k) + 0.6 * S(TAU * 5 * k) * w(k), 4.2 * w(k), -0.6 * w(k)))
p.animate("greet", "paw_r", "rotation", lambda k: (-90 if 0.15 < k < 0.85 else -45 if 0.08 < k < 0.92 else 0, 0, 0))
p.animate("greet", "head", "rotation", lambda k: (0, 0, -22.5 if 0.25 < k < 0.75 else 0))
p.animate("greet", "float_tim", "scale", lambda k: (max(0.01, min(1, 2.5 * S(math.pi * k))),) * 3)
p.animate("greet", "float_tim", "position", lambda k: (0, 0.5 * S(TAU * 2 * k), 0))
# ngu: thu dau vao thung, tai cup, mo thay ca
p.animate("sleep", "head", "position", lambda k: (0, -2.4 + 0.2 * S(TAU * k), 0))
p.animate("sleep", "head", "rotation", lambda k: (0, 0, 22.5))
p.animate("sleep", "float_mo", "scale", lambda k: (1 + 0.05 * S(TAU * 2 * k),) * 3)
p.animate("sleep", "float_mo", "position", lambda k: (0, -1 + 0.6 * S(TAU * k), 0))
for n, s in (("l", 1), ("r", -1)):
    p.animate("sleep", f"ear_{n}", "rotation", lambda k, s=s: (0, 0, -s * 22.5))
p.spawn_style, p.despawn_style = "rise", "drop"
p.save()

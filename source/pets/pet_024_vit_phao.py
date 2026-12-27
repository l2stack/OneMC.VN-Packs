"""Vit Vang Phao Boi (thuong): vit con trong phao do trang, kinh lan tren dau, chan dap nuoc, ca nhay qua.
Khong dung khoi manh dat nghieng (xoay nguoi la mat do nghieng, trong nhu roi ra)."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, moving

p = Pet(24, "vit_phao", "Vit Vang Phao Boi", "[thuong] con vat",
        "Vit con long vang trong phao do trang, kinh lan tren tran, mo cam, chan mang dap nuoc, ca nhay qua, ngu thoi bong bong")

YEL, YEL_D, YEL_L, ORA, ORA_D, ORA_L = "#ffd94a", "#e8ac28", "#fff0a0", "#ff9a2e", "#cc6618", "#ffc468"
RED, RED_D, RED_L, WHT, WHT_D = "#ee4a52", "#b02c3c", "#ff8a86", "#f8f6f2", "#c8c8d8"
BLUE, BLUE_D, BLUE_L, INK = "#2f8fd8", "#1c5c9a", "#9fe4ff", "#2a1c18"


# ---------------- long ----------------
def down(d, W, H):
    d.rectangle([0, 0, W, H], fill=YEL)
    for i in range(W * H // 18):
        x, y = (i * i * 5 + i * 13 + 2) % W, (i * 7 + i // 4 * 5 + 1) % H
        d.line([(x, y), (x + 1, y + 1)], fill=YEL_D if i % 3 == 0 else YEL_L)


def plain(d, t, W, H):
    down(d, W, H)


def face(d, t, W, H):
    down(d, W, H)
    d.rectangle([0, 0, W, 3], fill=YEL_L)
    for s in (1, -1):
        cx = W // 2 + s * 11
        d.ellipse([cx - 3, 18, cx + 3, 22], fill="#ff9c80")
        d.line([(cx - 1, 19), (cx - 2, 21)], fill="#ffd0c0")
        d.line([(cx + 2, 19), (cx + 1, 21)], fill="#ffd0c0")


def nape(d, t, W, H):
    down(d, W, H)
    cx, cy = W // 2, H // 2 + 2
    for r in (3, 7, 11):
        d.arc([cx - r, cy - r, cx + r, cy + r], 200 + r * 9, 450 + r * 9, fill=YEL_D)
        d.arc([cx - r - 1, cy - r - 1, cx + r + 1, cy + r + 1], 210 + r * 9, 330 + r * 9, fill=YEL_L)


def chest(d, t, W, H):
    down(d, W, H)
    d.ellipse([W * 0.15, 2, W * 0.85, H + 6], fill=YEL_L)
    for y in range(5, H, 4):
        for x in range(W // 4 + (y // 4 % 2) * 3, 3 * W // 4, 6):
            d.arc([x - 2, y - 2, x + 2, y + 2], 20, 160, fill=YEL_D)


def wing(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=YEL)
    for row, col in enumerate((YEL_L, YEL_D, "#f2bc30")):                       # ba tang long canh
        y = 2 + row * (H - 4) // 3
        for x in range(-1 + row * 2, W, 5):
            d.pieslice([x, y - 3, x + 5, y + 4], 0, 180, fill=col)
            d.arc([x, y - 3, x + 5, y + 4], 0, 180, fill="#c98a18")
    d.line([(0, 0), (W, 0)], fill=YEL_L)


def buoy(base, dark, light, wave=False):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=base)
        d.rectangle([0, H - 2, W, H], fill=dark)
        d.line([(1, 1), (W - 3, 1)], fill=light)
        d.point((2, 2), fill="#ffffff")
        if wave:
            for x in range(W):
                y = H // 2 + round(1.2 * S(TAU * x / 6))
                d.line([(x, y), (x, y + 1)], fill=BLUE)
    return fn


def beak(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ORA)
    d.line([(0, 0), (W, 0)], fill=ORA_L)
    d.line([(1, 1), (W - 2, 1)], fill=ORA_L)
    d.line([(0, H - 1), (W, H - 1)], fill=ORA_D)


def beak_top(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ORA)
    d.ellipse([2, 1, W - 3, H - 2], fill=ORA_L)
    for x in (W // 2 - 3, W // 2 + 2):
        d.line([(x, 2), (x, 3)], fill=ORA_D)


def web(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=ORA)
    for x in (1, W // 2, W - 2):
        d.line([(W // 2, H - 1), (x, 0)], fill=ORA_L)
    for x in (W // 4, 3 * W // 4):
        d.point((x, 0), fill=ORA_D)
        d.point((x, 1), fill=ORA_D)


def mouth(d, t, W, H):
    d.rectangle([0, 0, W, H], fill="#8c2838")
    d.ellipse([W * 0.2, H * 0.3, W * 0.8, H * 1.3], fill="#ff8090")


def lens(t):
    """Trong kinh lan: gong xanh, kinh trong, vet sang chay."""
    img = Image.new("RGBA", (13, 10))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, 12, 9], 3, fill=BLUE_D)
    d.rounded_rectangle([1, 1, 11, 8], 3, fill=BLUE)
    d.rounded_rectangle([2, 2, 10, 7], 2, fill=BLUE_L)
    x = int(t * 16) - 3
    d.line([(x, 7), (x + 4, 2)], fill="#ffffff", width=2)
    d.point((3, 3), fill="#ffffff")
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 12, 9], 3, fill=255)
    img.putalpha(mask)
    return img


lens.animated = True


def water(t):
    """Vung nuoc: song lan tron ra, lap lanh."""
    ss, size = 3, 48
    W = size * ss
    img = Image.new("RGBA", (W, W))
    d = ImageDraw.Draw(img)
    c, R = W / 2, W / 2 - ss
    d.ellipse([c - R, c - R, c + R, c + R], fill=(70, 170, 240, 95), outline=(190, 236, 255, 235), width=ss)
    for i in range(3):
        u = (t + i / 3) % 1
        r = R * (0.45 + 0.52 * u)
        d.ellipse([c - r, c - r, c + r, c + r], outline=(230, 250, 255, int(235 * (1 - u) + 20)), width=ss)
    for i in range(7):
        a = TAU * i / 7 + 0.4
        r = R * (0.62 + 0.25 * (i % 2))
        x, y = c + r * math.cos(a), c + r * S(a)
        if (int(t * 8) + i) % 3 == 0:
            d.line([(x - ss * 1.5, y), (x + ss * 1.5, y)], fill=(255, 255, 255, 255), width=ss)
            d.line([(x, y - ss * 1.5), (x, y + ss * 1.5)], fill=(255, 255, 255, 255), width=ss)
    out = img.resize((size, size), Image.LANCZOS)
    out.putalpha(out.getchannel("A").point(lambda v: 0 if v < 30 else v))
    return out


water.animated = True


def fish(t):
    img = Image.new("RGBA", (16, 11))
    d = ImageDraw.Draw(img)
    w = round(S(TAU * t * 2))                                               # quay duoi
    d.polygon([(4, 5), (0, 1 + w), (1, 5), (0, 9 + w)], fill="#ffb04a", outline="#b0561c")
    d.polygon([(6, 2), (9, 0), (11, 2)], fill="#ffb04a", outline="#b0561c")
    d.ellipse([3, 2, 15, 9], fill="#ff7c3c", outline="#a8421c")
    d.arc([5, 3, 13, 10], 200, 340, fill="#ffd27a")
    d.line([(9, 4), (9, 7)], fill="#ffd27a")
    d.rectangle([12, 4, 13, 5], fill="#ffffff")
    d.point((13, 5), fill="#1a1420")
    return img


fish.animated = True


def splash(mirror):
    def art(t):
        img = Image.new("RGBA", (16, 16))
        d = ImageDraw.Draw(img)
        for i, (vx, vy) in enumerate(((2, 11), (5, 13), (8, 10), (10, 6), (3, 7))):
            u = (t * 2 + i * 0.17) % 1
            x, y = 2 + vx * u, 14 - vy * S(math.pi * min(1, u * 1.1))
            if mirror:
                x = 15 - x
            d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(150, 220, 255, 240))
            d.point((x, y - 1), fill=(255, 255, 255, 255))
        return img
    return moving(art)


def note(t):
    img = Image.new("RGBA", (16, 14))
    d = ImageDraw.Draw(img)
    for x, y, col in ((1, 7, "#ff6a88"), (9, 3, "#4a8ce8")):
        dy = round(S(TAU * (t * 2 + x / 16)))
        d.ellipse([x, y + 4 + dy, x + 3, y + 6 + dy], fill=col, outline="#ffffff")
        d.line([(x + 3, y - 2 + dy), (x + 3, y + 5 + dy)], fill=col, width=1)
        d.line([(x + 3, y - 2 + dy), (x + 6, y + dy)], fill=col, width=2)
    return img


note.animated = True


def bubble(t):
    img = Image.new("RGBA", (14, 14))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 13, 13], fill=(190, 236, 255, 150), outline=(255, 255, 255, 245))
    d.arc([2, 2, 11, 11], 180, 270, fill=(255, 255, 255, 255), width=2)
    d.point((10, 9), fill=(255, 255, 255, 255))
    return img


# ---------------- phao (di cung than) ----------------
p.groups["body"]["origin"] = [0, 7.5, 0]
red, white = draw(12, 11, buoy(RED, RED_D, RED_L)), draw(12, 11, buoy(WHT, WHT_D, "#ffffff", wave=True))
skin = lambda a: {f: a for f in ("north", "south", "east", "west", "up", "down")}
Y, R = 7.4, 5.6
for i, x in enumerate((-2.9, 0, 2.9)):                                                # truoc + sau
    for z in (-R, R):
        a, c = (white, WHT) if i == 1 else (red, RED)
        p.box("body", (x, Y, z), (2.9, 2.7, 2.7), c, art=skin(a))
for i, z in enumerate((-2.9, 0, 2.9)):                                                # hai ben
    for x in (-R, R):
        a, c = (white, WHT) if i == 1 else (red, RED)
        p.box("body", (x, Y, z), (2.7, 2.7, 2.9), c, art=skin(a))
for x in (-1, 1):                                                                     # goc bo tron
    for z in (-1, 1):
        p.box("body", (x * 5.1, Y, z * 5.1), (2.4, 2.4, 2.4), WHT, art=skin(white))
p.box("body", (3, 9, R), (0.9, 0.7, 0.9), WHT, mat="soft")                            # van bom
p.box("body", (3, 9.5, R), (0.5, 0.4, 0.5), RED)

# ---------------- than vit ----------------
fz = draw(32, 24, plain)
p.box("body", (0, 8.7, 0.3), (8.2, 5, 8.2), YEL, art={"north": draw(33, 20, chest), "east": fz, "west": fz,
                                                  "south": draw(33, 20, plain), "up": draw(33, 33, plain)})
p.box("body", (0, 11.5, 1.2), (6.6, 0.9, 5), YEL, art={"up": draw(26, 20, plain), "south": draw(26, 4, plain)})
for y, z, w, h in ((11, 4.9, 3.6, 2), (12.3, 5.7, 2.6, 1.4), (13.2, 6.3, 1.6, 1)):          # duoi vat len
    p.box("body", (0, y, z), (w, h, 1.6), YEL, mat="fur")

# ---------------- dau ----------------
p.bone("head", (0, 11.4, -1), "body")
sd = draw(27, 26, plain)
p.box("head", (0, 14.6, -1.2), (7.6, 6.4, 6.6), YEL, art={"north": draw(30, 26, face), "east": sd, "west": sd,
                                                      "south": draw(30, 26, nape), "up": draw(30, 26, plain)})
p.box("head", (0, 18, -1), (5.6, 0.6, 4.8), YEL, art={"up": draw(22, 19, plain), "north": draw(22, 3, plain)})
# mo
p.box("head", (0, 12.9, -5.4), (4.2, 1.1, 2), ORA, art={"north": draw(17, 5, beak), "up": draw(17, 9, beak_top),
                                                    "east": draw(8, 5, beak), "west": draw(8, 5, beak)})
p.box("head", (0, 13.35, -4.75), (3, 0.6, 0.8), ORA_L)
p.bone("jaw", (0, 12.2, -4.4), "head")
p.box("jaw", (0, 11.95, -5.1), (3.4, 0.65, 1.6), ORA_D, art={"up": draw(14, 7, mouth), "north": draw(14, 3, beak)})
# mat
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.15, 15.05, -4.52), "head")
    p.plane(f"eye_{n}", (s * 2.15, 15.05, -4.52), (2, 2.15), eye(INK, "#8a5a3a", INK))
    p.bone(f"lid_{n}", (s * 2.15, 15.05, -4.56), "head")
    p.plane(f"lid_{n}", (s * 2.15, 15.05, -4.56), (2, 2.15), lid(INK))
# kinh lan day len tran
p.box("head", (0, 17.1, -1.2), (7.9, 0.9, 6.9), BLUE_D, mat="cloth")
for s in (1, -1):
    p.box("head", (s * 1.9, 17.35, -4.75), (2.9, 2.2, 0.45), BLUE, mat="metal")
    p.plane("head", (s * 1.9, 17.35, -5), (3, 2.3), lens)
p.box("head", (0, 17.25, -4.8), (0.9, 0.55, 0.4), BLUE_D)
p.box("head", (0, 17.1, 2.35), (1.8, 1.4, 0.4), WHT, mat="metal")
p.box("head", (0, 17.1, 2.6), (0.8, 0.6, 0.2), BLUE_D)
# chom long (ghep khoi nho, khong nghieng)
chom = p.bone("anten_chom", (0, 18.3, -0.6), "head")
for x, y, z, s in ((0, 18.7, -0.6, 1.2), (0.25, 19.5, -0.5, 0.85), (0.7, 20.05, -0.4, 0.65), (1.2, 20.3, -0.35, 0.5),
                   (-0.55, 19.1, -0.3, 0.7), (-0.95, 19.55, -0.2, 0.5)):
    p.box(chom, (x, y, z), (s, s, s), YEL_L, mat="fur")

# ---------------- canh ----------------
wa = draw(20, 13, wing, animated=False)
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"wing_{n}", (s * 4.3, 11.2, -0.2), "body")
    p.box(b, (s * 4.75, 9.9, 0.3), (1, 3, 5), YEL, art={"east": wa, "west": wa})
    p.box(b, (s * 4.75, 10.1, 3.2), (0.9, 2, 1.2), YEL_D, mat="fur")
    p.box(b, (s * 4.75, 10.5, 4.2), (0.8, 1.1, 1), ORA, mat="fur")

# ---------------- chan mang ----------------
for s, n in ((1, "l"), (-1, "r")):
    b = p.bone(f"leg_{n}", (s * 2, 6.4, -0.5), "body")
    p.box(b, (s * 2, 5.5, -0.5), (0.9, 1.6, 0.9), ORA_D)
    p.box(b, (s * 2, 4.7, -1.3), (2.6, 0.55, 2.8), ORA, art={"up": draw(10, 11, web), "down": draw(10, 11, web)})
    for dx in (-0.9, 0, 0.9):
        p.box(b, (s * 2 + dx, 4.7, -2.95), (0.6, 0.45, 0.6), ORA_L)

# ---------------- nuoc, ca, not nhac, bong bong ----------------
p.bone("circle", (0, 6.5, 0), "root")
p.plane("circle", (0, 6.5, 0), (23, 23), water, facing="y")
p.bone("float_ca", (8.5, 4, -5), "root")
p.plane("float_ca", (8.5, 4, -5), (4.4, 3), fish)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"float_ban_{n}", (s * 8.6, 7, -2), "root")
    p.plane(f"float_ban_{n}", (s * 8.6, 7, -2), (4.5, 4.5), splash(s < 0))
p.bone("float_nhac", (-7, 18.5, -3), "root")
p.plane("float_nhac", (-7, 18.5, -3), (4.2, 3.7), note, glow=True)
p.bone("float_bong", (-1.2, 12.8, -6.5), "head")
p.plane("float_bong", (-3.4, 11.4, -7), (3, 3), bubble)


# ---------------- chuyen dong ----------------
def still(k):
    return (0, 0, 0)


HIDE = (0.01, 0.01, 0.01)
SHOW = (1, 1, 1)


def when(cond):
    return lambda k: SHOW if cond(k) else HIDE


def paddle(anim, beats, reach, lift):
    for n, ph in (("l", 0), ("r", 0.5)):
        p.animate(anim, f"leg_{n}", "rotation", still)
        p.animate(anim, f"leg_{n}", "position",
                  lambda k, ph=ph: (0, lift * max(0, S(TAU * (beats * k + ph))), reach * math.cos(TAU * (beats * k + ph))))


for anim, beats in {"idle": 2, "fly": 4, "happy": 4, "greet": 2, "sleep": 1}.items():
    p.animate(anim, "body", "rotation", still)
    p.animate(anim, "head", "rotation", still)
    p.animate(anim, "jaw", "rotation", still)
    p.animate(anim, "anten_chom", "rotation", lambda k, b=beats: (0, 0, 22.5 * round(0.9 * S(TAU * b * k / 2))))
    p.animate(anim, "body", "position", lambda k, b=beats: (0, 0.35 * S(TAU * b * k / 2), 0))
    for n in ("l", "r"):
        p.animate(anim, f"wing_{n}", "rotation", still)
        p.animate(anim, f"float_ban_{n}", "scale", lambda k: HIDE)
    for b in ("float_ca", "float_nhac", "float_bong"):
        p.animate(anim, b, "scale", lambda k: HIDE)
    p.animate(anim, "circle", "scale", lambda k: (1 + 0.03 * S(TAU * 2 * k), 1, 1 + 0.03 * S(TAU * 2 * k)))
paddle("idle", 2, 0.5, 0.4)
paddle("fly", 4, 1.3, 1)
paddle("happy", 4, 0.8, 0.6)
paddle("greet", 2, 0.5, 0.4)
paddle("sleep", 1, 0.2, 0.15)

# cho: nhin quanh, ca nhay ngang truoc mat
JUMP = (0.5, 0.82)
u_of = lambda k: (k - JUMP[0]) / (JUMP[1] - JUMP[0])
jumping = lambda k: JUMP[0] < k < JUMP[1]
p.animate("idle", "float_ca", "scale", when(jumping))
p.animate("idle", "float_ca", "position",                                    # keyframe X bi dao dau
          lambda k: (3 * u_of(k) - 1.5, 9 * S(math.pi * u_of(k)), 0) if jumping(k) else (-1.5, 0, 0))
p.animate("idle", "float_ca", "rotation",
          lambda k: (0, 0, (-45 if u_of(k) < 0.3 else 45 if u_of(k) > 0.7 else 0)) if jumping(k) else (0, 0, 0))
p.animate("idle", "head", "rotation",
          lambda k: (0, 22.5 if 0.12 < k < 0.3 else 0, -22.5 if 0.58 < k < 0.74 else 0))
p.animate("idle", "jaw", "rotation", lambda k: (22.5 if 0.62 < k < 0.72 else 0, 0, 0))
# boi nhanh: vo canh, lac minh, bot nuoc
flap = lambda k, beats: 22.5 * (1 + round(S(TAU * beats * k)))
p.animate("fly", "body", "position", lambda k: (0, 1.1 * abs(S(TAU * 2 * k)), 0))
p.animate("fly", "head", "rotation", lambda k: (0, 0, 22.5 * round(0.8 * S(TAU * 2 * k))))
p.animate("fly", "wing_l", "rotation", lambda k: (0, 0, flap(k, 4)))
p.animate("fly", "wing_r", "rotation", lambda k: (0, 0, -flap(k, 4)))
for n in ("l", "r"):
    p.animate("fly", f"float_ban_{n}", "scale", lambda k: SHOW)
# vui: nhay len, quac quac, nuoc ban
p.animate("happy", "body", "position", lambda k: (0, 3.4 * abs(S(TAU * 2 * k)), 0))
p.animate("happy", "jaw", "rotation", lambda k: (45 if int(k * 16) % 4 < 2 else 0, 0, 0))
p.animate("happy", "wing_l", "rotation", lambda k: (0, 0, 2 * flap(k, 4)))
p.animate("happy", "wing_r", "rotation", lambda k: (0, 0, -2 * flap(k, 4)))
for n in ("l", "r"):
    p.animate("happy", f"float_ban_{n}", "scale", lambda k: (1 + 0.3 * S(math.pi * k),) * 3)
# chao: vay canh phai, keu quac, not nhac
hi = lambda k: 0.12 < k < 0.88
p.animate("greet", "wing_r", "rotation", lambda k: (0, 0, -(90 + 22.5 * round(S(TAU * 5 * k)))) if hi(k) else (0, 0, 0))
p.animate("greet", "head", "rotation", lambda k: (0, 0, 22.5 if 0.25 < k < 0.75 else 0))
p.animate("greet", "jaw", "rotation", lambda k: (45 if hi(k) and int(k * 16) % 4 < 2 else 0, 0, 0))
p.animate("greet", "float_nhac", "scale", when(hi))
# ngu: rut dau, gat gu, thoi bong bong mui
p.animate("sleep", "head", "position", lambda k: (0, -1 + 0.25 * S(TAU * k), 0.6))
p.animate("sleep", "head", "rotation", lambda k: (0, 0, -22.5))
p.animate("sleep", "anten_chom", "rotation", lambda k: (0, 0, -22.5))
p.animate("sleep", "float_bong", "scale", lambda k: (0.55 + 0.55 * (0.5 - 0.5 * math.cos(TAU * k)),) * 3)

p.spawn_style, p.despawn_style = "drop", "rise"
p.save()

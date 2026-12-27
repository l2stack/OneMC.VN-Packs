"""Drone Buu Ta (thuong): drone tron mat man hinh, mu dua thu, bon canh quat mo, goi qua co tem."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import moving, twinkle

p = Pet(4, "drone_buu_ta", "Drone Buu Ta", "[thuong] may moc",
        "Drone buu ta: mat man hinh LED, mu dua thu, bon canh quat, den canh bao, goi qua dan tem, la thu bay theo")

SHELL, SHELL_D, BLUE, BLUE_D, DARK = "#e8edf2", "#b9c4d2", "#3f8fd2", "#27639a", "#2b313c"
SCREEN, LED, BOX, BOX_D, TAPE, GOLD = "#132232", "#5ff2e0", "#c3915a", "#93683a", "#e8534a", "#f4c542"


def panel(d, t, W, H):
    d.rectangle([0, 0, W, H], fill=SHELL)
    d.rectangle([1, 1, W - 2, H - 2], outline=SHELL_D)
    d.rectangle([0, H - 5, W, H - 4], fill=BLUE)
    for x, y in ((2, 2), (W - 4, 2), (2, H - 9), (W - 4, H - 9)):
        d.point((x, y), fill=DARK)
    for y in (5, 7, 9):
        d.line([(5, y), (11, y)], fill=DARK)


def screen(happy=False):
    """Man hinh: mat LED chop, mieng cuoi, vach quet."""
    def art(t):
        W, H = 21, 14
        img = Image.new("RGBA", (W, H), SCREEN)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W - 1, H - 1], outline="#0a141e")
        scan = int(t * 8) * 2 % H
        d.line([(1, scan), (W - 2, scan)], fill="#1f3d52")
        d.line([(7, 10), (8, 11), (12, 11), (13, 10)], fill=LED)
        for x in (2, W - 4):
            d.rectangle([x, 9, x + 1, 9], fill="#ff7a96")
        d.line([(2, 2), (4, 2)], fill="#ffffff")
        return img
    return moving(art)


def led_eye(t):
    img = Image.new("RGBA", (6, 7))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, 5, 6], radius=2, fill=LED)
    d.rectangle([1, 1, 2, 2], fill="#ffffff")
    d.point((4, 5), fill="#2aa89a")
    return img


def led_lid(d, t, W, H):
    d.line([(0, 4), (2, 2), (3, 2), (5, 4)], fill=LED)


def blades(t):
    """Quat quay nhanh: vet mo tron, hai luoi dam xoay."""
    img = Image.new("RGBA", (24, 24))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 23, 23], fill=(190, 215, 240, 45), outline=(225, 240, 255, 110))
    a = math.degrees(t * TAU / 2)
    for off in (0, 180):
        d.pieslice([1, 1, 22, 22], a + off, a + off + 34, fill=(70, 90, 120, 210))
        d.pieslice([1, 1, 22, 22], a + off + 34, a + off + 60, fill=(120, 150, 190, 110))
    d.ellipse([9, 9, 14, 14], fill=BLUE, outline=BLUE_D)
    return img


blades.animated = True


def crate(label):
    def fn(d, t, W, H):
        d.rectangle([0, 0, W, H], fill=BOX)
        for x in range(1, W, 3):
            d.line([(x, 0), (x, H)], fill="#b5834e")
        d.rectangle([0, 0, W - 1, H - 1], outline=BOX_D)
        d.rectangle([W // 2 - 2, 0, W // 2 + 1, H], fill=TAPE)
        d.line([(W // 2 - 1, 0), (W // 2 - 1, H)], fill="#ff8a80")
        if label:
            d.rectangle([2, H - 8, 10, H - 2], fill="#fffaf0", outline=BOX_D)
            for y in (H - 6, H - 4):
                d.line([(4, y), (8, y)], fill=DARK)
            d.rectangle([W - 8, 2, W - 3, 7], fill="#ffffff", outline=BLUE)
            d.point((W - 6, 4), fill=TAPE)
            d.point((W - 5, 5), fill=TAPE)
    return fn


def letter(d, t, W, H):
    d.rectangle([0, 0, W - 1, H - 1], fill="#fffaf0", outline="#b9a88a")
    d.line([(0, 0), (W // 2, H // 2), (W - 1, 0)], fill="#c9b694")
    d.ellipse([W // 2 - 1, H // 2 - 1, W // 2 + 1, H // 2 + 1], fill=TAPE)


# ---------------- than ----------------
side = draw(21, 18, panel)
p.box("body", (0, 13, 0), (8, 6, 7), SHELL, mat="metal", art={"east": side, "west": side, "south": side})
p.box("body", (0, 16.3, 0), (7, 0.7, 6), SHELL_D, mat="metal")
p.box("body", (0, 9.8, 0), (6.4, 0.6, 5.4), DARK, mat="metal")
p.box("body", (0, 13, -3.65), (7.2, 4.8, 0.4), BLUE, mat="metal")
p.box("body", (0, 13, -3.9), (6.6, 4.4, 0.2), SCREEN, art={"north": screen()})
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.6, 13.6, -4.04), "body")
    p.plane(f"eye_{n}", (s * 1.6, 13.6, -4.05), (1.7, 2), led_eye, glow=True)
    p.bone(f"lid_{n}", (s * 1.6, 13.6, -4.07), "body")
    p.plane(f"lid_{n}", (s * 1.6, 13.6, -4.08), (1.7, 2), draw(6, 7, led_lid), glow=True)
    p.box("body", (s * 4.25, 13, 0), (0.6, 3, 3), BLUE, mat="metal")
    p.box("body", (s * 4.65, 13, 0), (0.3, 1.4, 1.4), LED, mat="glow", glow=True)
# mu dua thu
p.box("body", (0, 17.2, -0.2), (5.6, 1.4, 5), BLUE, mat="cloth")
p.box("body", (0, 16.8, -3.1), (4.4, 0.4, 1.6), BLUE_D, mat="cloth")
p.box("body", (0, 17.3, -2.75), (1.2, 1.1, 0.2), GOLD, mat="gold")
# bon tay quat
for i, (dx, dz) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
    x, z = dx * 7, dz * 5.5
    p.box("body", (dx * 5.2, 14.6, dz * 4.1), (4.8, 0.8, 0.8), DARK, mat="metal", rot=(0, -dx * dz * 45, 0))
    p.box("body", (x, 15.1, z), (1.6, 1.8, 1.6), BLUE, mat="metal")
    p.box("body", (x, 14, z), (0.7, 0.6, 0.7), "#ff5a5a" if dz > 0 else "#7dff8a", mat="glow", glow=True)
    r = p.bone(f"spin{i}", (x, 16.4, z), "body")
    p.box(r, (x, 16.3, z), (0.5, 0.8, 0.5), DARK, mat="metal")
    p.plane(r, (x, 16.75, z), (6.4, 6.4), blades, facing="y")
# ang-ten
p.bone("anten", (1.8, 17.8, 1), "body")
p.box("anten", (1.8, 19.1, 1), (0.3, 2.6, 0.3), DARK, mat="metal")
p.box("anten", (1.8, 20.7, 1), (0.9, 0.9, 0.9), TAPE, mat="glow", rot=(0, 0, 45), glow=True)
# goi qua
g = p.bone("parcel", (0, 9.4, 0), "body")
for dx in (-1.9, 1.9):
    p.box(g, (dx, 8.2, 0), (0.3, 2.8, 0.3), DARK, mat="metal")
    p.box(g, (dx, 9.3, 0), (0.8, 0.5, 0.8), BLUE_D, mat="metal")
front, flank = draw(17, 13, crate(True)), draw(14, 13, crate(False))
p.box(g, (0, 5, 0), (5.6, 4.2, 4.6), BOX, art={"north": front, "south": front, "east": flank, "west": flank, "up": draw(17, 14, crate(False))})
p.box(g, (-0.7, 7.55, 0), (1.3, 0.8, 0.7), TAPE, mat="cloth", rot=(0, 0, -22.5))
p.box(g, (0.7, 7.55, 0), (1.3, 0.8, 0.7), TAPE, mat="cloth", rot=(0, 0, 22.5))
# thu bay theo
env = draw(12, 8, letter)
for i, (x, y, z, rz) in enumerate(((-9.5, 8, 2, 22.5), (9.5, 19, 3, -22.5))):
    f = p.bone(f"float{i}", (x, y, z), "root")
    p.plane(f, (x, y, z), (3, 2), env, (0, 0, rz))
for i, (x, y, z) in enumerate(((-9, 20, -2), (9, 7, -3))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (1.8, 1.8), twinkle(LED), glow=True)

# ---------------- chuyen dong: canh quat nam trong texture, goi dung dua ----------------
for anim, amp in {"idle": 1.0, "fly": 1.7, "happy": 2.2, "greet": 1.4, "sleep": 0.3}.items():
    p.animate(anim, "parcel", "position", lambda k, a=amp: (0.55 * a * S(TAU * k), 0.2 * a * S(TAU * 2 * k), 0.3 * a * S(TAU * 2 * k + 1)))
    p.animate(anim, "body", "position", lambda k, a=amp: (0, 0.5 * a * S(TAU * 2 * k), 0))
    p.animate(anim, "anten", "position", lambda k, a=amp: (0.3 * a * S(TAU * 4 * k), 0, 0))
    p.animate(anim, "anten", "rotation", lambda k: (0, 0, 0))
    for i in range(2):
        p.animate(anim, f"float{i}", "position", lambda k, i=i, a=amp: (0.8 * S(TAU * k + i * 3), 1.2 * a * S(TAU * 2 * k + i * 2), 0))
p.animate("greet", "body", "rotation", lambda k: (0, 0, 22.5 if 0.18 < k < 0.38 else -22.5 if 0.58 < k < 0.78 else 0))
p.animate("happy", "parcel", "position", lambda k: (0, -1.8 * S(math.pi * k) * abs(S(TAU * 3 * k)), 0))
p.animate("happy", "body", "rotation", lambda k: (0, 0, 22.5 if S(TAU * 3 * k) > 0.6 else -22.5 if S(TAU * 3 * k) < -0.6 else 0))
p.animate("sleep", "body", "rotation", lambda k: (22.5, 0, 0))
p.spawn_style, p.despawn_style = "drop", "comet"
p.save()

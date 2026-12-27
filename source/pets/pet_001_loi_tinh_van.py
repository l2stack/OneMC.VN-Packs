"""Loi Tinh Van (su thi): loi tinh the chua tinh van, mot mat, con quay hoi chuyen ba vong, giap pha le."""
import math
from PIL import Image, ImageDraw
from petkit import Pet, S, TAU
from paint import draw
from art import eye, lid, mandala, twinkle, moving

p = Pet(1, "loi_tinh_van", "Loi Tinh Van", "[su thi] loi nang luong",
        "Loi tinh the chua tinh van, mot mat, ba vong con quay chu rune, bon manh giap pha le, dia ngan ha")

VOID, DEEP, MID, LITE, PALE = "#1c1440", "#37256e", "#6b45c8", "#a57bff", "#e4cfff"
GOLD, GOLD_D, GOLD_L, CYAN, PINK = "#f6c453", "#9c6a1c", "#fff0ac", "#74e6ff", "#ff8fe0"


def nebula(seed, socket=False):
    """Mat loi: tinh van xoay cham, sao nhap nhay, vien vang."""
    def art(t):
        W = 18
        img = Image.new("RGBA", (W, W), DEEP)
        px = img.load()
        for y in range(W):
            for x in range(W):
                dx, dy = x - 8.5, y - 8.5
                r, a = math.hypot(dx, dy), math.atan2(dy, dx)
                v = 0.5 + 0.5 * S(2 * a + r * 0.75 - t * TAU + seed)
                if v > 0.78 and r < 9:
                    px[x, y] = (165, 123, 255, 255)
                elif v > 0.5:
                    px[x, y] = (107, 69, 200, 255)
                elif r > 9:
                    px[x, y] = (28, 20, 64, 255)
        d = ImageDraw.Draw(img)
        for i in range(7):                                          # sao
            x, y = (i * 7 + seed * 5) % 14 + 2, (i * 11 + seed * 3) % 14 + 2
            if S(TAU * (t + i / 7)) > 0:
                d.point((x, y), fill="#ffffff")
                if S(TAU * (t + i / 7)) > 0.8:
                    for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        d.point(q, fill=PALE)
        d.rectangle([0, 0, W - 1, W - 1], outline=GOLD_D)
        d.rectangle([1, 1, W - 2, W - 2], outline=GOLD)
        d.line([(1, 1), (W - 2, 1)], fill=GOLD_L)
        for x, y in ((1, 1), (W - 4, 1), (1, W - 4), (W - 4, W - 4)):
            d.rectangle([x, y, x + 2, y + 2], fill=GOLD, outline=GOLD_D)
            d.point((x + 1, y + 1), fill=CYAN)
        if socket:
            d.ellipse([2, 2, W - 3, W - 3], fill=VOID, outline=GOLD)
        return img
    return moving(art)


def gyro(size, main, soft, runes, width=3):
    """Vong rune xoay ngay trong texture nen muot tuyet doi."""
    def art(t):
        ss = 3
        W = size * ss
        img = Image.new("RGBA", (W, W))
        d = ImageDraw.Draw(img)
        c, R = W / 2, W / 2 - ss * 2
        d.ellipse([c - R, c - R, c + R, c + R], outline=main, width=ss * width)
        d.ellipse([c - R + ss * width, c - R + ss * width, c + R - ss * width, c + R - ss * width], outline=soft, width=ss)
        for i in range(runes):
            a = TAU * (i + t) / runes
            x, y = c + (R - ss * width / 2) * math.cos(a), c + (R - ss * width / 2) * S(a)
            r = ss * (2.6 if i % 2 == 0 else 1.6)
            d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=CYAN if i % 2 == 0 else GOLD_L)
        out = img.resize((size, size), Image.LANCZOS)
        out.putalpha(out.getchannel("A").point(lambda v: 0 if v < 70 else 255))
        return out
    return moving(art)


def shard_art(d, t, W, H):
    d.polygon([(W / 2, 0), (W - 1, H * 0.35), (W / 2, H - 1), (0, H * 0.35)], fill=MID, outline=VOID)
    d.polygon([(W / 2, 1), (W - 2, H * 0.35), (W / 2, H * 0.45)], fill=LITE)
    d.polygon([(W / 2, 1), (1, H * 0.35), (W / 2, H * 0.45)], fill=PALE)
    d.polygon([(W / 2, H * 0.45), (W - 2, H * 0.35), (W / 2, H - 2)], fill=DEEP)
    d.line([(W / 2, 1), (W / 2, H - 2)], fill="#ffffff")
    at = (t * 2 % 1) * H
    d.line([(1, at), (W - 2, at - 3)], fill=(255, 255, 255, 230))


shard = draw(9, 17, shard_art, animated=True)

# ---------------- loi ----------------
p.bone("core", (0, 12, 0), "body")
p.box("core", (0, 12, 0), (7, 7, 7), DEEP, glow=True,
      art={"north": nebula(0, True), "south": nebula(3), "east": nebula(1), "west": nebula(2), "up": nebula(4), "down": nebula(5)})
for axis, s in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1)):  # mau tinh the moc ra sau mat
    for off, w, col in ((4.1, 2.6, LITE), (5.3, 1.2, PALE)):
        c = [0, 12, 0]
        c[axis] += s * off
        size = [w, w, w]
        size[axis] = 1.3
        p.box("core", tuple(c), tuple(size), col, mat="crystal", glow=True)
p.bone("eye", (0, 12, -3.55), "core")  # con cua loi: khong bao gio roi khoi mat loi
p.plane("eye", (0, 12, -3.57), (4.6, 5), eye("#c04cff", "#ffd6ff"), glow=True)
p.bone("lid", (0, 12, -3.58), "core")
p.plane("lid", (0, 12, -3.59), (4.6, 5), lid(GOLD_L))

# ---------------- ba vong con quay (xoay trong texture, lat bang co gian) ----------------
for name, size, art_f, rot, z in (("orbitz", 19, gyro(48, GOLD, GOLD_D, 12), (0, 0, 0), 1.2),
                                  ("orbitx", 22, gyro(56, LITE, MID, 16, 2), (45, 0, 0), 0),
                                  ("orbity", 16.5, gyro(42, CYAN, LITE, 8, 2), (0, 45, 0), 0)):
    p.bone(name, (0, 12, z), "body")
    p.plane(name, (0, 12, z), (size, size), art_f, rot, glow=True)

# ---------------- giap pha le quanh loi ----------------
for i, (dx, dy) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
    b = p.bone(f"float{i}", (dx * 6, 12 + dy * 6, -1.5), "body")
    x, y = dx * 6, 12 + dy * 6
    p.plane(b, (x, y, -2.1), (4, 7.4), shard, (0, 0, -dx * dy * 45), glow=True)
    p.box(b, (x, y, -1.5), (2, 2, 1.1), DEEP, mat="crystal")
    p.box(b, (x, y, -1.5), (1.2, 1.2, 1.5), GOLD, mat="gold")
    p.box(b, (x + dx * 1.7, y + dy * 1.7, -1.5), (0.9, 0.9, 0.9), CYAN, mat="crystal", glow=True)
    p.box(b, (x - dx * 1.5, y - dy * 1.5, -1.5), (0.7, 0.7, 0.7), PINK, mat="crystal", glow=True)

# ---------------- ve tinh tinh the + dia ngan ha ----------------
p.bone("spin", (0, 12, 0), "root")
for i in range(3):
    a = TAU * i / 3 + 0.3
    c = (10 * math.cos(a), 5 + i * 1.2, 10 * S(a))
    f = p.bone(f"float_tt{i}", c, "spin")
    p.box(f, c, (1.7, 3, 1.7), MID, mat="crystal")
    p.box(f, (c[0], c[1] + 2, c[2]), (1.1, 1.1, 1.1), LITE, mat="crystal", glow=True)
    p.box(f, (c[0], c[1] + 3, c[2]), (0.6, 0.9, 0.6), PALE, mat="crystal", glow=True)
    p.box(f, (c[0], c[1] - 2, c[2]), (1.1, 1, 1.1), LITE, mat="crystal")
    p.box(f, c, (2.1, 0.55, 2.1), GOLD, mat="gold")
p.bone("galaxy", (0, 1.8, 0), "root")
p.plane("galaxy", (0, 1.8, 0), (18, 18), mandala(48, LITE, CYAN, 6, (120, 80, 220, 60)), facing="y", glow=True)
p.plane("galaxy", (0, 2.8, 0), (11, 11), mandala(30, GOLD_L, PINK, 4, (255, 170, 240, 40)), facing="y", glow=True)
for i, (x, y, z, col) in enumerate(((-9, 21, -2, PINK), (9.5, 19, 2, CYAN), (-10, 6, 3, GOLD_L), (7, 3.5, -5, PALE), (0, 24, 1, GOLD_L), (11, 10, -3, PINK))):
    st = p.bone(f"float_sao{i}", (x, y, z), "root")
    p.plane(st, (x, y, z), (2.6, 2.6), twinkle(col), glow=True)

# ---------------- chuyen dong ----------------
beat = lambda k, n: max(0, S(TAU * n * k)) ** 6
# (nhip tim, do phong, do bung giap, so vong lat z, x, y)
MOOD = {"idle": (4, 0.1, 1.2, 1, 1, 2), "fly": (3, 0.08, 0.5, 1, 1, 1), "happy": (6, 0.18, 3.6, 2, 3, 3),
        "greet": (5, 0.14, 2.6, 1, 2, 2), "sleep": (1, 0.05, -0.8, 0, 0, 0)}
for anim, (n, grow, burst, fz, fx, fy) in MOOD.items():
    p.animate(anim, "core", "scale", lambda k, n=n, g=grow: (1 + g * beat(k, n),) * 3)
    p.animate(anim, "core", "rotation", lambda k: (0, 0, 0))
    p.animate(anim, "core", "position", lambda k: (0, 0.5 * S(TAU * k - 0.7), 0))
    # lat vong kieu con quay: co theo mot truc (muot, khong bi lam tron goc)
    p.animate(anim, "orbitz", "scale", lambda k, f=fz: (abs(math.cos(math.pi * f * k)) * 0.45 + 0.55, 1, 1))
    p.animate(anim, "orbitx", "scale", lambda k, f=fx: (1, 0.12 + 0.88 * abs(math.cos(math.pi * f * k + 0.9)), 1))
    p.animate(anim, "orbity", "scale", lambda k, f=fy: (0.12 + 0.88 * abs(math.cos(math.pi * f * k + 0.3)), 1, 1))
    if anim != "sleep":
        p.animate(anim, "eye", "position", lambda k: (0.5 * S(TAU * k), 0.3 * S(TAU * 2 * k), 0))
    for i, (dx, dy) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
        def out(k, i=i, b=burst, anim=anim):
            if anim in ("happy", "greet"):
                return b * S(math.pi * k) ** 2
            return b * (0.5 + 0.5 * S(TAU * k * (1 if anim == "sleep" else 2) + i * 1.57)) if b > 0 else b
        p.animate(anim, f"float{i}", "position", lambda k, out=out, dx=dx, dy=dy: (dx * out(k), dy * out(k), 0))
    p.animate(anim, "spin", "position", lambda k, anim=anim: (0, 5 * S(math.pi * k) if anim == "happy" else 0.8 * S(TAU * 2 * k), 0))
    p.animate(anim, "galaxy", "scale", lambda k, n=n: (1 + 0.06 * beat(k, n), 1, 1 + 0.06 * beat(k, n)))
p.spawn_style, p.despawn_style = "pop", "ascend"
p.save()

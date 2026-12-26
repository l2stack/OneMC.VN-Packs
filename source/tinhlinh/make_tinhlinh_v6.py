"""Tinh linh pet "Mam Suong" (nhan vat nguyen ban). Chay: python make_tinhlinh.py -> tinhlinh_01_v6.bbmodel
Chi dung cube (tam bieu cam la mat phang) de de dua vao plugin.
"""
import base64, io, json, math, uuid, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

random.seed(5)
uid = lambda: str(uuid.UUID(int=random.getrandbits(128), version=4))
S, C, TAU = math.sin, math.cos, math.tau

SKIN, HAIR, HAIR_D, HAIR_L = (232, 205, 200), (62, 44, 98), (40, 28, 66), (128, 92, 180)
DRESS, DRESS_D, LILAC, GOLD = (46, 36, 68), (30, 23, 46), (90, 60, 138), (176, 146, 208)
LEAF, GLOW, PINK, INK = (84, 62, 128), (184, 132, 255), (188, 112, 160), (24, 16, 40)

D = 2
atlas = Image.new("RGBA", (128, 1024))
cur = [0, 0, 0]
cache, elements, groups, root = {}, [], {}, []


def rgba(c, f=1.0, a=255):
    return tuple(max(0, min(255, round(v * f))) for v in c) + (a,)


def place(img):
    w, h = img.size
    key = (w, h, img.tobytes())
    if key in cache:
        return cache[key]
    if cur[0] + w > atlas.width:
        cur[0], cur[1], cur[2] = 0, cur[1] + cur[2], 0
    x, y = cur[0], cur[1]
    atlas.paste(img, (x, y))
    cur[0] += w
    cur[2] = max(cur[2], h)
    cache[key] = [x, y, x + w, y + h]
    return cache[key]


def bone(name, pivot, parent=None, rot=(0, 0, 0)):
    g = {"name": name, "origin": list(pivot), "rotation": list(rot), "uuid": uid(), "export": True,
         "isOpen": False, "visibility": True, "autouv": 0, "children": []}
    groups[name] = g
    (groups[parent]["children"] if parent else root).append(g)
    return name


def box(parent, c, size, color, rot=(0, 0, 0), pivot=None, arts=None):
    """arts = {mat: anh} thay cho mau phang."""
    frm = [round(c[i] - size[i] / 2, 3) for i in range(3)]
    to = [round(c[i] + size[i] / 2, 3) for i in range(3)]
    sx, sy, sz = size
    dims = {"north": (sx, sy), "south": (sx, sy), "east": (sz, sy), "west": (sz, sy), "up": (sx, sz), "down": (sx, sz)}
    faces = {}
    for f, (a, b) in dims.items():
        im = (arts or {}).get(f) or Image.new("RGBA", (max(1, round(a * D)), max(1, round(b * D))),
                                              rgba(color, 0.88 if f == "down" else 1))
        faces[f] = {"uv": place(im), "texture": 0}
    elements.append({"name": f"{parent}_{len(elements)}", "type": "cube", "uuid": uid(), "from": frm, "to": to,
                     "origin": list(pivot or c), "rotation": list(rot), "faces": faces, "box_uv": False,
                     "autouv": 0, "color": 0})
    groups[parent]["children"].append(elements[-1]["uuid"])


def quad(parent, c, w, h, art):
    """Mat phang quay ve phia truoc (-Z)."""
    x0, x1, y0, y1, z = c[0] - w / 2, c[0] + w / 2, c[1] - h / 2, c[1] + h / 2, c[2]
    u0, v0, u1, v1 = place(art)
    elements.append({"name": parent, "type": "mesh", "uuid": uid(), "origin": [0, 0, 0], "rotation": [0, 0, 0],
                     "color": 0, "vertices": {"a": [x1, y1, z], "b": [x0, y1, z], "c": [x0, y0, z], "d": [x1, y0, z]},
                     "faces": {"f": {"vertices": ["d", "c", "b", "a"], "texture": 0,
                                     "uv": {"a": [u0, v0], "b": [u1, v0], "c": [u1, v1], "d": [u0, v1]}}}})
    groups[parent]["children"].append(elements[-1]["uuid"])


# ---------------- khung xuong ----------------
bone("root", (0, 12, 0))
bone("body", (0, 10, 0), "root")
bone("head", (0, 12.5, 0), "body")


# ---------------- dau: mat 30 x 27 (3 px/don vi) ----------------
def skin_img(w, h):
    return Image.new("RGBA", (w, h), rgba(SKIN))


def face_art():
    im = skin_img(30, 27)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 29, 8], fill=rgba(SKIN, 0.93))
    white = (255, 255, 255, 255)
    for x0 in (4, 18):
        d.line([(x0 + 1, 11), (x0 + 6, 11)], fill=INK + (255,))
        d.rectangle([x0, 12, x0 + 7, 20], fill=INK + (255,))
        d.rectangle([x0 + 1, 13, x0 + 6, 20], fill=(78, 36, 128, 255))
        d.rectangle([x0 + 1, 16, x0 + 6, 20], fill=(134, 70, 190, 255))
        d.rectangle([x0 + 2, 19, x0 + 5, 20], fill=(226, 164, 255, 255))
        d.rectangle([x0 + 3, 15, x0 + 4, 17], fill=INK + (255,))
        d.rectangle([x0 + 1, 13, x0 + 3, 15], fill=white)
        d.point((x0 + 5, 19), fill=white)
    for x in (1, 25):
        d.rectangle([x, 21, x + 3, 22], fill=PINK + (255,))
    d.point([(13, 22), (16, 22)], fill=(150, 66, 80, 255))
    d.line([(14, 23), (15, 23)], fill=(150, 66, 80, 255))
    return im


box("head", (0, 17, 0), (10, 9, 9), SKIN, arts={"north": face_art()})

# tam bieu cam (giau trong dau, animation day ra 0.32)
lid, joy = skin_img(10, 11), skin_img(10, 11)
ImageDraw.Draw(lid).line([(1, 6), (3, 7), (6, 7), (8, 6)], fill=INK + (255,))
ImageDraw.Draw(joy).line([(1, 7), (4, 4), (5, 4), (8, 7)], fill=INK + (255,))
for s, n in ((1, "l"), (-1, "r")):
    for name, art in ((f"lid_{n}", lid), (f"joy_{n}", joy)):
        bone(name, (s * 2.33, 16.17, -4.2), "head")
        quad(name, (s * 2.33, 16.17, -4.2), 3.34, 3.67, art)
mouth = skin_img(8, 5)
m = ImageDraw.Draw(mouth)
m.line([(2, 1), (5, 1)], fill=(150, 56, 74, 255))
m.line([(2, 2), (5, 2)], fill=(150, 56, 74, 255))
m.line([(3, 2), (4, 2)], fill=PINK + (255,))
m.line([(3, 3), (4, 3)], fill=(190, 92, 100, 255))
bone("mouth", (0, 14.1, -4.2), "head")
quad("mouth", (0, 14.1, -4.2), 2.67, 1.67, mouth)

# toc
box("head", (0, 22, 0.2), (11, 1.6, 10.2), HAIR)
box("head", (0, 23.1, 0.4), (8.4, 0.8, 8), HAIR)
box("head", (0, 17.4, 5), (11, 9.6, 1), HAIR)
for s, n in ((1, "l"), (-1, "r")):
    box("head", (s * 5.25, 18, 1.4), (0.8, 8, 6.6), HAIR)
    box("head", (s * 5.25, 20.4, -3.3), (0.8, 2.8, 2.8), HAIR)
    bone(f"puff_{n}", (s * 5.2, 14.5, -2.6), "head")
    box(f"puff_{n}", (s * 5.5, 13.6, -2.8), (1.8, 3.2, 1.8), HAIR)
    box(f"puff_{n}", (s * 5.8, 11.6, -2.8), (1.3, 1.4, 1.3), HAIR_L)
    box(f"puff_{n}", (s * 6.1, 10.5, -2.8), (0.8, 0.9, 0.8), HAIR_L)
    # tai elf: dai, nhon, vuot ra sau va hoi len
    piv, rot = (s * 5.5, 16.6, -0.6), (-18, s * 48, 0)
    bone(f"ear_{n}", piv, "head")
    for dz, dy, w, h, d in ((1.2, 0, 0.8, 2.3, 2.6), (3.5, 0.15, 0.7, 1.7, 2.2), (5.4, 0.4, 0.6, 1.1, 1.8),
                            (6.9, 0.65, 0.5, 0.6, 1.4), (7.9, 0.85, 0.4, 0.3, 0.8)):
        box(f"ear_{n}", (piv[0], piv[1] + dy, piv[2] + dz), (w, h, d), SKIN, rot, piv)
    box(f"ear_{n}", (piv[0] + s * 0.45, piv[1] + 0.1, piv[2] + 2.6), (0.15, 0.8, 3.8), PINK, rot, piv)
    box(f"ear_{n}", (piv[0] + s * 0.5, piv[1] - 1, piv[2] + 2), (0.5, 0.8, 0.5), GOLD, rot, piv)
for x, w, h, z in ((-4.4, 2.2, 3.6, -4.75), (-2.4, 2.2, 2.6, -4.95), (-0.3, 2.3, 3.2, -4.75),
                   (1.9, 2.2, 2.3, -4.95), (4.2, 2.6, 3.8, -4.75)):
    box("head", (x, 22.6 - h / 2, z), (w, h, 0.6), HAIR)
    box("head", (x, 22.6 - h - 0.3, z), (w * 0.45, 0.6, 0.5), HAIR_L)
# mam la phat sang
bone("sprout", (0, 23.4, 0), "head")
box("sprout", (0, 24.7, 0), (0.6, 2.8, 0.6), LEAF)
for s in (1, -1):
    box("sprout", (s * 1.5, 26.2, 0), (2.6, 0.5, 1.8), LEAF, (0, 0, s * 24), (0, 25.8, 0))
    box("sprout", (s * 3, 26.9, 0), (1, 0.4, 1), HAIR_L, (0, 0, s * 30), (0, 25.8, 0))
box("sprout", (0, 27.6, 0), (1.4, 1.4, 1.4), GLOW, (45, 45, 0))
# hoa cai
for dx, dy in ((-0.7, 0), (0.7, 0), (0, -0.7), (0, 0.7)):
    box("head", (4 + dx, 21.4 + dy, -5.2 - abs(dx) * 0.05), (1, 1, 0.5), PINK)
box("head", (4, 21.4, -5.55), (0.7, 0.7, 0.4), GOLD)

# ---------------- than thon, cao ----------------
HEAD_UP, HEAD_K, NECK = 3.6, 0.77, (0, 16.1, 0)
head_ids = []
def walk_(g):
    for ch in g["children"]:
        if isinstance(ch, str):
            head_ids.append(ch)
        else:
            walk_(ch)
def fit(p):  # doi dau len co moi va thu nho nhe
    return [round(NECK[i] + (p[i] + (HEAD_UP if i == 1 else 0) - NECK[i]) * HEAD_K, 3) for i in range(3)]
def fit_group(g):
    g["origin"] = fit(g["origin"])
    for ch in g["children"]:
        if not isinstance(ch, str):
            fit_group(ch)
walk_(groups["head"])
fit_group(groups["head"])
for e in elements:
    if e["uuid"] in head_ids:
        if e["type"] == "cube":
            for k in ("from", "to", "origin"):
                e[k] = fit(e[k])
        else:
            e["vertices"] = {k: fit(v) for k, v in e["vertices"].items()}
groups["body"]["origin"] = [0, 13, 0]

box("body", (0, 14.7, 0), (4.2, 3, 2.8), DRESS)
box("body", (0, 16.1, 0), (4.7, 0.6, 3.3), LILAC)
box("body", (0, 15.4, -1.65), (1, 1, 0.5), GLOW, (0, 0, 45))
box("body", (0, 12.6, 0), (3.3, 1.5, 2.3), DRESS_D)
box("body", (0, 11.7, 0), (4.3, 0.6, 3.1), GOLD)
box("body", (0, 11, 0), (4.6, 1.2, 3.2), DRESS)
for i in range(8):
    a = TAU * i / 8
    x, z = -S(a) * 2.3, -C(a) * 1.7
    name = bone(f"petal{i}", (x, 11.4, z), "body", (0, math.degrees(a), 0))
    col = DRESS if i % 2 else LILAC
    long = 0 if i in (0, 1, 7) else 1.2
    box(name, (x, 9.3 - long / 2, z), (2.3, 4 + long, 0.45), col, (0, math.degrees(a), 0), (x, 11.4, z))
    box(name, (x, 6.8 - long, z), (1.3, 1, 0.4), col, (0, math.degrees(a), 0), (x, 11.4, z))

for s, n in ((1, "l"), (-1, "r")):
    bone(f"arm_{n}", (s * 2.3, 15.6, 0), "body")
    box(f"arm_{n}", (s * 2.8, 15.2, 0), (1.6, 1.5, 1.8), LILAC)
    box(f"arm_{n}", (s * 2.9, 13.4, 0), (1.15, 2.6, 1.2), SKIN)
    box(f"arm_{n}", (s * 3, 11.3, 0), (1.35, 2.2, 1.4), DRESS)
    box(f"arm_{n}", (s * 3, 12.4, 0), (1.55, 0.35, 1.6), GOLD)
    box(f"arm_{n}", (s * 3.05, 9.8, 0), (1, 1, 1.1), SKIN)
    bone(f"leg_{n}", (s * 1.1, 10.8, 0), "body")
    box(f"leg_{n}", (s * 1.1, 9.1, 0), (1.5, 3.4, 1.6), SKIN)
    box(f"leg_{n}", (s * 1.1, 6.3, 0), (1.4, 2.6, 1.5), DRESS_D)
    box(f"leg_{n}", (s * 1.1, 7.6, 0), (1.65, 0.35, 1.75), GOLD)
    box(f"leg_{n}", (s * 1.1, 4.5, -0.1), (1.6, 1.6, 1.8), LILAC)
    box(f"leg_{n}", (s * 1.1, 3.9, -0.9), (1.5, 0.8, 1.2), DRESS)


# ---------------- canh trong suot ----------------
# thuy tinh thach anh tim: than trong, vien va gan sang
RIM, DEEP, AMETHYST, LIGHT, SHINE = (111, 66, 184, 240), (98, 52, 172, 135), (138, 86, 208, 115), (178, 130, 236, 120), (232, 208, 255, 240)


def wing(w, h, flip, covert=False):
    """Canh buom thuy tinh: vai phien long to ban, mui nhon."""
    W, H = round(w * 5), round(h * 5)
    im = Image.new("RGBA", (W, H))
    root_ = (1, H * 0.5)
    tips = [(1.0, 0.0), (0.92, 0.55), (0.56, 0.99)]
    if covert:
        tips = [(0.98, 0.20), (0.70, 0.78)]
    for i in reversed(range(len(tips))):
        tx, ty = tips[i][0] * (W - 1), tips[i][1] * (H - 1)
        dx, dy = tx - root_[0], ty - root_[1]
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L
        half = H * 0.23
        side = lambda k, m: (root_[0] + dx * k + nx * half * m, root_[1] + dy * k + ny * half * m)
        layer = Image.new("RGBA", (W, H))  # tron alpha de cac phien nhin xuyen nhau
        d = ImageDraw.Draw(layer)
        d.polygon([root_, side(0.38, -0.85), side(0.68, -0.72), (tx, ty), side(0.66, 0.9), side(0.34, 0.95)],
                  fill=LIGHT if covert else (DEEP if i % 2 else AMETHYST), outline=RIM)
        d.polygon([side(0.3, -0.45), side(0.62, -0.42), side(0.82, 0), side(0.5, -0.05)], fill=LIGHT)
        d.line([root_, side(0.55, 0.05), (tx, ty)], fill=SHINE)
        for k in (0.34, 0.56):  # gan canh
            d.line([side(k, 0.03), side(k + 0.17, 0.55)], fill=(206, 170, 250, 185))
            d.line([side(k, 0.03), side(k + 0.17, -0.45)], fill=(206, 170, 250, 140))
        im.alpha_composite(layer)
    d = ImageDraw.Draw(im)
    d.line([root_, (W * 0.45, H * 0.17), (W - 1, 0)], fill=SHINE, width=2 if not covert else 1)
    for fx, fy in ((0.62, 0.22), (0.72, 0.52), (0.4, 0.72)):  # lap lanh
        x, y = int(W * fx), int(H * fy)
        if im.getpixel((x, y))[3]:
            d.line([(x - 1, y), (x + 1, y)], fill=SHINE)
            d.line([(x, y - 1), (x, y + 1)], fill=SHINE)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


PAD = 4


def halo(art):
    """Quang sang mem quanh canh."""
    big = Image.new("RGBA", (art.width + PAD * 2, art.height + PAD * 2))
    big.paste(art, (PAD, PAD))
    a = big.getchannel("A").point(lambda v: 255 if v else 0).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(2))
    glow = Image.new("RGBA", big.size, (196, 128, 255, 0))
    glow.putalpha(a.point(lambda v: int(v * 0.45) // 12 * 12))
    glow.alpha_composite(big)
    return glow


blank = Image.new("RGBA", (1, 1))
# (goc canh y, z, rong, cao, do nghieng): vai, lung, eo
WINGS = ((16.4, 6.4, 12, 7.5, 36), (13.8, 6.2, 10.5, 6, 0), (10.2, 4.4, 7.5, 4.4, -46))
for s, n in ((1, "l"), (-1, "r")):
    for k, (y, z, w, h, tilt) in enumerate(WINGS):
        root_ = (s * 1.2, y, z)
        name = bone(f"wing_{n}{k}", root_, "body")
        for covert, scale, dz in ((False, 1.0, 0.0), (True, 0.6, -0.3)):
            ww, hh = w * scale, h * scale
            art = wing(ww, hh, s > 0, covert) if covert else halo(wing(ww, hh, s > 0, covert))
            arts = {f: blank for f in ("north", "south", "east", "west", "up", "down")}
            arts["north"], arts["south"] = art, art.transpose(Image.FLIP_LEFT_RIGHT)
            box(name, (root_[0] + s * ww / 2, y + hh * 0.1, z + dz), (ww + (0 if covert else PAD * 0.4), hh + (0 if covert else PAD * 0.4), 0.05), GLOW, (0, 0, s * tilt), root_, arts)

# ---------------- hat lap lanh ----------------
SPARK_N = 18


def star(bn, c, r, col):
    box(bn, c, (r, r * 0.22, r * 0.22), col)
    box(bn, c, (r * 0.22, r, r * 0.22), col)
    box(bn, c, (r * 0.4, r * 0.4, r * 0.4), (244, 232, 255), (0, 0, 45))


for i in range(SPARK_N):
    sd = 1 if i % 2 else -1
    band = (i // 2) % 3
    reach = 5 + (i * 3.7) % 8
    y0 = (19.5, 15, 9.8)[band] + ((i * 2.3) % 4 - 2)
    if band == 2:
        reach = 3.5 + (i * 1.7) % 4.5
    c = (sd * reach, y0, 7.6 + (i % 3) * 0.7)
    bone(f"wing_spark{i}", c, "body")
    star(f"wing_spark{i}", c, 1.3 if i % 3 == 0 else 0.85, GLOW if i % 4 else (226, 190, 255))


def sparks(add, w, cyc=2):
    for i in range(SPARK_N):
        ph = lambda t, i=i: (w(t, cyc) / TAU + i * 0.377) % 1
        add(f"wing_spark{i}", lambda t, ph=ph: (max(0.01, S(math.pi * ph(t)) ** 3),) * 3, "scale")
        add(f"wing_spark{i}", lambda t, ph=ph: (0, 0.8 - 2.2 * ph(t), 0), "position")
        add(f"wing_spark{i}", lambda t, ph=ph: (0, 0, 90 * ph(t)))


# ---------------- ba tinh the bay quanh ----------------
bone("orbit", (0, 12, 0), "root")
AME, AME_D, AME_L, WHITE = (150, 92, 222), (92, 52, 156), (200, 160, 255), (244, 232, 255)
for i in range(3):
    a = TAU * i / 3
    c = (S(a) * 11.5, (6.0, 9.0, 7.4)[i], C(a) * 11.5)
    x, y, z = c
    g = bone(f"gem{i}", c, "orbit")
    if i == 0:  # cum pha le
        box(g, (x, y, z), (1.2, 2.6, 1.2), AME, (0, 45, 0))
        box(g, (x, y + 1.6, z), (0.85, 0.85, 0.85), AME_L, (45, 0, 45))
        box(g, (x, y - 1.6, z), (0.85, 0.85, 0.85), AME_D, (45, 0, 45))
        for sx in (1, -1):
            box(g, (x + sx * 1.05, y - 0.5, z), (0.7, 1.8, 0.7), AME_L if sx > 0 else AME_D, (0, 0, -sx * 28))
            box(g, (x + sx * 1.5, y + 0.45, z), (0.45, 0.45, 0.45), WHITE, (45, 0, 45))
    elif i == 1:  # trang khuyet ngam sao nho
        for k in range(9):
            t_ = math.radians(70 + k * 27.5)
            th = 0.35 + 0.85 * S(math.pi * (k + 0.5) / 9)
            box(g, (x + C(t_) * 1.7, y + S(t_) * 1.7, z), (th, th, 0.6), AME_L if k % 2 else AME, (0, 0, math.degrees(t_)))
        star(g, (x + 0.9, y + 0.2, z), 1.2, AME_L)
    else:  # ngoi sao pha le
        box(g, (x, y, z), (1.3, 1.3, 0.7), AME, (0, 0, 45))
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            long = 1.5 if dy > 0 else 1.1
            box(g, (x + dx * 1.2, y + dy * 1.2, z), (long if dx else 0.55, long if dy else 0.55, 0.45), AME_L)
            box(g, (x + dx * 2.15, y + dy * (2.3 if dy > 0 else 2.0), z), (0.3, 0.3, 0.3), WHITE, (0, 0, 45))
        box(g, (x, y, z - 0.45), (0.6, 0.6, 0.3), WHITE, (0, 0, 45))
    sat = bone(f"gemsat{i}", c, g)
    for k in range(4):  # manh vun xoay quanh
        b = TAU * k / 4
        q = (x + S(b) * 2.8, y + S(b * 2 + i) * 0.7, z + C(b) * 2.8)
        box(sat, q, (0.45, 0.75, 0.45), (AME_L, WHITE, AME, AME_L)[k], (0, 45, 20))


# ---------------- animation ----------------
def bump(t, c, w):
    d = abs(t - c) / w
    return 0.5 + 0.5 * C(math.pi * d) if d < 1 else 0


def hold(t, a, b, e=0.25):
    k = max(0, min((t - a) / e, (b - t) / e, 1))
    return k * k * (3 - 2 * k)


ORBIT_DIR, ORBIT_OFF = -1, -90  # huong quay mat khi bay vong


SIZE = 1.35


def animation(name, L, fill, loop="loop"):
    anim = {}
    n = int(L * 24)

    def add(b, fn, channel="rotation", times=None, interp="catmullrom"):
        a = anim.setdefault(groups[b]["uuid"], {"name": b, "type": "bone", "keyframes": []})
        for t in times or [i / n * L for i in range(n + 1)]:
            u = t
            x, y, z = fn(u)
            a["keyframes"].append({"channel": channel, "uuid": uid(), "time": round(t, 4), "interpolation": interp,
                                   "data_points": [{"x": round(x, 3), "y": round(y, 3), "z": round(z, 3)}]})

    def face(blinks=(), joys=(), mouths=()):
        """Moi khoang (bat dau, ket thuc): tam duoc day ra truoc."""
        for bones, spans in ((("lid_l", "lid_r"), blinks), (("joy_l", "joy_r"), joys), (("mouth",), mouths)):
            keys = {0.0: 0.0, L: 0.0}
            for a, b in spans:
                keys[a] = -0.32
                if b < L:
                    keys[b] = 0.0
                else:
                    keys[L] = -0.32
            ts = sorted(keys)
            for bn in bones:
                add(bn, lambda t: (0, 0, keys[t]), "position", ts, "step")

    fill(add, face, lambda t, k=1: TAU * t / L * k)
    return {"uuid": uid(), "name": name, "loop": loop, "length": L, "snapping": 24, "animators": anim}


def flutter(add, w, beats, amp=32, legs=True, spin=1, gems=True):
    """Phan chung: vo canh, canh vay, mam la, tinh the."""
    for s, n in ((1, "l"), (-1, "r")):
        for k in range(3):  # ba canh dap lech nhip tu tren xuong
            add(f"wing_{n}{k}", lambda t, s=s, k=k: (0, s * (24 + amp * 0.45 * (1 - 0.15 * k) * S(w(t, beats) - 0.7 * k)),
                                                     s * (4 - k) * S(w(t, beats) - 0.6 - 0.7 * k)))
        add(f"puff_{n}", lambda t, s=s: (4 * S(w(t, 2) - 1), 0, s * (3 + 4 * S(w(t, 2) - 0.6))))
        if legs:
            add(f"leg_{n}", lambda t, s=s: (8 + 9 * S(w(t, 2) - s), 0, 0))
    for i in range(8):
        a = TAU * i / 8
        add(f"petal{i}", lambda t, a=a: (-(7 + 5 * S(w(t, 2) - a)) * C(a), 0, -(7 + 5 * S(w(t, 2) - a)) * S(a)))
    add("sprout", lambda t: (5 * S(w(t, 2) - 1.2), 0, 8 * S(w(t) - 0.5)))
    sparks(add, w, max(1, round(beats / 4)))
    if gems:
        for i in range(3):
            add(f"gemsat{i}", lambda t: (0, 360 * w(t, 2) / TAU, 0))
            add(f"gem{i}", lambda t, i=i: (0, 360 * w(t) / TAU, 8 * S(w(t, 2) + i)))
        add("orbit", lambda t: (0, 360 * spin * w(t) / TAU, 0))
        for i in range(3):
            add(f"gem{i}", lambda t, i=i: (0, 1.4 * S(w(t, 2) + i * 2.1), 0), "position")


def idle(add, face, w):
    flutter(add, w, 6)
    add("root", lambda t: (0, 1.2 * S(w(t)), 0), "position")
    add("body", lambda t: (3 * S(w(t) - 0.6), 6 * S(w(t)), 0))
    add("head", lambda t: (-3 * S(w(t) - 1.1), 8 * S(w(t) - 0.4), 6 * S(w(t))))
    for s, n in ((1, "l"), (-1, "r")):
        add(f"arm_{n}", lambda t, s=s: (0, 0, s * (18 + 7 * S(w(t) - 1))))
    face(blinks=((1.0, 1.12), (2.6, 2.72)))


def fly(add, face, w):
    flutter(add, w, 4, 42, legs=False)
    add("root", lambda t: (0, 0.9 * S(w(t, 2)), 0), "position")
    add("body", lambda t: (30 + 4 * S(w(t, 2)), 0, 5 * S(w(t))))
    add("head", lambda t: (-16 - 3 * S(w(t, 2) - 0.8), 0, -3 * S(w(t))))
    for s, n in ((1, "l"), (-1, "r")):
        add(f"arm_{n}", lambda t, s=s: (38 + 8 * S(w(t, 2) - 1), 0, s * 22))
        add(f"leg_{n}", lambda t, s=s: (30 + 14 * S(w(t, 2) + s), 0, 0))
    face(mouths=((0, 1.2),))


def orbit_player(add, face, w):
    """Bay vong quanh nguoi choi: nguoi choi o (0,0), ban kinh 24 don vi."""
    flutter(add, w, 12, 42, legs=False, spin=3)
    R = 24 / SIZE
    add("root", lambda t: (R * S(w(t)), 4 * S(w(t, 3)), -R * C(w(t))), "position")
    add("root", lambda t: (0, ORBIT_DIR * math.degrees(w(t)) + ORBIT_OFF, 0))
    add("body", lambda t: (22 + 4 * S(w(t, 6)), 0, 12))
    add("head", lambda t: (-9, 14 + 6 * S(w(t, 2)), -6))
    for s, n in ((1, "l"), (-1, "r")):
        add(f"arm_{n}", lambda t, s=s: (30, 0, s * 30))
        add(f"leg_{n}", lambda t, s=s: (28 + 12 * S(w(t, 6) + s), 0, 0))
    face(joys=((2.0, 3.2),), mouths=((2.0, 3.2),))


def happy(add, face, w):
    L = 2.0
    flutter(add, w, 8, 44)
    add("root", lambda t: (0, 7 * S(math.pi * t / L) ** 2, 0), "position")
    add("root", lambda t: (0, 360 * (lambda k: k * k * (3 - 2 * k))(max(0, min(1, (t - 0.3) / 1.4))), 0))
    add("body", lambda t: (-8 * hold(t, 0.2, 1.8), 0, 0))
    add("head", lambda t: (-8 * hold(t, 0.2, 1.8), 0, 10 * S(w(t, 2))))
    for s, n in ((1, "l"), (-1, "r")):
        add(f"arm_{n}", lambda t, s=s: (0, 0, s * (18 + 118 * hold(t, 0.15, 1.85, 0.3))))
    face(joys=((0.2, 1.8),), mouths=((0.2, 1.8),))


def greet(add, face, w):
    L = 2.4
    flutter(add, w, 6)
    add("root", lambda t: (0, 1.2 * S(w(t)), 0), "position")
    add("body", lambda t: (0, 0, -6 * hold(t, 0.2, 2.2, 0.4)))
    add("head", lambda t: (0, 0, -14 * hold(t, 0.2, 2.2, 0.4)))
    add("arm_r", lambda t: (0, 0, -18 - hold(t, 0.15, 2.25, 0.35) * (112 + 26 * S(w(t, 5)))))
    add("arm_l", lambda t: (0, 0, 18))
    face(joys=((0.5, 1.9),), mouths=((0.3, 2.1),))


def sleep(add, face, w):
    br = lambda t: S(w(t))
    sparks(add, w, 1)
    for i in range(3):
        add(f"gemsat{i}", lambda t: (0, 360 * w(t) / TAU, 0))
    for s, n in ((1, "l"), (-1, "r")):
        for k in range(3):
            add(f"wing_{n}{k}", lambda t, s=s, k=k: (0, s * (50 - 4 * k + 5 * br(t)), -s * (20 - 5 * k)))
        add(f"arm_{n}", lambda t, s=s: (-34, 0, -s * 6))
        add(f"leg_{n}", lambda t, s=s: (-62 - 3 * br(t), s * 8, 0))
        add(f"puff_{n}", lambda t: (-6, 0, 0))
        add(f"ear_{n}", lambda t, s=s: (0, 0, -s * 16))
    add("root", lambda t: (0, -3 + 0.6 * br(t), 0), "position")
    add("body", lambda t: (-6 + 2 * br(t), 0, 0))
    add("head", lambda t: (16 + 3 * br(t), 0, 13))
    add("sprout", lambda t: (28 + 4 * br(t), 0, 10))
    add("orbit", lambda t: (0, 360 * w(t) / TAU, 0))
    for i in range(3):
        add(f"gem{i}", lambda t, i=i: (0, -4 + 0.6 * S(w(t) + i), 0), "position")
    face(blinks=((0, 4.0),))


def spawn(add, face, w):
    L = 1.6
    pop = lambda t: (lambda k: max(0.01, k * (1 + 0.35 * S(math.pi * k))))(min(1, t / 0.9))
    flutter(add, w, 8, 40, spin=2)
    add("root", lambda t: (pop(t),) * 3, "scale")
    add("root", lambda t: (0, -360 * (1 - min(1, t / 1.0)) ** 2, 0))
    for s, n in ((1, "l"), (-1, "r")):
        add(f"arm_{n}", lambda t, s=s: (0, 0, s * (18 + 110 * bump(t, 1.1, 0.45))))
    face(joys=((0.9, 1.45),), mouths=((0.9, 1.45),))


animations = [animation("idle", 4.0, idle), animation("fly", 1.2, fly), animation("orbit_player", 6.0, orbit_player),
              animation("happy", 2.0, happy), animation("greet", 2.4, greet), animation("sleep", 4.0, sleep),
              animation("spawn", 1.6, spawn, "once")]

# ---------------- bay luon tai cho ----------------
def hover(add, face, w):
    flutter(add, w, 10, 40, legs=False)
    add("root", lambda t: (5 * S(w(t)), 2.2 * S(w(t, 2)), 2.5 * S(w(t, 2))), "position")
    add("root", lambda t: (0, 24 * S(w(t)), 0))
    add("body", lambda t: (8 + 5 * S(w(t, 2)), 0, 11 * C(w(t))))
    add("head", lambda t: (-6, -12 * S(w(t) - 0.5), -8 * C(w(t) - 0.4)))
    for s_, n in ((1, "l"), (-1, "r")):
        add(f"arm_{n}", lambda t, s_=s_: (12 * S(w(t, 2)), 0, s_ * (42 + 14 * S(w(t) - s_))))
        add(f"leg_{n}", lambda t, s_=s_: (16 + 14 * S(w(t, 2) + s_ * 1.3), 0, 0))
    face(blinks=((0.8, 0.92),), joys=((2.6, 3.8),), mouths=((2.6, 3.8),))


animations.append(animation("hover", 5.0, hover))


# ---------------- dem chuyen canh / despawn ----------------
def first_pose(anim):
    pose = {}
    for an in anim["animators"].values():
        for k in an["keyframes"]:
            if k["time"] == 0:
                p = k["data_points"][0]
                pose[(an["name"], k["channel"])] = (p["x"], p["y"], p["z"])
    return pose


POSE = {a["name"]: first_pose(a) for a in animations}
FACE = ("lid_", "joy_", "mouth")
smooth = lambda k: k * k * (3 - 2 * k)


def bridge(name, src, dst, L, beat=22, extra=None):
    """Noi khung dau cua src sang khung dau cua dst; extra cong them chuyen dong."""
    A, B, extra = POSE[src], POSE[dst], extra or {}

    def fill(add, face, w):
        for key in sorted(set(A) | set(B) | set(extra)):
            bn, ch = key
            rest = (1, 1, 1) if ch == "scale" else (0, 0, 0)
            a, b = A.get(key, rest), B.get(key, rest)

            def fn(t, a=a, b=b, bn=bn, ch=ch, key=key):
                u = t / L
                if bn.startswith(FACE):
                    return extra[key](u) if key in extra else a if u < 0.5 else b
                v = [a[i] + (b[i] - a[i]) * smooth(u) for i in range(3)]
                if key in extra:
                    e = extra[key](u)
                    v = [v[i] * e[i] for i in range(3)] if ch == "scale" else [v[i] + e[i] for i in range(3)]
                if ch == "rotation" and bn.startswith("wing_") and bn[5] in "lr":  # vo canh khi chuyen
                    v[1] += (1 if bn[5] == "l" else -1) * beat * S(math.pi * u) * max(0, S(u * TAU * 2))
                return tuple(v)

            add(bn, fn, ch, None, "step" if bn.startswith(FACE) else "catmullrom")

    return animation(name, L, fill, "hold")


dip = lambda amp: (lambda u: (0, -amp * S(math.pi * u) * (1 - u), 0))
for name, src, dst, L, ex in (
        ("idle_to_fly", "idle", "fly", 0.5, {("root", "position"): dip(3)}),
        ("fly_to_idle", "fly", "idle", 0.6, {("body", "rotation"): lambda u: (-14 * S(math.pi * u), 0, 0)}),
        ("idle_to_hover", "idle", "hover", 0.5, {}),
        ("hover_to_idle", "hover", "idle", 0.5, {}),
        ("idle_to_orbit", "idle", "orbit_player", 0.8, {("root", "position"): lambda u: (0, 5 * S(math.pi * u), 0)}),
        ("orbit_to_idle", "orbit_player", "idle", 0.8, {("root", "position"): lambda u: (0, 5 * S(math.pi * u), 0)}),
        ("idle_to_sleep", "idle", "sleep", 1.4, {("head", "rotation"): lambda u: (10 * S(u * TAU) * (1 - u), 0, 0)}),
        ("sleep_to_idle", "sleep", "idle", 1.4, {("body", "rotation"): lambda u: (-12 * S(math.pi * u), 0, 0)})):
    animations.append(bridge(name, src, dst, L, extra=ex))

# despawn: vay tay tam biet (0 - 1.8 s), roi moi bien mat (1.8 - 3.2 s)
BYE_L, BYE = 3.2, 1.8
T = lambda u: u * BYE_L
wave = lambda u: hold(T(u), 0.1, BYE + 0.15, 0.35)
v_ = lambda u: max(0, min(1, (T(u) - BYE) / (BYE_L - BYE)))  # tien do bien mat
gone = lambda v: 1 + 0.3 * S(math.pi * v / 0.45) if v < 0.45 else max(0.01, 1 - smooth((v - 0.45) / 0.55))
smile = lambda u: (0, 0, -0.32 if 0.3 < T(u) < BYE + 0.4 else 0)
out = {("root", "scale"): lambda u: (gone(v_(u)),) * 3,
       ("root", "rotation"): lambda u: (0, 720 * v_(u) ** 3, 0),
       ("root", "position"): lambda u: (0, 7 * smooth(v_(u)), 0),
       ("body", "rotation"): lambda u: (7 * bump(T(u), 1.5, 0.35), 0, -6 * wave(u)),
       ("head", "rotation"): lambda u: (10 * bump(T(u), 1.5, 0.35), 0, -13 * wave(u)),
       ("arm_r", "rotation"): lambda u: (-30 * wave(u), 0, -wave(u) * (82 + 28 * S(TAU * 2.1 * T(u))) - 120 * bump(v_(u), 0.3, 0.3)),
       ("arm_l", "rotation"): lambda u: (0, 0, 120 * bump(v_(u), 0.3, 0.3)),
       ("joy_l", "position"): smile, ("joy_r", "position"): smile, ("mouth", "position"): smile}
animations.append(bridge("despawn", "idle", "idle", BYE_L, 24, out))

def longer(y):  # keo dai chan, phan tren dich len theo
    return y if y <= 4.9 else 4.9 + (y - 4.9) * 1.4 if y <= 10.8 else y + 0.4 * 5.9
gem_ids = {c for n_, g in groups.items() if n_.startswith("gem") for c in g["children"] if isinstance(c, str)}
wing_ids = {c for n_, g in groups.items() if n_.startswith("wing") for c in g["children"] if isinstance(c, str)}
for e in elements:
    if e["uuid"] in wing_ids:
        for k in ("from", "to", "origin"):
            e[k] = [e[k][0], round(e[k][1] + 0.4 * 5.9, 3), e[k][2]]
    if e["uuid"] in gem_ids or e["uuid"] in wing_ids:
        continue
    if e["type"] == "cube":
        for k in ("from", "to", "origin"):
            e[k] = [e[k][0], round(longer(e[k][1]), 3), e[k][2]]
    else:
        e["vertices"] = {k: [p[0], longer(p[1]), p[2]] for k, p in e["vertices"].items()}
for g in groups.values():
    if g["name"].startswith("wing"):
        g["origin"] = [g["origin"][0], round(g["origin"][1] + 0.4 * 5.9, 3), g["origin"][2]]
    elif not g["name"].startswith("gem"):
        g["origin"] = [g["origin"][0], round(longer(g["origin"][1]), 3), g["origin"][2]]
for e in elements:
    if e["type"] == "cube":
        for k in ("from", "to", "origin"):
            e[k] = [round(v * SIZE, 3) for v in e[k]]
    else:
        e["vertices"] = {k: [v * SIZE for v in p] for k, p in e["vertices"].items()}
for g in groups.values():
    g["origin"] = [round(v * SIZE, 3) for v in g["origin"]]
for an in animations:
    for a in an["animators"].values():
        for k in a["keyframes"]:
            if k["channel"] == "position":
                for p in k["data_points"]:
                    for ax in "xyz":
                        p[ax] = round(p[ax] * SIZE, 3)

H = 1
while H < cur[1] + cur[2]:
    H *= 2
buf = io.BytesIO()
atlas.crop((0, 0, atlas.width, H)).save(buf, "PNG")
model = {
    "meta": {"format_version": "4.10", "model_format": "free", "box_uv": False},
    "name": "tinhlinh_01_v6", "resolution": {"width": atlas.width, "height": H},
    "elements": elements, "outliner": root,
    "textures": [{"name": "tinhlinh_01_v6.png", "id": "0", "uuid": uid(), "width": atlas.width, "height": H,
                  "uv_width": atlas.width, "uv_height": H,
                  "source": "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()}],
    "animations": animations,
}
out = Path(__file__).with_name("tinhlinh_01_v6.bbmodel")
out.write_text(json.dumps(model), encoding="utf-8")
print(out, len(elements), "elements", len(groups), "bones", f"atlas {atlas.width}x{H}")

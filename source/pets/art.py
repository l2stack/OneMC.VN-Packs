"""Tranh pixel dung chung: mat, mi, tran phap, tia set, lua, sao, may, canh."""
import math
from PIL import Image, ImageDraw, ImageOps
from paint import draw, pix, hexa, tone

S, TAU = math.sin, math.tau


def moving(fn):
    fn.animated = True
    return fn


def eye(iris, light, edge="#1c1230", slit=False, white="#ffffff"):
    """Mat anime 11x12: mi dam, long den chuyen mau, hai diem sang."""
    c = {"k": edge, "d": tone(hexa(iris), -0.45), "v": hexa(iris), "l": hexa(light), "p": tone(hexa(iris), -0.75), "w": white}
    rows = ["..kkkkkkk..", ".kkkkkkkkk.", "kkwwkdddkkk", "kwwwwdddddk", "kwwwpppdddk", "kddppppdddk",
            "kddppppdddk", ".dvvpppvvd.", ".dvvvvvvvd.", ".lvvwwvvvl.", "..llvvvll..", "...lllll..."]
    if slit:  # dong tu doc cua thu than
        rows = ["..kkkkkkk..", ".kkkkkkkkk.", "kkwwvvpvvkk", "kwwwvpppvvk", "kwwvvpppvvk", "kvvvvpppvvk",
                "kvvvvpppvvk", ".vvvvpppvv.", ".vvvvvpvvv.", ".lvvvvpvvl.", "..llvvvll..", "...lllll..."]

    def art(t):
        img = Image.new("RGBA", (11, 12))
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch != ".":
                    col = c[ch]
                    img.putpixel((x, y), col if isinstance(col, tuple) else hexa(col))
        return img
    return art


def lid(edge="#1c1230"):
    return pix(["...........", "...........", "...........", "...........", "...........", "...kkkkk...",
                ".kkk...kkk.", "kk.......kk", "k.........k", "...........", "...........", "..........."], k=edge)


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
    return moving(art)


def twinkle(color, size=11):
    def art(t):
        img = Image.new("RGBA", (size, size))
        d = ImageDraw.Draw(img)
        c = size // 2
        r = 2 + (c - 2) * abs(S(math.pi * t))
        d.polygon([(c, c - r), (c + 1, c - 1), (c + r, c), (c + 1, c + 1), (c, c + r), (c - 1, c + 1), (c - r, c), (c - 1, c - 1)], fill=color)
        d.point((c, c), fill="#ffffff")
        return img
    return moving(art)


def bolt(core, rim, seed=0, w=14, h=30):
    """Tia set ziczac doi hinh theo frame."""
    def art(t):
        img = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(img)
        step = int(t * 8) + seed
        pts = [(w // 2, 0)]
        for i in range(1, 6):
            off = ((i * 7 + step * 5) % 9 - 4) * w / 14
            pts.append((w / 2 + off, h * i / 5 - 1))
        d.line(pts, fill=rim, width=3)
        d.line(pts, fill=core, width=1)
        m = pts[2]
        d.line([m, (m[0] + (4 if step % 2 else -4), m[1] + 5), (m[0] + (3 if step % 2 else -3), m[1] + 9)], fill=rim, width=1)
        return img
    return moving(art)


def flame(outer, mid, core, w=16, h=24, seed=0):
    """Ngon lua / lon linh khi bap bung, goc o duoi."""
    def art(t):
        img = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(img)
        for scale, col in ((1.0, outer), (0.7, mid), (0.4, core)):
            wob = S(TAU * (t + seed * 0.3))
            tip = (w / 2 + wob * 2.4 * scale, h - 1 - (h - 2) * scale)
            base = h - 1
            ww = (w - 1) * scale / 2
            d.polygon([(w / 2 - ww * 0.55, base), (w / 2 - ww, base - h * 0.3 * scale),
                       (w / 2 - ww * 0.5 + wob, base - h * 0.55 * scale), (w / 2 - ww * 0.75 + wob * 1.5, base - h * 0.75 * scale),
                       (w / 2 - ww * 0.15, base - h * 0.62 * scale), tip,
                       (w / 2 + ww * 0.3, base - h * 0.6 * scale), (w / 2 + ww * 0.8 - wob, base - h * 0.72 * scale),
                       (w / 2 + ww * 0.6, base - h * 0.45 * scale), (w / 2 + ww, base - h * 0.25 * scale),
                       (w / 2 + ww * 0.55, base)], fill=col)
        return img
    return moving(art)


def cloud(fill="#f2f6ff", shade="#c2cff0", line="#8fa0d0", w=30, h=18):
    def fn(d, t, W, H):
        blobs = ((0.22, 0.62, 0.2), (0.45, 0.42, 0.3), (0.72, 0.55, 0.24), (0.85, 0.7, 0.14), (0.5, 0.7, 0.28))
        for grow, col in ((1.5, line), (0, fill)):
            for x, y, r in blobs:
                rr = r * H * 1.1 + grow
                d.ellipse([x * W - rr, y * H - rr, x * W + rr, y * H + rr], fill=col)
        d.arc([W * 0.22, H * 0.45, W * 0.55, H * 0.95], 20, 160, fill=shade)
        d.arc([W * 0.55, H * 0.4, W * 0.85, H * 0.9], 30, 170, fill=shade)
    return draw(w, h, fn)


def feather(d, root, ang, length, width, base, tip, line, rib="#ffffff"):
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
    d.line([root, (root[0] + ax * length * 0.82, root[1] + ay * length * 0.82)], fill=rib)


def sweep(img, t, width=4, lift=110):
    """Vet sang cheo quet qua tranh (cho canh, giap)."""
    px = img.load()
    at = t * (img.width + img.height) * 1.6 - 10
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if a and abs(x + y - at) < width:
                k = 1 - abs(x + y - at) / width
                px[x, y] = (min(255, int(r + lift * k)), min(255, int(g + lift * k)), min(255, int(b + lift * 0.6 * k)), a)
    return img

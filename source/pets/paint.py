"""Ve texture: chat lieu pixel (co chuyen mau, vien, van) + tranh tu do; dong goi thanh atlas (co the dong)."""
import math, random
from PIL import Image, ImageDraw

TPU = 2          # so pixel tren 1 don vi
FRAMES = 8       # so frame khi co hieu ung dong
ANIMATED = {"glow", "crystal", "energy"}


def hexa(c):
    c = c.lstrip("#")
    v = [int(c[i:i + 2], 16) for i in range(0, len(c), 2)]
    return tuple(v[:3]) + ((v[3],) if len(v) > 3 else (255,))


def tone(c, t):
    """t<0: toi dan ve tim dam; t>0: sang dan ve vang kem (doi sac nhu pixel art)."""
    to = (255, 250, 228) if t > 0 else (46, 24, 82)
    a = min(1, abs(t))
    return tuple(round(c[i] + (to[i] - c[i]) * a) for i in range(3)) + (c[3],)


def material(mat, w, h, color, face, t):
    c = hexa(color)
    rng = random.Random(f"{mat}{w}x{h}{color}{face}")
    img = Image.new("RGBA", (w, h))
    px = img.load()
    base = {"up": 0.1, "down": -0.2}.get(face, 0)
    side = face not in ("up", "down")
    for y in range(h):
        for x in range(w):
            u, v = (x + 0.5) / w, (y + 0.5) / h
            s = base
            if mat == "flat":
                px[x, y] = tone(c, s)
                continue
            s += (0.5 - v) * 0.22 if side else 0  # tren sang, duoi toi
            if mat == "soft":
                s += rng.uniform(-0.035, 0.035)
            elif mat == "skin":
                s += rng.uniform(-0.012, 0.012) - (0.5 - v) * 0.12
            elif mat == "cloth":
                s += 0.11 * math.sin(x * 1.7 + 0.6) * (0.3 + v) + rng.uniform(-0.02, 0.02)
            elif mat == "hair":
                s += (0.12, -0.02, -0.11, 0.04)[(x * 3 + rng.randrange(2) * (y // 5)) % 4] * 0.9
                if side and abs(v - 0.24 - 0.05 * math.sin(x * 1.9)) < 0.07:
                    s += 0.42
                s -= max(0, v - 0.75) * 0.5
            elif mat == "fur":
                s += rng.choice((-0.11, -0.04, 0, 0, 0.06, 0.12)) * 0.9
                if (x + (y // 2) * 2) % 4 == 0 and y % 2:
                    s -= 0.09
            elif mat == "scale":
                row, ly = y // 3, y % 3
                cx = (x + (row % 2) * 3) % 6
                edge = (ly == 2 and cx in (2, 3)) or (ly == 1 and cx in (1, 4)) or (ly == 0 and cx in (0, 5))
                s += -0.15 if edge else 0.12 if (ly == 0 and cx in (2, 3)) else 0
            elif mat in ("metal", "gold"):
                band = (u * 1.3 + v) % 1.1
                s += 0.5 if 0.3 < band < 0.42 else 0.22 if 0.42 <= band < 0.56 else -0.16 if band > 0.85 else 0
            elif mat == "crystal":
                s += 0.42 if u + v < 0.55 else 0.14 if u - v > 0.1 else -0.22 if u + v > 1.4 else -0.02
            elif mat == "energy":
                s += 0.55 * max(0, 1 - 2.1 * abs(u - 0.5)) + 0.2 * math.sin((v * 2 + t) * math.tau)
            elif mat == "glow":
                s += 0.62 * max(0, 1 - 1.7 * math.hypot(u - 0.5, v - 0.5)) - (0.5 - v) * 0.22
            elif mat == "wood":
                s += -0.2 if (x + int(1.6 * math.sin(y * 0.7))) % 4 == 0 else rng.uniform(-0.03, 0.05)
            elif mat == "leaf":
                vein = abs(u - 0.5) < 0.6 / w or (y + int(abs(x - w / 2))) % 4 == 0
                s += 0.2 if vein else rng.uniform(-0.04, 0.02)
            elif mat == "feather":
                s += 0.3 if abs(v - 0.5) < 0.6 / h else (-0.13 if (x + int(abs(y - h / 2))) % 3 == 0 else 0.03)
                s += (u - 0.5) * 0.3
            elif mat == "shell":
                r = math.hypot(u - 0.5, v - 0.5) * max(w, h) / 2.2
                s += -0.2 if r % 1 < 0.3 else 0.1
            # vien khoi: mep tren bat sang, mep duoi va hai ben toi
            if w > 2 and h > 2 and mat not in ("energy",):
                if y == 0:
                    s += 0.2 if side else 0.08
                elif y == h - 1:
                    s -= 0.17
                elif x == 0 or x == w - 1:
                    s -= 0.09
            if mat in ANIMATED:
                d = abs(((u + v) - t * 3 + 1.5) % 3 - 1.5)
                s += max(0, 1 - d / 0.3) * 0.55
            px[x, y] = tone(c, s)
    return img


def pix(rows, **palette):
    """Tranh pixel tu chuoi; '.' la trong suot. Vi du pix(["aa","a."], a="#ff0000")."""
    def art(t):
        img = Image.new("RGBA", (len(rows[0]), len(rows)))
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch != ".":
                    img.putpixel((x, y), hexa(palette[ch]))
        return img
    return art


def draw(w, h, fn, animated=False, ss=1):
    """Tranh ve bang PIL: fn(d, t, W, H) voi W=w*ss. ss>1 de vien muot."""
    def art(t):
        img = Image.new("RGBA", (w * ss, h * ss))
        fn(ImageDraw.Draw(img), t, w * ss, h * ss)
        return img.resize((w, h), Image.BOX) if ss > 1 else img
    art.animated = animated
    return art


def build(pet):
    """Xep moi mieng texture vao atlas vuong; tra ve (dai atlas, canh, so frame) va ghi UV pixel vao element."""
    wanted = {}  # key -> (w, h, ham(t))
    moving = False
    for e in pet.elements:
        size = [e["to"][i] - e["from"][i] for i in range(3)]
        e["_keys"] = {}
        for face, spec in e["_spec"].items():
            dw, dh = {"north": (0, 1), "south": (0, 1), "east": (2, 1), "west": (2, 1), "up": (0, 2), "down": (0, 2)}[face]
            if spec[0] == "art":
                fn = spec[1]
                key = ("art", id(fn))
                if key not in wanted:
                    im = fn(0.0)
                    wanted[key] = (im.width, im.height, fn)
                    moving |= getattr(fn, "animated", False)
                e["_keys"][face] = (key, spec[2] if len(spec) > 2 else "")
            else:
                w = max(2, min(40, round(size[dw] * TPU)))
                h = max(2, min(40, round(size[dh] * TPU)))
                _, mat, color = spec
                key = ("mat", mat, color, w, h, face if face in ("up", "down") else "side")
                if key not in wanted:
                    fc = face if face in ("up", "down") else "north"
                    wanted[key] = (w, h, lambda t, m=mat, w=w, h=h, c=color, f=fc: material(m, w, h, c, f, t))
                    moving |= mat in ANIMATED
                e["_keys"][face] = (key, "")
    order = sorted(wanted, key=lambda k: (-wanted[k][1], -wanted[k][0], str(k[1:])))
    for side in (64, 128, 256, 512, 1024):
        x = y = row = 0
        where = {}
        for key in order:
            w, h = wanted[key][0] + 2, wanted[key][1] + 2
            if x + w > side:
                x, y, row = 0, y + row, 0
            if y + h > side or w > side:
                break
            where[key] = (x + 1, y + 1)
            x, row = x + w, max(row, h)
        else:
            break
    frames = FRAMES if moving else 1
    strip = Image.new("RGBA", (side, side * frames))
    for f in range(frames):
        for key, (x, y) in where.items():
            w, h, fn = wanted[key]
            tile = fn(f / frames)
            oy = y + side * f
            # vien dem 1px chong loang mau khi mipmap
            strip.paste(tile.resize((w + 2, h + 2), Image.NEAREST), (x - 1, oy - 1))
            strip.paste(tile, (x, oy))
    for e in pet.elements:
        e["faces"] = {}
        for face, (key, mode) in e["_keys"].items():
            x, y = where[key]
            w, h = wanted[key][0], wanted[key][1]
            uv = [x, y, x + w, y + h]
            if mode == "flip":
                uv = [x + w, y, x, y + h]
            elif mode == "flipv":
                uv = [x, y + h, x + w, y]
            e["faces"][face] = {"uv": uv, "texture": 0}
    return strip, side, frames

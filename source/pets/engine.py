"""Hinh hoc dung chung: dung frame (lam tron goc nhu model Java), doi mat UV, ve anh xem truoc co texture."""
import itertools, math
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
# lay phan toan goc quay tu script cua tinh linh ma khong chay ca script do
code = (HERE.parent / "tinhlinh" / "make_pet_part.py").read_text(encoding="utf-8")
maths = {"math": math, "itertools": itertools}
exec(code[code.index("def mul(a, b):"):code.index("# ---------------- texture dong")] +
     code[code.index("def angle_between(a, b):"):code.index("def place(frame, state):")], maths)
mul, app, axis_rot, steady, cross = (maths[n] for n in ("mul", "app", "axis_rot", "steady", "cross"))
NORMAL, UPDIR, NAME = maths["NORMAL"], maths["UPDIR"], maths["NAME"]
I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def euler(r):
    return mul(axis_rot("z", r[2]), mul(axis_rot("y", r[1]), axis_rot("x", r[0])))


def place(p, anim, k, state):
    """Cac khoi (tam, kich thuoc, P, truc, do, element) cua mot frame."""
    p.atlas()
    out, by_id = [], {e["uuid"]: e for e in p.elements}

    def walk(g, R, origin, newo, scale):  # R: phep quay the gioi da lam tron cua cha
        v = p.pose(anim, g["name"], k)
        rx, ry, rz = v.get("rotation", (0, 0, 0))
        px, py, pz = v.get("position", (0, 0, 0))
        piv = g["origin"]
        d = (piv[0] - origin[0] - px, piv[1] - origin[1] + py, piv[2] - origin[2] + pz)
        here = tuple(newo[i] + app(R, tuple(d[j] * scale[j] for j in range(3)))[i] for i in range(3))
        # Blockbench dao dau xoay X, Y (va vi tri X) cua keyframe
        W = mul(R, euler((-rx, -ry, rz)))
        if not g["name"].startswith(("ring", "spin", "float", "tent")):
            W = steady(state, g["name"], W)[0]  # mat/phu kien di cung dung mot goc voi khoi mang no
        s = tuple(a * b for a, b in zip(scale, v.get("scale", (1, 1, 1))))
        for c in g["children"]:
            if isinstance(c, dict):
                walk(c, W, piv, here, s)
                continue
            e = by_id[c]
            size = tuple((e["to"][i] - e["from"][i]) * s[i] for i in range(3))
            if max(size) < 0.25:
                continue
            eo, er = e["origin"], euler(e["rotation"])
            mid = tuple((e["from"][i] + e["to"][i]) / 2 for i in range(3))
            local = tuple(eo[i] + app(er, tuple(mid[j] - eo[j] for j in range(3)))[i] - piv[i] for i in range(3))
            pos = tuple(here[i] + app(W, tuple(local[j] * s[j] for j in range(3)))[i] for i in range(3))
            _, P, axis, deg = steady(state, c, mul(W, er))
            out.append((pos, tuple(abs(x) for x in app(P, size)), P, axis, deg, e))

    for g in p.roots:
        walk(g, I, (0, 0, 0), (0, 0, 0), (1, 1, 1))
    return out


def turned(faces, P):
    """Mat va UV sau khi hoan vi truc (P); uv giu don vi pixel, them rotation."""
    out = {}
    for name, f in faces.items():
        n = tuple(int(v) for v in app(P, NORMAL[name]))
        up = tuple(int(v) for v in app(P, UPDIR[name]))
        new = NAME[n]
        d = UPDIR[new]
        right = cross(d, n)
        rot = 0 if up == d else 90 if up == right else 270 if up == tuple(-v for v in right) else 180
        out[new] = (f["uv"], rot)
    return out


# goc tren-trai, tren-phai, duoi-trai cua moi mat khi nhin tu ngoai (1 = to, 0 = from)
CORNERS = {"north": ((1, 1, 0), (0, 1, 0), (1, 0, 0)), "south": ((0, 1, 1), (1, 1, 1), (0, 0, 1)),
           "east": ((1, 1, 1), (1, 1, 0), (1, 0, 1)), "west": ((0, 1, 0), (0, 1, 1), (0, 0, 0)),
           "up": ((0, 1, 0), (1, 1, 0), (0, 1, 1)), "down": ((0, 0, 1), (1, 0, 1), (0, 0, 0))}
SHADE = {"up": 1.0, "down": 0.55, "north": 0.84, "south": 0.84, "east": 0.66, "west": 0.66}
BG = (150, 160, 178)


def render(items, tex, yaw, W, scale, center, pitch=12):
    """Ve danh sach khoi; diem duc dung z-buffer, diem trong mo ve sau tu xa den gan."""
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    cp, sp = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
    tp = tex.load()
    depth = [1e9] * (W * W)
    img = Image.new("RGB", (W, W), BG)
    buf = img.load()
    clear = []

    def view(p):
        x, y, z = p[0] - center[0], p[1] - center[1], p[2] - center[2]
        x, z = x * cy - z * sy, x * sy + z * cy
        y, z = y * cp + z * sp, -y * sp + z * cp
        return (W / 2 - x * scale, W / 2 - y * scale, z)

    for pos, size, P, axis, deg, e in items:
        R = axis_rot(axis, deg) if axis and deg else None
        for name, (uv, rot) in turned(e["faces"], P).items():
            pts = []
            for c in CORNERS[name]:
                q = tuple((size[i] / 2) * (1 if c[i] else -1) for i in range(3))
                if R:
                    q = app(R, q)
                pts.append(view(tuple(q[i] + pos[i] for i in range(3))))
            a, b, c = pts
            ex = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
            ey = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
            det = ex[0] * ey[1] - ex[1] * ey[0]
            if det <= 0.01:
                continue
            u0, v0, u1, v1 = uv
            uvc = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
            k = rot // 90
            if k:
                uvc = uvc[-k:] + uvc[:-k]
            sh = 1.0 if e["_glow"] else SHADE[name]
            xs = (a[0], b[0], c[0], b[0] + ey[0])
            ys = (a[1], b[1], c[1], b[1] + ey[1])
            for py in range(max(0, int(min(ys))), min(W, int(max(ys)) + 1)):
                for px in range(max(0, int(min(xs))), min(W, int(max(xs)) + 1)):
                    dx, dy = px + 0.5 - a[0], py + 0.5 - a[1]
                    s = (dx * ey[1] - dy * ey[0]) / det
                    t = (ex[0] * dy - ex[1] * dx) / det
                    if not (0 <= s < 1 and 0 <= t < 1):
                        continue
                    z = a[2] + ex[2] * s + ey[2] * t
                    at = py * W + px
                    if z >= depth[at]:
                        continue
                    tu = uvc[0][0] + (uvc[1][0] - uvc[0][0]) * s + (uvc[3][0] - uvc[0][0]) * t
                    tv = uvc[0][1] + (uvc[1][1] - uvc[0][1]) * s + (uvc[3][1] - uvc[0][1]) * t
                    col = tp[min(tex.width - 1, max(0, int(tu))), min(tex.height - 1, max(0, int(tv)))]
                    if col[3] > 250:
                        depth[at] = z
                        buf[px, py] = (int(col[0] * sh), int(col[1] * sh), int(col[2] * sh))
                    elif col[3] > 8:
                        clear.append((z, px, py, col, sh))
    for z, px, py, col, sh in sorted(clear, key=lambda q: -q[0]):
        if z < depth[py * W + px]:
            al = col[3] / 255
            old = buf[px, py]
            buf[px, py] = tuple(int(col[i] * sh * al + old[i] * (1 - al)) for i in range(3))
    return img


def frame_of(p, items_list):
    pts = [(pos[i] - size[i] / 2, pos[i] + size[i] / 2, i) for items in items_list for pos, size, *_ in items for i in range(3)]
    lo = [min(a for a, _, i in pts if i == k) for k in range(3)]
    hi = [max(b for _, b, i in pts if i == k) for k in range(3)]
    return [(lo[i] + hi[i]) / 2 for i in range(3)], max(hi[i] - lo[i] for i in range(3))


def preview(p, W=520):
    """4 goc o tu the nghi: truoc, cheo truoc, ben, cheo sau."""
    items = place(p, "idle", 0, {})
    strip, side, _ = p.atlas()
    tex = strip.crop((0, 0, side, side))
    center, span = frame_of(p, [items])
    sheet = Image.new("RGB", (W * 2, W * 2))
    for i, yaw in enumerate((0, 32, 90, 150)):
        sheet.paste(render(items, tex, yaw, W, W * 0.86 / span, center), (W * (i % 2), W * (i // 2)))
    return sheet


def sheet(p, shots, out, W=260, cols=4, yaw=24):
    """Anh cac khoanh khac (anim, k) de soat chuyen dong."""
    strip, side, frames = p.atlas()
    all_items = [place(p, a, k, {}) for a, k in shots]
    center, span = frame_of(p, all_items[:1])
    img = Image.new("RGB", (W * cols, W * ((len(shots) + cols - 1) // cols)), BG)
    d = ImageDraw.Draw(img)
    for n, ((a, k), items) in enumerate(zip(shots, all_items)):
        f = int(k * 16) % frames
        tex = strip.crop((0, side * f, side, side * (f + 1)))
        x, y = W * (n % cols), W * (n // cols)
        img.paste(render(items, tex, yaw, W, W * 0.66 / span, center), (x, y))
        d.text((x + 4, y + 4), f"{a} {k}", fill=(0, 0, 0))
    img.save(out)

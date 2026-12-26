"""Bo khung sinh pet: khoi mau phang + xuong theo vai tro -> .bbmodel (du animation) va anh xem truoc.

Moi pet la mot file pet_NNN_slug.py:
    from petkit import Pet
    p = Pet(1, "slug", "Ten", "loai", "mo ta ngan")
    p.bone("head", (0, 14, 0), "body")          # "body" va "root" co san
    p.box("head", (0, 16, 0), (8, 7, 7), "#5533aa", rot=(0, 0, 0), pivot=None)
    p.save()
Ten xuong quyet dinh chuyen dong: head, wing_l*/wing_r*, leg*, arm*, tail*, ear_l*/ear_r*,
paw* (chan truoc thu bon chan; arm* chi cho tay nguoi), spin* (quay quanh Y), ring* (quay quanh Z), float* (nhap nho lech nhip), eye* (chop bang scale), jaw*, anten*.
Don vi: 16 = 1 block, mat quay ve -Z, pet lo lung quanh y = 12.
"""
import base64, io, json, math, random, uuid
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
S, TAU = math.sin, math.tau
STYLES = ("assemble", "drop", "rise", "comet", "glitch", "bloom")
# ten, so frame, lap, giay: giong het tinh linh de module dung chung
ANIMS = [("idle", 32, True, 4), ("fly", 10, True, 1.2), ("orbit_player", 48, True, 6), ("happy", 16, True, 2),
         ("greet", 19, True, 2.4), ("sleep", 32, True, 4), ("spawn", 14, False, 1.6), ("hover", 40, True, 5),
         ("idle_to_fly", 5, False, 0.5), ("fly_to_idle", 6, False, 0.6), ("idle_to_hover", 5, False, 0.5),
         ("hover_to_idle", 5, False, 0.5), ("idle_to_orbit", 7, False, 0.8), ("orbit_to_idle", 7, False, 0.8),
         ("idle_to_sleep", 12, False, 1.4), ("sleep_to_idle", 12, False, 1.4), ("despawn", 27, False, 3.2)]


def rgba(c, f=1.0):
    c = c.lstrip("#")
    v = [int(c[i:i + 2], 16) for i in range(0, len(c), 2)]
    a = v[3] if len(v) > 3 else 255
    return tuple(min(255, round(x * f)) for x in v[:3]) + (a,)


class Pet:
    def __init__(self, num, slug, name, kind, desc):
        self.num, self.slug, self.name, self.kind, self.desc = num, slug, name, kind, desc
        self.rng = random.Random(num)
        self.spawn_style, self.despawn_style = STYLES[num % len(STYLES)], STYLES[(num + 2) % len(STYLES)]
        self.colors, self.elements, self.groups, self.roots, self.extra = [], [], {}, [], {}
        self.bone("root", (0, 12, 0), None)
        self.bone("body", (0, 12, 0), "root")

    def uid(self):
        return str(uuid.UUID(int=self.rng.getrandbits(128), version=4))

    def bone(self, name, pivot, parent="body"):
        g = {"name": name, "origin": list(pivot), "rotation": [0, 0, 0], "uuid": self.uid(), "export": True,
             "isOpen": False, "visibility": True, "autouv": 0, "children": []}
        self.groups[name] = g
        (self.groups[parent]["children"] if parent else self.roots).append(g)
        return name

    def box(self, bone, c, size, color, rot=(0, 0, 0), pivot=None):
        if color not in self.colors:
            self.colors.append(color)
        i = self.colors.index(color)
        faces = {}
        for f in ("north", "south", "east", "west", "up", "down"):
            x, y = (i % 16) * 4, (i // 16) * 4 + (64 if f == "down" else 0)
            faces[f] = {"uv": [x + 1, y + 1, x + 3, y + 3], "texture": 0}
        self.elements.append({
            "name": f"{bone}_{len(self.elements)}", "type": "cube", "uuid": self.uid(), "box_uv": False, "autouv": 0,
            "color": 0, "from": [round(c[k] - size[k] / 2, 3) for k in range(3)],
            "to": [round(c[k] + size[k] / 2, 3) for k in range(3)], "origin": list(pivot or c), "rotation": list(rot),
            "faces": faces})
        self.groups[bone]["children"].append(self.elements[-1]["uuid"])

    def mirror(self, bone, c, size, color, rot=(0, 0, 0), pivot=None):
        """Dat khoi doi xung cho xuong *_l (+X) va *_r (-X)."""
        for s, n in ((1, "l"), (-1, "r")):
            pv = None if pivot is None else (s * pivot[0], pivot[1], pivot[2])
            self.box(bone.replace("*", n), (s * c[0], c[1], c[2]), size, color, (rot[0], s * rot[1], s * rot[2]), pv)

    def animate(self, anim, bone, channel, fn):
        """Ghi de chuyen dong mac dinh: fn(k) voi k = 0..1 -> (x, y, z)."""
        self.extra[(anim, bone, channel)] = fn

    # ---------------- animation theo vai tro ----------------
    def default(self, anim, bn, k):
        """{channel: (x, y, z)} cho xuong bn tai thoi diem k (0..1)."""
        w = TAU * k
        i = sum(map(ord, bn)) % 7
        side = -1 if "_r" in bn else 1
        fast = {"fly": 2, "happy": 2}.get(anim, 1)
        sleep = anim == "sleep"
        amp = 0.25 if sleep else 1
        out = {}
        if bn == "root":
            y = {"idle": 1.2 * S(w), "fly": 0.9 * S(2 * w), "happy": 6 * S(math.pi * k) ** 2,
                 "greet": S(w), "sleep": -2 + 0.5 * S(w)}.get(anim, 0)
            out["position"] = (0, y, 0)
            if anim == "happy":
                out["rotation"] = (0, 360 * k * k * (3 - 2 * k), 0)
        elif bn == "body":
            out["rotation"] = (22 + 3 * S(2 * w), 0, 4 * S(w)) if anim == "fly" else \
                (0, 0, -8 * S(math.pi * k)) if anim == "greet" else (2 * amp * S(w - 0.6), 4 * amp * S(w), 0)
        elif bn.startswith("head"):
            out["rotation"] = (16, 0, 10) if sleep else (-16, 0, 0) if anim == "fly" else \
                (-4 * S(w - 1), 8 * S(w), 14 * S(math.pi * k) if anim == "greet" else 4 * S(w))
        elif bn.startswith("wing"):
            beats = 1 if sleep else 6 * fast
            v = S(w * beats + (bn[-1].isdigit() and -0.7 * int(bn[-1]) or 0))
            out["rotation"] = (0, side * (40 if sleep else 12 + 30 * v), side * 6 * amp * v)
        elif bn.startswith("leg"):
            out["rotation"] = (-55, 0, 0) if sleep else (30 + 12 * S(2 * w + side), 0, 0) if anim == "fly" \
                else (8 * S(2 * w + i), 0, 0)
        elif bn.startswith("arm"):
            up = 120 * S(math.pi * k) if anim == "happy" or (anim == "greet" and side < 0) else 0
            out["rotation"] = (-25 if sleep else 30 if anim == "fly" else 0, 0, side * (14 + up + 6 * amp * S(w + i)))
        elif bn.startswith("paw"):  # chan truoc thu bon chan: chi nhac nhe ve phia truoc
            lift = S(math.pi * k) ** 0.5 if anim == "greet" and side < 0 else 0
            x = -55 if sleep else 28 + 10 * S(2 * w) if anim == "fly" else -34 * lift - 10 * lift * S(6 * w)
            out["rotation"] = (x + (-25 * S(math.pi * k) * max(0, S(4 * w + side)) if anim == "happy" else 0), 0, 0)
        elif bn.startswith("tail"):
            out["rotation"] = (6 * amp * S(2 * w - i), 18 * amp * S(w * 2 * fast - 0.7 * i), 0)
        elif bn.startswith("ear"):
            out["rotation"] = (0, 0, side * (-18 if sleep else 7 * S(2 * w + i)))
        elif bn.startswith("spin"):
            out["rotation"] = (0, 360 * k * (1 if sleep else fast), 0)
        elif bn.startswith("ring"):
            out["rotation"] = (0, 0, 360 * k * (1 if sleep else fast) * (-1 if i % 2 else 1))
        elif bn.startswith("float"):
            out["position"] = (0, (0.4 if sleep else 1.3) * S(w * fast + i * 0.9), 0)
        elif bn.startswith("eye"):
            blink = sleep or (anim in ("idle", "greet") and 0.45 < k < 0.5)
            out["scale"] = (1, 0.15 if blink else 1, 1)
        elif bn.startswith("jaw"):
            out["rotation"] = (22 * max(0, S(3 * w)) if anim in ("happy", "greet") else 0, 0, 0)
        elif bn.startswith("anten"):
            out["rotation"] = (9 * amp * S(2 * w - 1), 0, 11 * amp * S(w * fast + i))
        return out

    def pose(self, anim, bn, k):
        """Tu the cuoi cung cua xuong bn: dung chung cho bbmodel va model trong pack."""
        if "_to_" in anim:
            a, b = ({"orbit": "orbit_player"}.get(n, n) for n in anim.split("_to_"))
            a, b, t = self.pose(a, bn, 0), self.pose(b, bn, 0), k * k * (3 - 2 * k)
            out = {}
            for ch in a.keys() | b.keys():
                zero = (1, 1, 1) if ch == "scale" else (0, 0, 0)
                out[ch] = tuple(x + (y - x) * t for x, y in zip(a.get(ch, zero), b.get(ch, zero)))
            return out
        if anim == "spawn":
            return self.effect(self.spawn_style, self.pose("idle", bn, 0), bn, k)
        if anim == "despawn":  # vay tay chao roi moi bien mat
            if k < 0.4:
                return self.pose("greet", bn, k / 0.4)
            return self.effect(self.despawn_style, self.pose("idle", bn, 0), bn, 1 - (k - 0.4) / 0.6)
        if anim in ("hover", "orbit_player"):
            src, n, amp, beats = ("idle", 1, 2.4, 2) if anim == "hover" else ("fly", 5, 2.0, 3)
            out = self.pose(src, bn, (k * n) % 1 if k < 1 else 1)
            if bn == "root":
                out["position"] = (0, amp * S(TAU * beats * k), 0)
            return out
        out = self.default(anim, bn, k)
        for (a, b, ch), fn in self.extra.items():
            if a == anim and b == bn:
                out[ch] = fn(k)
        return out

    def effect(self, style, out, bn, t):
        """Kieu xuat hien; t = 0 (chua co) -> 1 (day du). Bien mat = chay nguoc."""
        e, left = t * t * (3 - 2 * t), 1 - t
        g = self.groups[bn]
        pos, scale, rot = [0, 0, 0], [1, 1, 1], [0, 0, 0]
        if style == "assemble":  # tung bo phan bay ve ghep lai
            top = any(g is c for p_ in ("root", "body") for c in self.groups[p_]["children"])
            grow = max(0.01, min(1, t * 1.6))
            if bn == "body":  # con cua body ke thua do phong nay
                scale = [grow] * 3
            elif top:
                d = [g["origin"][0], g["origin"][1] - 12, g["origin"][2]]
                n = math.hypot(*d)
                d = [x / n for x in d] if n > 0.5 else [0, 1, 0]
                pos = [-d[0] * 8 * (1 - e), d[1] * 8 * (1 - e), d[2] * 8 * (1 - e)]
                rot = [0, 0, 180 * (1 - e)]
                if any(g is c for c in self.groups["root"]["children"]):
                    scale = [grow] * 3
        elif bn != "root":
            return out
        elif style == "drop":  # roi tu tren xuong, nhun
            fall = min(1, t / 0.6)
            q = S(math.pi * max(0, t - 0.6) / 0.4)
            pos = [0, 9 * (1 - fall * fall), 0]
            v = max(0.01, min(1, t * 6))
            scale = [v * (1 + 0.3 * q), v * (1 - 0.35 * q), v * (1 + 0.3 * q)]
        elif style == "rise":  # moc len tu duoi dat
            pos = [0, -9 * (1 - e), 0]
            w = max(0.01, min(1, t * 2.5)) * (0.45 + 0.55 * e)
            scale = [w, max(0.01, e * (1 + 0.3 * S(math.pi * t))), w]
        elif style == "comet":  # lao xoan vao
            pos = [8 * (1 - e) * math.cos(3 * math.pi * t), 7 * (1 - e), 8 * (1 - e) * S(3 * math.pi * t)]
            scale = [max(0.01, e)] * 3
            rot = [0, 0, 40 * left]
        elif style == "glitch":  # nhieu song: giat ngang, det thanh vach
            n = int(t * 13)
            if t < 0.95:
                pos = [((n * 7) % 5 - 2) * 2.2 * left, ((n * 3) % 3 - 1) * left, 0]
                v = max(0.01, min(1, t * 2))
                scale = [[v, v, v], [v * 1.7, 0.12, v], [0.12, v * 1.6, 0.12]][n % 3 if t < 0.8 else 0]
        elif style == "bloom":  # no bung nhu bong bong
            v = max(0.01, e * (1 + 0.45 * S(3 * math.pi * t) * left))
            q = 0.25 * S(6 * math.pi * t) * left
            scale = [v * (1 - q), v * (1 + q), v * (1 - q)]
            rot = [0, 0, 14 * S(5 * math.pi * t) * left]
        base_s, base_p, base_r = out.get("scale", (1, 1, 1)), out.get("position", (0, 0, 0)), out.get("rotation", (0, 0, 0))
        out = dict(out)
        out["position"] = tuple(a + b for a, b in zip(base_p, pos))
        out["scale"] = tuple(a * b for a, b in zip(base_s, scale))
        out["rotation"] = tuple(a + b for a, b in zip(base_r, rot))
        return out

    def animations(self):
        res = []
        for anim, n, loop, length in ANIMS:
            animators, count = {}, n * 2
            for bn, g in self.groups.items():
                keys = []
                for i in range(count + 1):
                    k = i / count
                    for ch, (x, y, z) in self.pose(anim, bn, k).items():
                        keys.append({"channel": ch, "uuid": self.uid(), "time": round(k * length, 4),
                                     "interpolation": "linear",
                                     "data_points": [{"x": round(x, 3), "y": round(y, 3), "z": round(z, 3)}]})
                if keys:
                    animators[g["uuid"]] = {"name": bn, "type": "bone", "keyframes": keys}
            res.append({"uuid": self.uid(), "name": anim,
                        "loop": "loop" if loop else "hold" if anim == "despawn" else "once",
                        "length": length, "snapping": 20, "animators": animators})
        return res

    # ---------------- xuat file ----------------
    def atlas(self):
        img = Image.new("RGBA", (64, 128))
        d = ImageDraw.Draw(img)
        assert len(self.colors) <= 256
        for i, c in enumerate(self.colors):
            x, y = (i % 16) * 4, (i // 16) * 4
            d.rectangle([x, y, x + 3, y + 3], fill=rgba(c))
            d.rectangle([x, y + 64, x + 3, y + 67], fill=rgba(c, 0.82))
        return img

    def preview(self):
        """Hai goc nhin (truoc-cheo va sau-cheo) o tu the nghi."""
        def rot(p, o, r):
            x, y, z = (p[k] - o[k] for k in range(3))
            a, b, c = (math.radians(v) for v in r)
            y, z = y * math.cos(a) - z * S(a), y * S(a) + z * math.cos(a)
            x, z = x * math.cos(b) + z * S(b), -x * S(b) + z * math.cos(b)
            x, y = x * math.cos(c) - y * S(c), x * S(c) + y * math.cos(c)
            return x + o[0], y + o[1], z + o[2]

        W, sheet = 420, Image.new("RGBA", (840, 420), (196, 204, 214, 255))
        pts = [v for e in self.elements for v in (e["from"], e["to"])]
        mid = [(min(p[k] for p in pts) + max(p[k] for p in pts)) / 2 for k in range(3)]
        span = max(max(p[k] for p in pts) - min(p[k] for p in pts) for k in range(3))
        sc = W * 0.66 / span
        for panel, yaw in enumerate((28, 208)):
            cy, sy, cp, sp = math.cos(math.radians(yaw)), S(math.radians(yaw)), math.cos(0.3), S(0.3)
            faces, zs = [], {}
            for e in self.elements:
                f, t = e["from"], e["to"]
                col = rgba(self.colors[(e["faces"]["north"]["uv"][1] // 4) * 16 + e["faces"]["north"]["uv"][0] // 4])
                v = []
                for n in range(8):
                    p = rot([t[k] if n >> k & 1 else f[k] for k in range(3)], e["origin"], e["rotation"])
                    x, y, z = (p[k] - mid[k] for k in range(3))
                    x, z = x * cy - z * sy, x * sy + z * cy
                    y, z = y * cp + z * sp, -y * sp + z * cp
                    v.append((W / 2 - x * sc, W / 2 - y * sc, z))
                for quad, shade in (((0, 1, 3, 2), 0.82), ((4, 5, 7, 6), 0.82), ((0, 2, 6, 4), 0.64),
                                    ((1, 3, 7, 5), 0.64), ((2, 3, 7, 6), 1.0), ((0, 1, 5, 4), 0.5)):
                    poly = [v[q][:2] for q in quad]
                    zs[id(poly)] = (v[quad[0]][2], v[quad[1]][2], v[quad[3]][2])
                    faces.append((0, poly, tuple(int(c * shade) for c in col[:3]) + (col[3],)))
            # bo dem do sau tung diem anh: khong sai thu tu mat
            depth = [1e9] * (W * W)
            layer = Image.new("RGBA", (W, W))
            buf = layer.load()
            for _, poly, col in faces:
                (ax, ay), (bx, by), (cx, cy_) = poly[0], poly[1], poly[3]
                za, zb, zc = zs[id(poly)]
                det = (bx - ax) * (cy_ - ay) - (by - ay) * (cx - ax)
                if abs(det) < 0.5:
                    continue
                for py in range(max(0, int(min(q[1] for q in poly))), min(W, int(max(q[1] for q in poly)) + 1)):
                    for px in range(max(0, int(min(q[0] for q in poly))), min(W, int(max(q[0] for q in poly)) + 1)):
                        dx, dy = px + 0.5 - ax, py + 0.5 - ay
                        u = (dx * (cy_ - ay) - dy * (cx - ax)) / det
                        v_ = ((bx - ax) * dy - (by - ay) * dx) / det
                        if 0 <= u <= 1 and 0 <= v_ <= 1:
                            z = za + (zb - za) * u + (zc - za) * v_
                            if z < depth[py * W + px]:
                                depth[py * W + px] = z
                                buf[px, py] = col
            sheet.alpha_composite(layer, (W * panel, 0))
        return sheet

    def save(self):
        stem = f"pet_{self.num:03d}_{self.slug}"
        buf = io.BytesIO()
        self.atlas().save(buf, "PNG")
        model = {"meta": {"format_version": "4.10", "model_format": "free", "box_uv": False}, "name": stem,
                 "resolution": {"width": 64, "height": 128}, "elements": self.elements, "outliner": self.roots,
                 "textures": [{"name": stem + ".png", "id": "0", "uuid": self.uid(), "width": 64, "height": 128,
                               "uv_width": 64, "uv_height": 128,
                               "source": "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()}],
                 "animations": self.animations()}
        (HERE / "models").mkdir(exist_ok=True)
        (HERE / "previews").mkdir(exist_ok=True)
        (HERE / "models" / f"{stem}.bbmodel").write_text(json.dumps(model), encoding="utf-8")
        self.preview().save(HERE / "previews" / f"{stem}.png")
        reg = HERE / "PETS.md"
        head = "# Danh sach pet (muc tieu 144)\n\n| # | slug | Ten | Loai | Mo ta |\n|---|---|---|---|---|\n"
        rows = [r for r in (reg.read_text(encoding="utf-8").splitlines()[4:] if reg.exists() else [])
                if r and not r.startswith(f"| {self.num:03d} |")]
        rows.append(f"| {self.num:03d} | {self.slug} | {self.name} | {self.kind} | {self.desc} |")
        reg.write_text(head + "\n".join(sorted(rows)) + "\n", encoding="utf-8")
        print(stem, len(self.elements), "cubes", len(self.groups), "bones")

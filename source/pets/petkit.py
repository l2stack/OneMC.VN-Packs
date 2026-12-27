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
import base64, contextlib, io, json, math, os, random, time, uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
S, TAU = math.sin, math.tau
STYLES = ("ascend", "drop", "rise", "comet", "pop")
# ten, so frame, lap, giay: giong het tinh linh de module dung chung
ANIMS = [("idle", 32, True, 4), ("fly", 10, True, 1.2), ("orbit_player", 48, True, 6), ("happy", 16, True, 2),
         ("greet", 19, True, 2.4), ("sleep", 32, True, 4), ("spawn", 14, False, 1.6), ("hover", 40, True, 5),
         ("idle_to_fly", 5, False, 0.5), ("fly_to_idle", 6, False, 0.6), ("idle_to_hover", 5, False, 0.5),
         ("hover_to_idle", 5, False, 0.5), ("idle_to_orbit", 7, False, 0.8), ("orbit_to_idle", 7, False, 0.8),
         ("idle_to_sleep", 12, False, 1.4), ("sleep_to_idle", 12, False, 1.4), ("despawn", 27, False, 3.2)]


FACES = ("north", "south", "east", "west", "up", "down")


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def look(k):  # nhin trai -> giu -> nhin phai -> giu -> ve giua
    return 16 * (ease((k - 0.08) / 0.1) - 2 * ease((k - 0.4) / 0.12) + ease((k - 0.68) / 0.12))


def tilt(k):
    return 13 * (ease((k - 0.74) / 0.08) - ease((k - 0.93) / 0.07))


def rgba(c, f=1.0):
    c = c.lstrip("#")
    v = [int(c[i:i + 2], 16) for i in range(0, len(c), 2)]
    a = v[3] if len(v) > 3 else 255
    return tuple(min(255, round(x * f)) for x in v[:3]) + (a,)


@contextlib.contextmanager
def _locked(path, stale=60):
    """Khoa file de nhieu tien trinh cung ghi PETS.md khong lam mat dong."""
    while True:
        try:
            os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            break
        except (FileExistsError, PermissionError):
            try:
                if time.time() - path.stat().st_mtime > stale:
                    path.unlink()
            except OSError:
                pass
            time.sleep(0.2)
    try:
        yield
    finally:
        path.unlink(missing_ok=True)


class Pet:
    def __init__(self, num, slug, name, kind, desc):
        self.num, self.slug, self.name, self.kind, self.desc = num, slug, name, kind, desc
        self.rng = random.Random(num)
        self.spawn_style, self.despawn_style = STYLES[num % len(STYLES)], STYLES[(num + 2) % len(STYLES)]
        self.elements, self.groups, self.roots, self.extra, self._atlas = [], {}, [], {}, None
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

    def box(self, bone, c, size, color, rot=(0, 0, 0), pivot=None, mat="soft", glow=False, art=None):
        """mat: chat lieu (xem paint.py). art: {mat_cua_khoi: ham tranh} de ve pixel len mot mat."""
        spec = {f: ("art", art[f]) if art and f in art else ("mat", mat, color) for f in FACES}
        self._add(bone, c, size, rot, pivot, spec, glow)

    def plane(self, bone, c, size, art, rot=(0, 0, 0), pivot=None, glow=False, facing="z"):
        """Tam tranh trong suot (canh, hao quang, tia set...). size = (rong, cao); facing z, y (nam ngang) hoac x (nhin tu ben, size = (sau, cao))."""
        w, h = size
        if facing == "x":
            dims, spec = (0.02, h, w), {"east": ("art", art), "west": ("art", art, "flip")}
        elif facing == "z":
            dims, spec = (w, h, 0.02), {"north": ("art", art), "south": ("art", art, "flip")}
        else:
            dims, spec = (w, 0.02, h), {"up": ("art", art), "down": ("art", art, "flipv")}
        self._add(bone, c, dims, rot, pivot, spec, glow)

    def _add(self, bone, c, size, rot, pivot, spec, glow):
        self.elements.append({
            "name": f"{bone}_{len(self.elements)}", "type": "cube", "uuid": self.uid(), "box_uv": False, "autouv": 0,
            "color": 0, "from": [round(c[k] - size[k] / 2, 3) for k in range(3)],
            "to": [round(c[k] + size[k] / 2, 3) for k in range(3)], "origin": list(pivot or c), "rotation": list(rot),
            "faces": {}, "_spec": spec, "_glow": glow})
        self.groups[bone]["children"].append(self.elements[-1]["uuid"])
        self._atlas = None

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
                (-4 * S(w - 1), look(k) if anim == "idle" else 8 * S(w),
                 14 * S(math.pi * k) if anim == "greet" else tilt(k) if anim == "idle" else 4 * S(w))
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
        elif bn.startswith(("eye", "lid")):
            blink = sleep or (anim == "idle" and (0.42 < k < 0.47 or 0.9 < k < 0.94)) or \
                (anim == "greet" and 0.2 < k < 0.8) or (anim == "happy" and 0.15 < k < 0.85)
            if any(n.startswith("lid") for n in self.groups):  # co mi ve san: doi mat mo <-> nham cong
                out["scale"] = (1, 1, 1) if blink == bn.startswith("lid") else (0.01, 0.01, 0.01)
            else:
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
        """Kieu xuat hien; t = 0 (chua co) -> 1 (day du). Bien mat = chay nguoc.
        Chi bien doi xuong goc: pet LUON nguyen khoi, khong tan manh, khong bop det."""
        if bn != "root":
            return out
        e, left = t * t * (3 - 2 * t), 1 - t
        pos, rot, v, h = [0, 0, 0], [0, 0, 0], max(0.01, e), max(0.01, e)
        if style == "ascend":  # bay len, xoay cham, thu vao thanh dom sang
            pos = [0, 8 * (1 - e), 0]
            rot = [0, 360 * left * left, 0]
            h = max(0.01, e * (1 + 0.35 * S(math.pi * t)))
        elif style == "drop":  # ha xuong tu tren, nhun nhe
            fall, q = min(1, t / 0.65), S(math.pi * max(0, t - 0.65) / 0.35)
            v = h = max(0.01, min(1, t * 2.5))
            pos = [0, 8 * (1 - fall) ** 2, 0]
            v, h = v * (1 + 0.1 * q), h * (1 - 0.12 * q)
        elif style == "rise":  # troi len tu duoi
            pos = [0, -7 * (1 - e), 0]
        elif style == "comet":  # luon mot vong roi ve cho
            pos = [6 * (1 - e) * S(2 * math.pi * t), 3 * (1 - e), 6 * (1 - e) * math.cos(2 * math.pi * t)]
            rot = [0, 180 * (1 - e), 0]
        elif style == "pop":  # nay ra nhu bong bong
            v = h = max(0.01, e * (1 + 0.6 * S(math.pi * t) * left))
        base_s, base_p, base_r = out.get("scale", (1, 1, 1)), out.get("position", (0, 0, 0)), out.get("rotation", (0, 0, 0))
        out = dict(out)
        out["position"] = tuple(a + b for a, b in zip(base_p, pos))
        out["scale"] = tuple(a * b for a, b in zip(base_s, (v, h, v)))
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
        """(anh atlas cao = canh * so frame, canh, so frame); dong thoi ghi UV vao tung mat."""
        if self._atlas is None:
            import paint
            self._atlas = paint.build(self)
        return self._atlas

    def save(self):
        import engine
        stem = f"pet_{self.num:03d}_{self.slug}"
        strip, side, _ = self.atlas()
        buf = io.BytesIO()
        strip.crop((0, 0, side, side)).save(buf, "PNG")
        elements = [{k: v for k, v in e.items() if not k.startswith("_")} for e in self.elements]
        for e in elements:  # Blockbench doi du 6 mat; mat an (tam tranh) de trong
            e["faces"] = {f: e["faces"].get(f, {"uv": [0, 0, 0, 0], "texture": None}) for f in FACES}
        model = {"meta": {"format_version": "4.10", "model_format": "free", "box_uv": False}, "name": stem,
                 "resolution": {"width": side, "height": side}, "elements": elements, "outliner": self.roots,
                 "textures": [{"name": stem + ".png", "id": "0", "uuid": self.uid(), "width": side, "height": side,
                               "uv_width": side, "uv_height": side,
                               "source": "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()}],
                 "animations": self.animations()}
        (HERE / "models").mkdir(exist_ok=True)
        (HERE / "previews").mkdir(exist_ok=True)
        (HERE / "models" / f"{stem}.bbmodel").write_text(json.dumps(model), encoding="utf-8")
        engine.preview(self).save(HERE / "previews" / f"{stem}.png")
        reg = HERE / "PETS.md"
        head = "# Danh sach pet (muc tieu 200)\n\n| # | slug | Ten | Loai | Mo ta |\n|---|---|---|---|---|\n"
        with _locked(HERE / ".pets.lock"):
            rows = [r for r in (reg.read_text(encoding="utf-8").splitlines()[4:] if reg.exists() else [])
                    if r and not r.startswith(f"| {self.num:03d} |")]
            rows.append(f"| {self.num:03d} | {self.slug} | {self.name} | {self.kind} | {self.desc} |")
            reg.write_text(head + "\n".join(sorted(rows)) + "\n", encoding="utf-8")
        print(stem, len(self.elements), "cubes", len(self.groups), "bones, atlas", side, "x", self.atlas()[2])

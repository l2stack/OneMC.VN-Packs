"""tinhlinh_01_v6 -> parts/Pet/: 1 model nghi + 1 model cho moi frame cua 17 animation.
Chay: python source/tinhlinh/make_pet_part.py
frames.json.gz do bake_frames.js ghi tu Blockbench (nen gzip). Model item Java chi xoay 1 truc theo buoc 22.5,
nen moi xuong/khoi duoc lam tron ve goc gan nhat (kem hoan vi mat cho cac goc 90/180). Vi tri goc (root) bi bo:
module tu di chuyen entity.
"""
import base64, gzip, io, itertools, json, math, shutil, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PART = ROOT / "parts" / "Pet"
CMD = 7501
src = json.loads((HERE / "tinhlinh_01_v6.bbmodel").read_text(encoding="utf-8"))
baked = json.loads(gzip.decompress((HERE / "frames.json.gz").read_bytes()))
atlas = Image.open(io.BytesIO(base64.b64decode(src["textures"][0]["source"].split(",", 1)[1]))).convert("RGBA")
side = max(atlas.size)
tex = Image.new("RGBA", (side, side))
tex.paste(atlas, (0, 0))
by_id = {e["uuid"]: e for e in src["elements"]}
cubes = [e for e in src["elements"] if e["type"] == "cube"]
lo = [min(e["from"][i] for e in cubes) for i in range(3)]
hi = [max(e["to"][i] for e in cubes) for i in range(3)]
mid = (0, (lo[1] + hi[1]) / 2, 0)


def mul(a, b):
    return tuple(tuple(a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j] for j in range(3)) for i in range(3))


def app(m, v):
    return tuple(m[i][0] * v[0] + m[i][1] * v[1] + m[i][2] * v[2] for i in range(3))


def T(m):
    return tuple(zip(*m))


def quat(x, y, z, w):
    n = math.sqrt(x * x + y * y + z * z + w * w) or 1
    x, y, z, w = x / n, y / n, z / n, w / n
    return ((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)),
            (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)),
            (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)))


def axis_rot(axis, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return {"x": ((1, 0, 0), (0, c, -s), (0, s, c)), "y": ((c, 0, s), (0, 1, 0), (-s, 0, c)),
            "z": ((c, -s, 0), (s, c, 0), (0, 0, 1))}[axis]


PERMS = []  # 24 phep quay theo truc
for perm in itertools.permutations(range(3)):
    for signs in itertools.product((1, -1), repeat=3):
        m = tuple(tuple(signs[i] if j == perm[i] else 0 for j in range(3)) for i in range(3))
        det = sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3]) for i in range(3))
        if det == 1:
            PERMS.append(m)
CANDS = []
for P in PERMS:
    for axis, deg in [(None, 0)] + [(a, d) for a in "xyz" for d in (-45, -22.5, 22.5, 45)]:
        R = P if axis is None else mul(axis_rot(axis, deg), P)
        CANDS.append((sum(R, ()), R, P, axis, deg))
cache = {}


def snap(m):
    """Goc gan nhat bieu dien duoc: (R, P, truc, do)."""
    flat = tuple(round(v, 2) for row in m for v in row)
    if flat not in cache:
        cache[flat] = max(CANDS, key=lambda c: sum(a * b for a, b in zip(c[0], flat)) - (0.001 if c[3] else 0))[1:]
    return cache[flat]


NORMAL = {"north": (0, 0, -1), "south": (0, 0, 1), "east": (1, 0, 0), "west": (-1, 0, 0), "up": (0, 1, 0), "down": (0, -1, 0)}
UPDIR = {"north": (0, 1, 0), "south": (0, 1, 0), "east": (0, 1, 0), "west": (0, 1, 0), "up": (0, 0, -1), "down": (0, 0, 1)}
NAME = {v: k for k, v in NORMAL.items()}


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


# ---------------- texture dong (chay tren client, khong can module) ----------------
BONE = dict(zip(baked["uuids"], baked["bones"]))
ANIM_N, SHEET_W = 16, 256
cells, shelf = {}, [0, 0, 0]  # key -> (x, y, rect)


def cell(key, rect):
    if key not in cells:
        w, h = rect[2] - rect[0], rect[3] - rect[1]
        if shelf[0] + w + 1 > SHEET_W:
            shelf[0], shelf[1], shelf[2] = 0, shelf[1] + shelf[2], 0
        cells[key] = (shelf[0], shelf[1], rect)
        shelf[0] += w + 1
        shelf[2] = max(shelf[2], h + 1)
    return cells[key]


def faces_of(uid_):
    """ten mat -> (uv: px trong atlas / o trong sheet dong, texture)."""
    e, bn, out = by_id[uid_], BONE[uid_], {}
    if e["type"] == "mesh":
        uv = next(iter(e["faces"].values()))["uv"]
        return {"north": (uv["a"] + uv["c"], "#0")}
    for name, f in e["faces"].items():
        u0, v0, u1, v1 = f["uv"]
        rect = (min(u0, u1), min(v0, v1), max(u0, u1), max(v0, v1))
        if not atlas.crop(rect).getchannel("A").getextrema()[1]:
            continue
        if bn.startswith("wing_spark"):
            x, y, _ = cell(("spark", rect, int(bn[10:])), rect)
        elif bn.startswith("wing_"):
            right = (bn[5] == "l") == (name == "north")  # goc canh nam ben nao cua anh
            x, y, _ = cell(("wing", rect, int(bn[-1]), right), rect)
        elif name == "north" and (u1 - u0, v1 - v0) == (30, 27):
            out[name] = ([0, 0, 30, 27], "#2")
            continue
        else:
            out[name] = (f["uv"], "#0")
            continue
        out[name] = ([x + u0 - rect[0], y + v0 - rect[1], x + u1 - rect[0], y + v1 - rect[1]], "#1")
    return out


FACES = {u: faces_of(u) for u in baked["uuids"]}
SHEET_H = (shelf[1] + shelf[2] + 15) // 16 * 16
SIZES = {"#0": (side, side), "#1": (SHEET_W, SHEET_H), "#2": (32, 32)}


def turned(faces, P):
    out = {}
    for name, (uv, ref) in faces.items():
        W, H = SIZES[ref]
        n = tuple(int(v) for v in app(P, NORMAL[name]))
        up = tuple(int(v) for v in app(P, UPDIR[name]))
        new = NAME[n]
        d = UPDIR[new]
        right = cross(d, n)
        rot = 0 if up == d else 90 if up == right else 270 if up == tuple(-v for v in right) else 180
        face = {"uv": [round(v * 16 / (H if k % 2 else W), 5) for k, v in enumerate(uv)], "texture": ref}
        if rot:
            face["rotation"] = rot
        out[new] = face
    return out


FACE_BONES = ("lid_", "joy_", "mouth")


def parent_of(bn):
    if bn == "body" or bn.startswith("gem"):
        return None
    return "head" if bn.startswith(("ear_", "puff_", "sprout")) else "body"


def angle_between(a, b):
    tr = sum(a[i][j] * b[i][j] for i in range(3) for j in range(3))
    return math.degrees(math.acos(max(-1, min(1, (tr - 1) / 2))))


def steady(state, key, m):
    """Lam tron nhu snap() nhung giu goc cu neu goc moi chi tot hon chut it (het nhay qua lai)."""
    best = snap(m)
    old = state.get(key)
    if old and angle_between(old[0], m) - angle_between(best[0], m) < 8:
        return old
    state[key] = best
    return best


def place(frame, state):
    """Danh sach (uuid, tam, kich thuoc, P, truc, do) trong khong gian model."""
    data = {BONE[u]: (v[10:13], quat(*v[13:17])) for u, v in zip(baked["uuids"], frame)}
    rels = {}

    def bone_tf(bn):  # (truc moi, phep xoay bu, truc cu) theo chuoi xuong cha
        if bn not in rels:
            p, B = data[bn]
            rel = mul(steady(state, bn, B)[0], T(B))
            par = parent_of(bn)
            if par:
                np_, prel, pp = bone_tf(par)
                new = tuple(np_[i] + app(prel, tuple(p[k] - pp[k] for k in range(3)))[i] for i in range(3))
            else:
                new = tuple(p)
            rels[bn] = (new, rel, p)
        return rels[bn]

    out = []
    for uid_, v in zip(baked["uuids"], frame):
        c, s, eq = v[0:3], v[3:6], v[6:10]
        if max(s) < 0.25 or not FACES[uid_]:
            continue
        bn = BONE[uid_]
        # mat/mieng dung chung phep bien doi voi dau de luon nam khop trong dau khi an
        anchor = "head" if bn.startswith(FACE_BONES) else bn
        new, rel, old = bone_tf("body" if bn.startswith(("wing", "petal")) else anchor)
        pos = tuple(new[i] + app(rel, tuple(c[k] - old[k] for k in range(3)))[i] for i in range(3))
        E = quat(*eq)
        if bn.startswith("wing_") and not bn.startswith("wing_spark"):
            # canh: chi nghieng quanh Z; goc dap (yaw) the bang do khep be ngang -> muot, khong doi truc
            B = data["body"][1]
            local = mul(T(B), E)
            f = max(0.3, math.hypot(local[0][0], local[1][0]))
            tilt = math.degrees(math.atan2(local[1][0], local[0][0]))
            step = max(-45.0, min(45.0, round(tilt / 22.5) * 22.5))
            if uid_ in state and abs(tilt - state[uid_]) < 17:
                step = state[uid_]
            state[uid_] = step
            _, P, axis, deg = snap(mul(mul(rel, B), axis_rot("z", step)))
            s = (s[0] * f, s[1], s[2])
        elif bn.startswith("petal"):
            # vat vay: khong lay do xoe nho (lam tron thanh 22.5 trong gay vay), chi di theo than
            _, P, axis, deg = snap(mul(rel, mul(data["body"][1], axis_rot("y", 45 * int(bn[5:])))))
        elif bn.startswith(FACE_BONES):
            _, P, axis, deg = steady(state, "head_face", mul(rel, data["head"][1]))
        else:
            _, P, axis, deg = steady(state, uid_, mul(rel, E))
        size = tuple(abs(x) for x in app(P, s))
        out.append((uid_, pos, size, P, axis, deg))
    return out


rest = []
for e in cubes:
    frm, to = e["from"], e["to"]
    c = tuple((a + b) / 2 for a, b in zip(frm, to))
    rot = e.get("rotation") or [0, 0, 0]
    org = e["origin"]
    ax = max(range(3), key=lambda i: abs(rot[i]))
    deg = max(-45.0, min(45.0, round(rot[ax] / 22.5) * 22.5))
    if deg:
        d = app(axis_rot("xyz"[ax], deg), tuple(c[i] - org[i] for i in range(3)))
        c = tuple(org[i] + d[i] for i in range(3))
    if FACES[e["uuid"]]:
        rest.append((e["uuid"], c, tuple(b - a for a, b in zip(frm, to)), PERMS[0] if False else ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
                     "xyz"[ax] if deg else None, deg))

TAU = 2 * math.pi
BOB = {"idle": lambda k: 1.6 * math.sin(TAU * k), "fly": lambda k: 1.3 * math.sin(2 * TAU * k),
       "orbit_player": lambda k: 2 * math.sin(3 * TAU * k), "happy": lambda k: 2 * math.sin(math.pi * k) ** 2,
       "greet": lambda k: 1.4 * math.sin(TAU * k), "sleep": lambda k: 1.0 * math.sin(TAU * k),
       "hover": lambda k: 2.4 * math.sin(2 * TAU * k), "despawn": lambda k: 0}


def bob(anim, k):
    if "_to_" in anim:  # noi muot tu nhip dau cua nguon sang dich
        src_, dst = (("orbit_player" if n == "orbit" else n) for n in anim.split("_to_"))
        return BOB[src_](0) * (1 - k) + BOB[dst](0) * k
    return BOB.get(anim, lambda _: 0)(k) * 1.35


sys.path.insert(0, str(ROOT / "source" / "pets"))
import compose

LENGTH = {a["name"]: (len(a["frames"]), a["loop"], a["length"]) for a in baked["anims"]}
posed = {}  # (anim, frame) -> khoi; ("", 0) la the nghi
posed["", 0] = rest
anims, cmd = [], CMD + 1
for a in baked["anims"]:
    n = len(a["frames"])
    state = {}
    for i, f in enumerate(a["frames"]):
        dy = round(bob(a["name"], i / (n if a["loop"] else n - 1)) / compose.ROOT_STEP) * compose.ROOT_STEP
        posed[a["name"], i] = [(u, (p[0], p[1] + dy, p[2]), *rest_) for u, p, *rest_ in place(f, state)]
    ticks = a["length"] * 20 / (n if a["loop"] else n - 1)
    anims.append({"name": a["name"], "loop": a["loop"], "frames": n, "seconds": a["length"],
                  "frame_ticks": round(ticks, 2), "cmd_first": cmd, "cmd_last": cmd + n - 1})
    cmd += n

def pick(step):
    out = {"tinhlinh": rest}
    for name, (n, _, _) in LENGTH.items():
        for i in range(n):
            out[f"tinhlinh_{name}_{i + 1}"] = posed[compose.source(name, i, step, LENGTH)]
    return out


frames, legacy = pick(compose.STEP), pick(compose.LEGACY_STEP)
reach = max(abs(pos[i] - mid[i]) + size[i] / 2 for els in posed.values() for _, pos, size, *_ in els for i in range(3))
K = min(1.0, 23.0 / reach)


def move(p):
    return [round((p[i] - mid[i]) * K + 8, 3) for i in range(3)]


def solid_box(uid_):
    """Khoi duc ca 6 mat (dung de bo mat bi no che)."""
    faces = FACES[uid_]
    return len(faces) == 6 and all(
        ref == "#2" or ref == "#0" and tex.crop((min(uv[0], uv[2]), min(uv[1], uv[3]), max(uv[0], uv[2]), max(uv[1], uv[3])))
        .getchannel("A").getextrema()[0] == 255 for uv, ref in faces.values())


SOLID = {u for u in baked["uuids"] if solid_box(u)}
done = {}


def elements(items):
    if id(items) not in done:
        out = []
        for uid_, pos, size, P, axis, deg in items:
            el = {"from": move([pos[i] - size[i] / 2 for i in range(3)]), "to": move([pos[i] + size[i] / 2 for i in range(3)]),
                  "faces": turned(FACES[uid_], P)}
            if axis and deg:
                el["rotation"] = {"angle": deg, "axis": axis, "origin": move(pos)}
            assert all(-16 <= v <= 32 for key in ("from", "to") for v in el[key])
            out.append((uid_, el, uid_ in SOLID))
        done[id(items)] = out
    return done[id(items)]


def write(rel, data):
    path = PART / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")


if PART.exists():
    for old in [q for q in PART.rglob("*") if q.is_file()]:  # giu thu muc (Windows co the dang khoa)
        old.unlink()
TEXTURE = "onemc:item/pet/tinhlinh"
TEXTURES = {"0": TEXTURE, "1": TEXTURE + "_fx", "2": TEXTURE + "_face", "particle": TEXTURE}
new, old, parts, wholes = compose.emit(
    write, "tinhlinh", TEXTURES,
    {"gui": {"rotation": [15, 160, 0], "scale": [0.6, 0.6, 0.6]}, "ground": {"scale": [0.4, 0.4, 0.4]}},
    {name: elements(items) for name, items in frames.items()}, {name: elements(items) for name, items in legacy.items()})
write("assets/onemc/items/pet/tinhlinh.json", {"model": new["tinhlinh"]})
entries = [{"threshold": at, "model": model} for at, model in compose.ranges(CMD, list(new.values()))]
overrides = [{"predicate": {"custom_model_data": at}, "model": model} for at, model in compose.ranges(CMD, list(old.values()))]
write("assets/minecraft/items/amethyst_shard.json", {"model": {
    "type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0,
    "fallback": {"type": "minecraft:model", "model": "minecraft:item/amethyst_shard"}, "entries": entries}})
write("assets/minecraft/models/item/amethyst_shard.json", {
    "parent": "minecraft:item/generated", "textures": {"layer0": "minecraft:item/amethyst_shard"}, "overrides": overrides})
(PART / "assets/onemc/textures/item/pet").mkdir(parents=True, exist_ok=True)
tex.save(PART / "assets/onemc/textures/item/pet/tinhlinh.png")


def fx_frame(k):
    sheet = Image.new("RGBA", (SHEET_W, SHEET_H))
    for key, (x, y, rect) in cells.items():
        art = atlas.crop(rect)
        w, h = art.size
        if key[0] == "spark":  # chop tat, loe trang
            v = max(0, math.sin(TAU * (2 * k / ANIM_N + key[2] * 0.377))) ** 2
            out = Image.blend(art, Image.new("RGBA", art.size, (255, 248, 255, 255)), 0.8 * v)
            out.putalpha(art.getchannel("A").point(lambda a: int(a * (0.12 + 0.88 * v))))
        else:  # vo canh (bop ngang ve phia goc), nhap nho, vet sang quet qua
            _, _, tier, right = key
            ph = TAU * k / ANIM_N - 0.9 * tier
            nw = max(1, round(w * (1 - 0.34 * (0.5 - 0.5 * math.cos(ph)))))
            out = Image.new("RGBA", (w, h))
            out.paste(art.resize((nw, h), Image.NEAREST), (w - nw if right else 0, round(2 * math.sin(ph))))
            px, span = out.load(), w + h
            at = (k / ANIM_N * span * 1.0 + tier * 9) % span
            for yy in range(h):
                for xx in range(w):
                    r, g, b, a = px[xx, yy]
                    if not a:
                        continue
                    d = abs(((w - xx if right else xx) + yy - at + span / 2) % span - span / 2)
                    lit = max(0, 1 - d / 7) * 0.75
                    glow = 1 + 0.18 * math.sin(ph)
                    px[xx, yy] = (min(255, int(r * glow + (255 - r) * lit)), min(255, int(g * glow + (255 - g) * lit)),
                                  min(255, int(b * glow + (255 - b) * lit)), min(255, int(a * (1 + 0.5 * lit))))
        sheet.paste(out, (x, y))
    return sheet


folder = PART / "assets/onemc/textures/item/pet"
strip = Image.new("RGBA", (SHEET_W, SHEET_H * ANIM_N))
for k in range(ANIM_N):
    strip.paste(fx_frame(k), (0, SHEET_H * k))
strip.save(folder / "tinhlinh_fx.png")
write("assets/onemc/textures/item/pet/tinhlinh_fx.png.mcmeta",
      {"animation": {"frametime": 2, "interpolate": True, "width": SHEET_W, "height": SHEET_H}})

# mat: mo mat / nham mat
rect = next(tuple(f["uv"]) for e in cubes for n_, f in e["faces"].items()
            if n_ == "north" and (f["uv"][2] - f["uv"][0], f["uv"][3] - f["uv"][1]) == (30, 27))
face = atlas.crop(rect)
shut = face.copy()
skin = face.getpixel((15, 17))
from PIL import ImageDraw
d = ImageDraw.Draw(shut)
for x0 in (4, 18):
    d.rectangle([x0, 11, x0 + 7, 20], fill=skin)
    d.line([(x0, 16), (x0 + 1, 17), (x0 + 6, 17), (x0 + 7, 16)], fill=(24, 16, 40, 255))
blink = Image.new("RGBA", (32, 64))
for k, art in enumerate((face, shut)):
    cellimg = Image.new("RGBA", (32, 32), skin)
    cellimg.paste(art, (0, 0))
    blink.paste(cellimg, (0, 32 * k))
blink.save(folder / "tinhlinh_face.png")
write("assets/onemc/textures/item/pet/tinhlinh_face.png.mcmeta",
      {"animation": {"frames": [{"index": 0, "time": 70}, {"index": 1, "time": 4}]}})

meta = json.loads((ROOT / "parts/Roulette/pack.mcmeta").read_text(encoding="utf-8"))
meta["pack"]["description"] = "Pet | OneMC.VN"
write("pack.mcmeta", meta)
(HERE / "pet_frames.json").write_text(json.dumps({
    "item": "amethyst_shard", "item_model": "onemc:pet/tinhlinh", "rest_cmd": CMD,
    "height_px": round((hi[1] - lo[1]) * K, 2), "animations": anims}, indent=1) + "\n", encoding="utf-8", newline="\n")
print(len(frames), "frames,", parts, "phan +", wholes, "client cu, K =", round(K, 4), "cmd", CMD, "->", cmd - 1)
for a in anims:
    print(a["name"], a["frames"], a["frame_ticks"], a["cmd_first"], a["cmd_last"], "loop" if a["loop"] else "once")

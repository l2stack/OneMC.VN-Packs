"""tinhlinh_01_v6 -> parts/Pet/: 1 model nghi + 1 model cho moi frame cua 17 animation.
Chay: python source/tinhlinh/make_pet_part.py
frames.json.gz do bake_frames.js ghi tu Blockbench (nen gzip). Model item Java chi xoay 1 truc theo buoc 22.5,
nen moi xuong/khoi duoc lam tron ve goc gan nhat (kem hoan vi mat cho cac goc 90/180). Vi tri goc (root) bi bo:
module tu di chuyen entity.
"""
import base64, gzip, io, itertools, json, math, shutil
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


def faces_of(e):
    if e["type"] == "mesh":
        uv = next(iter(e["faces"].values()))["uv"]
        return {"north": uv["a"] + uv["c"]}
    out = {}
    for name, f in e["faces"].items():
        u0, v0, u1, v1 = f["uv"]
        if atlas.crop((min(u0, u1), min(v0, v1), max(u0, u1), max(v0, v1))).getchannel("A").getextrema()[1]:
            out[name] = f["uv"]
    return out


FACES = {u: faces_of(by_id[u]) for u in baked["uuids"]}


def turned(faces, P):
    out = {}
    for name, uv in faces.items():
        n = tuple(int(v) for v in app(P, NORMAL[name]))
        up = tuple(int(v) for v in app(P, UPDIR[name]))
        new = NAME[n]
        d = UPDIR[new]
        right = cross(d, n)
        rot = 0 if up == d else 90 if up == right else 270 if up == tuple(-v for v in right) else 180
        face = {"uv": [round(v * 16 / side, 5) for v in uv], "texture": "#0"}
        if rot:
            face["rotation"] = rot
        out[new] = face
    return out


def place(frame):
    """Danh sach (uuid, tam, kich thuoc, P, truc, do) trong khong gian model."""
    out = []
    for uid_, v in zip(baked["uuids"], frame):
        c, s, eq, p, bq = v[0:3], v[3:6], v[6:10], v[10:13], v[13:17]
        if max(s) < 0.25 or not FACES[uid_]:
            continue
        B, E = quat(*bq), quat(*eq)
        Bs = snap(B)[0]
        rel = mul(Bs, T(B))  # dua ca xuong ve goc da lam tron de cac khoi khong roi nhau
        pos = tuple(p[i] + app(rel, tuple(c[k] - p[k] for k in range(3)))[i] for i in range(3))
        _, P, axis, deg = snap(mul(rel, E))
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

frames = {"tinhlinh": rest}
anims, cmd = [], CMD + 1
for a in baked["anims"]:
    n = len(a["frames"])
    for i, f in enumerate(a["frames"]):
        frames[f"tinhlinh_{a['name']}_{i + 1}"] = place(f)
    ticks = a["length"] * 20 / (n if a["loop"] else n - 1)
    anims.append({"name": a["name"], "loop": a["loop"], "frames": n, "seconds": a["length"],
                  "frame_ticks": round(ticks, 2), "cmd_first": cmd, "cmd_last": cmd + n - 1})
    cmd += n

reach = max(abs(pos[i] - mid[i]) + size[i] / 2 for els in frames.values() for _, pos, size, *_ in els for i in range(3))
K = min(1.0, 23.0 / reach)


def move(p):
    return [round((p[i] - mid[i]) * K + 8, 3) for i in range(3)]


def model_elements(items):
    out = []
    for uid_, pos, size, P, axis, deg in items:
        el = {"from": move([pos[i] - size[i] / 2 for i in range(3)]), "to": move([pos[i] + size[i] / 2 for i in range(3)]),
              "faces": turned(FACES[uid_], P)}
        if axis and deg:
            el["rotation"] = {"angle": deg, "axis": axis, "origin": move(pos)}
        out.append(el)
    if not out:  # frame da bien mat hoan toan
        out = [{"from": [8, 8, 8], "to": [8, 8, 8], "faces": {"north": {"uv": [0, 0, 0, 0], "texture": "#0"}}}]
    assert all(-16 <= v <= 32 for e in out for key in ("from", "to") for v in e[key])
    return out


def write(rel, data):
    path = PART / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")


if PART.exists():
    shutil.rmtree(PART)
TEXTURE = "onemc:item/pet/tinhlinh"
entries, overrides = [], []
for offset, (name, items) in enumerate(frames.items()):
    model = f"onemc:item/pet/{name}"
    write(f"assets/onemc/models/item/pet/{name}.json", {
        "textures": {"0": TEXTURE, "particle": TEXTURE}, "elements": model_elements(items),
        "display": {"gui": {"rotation": [15, 160, 0], "scale": [0.6, 0.6, 0.6]}, "ground": {"scale": [0.4, 0.4, 0.4]}}})
    write(f"assets/onemc/items/pet/{name}.json", {"model": {"type": "minecraft:model", "model": model}})
    entries.append({"threshold": CMD + offset, "model": {"type": "minecraft:model", "model": model}})
    overrides.append({"predicate": {"custom_model_data": CMD + offset}, "model": model})
write("assets/minecraft/items/amethyst_shard.json", {"model": {
    "type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0,
    "fallback": {"type": "minecraft:model", "model": "minecraft:item/amethyst_shard"}, "entries": entries}})
write("assets/minecraft/models/item/amethyst_shard.json", {
    "parent": "minecraft:item/generated", "textures": {"layer0": "minecraft:item/amethyst_shard"}, "overrides": overrides})
(PART / "assets/onemc/textures/item/pet").mkdir(parents=True, exist_ok=True)
tex.save(PART / "assets/onemc/textures/item/pet/tinhlinh.png")
meta = json.loads((ROOT / "parts/Roulette/pack.mcmeta").read_text(encoding="utf-8"))
meta["pack"]["description"] = "Pet | OneMC.VN"
write("pack.mcmeta", meta)
(HERE / "pet_frames.json").write_text(json.dumps({
    "item": "amethyst_shard", "item_model": "onemc:pet/tinhlinh[_<anim>_<n>]", "rest_cmd": CMD,
    "height_px": round((hi[1] - lo[1]) * K, 2), "animations": anims}, indent=1) + "\n", encoding="utf-8", newline="\n")
print(len(frames), "models, K =", round(K, 4), "cmd", CMD, "->", cmd - 1)
for a in anims:
    print(a["name"], a["frames"], a["frame_ticks"], a["cmd_first"], a["cmd_last"], "loop" if a["loop"] else "once")

"""Dua pet da duyet vao parts/Pet: 1 model nghi + 1 model cho moi frame cua 17 animation.

Chay SAU source/tinhlinh/make_pet_part.py (script do xoa parts/Pet). CMD cua pet N: 8000 + (N-1)*400.
"""
import json, math, runpy, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PART = ROOT / "parts" / "Pet"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "tinhlinh"))
from petkit import ANIMS

RELEASED = (1, 2, 3, 4, 5)
# lay phan toan goc quay tu script cua tinh linh ma khong chay ca script do
code = (HERE.parent / "tinhlinh" / "make_pet_part.py").read_text(encoding="utf-8")
maths = {"math": math, "itertools": __import__("itertools")}
exec(code[code.index("def mul(a, b):"):code.index("NORMAL = {")] +
     code[code.index("def angle_between(a, b):"):code.index("def place(frame, state):")], maths)
mul, app, axis_rot, steady = (maths[n] for n in ("mul", "app", "axis_rot", "steady"))
I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def euler(r):
    return mul(axis_rot("z", r[2]), mul(axis_rot("y", r[1]), axis_rot("x", r[0])))


def place(p, anim, k, state):
    """Cac khoi (tam, kich thuoc, truc, do, mau) cua mot frame."""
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
            out.append((pos, tuple(abs(x) for x in app(P, size)), axis, deg, e["faces"]["north"]["uv"]))

    for g in p.roots:
        walk(g, I, (0, 0, 0), (0, 0, 0), (1, 1, 1))
    return out


def write(rel, data):
    path = PART / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")


dispatch = json.loads((PART / "assets/minecraft/items/amethyst_shard.json").read_text(encoding="utf-8"))
legacy = json.loads((PART / "assets/minecraft/models/item/amethyst_shard.json").read_text(encoding="utf-8"))
entries = [e for e in dispatch["model"]["entries"] if e["threshold"] < 8000]
overrides = [o for o in legacy["overrides"] if o["predicate"]["custom_model_data"] < 8000]
meta = []
files = {int(f.name.split("_")[1]): f for f in HERE.glob("pet_[0-9]*.py")}
for num in RELEASED:
    p = runpy.run_path(str(files[num]))["p"]
    base = 8000 + (num - 1) * 400
    frames, anims, cmd = {p.slug: place(p, "idle", 0, {})}, [], base + 1
    for name, n, loop, seconds in ANIMS:
        state = {}
        for i in range(n):
            frames[f"{p.slug}_{name}_{i + 1}"] = place(p, name, i / (n if loop else n - 1), state)
        anims.append({"name": name, "loop": loop, "frames": n, "seconds": seconds,
                      "frame_ticks": round(seconds * 20 / (n if loop else n - 1), 2),
                      "cmd_first": cmd, "cmd_last": cmd + n - 1})
        cmd += n
    reach = max(abs(pos[i] - (0, 12, 0)[i]) + size[i] / 2 for els in frames.values() for pos, size, *_ in els for i in range(3))
    K = min(1.0, 23.0 / reach)

    def move(v):
        return [round((v[i] - (0, 12, 0)[i]) * K + 8, 3) for i in range(3)]

    tex = f"onemc:item/pet/{p.slug}"
    (PART / "assets/onemc/textures/item/pet").mkdir(parents=True, exist_ok=True)
    sheet = Image.new("RGBA", (128, 128))
    sheet.paste(p.atlas(), (0, 0))
    sheet.save(PART / f"assets/onemc/textures/item/pet/{p.slug}.png")
    for offset, (name, items) in enumerate(frames.items()):
        els = []
        for pos, size, axis, deg, uv in items:
            face = {"uv": [uv[0] / 8, uv[1] / 8, uv[2] / 8, uv[3] / 8], "texture": "#0"}
            el = {"from": move([pos[i] - size[i] / 2 for i in range(3)]), "to": move([pos[i] + size[i] / 2 for i in range(3)]),
                  "faces": {f: face for f in ("north", "south", "east", "west", "up", "down")}}
            if axis and deg:
                el["rotation"] = {"angle": deg, "axis": axis, "origin": move(pos)}
            els.append(el)
        els = els or [{"from": [8, 8, 8], "to": [8, 8, 8], "faces": {"north": {"uv": [0, 0, 0, 0], "texture": "#0"}}}]
        assert all(-16 <= v <= 32 for e in els for key in ("from", "to") for v in e[key]), name
        model = f"onemc:item/pet/{name}"
        write(f"assets/onemc/models/item/pet/{name}.json", {
            "textures": {"0": tex, "particle": tex}, "elements": els,
            "display": {"gui": {"rotation": [15, 160, 0], "scale": [0.6, 0.6, 0.6]}, "ground": {"scale": [0.4, 0.4, 0.4]}}})
        write(f"assets/onemc/items/pet/{name}.json", {"model": {"type": "minecraft:model", "model": model}})
        entries.append({"threshold": base + offset, "model": {"type": "minecraft:model", "model": model}})
        overrides.append({"predicate": {"custom_model_data": base + offset}, "model": model})
    # khoang trong giua cac pet tra ve vat pham goc
    end = {"type": "minecraft:model", "model": "minecraft:item/amethyst_shard"}
    entries.append({"threshold": cmd, "model": end})
    meta.append({"id": p.slug, "name": p.name, "item_model": f"onemc:pet/{p.slug}[_<anim>_<n>]", "rest_cmd": base,
                 "scale_k": round(K, 4), "animations": anims})
    print(p.slug, len(frames), "models K", round(K, 3), "cmd", base, cmd - 1)

entries.sort(key=lambda e: e["threshold"])
dispatch["model"]["entries"] = entries
write("assets/minecraft/items/amethyst_shard.json", dispatch)
legacy["overrides"] = overrides
write("assets/minecraft/models/item/amethyst_shard.json", legacy)
(HERE / "pets_pack.json").write_text(json.dumps({"item": "amethyst_shard", "pets": meta}, indent=1) + "\n",
                                     encoding="utf-8", newline="\n")

"""Dua pet da duyet vao parts/Pet: 1 model nghi + 1 model cho moi frame cua 17 animation.

Chay SAU source/tinhlinh/make_pet_part.py (script do xoa parts/Pet). CMD cua pet N: 8000 + (N-1)*400.
"""
import contextlib, io, json, runpy, sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PART = ROOT / "parts" / "Pet"
sys.path.insert(0, str(HERE))
import petkit
import slim
from petkit import ANIMS

RELEASED = tuple(sorted({
    1, 2, 3, 4, 5,  # v2.8.0
    # than thoai (7)
    10, 56, 72, 82, 83, 103, 104,
    # huyen thoai (11)
    11, 15, 22, 59, 65, 71, 77, 105, 107, 125, 126,
    # su thi (13 + pet 1, 2)
    7, 8, 9, 12, 51, 54, 58, 62, 70, 109, 110, 111, 129,
    # thuong (18 + pet 3, 4, 5)
    6, 13, 14, 19, 21, 24, 29, 31, 36, 39, 50, 61, 94, 113, 117, 118, 135, 139,
}))
from engine import turned


def write(rel, data):
    path = PART / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")


def build(num):
    """Ghi model + texture cua 1 pet; tra ve (entries, overrides, meta, dong tom tat)."""
    petkit.Pet.save = lambda self: None  # chi can du lieu, khong ve lai preview
    path = next(HERE.glob(f"pet_{num:03d}_*.py"))
    with contextlib.redirect_stdout(io.StringIO()):
        p = runpy.run_path(str(path))["p"]
    entries, overrides = [], []
    base = 8000 + (num - 1) * 400
    strip, side, count = p.atlas()
    frames = slim.frames(p)
    anims, cmd = [], base + 1
    for name, n, loop, seconds in ANIMS:
        anims.append({"name": name, "loop": loop, "frames": n, "seconds": seconds,
                      "frame_ticks": round(seconds * 20 / (n if loop else n - 1), 2),
                      "cmd_first": cmd, "cmd_last": cmd + n - 1})
        cmd += n
    reach = max(abs(pos[i] - (0, 12, 0)[i]) + size[i] / 2 for els in frames.values() for pos, size, *_ in els for i in range(3))
    K = min(1.0, 23.0 / reach)

    def move(v):
        return [round((v[i] - (0, 12, 0)[i]) * K + 8, 3) for i in range(3)]

    static, moving, uvmap = slim.split(p, strip, side, count)
    solid = slim.opaque(p, strip, side, count)
    folder = PART / "assets/onemc/textures/item/pet"
    folder.mkdir(parents=True, exist_ok=True)
    textures = {}
    if static:
        static.save(folder / f"{p.slug}.png")
        textures["0"] = f"onemc:item/pet/{p.slug}"
    if moving:  # hieu ung dong chay tren client, khong can module
        moving.save(folder / f"{p.slug}_fx.png")
        write(f"assets/onemc/textures/item/pet/{p.slug}_fx.png.mcmeta", {"animation": {"frametime": 6}})
        textures["1"] = f"onemc:item/pet/{p.slug}_fx"
    textures["particle"] = textures.get("0") or textures["1"]
    seen, baked = {}, {}  # model giong het nhau dung chung (nhe pack va RAM client)
    for offset, (name, items) in enumerate(frames.items()):
        model = baked.get(id(items))
        if model is None:
            els, hard = [], []
            for pos, size, P, axis, deg, e in items:
                faces = {}
                for fname, (uv, rot) in turned(e["faces"], P).items():
                    tex, uv16 = uvmap(uv)
                    faces[fname] = {"uv": uv16, "texture": f"#{tex}"}
                    if rot:
                        faces[fname]["rotation"] = rot
                el = {"from": move([pos[i] - size[i] / 2 for i in range(3)]), "to": move([pos[i] + size[i] / 2 for i in range(3)]),
                      "faces": faces}
                if axis and deg:
                    el["rotation"] = {"angle": deg, "axis": axis, "origin": move(pos)}
                if e["_glow"]:  # tu phat sang (1.21.2+), ban cu bo qua
                    el["light_emission"], el["shade"] = 15, False
                els.append(el)
                hard.append(e["uuid"] in solid)
            els = slim.cull(els, hard) or [{"from": [8, 8, 8], "to": [8, 8, 8], "faces": {"north": {"uv": [0, 0, 0, 0], "texture": "#0"}}}]
            assert all(-16 <= v <= 32 for e in els for key in ("from", "to") for v in e[key]), name
            body = {"textures": textures, "elements": els,
                    "display": {"gui": {"rotation": [15, 160, 0], "scale": [0.6, 0.6, 0.6]}, "ground": {"scale": [0.4, 0.4, 0.4]}}}
            key = json.dumps(body, sort_keys=True)
            model = seen.get(key)
            if model is None:
                model = seen[key] = f"onemc:item/pet/{name}"
                write(f"assets/onemc/models/item/pet/{name}.json", body)
            baked[id(items)] = model
        write(f"assets/onemc/items/pet/{name}.json", {"model": {"type": "minecraft:model", "model": model}})
        entries.append({"threshold": base + offset, "model": {"type": "minecraft:model", "model": model}})
        overrides.append({"predicate": {"custom_model_data": base + offset}, "model": model})
    # khoang trong giua cac pet tra ve vat pham goc
    end = {"type": "minecraft:model", "model": "minecraft:item/amethyst_shard"}
    entries.append({"threshold": cmd, "model": end})
    meta = {"id": p.slug, "name": p.name, "item_model": f"onemc:pet/{p.slug}[_<anim>_<n>]", "rest_cmd": base,
            "scale_k": round(K, 4), "animations": anims}
    return entries, overrides, meta, f"{p.slug} {len(frames)} frames {len(seen)} models K {K:.3f} cmd {base} {cmd - 1}"


def main():
    dispatch = json.loads((PART / "assets/minecraft/items/amethyst_shard.json").read_text(encoding="utf-8"))
    legacy = json.loads((PART / "assets/minecraft/models/item/amethyst_shard.json").read_text(encoding="utf-8"))
    entries = [e for e in dispatch["model"]["entries"] if e["threshold"] < 8000]
    overrides = [o for o in legacy["overrides"] if o["predicate"]["custom_model_data"] < 8000]
    meta = []
    with Pool() as pool:
        for more, old, info, line in pool.map(build, RELEASED):
            entries += more
            overrides += old
            meta.append(info)
            print(line)
    entries.sort(key=lambda e: e["threshold"])
    dispatch["model"]["entries"] = entries
    write("assets/minecraft/items/amethyst_shard.json", dispatch)
    legacy["overrides"] = overrides
    write("assets/minecraft/models/item/amethyst_shard.json", legacy)
    (HERE / "pets_pack.json").write_text(json.dumps({"item": "amethyst_shard", "pets": meta}, indent=1) + "\n",
                                         encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

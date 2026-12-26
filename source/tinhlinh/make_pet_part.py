"""tinhlinh_01_v6.bbmodel (dang nghi, tinh) -> parts/Pet/. Chay: python source/tinhlinh/make_pet_part.py
Model item Java: chi cube, moi cube xoay 1 truc theo buoc 22.5, toa do -16..32. Animation khong xuat duoc.
"""
import base64, io, json, shutil
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PART = ROOT / "parts" / "Pet"
CMD = 7501
src = json.loads((HERE / "tinhlinh_01_v6.bbmodel").read_text(encoding="utf-8"))
atlas = Image.open(io.BytesIO(base64.b64decode(src["textures"][0]["source"].split(",", 1)[1]))).convert("RGBA")
side = max(atlas.size)
tex = Image.new("RGBA", (side, side))
tex.paste(atlas, (0, 0))

cubes = [e for e in src["elements"] if e["type"] == "cube"]  # bo cac tam bieu cam (mesh)
lo = [min(e["from"][i] for e in cubes) for i in range(3)]
hi = [max(e["to"][i] for e in cubes) for i in range(3)]
mid = [0, (lo[1] + hi[1]) / 2, 0]
reach = max(max(abs(lo[0]), hi[0]), (hi[1] - lo[1]) / 2, max(abs(lo[2]), hi[2]))
K = min(1.0, 23.0 / reach)  # nam gon trong -16..32 (ke ca sau khi xoay)


def move(p):
    return [round((p[i] - mid[i]) * K + 8, 4) for i in range(3)]


elements = []
for e in cubes:
    faces = {}
    for name, f in e["faces"].items():
        u0, v0, u1, v1 = f["uv"]
        if atlas.crop((min(u0, u1), min(v0, v1), max(u0, u1), max(v0, v1))).getchannel("A").getextrema()[1] == 0:
            continue
        faces[name] = {"uv": [round(v * 16 / side, 5) for v in f["uv"]], "texture": "#0"}
    if not faces:
        continue
    out = {"from": move(e["from"]), "to": move(e["to"]), "faces": faces}
    rot = e.get("rotation") or [0, 0, 0]
    axis = max(range(3), key=lambda i: abs(rot[i]))
    angle = max(-45.0, min(45.0, round(rot[axis] / 22.5) * 22.5))
    if angle:
        out["rotation"] = {"angle": angle, "axis": "xyz"[axis], "origin": move(e["origin"])}
    elements.append(out)
assert all(-16 <= v <= 32 for e in elements for k in ("from", "to") for v in e[k])


def write(rel, data):
    path = PART / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")


if PART.exists():
    shutil.rmtree(PART)
MODEL = "onemc:item/pet/tinhlinh"
write("assets/onemc/models/item/pet/tinhlinh.json", {
    "textures": {"0": MODEL, "particle": MODEL}, "elements": elements,
    "display": {"gui": {"rotation": [15, 160, 0], "scale": [0.6, 0.6, 0.6]},
                "ground": {"scale": [0.4, 0.4, 0.4]}}})
write("assets/onemc/items/pet/tinhlinh.json", {"model": {"type": "minecraft:model", "model": MODEL}})
write("assets/minecraft/items/amethyst_shard.json", {"model": {
    "type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0,
    "fallback": {"type": "minecraft:model", "model": "minecraft:item/amethyst_shard"},
    "entries": [{"threshold": CMD, "model": {"type": "minecraft:model", "model": MODEL}}]}})
write("assets/minecraft/models/item/amethyst_shard.json", {
    "parent": "minecraft:item/generated", "textures": {"layer0": "minecraft:item/amethyst_shard"},
    "overrides": [{"predicate": {"custom_model_data": CMD}, "model": MODEL}]})
(PART / "assets/onemc/textures/item/pet").mkdir(parents=True, exist_ok=True)
tex.save(PART / "assets/onemc/textures/item/pet/tinhlinh.png")
shutil.copy(ROOT / "parts/Roulette/pack.mcmeta", PART / "pack.mcmeta")
meta = json.loads((PART / "pack.mcmeta").read_text(encoding="utf-8"))
meta["pack"]["description"] = "Pet | OneMC.VN"
write("pack.mcmeta", meta)
print(len(elements), "elements, K =", round(K, 4), "height px =", round((hi[1] - lo[1]) * K, 2))

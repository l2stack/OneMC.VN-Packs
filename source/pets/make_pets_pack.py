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
import attack
import petkit
import slim
from petkit import ANIMS

# pet da phat hanh: so -> ten hien thi, xep theo hang (module Mascot doc name_vi/tier trong pets_pack.json)
TIERS = {
    "thần thoại": {10: "Nguyệt Thần Liên Hoa", 56: "Thánh Gióng", 72: "Phù Thủy Trăng Khuyết", 82: "Âu Cơ",
                   83: "Lạc Long Quân", 103: "Thần Tài", 104: "Tuyết Nữ Hoa Dù"},
    "huyền thoại": {11: "Kỳ Lân Lôi Đình", 15: "Chu Tước Xích Diễm", 22: "Bạch Hổ Kim Phong", 59: "Cá Chép Hóa Rồng",
                    65: "Nghê Thần Canh Cổng", 71: "Thiên Mã Cực Quang", 77: "Khổng Tước Ngọc", 105: "Kim Ô Thái Dương",
                    107: "Lân Múa Khai Xuân", 125: "Cá Voi Đảo Mây", 126: "Kim Quy Hồ Gươm"},
    "sử thi": {1: "Lõi Tinh Vân", 2: "Cáo Lửa Ba Đuôi", 7: "Rồng Băng Con", 8: "Sách Phép Biết Bay",
               9: "Tiểu Hành Tinh Vành Đai", 12: "Đồng Hồ Cát Thời Gian", 51: "Đèn Kéo Quân", 54: "Máy Gắp Thú",
               58: "Khinh Khí Cầu Phiêu Lưu", 62: "Đèn Thần Thảm Bay", 70: "Trống Đồng Linh", 109: "Máy Game Thùng",
               110: "Tàu Ngầm Thám Hiểm", 111: "Quả Cầu Tuyết", 129: "Đàn Tranh Linh Âm"},
    "thường": {3: "Nấm Đèn Lồng", 4: "Drone Bưu Tá", 5: "Sứa Sao Đêm", 6: "Ly Trà Sữa", 13: "Ếch Lá Sen",
               14: "Ốc Sên Mang Nhà", 19: "Bánh Bao Xửng Tre", 21: "Mèo Tam Thể Thùng Giấy", 24: "Vịt Vàng Phao Bơi",
               29: "Gấu Trúc Ôm Trúc", 31: "Cánh Cụt Khăn Len", 36: "Cún Shiba", 39: "Heo Đất", 50: "Cá Nóc Phồng",
               61: "Thỏ Cà Rốt", 94: "Axolotl Hồng", 113: "Gấu Trúc Đỏ", 117: "Bánh Chưng Tết",
               118: "Dưa Hấu Mát Lạnh", 135: "Sư Tử Con", 139: "Phin Cà Phê Sữa"},
}
INFO = {num: (name, tier) for tier, pets in TIERS.items() for num, name in pets.items()}
RELEASED = tuple(sorted(INFO))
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
    if INFO[num][1] == "thần thoại":
        attack.apply(p, num)
    strip, side, count = p.atlas()
    frames = slim.frames(p)
    anims, cmd = [], base + 1
    for name, n, loop, seconds in ANIMS + getattr(p, "extra_anims", []):
        anims.append({"name": name, "loop": loop, "frames": n, "seconds": seconds,
                      "frame_ticks": round(seconds * 20 / (n if loop else n - 1), 2),
                      "cmd_first": cmd, "cmd_last": cmd + n - 1})
        cmd += n
    reach = max(abs(pos[i] - (0, 12, 0)[i]) + size[i] / 2 for key, els in frames.items() if "_attack_" not in key  # chieu bay xa khong lam pet nho lai
                for pos, size, *_ in els for i in range(3))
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
    meta = {"id": p.slug, "name": p.name, "name_vi": INFO[num][0], "tier": INFO[num][1], "item_model": f"onemc:pet/{p.slug}[_<anim>_<n>]", "rest_cmd": base,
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
    (HERE / "pets_pack.json").write_text(json.dumps({"item": "amethyst_shard", "pets": meta}, indent=1, ensure_ascii=False) + "\n",
                                         encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sprite 2D 32x32 cho part Tools. Chạy: python3 source/shard-tools/gen_toolskins.py (cần Pillow)."""
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
PART = ROOT.parent.parent / "parts" / "Tools" / "assets" / "minecraft"

# dải tối -> sáng cho từng chất liệu, và màu viền (tối cùng tông, không dùng đen)
RAMPS = {
    "head": "#4a1066 #6c1a94 #9228bc #b948da #dc80f2 #fbe6ff",
    "wood": "#4a1a18 #6e3420 #8c5028 #aa7034",
    "iron": "#45425a #66647c #8c8ba2 #b4b4c6 #dadae6 #ffffff",
    "gold": "#7a3c0c #b06a14 #e0a024 #ffd24a #fff3a8",
    "hazard": "#2a1c06 #e8b81c",
    "water": "#1a2c88 #2a50c4 #3f7ae4 #7ab4ff",
    "lava": "#8a1c04 #cc480a #f68414 #ffd040",
    "void": "#160a20 #2a1838",
}
OUTLINE = {"head": "#24062f", "wood": "#1f060e", "iron": "#1d1a2c", "gold": "#3a1804", "hazard": "#1f060e",
           "water": "#1d1a2c", "lava": "#1d1a2c", "void": "#1d1a2c"}


def haft():
    cells = {}
    # cán: chéo từ góc dưới trái lên tới đầu cúp, sáng tối xen kẽ từng đoạn
    for i in range(21):
        x, y = 2 + i, 29 - i
        cells[x, y] = ("wood", 3 if i % 4 < 2 else 2)
        cells[x + 1, y] = ("wood", 1 if i % 4 < 2 else 0)
        cells[x + 1, y + 1] = ("wood", 0)                      # cán dày 3 nét
    for x, y, v in ((1, 29, 1), (1, 30, 0), (2, 30, 1), (3, 30, 0), (2, 28, 2)):   # chuôi phình
        cells[x, y] = ("wood", v)

    return cells


def pickaxe():
    cells = haft()
    # đầu cúp: vòm đối xứng qua trục cán; (tâm x, tâm y, nửa bề dày) từ khớp ra mũi
    ARM = [(23.0, 8.0, 3.1), (19.5, 5.3, 2.6), (15.0, 3.6, 2.1), (10.0, 3.3, 1.5), (5.0, 5.0, .5)]


    def nearest(px, py):
        """Khoảng cách có dấu tới sống lưỡi (âm = phía ngoài vòm), độ dày và vị trí dọc lưỡi."""
        best = None
        for k, ((x0, y0, w0), (x1, y1, w1)) in enumerate(zip(ARM, ARM[1:])):
            dx, dy = x1 - x0, y1 - y0
            t = max(0, min(1, ((px - x0) * dx + (py - y0) * dy) / (dx * dx + dy * dy)))
            qx, qy, w = x0 + dx * t, y0 + dy * t, w0 + (w1 - w0) * t
            d = math.hypot(px - qx, py - qy)
            if best is None or d - w < best[0] - best[1]:
                side = -1 if (px - qx) * dy - (py - qy) * dx < 0 else 1
                best = (d, w, (k + t) / (len(ARM) - 1), side * d)
        return best


    for x in range(32):
        for y in range(32):
            upper = x + y <= 31
            px, py = (x, y) if upper else (31 - y, 31 - x)      # lật gương qua trục cán
            d, w, along, signed = nearest(px, py)
            if d > w:
                continue
            outer = signed / w                                    # +1 mép ngoài, -1 mép trong
            v = 3 if outer > .25 else 2 if outer > -.45 else 1
            if .28 < along < .55 and outer > 0:                   # vệt bắt sáng giữa lưỡi
                v += 1
            if along < .2 and abs(outer) < .5:
                v += 1
            if along > .75:
                v -= 1
            if not upper:
                v -= 1                                            # nhánh dưới khuất sáng
            cells[x, y] = ("head", max(0, min(5, v)))
    # khớp và đốm phản quang
    for (x, y), v in {(22, 8): 4, (23, 7): 4, (23, 8): 5, (24, 8): 4, (23, 9): 3, (22, 9): 3, (22, 7): 3,
                      (13, 3): 5, (14, 3): 5, (12, 3): 4, (15, 4): 4, (19, 5): 5}.items():
        cells[x, y] = ("head", v)


    # cổ ôm cán: khớp nhô xuống như cúp trong ảnh mẫu
    for (x, y), v in {(21, 8): 4, (20, 9): 3, (21, 9): 4, (21, 10): 2, (22, 10): 3, (23, 10): 1, (20, 10): 2,
                      (22, 11): 1, (19, 10): 1, (21, 11): 1, (24, 9): 2, (25, 8): 3, (24, 7): 4}.items():
        cells[x, y] = ("head", v)


    return cells


def inside(points):
    mask = Image.new("1", (32, 32))
    ImageDraw.Draw(mask).polygon(points, fill=1, outline=1)
    return [(x, y) for x in range(32) for y in range(32) if mask.getpixel((x, y))]


def mirror(point):
    """Lật qua trục cán (đường chéo x + y = 31)."""
    return 31 - point[1], 31 - point[0]


def away(point, path):
    """Khoảng cách từ điểm tới đường gấp khúc."""
    best = 99
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        dx, dy = x1 - x0, y1 - y0
        t = max(0, min(1, ((point[0] - x0) * dx + (point[1] - y0) * dy) / (dx * dx + dy * dy)))
        best = min(best, math.hypot(point[0] - x0 - dx * t, point[1] - y0 - dy * t))
    return best


BIT = [(20, 7), (16, 6), (14, 1), (9, 3), (6, 8), (5, 14), (8, 20), (13, 19), (15, 15), (19, 13), (23, 11),
       (23, 8)]
EDGE = [(14, 1), (9, 3), (6, 8), (5, 14), (8, 20)]


def blade(cells, points, edge, dim=0):
    """Lưỡi rìu: mép cắt sáng trắng, tối dần vào họng; vệt bắt sáng gần đỉnh."""
    for p in inside(points):
        d = away(p, edge)
        v = 5 if d < 1 else 4 if d < 2.6 else 3 if d < 5 else 2 if d < 8 else 1
        if d >= 1:
            v -= dim
        cells[p] = ("head", max(0, v))
    for p, v in (((10, 5), 5), ((11, 4), 5), ((8, 8), 5)):
        q = p if not dim else mirror(p)
        cells[q] = ("head", v - dim)


def socket(cells):
    for p in inside([(21, 6), (25, 6), (25, 10), (23, 12), (19, 10)]):
        cells[p] = ("head", 2 if p[0] + p[1] > 31 else 3)
    cells[22, 8] = cells[23, 7] = ("head", 4)


def chopaxe():
    cells = haft()
    for p in inside([(23, 6), (26, 5), (28, 7), (26, 9), (24, 10)]):    # gáy rìu
        cells[p] = ("head", 1 if p[0] + p[1] > 33 else 2)
    blade(cells, BIT, EDGE)
    socket(cells)
    return cells


def sellaxe():
    cells = haft()
    twin = [(21, 7), (17, 5), (14, 1), (9, 3), (6, 8), (5, 14), (9, 15), (12, 12), (18, 11), (21, 11)]
    blade(cells, twin, EDGE)
    blade(cells, [mirror(p) for p in twin], [mirror(p) for p in EDGE], dim=1)
    for x in range(32):                                               # đồng xu vàng ở khớp
        for y in range(32):
            d = math.hypot(x - 22, y - 9)
            if d <= 4.3:
                v = 0 if d > 3.4 else 3 if x + y < 31 else 2
                cells[x, y] = ("gold", v)
    for p in ((21, 8), (22, 8), (21, 9), (22, 10), (23, 10), (23, 9)):
        cells[p] = ("gold", 0)
    cells[20, 7] = cells[21, 6] = ("gold", 4)
    return cells


def nukeshovel():
    cells = haft()
    upper = [(19, 12), (15, 9), (16, 5), (21, 2), (30, 1)]
    for p in inside(upper + [mirror(p) for p in reversed(upper[:-1])]):
        x, y = p
        side = x + y - 31                                              # <0: nửa sáng
        rim = away(p, upper) < 1.2
        v = 5 if rim else 3 if side < -1 else 4 if side < 1 else 2
        if not rim and away(p, [mirror(q) for q in upper]) < 1.6:
            v = 1
        cells[p] = ("head", v)
    cells[21, 5] = cells[22, 4] = cells[23, 4] = ("head", 5)
    for i in range(3):                                                 # cổ xẻng có vạch cảnh báo
        for dx, dy in ((-2, -1), (-1, -1), (-1, 0), (0, 0), (0, 1), (1, 1), (1, 2)):
            cells[18 - i + dx + 1, 12 + i + dy - 1] = ("hazard", 1 if i != 1 else 0)
    return cells


def bucket(fill):
    """Xô sắt dáng vanilla, đai tím Shard, quai sắt."""
    cells = {}
    handle = Image.new("1", (32, 32))
    ImageDraw.Draw(handle).line([(5, 13), (8, 6), (12, 3), (19, 3), (23, 6), (26, 13)], fill=1, width=2)
    for x in range(32):
        for y in range(32):
            if handle.getpixel((x, y)):
                cells[x, y] = ("iron", 3 if x < 16 else 1)
    for x, y in inside([(4, 13), (27, 13), (24, 28), (20, 30), (11, 30), (7, 28)]):
        v = 5 if x < 7 else 4 if x < 11 else 3 if x < 19 else 2 if x < 23 else 1
        if y > 27:
            v = max(0, v - 1)
        cells[x, y] = ("iron", v)
        if 18 <= y <= 21:
            cells[x, y] = ("head", max(0, v - (y == 21) + (y == 18) - 1))
    for x, y in inside([(3, 12), (8, 9), (23, 9), (28, 12), (28, 13), (23, 16), (8, 16), (3, 13)]):
        cells[x, y] = ("iron", 5 if y < 12 and x < 17 else 4 if x < 17 else 3)
    for x, y in inside([(6, 12), (9, 11), (22, 11), (25, 12), (22, 14), (9, 14)]):
        if fill:
            v = 1 if y == 11 else 2
            if (x, y) in ((10, 12), (11, 12), (12, 12), (19, 13), (20, 13)):
                v = 3
            cells[x, y] = (fill, v)
        else:
            cells[x, y] = ("void", 0 if y < 13 else 1)
    return cells


SPRITES = {
    "pickaxe3x3": pickaxe, "chopaxe": chopaxe, "sellaxe": sellaxe, "nukeshovel": nukeshovel,
    "stackbucket_empty": lambda: bucket(None), "stackbucket_water": lambda: bucket("water"),
    "stackbucket_lava": lambda: bucket("lava"),
}
# vật phẩm gốc -> [(custom_model_data, sprite)]
BASES = {
    "netherite_pickaxe": [(7301, "pickaxe3x3")],
    "netherite_axe": [(7302, "chopaxe"), (7303, "sellaxe")],
    "netherite_shovel": [(7304, "nukeshovel")],
    "bucket": [(7305, "stackbucket_empty"), (7306, "stackbucket_water"), (7307, "stackbucket_lava")],
}


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)


def render(cells):
    image = Image.new("RGBA", (32, 32))
    ramps = {k: v.split() for k, v in RAMPS.items()}
    for x in range(32):
        for y in range(32):
            if (x, y) in cells:
                kind, v = cells[x, y]
                image.putpixel((x, y), rgb(ramps[kind][min(v, len(ramps[kind]) - 1)]))
                continue
            near = [cells[p][0] for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if p in cells]
            if near:
                image.putpixel((x, y), rgb(OUTLINE["head" if "head" in near else near[0]]))
    return image


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def main():
    textures = PART / "textures" / "item"
    textures.mkdir(parents=True, exist_ok=True)
    sheet = Image.new("RGB", (4 * 272, 2 * 300), "#173a4a")
    draw = ImageDraw.Draw(sheet)
    for i, (name, make) in enumerate(SPRITES.items()):
        image = render(make())
        image.save(textures / f"{name}.png")
        parent = "generated" if name.startswith("stackbucket") else "handheld"
        save(PART / "models" / "item" / f"{name}.json",
             {"parent": f"minecraft:item/{parent}", "textures": {"layer0": f"minecraft:item/{name}"}})
        x, y = i % 4 * 272, i // 4 * 300
        big = image.resize((256, 256), Image.Resampling.NEAREST)
        sheet.paste(big, (x + 8, y + 8), big)
        sheet.paste(image, (x + 120, y + 264), image)
        draw.text((x + 8, y + 276), name, fill="#e8eef2")
    sheet.save(ROOT / "preview.png")
    for base, entries in BASES.items():
        ref = lambda name: {"type": "minecraft:model", "model": f"minecraft:item/{name}"}
        save(PART / "items" / f"{base}.json", {"model": {
            "type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0,
            "fallback": ref(base),
            "entries": [{"threshold": value, "model": ref(name)} for value, name in entries]}})


if __name__ == "__main__":
    main()

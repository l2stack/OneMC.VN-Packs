#!/usr/bin/env python3
from pathlib import Path
import json
import math
import random

from PIL import Image, ImageDraw, ImageFont

PALETTE = {
    "steel": (58, 42, 96),
    "edge": (186, 168, 236),
    "gold": (214, 200, 244),
    "grip": (30, 22, 50),
    "dark": (22, 15, 40),
    "root": (35, 12, 49),
    "deep": (91, 24, 127),
    "shard": (170, 0, 170),
    "tip": (249, 232, 255),
    "water": (31, 108, 205),
    "water_glint": (131, 201, 255),
    "lava_crack": (125, 42, 18),
    "lava": (239, 101, 17),
    "lava_glow": (255, 213, 76),
}

ROOT = Path(__file__).resolve().parent
TOOLS = {
    "pickaxe3x3": "Cúp đào 3x3",
    "chopaxe": "Rìu chặt cây",
    "sellaxe": "Rìu bán đồ",
    "nukeshovel": "Xẻng nuke",
    "stackbucket_empty": "Xô stack rỗng",
    "stackbucket_water": "Xô stack nước",
    "stackbucket_lava": "Xô stack lava",
}
BUCKET_CONTENTS = {
    "stackbucket_empty": None,
    "stackbucket_water": "water",
    "stackbucket_lava": "lava",
}
BODY_TILES = ("steel", "edge", "gold", "grip", "dark", "coin", "scoop")
CRYSTAL_TILES = ("crystal", "facet", "water", "lava")
FRAME_TICKS = 2
S = 4  # texel/pixel cũ: atlas 256x256 (ô 64) nhưng model vẫn khai texture_size 64
FRAMES = 16
FRAGMENTS = 9


def color(rgb, factor):
    return tuple(max(0, min(255, round(value * factor))) for value in rgb)


def mix(start, end, amount):
    return tuple(round(a + (b - a) * amount) for a, b in zip(start, end))


def atlas():
    n = 16 * S
    sheet = Image.new("RGBA", (64 * S, 64 * S))
    for index, name in enumerate(BODY_TILES):
        if name == "scoop":
            base = mix(PALETTE["steel"], PALETTE["edge"], 0.31)
        else:
            base = PALETTE["gold" if name == "coin" else name]
        rng = random.Random(index)
        coarse = [[rng.uniform(-.06, .06) for _ in range(n // 2)] for _ in range(n // 2)]
        tile = Image.new("RGBA", (n, n))
        draw = ImageDraw.Draw(tile)
        for y in range(n):
            for x in range(n):
                brightness = 1.14 - y / S * 0.017 + coarse[y // 2][x // 2] + rng.uniform(-.035, .035)
                if name == "grip" and ((y + x // 2) // 2) % 5 == 0:
                    brightness *= 1.45
                if name in ("steel", "scoop", "dark") and (x * 7 + y * 3) % 61 == 0:
                    brightness *= 1.35  # hạt sáng li ti
                tile.putpixel((x, y), (*color(base, brightness), 255))
        if name == "coin":
            draw.ellipse((S, S, 14 * S, 14 * S), fill=color(base, 1.30))
            draw.ellipse((3 * S, 3 * S, 12 * S, 12 * S), fill=color(base, 0.75))
            w = max(1, S // 2)
            draw.line((8 * S, 4 * S, 8 * S, 11 * S), fill=color(base, 1.44), width=w)
            draw.line([(10 * S, 5 * S), (6 * S, 5 * S), (6 * S, 8 * S), (10 * S, 8 * S), (10 * S, 10 * S), (6 * S, 10 * S)],
                      fill=color(base, 1.44), width=w)
        else:
            for _ in range(5):  # vết xước chéo
                x0, y0 = rng.randrange(n), rng.randrange(n)
                draw.line((x0, y0, x0 + rng.randrange(3, 9) * S // 2, y0 + rng.randrange(-3, 4)), fill=color(base, 1.28))
            draw.line((0, 0, n - 1, 0), fill=color(base, 1.38), width=S // 2)
            draw.line((0, n - 1, n - 1, n - 1), fill=color(base, 0.66), width=S // 2)
        sheet.paste(tile, (index % 4 * n, index // 4 * n))
    return sheet


def crystal_atlas(frame, fluid):
    n = 16 * S
    sheet = Image.new("RGBA", (64 * S, 64 * S))
    ramp = [PALETTE[name] for name in ("root", "deep", "shard", "tip")]
    pulse = (1 + math.sin(math.tau * frame / FRAMES)) / 2
    rng = random.Random(frame * 31 + 7)
    for index, name in enumerate(CRYSTAL_TILES[:2]):
        for y in range(n):
            height = (n - 1 - y) / (n - 1)
            for x in range(n):
                streak = ((x + y - 2 * S * frame * 8 // FRAMES * 2) % n) < 3 * S // 2
                grain = ((x * 13 + y * 7 + frame * 5) % 37) == 0
                level = min(3, 3 * height + 0.24 * (pulse + streak) * height + (.5 if grain else 0) * height)
                stop = min(2, int(level))
                rgb = mix(ramp[stop], ramp[stop + 1], level - stop)
                rgb = color(rgb, (0.78 if name == "facet" else 1) * (1 + rng.uniform(-.05, .05)))
                sheet.putpixel((index * n + x, y), (*rgb, 255))
    if fluid:
        draw_fluid(sheet, fluid, frame)
    return sheet


def draw_fluid(sheet, fluid, frame):
    n = 16 * S
    offset = CRYSTAL_TILES.index(fluid) * n
    for y in range(n):
        for x in range(n):
            if abs(x - 7.5 * S) + abs(y - 7.5 * S) > 11 * S:
                continue
            if fluid == "water":
                ripple = (1 + math.sin(math.tau * (x / S + 2 * y / S - 4 * frame / FRAMES * 4) / 16)) / 2
                rgb = mix(PALETTE["water"], PALETTE["water_glint"], 0.12 + 0.27 * ripple ** 3)
                alpha = 225
            else:
                rgb = mix(PALETTE["lava"], PALETTE["lava_glow"], (((3 * x + 5 * y) // 2 + frame * 3) % 23) / 26)
                alpha = 255
            sheet.putpixel((offset + x, y), (*rgb, alpha))
    if fluid == "lava":
        draw = ImageDraw.Draw(sheet)
        for crack in (
            ((3, 5), (6, 6), (7, 9), (11, 9), (13, 11)),
            ((7, 9), (5, 11), (6, 14)),
            ((11, 9), (11, 6), (13, 4)),
        ):
            draw.line([(offset + x * S, y * S) for x, y in crack], fill=PALETTE["lava_crack"], width=S // 2)


def uv(name):
    tiles = CRYSTAL_TILES if name in CRYSTAL_TILES else BODY_TILES
    index = tiles.index(name)
    u, v = index % 4 * 4, index // 4 * 4
    return [u, v, u + 4, v + 4]


def _turn(v, r):  # rotationXYZ của Minecraft: Rz, rồi Ry, rồi Rx
    x, y, z = v
    a = math.radians(r[2]); x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    a = math.radians(r[1]); x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    a = math.radians(r[0]); y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    return x, y, z


def held_display(elements, bucket, flip):
    """Góc cầm: model dựng đứng nên Z = Z handheld vanilla - 45; điểm cầm trùng điểm cầm vanilla."""
    lo = [min(e["from"][i] for e in elements) for i in range(3)]
    hi = [max(e["to"][i] for e in elements) for i in range(3)]
    xc, zc = (lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2
    vanilla = {  # tay, (xoay, scale, dịch) của item/handheld (xô: item/generated)
        "thirdperson_righthand": ([0, 0 if bucket else -90, 0 if bucket else 55], .55 if bucket else .85, [0, 3 if bucket else 4, 1 if bucket else .5]),
        "thirdperson_lefthand": ([0, 0 if bucket else 90, 0 if bucket else -55], .55 if bucket else .85, [0, 3 if bucket else 4, 1 if bucket else .5]),
        "firstperson_righthand": ([0, -90, 25], .68, [1.13, 3.2, 1.13]),
        "firstperson_lefthand": ([0, 90, -25], .68, [1.13, 3.2, 1.13]),
    }
    def at(p, r, k, t):
        q = _turn((p[0] - 8, p[1] - 8, p[2] - 8), r)
        return [t[i] + k * q[i] for i in range(3)]
    out = {}
    if bucket:  # miệng hướng lên: dùng pose khối của vanilla (xoay X 75° bù lớp xoay -90° của tay)
        for name, rt in (("thirdperson_righthand", [75, 45, 0]), ("thirdperson_lefthand", [75, 45, 0]),
                         ("firstperson_righthand", [0, 45, 0]), ("firstperson_lefthand", [0, 45, 0])):
            out[name] = {"rotation": rt, "translation": [0, 2.5, 0] if name[0] == "t" else [0, 1.5, 0],
                         "scale": [.45] * 3}
        vanilla = {}
    for name, (vr, vs, vt) in vanilla.items():
        if bucket:
            r, k = list(vr), vs * 0.9
            p, goal = (xc, (lo[1] + hi[1]) / 2, zc), at((8, 8, 8), vr, vs, vt)
        else:
            r = [0, vr[1], vr[2] - 45 * (1 if vr[2] > 0 else -1)]
            if flip:  # đầu rìu nằm ở +x: lật 180° quanh Y để hướng ra trước
                r[1] = -r[1]
            k = vs * .68
            p, goal = (xc, lo[1] + 8, zc), at((5, 5, 8.5), vr, vs, vt)
        t = [g - c for g, c in zip(goal, at(p, r, k, [0, 0, 0]))]
        out[name] = {"rotation": r, "translation": [round(v, 2) for v in t], "scale": [round(k, 3)] * 3}
    out["gui"] = {"rotation": [30, 35, 0] if bucket else [12, -19, -34], "translation": [0, 0, 0],
                  "scale": [0.94 if bucket else 0.8] * 3}
    out["fixed"] = {"rotation": [0, 0, 0] if bucket else [0, 0, -30], "translation": [0, 0, 0], "scale": [.63] * 3}
    out["ground"] = {"rotation": [0, 0, 0], "translation": [0, 3, 0], "scale": [.34] * 3}
    return out


def model(tool):
    elements = []
    bucket = tool in BUCKET_CONTENTS

    def box(start, end, material, *, tilt=None, fragment=None, sides=None, **faces):
        element = {"from": start, "to": end, "faces": {}}
        if tilt:
            origin, axis, angle = tilt
            element["rotation"] = {"origin": origin, "axis": axis, "angle": angle}
        if fragment is not None:
            element["shade"] = False
        for name in FACES if sides is None else sides:
            tile = faces.get(name, material)
            face = {"uv": uv(tile), "texture": "#crystal" if tile in CRYSTAL_TILES else "#skin"}
            if fragment is not None:
                face["tintindex"] = fragment
            element["faces"][name] = face
        elements.append(element)

    def plate(x0, y0, x1, y1, half, material, front=None, z=8):
        box([x0, y0, z - half], [x1, y1, z + half], material,
            north=front or material, south=front or material)

    def gem(x, y, z, size, axis="z", angle=45, fragment=None):
        half = size / 2
        box([x - half, y - half, z - half], [x + half, y + half, z + half],
            "crystal", tilt=([x, y, z], axis, angle), fragment=fragment,
            east="facet", west="facet", down="facet")

    if not bucket:
        plate(7.2, -3, 8.8, 14.4 if tool == "nukeshovel" else 15.2, .73, "steel")
        plate(6.98, -3, 9.02, 4.4, .95, "grip")
        for y, height in ((-3.5, .65), (-.4, .28), (2.5, .28), (4.1, .44), (11.9, .6)):
            plate(6.86, y, 9.14, y + height, 1.02, "gold")

    if tool == "pickaxe3x3":
        plate(5.85, 13.35, 10.15, 17.7, 1.26, "steel")
        # Vòm cong mịn: lát xoay theo độ dốc (làm tròn 22.5°) nên không còn bậc thang.
        reach = 11.4
        def top(x):
            return 18.2 - 6.6 * (x / reach) ** 1.9
        def snap(angle):
            return max(-45, min(45, round(angle / 22.5) * 22.5))
        for side in (-1, 1):
            x = 1.9
            while x < reach - 1e-6:
                step = 1.3 - .5 * (x - 1.9) / (reach - 1.9)
                x2 = reach if reach - (x + step) < .5 else x + step
                mid = (x + x2) / 2
                slope = (top(x2) - top(x)) / (x2 - x)
                angle = snap(math.degrees(math.atan(slope)))
                thick = 4.4 - 3.4 * (mid / reach) ** 1.2
                depth = 1.15 - .8 * mid / reach
                cx, cy = 8 + side * mid, top(mid) - thick / 2
                tilt = (side * angle) if side * angle else 0
                width = (x2 - x) / max(math.cos(math.radians(angle)), .7) + .12
                for lo_, hi_, mat in ((-thick / 2, thick / 2 - .34, "edge" if mid >= 9 else "steel"),
                                      (thick / 2 - .34, thick / 2, "gold")):
                    box([cx - width / 2, cy + lo_, 8 - depth], [cx + width / 2, cy + hi_, 8 + depth], mat,
                        tilt=([cx, cy, 8], "z", tilt) if tilt else None)
                x = x2
            gem(8 + side * 10.4, top(10.4) - .9, 8, .88, angle=side * 45)
        plate(6.82, 14.1, 9.18, 16.47, 1.42, "gold")
        for z in (6.54, 9.46):
            gem(8, 15.29, z, 1.13)

    elif tool in ("chopaxe", "sellaxe"):
        single = tool == "chopaxe"
        plate(5.9, 12.7, 10.1, 17.65, 1.42, "steel")
        if single:
            plate(4.65, 13.65, 5.9, 16.75, 1.09, "edge")
        for side in ((1,) if single else (-1, 1)):
            for inner, outer, low, high, depth, mat in (
                (2.1, 4.2, 12, 18.3, 1.15, "steel"),
                (4.2, 6.35, 10.15, 19.75, .91, "steel"),
                (6.35, 7.6, 9.45, 20.25, .67, "steel"),
                (7.6, 8.25, 9.65, 20.05, .46, "edge"),
                (8.25, 8.85, 10.6, 19.2, .31, "edge"),
                (8.85, 9.3, 12, 17.95, .19, "edge"),
                (9.3, 9.55, 13.7, 16.3, .12, "edge"),
            ):
                stretch = 1.18 if single else .83
                a, b = sorted((8 + side * inner * stretch, 8 + side * outer * stretch))
                if inner == 2.1:
                    a, b = (10.1, b) if side > 0 else (a, 5.9)
                plate(a, low, b, high, depth, mat)
                if mat == "steel":
                    plate(a, high - .4, b, high + .025, depth + .035, "gold")
            for offset, y in ((2.8, 18.0), (4.45, 18.7), (5.65, 19.5)):
                gem(8 + side * offset * stretch, y, 8, 1.14, angle=-side * 45)
        if single:
            plate(7, 14, 9, 16.2, 1.51, "gold")
        else:
            plate(6.29, 13.5, 9.71, 16.92, 1.63, "gold", "coin")

    elif tool == "nukeshovel":
        plate(6.87, 12.75, 9.13, 14.65, 1.08, "steel")
        plate(6.73, 12.75, 9.27, 13.23, 1.2, "gold")
        plate(6.73, 14.1, 9.27, 14.65, 1.2, "gold")
        for z in (6.92, 9.08):
            gem(8, 13.67, z, .57)

        # Lưỡi xẻng thật: cổ hẹp, vai rộng, thuôn nhọn về mũi; lõm nhẹ (5 cột, cột giữa lùi sâu nhất).
        def half(t):  # nửa bề rộng theo khoảng cách t từ cổ (đơn vị trước khi nở 1.2x)
            if t < .8:
                return .9 + 2.8 * t / .8
            return 3.7 * (1 if t < 2.4 else max(0, 1 - ((t - 2.4) / 4.8) ** 2.2) ** .55)  # vai phẳng rồi bo tròn ra mũi
        t = 0
        while t < 7.0:
            step = .85 if t < 5 else .7
            y0, y1 = 14 + t, 14 + min(7.0, t + step)
            width = max(half(t + step / 2), .35) * 2 / 5
            for column in range(-2, 3):
                u = column / 2.5
                front = 9.55 - .95 * (1 - u * u)
                x0 = 8 + column * width - width / 2
                box([x0, y0, front - .62], [x0 + width, y1, front], "steel",
                    south="scoop" if abs(column) < 2 else "edge")
            t += step
        plate(5.1, 14.5, 10.9, 15.2, 1.05, "edge")  # vai xẻng để đặt chân
        # Tay cầm chữ D ở đầu cán.
        for x0 in (5.4, 9.6):
            box([x0, -6.6, 7.0], [x0 + 1.0, -3.0, 9.0], "grip")
        box([5.4, -6.6, 7.0], [10.6, -5.6, 9.0], "grip")
        box([5.4, -3.6, 7.0], [10.6, -2.6, 9.0], "gold")
        box([7.55, 14.2, 7.35], [8.45, 21.0, 8.0], "steel")  # sống lưng phía sau

    else:
        # Thùng vuông thon: đáy, thân hai tầng, miệng rỗng bằng bốn thanh, quai hai trụ + thanh ngang.
        box([4.6, 0, 4.6], [11.4, 1.2, 11.4], "gold")
        box([3.6, 1.2, 3.6], [12.4, 5.4, 12.4], "steel")
        box([3.2, 5.4, 3.2], [12.8, 9.6, 12.8], "steel", up="dark")
        for low, high, material in ((5.1, 5.9, "gold"), (9.0, 9.9, "gold")):
            box([3.0, low, 3.0], [13.0, high, 13.0], material, up="dark")
        for a_, b_ in (((3.0, 3.0), (13.0, 4.1)), ((3.0, 11.9), (13.0, 13.0)),
                       ((3.0, 4.1), (4.1, 11.9)), ((11.9, 4.1), (13.0, 11.9))):
            box([a_[0], 9.9, a_[1]], [b_[0], 12.2, b_[1]], "steel")
            box([a_[0] - .1, 11.5, a_[1] - .1], [b_[0] + .1, 12.2, b_[1] + .1], "gold")
        fluid = BUCKET_CONTENTS[tool]
        if fluid:
            box([4.1, 10.3, 4.1], [11.9, 10.55, 11.9], fluid, sides=("up",))
        else:
            for x, y, z, size in ((6.6, 10.4, 7.4, .9), (9.2, 10.5, 9.0, 1.1), (8.6, 10.35, 6.3, .7)):
                gem(x, y, z, size, axis="y", angle=22.5)
        gem(8, 6.2, 3.1, 2.0)  # tinh thể làm nhãn mặt trước
        for side in (-1, 1):
            x = 8 + side * 5.0
            box([x - .5, 10.4, 7.3], [x + .5, 12.6, 8.7], "gold")
            box([x - .3, 12.6, 7.6], [x + .3, 15.0, 8.4], "edge")
        box([3.0, 15.0, 7.6], [13.0, 15.7, 8.4], "edge")

    # Bản to hơn theo x/y (1.2) nhưng mỏng hơn theo z (0.8); xô nở đều 1.15.
    for e in elements:
        pts = [e["from"], e["to"]] + ([e["rotation"]["origin"]] if "rotation" in e else [])
        for p in pts:
            if bucket:
                p[0], p[1], p[2] = (round(8 + (p[0] - 8) * 1.15, 3), round(p[1] * 1.15, 3), round(8 + (p[2] - 8) * 1.15, 3))
            else:
                p[0], p[1], p[2] = (round(8 + (p[0] - 8) * 1.2, 3), round(8 + (p[1] - 8) * 1.2, 3), round(8 + (p[2] - 8) * 0.8, 3))

    # Các khối rời nằm cuối danh sách và là các mặt duy nhất có tintindex.
    centre = {"pickaxe3x3": (8, 17.5), "chopaxe": (11.5, 19), "sellaxe": (8, 19.5),
              "nukeshovel": (8, 22.5), "stackbucket": (8, 14.5)}["stackbucket" if bucket else tool]
    rng = random.Random(tool)
    for index in range(FRAGMENTS):
        angle = math.tau * index / FRAGMENTS + rng.uniform(-.25, .25)
        radius = rng.uniform(5.5, 9) if tool == "pickaxe3x3" else rng.uniform(4.5, 7.5)
        x = centre[0] + radius * math.cos(angle) * (1.3 if tool == "pickaxe3x3" else 1)
        y = centre[1] + radius * math.sin(angle) * .75
        z = 8 + (1 if index % 2 else -1) * rng.uniform(1.2, 2.8)
        gem(round(x, 2), round(y, 2), round(z, 2), round(rng.uniform(.34, .5), 2),
            angle=rng.choice((45, -45, 22.5)), fragment=index)

    return {
        "texture_size": [64, 64],
        "textures": {"skin": f"minecraft:item/{tool}", "crystal": f"minecraft:item/{tool}_crystal",
                     "particle": "#skin"},
        "display": held_display(elements, bucket, tool == "chopaxe"),
        "elements": elements,
    }


# Thứ tự đỉnh theo Java: trái trên, trái dưới, phải dưới, phải trên.
FACES = {
    "down": ((0, 0, 1), (0, 0, 0), (1, 0, 0), (1, 0, 1)),
    "up": ((0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0)),
    "north": ((1, 1, 0), (1, 0, 0), (0, 0, 0), (0, 1, 0)),
    "south": ((0, 1, 1), (0, 0, 1), (1, 0, 1), (1, 1, 1)),
    "west": ((0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)),
    "east": ((1, 1, 1), (1, 0, 1), (1, 0, 0), (1, 1, 0)),
}
SHADE = {"up": 1.12, "down": 0.48, "north": 0.85, "south": 0.98,
         "east": 0.66, "west": 0.76}


def rotation(angles):
    (sx, cx), (sy, cy), (sz, cz) = [
        (math.sin(math.radians(angle)), math.cos(math.radians(angle))) for angle in angles
    ]

    def rotate(point):
        x, y, z = point
        x, y = x * cz - y * sz, x * sz + y * cz
        x, z = x * cy + z * sy, -x * sy + z * cy
        y, z = y * cx - z * sx, y * sx + z * cx
        return x, y, z

    return rotate


def element_point(element, point):
    transform = element.get("rotation")
    if transform is None:
        return point
    origin = transform["origin"]
    angles = [0, 0, 0]
    angles["xyz".index(transform["axis"])] = transform["angle"]
    offset = rotation(angles)([value - center for value, center in zip(point, origin)])
    return tuple(value + center for value, center in zip(offset, origin))


def radial_position(element):
    x, _, z = element["rotation"]["origin"]
    return round((x - 8) * 8), round((z - 8) * 8)


def fragment_offset(element, phase):
    x, z = (coordinate / 8 for coordinate in radial_position(element))
    turn = 0.19 * math.sin(phase)
    drift = 1 + 0.065 * (1 - math.cos(phase))
    return (drift * (x * math.cos(turn) - z * math.sin(turn)) - x,
            0.62 * (x * math.sin(phase) + z * math.cos(phase)) / math.hypot(x, z),
            drift * (x * math.sin(turn) + z * math.cos(turn)) - z)


def render(data, textures, size, angles, padding, shaded=True, phase=None, extent=None,
           include_fragments=True, yaw=0):
    pose = rotation(angles)
    turn = rotation((0, yaw, 0))

    def rotate(point):
        return turn(pose(point))
    polygons = []
    for element in data["elements"]:
        bounds = element["from"], element["to"]
        marker = next(iter(element["faces"].values())).get("tintindex")
        if marker is not None and not include_fragments:
            continue
        offset = fragment_offset(element, phase) if marker is not None and phase is not None else (0, 0, 0)
        for name, face in element["faces"].items():
            points = []
            for corner in FACES[name]:
                point = tuple(bounds[bit][axis] for axis, bit in enumerate(corner))
                x, y, z = rotate([value - 8 + delta for value, delta
                                  in zip(element_point(element, point), offset)])
                points.append((x, -y, z))
            polygons.append((points, face, SHADE[name] if shaded else 1.0))
    left, top, right, bottom = [
        fn(point[axis] for points, _, _ in polygons for point in points)
        for fn, axis in ((min, 0), (min, 1), (max, 0), (max, 1))
    ]
    width, height = size
    scale = min((width - 2 * padding) / (right - left),
                (height - 2 * padding) / (bottom - top))
    if extent is not None:
        left, top, right, bottom = extent
        scale = min((width - 2 * padding) / (right - left),
                    (height - 2 * padding) / (bottom - top))
    canvas = Image.new("RGBA", size)
    pixels = canvas.load()
    texels_by_name = {name: image.load() for name, image in textures.items()}
    depth = [-math.inf] * (width * height)
    translucent = {}
    for points, face, shade in polygons:
        texels = texels_by_name[face["texture"]]
        points = [((x - (left + right) / 2) * scale + width / 2,
                   (y - (top + bottom) / 2) * scale + height / 2, z) for x, y, z in points]
        x0, y0, z0 = points[0]
        ax, ay, az = (end - start for start, end in zip(points[0], points[3]))
        bx, by, bz = (end - start for start, end in zip(points[0], points[1]))
        determinant = ax * by - ay * bx
        if determinant <= 1e-8:
            continue
        u0, v0, u1, v1 = (coordinate * 4 * S for coordinate in face["uv"])
        palette = [[(*color(texels[u, v][:3], shade), texels[u, v][3])
                    for u in range(int(u0), int(u1))] for v in range(int(v0), int(v1))]
        for y in range(max(0, math.floor(min(p[1] for p in points))),
                       min(height, math.ceil(max(p[1] for p in points)))):
            dy = y + 0.5 - y0
            for x in range(max(0, math.floor(min(p[0] for p in points))),
                           min(width, math.ceil(max(p[0] for p in points)))):
                dx = x + 0.5 - x0
                s = (dx * by - dy * bx) / determinant
                t = (ax * dy - ay * dx) / determinant
                if 0 <= s < 1 and 0 <= t < 1:
                    z = z0 + s * az + t * bz
                    index = y * width + x
                    if z > depth[index]:
                        sample = palette[int(t * (v1 - v0))][int(s * (u1 - u0))]
                        if sample[3] == 255:
                            pixels[x, y] = sample
                            depth[index] = z
                        elif sample[3]:
                            translucent.setdefault(index, []).append((z, sample))

    # Ghép các điểm ảnh bán trong suốt theo chiều sâu, sau khi đã vẽ mặt đục.
    for index, samples in translucent.items():
        xy = index % width, index // width
        r, g, b, alpha = pixels[xy]
        opacity = alpha / 255
        rgb = [channel * opacity for channel in (r, g, b)]
        for z, sample in sorted(samples, key=lambda entry: entry[0]):
            if z > depth[index]:
                weight = sample[3] / 255
                rgb = [src * weight + dst * (1 - weight) for src, dst in zip(sample[:3], rgb)]
                opacity = weight + opacity * (1 - weight)
        if opacity:
            pixels[xy] = (*(round(channel / opacity) for channel in rgb), round(opacity * 255))
    return canvas


def font(size):
    for path in ("/usr/share/fonts/noto/NotoSans-Regular.ttf",
                 "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(path).is_file():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def preview(tool, data, texture, name, accent):
    canvas = Image.new("RGB", (512, 512), "#202227")
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((19, 22, 26, 43), fill=accent)
    draw.text((37, 20), name, font=font(24), fill="#f3f0eb")
    draw.text((492, 33), "OneMC.VN", anchor="rm", font=font(13), fill="#b9bdc8")
    front = (25, 30, 0) if tool in BUCKET_CONTENTS else (23, 30, 0)
    side = (20, 80, 0) if tool in BUCKET_CONTENTS else (9, 77, 0)
    if tool == "nukeshovel":
        front = (13, 27, 0)
        side = (7, 85, 0)
    third = data["display"]["gui"]["rotation"]
    for i, (label, angles) in enumerate((
        ("Góc ¾", front), ("Mặt bên", side), ("Túi đồ", third),
    )):
        x = 12 + 164 * i
        draw.rounded_rectangle((x, 77, x + 159, 417), radius=8, fill="#292c33",
                               outline="#424650")
        art = render(data, texture, (158, 318), angles, 8)
        canvas.paste(art, (x + 1, 86), art)
        draw.text((x + 80, 441), label, anchor="mm", font=font(14), fill="#dcdee5")
    draw.line((20, 467, 492, 467), fill="#424650")
    draw.text((20, 479), tool, font=font(12), fill="#acb0bc")
    draw.text((492, 488), "MÔ HÌNH JAVA", anchor="rm", font=font(11), fill=accent)
    return canvas


def flat_icon(data, texture, bucket, size):
    angles = (30, 35, 0) if bucket else (12, -19, -34)
    # Dùng một hướng cố định và bỏ chiếu sáng để giữ hình 2D ở kích thước ô đồ.
    return render(data, texture, (128, 128), angles, 5, include_fragments=False).resize(
        (size, size), Image.Resampling.BOX)


def validate(data, texture):
    assert data["texture_size"] == [64, 64] and texture.size == (64 * S, 64 * S)
    assert 0 < len(data["elements"]) <= 90
    fragments = []
    for index, element in enumerate(data["elements"]):
        assert all(-16 <= a < b <= 32 for a, b in zip(element["from"], element["to"]))
        assert set(element["faces"]) in (set(FACES), {"up"})
        if transform := element.get("rotation"):
            assert transform["axis"] in ("x", "y", "z")
            assert transform["angle"] in (-45, -22.5, 0, 22.5, 45)
            assert all(-16 <= coordinate <= 32 for coordinate in transform["origin"])
            bounds = element["from"], element["to"]
            for corner in {corner for corners in FACES.values() for corner in corners}:
                point = tuple(bounds[bit][axis] for axis, bit in enumerate(corner))
                assert all(-16 <= value <= 32 for value in element_point(element, point))
        markers = {face.get("tintindex") for face in element["faces"].values()}
        assert len(markers) == 1
        marker = markers.pop()
        if marker is not None:
            assert marker == len(fragments) and element["shade"] is False
            assert transform and all(face["texture"] == "#crystal" for face in element["faces"].values())
            lengths = [b - a for a, b in zip(element["from"], element["to"])]
            assert all(math.isclose(length, lengths[0]) for length in lengths)
            fragments.append(index)
        for face in element["faces"].values():
            u0, v0, u1, v1 = face["uv"]
            assert 0 <= u0 < u1 <= 16 and 0 <= v0 < v1 <= 16
            assert all((coordinate * 4).is_integer() for coordinate in map(float, face["uv"]))
            tiles = {"#skin": BODY_TILES, "#crystal": CRYSTAL_TILES}[face["texture"]]
            assert face["uv"] in [uv(tile) for tile in tiles]
    count = len(data["elements"])
    assert len(fragments) == FRAGMENTS
    assert fragments == list(range(count - len(fragments), count))


def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return json.loads(path.read_text(encoding="utf-8"))


def item_definition(tool, markers):
    return {"model": {"type": "minecraft:model", "model": f"minecraft:item/{tool}",
                      "tints": [{"type": "minecraft:constant", "value": value}
                                for value in markers]}}


def animated_preview(tool, data, body, crystals, path):
    frames = []
    extent = (-15, -16, 15, 13) if tool not in BUCKET_CONTENTS else (-11, -12, 11, 11)
    pitch = 53 if tool in BUCKET_CONTENTS else 23
    for frame in range(24):
        texture_frame = frame % len(crystals)
        phase = math.tau * texture_frame / len(crystals)
        textures = {"#skin": body, "#crystal": crystals[texture_frame]}
        angles = (pitch, 34 + 360 * frame / 24, 0)
        art = render(data, textures, (256, 256), angles, 4, phase=phase, extent=extent)
        backdrop = Image.new("RGBA", art.size, "#292c33")
        frames.append(Image.alpha_composite(backdrop, art).convert("RGB"))
    frames[0].save(path, save_all=True, append_images=frames[1:], loop=0,
                   duration=50 * FRAME_TICKS, disposal=2)
    with Image.open(path) as gif:
        assert gif.n_frames == 24 and gif.info["loop"] == 0


def held_sheet(textures_by_tool, models):
    """Ước lượng góc cầm: xoay theo display rồi nhìn từ trước và từ bên (không phải ảnh client thật)."""
    cols = (("3P tay phải · trước", "thirdperson_righthand", 0), ("3P tay phải · bên", "thirdperson_righthand", 90),
            ("1P tay phải · trước", "firstperson_righthand", 0), ("1P tay phải · bên", "firstperson_righthand", 90),
            ("1P tay trái · bên", "firstperson_lefthand", 90))
    cell = 170
    sheet = Image.new("RGB", (cell * len(cols) + 150, 60 + cell * len(models)), "#17191d")
    draw = ImageDraw.Draw(sheet)
    for c, (label, _, _) in enumerate(cols):
        draw.text((150 + c * cell + cell // 2, 30), label, anchor="mm", font=font(13), fill="#dcdee5")
    for r, (tool, data) in enumerate(models.items()):
        y = 60 + r * cell
        draw.text((8, y + cell // 2), tool, anchor="lm", font=font(13), fill="#acb0bc")
        for c, (_, key, yaw) in enumerate(cols):
            d = data["display"][key]
            half = 9 / d["scale"][0]
            art = render(data, textures_by_tool[tool], (cell - 6, cell - 6), d["rotation"], 2,
                         extent=(-half, -half, half, half), yaw=yaw)
            sheet.paste(Image.new("RGB", art.size, "#292c33"), (150 + c * cell + 3, y + 3))
            sheet.paste(art, (150 + c * cell + 3, y + 3), art)
    sheet.save(ROOT / "preview" / "held.png")


def main():
    previews = ROOT / "preview"
    previews.mkdir(exist_ok=True)
    columns = 4
    rows = math.ceil(len(TOOLS) / columns)
    accent = mix(PALETTE["shard"], PALETTE["tip"], 0.43)
    contact = Image.new("RGB", (528 * columns + 32, 92 + 574 * rows), "#17191d")
    draw = ImageDraw.Draw(contact)
    draw.text((24, 16), "OneMC.VN", font=font(31), fill="#f5f2ed")
    draw.text((24, 59), "Dụng cụ tinh thể", font=font(16), fill="#b9bdc8")
    body = atlas()
    held_models, held_textures = {}, {}
    for i, (tool, name) in enumerate(TOOLS.items()):
        crystals = [crystal_atlas(frame, BUCKET_CONTENTS.get(tool)) for frame in range(FRAMES)]
        assert all(frame.size == (64 * S, 64 * S) for frame in crystals)
        assert len({frame.tobytes() for frame in crystals}) == FRAMES
        strip = Image.new("RGBA", (64 * S, 64 * S * len(crystals)))
        for index, frame in enumerate(crystals):
            strip.paste(frame, (0, 64 * S * index))
        textures = {"#skin": body, "#crystal": crystals[0]}
        output = ROOT / "out" / tool
        images = output / "textures" / "item"
        images.mkdir(parents=True, exist_ok=True)
        data = save_json(output / "models" / "item" / f"{tool}.json", model(tool))
        validate(data, body)
        definition = item_definition(tool, [0xFFFFFF] * FRAGMENTS)
        assert save_json(output / "items" / f"{tool}.json", definition) == definition
        body.save(images / f"{tool}.png")
        strip.save(images / f"{tool}_crystal.png")
        save_json(images / f"{tool}_crystal.png.mcmeta",
                  {"animation": {"width": 64 * S, "height": 64 * S, "frametime": FRAME_TICKS,
                                 "frames": list(range(FRAMES))}})
        art = preview(tool, data, textures, name, accent)
        art.save(previews / f"{tool}.png")
        animated_preview(tool, data, body, crystals, previews / f"{tool}.gif")
        x, y = 24 + 528 * (i % columns), 92 + 574 * (i // columns)
        contact.paste(art, (x, y))
        for index, size in enumerate((32, 16)):
            icon = flat_icon(data, textures, tool in BUCKET_CONTENTS, size)
            suffix = "_icon" if size == 32 else "_icon_16"
            icon.save(images / f"{tool}{suffix}.png")
            slot_x, slot_y = x + index * 164, y + 521
            draw.rounded_rectangle((slot_x, slot_y, slot_x + 150, slot_y + 41),
                                   radius=5, fill="#2b2e36", outline="#484d59")
            contact.paste(icon, (slot_x + 23 - size // 2, slot_y + 21 - size // 2), icon)
            draw.text((slot_x + 47, slot_y + 21), f"{size} × {size} px",
                      anchor="lm", font=font(12), fill="#e4e5e9")
        held_models[tool], held_textures[tool] = data, textures
        print(f"{tool}: {len(data['elements'])} elements, 24 GIF frames")
    contact.save(previews / "contact_sheet.png")
    held_sheet(held_textures, held_models)


if __name__ == "__main__":
    main()

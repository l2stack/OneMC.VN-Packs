#!/usr/bin/env python3
from pathlib import Path
import json
import math
import random

from PIL import Image, ImageDraw, ImageFont

PALETTE = {
    "steel": (62, 72, 88),
    "edge": (151, 167, 185),
    "gold": (213, 161, 69),
    "grip": (39, 42, 55),
    "dark": (28, 34, 46),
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
FRAME_TICKS = 3


def color(rgb, factor):
    return tuple(max(0, min(255, round(value * factor))) for value in rgb)


def mix(start, end, amount):
    return tuple(round(a + (b - a) * amount) for a, b in zip(start, end))


def atlas():
    sheet = Image.new("RGBA", (64, 64))
    for index, name in enumerate(BODY_TILES):
        if name == "scoop":
            base = mix(PALETTE["steel"], PALETTE["edge"], 0.31)
        else:
            base = PALETTE["gold" if name == "coin" else name]
        rng = random.Random(index)
        tile = Image.new("RGBA", (16, 16))
        draw = ImageDraw.Draw(tile)
        for y in range(16):
            for x in range(16):
                brightness = 1.14 - y * 0.017 + rng.randrange(-3, 4) * 0.022
                if name == "grip" and (y + x // 4) % 5 == 0:
                    brightness *= 1.45
                tile.putpixel((x, y), (*color(base, brightness), 255))
        if name == "coin":
            draw.ellipse((1, 1, 14, 14), fill=color(base, 1.30))
            draw.ellipse((3, 3, 12, 12), fill=color(base, 0.75))
            draw.line((8, 4, 8, 11), fill=color(base, 1.44))
            draw.line([(10, 5), (6, 5), (6, 8), (10, 8), (10, 10), (6, 10)],
                      fill=color(base, 1.44))
        else:
            draw.line((0, 0, 15, 0), fill=color(base, 1.35))
            draw.line((0, 15, 15, 15), fill=color(base, 0.68))
        sheet.paste(tile, (index % 4 * 16, index // 4 * 16))
    return sheet


def crystal_atlas(frame, fluid):
    sheet = Image.new("RGBA", (64, 64))
    ramp = [PALETTE[name] for name in ("root", "deep", "shard", "tip")]
    pulse = (1 + math.sin(math.tau * frame / 8)) / 2
    for index, name in enumerate(CRYSTAL_TILES[:2]):
        for y in range(16):
            height = (15 - y) / 15
            for x in range(16):
                streak = ((x + y - 2 * frame) % 16) in (0, 1, 2)
                level = min(3, 3 * height + 0.24 * (pulse + streak) * height)
                stop = min(2, int(level))
                rgb = mix(ramp[stop], ramp[stop + 1], level - stop)
                rgb = color(rgb, 0.78 if name == "facet" else 1)
                sheet.putpixel((index * 16 + x, y), (*rgb, 255))
    if fluid:
        draw_fluid(sheet, fluid, frame)
    return sheet


def draw_fluid(sheet, fluid, frame):
    offset = CRYSTAL_TILES.index(fluid) * 16
    for y in range(16):
        for x in range(16):
            if abs(x - 7.5) + abs(y - 7.5) > 11:
                continue
            if fluid == "water":
                ripple = (1 + math.sin(math.tau * (x + 2 * y - 2 * frame) / 16)) / 2
                rgb = mix(PALETTE["water"], PALETTE["water_glint"], 0.12 + 0.27 * ripple ** 3)
                alpha = 225
            else:
                rgb = mix(PALETTE["lava"], PALETTE["lava_glow"], ((3 * x + 5 * y) % 11) / 13)
                alpha = 255
            sheet.putpixel((offset + x, y), (*rgb, alpha))
    if fluid == "lava":
        draw = ImageDraw.Draw(sheet)
        for crack in (
            ((3, 5), (6, 6), (7, 9), (11, 9), (13, 11)),
            ((7, 9), (5, 11), (6, 14)),
            ((11, 9), (11, 6), (13, 4)),
        ):
            draw.line([(offset + x, y) for x, y in crack], fill=PALETTE["lava_crack"])


def uv(name):
    tiles = CRYSTAL_TILES if name in CRYSTAL_TILES else BODY_TILES
    index = tiles.index(name)
    u, v = index % 4 * 4, index // 4 * 4
    return [u, v, u + 4, v + 4]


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
        for side in (-1, 1):
            for inner, outer, low, high, depth in (
                (1.9, 4.9, 14.15, 17.65, 1.12), (4.9, 7.35, 13.25, 17.1, .96),
                (7.35, 9.2, 11.95, 15.95, .76), (9.2, 10.5, 10.75, 14.25, .55),
                (10.5, 11.15, 10.3, 12.25, .39),
            ):
                a, b = sorted((8 + side * inner, 8 + side * outer))
                plate(a, low, b, high, depth, "edge" if inner >= 9.2 else "steel")
                if inner < 9.2:
                    plate(a, high - .31, b, high + .02, depth + .025, "gold")
            gem(8 + side * 10.55, 11.35, 8, .88, angle=side * 45)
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

        # Lòng xẻng lõm ở giữa, mép hai bên nhô dần về phía mũi.
        for low, high, half_width, back, floor, rim in (
            (14, 14.8, 1.45, 7.15, 8.70, 9.15),
            (14.8, 15.65, 2.52, 7.05, 8.58, 9.30),
            (15.65, 16.65, 2.80, 6.98, 8.50, 9.32),
            (16.65, 18.45, 3.00, 6.98, 8.50, 9.38),
            (18.45, 19.65, 2.65, 7.12, 8.62, 9.48),
            (19.65, 20.65, 1.92, 7.35, 8.83, 9.62),
            (20.65, 21.45, 1.16, 7.66, 9.10, 9.72),
            (21.45, 22, .45, 8.04, 9.72, 9.72),
        ):
            left, right = 8 - half_width, 8 + half_width
            box([left, low, back], [right, high, floor], "steel",
                south="scoop" if floor < rim else "edge")
            if floor < rim:
                box([left, low, floor], [left + .52, high, rim], "edge")
                box([right - .52, low, floor], [right, high, rim], "edge")

        box([7.48, 14.55, 8.50], [8.52, 16.55, 9.28], "steel", south="edge")
        box([7.62, 16.55, 8.50], [8.38, 18.35, 9.12], "steel", south="edge")
        box([7.78, 18.35, 8.50], [8.22, 19.40, 9.00], "steel", south="edge")
        for x, y, z in ((5.57, 16.1, 9.32), (5.68, 19.05, 9.48),
                        (10.71, 17.55, 9.38), (9.65, 20.15, 9.62)):
            gem(x, y, z, .52)

    else:
        # Mỗi vòng gồm bốn mặt thẳng và bốn góc vát.
        def ring(low, high, radius, thickness, material):
            flat = radius * (math.sqrt(2) - 1)
            for side in (-1, 1):
                face = 8 + side * (radius - thickness / 2)
                a, b = face - thickness / 2, face + thickness / 2
                box([8-flat, low, a], [8+flat, high, b], material)
                box([a, low, 8-flat], [b, high, 8+flat], material)
                for other in (-1, 1):
                    center = (radius + flat) / 2 - thickness / (2 * math.sqrt(2))
                    x, z = 8 + side * center, 8 + other * center
                    box([x-flat, low, z-thickness/2], [x+flat, high, z+thickness/2],
                        material, tilt=([x, low, z], "y", side * other * 45))

        box([4.56, 0, 4.56], [11.44, 1.04, 11.44], "dark",
            tilt=([8, 0, 8], "y", 45))
        box([3.3, 0, 5.8], [12.7, 1.05, 10.2], "dark")
        box([5.8, 0, 3.3], [10.2, 1.05, 12.7], "dark")
        for low, high, radius, thickness, material in (
            (0, .85, 5, .94, "gold"), (.85, 3.2, 5.15, .79, "steel"),
            (3.2, 6.3, 5.62, .81, "steel"), (6.3, 10.3, 6.17, .93, "steel"),
            (10.3, 11.05, 6.42, 1.04, "gold"),
        ):
            ring(low, high, radius, thickness, material)
        fluid = BUCKET_CONTENTS[tool]
        if fluid:
            box([2.52, 9.55, 2.52], [13.48, 9.8, 13.48], fluid, sides=("up",))
        else:
            for x, y, z, size in ((6.8, 1.48, 7.55, .86), (8.45, 1.58, 8.9, 1.06),
                                  (9.25, 1.39, 6.9, .68)):
                gem(x, y, z, size, axis="y", angle=22.5)
        for x, y, z in ((8.15, 11.03, 2.35), (2.32, 10.95, 8.95), (8.1, 17.92, 8)):
            gem(x, y, z, .85)
        for side in (-1, 1):
            x = 8 + side * 6.18
            box([x-.43, 8.9, 7.2], [x+.43, 10.4, 8.8], "gold")
            box([x-.25, 9.55, 7.75], [x+.25, 13.12, 8.25], "edge")
            x = 8 + side * 4.55
            box([x-.25, 12.2, 7.75], [x+.25, 17.1, 8.25], "edge",
                tilt=([x, 14.65, 8], "z", side * 45))
            x = 8 + side * 2.14
            box([x-.25, 15.46, 7.75], [x+.25, 18.05, 8.25], "edge",
                tilt=([x, 16.75, 8], "z", side * 45))
        box([6.65, 17.43, 7.75], [9.35, 17.93, 8.25], "edge")

    # Các khối rời nằm cuối danh sách và là các mặt duy nhất có tintindex.
    fragments = {
        "pickaxe3x3": ((-2.8, 13.3, 9, .68, 45), (18.8, 13.3, 7, .68, -45), (8, 19.25, 8.8, .8, 22.5)),
        "chopaxe": ((5.4, 18.25, 8.9, .72, 45), (11.4, 20.25, 7, .78, -45), (14.9, 22.2, 8.4, .65, 22.5)),
        "sellaxe": ((2.4, 21.6, 8.6, .72, 45), (13.6, 21.6, 7.4, .72, -45), (8, 19.35, 8.8, .8, 22.5)),
        "nukeshovel": ((3.82, 18.4, 8.7, .58, 45), (12.18, 19.3, 7.6, .58, -45), (8.5, 23.42, 8.6, .62, 22.5)),
        "stackbucket": ((4.35, 12.6, 10.4, .73, 45), (8.55, 13.15, 6.1, .7, -45), (11.9, 12.22, 9.1, .69, 22.5)),
    }["stackbucket" if bucket else tool]
    for index, (x, y, z, size, angle) in enumerate(fragments):
        gem(x, y, z, size, angle=angle, fragment=index)

    def transform(rotation, translation, scale):
        return {"rotation": rotation, "translation": translation, "scale": [scale] * 3}

    return {
        "texture_size": [64, 64],
        "textures": {"skin": f"minecraft:item/{tool}", "crystal": f"minecraft:item/{tool}_crystal",
                     "particle": "#skin"},
        # display bị ghi đè bởi bước hiệu chỉnh góc cầm v1.5.1 (xem docs/Tools.md); đừng tin các số này
        "display": {
            "gui": transform([58, 35, 0] if bucket else [12, -19, -34],
                             [0, 0, 0], 0.78 if bucket else 0.59),
            "fixed": transform([0, 0, 0] if bucket else [0, 0, -30], [0, 0, 0], 0.63),
            "thirdperson_righthand": transform([0, -90, 0] if bucket else [0, -90, 52],
                                               [0, 2, 0], 0.55),
            "firstperson_righthand": transform([0, -28, 12], [1, 2, 0], 0.58),
            "ground": transform([0, 0, 0], [0, 3, 0], 0.34),
        },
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
           include_fragments=True):
    rotate = rotation(angles)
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
        u0, v0, u1, v1 = (coordinate * 4 for coordinate in face["uv"])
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
    front = (64, -36, 0) if tool in BUCKET_CONTENTS else (23, 30, 0)
    side = (32, 77, 0) if tool in BUCKET_CONTENTS else (9, 77, 0)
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
    angles = (56, 22, 0) if bucket else (12, -18, -34)
    # Dùng một hướng cố định và bỏ chiếu sáng để giữ hình 2D ở kích thước ô đồ.
    return render(data, texture, (128, 128), angles, 5, include_fragments=False).resize(
        (size, size), Image.Resampling.BOX)


def validate(data, texture):
    assert data["texture_size"] == list(texture.size) == [64, 64]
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
    assert len(fragments) == 3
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
    for i, (tool, name) in enumerate(TOOLS.items()):
        crystals = [crystal_atlas(frame, BUCKET_CONTENTS.get(tool)) for frame in range(8)]
        assert all(frame.size == (64, 64) for frame in crystals)
        assert len({frame.tobytes() for frame in crystals}) == 8
        strip = Image.new("RGBA", (64, 64 * len(crystals)))
        for index, frame in enumerate(crystals):
            strip.paste(frame, (0, 64 * index))
        textures = {"#skin": body, "#crystal": crystals[0]}
        output = ROOT / "out" / tool
        images = output / "textures" / "item"
        images.mkdir(parents=True, exist_ok=True)
        data = save_json(output / "models" / "item" / f"{tool}.json", model(tool))
        validate(data, body)
        definition = item_definition(tool, [0xFFFFFF] * 3)
        assert save_json(output / "items" / f"{tool}.json", definition) == definition
        body.save(images / f"{tool}.png")
        strip.save(images / f"{tool}_crystal.png")
        save_json(images / f"{tool}_crystal.png.mcmeta",
                  {"animation": {"width": 64, "height": 64, "frametime": FRAME_TICKS,
                                 "frames": list(range(8))}})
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
        print(f"{tool}: {len(data['elements'])} elements, 24 GIF frames")
    contact.save(previews / "contact_sheet.png")


if __name__ == "__main__":
    main()

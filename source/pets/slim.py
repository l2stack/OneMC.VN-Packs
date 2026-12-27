"""Lam nhe pet khi dua vao pack (may yeu). Khong doi bang CMD nen module khong phai sua.

1. frames(): nhieu frame cung dung mot the dung -> ghi chung 1 model.
2. cull(): bo mat bi mot khoi duc khac che kin.
3. split(): tach texture tinh (1 anh) khoi phan dong (4 frame, khong noi suy).
"""
import math

from PIL import Image

from engine import place
from petkit import ANIMS

STEP = {"idle": 2, "fly": 1, "happy": 1, "greet": 2, "sleep": 4, "spawn": 2, "despawn": 2,
        "idle_to_sleep": 4, "sleep_to_idle": 4}
LENGTH = {name: (n, loop, seconds) for name, n, loop, seconds in ANIMS}
LENGTH["attack"] = (12, False, 0.8)  # chi pet co attack.apply


def source(name, i):
    """Frame i cua animation `name` hien the dung nao: (animation goc, chi so frame goc)."""
    n, loop, seconds = LENGTH[name]
    if name == "orbit_player":  # dung lai nhip bay
        m, _, period = LENGTH["fly"]
        return "fly", int(i * seconds / n / period * m) % m
    if name == "hover":  # dung lai nhip dung cho
        m = LENGTH["idle"][0]
        return source("idle", int(i * m / n))
    if "_to_" in name and name not in STEP:  # chuyen canh ngan: nua dau giu the cu, nua sau sang the moi
        a, b = name.split("_to_")
        return source({"orbit": "orbit_player"}.get(a if i < n / 2 else b, a if i < n / 2 else b), 0)
    step = STEP.get(name, 1)
    if not loop and i == n - 1:  # frame cuoi giu dung
        return name, i
    return name, i // step * step


def frames(p):
    """{ten model: danh sach khoi}; cac ten cung the dung tro toi cung mot danh sach."""
    wanted = [(p.slug, ("idle", 0))]
    for name, n, loop, seconds in ANIMS + getattr(p, "extra_anims", []):
        wanted += [(f"{p.slug}_{name}_{i + 1}", source(name, i)) for i in range(n)]
    cache, state = {}, {}
    for anim, i in sorted({key for _, key in wanted}):  # nuong theo thu tu thoi gian de goc on dinh
        n, loop, _ = LENGTH[anim]
        cache[anim, i] = place(p, anim, i / (n if loop else n - 1), state.setdefault(anim, {}))
    return {model: cache[key] for model, key in wanted}


def opaque(p, strip, side, count):
    """uuid cac khoi ma moi mat deu khong co diem trong suot."""
    alpha, out = strip.getchannel("A"), set()
    for e in p.elements:
        solid = len(e["faces"]) == 6
        for f in e["faces"].values():
            x0, x1 = sorted((f["uv"][0], f["uv"][2]))
            y0, y1 = sorted((f["uv"][1], f["uv"][3]))
            for k in range(count):
                if solid and alpha.crop((x0, y0 + side * k, x1, y1 + side * k)).getextrema()[0] < 255:
                    solid = False
        if solid:
            out.add(e["uuid"])
    return out


DIR = {"west": (0, -1), "east": (0, 1), "down": (1, -1), "up": (1, 1), "north": (2, -1), "south": (2, 1)}


def _shift(a, b):
    """Do doi de dua khoi a vao he toa do cua khoi b; None neu hai khoi xoay khac nhau."""
    ra, rb = a.get("rotation"), b.get("rotation")
    if not ra and not rb:
        return (0, 0, 0)
    if not ra or not rb or ra["axis"] != rb["axis"] or ra["angle"] != rb["angle"]:
        return None
    d = [ra["origin"][i] - rb["origin"][i] for i in range(3)]
    k = "xyz".index(ra["axis"])
    u, v = (k + 1) % 3, (k + 2) % 3
    c, s = math.cos(math.radians(-ra["angle"])), math.sin(math.radians(-ra["angle"]))
    turned = list(d)
    turned[u], turned[v] = c * d[u] - s * d[v], s * d[u] + c * d[v]
    return tuple(turned[i] - d[i] for i in range(3))


def cull(els, solid):
    """els: khoi cua model; solid[i]: khoi i duc. Tra ve els moi, bo mat bi che kin."""
    blockers = [(i, b) for i, b in enumerate(els) if solid[i]]
    out = []
    for i, a in enumerate(els):
        near = []
        for j, b in blockers:
            if j != i:
                shift = _shift(a, b)
                if shift is not None:
                    near.append((b, shift))
        faces = {}
        for name, face in a["faces"].items():
            axis, sign = DIR[name]
            plane = a["to" if sign > 0 else "from"][axis] + sign * 0.002
            for b, shift in near:
                if not b["from"][axis] <= plane + shift[axis] <= b["to"][axis]:
                    continue
                if all(b["from"][k] - 0.002 <= a["from"][k] + shift[k] and a["to"][k] + shift[k] <= b["to"][k] + 0.002
                       for k in range(3) if k != axis):
                    break
            else:
                faces[name] = face
        if faces:
            out.append({**a, "faces": faces})
    return out


def _pack(tiles):
    """tiles: {khoa: (rong, cao)} da gom vien 1px. Tra ve (canh, {khoa: (x, y)})."""
    order = sorted(tiles, key=lambda k: (-tiles[k][1], -tiles[k][0], k))
    for side in (16, 32, 64, 128, 256, 512, 1024):
        x = y = row = 0
        where = {}
        for key in order:
            w, h = tiles[key]
            if x + w > side:
                x, y, row = 0, y + row, 0
            if y + h > side or w > side:
                break
            where[key] = (x, y)
            x, row = x + w, max(row, h)
        else:
            return side, where
    raise ValueError("texture qua lon")


def split(p, strip, side, count):
    """Tra ve (anh tinh | None, dai anh dong | None, ham uv(px) -> (so texture, uv 0..16))."""
    picks = range(0, count, 2) if count > 1 else (0,)
    rects, tiles = {}, ({}, {})
    images = {}
    for e in p.elements:
        for f in e["faces"].values():
            x0, x1 = sorted((f["uv"][0], f["uv"][2]))
            y0, y1 = sorted((f["uv"][1], f["uv"][3]))
            if (x0, y0, x1, y1) in rects:
                continue
            shots = [strip.crop((x0 - 1, y0 - 1 + side * k, x1 + 1, y1 + 1 + side * k)) for k in picks]
            data = [s.tobytes() for s in shots]
            moving = int(any(d != data[0] for d in data[1:]))
            key = (shots[0].size, tuple(data[:len(data) if moving else 1]))  # o giong het nhau dung chung
            rects[x0, y0, x1, y1] = (moving, key)
            tiles[moving][key] = shots[0].size
            images[moving, key] = shots
    sides, places, out = [0, 0], [None, None], [None, None]
    for m in (0, 1):
        if not tiles[m]:
            continue
        sides[m], places[m] = _pack(tiles[m])
        n = len(picks) if m else 1
        out[m] = Image.new("RGBA", (sides[m], sides[m] * n))
        for key, (x, y) in places[m].items():
            for k in range(n):
                out[m].paste(images[m, key][k], (x, y + sides[m] * k))

    def uv(q):
        x0, x1 = sorted((q[0], q[2]))
        y0, y1 = sorted((q[1], q[3]))
        m, key = rects[x0, y0, x1, y1]
        ox, oy = places[m][key]
        moved = (q[0] - x0 + ox + 1, q[1] - y0 + oy + 1, q[2] - x0 + ox + 1, q[3] - y0 + oy + 1)
        return m, [round(v * 16 / sides[m], 5) for v in moved]

    return out[0], out[1], uv

"""Lay the dung va texture cua pet cho pack. Phan giam RAM (dung chung bo phan) o compose.py.

1. frames(): nhieu frame cung dung mot the dung.
2. split(): tach texture tinh (1 anh) khoi phan dong (4 frame, khong noi suy).
"""
from PIL import Image

from compose import ROOT_STEP, source
from engine import place
from petkit import ANIMS

LENGTH = {name: (n, loop, seconds) for name, n, loop, seconds in ANIMS}
LENGTH["attack"] = (12, False, 0.8)  # chi pet co attack.apply


def snap_root(p):
    """Lam tron do nhun cua than de bo phan dung yen trung nhau giua cac frame."""
    pose = p.pose

    def snapped(anim, bn, k):
        out = pose(anim, bn, k)
        if bn == "root" and "position" in out:
            out = dict(out)
            out["position"] = tuple(round(v / ROOT_STEP) * ROOT_STEP for v in out["position"])
        return out

    p.pose = snapped


def frames(p, *steps):
    """Voi moi bang buoc: {ten model: danh sach khoi}; cac ten cung the dung tro toi cung mot danh sach."""
    anims = ANIMS + getattr(p, "extra_anims", [])
    wanted = []
    for step in steps:
        names = [(p.slug, ("idle", 0))]
        for name, n, loop, seconds in anims:
            names += [(f"{p.slug}_{name}_{i + 1}", source(name, i, step, LENGTH)) for i in range(n)]
        wanted.append(names)
    cache, state = {}, {}
    for anim, i in sorted({key for names in wanted for _, key in names}):  # nuong theo thu tu thoi gian de goc on dinh
        n, loop, _ = LENGTH[anim]
        cache[anim, i] = place(p, anim, i / (n if loop else n - 1), state.setdefault(anim, {}))
    return [{model: cache[key] for model, key in names} for names in wanted]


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

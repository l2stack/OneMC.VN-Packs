#!/usr/bin/env python3
"""Render xem trước roulette_preview.bbmodel (chiếu song song, z-buffer). Chỉ cần Pillow (hơi chậm)."""
import base64
import io
import json
import math
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
model = json.loads((HERE / "roulette_preview.bbmodel").read_text(encoding="utf-8"))
tex = [Image.open(io.BytesIO(base64.b64decode(t["source"].split(",")[1]))).convert("RGBA") for t in model["textures"]]
pix = [(im.load(), im.width, im.height) for im in tex]
LIGHT = {"up": 1.0, "north": .8, "south": .8, "east": .6, "west": .6, "down": .5}


def quad(side, a, b):
    x0, y0, z0, x1, y1, z1 = *a, *b
    return {"up": ((x0, y1, z0), (x1, y1, z0), (x0, y1, z1)), "down": ((x0, y0, z1), (x1, y0, z1), (x0, y0, z0)),
            "north": ((x1, y1, z0), (x0, y1, z0), (x1, y0, z0)), "south": ((x0, y1, z1), (x1, y1, z1), (x0, y0, z1)),
            "west": ((x0, y1, z0), (x0, y1, z1), (x0, y0, z0)), "east": ((x1, y1, z1), (x1, y1, z0), (x1, y0, z1))}[side]


def render(path, yaw, pitch, center, span, size=(1600, 1000)):
    w, h = size
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    scale = w / span

    def project(p):
        x, y, z = (p[i] - center[i] for i in range(3))
        x, z = x * cy - z * sy, x * sy + z * cy
        return w / 2 + x * scale, h / 2 - (y * cp - z * sp) * scale, y * sp + z * cp

    image = Image.new("RGB", size, (30, 26, 34))
    out = image.load()
    depth = [-1e9] * (w * h)
    for e in model["elements"]:
        for side, face in e["faces"].items():
            if face["texture"] is None:
                continue
            angle = math.radians(e.get("rotation", [0])[0])
            c, sn, (ox, oy, oz) = math.cos(angle), math.sin(angle), e["origin"]
            turn = lambda p: (p[0], oy + (p[1] - oy) * c - (p[2] - oz) * sn, oz + (p[1] - oy) * sn + (p[2] - oz) * c)
            o, u, v = (project(turn(p)) for p in quad(side, e["from"], e["to"]))
            ux, uy, vx, vy = u[0] - o[0], u[1] - o[1], v[0] - o[0], v[1] - o[1]
            det = ux * vy - uy * vx
            if det <= 1e-6:                       # mặt quay đi
                continue
            data, tw, th = pix[face["texture"]]
            k = LIGHT[side]
            xs, ys = (o[0], u[0], v[0], u[0] + vx), (o[1], u[1], v[1], u[1] + vy)
            for y in range(max(0, int(min(ys))), min(h, int(max(ys)) + 1)):
                for x in range(max(0, int(min(xs))), min(w, int(max(xs)) + 1)):
                    px, py = x + .5 - o[0], y + .5 - o[1]
                    a = (px * vy - py * vx) / det
                    b = (py * ux - px * uy) / det
                    if not (0 <= a <= 1 and 0 <= b <= 1):
                        continue
                    d = o[2] + a * (u[2] - o[2]) + b * (v[2] - o[2])
                    if d <= depth[y * w + x]:
                        continue
                    r, g, bl, al = data[min(tw - 1, int(a * tw)), min(th - 1, int(b * th))]
                    if al > 100:
                        depth[y * w + x] = d
                        out[x, y] = (int(r * k), int(g * k), int(bl * k))
    image.save(HERE / path)


render("preview_full.png", math.radians(22), math.radians(20), (-24, 17, 8), 118)
render("preview_front.png", math.radians(0), math.radians(8), (-24, 16, 8), 122)

#!/usr/bin/env python3
"""Sinh part Roulette (bàn cò quay vật lý), layout.json cho module và bản xem trước Blockbench. Cần Pillow.
1 đơn vị model = 0,125 block khi hiển thị ItemDisplay scale 2 (transform NONE). Tâm (8,8,8) = vị trí entity."""
import base64
import io
import json
import math
import shutil
import uuid
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PART = ROOT / "parts" / "Roulette"
ASSETS = PART / "assets"
ORDER = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14,
         31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]
REDS = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}
RED, BLACK, GREEN, FELT = "#9c1f36", "#16121b", "#14864a", "#0c4a34"
GOLD, GOLD_LIGHT, GOLD_DARK = "#e8bd47", "#ffe9a0", "#8a6418"
color = lambda n: GREEN if n == 0 else RED if n in REDS else BLACK
font = lambda size: ImageFont.truetype("C:/Windows/Fonts/timesbd.ttf", size)
CHIPS = ["#b72a3c", "#2a6fc4", "#17804f", "#7b3fa8", "#c8961c"]
CHIP_VALUES = ["1K", "10K", "100K", "1M", "10M"]   # mặc định `chips` trong config module Roulette
# lưới cược, đơn vị model của table_bet
ZERO_X, COL_X, ROW_Z, CW, RH = -8, -5, -6, 2.35, 6
BET_X, BOWL_X = (-8.6, 26.8), (-13.4, 28.4)     # hai nửa bàn; tổng 77,2 đơn vị (ngắn hơn bản đầu 20%)
ANIMATIONS = {}


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb(c)) + (255,)


def grain(base, strength, lines=False):
    image = Image.new("RGBA", (16, 16))
    for x in range(16):
        for y in range(16):
            wave = math.sin(y * 1.3 + math.sin(x * .7) * 1.5) if lines else math.sin(x * 12.9 + y * 78.2)
            image.putpixel((x, y), shade(base, 1 + strength * wave))
    return image


def gold():
    image = Image.new("RGBA", (16, 16))
    for x in range(16):
        for y in range(16):
            k = (math.sin((x + y) * math.pi / 8) + 1) / 2
            a, b = rgb("#c9952a"), rgb("#ffe08a")
            image.putpixel((x, y), tuple(int(p + (q - p) * k) for p, q in zip(a, b)) + (255,))
    return image


def strip(name, frames, frametime):
    image = Image.new("RGBA", (16, 16 * len(frames)))
    for i, frame in enumerate(frames):
        image.paste(frame, (0, 16 * i))
    ANIMATIONS[name] = {"animation": {"frametime": frametime, "interpolate": True}}
    return image


# ---------- texture ----------
def cells():
    """Mọi ô bấm được: (id, loại, số được tính, hệ số trả, x0, z0, x1, z1) theo đơn vị model."""
    out = [("n0", "number", [0], 35, ZERO_X, ROW_Z, COL_X, ROW_Z + 3 * RH)]
    for n in range(1, 37):
        x, z = COL_X + (n - 1) // 3 * CW, ROW_Z + (2 - (n - 1) % 3) * RH
        out.append((f"n{n}", "number", [n], 35, x, z, COL_X + ((n - 1) // 3 + 1) * CW, z + RH))
    for row in range(3):
        nums = [n for n in range(1, 37) if (n - 1) % 3 == 2 - row]
        z = ROW_Z + row * RH
        out.append((f"column{3 - row}", "column", nums, 2, COL_X + 12 * CW, z, COL_X + 13 * CW, z + RH))
    z = ROW_Z + 3 * RH
    for i in range(3):
        x = COL_X + i * 4 * CW
        out.append((f"dozen{i + 1}", "dozen", list(range(i * 12 + 1, i * 12 + 13)), 2, x, z, x + 4 * CW, z + 5))
    groups = [("low", range(1, 19)), ("even", range(2, 37, 2)), ("red", sorted(REDS)),
              ("black", [n for n in range(1, 37) if n not in REDS]), ("odd", range(1, 37, 2)),
              ("high", range(19, 37))]
    for i, (name, nums) in enumerate(groups):
        x = COL_X + i * 2 * CW
        out.append((name, "outside", list(nums), 1, x, z + 5, x + 2 * CW, z + 10))
    return out


CONTROLS = [(f"chip{i + 1}", -8 + i * 3.9, 22.7, -4.6 + i * 3.9, 26.5) for i in range(5)] + [
    ("clear", 11.8, 22.8, 18.4, 26.4), ("repeat", 19.1, 22.8, 25.6, 26.4)]
FELT_BOX = (-8.4, -7, 25.8, 27)


def felt():
    px = 32
    x0, z0, x1, z1 = FELT_BOX
    image = Image.new("RGBA", (round((x1 - x0) * px), round((z1 - z0) * px)), FELT)
    d = ImageDraw.Draw(image)
    at = lambda x, z: ((x - x0) * px, (z - z0) * px)

    def label(cx, cz, text, size, turn=0):
        tile = Image.new("RGBA", (320, 320))
        ImageDraw.Draw(tile).text((160, 160), text, font=font(size), fill=GOLD_LIGHT, anchor="mm",
                                  stroke_width=2, stroke_fill="#1a1208")
        tile = tile.rotate(turn, Image.BICUBIC)
        x, y = at(cx, cz)
        image.alpha_composite(tile, (int(x) - 160, int(y) - 160))

    d.rectangle((6, 6, image.width - 7, image.height - 7), outline=GOLD, width=5)
    d.rectangle((16, 16, image.width - 17, image.height - 17), outline=GOLD_DARK, width=2)
    names = {"low": "1-18", "even": "CHẴN", "red": "ĐỎ", "black": "ĐEN", "odd": "LẺ", "high": "19-36",
             "dozen1": "1 - 12", "dozen2": "13 - 24", "dozen3": "25 - 36"}
    for cid, kind, nums, _, a, b, c, e in cells():
        fill = color(nums[0]) if kind == "number" else {"red": RED, "black": BLACK}.get(cid, FELT)
        d.rectangle((*at(a, b), *at(c, e)), fill=fill, outline=GOLD, width=4)
        if kind == "number":
            label((a + c) / 2, (b + e) / 2, str(nums[0]), 54)
        elif kind == "column":
            label((a + c) / 2, (b + e) / 2, "2 : 1", 34, 90)
        else:
            label((a + c) / 2, (b + e) / 2, names[cid], 46 if kind == "dozen" else 36)
    for cid, a, b, c, e in CONTROLS:
        if cid.startswith("chip"):
            d.ellipse((*at(a, b), *at(c, e)), fill="#06281c", outline=GOLD_LIGHT, width=8)
            continue
        d.rounded_rectangle((*at(a, b), *at(c, e)), 22, fill="#8e1f2c" if cid == "clear" else "#1c5fae",
                            outline=GOLD_LIGHT, width=7)
        x, y = at(a + 1.35, (b + e) / 2)
        if cid == "clear":                                              # thùng rác
            d.rectangle((x - 24, y - 20, x + 24, y + 36), fill="white")
            d.rectangle((x - 33, y - 33, x + 33, y - 22), fill="white")
            d.rectangle((x - 12, y - 44, x + 12, y - 33), fill="white")
            for dx in (-12, 0, 12):
                d.line((x + dx, y - 10, x + dx, y + 26), fill="#8e1f2c", width=6)
        else:                                                           # mũi tên lặp
            d.arc((x - 34, y - 34, x + 34, y + 34), 20, 320, fill="white", width=12)
            d.polygon([(x + 12, y - 40), (x + 46, y - 30), (x + 18, y - 4)], fill="white")
        words = ("XOÁ", "CƯỢC") if cid == "clear" else ("CƯỢC", "LẠI")
        for i, word in enumerate(words):
            label((a + c) / 2 + 1.2, (b + e) / 2 - .62 + i * 1.24, word, 28)
    return image


def wheel_face():
    size = 1024
    image = Image.new("RGBA", (size, size))
    d = ImageDraw.Draw(image)
    disc = lambda r, **kw: d.ellipse((512 - r, 512 - r, 512 + r, 512 + r), **kw)
    step = 360 / 37
    disc(511, fill=GOLD_DARK)
    disc(503, fill=GOLD_LIGHT)
    disc(494, fill=GOLD_DARK)
    for i, n in enumerate(ORDER):
        mid = -90 + i * step
        d.pieslice((24, 24, 1000, 1000), mid - step / 2, mid + step / 2, fill=color(n), outline=GOLD, width=4)
    disc(392, fill=GOLD)
    for i, n in enumerate(ORDER):                                       # hốc bi
        mid = -90 + i * step
        d.pieslice((128, 128, 896, 896), mid - step / 2, mid + step / 2,
                   fill=shade(color(n), .6), outline=GOLD_LIGHT, width=5)
    for i, n in enumerate(ORDER):
        tile = Image.new("RGBA", (90, 90))
        ImageDraw.Draw(tile).text((45, 45), str(n), font=font(42), fill="white", anchor="mm")
        tile = tile.rotate(-i * step, Image.BICUBIC)
        a = math.radians(-90 + i * step)
        image.alpha_composite(tile, (int(512 + 438 * math.cos(a)) - 45, int(512 + 438 * math.sin(a)) - 45))
    for r, c in ((290, GOLD_LIGHT), (282, "#3a1c10"), (232, GOLD), (222, "#56281a")):
        disc(r, fill=c)
    for i in range(16):                                                 # tia trang trí
        a = math.radians(i * 22.5)
        d.polygon([(512 + 215 * math.cos(a), 512 + 215 * math.sin(a)),
                   (512 + 90 * math.cos(a + .16), 512 + 90 * math.sin(a + .16)),
                   (512 + 90 * math.cos(a - .16), 512 + 90 * math.sin(a - .16))], fill=GOLD)
    return image


def chip_face(c):
    image = Image.new("RGBA", (64, 64))
    d = ImageDraw.Draw(image)
    d.ellipse((0, 0, 63, 63), fill=c)
    for i in range(8):
        d.pieslice((0, 0, 63, 63), i * 45 - 9, i * 45 + 9, fill="#fff4d8")
    d.ellipse((9, 9, 54, 54), fill=c, outline=GOLD_LIGHT, width=3)
    d.regular_polygon((32, 32, 12), 4, rotation=45, fill=GOLD)
    return image


def chip_top(i):
    """Mặt trên chồng chip bày sẵn để chọn: màu chip + mệnh giá."""
    image = chip_face(CHIPS[i]).resize((256, 256), Image.NEAREST)
    d = ImageDraw.Draw(image)
    d.ellipse((44, 44, 211, 211), fill="#fff6dc", outline=GOLD_DARK, width=8)
    text = CHIP_VALUES[i]
    d.text((128, 128), text, font=font(88 if len(text) < 3 else 66), fill=shade(CHIPS[i], .8), anchor="mm")
    return image


def marker_frames():
    frames = []
    for k in (1.0, .8, .55, .8):
        frame = Image.new("RGBA", (16, 16), (255, 232, 140, int(60 * k)))
        ImageDraw.Draw(frame).rectangle((0, 0, 15, 15), outline=shade("#ffe070", k), width=2)
        frames.append(frame)
    return frames


def bulb(on):
    return Image.new("RGBA", (16, 16), "#fff6c0" if on else "#8a6a20")


def textures():
    t = {"felt": felt(), "help": help_board(), "cloth": grain(FELT, .05), "wood": grain("#4a1f12", .16, True),
         "leather": grain("#4c1020", .07), "gold": gold(), "ivory": grain("#f7f3e8", .025),
         "wheel": wheel_face(), "dark": grain("#2c140c", .1, True),
         "bulb_a": strip("bulb_a", [bulb(1), bulb(0)], 12), "bulb_b": strip("bulb_b", [bulb(0), bulb(1)], 12),
         "bulb_fast_a": strip("bulb_fast_a", [bulb(1), bulb(0)], 3),
         "bulb_fast_b": strip("bulb_fast_b", [bulb(0), bulb(1)], 3),
         "marker": strip("marker", marker_frames(), 4)}
    for i, c in enumerate(CHIPS, 1):
        t[f"chip{i}"], t[f"chip{i}_side"] = chip_face(c), grain(c, .06)
        t[f"chip{i}_top"] = chip_top(i - 1)
    return t


# ---------- hình khối ----------
def box(out, start, end, tex, only=None):
    faces = {s: tex for s in ([only] if only else ["north", "south", "east", "west", "up", "down"])}
    out.append(([round(v, 3) for v in start], [round(v, 3) for v in end], faces))


def ring(out, r0, r1, y0, y1, tex, step=.5, cx=8, cz=8):
    """Vành tròn (r0 = 0: đĩa đặc) ghép từ các dải mỏng nên tròn thật, không cần xoay khối."""
    rows, z = [], -r1
    while z < r1 - 1e-6:
        mid = z + step / 2
        outer = math.sqrt(max(0, r1 * r1 - mid * mid))
        far = max(abs(z), abs(z + step))          # lấy mép xa để các dải luôn nối liền
        inner = math.sqrt(r0 * r0 - far * far) if far < r0 else 0
        q = lambda v: round(v * 4) / 4
        spans = [(q(-outer), q(-inner)), (q(inner), q(outer))] if inner else [(q(-outer), q(outer))]
        if rows and rows[-1][2] == spans:
            rows[-1][1] = z + step
        else:
            rows.append([z, z + step, spans])
        z += step
    for a, b, spans in rows:
        for x0, x1 in spans:
            if x1 > x0:
                box(out, (cx + x0, y0, cz + a), (cx + x1, y1, cz + b), tex)


def around(count, radius, offset=0):
    for i in range(count):
        a = math.radians(offset + i * 360 / count)
        yield i, 8 + radius * math.sin(a), 8 - radius * math.cos(a)


def cube(out, x, z, half, y0, y1, tex):
    box(out, (x - half, y0, z - half), (x + half, y1, z + half), tex)


HELP = (("1", "Chọn mức chip ở hàng dưới bàn"), ("2", "Bấm vào ô muốn cược"),
        ("3", "Bấm XOÁ CƯỢC để lấy lại chip"))
PAYOUT = "Số ×35     Tá · Cột ×2     Cửa ngoài ×1"
SIGN_X, SIGN_Y, SIGN_Z, SIGN_L = (-7.4, 24.8), 8.6, -6.6, 9.2     # mép dưới z, chiều dài mặt nghiêng


def help_board():
    """Bảng kiểu biển chức vụ: nền lục đậm, viền vàng kép, chữ ngà."""
    px = 48
    w, h = round((SIGN_X[1] - SIGN_X[0]) * px), round(SIGN_L * px)
    image = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(image)
    for y in range(h):                                                   # nền chuyển sắc nhẹ
        k = y / h
        d.line((0, y, w, y), fill=(int(16 - 8 * k), int(58 - 26 * k), int(46 - 20 * k), 255))
    d.rectangle((14, 14, w - 15, h - 15), outline="#c9a24a", width=8)
    d.rectangle((24, 24, w - 25, h - 25), outline="#6f5a28", width=5)
    face = lambda name, size: ImageFont.truetype(f"C:/Windows/Fonts/{name}.ttf", size)
    title, body, bold = face("seguisb", 68), face("segoeui", 62), face("seguisb", 42)

    d.text((w / 2, 66), "CÁCH CHƠI", font=title, fill="#e9c66a", anchor="mm")
    half = d.textlength("CÁCH CHƠI", font=title) / 2 + 30
    for x0, x1 in ((w / 2 - half - 300, w / 2 - half), (w / 2 + half, w / 2 + half + 300)):
        d.line((x0, 74, x1, 74), fill="#c9a24a", width=7)
    left = (w - max(d.textlength(t, font=body) for _, t in HELP) - 92) / 2
    for i, (number, text) in enumerate(HELP):
        y = 142 + i * 72
        d.ellipse((left, y - 31, left + 62, y + 31), fill="#c9a24a")
        d.text((left + 31, y), number, font=bold, fill="#0c2a1f", anchor="mm")
        d.text((left + 92, y), text, font=body, fill="#f4eedc", anchor="lm")
    d.line((120, h - 98, w - 120, h - 98), fill="#8a7234", width=6)
    d.text((w / 2, h - 62), PAYOUT, font=face("seguisb", 50), fill="#e9c66a", anchor="mm")
    return image


def sign():
    """Bảng nghiêng 45 độ ở mép xa (xoay element quanh trục x, không cần module làm gì)."""
    x0, x1 = SIGN_X
    top = SIGN_Z - SIGN_L
    parts = [((x0, SIGN_Y - .5, top), (x1, SIGN_Y, SIGN_Z), {s: "wood" for s in ("down", "north", "south",
                                                                              "east", "west")} | {"up": "help"})]
    for a, b in (((x0 - .4, top - .15), (x1 + .4, top + .25)), ((x0 - .4, SIGN_Z - .25), (x1 + .4, SIGN_Z + .15)),
                 ((x0 - .4, top + .25), (x0, SIGN_Z - .25)), ((x1, top + .25), (x1 + .4, SIGN_Z - .25))):
        box(parts, (a[0], SIGN_Y - .55, a[1]), (b[0], SIGN_Y + .15, b[1]), "gold")
    return parts


SIGN_ROTATION = {"origin": [8, SIGN_Y, SIGN_Z], "axis": "x", "angle": 45}


def leg(out, x, z):
    for r, y0, y1, tex in ((2.6, 0, .8, "gold"), (1.6, .8, 1.6, "wood"), (1.0, 1.6, 3.2, "wood"),
                           (1.8, 3.2, 4, "gold"), (1.4, 4, 5.2, "wood"), (2.4, 5.2, 6, "gold")):
        ring(out, 0, r, y0, y1, tex, cx=x, cz=z)


def base(out, end):
    """Nửa bàn x -16..32, z -12..28; mặt nỉ ở y = 8; end = 'east' | 'west' là đầu bàn."""
    east = end == "east"
    lo, hi = BET_X if east else BOWL_X
    x0, x1 = (lo, hi - .4) if east else (lo + .4, hi)
    box(out, (x0, 6, -11.6), (x1, 8, 27.6), "wood")
    for z0, z1 in ((-12, -11.6), (27.6, 28)):
        box(out, (x0, 7.1, z0), (x1, 7.5, z1), "gold")
        box(out, (x0, 6, z0), (x1, 6.25, z1), "gold")
    cap = (x1, hi) if east else (lo, x0)
    box(out, (cap[0], 7.1, -12), (cap[1], 7.5, 28), "gold")
    side = (x1 - 1, x1) if east else (x0, x0 + 1)
    for z0, z1, g0, g1 in ((-12, -10.8, -10.8, -10.5), (26.8, 28, 26.5, 26.8)):
        top = 9.3 if z0 < 0 else 8.35            # thành phía người chơi (nam) thấp để không che nút
        box(out, (x0, 8, z0), (x1, top, z1), "leather")
        box(out, (x0, top, z0 + .35), (x1, top + .3, z1 - .35), "gold")
        box(out, (x0, 8, g0), (x1, 8.35, g1), "gold")
    box(out, (side[0], 8, -10.8), (side[1], 9.3, 26.8), "leather")
    box(out, (side[0] + .2, 9.3, -11.2), (side[1] - .2, 9.6, 27.2), "gold")
    for x in ((hi - 3.6, lo + 3.6) if east else (lo + 3.6,)):
        for z in (-8, 24):
            leg(out, x, z)


def table_bet():
    out = []
    base(out, "east")
    box(out, (BET_X[0], 8, -10.5), (BET_X[1] - 1.4, 8.02, 26.5), "cloth", only="up")
    box(out, (FELT_BOX[0], 8.05, FELT_BOX[1]), (FELT_BOX[2], 8.05, FELT_BOX[3]), "felt", only="up")
    for x in (-5, 21.4):                                                # chân bảng hướng dẫn
        box(out, (x, 8.05, -10.6), (x + 1, 11.4, -9.8), "gold")
    for cid, a, b, c, e in CONTROLS:
        x, z = (a + c) / 2, (b + e) / 2
        if cid.startswith("chip"):                                      # chồng chip nổi để thấy chỗ bấm
            i = int(cid[4:])
            for k in range(3):                                          # 3 đồng, xen viền trắng
                ring(out, 0, 1.6, 8.05 + k * .4, 8.35 + k * .4, f"chip{i}_side", cx=x, cz=z)
                ring(out, 0, 1.5, 8.35 + k * .4, 8.45 + k * .4, "ivory", cx=x, cz=z)
            box(out, (x - 1.6, 9.26, z - 1.6), (x + 1.6, 9.26, z + 1.6), f"chip{i}_top", only="up")
        else:                                                           # khung vàng nổi quanh nút
            for start, end in (((a, b), (c, b + .25)), ((a, e - .25), (c, e)),
                               ((a, b + .25), (a + .25, e - .25)), ((c - .25, b + .25), (c, e - .25))):
                box(out, (start[0], 8.05, start[1]), (end[0], 8.4, end[1]), "gold")
    return out


def table_bowl(fast=False):
    out = []
    base(out, "west")
    box(out, (BOWL_X[0] + 1.4, 8, -10.5), (BOWL_X[1], 8.02, 26.5), "cloth", only="up")
    ring(out, 0, 18.8, 8, 8.1, "dark")                                  # lòng chảo
    ring(out, 16.2, 18.6, 8.1, 9.4, "dark")                             # đường bi chạy
    ring(out, 16.2, 16.6, 9.4, 9.65, "gold")
    ring(out, 18.6, 20, 8, 10.8, "wood")                                # thành chảo
    ring(out, 18.6, 19, 10.8, 11.1, "gold")
    ring(out, 19.6, 20, 10.8, 11.1, "gold")
    for i, x, z in around(24, 19.3, 7.5):
        name = ("bulb_fast_" if fast else "bulb_") + "ab"[i % 2]
        cube(out, x, z, .3, 10.8, 11.4, name)
    for i, x, z in around(8, 18.25, 22.5):                               # con chặn hình thoi
        cube(out, x, z, .35, 9.4, 9.85, "gold")
    return out


def wheel():
    out = []
    ring(out, 0, 16, 8.15, 9.35, "gold")
    box(out, (-8, 9.42, -8), (24, 9.42, 24), "wheel", only="up")
    for i, x, z in around(37, 10.6, 360 / 74):                            # vách ngăn hốc
        cube(out, x, z, .15, 9.42, 9.85, "gold")
    for r, y0, y1, tex in ((6.6, 9.42, 10, "wood"), (6.9, 9.42, 9.7, "gold"), (5, 10, 10.6, "wood"),
                           (3.4, 10.6, 11.2, "gold"), (1.6, 11.2, 12, "wood"), (1, 12, 14.4, "gold")):
        ring(out, 0, r, y0, y1, tex, step=.4)
    box(out, (2, 13, 7.6), (14, 13.6, 8.4), "gold")
    box(out, (7.6, 13, 2), (8.4, 13.6, 14), "gold")
    for i, x, z in around(4, 6):
        for r, y0, y1 in ((.7, 12.6, 13), (1, 13, 13.8), (.7, 13.8, 14.2)):
            ring(out, 0, r, y0, y1, "gold", step=.25, cx=x, cz=z)
    for r, y0, y1 in ((.9, 14.4, 14.8), (1.3, 14.8, 15.8), (.8, 15.8, 16.4)):
        ring(out, 0, r, y0, y1, "gold", step=.25)
    return out


def ball():
    """Cầu 16 x 16 x 16 voxel nửa đơn vị trở lên, gộp dải theo trục x."""
    out, step, r = [], 1, 8
    centers = [-r + step * (i + .5) for i in range(int(2 * r / step))]
    layers = {}
    for y in centers:
        rows = []
        for z in centers:
            half = r * r + 1 - y * y - z * z
            if half <= 0:
                continue
            w = round(math.sqrt(half))
            if not w:
                continue
            if rows and rows[-1][2] == w and abs(rows[-1][1] - (z - step / 2)) < 1e-6:
                rows[-1][1] = z + step / 2
            else:
                rows.append([z - step / 2, z + step / 2, w])
        layers[y] = rows
    for y, rows in layers.items():
        for z0, z1, w in rows:
            w = min(w, 8)
            box(out, (8 - w, 8 + y - step / 2, 8 + z0), (8 + w, 8 + y + step / 2, 8 + z1), "ivory")
    return out


def chip(i):
    out = []
    ring(out, 0, 7.8, 8, 10.6, f"chip{i}_side")
    box(out, (0, 10.65, 0), (16, 10.65, 16), f"chip{i}", only="up")
    return out


def marker():
    out = []
    box(out, (0, 8.1, 0), (16, 8.1, 16), "marker", only="up")
    return out


def dolly():
    out = []
    for r, y0, y1 in ((4, 8, 9), (2.6, 9, 10), (1.4, 10, 15), (2.4, 15, 16), (3.2, 16, 19), (2.4, 19, 20)):
        ring(out, 0, r, y0, y1, "gold")
    return out


AXIS = {"east": (0, 1), "west": (0, -1), "up": (1, 1), "down": (1, -1), "south": (2, 1), "north": (2, -1)}


def visible(rect, covers):
    """Phần hình chữ nhật (u0, v0, u1, v1) không bị che, gộp lại thành ít mảnh."""
    us = sorted({rect[0], rect[2], *[min(max(c[i], rect[0]), rect[2]) for c in covers for i in (0, 2)]})
    vs = sorted({rect[1], rect[3], *[min(max(c[i], rect[1]), rect[3]) for c in covers for i in (1, 3)]})
    parts = []
    for v0, v1 in zip(vs, vs[1:]):
        run = None
        for u0, u1 in zip(us, us[1:]):
            u, v = (u0 + u1) / 2, (v0 + v1) / 2
            if any(c[0] < u < c[2] and c[1] < v < c[3] for c in covers):
                run = None
            elif run:
                run[2] = u1
            else:
                run = [u0, v0, u1, v1]
                parts.append(run)
    merged = []
    for part in parts:
        for old in merged:
            if old[0] == part[0] and old[2] == part[2] and old[3] == part[1]:
                old[3] = part[3]
                break
        else:
            merged.append(part)
    return merged


def cull(boxes):
    """Bỏ mặt nằm khuất trong khối khác; mặt đồng phẳng chồng nhau thì khối thêm sau được vẽ (hết nhấp nháy)."""
    solid = [all(b[1][i] - b[0][i] > 1e-6 for i in range(3)) for b in boxes]
    out = []
    for n, (start, end, faces) in enumerate(boxes):
        kept, extra = {}, []
        for side, tex in faces.items():
            axis, sign = AXIS[side]
            a, b = [i for i in range(3) if i != axis]
            p = end[axis] if sign > 0 else start[axis]
            covers, clash = [], False
            for m, (s2, e2, f2) in enumerate(boxes):
                if m == n or not solid[m]:
                    continue
                low, high = (s2[axis], e2[axis]) if sign > 0 else (-e2[axis], -s2[axis])
                q = p * sign
                outward = low <= q + 1e-6 and high > q + 1e-6
                flush = abs(high - q) < 1e-6 and m > n and side in f2
                if outward or flush:
                    covers.append((s2[a], s2[b], e2[a], e2[b]))
                    if (flush and f2[side] != tex and min(end[a], e2[a]) - max(start[a], s2[a]) > 1e-6
                            and min(end[b], e2[b]) - max(start[b], s2[b]) > 1e-6):
                        clash = True
            parts = visible((start[a], start[b], end[a], end[b]), covers)
            if not parts:
                continue
            if not clash:               # che một phần mà không nhấp nháy: giữ nguyên một mặt là rẻ nhất
                kept[side] = tex
                continue
            for u0, v0, u1, v1 in parts:
                lo, hi = [0, 0, 0], [0, 0, 0]
                lo[axis] = hi[axis] = p
                lo[a], hi[a], lo[b], hi[b] = u0, u1, v0, v1
                extra.append((lo, hi, {side: tex}))
        if kept:
            out.append((start, end, kept))
        out.extend(extra)
    return out


MODELS = [("table_bet", table_bet), ("table_bowl", table_bowl), ("wheel", wheel), ("ball", ball)] + [
    (f"chip{i}", lambda i=i: chip(i)) for i in range(1, 6)] + [
    ("marker", marker), ("dolly", dolly), ("table_bowl_win", lambda: table_bowl(True))]
FIRST_CMD = 7401


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def png(image):
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return buffer.getvalue()


def preview(built, images):
    """Một bbmodel ghép đủ bàn, bánh xe, bi, vài chip (định dạng free, chỉ để xem)."""
    names = list(images)
    elements, groups = [], []
    bowl = (BET_X[0] - 8) - (BOWL_X[1] - 8)
    scene = [("table_bet", (0, 0, 0), 1), ("table_bowl", (bowl, 0, 0), 1), ("wheel", (bowl, 0, 0), 1),
             ("ball", (bowl + 0, 2.12, -17), .09), ("chip1", (-6, 0.1, -3), .2), ("chip5", (4, 0.1, 3), .2),
             ("chip2", (3, 0.1, -1), .2), ("dolly", (6.0, 0.1, 9), .15)]
    for name, (dx, dy, dz), k in scene:
        ids = []
        for start, end, faces, turn in built[name]:
            # phóng quanh tâm (8,8,8) như ItemDisplay
            a = [8 + (v - 8) * k + o for v, o in zip(start, (dx, dy, dz))]
            b = [8 + (v - 8) * k + o for v, o in zip(end, (dx, dy, dz))]
            origin = [8 + (v - 8) * k + o for v, o in zip(turn["origin"] if turn else (8, 8, 8), (dx, dy, dz))]
            uid = str(uuid.uuid4())
            ids.append(uid)
            elements.append({"name": name, "type": "cube", "uuid": uid, "from": a, "to": b, "origin": origin,
                             "rotation": [turn["angle"] if turn else 0, 0, 0],
                             "faces": {s: {"uv": [0, 0, 16, 16],
                                           "texture": names.index(faces[s]) if s in faces else None}
                                       for s in ("north", "south", "east", "west", "up", "down")}})
        groups.append({"name": name, "uuid": str(uuid.uuid4()), "origin": [8, 8, 8], "isOpen": False,
                       "children": ids})
    tex = []
    for i, n in enumerate(names):
        im = images[n].crop((0, 0, 16, 16)) if n in ANIMATIONS else images[n]
        tex.append({"name": n + ".png", "id": str(i), "uuid": str(uuid.uuid4()), "width": im.width,
                    "height": im.height, "uv_width": 16, "uv_height": 16,
                    "source": "data:image/png;base64," + base64.b64encode(png(im)).decode()})
    model = {"meta": {"format_version": "4.10", "model_format": "free", "box_uv": False},
             "name": "roulette_preview", "resolution": {"width": 16, "height": 16},
             "elements": elements, "outliner": groups, "textures": tex}
    (HERE / "roulette_preview.bbmodel").write_text(json.dumps(model), encoding="utf-8")


def layout():
    u = lambda v: round((v - 8) * .125, 4)
    rect = lambda a, b, c, e: {"x0": u(a), "z0": u(b), "x1": u(c), "z1": u(e)}
    return {
        "version": 1, "baseItem": "paper",
        "models": {name: {"customModelData": FIRST_CMD + i} for i, (name, _) in enumerate(MODELS)},
        "itemDisplayTransform": "NONE",
        "orientation": "Toạ độ x/z là model space tính bằng block, gốc ở entity table_bet. ItemDisplay vẽ model "
                       "xoay 180 độ quanh Y, nên xoay bù 180 độ để model +x = thế giới +x (kiểm trong game).",
        "scale": {"table_bet": 2, "table_bowl": 2, "table_bowl_win": 2, "wheel": 2, "ball": 0.18,
                  "chip": 0.14, "dolly": 0.3},
        "heights": {"entityAboveFloor": 1.0, "felt": 0.006, "chipStep": 0.023, "ballTrackCenterY": 0.27,
                    "ballPocketCenterY": 0.27},
        "chipStacking": {"maxShownPerCell": 128, "columns": [2, 5], "perColumn": 13, "columnSpacing": 0.14,
                         "note": "xếp đầy cột thứ nhất rồi sang cột kế; cột nằm gọn trong ô (rộng theo x, dài theo z)"},
        "tableSize": {"x": [u(BOWL_X[0]) + u(BET_X[0]) - u(BOWL_X[1]), u(BET_X[1])], "z": [-2.5, 2.5]},
        "bowl": {"offset": [u(BET_X[0]) - u(BOWL_X[1]), 0.0, 0.0], "ballTrackRadius": 2.12, "ballPocketRadius": 1.33,
                 "wheelRadius": 2.0},
        "wheel": {"order": ORDER, "pocketAngleDeg": "index * 360/37, chiều kim đồng hồ nhìn từ trên, "
                  "0 độ = model -z (bắc)"},
        "cells": [{"id": c[0], "type": c[1], "numbers": c[2], "payout": c[3], **rect(*c[4:])} for c in cells()],
        "controls": [{"id": c[0], **rect(*c[1:])} for c in CONTROLS],
        "timelineTicks": {"betting": 600, "lock": 60, "spin": 200, "payout": 120},
        "animation": {
            "idle": "wheel quay chậm 1 độ/tick",
            "spin": "wheel tăng lên 12 độ/tick trong 20 tick rồi giảm dần đều về 1 độ/tick; bi chạy NGƯỢC chiều "
                    "trên ballTrackRadius 20 độ/tick giảm còn 8 độ/tick tới tick 130",
            "drop": "tick 130-170: bán kính từ ballTrackRadius về ballPocketRadius, nảy 3 lần "
                    "(cao thêm 0.25, 0.12, 0.05 block), góc hội tụ vào hốc trúng",
            "settle": "tick 170-200: bi bám đúng hốc trúng và quay cùng wheel",
            "payout": "đổi table_bowl sang table_bowl_win, đặt marker lên ô trúng (scale x/z theo cỡ ô), "
                      "dolly lên số trúng, chip thua bay về tâm bánh xe, chip thắng nhân đôi rồi bay về người chơi",
        },
    }


def main():
    if PART.exists():
        shutil.rmtree(PART)
    images = textures()
    for name, image in images.items():
        path = ASSETS / "roulette" / "textures" / "item" / f"{name}.png"
        path.parent.mkdir(parents=True, exist_ok=True)
        image.save(path)
        if name in ANIMATIONS:
            save(path.with_name(path.name + ".mcmeta"), ANIMATIONS[name])
    built, overrides, entries = {}, [], []
    for i, (name, make) in enumerate(MODELS):
        built[name] = [(a, b, f, None) for a, b, f in cull(make())]
        if name == "table_bet":
            built[name] += [(a, b, f, SIGN_ROTATION) for a, b, f in sign()]
        used = sorted({t for _, _, faces, _ in built[name] for t in faces.values()})
        elements = []
        for start, end, faces, turn in built[name]:
            assert all(-16 <= v <= 32 for v in start + end), f"{name}: vượt giới hạn {start} {end}"
            elements.append({"from": start, "to": end,
                             "faces": {s: {"uv": [0, 0, 16, 16], "texture": "#" + t} for s, t in faces.items()},
                             **({"rotation": turn} if turn else {})})
        save(ASSETS / "roulette" / "models" / "item" / f"{name}.json",
             {"textures": {**{t: f"roulette:item/{t}" for t in used}, "particle": f"roulette:item/{used[0]}"},
              "elements": elements})
        ref = f"roulette:item/{name}"
        overrides.append({"predicate": {"custom_model_data": FIRST_CMD + i}, "model": ref})
        entries.append({"threshold": FIRST_CMD + i, "model": {"type": "minecraft:model", "model": ref}})
        print(name, len(elements))
    fallback = {"type": "minecraft:model", "model": "minecraft:item/paper"}
    entries.append({"threshold": FIRST_CMD + len(MODELS), "model": fallback})
    save(ASSETS / "minecraft" / "models" / "item" / "paper.json",
         {"parent": "minecraft:item/generated", "textures": {"layer0": "minecraft:item/paper"},
          "overrides": overrides + [{"predicate": {"custom_model_data": FIRST_CMD + len(MODELS)},
                                     "model": "minecraft:item/paper"}]})
    save(ASSETS / "minecraft" / "items" / "paper.json", {"model": {
        "type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0,
        "fallback": fallback, "entries": entries}})
    mcmeta = json.loads((ROOT / "parts" / "Tools" / "pack.mcmeta").read_text(encoding="utf-8"))
    mcmeta["pack"]["description"] = "Roulette | OneMC.VN"
    save(PART / "pack.mcmeta", mcmeta)
    save(HERE / "layout.json", layout())
    preview(built, images)


if __name__ == "__main__":
    main()

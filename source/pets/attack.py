"""Animation `attack` cho pet than thoai: tu luc -> lao toi -> chieu bay ra phia mat (-Z) -> no.

apply(p, num) goi sau khi script pet chay, truoc p.atlas(). Frame dau va cuoi trung the idle dau tien
nen module chuyen idle <-> attack khong can frame dem. Pet chi tinh tien, khong xoay than (khong bung mat).
"""
import math

from paint import draw

NAME, FRAMES, SECONDS = "attack", 12, 0.8
# so pet -> (kieu chieu, mau chinh, mau sang, mau vien)
STYLE = {10: ("moon", "#a8e4ff", "#ffffff", "#5a6ad0"),    # Nguyet Than: luoi trang
         56: ("fire", "#ff8a24", "#fff2a0", "#c02c10"),    # Thanh Giong: cau lua
         72: ("star", "#b47cff", "#f4e4ff", "#4c1c90"),    # Phu Thuy: sao phep
         82: ("petal", "#ff86ac", "#fff0c0", "#b42c6c"),   # Au Co: xoay hoa
         83: ("water", "#3cb4f0", "#e4fbff", "#145aa8"),   # Lac Long Quan: song nuoc
         103: ("coin", "#ffc830", "#fff4b0", "#a06408"),   # Than Tai: mua tien vang
         104: ("ice", "#98e0ff", "#ffffff", "#3c70c0")}    # Tuyet Nu: bang tuyet


def _star(cx, cy, outer, inner, points, turn=0.0):
    out = []
    for i in range(points * 2):
        r, a = outer if i % 2 == 0 else inner, turn + math.pi * i / points - math.pi / 2
        out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def shape(kind, main, light, line):
    def fn(d, t, W, H):
        c, r = W / 2, W / 2 - 1

        def disc(x, y, rr, col):
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col)

        if kind == "moon":
            disc(c, c, r, line)
            disc(c, c, r - 1.5, main)
            disc(c, c, r - 4, light)
            disc(c, c + r * 0.42, r * 0.82, (0, 0, 0, 0))
        elif kind == "fire":
            d.polygon(_star(c, c, r, r * 0.6, 9), fill=line)
            d.polygon(_star(c, c, r * 0.82, r * 0.52, 9, 0.35), fill=main)
            disc(c, c, r * 0.42, light)
        elif kind == "star":
            d.polygon(_star(c, c, r, r * 0.46, 5), fill=line)
            d.polygon(_star(c, c, r * 0.8, r * 0.38, 5), fill=main)
            d.polygon(_star(c, c, r * 0.42, r * 0.2, 5), fill=light)
        elif kind == "petal":
            for i in range(6):
                a = math.tau * i / 6 + 0.3
                x, y = c + r * 0.56 * math.cos(a), c + r * 0.56 * math.sin(a)
                disc(x, y, r * 0.42, line)
                disc(x, y, r * 0.34, main)
            disc(c, c, r * 0.3, light)
        elif kind == "water":
            disc(c, c, r, line)
            disc(c, c, r - 1.5, main)
            for k, col in ((0.74, light), (0.56, main), (0.38, light), (0.2, main)):
                d.pieslice([c - r * k, c - r * k, c + r * k, c + r * k], 200 - k * 220, 450 - k * 220, fill=col)
            for x, y in ((0.14, 0.2), (0.86, 0.26), (0.8, 0.86)):
                disc(W * x, W * y, max(1.0, W * 0.05), light)
        elif kind == "coin":
            for x, y, k in ((0.34, 0.36, 0.3), (0.68, 0.46, 0.27), (0.44, 0.72, 0.25)):
                disc(W * x, W * y, W * k, line)
                disc(W * x, W * y, W * k - 1.5, main)
                disc(W * x, W * y, W * k * 0.6, light)
                q = W * k * 0.26
                d.rectangle([W * x - q, W * y - q, W * x + q, W * y + q], fill=line)
        else:  # ice
            for i in range(6):
                a = math.tau * i / 6
                tip = (c + r * math.cos(a), c + r * math.sin(a))
                left = (c + r * 0.3 * math.cos(a - 0.55), c + r * 0.3 * math.sin(a - 0.55))
                right = (c + r * 0.3 * math.cos(a + 0.55), c + r * 0.3 * math.sin(a + 0.55))
                d.polygon([(c, c), left, tip, right], fill=main, outline=line)
                d.line([(c, c), tip], fill=light)
            disc(c, c, r * 0.18, light)
    return fn


def orb(main, light):
    def fn(d, t, W, H):
        for k, col in ((0.98, main), (0.66, light), (0.36, "#ffffff")):
            d.polygon(_star(W / 2, W / 2, W / 2 * k, W / 2 * k * 0.55, 8, k), fill=col)
    return fn


def burst(main, light, line):
    def fn(d, t, W, H):
        c, r = W / 2, W / 2 - 1
        d.polygon(_star(c, c, r, r * 0.52, 12), fill=line)
        d.polygon(_star(c, c, r * 0.86, r * 0.5, 12), fill=main)
        d.polygon(_star(c, c, r * 0.6, r * 0.34, 12, 0.26), fill=light)
        d.ellipse([c - r * 0.24, c - r * 0.24, c + r * 0.24, c + r * 0.24], fill=(0, 0, 0, 0))
    return fn


def smooth(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def span(k, a, b):
    """0..1 khi k di tu a toi b; None neu ngoai khoang."""
    return (k - a) / (b - a) if a <= k < b else None


def lunge(k):
    """(y, z) cua than: lui lay da, lao ve truoc (-Z), thu ve."""
    if k < 0.3:
        return 1.2 * smooth(k / 0.3), 2.0 * smooth(k / 0.3)
    if k < 0.45:
        t = smooth((k - 0.3) / 0.15)
        return 1.2 * (1 - t), 2.0 - 5.5 * t
    t = smooth((k - 0.6) / 0.4)
    return 0.0, -3.5 * (1 - t)


def apply(p, num):
    kind, main, light, line = STYLE[num]
    fx = {"atk_charge": (14, -9, 7, draw(20, 20, orb(main, light))),
          "atk_shot": (13, -9, 9, draw(24, 24, shape(kind, main, light, line))),
          "atk_hit": (13, -15.5, 12, draw(32, 32, burst(main, light, line)))}
    for bone, (y, z, size, art) in fx.items():
        p.bone(bone, (0, y, z), None)  # xuong goc: khong lao theo than
        for facing in ("z", "x", "y"):
            p.plane(bone, (0, y, z), (size, size), art, glow=True, facing=facing)
    idle_pose = p.pose

    def pose(anim, bn, k):
        if bn in fx:
            hidden = {"scale": (0.0, 0.0, 0.0)}
            if anim != NAME:
                return hidden
            charge, shot, hit = span(k, 0.08, 0.42), span(k, 0.42, 0.7), span(k, 0.7, 0.96)
            if bn == "atk_charge" and charge is not None:
                s = 0.35 + 0.75 * charge
                return {"scale": (s, s, s)}
            if bn == "atk_shot" and shot is not None:
                s = 0.8 + 0.4 * shot
                return {"scale": (s, s, s), "position": (0.0, 0.0, -9.0 * shot)}
            if bn == "atk_hit" and hit is not None:
                s = 0.6 + 0.7 * math.sin(math.pi * min(1.0, 0.15 + 0.7 * hit))
                return {"scale": (s, s, s)}
            return hidden
        if anim != NAME:
            return idle_pose(anim, bn, k)
        out = dict(idle_pose("idle", bn, 0))
        if bn == "root":
            y, z = lunge(k)
            x0, y0, z0 = out.get("position", (0, 0, 0))
            out["position"] = (x0, y0 + y, z0 + z)
            return out
        w = smooth(k / 0.3) * smooth((1 - k) / 0.25)  # vung tay / canh nhu luc vui
        other = idle_pose("happy", bn, 0.2 + 0.5 * k)
        for ch in set(out) | set(other):
            zero = (1, 1, 1) if ch == "scale" else (0, 0, 0)
            base = out.get(ch, zero)
            delta = [b - a for a, b in zip(base, other.get(ch, zero))]
            if ch == "rotation" and not bn.startswith(("ring", "spin")):  # khong quay lung khi dang danh
                delta = [max(-30.0, min(30.0, delta[0])), 0.0, max(-30.0, min(30.0, delta[2]))]
            out[ch] = tuple(a + d * w for a, d in zip(base, delta))
        return out

    p.pose = pose
    p.extra_anims = [(NAME, FRAMES, False, SECONDS)]

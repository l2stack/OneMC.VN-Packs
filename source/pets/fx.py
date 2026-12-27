"""Hieu ung dung chung: hat bay len, tia chop. Xuong ten float* nen vi tri trong pack khong bi lam tron."""
import math
from petkit import ANIMS, S, TAU

LOOPS = [a for a, _, loop, _ in ANIMS if loop and a not in ("hover", "orbit_player")]
SPEED = {"idle": 2, "fly": 1, "happy": 2, "greet": 2, "sleep": 1}


def rising(p, count, colors, radius, y0, height, size=0.8, tag="p"):
    """Dom sang boc len quanh pet, to dan roi tat."""
    for i in range(count):
        a = TAU * i / count + 0.4
        r = radius * (0.75 + 0.25 * ((i * 3) % 4) / 3)
        c = (r * math.cos(a), y0, r * S(a))
        name = p.bone(f"float_{tag}{i}", c, "root")
        p.box(name, c, (size, size, size), colors[i % len(colors)], (45, 45, 0))
        for anim in LOOPS:
            f = lambda k, n=SPEED[anim], ph=(i * 0.618) % 1: (k * n + ph) % 1
            p.animate(anim, name, "position", lambda k, f=f: (0, height * f(k), 0))
            p.animate(anim, name, "scale", lambda k, f=f: (max(0.01, S(math.pi * f(k))),) * 3)


def flicker(p, bone, seed, hard=True):
    """Chop tat (tia set, ngoi sao)."""
    for anim in LOOPS:
        def f(k, n=SPEED[anim] * 4):
            step = (int(k * n * 1.0001) * 5 + seed * 3) % 7
            v = (1.15 if step < 3 else 0.01) if hard else 0.55 + 0.45 * abs(S(math.pi * (k * n / 4 + seed * 0.3)))
            return (v, v, v)
        p.animate(anim, bone, "scale", f)

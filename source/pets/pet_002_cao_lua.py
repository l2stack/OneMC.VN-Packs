import math
from petkit import Pet, S, TAU

p = Pet(2, "cao_lua", "Cao Lua Ba Duoi", "con vat", "Cao con ngoi lo lung, ba duoi chay lua, deo chuong")
FUR, DARK, CREAM, FIRE, HOT, EYE, GOLD = "#e8702a", "#4a2418", "#ffeccf", "#ff9a2e", "#ffe66a", "#241410", "#f4c542"
# than va nguc
p.box("body", (0, 10, 1), (5.6, 5, 7), FUR)
p.box("body", (0, 9.4, -2.4), (4, 4, 0.8), CREAM)
p.box("body", (0, 12.2, -2.2), (4.6, 0.9, 1.2), "#b8323a")
p.box("body", (0, 11.2, -3.1), (1.4, 1.4, 1), GOLD)
# dau
p.bone("head", (0, 13, -1.5), "body")
p.box("head", (0, 16, -2), (8, 6.4, 6), FUR)
p.box("head", (0, 14.2, -5.1), (6.4, 2.8, 0.6), CREAM)
p.box("head", (0, 14.6, -6.2), (3, 2, 2.4), CREAM)
p.box("head", (0, 15.3, -7.5), (1.2, 0.9, 0.5), EYE)
p.box("head", (0, 19, -4.4), (1.4, 1.4, 0.8), HOT, (0, 0, 45))
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.1, 16.4, -5.1), "head")
    p.box(f"eye_{n}", (s * 2.1, 16.4, -5.1), (1.4, 1.8, 0.4), EYE)
    p.box(f"eye_{n}", (s * 1.8, 16.9, -5.35), (0.5, 0.5, 0.2), CREAM)
    p.box("head", (s * 3.9, 14.4, -3.4), (1.6, 1.8, 2.4), CREAM, (0, 0, s * 25))
    ear = p.bone(f"ear_{n}", (s * 2.8, 19, -1.5), "head")
    p.box(ear, (s * 2.9, 20.2, -1.5), (2.8, 2.4, 1.2), FUR)
    p.box(ear, (s * 3.1, 22, -1.5), (1.8, 1.4, 1.1), FUR)
    p.box(ear, (s * 3.3, 23.2, -1.5), (0.9, 1.1, 1), DARK)
    p.box(ear, (s * 2.9, 20.4, -2.2), (1.4, 2, 0.3), DARK)
    for z, name in ((-1.4, "paw"), (3.2, "leg")):
        b = p.bone(f"{name}_{n}", (s * 1.9, 8.4, z), "body")
        p.box(b, (s * 1.9, 6.6, z), (1.8, 3.6, 2), FUR)
        p.box(b, (s * 1.9, 4.6, z - 0.3), (2, 1.4, 2.6), DARK)
# ba duoi lua
for i, (x, yaw) in enumerate(((0, 0), (5.2, 40), (-5.2, -40))):
    base = (x * 0.5, 10, 4)
    t = p.bone(f"tail{i}", base, "body")
    for dy, dz, w, col in ((0.3, 1.4, 2.2, FUR), (1.8, 3.2, 3, FUR), (4, 4.6, 3.4, FUR), (6.4, 5.2, 2.8, FIRE), (8.4, 4.8, 1.8, HOT), (9.8, 4.3, 0.8, HOT)):
        lean = x * (dz / 4)
        p.box(t, (base[0] + lean, 10 + dy + (1.6 if x == 0 else 0), 4 + dz), (w, w, w), col, (20, yaw * 0.3, 0))
# dom lua bay quanh
for i, c in enumerate(((7.5, 15, -2), (-7.5, 12, 0), (6, 21, 3))):
    f = p.bone(f"float{i}", c, "root")
    p.box(f, c, (1.3, 1.3, 1.3), FIRE, (0, 45, 45))
    p.box(f, (c[0], c[1] + 1.1, c[2]), (0.7, 0.7, 0.7), HOT, (45, 0, 45))
# chao: nghieng dau, vay duoi nhanh
p.animate("greet", "head", "rotation", lambda k: (-6 * S(math.pi * k), 0, 14 * S(math.pi * k)))
p.animate("greet", "body", "rotation", lambda k: (-5 * S(math.pi * k), 0, 0))
for i in range(3):
    p.animate("greet", f"tail{i}", "rotation", lambda k, i=i: (0, 24 * S(TAU * 3 * k - i), 0))
p.spawn_style, p.despawn_style = "comet", "bloom"
p.save()

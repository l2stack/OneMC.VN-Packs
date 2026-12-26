import math
from petkit import Pet, S, TAU

p = Pet(5, "sua_sao_dem", "Sua Sao Dem", "sinh vat bien", "Sua phat sang mang trang khuyet, sau xuc tu gon song, sao nho quay quanh")
BELL, RIM, DEEP, GLOW, EYE, BLUSH, STAR, MOON = "#5fc8e8", "#a8ecf6", "#2f6fa8", "#e8fdff", "#14304a", "#ff9ec4", "#ffe98a", "#ffd257"
# chuong sua
p.box("body", (0, 14.5, 0), (10, 4, 10), BELL)
p.box("body", (0, 17.2, 0), (8, 1.6, 8), BELL)
p.box("body", (0, 18.5, 0), (5, 1.2, 5), RIM)
p.box("body", (0, 12.1, 0), (11, 1, 11), RIM)
p.box("body", (0, 11.3, 0), (7, 0.8, 7), DEEP)
for dx, dz, w in ((-2.5, -1, 1.4), (2, 1.5, 1.8), (1, -2.5, 1)):
    p.box("body", (dx, 18.1, dz), (w, 0.3, w), GLOW)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 2.2, 14.4, -5.1), "body")
    p.box(f"eye_{n}", (s * 2.2, 14.4, -5.1), (1.5, 2, 0.3), EYE)
    p.box(f"eye_{n}", (s * 1.9, 15, -5.3), (0.55, 0.55, 0.2), GLOW)
    p.box("body", (s * 3.7, 13.4, -5.1), (1.2, 0.6, 0.2), BLUSH)
p.box("body", (0, 13.2, -5.1), (1, 0.6, 0.2), DEEP)
# trang khuyet tren dau
m = p.bone("float0", (0, 22, 0), "body")
for i in range(7):
    a = math.radians(70 + i * 35)
    w = (0.7, 1.1, 1.5, 1.7, 1.5, 1.1, 0.7)[i]
    p.box(m, (2.2 * math.cos(a), 22 + 2.2 * S(a), 0), (w, w, 0.8), MOON, (0, 0, 70 + i * 35))
# sau xuc tu, moi cai 4 dot noi tiep
for i in range(6):
    a = TAU * i / 6 + 0.5
    x, z = 3.6 * math.cos(a), 3.6 * S(a)
    parent = "body"
    for j in range(4):
        name = f"tent{i}_{j}"
        y = 11.2 - 2 * j
        p.bone(name, (x, y, z), parent)
        w = 1.3 - 0.22 * j
        p.box(name, (x, y - 1, z), (w, 2.1, w), (BELL, RIM, RIM, GLOW)[j])
        parent = name
# sao nho quay quanh
p.bone("spin", (0, 12, 0), "root")
for i in range(3):
    a = TAU * i / 3
    c = (9.5 * math.cos(a), 10 + 3 * i, 9.5 * S(a))
    p.box("spin", c, (1.8, 0.5, 0.5), STAR)
    p.box("spin", c, (0.5, 1.8, 0.5), STAR)
    p.box("spin", c, (0.8, 0.8, 0.8), GLOW)

# chuong co bop de boi, xuc tu gon song theo sau
for anim, beats, amp in (("idle", 3, 1), ("fly", 2, 1.4), ("happy", 3, 1.6), ("greet", 3, 1.2), ("sleep", 1, 0.5)):
    p.animate(anim, "body", "scale", lambda k, n=beats, a=amp: (1 + 0.07 * a * S(TAU * n * k), 1 - 0.09 * a * S(TAU * n * k), 1 + 0.07 * a * S(TAU * n * k)))
    for i in range(6):
        t = TAU * i / 6 + 0.5
        for j in range(4):
            def curl(k, n=beats, a=amp, j=j, t=t, anim=anim):
                flare = 14 * a * S(TAU * n * k - 0.9 * j) + (-10 if anim == "happy" else 0)
                trail = -20 if anim == "fly" else 0
                return (flare * S(t) + trail, 0, -flare * math.cos(t))
            p.animate(anim, f"tent{i}_{j}", "rotation", curl)
p.animate("greet", "tent3_0", "rotation", lambda k: (-70 * S(math.pi * k), 0, 30 * S(TAU * 3 * k) * S(math.pi * k)))
p.spawn_style, p.despawn_style = "bloom", "assemble"
p.save()

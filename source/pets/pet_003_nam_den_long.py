import math
from petkit import Pet, S, TAU

p = Pet(3, "nam_den_long", "Nam Den Long", "thuc vat", "Nam mu do dom sang, xach den long, co bao tu bay")
CAP, DEEP, DOT, STEM, SHADE, EYE, BLUSH, IRON, LIGHT, LEAF = (
    "#c93a4e", "#8e2338", "#fff1c9", "#f3dfc0", "#c9a98a", "#2a1a22", "#f08a8a", "#3b3340", "#ffd45e", "#5c9e4a")
# than nam va mat
p.box("body", (0, 9, 0), (7, 7, 6), STEM)
p.box("body", (0, 5.2, 0), (5.6, 0.9, 5), SHADE)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.7, 9.8, -3.1), "body")
    p.box(f"eye_{n}", (s * 1.7, 9.8, -3.1), (1.3, 1.9, 0.3), EYE)
    p.box(f"eye_{n}", (s * 1.45, 10.3, -3.3), (0.5, 0.5, 0.2), DOT)
    p.box("body", (s * 2.8, 8.4, -3.05), (1.2, 0.7, 0.2), BLUSH)
    leg = p.bone(f"leg_{n}", (s * 1.6, 5.4, 0), "body")
    p.box(leg, (s * 1.6, 3.9, 0), (2, 2.6, 2.2), STEM)
    p.box(leg, (s * 1.6, 2.6, -0.4), (2.4, 1.2, 3), LEAF)
p.box("body", (0, 8.1, -3.1), (1.2, 0.6, 0.2), DEEP)
# mu nam (xuong head)
p.bone("head", (0, 12.5, 0), "body")
p.box("head", (0, 13, 0), (13, 1.4, 12), DEEP)
p.box("head", (0, 14.7, 0), (12, 2.4, 11), CAP)
p.box("head", (0, 16.8, 0), (9.6, 2, 8.8), CAP)
p.box("head", (0, 18.3, 0), (6, 1.2, 5.6), CAP)
for c, size in (((-3, 15, -5.55), (2.4, 1.8, 0.3)), ((3.6, 14.4, -5.55), (1.4, 1.3, 0.3)), ((1, 18.95, -1), (2.4, 0.3, 2.2)),
                ((-3.6, 17.85, 1.6), (1.8, 0.3, 1.8)), ((6.05, 15, 1), (0.3, 1.8, 2.2)), ((-6.05, 14.6, -2), (0.3, 1.5, 1.6)),
                ((2, 15, 5.55), (2.2, 1.8, 0.3))):
    p.box("head", c, size, DOT)
# mam la tren mu
p.bone("anten", (0, 19, 0), "head")
p.box("anten", (0, 20.2, 0), (0.6, 2.6, 0.6), LEAF)
p.box("anten", (1.3, 21.5, 0), (2.4, 0.5, 1.6), LEAF, (0, 0, 22.5))
p.box("anten", (-1.1, 21.1, 0), (2, 0.5, 1.4), LEAF, (0, 0, -22.5))
# tay, tay phai xach den long
for s, n in ((1, "l"), (-1, "r")):
    a = p.bone(f"arm_{n}", (s * 3.6, 10, 0), "body")
    p.box(a, (s * 4.2, 8.6, -0.3), (1.3, 3.2, 1.5), STEM)
lan = p.bone("lantern", (-4.4, 7.2, -0.6), "arm_r")
p.box(lan, (-4.4, 6.4, -0.8), (0.4, 1.6, 0.4), IRON)
p.box(lan, (-4.4, 5.4, -0.8), (3, 0.7, 3), IRON)
p.box(lan, (-4.4, 3.8, -0.8), (2.4, 2.6, 2.4), LIGHT)
p.box(lan, (-4.4, 2.3, -0.8), (3, 0.6, 3), IRON)
for dx in (-1.25, 1.25):
    for dz in (-1.25, 1.25):
        p.box(lan, (-4.4 + dx, 3.8, -0.8 + dz), (0.35, 2.6, 0.35), IRON)
# bao tu bay quanh
p.bone("spin", (0, 12, 0), "root")
spores = []
for i in range(5):
    a = TAU * i / 5 + 0.3
    f = p.bone(f"float{i}", (9.5 * math.cos(a), 8 + 2.4 * i, 9.5 * S(a)), "spin")
    p.box(f, (9.5 * math.cos(a), 8 + 2.4 * i, 9.5 * S(a)), (0.9, 0.9, 0.9), LIGHT if i % 2 else DOT, (45, 45, 0))
    spores.append(f)

# moi animation mot dieu rieng: den long dung dua, mu nhun, bao tu toa ra
for anim, hops in (("idle", 2), ("fly", 2), ("happy", 4), ("greet", 3), ("sleep", 1)):
    amp = 0.35 if anim == "sleep" else 1
    p.animate(anim, "lantern", "rotation", lambda k, a=amp: (14 * a * S(TAU * 2 * k), 0, 18 * a * S(TAU * k)))
    p.animate(anim, "head", "scale", lambda k, n=hops, a=amp: (1 + 0.06 * a * S(TAU * n * k), 1 - 0.08 * a * S(TAU * n * k), 1 + 0.06 * a * S(TAU * n * k)))
p.animate("greet", "arm_r", "rotation", lambda k: (0, 0, -14))
p.animate("greet", "arm_l", "rotation", lambda k: (0, 0, 110 * S(math.pi * k) + 22 * S(TAU * 3 * k) * S(math.pi * k)))
p.animate("happy", "arm_r", "rotation", lambda k: (0, 0, -(14 + 70 * S(math.pi * k))))
for i, f in enumerate(spores):
    p.animate("happy", f, "position", lambda k, i=i: (4 * S(math.pi * k) * math.cos(TAU * i / 5 + 0.3), 3 * S(math.pi * k), 4 * S(math.pi * k) * S(TAU * i / 5 + 0.3)))
p.spawn_style, p.despawn_style = "rise", "rise"
p.save()

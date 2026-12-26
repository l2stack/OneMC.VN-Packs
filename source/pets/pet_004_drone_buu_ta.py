import math
from petkit import Pet, S, TAU

p = Pet(4, "drone_buu_ta", "Drone Buu Ta", "may moc", "Drone tron mat man hinh, bon canh quat, ang-ten, xach goi qua")
SHELL, TRIM, DARK, SCREEN, LED, BOX, TAPE = "#e8edf2", "#3f8fd2", "#2b313c", "#132232", "#5ff2e0", "#b9854f", "#e8534a"
# than
p.box("body", (0, 13, 0), (8, 6, 7), SHELL)
p.box("body", (0, 16.4, 0), (6.4, 0.9, 5.6), TRIM)
p.box("body", (0, 9.7, 0), (6, 0.8, 5), DARK)
p.box("body", (0, 13, -3.7), (6.8, 4.4, 0.5), SCREEN)
for s, n in ((1, "l"), (-1, "r")):
    p.bone(f"eye_{n}", (s * 1.6, 13.4, -4.1), "body")
    p.box(f"eye_{n}", (s * 1.6, 13.4, -4.1), (1.3, 1.8, 0.3), LED)
    p.box("body", (s * 4.25, 13, 0), (0.6, 2.6, 2.6), TRIM)
p.box("body", (0, 11.6, -4.05), (1.6, 0.4, 0.2), LED)
# bon canh tay quat
for i, (dx, dz) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
    x, z = dx * 7, dz * 5.5
    p.box("body", (dx * 5.2, 14.6, dz * 4), (4.6, 0.9, 0.9), DARK, (0, -dx * dz * 40, 0))
    p.box("body", (x, 15.2, z), (1.8, 1.8, 1.8), TRIM)
    r = p.bone(f"spin{i}", (x, 16.6, z), "body")
    p.box(r, (x, 16.3, z), (0.6, 0.8, 0.6), DARK)
    p.box(r, (x, 16.8, z), (6, 0.25, 0.9), DARK)
    p.box(r, (x, 16.8, z), (0.9, 0.25, 6), SHELL)
# ang-ten
p.bone("anten", (0, 16.8, 0), "body")
p.box("anten", (0, 18.4, 0), (0.45, 3.2, 0.45), DARK)
p.box("anten", (0, 20.4, 0), (1.3, 1.3, 1.3), TAPE, (45, 45, 0))
# goi qua treo duoi
g = p.bone("parcel", (0, 9.4, 0), "body")
for dx in (-1.8, 1.8):
    p.box(g, (dx, 8.2, 0), (0.35, 2.8, 0.35), DARK)
p.box(g, (0, 5, 0), (5.4, 4, 4.6), BOX)
p.box(g, (0, 5, 0), (1, 4.2, 4.8), TAPE)
p.box(g, (0, 7.05, 0), (5.6, 0.3, 1), TAPE)
p.box(g, (0, 7.6, 0), (2, 0.8, 0.8), TAPE, (0, 45, 0))
# canh quat quay nhanh, goi dung dua
for anim, turns in (("idle", 4), ("fly", 1), ("happy", 2), ("greet", 2), ("sleep", 2)):
    for i in range(4):
        p.animate(anim, f"spin{i}", "rotation", lambda k, t=turns, d=1 if i % 3 == 0 else -1: (0, d * 360 * t * k, 0))
    a = {"fly": 1.6, "happy": 2.2, "sleep": 0.3}.get(anim, 1)
    p.animate(anim, "parcel", "rotation", lambda k, a=a: (10 * a * S(TAU * k), 0, 7 * a * S(TAU * 2 * k)))
p.animate("greet", "body", "rotation", lambda k: (0, 0, 16 * S(TAU * 2 * k) * S(math.pi * k)))
p.animate("happy", "parcel", "position", lambda k: (0, -1.6 * S(math.pi * k) * abs(S(TAU * 3 * k)), 0))
p.spawn_style, p.despawn_style = "drop", "comet"
p.save()

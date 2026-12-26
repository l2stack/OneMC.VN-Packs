from petkit import Pet, S, TAU
import math

p = Pet(1, "loi_tinh_van", "Loi Tinh Van", "loi nang luong", "Loi pha le tim hai vong quay, 6 manh giap, mot mat")
SHELL, EDGE, CORE, GLOW, WHITE = "#2b2448", "#6a55b0", "#9d6bff", "#d9b8ff", "#f6efff"
p.bone("core", (0, 12, 0), "body")
p.box("core", (0, 12, 0), (6, 6, 6), CORE)
p.box("core", (0, 12, 0), (7, 3, 3), GLOW)
p.box("core", (0, 12, 0), (3, 7, 3), GLOW)
p.box("core", (0, 12, 0), (3, 3, 7), SHELL)
p.bone("eye", (0, 12, -3.8), "core")  # con cua loi: khong bao gio roi khoi mat loi
p.box("eye", (0, 12, -3.8), (2.6, 2.6, 0.5), WHITE)
p.box("eye", (0, 12, -4.15), (1.1, 1.9, 0.3), SHELL)
for i, (dx, dy) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
    b = p.bone(f"float{i}", (dx * 4.6, 12 + dy * 4.6, -1), "body")
    p.box(b, (dx * 4.4, 12 + dy * 4.4, -1), (3.2, 3.2, 2), SHELL, (0, 0, 45))
    p.box(b, (dx * 5.1, 12 + dy * 5.1, -2.1), (1.4, 1.4, 0.4), EDGE, (0, 0, 45))
for name, radius, n, col, size in (("ring_a", 10, 24, EDGE, 1.1), ("ring_b", 13, 16, GLOW, 0.7)):
    p.bone(name, (0, 12, 1.5), "body")
    for i in range(n):
        if name == "ring_a" and i % 6 == 5:
            continue
        a = TAU * i / n
        p.box(name, (radius * math.cos(a), 12 + radius * S(a), 1.5), (size, 2.4 if name == "ring_a" else size, size),
              col, (0, 0, math.degrees(a)))
p.bone("spin", (0, 12, 0), "root")
for i in range(3):
    a = TAU * i / 3
    c = (9 * math.cos(a), 5 + i, 9 * S(a))
    p.box("spin", c, (1.3, 2.6, 1.3), CORE, (0, 45, 0))
    p.box("spin", (c[0], c[1] + 1.8, c[2]), (0.7, 0.7, 0.7), WHITE, (45, 0, 45))

bell = lambda k: S(math.pi * k)
beat = lambda k, n: max(0, S(TAU * n * k)) ** 6  # nhip tim
# (so nhip, do phong, do bung giap, nghieng vong X, nghieng vong Y)
MOOD = {"idle": (4, 0.14, 1.6, 34, 26), "fly": (3, 0.12, 0.6, 62, 10), "happy": (6, 0.24, 4.5, 75, 70),
        "greet": (5, 0.18, 3.2, 45, 50), "sleep": (1, 0.07, -1.0, 80, 4)}
for anim, (n, grow, burst, tx, ty) in MOOD.items():
    p.animate(anim, "core", "scale", lambda k, n=n, g=grow: (1 + g * beat(k, n),) * 3)
    p.animate(anim, "core", "rotation", lambda k, anim=anim: (0, 0, 0) if anim == "sleep" else
              (0, 360 * k * k * (3 - 2 * k) if anim == "happy" else 14 * S(TAU * k), 8 * S(TAU * 2 * k)))
    # hai vong lat ba chieu nhu con quay hoi chuyen
    spd = 0 if anim == "sleep" else 2 if anim == "happy" else 1
    p.animate(anim, "ring_a", "rotation", lambda k, tx=tx, ty=ty, s=spd: (tx * S(TAU * k), ty * S(TAU * k + 1.6), 360 * s * k))
    p.animate(anim, "ring_b", "rotation", lambda k, tx=tx, ty=ty, s=spd: (-ty * S(TAU * k + 2), tx * S(TAU * k + 0.7), -360 * s * k))
    # mat lia nhin quanh
    if anim != "sleep":
        p.animate(anim, "eye", "position", lambda k: (0.45 * S(TAU * k), 0.3 * S(TAU * 2 * k), 0))
    # bon manh giap bung ra, co vao lech nhip va tu xoay
    for i, (dx, dy) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
        def out(k, i=i, n=n, b=burst, anim=anim):
            if anim in ("happy", "greet"):
                return b * bell(k) ** 2
            return b * (0.5 + 0.5 * S(TAU * k * (1 if anim == "sleep" else 2) + i * 1.57)) if b > 0 else b
        p.animate(anim, f"float{i}", "position", lambda k, out=out, dx=dx, dy=dy: (dx * out(k), dy * out(k), 0))
        p.animate(anim, f"float{i}", "rotation", lambda k, i=i, anim=anim: (0, 0, 360 * k * k * (3 - 2 * k) if anim == "happy"
                  else 0 if anim == "sleep" else 22 * S(TAU * 2 * k + i * 1.57)))
    p.animate(anim, "spin", "position", lambda k, anim=anim: (0, 6 * bell(k) if anim == "happy" else 1.2 * S(TAU * 2 * k), 0))
p.spawn_style, p.despawn_style = "assemble", "glitch"
p.save()

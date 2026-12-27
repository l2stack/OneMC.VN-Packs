"""Lam nhe RAM client cho may 2 GB, dung chung cho pet (make_pets_pack.py) va tinh linh (make_pet_part.py).

Client 1.21.4+: khoi cung nhip duoc gom thanh "phan"; moi phan chi nuong 1 lan cho moi the dung, moi frame la
minecraft:composite ghep cac phan. Client cu (overrides) khong ghep duoc nen dung model nguyen khoi it the dung hon.
CMD giu nguyen; CMD lien nhau ra cung mot hinh chi ghi 1 moc.
"""
import json
import math

# cu `step` frame lien nhau dung chung 1 the dung (orbit dung lai fly, hover dung lai idle)
STEP = {"idle": 4, "fly": 2, "happy": 2, "greet": 3, "sleep": 8, "spawn": 2, "despawn": 3,
        "idle_to_sleep": 6, "sleep_to_idle": 6}
LEGACY_STEP = {"idle": 8, "fly": 2, "happy": 4, "greet": 5, "sleep": 16, "spawn": 3, "despawn": 4,
               "idle_to_sleep": 12, "sleep_to_idle": 12, "attack": 2}
ROOT_STEP = 1.2  # nhun than lam tron ve buoc nay de cac phan dung yen trung nhau giua cac frame
PARTS = 4
EMPTY = {"from": [8, 8, 8], "to": [8, 8, 8], "faces": {"north": {"uv": [0, 0, 0, 0], "texture": "#0"}}}


def source(name, i, step, length):
    """Frame i cua animation `name` hien the dung nao: (animation goc, chi so frame goc)."""
    n, loop, seconds = length[name]
    if name == "orbit_player":  # dung lai nhip bay
        m, _, period = length["fly"]
        return source("fly", int(i * seconds / n / period * m) % m, step, length)
    if name == "hover":  # dung lai nhip dung cho
        return source("idle", int(i * length["idle"][0] / n), step, length)
    if "_to_" in name and name not in step:  # chuyen canh ngan: nua dau giu the cu, nua sau sang the moi
        a, b = name.split("_to_")
        pick = a if i < n / 2 else b
        return source({"orbit": "orbit_player"}.get(pick, pick), 0, step, length)
    k = step.get(name, 1)
    if not loop and i == n - 1:  # frame cuoi giu dung
        return name, i
    return name, i // k * k


DIR = {"west": (0, -1), "east": (0, 1), "down": (1, -1), "up": (1, 1), "north": (2, -1), "south": (2, 1)}


def _shift(a, b):
    """Do doi de dua khoi a vao he toa do cua khoi b; None neu hai khoi xoay khac nhau."""
    ra, rb = a.get("rotation"), b.get("rotation")
    if not ra and not rb:
        return (0, 0, 0)
    if not ra or not rb or ra["axis"] != rb["axis"] or ra["angle"] != rb["angle"]:
        return None
    d = [ra["origin"][i] - rb["origin"][i] for i in range(3)]
    k = "xyz".index(ra["axis"])
    u, v = (k + 1) % 3, (k + 2) % 3
    c, s = math.cos(math.radians(-ra["angle"])), math.sin(math.radians(-ra["angle"]))
    turned = list(d)
    turned[u], turned[v] = c * d[u] - s * d[v], s * d[u] + c * d[v]
    return tuple(turned[i] - d[i] for i in range(3))


def cull(els, solid):
    """els: khoi cua mot the dung; solid[i]: khoi i duc. Tra ve tap ten mat con nhin thay cua tung khoi."""
    blockers = [(i, b) for i, b in enumerate(els) if solid[i]]
    out = []
    for i, a in enumerate(els):
        near = []
        for j, b in blockers:
            if j != i:
                shift = _shift(a, b)
                if shift is not None:
                    near.append((b, shift))
        keep = set()
        for name in a["faces"]:
            axis, sign = DIR[name]
            plane = a["to" if sign > 0 else "from"][axis] + sign * 0.002
            for b, shift in near:
                if not b["from"][axis] <= plane + shift[axis] <= b["to"][axis]:
                    continue
                if all(b["from"][k] - 0.002 <= a["from"][k] + shift[k] and a["to"][k] + shift[k] <= b["to"][k] + 0.002
                       for k in range(3) if k != axis):
                    break
            else:
                keep.add(name)
        out.append(keep)
    return out


def _strip(el, keep):
    return {**el, "faces": {n: f for n, f in el["faces"].items() if n in keep}}


def _cost(pattern, faces):
    return len({v for v in pattern if v >= 0}) * faces


def _join(a, b):
    ids = {}
    pattern = tuple(-1 if x < 0 and y < 0 else ids.setdefault((x, y), len(ids)) for x, y in zip(a[0], b[0]))
    return pattern, a[1] + b[1], a[2] + b[2]


def split_parts(lists, limit=PARTS):
    """lists: cac the dung [(uid, khoi, duc)]. Tra ve, cho moi the dung, danh sach phan (moi phan = list khoi)."""
    n, order, ids, states, seen = len(lists), [], {}, {}, {}
    for i, items in enumerate(lists):
        visible = cull([el for _, el, _ in items], [s for _, _, s in items])
        for (uid, el, _), keep in zip(items, visible):
            if uid not in ids:
                ids[uid], states[uid] = [-1] * n, {}
                order.append(uid)
            ids[uid][i] = states[uid].setdefault(json.dumps(el, sort_keys=True), len(states[uid]))
            seen[uid, i] = (el, keep)
    groups = {}
    for uid in order:  # khoi doi the cung luc -> cung nhom
        groups.setdefault(tuple(ids[uid]), []).append(uid)
    parts = [(pattern, sum(max(len(seen[u, i][0]["faces"]) for i in range(n) if (u, i) in seen) for u in uids), uids)
             for pattern, uids in groups.items()]
    parts.sort(key=lambda t: -_cost(t[0], t[1]))

    def extra(a, b):
        j = _join(a, b)
        return _cost(j[0], j[1]) - _cost(a[0], a[1]) - _cost(b[0], b[1])

    kept = parts[:40]
    for part in parts[40:]:
        best = min(range(len(kept)), key=lambda x: extra(kept[x], part))
        kept[best] = _join(kept[best], part)
    while len(kept) > limit:
        _, a, b = min((extra(kept[a], kept[b]), a, b) for a in range(len(kept)) for b in range(a + 1, len(kept)))
        kept[a] = _join(kept[a], kept[b])
        del kept[b]
    rank = {uid: x for x, uid in enumerate(order)}
    out = [[] for _ in range(n)]
    for _, _, uids in sorted(kept, key=lambda t: min(rank[u] for u in t[2])):
        uids = sorted(uids, key=rank.get)
        keys = [tuple(ids[u][i] for u in uids) for i in range(n)]
        shown = {}  # the cua phan -> {uid: [khoi, mat thay duoc o it nhat mot frame dung the nay]}
        for i, key in enumerate(keys):
            entry = shown.setdefault(key, {})
            for u in uids:
                if (u, i) in seen:
                    entry.setdefault(u, [seen[u, i][0], set()])[1].update(seen[u, i][1])
        models = {key: [_strip(el, keep) for el, keep in entry.values() if keep] for key, entry in shown.items()}
        for i, key in enumerate(keys):
            if models[key]:
                out[i].append(models[key])
    return out


def emit(write, slug, textures, display, frames, legacy):
    """Ghi model cho 1 pet. frames/legacy: {ten: [(uid, khoi, duc)]} (cung mot list = cung the dung).

    Tra ve ({ten: item model 1.21.4+}, {ten: model nguyen khoi cho client cu}, so model phan, so model cu).
    """
    models = {}

    def model(els, name):
        body = {"textures": textures, "elements": els, "display": display}
        key = json.dumps(body, sort_keys=True)
        if key not in models:
            models[key] = f"onemc:item/pet/{name}"
            write(f"assets/onemc/models/item/pet/{name}.json", body)
        return models[key]

    lists = list({id(v): v for v in frames.values()}.values())
    index = {id(v): i for i, v in enumerate(lists)}
    defs = []
    for parts in split_parts(lists):
        nodes = [{"type": "minecraft:model", "model": model(els, f"{slug}_p{len(models)}")} for els in parts]
        defs.append({"type": "minecraft:empty"} if not nodes else nodes[0] if len(nodes) == 1
                    else {"type": "minecraft:composite", "models": nodes})
    new = {name: defs[index[id(v)]] for name, v in frames.items()}
    count, models = len(models), {}
    old, done = {}, {}
    for name, items in legacy.items():
        if id(items) not in done:
            visible = cull([el for _, el, _ in items], [s for _, _, s in items])
            els = [_strip(el, keep) for (_, el, _), keep in zip(items, visible) if keep]
            done[id(items)] = model(els or [EMPTY], name)
        old[name] = done[id(items)]
    return new, old, count, len(models)


def ranges(first_cmd, values):
    """[(cmd, gia tri)] chi giu moc noi gia tri doi (range_dispatch / overrides lay moc lon nhat <= CMD)."""
    out, last = [], None
    for offset, value in enumerate(values):
        if value != last:
            out.append((first_cmd + offset, value))
            last = value
    return out

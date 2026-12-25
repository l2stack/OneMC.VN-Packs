#!/usr/bin/env python3
"""Gộp các pack thành phần (parts/<Tên>/) thành MỘT pack duy nhất packs/<name>/ theo merge.json.

  python3 scripts/merge.py          dựng packs/<name>/ và ghi packs/<name>.sha1 (chạy sau mỗi lần đổi một part)
  python3 scripts/merge.py --check  kiểm packs/<name>/ và .sha1 đúng bằng kết quả gộp (check.py cũng chạy bước này)
  python3 scripts/merge.py --list   liệt kê part, số file, dung lượng

Quy tắc gộp (lỗi dừng ngay, không đoán):
  - file chỉ có ở một part -> chép nguyên; file trùng đường dẫn ở nhiều part -> phải GIỐNG HỆT từng byte
    (shader shine_*, lang, ô sáng của rương), riêng assets/minecraft/lang/*.json gộp theo khoá, khoá trùng phải cùng giá trị;
  - pack.mcmeta: pack_format/supported_formats/min_format/max_format của mọi part phải giống nhau, overlays gộp theo
    directory (cùng thư mục phải cùng khai báo); description lấy từ merge.json;
  - pack.png lấy từ part "icon" trong merge.json;
  - font/âm thanh/ảnh của từng module nằm ở namespace riêng (assets/taixiu, assets/jackpot, ...) nên không đụng nhau.
Thêm module mới: đặt pack đã dựng của nó vào parts/<Tên>/, thêm tên vào "parts" của merge.json, chạy lại script này.
"""
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_zip  # noqa: E402

LANG = "assets/minecraft/lang/"


def manifest():
    data = json.loads((ROOT / "merge.json").read_text(encoding="utf-8"))
    for key in ("name", "description", "icon", "parts"):
        if key not in data:
            raise SystemExit(f"merge.json thiếu '{key}'")
    if data["icon"] not in data["parts"] or len(set(data["parts"])) != len(data["parts"]):
        raise SystemExit("merge.json: 'icon' phải là một part, 'parts' không được trùng")
    return data


def read_part(name):
    root = ROOT / "parts" / name
    if not (root / "pack.mcmeta").is_file():
        raise SystemExit(f"parts/{name}/pack.mcmeta không tồn tại")
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def merge_mcmeta(metas, description):
    first = metas[0][1]
    for name, meta in metas[1:]:
        for key in ("pack_format", "supported_formats", "min_format", "max_format"):
            if meta["pack"].get(key) != first["pack"].get(key):
                raise SystemExit(f"pack.mcmeta: '{key}' của part {name} khác part {metas[0][0]} - thống nhất trước khi gộp")
    entries = {}
    for name, meta in metas:
        for entry in meta.get("overlays", {}).get("entries", []):
            old = entries.setdefault(entry["directory"], entry)
            if old != entry:
                raise SystemExit(f"pack.mcmeta: overlay {entry['directory']} khai báo khác nhau giữa các part (part {name})")
    out = {"pack": {**first["pack"], "description": description}}
    if entries:
        out["overlays"] = {"entries": list(entries.values())}
    return (json.dumps(out, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def merge_lang(path, blobs):
    merged = {}
    for part, blob in blobs:
        for key, value in json.loads(blob).items():
            if merged.setdefault(key, value) != value:
                raise SystemExit(f"{path}: khoá '{key}' khác giá trị giữa các part (part {part})")
    return (json.dumps(merged, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def merged_files(config):
    parts = {name: read_part(name) for name in config["parts"]}
    result = {}
    metas = [(name, json.loads(files["pack.mcmeta"])) for name, files in parts.items()]
    result["pack.mcmeta"] = merge_mcmeta(metas, config["description"])
    icon = parts[config["icon"]].get("pack.png")
    if icon is None:
        raise SystemExit(f"parts/{config['icon']}/pack.png không tồn tại")
    result["pack.png"] = icon
    paths = sorted({p for files in parts.values() for p in files} - {"pack.mcmeta", "pack.png"})
    for path in paths:
        blobs = [(name, files[path]) for name, files in parts.items() if path in files]
        if len({blob for _, blob in blobs}) == 1:
            result[path] = blobs[0][1]
        elif path.startswith(LANG) and path.endswith(".json"):
            result[path] = merge_lang(path, blobs)
        else:
            raise SystemExit(f"xung đột: {path} khác nhau giữa các part {[n for n, _ in blobs]} - đổi tên hoặc thống nhất nội dung")
    return result


def write_tree(files, target):
    if target.exists():
        shutil.rmtree(target)
    for path, blob in files.items():
        out = target / path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(blob)


def sha1_of(name):
    return make_zip.build(name, ROOT / "dist")[1]


def build(config):
    name = config["name"]
    write_tree(merged_files(config), ROOT / "packs" / name)
    digest = sha1_of(name)
    (ROOT / "packs" / f"{name}.sha1").write_text(f"{digest}  {name}-pack.zip\n")
    print(f"{digest}  {name}-pack.zip")


def check(config):
    """Trả danh sách lỗi (rỗng = packs/<name> đúng bằng kết quả gộp)."""
    name = config["name"]
    expected = merged_files(config)
    target = ROOT / "packs" / name
    actual = {p.relative_to(target).as_posix(): p.read_bytes() for p in target.rglob("*") if p.is_file()} if target.is_dir() else {}
    errors = [f"packs/{name}/{p}: thiếu hoặc khác kết quả gộp từ parts/ - chạy python3 scripts/merge.py"
              for p in sorted(expected) if actual.get(p) != expected[p]]
    errors += [f"packs/{name}/{p}: không thuộc part nào - chạy python3 scripts/merge.py" for p in sorted(set(actual) - set(expected))]
    return errors


def main():
    config = manifest()
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--list":
        for part in config["parts"]:
            files = read_part(part)
            print(f"{part}: {len(files)} file, {sum(len(b) for b in files.values()) / 1e6:.1f} MB")
    elif mode == "--check":
        errors = check(config)
        sha = ROOT / "packs" / f"{config['name']}.sha1"
        if not errors:
            digest = sha1_of(config["name"])
            if not sha.is_file() or sha.read_text().split()[0] != digest:
                errors.append(f"packs/{config['name']}.sha1 khác sha1 zip tái lập {digest} - chạy python3 scripts/merge.py")
        if errors:
            raise SystemExit("\n".join(errors))
        print("merge OK")
    elif mode == "":
        build(config)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()

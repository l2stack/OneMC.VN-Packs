#!/usr/bin/env python3
"""Kiểm tra mọi pack trong packs/ (chỉ dùng thư viện chuẩn). Chạy tay trước khi phát hành: python3 scripts/check.py

Với mỗi packs/<Tên>/:
  - pack.mcmeta hợp lệ, có pack_format cũ + supported_formats khớp min_format/max_format;
  - mỗi overlay khai báo đủ formats + min_format + max_format, thư mục tồn tại, chỉ chứa shader;
  - mọi .json phân tích được, .png đúng chữ ký, .ogg đúng chữ ký, không file lạ/symlink/tên chứa ':';
  - có file giấy phép của bên thứ ba;
  - zip tái lập được có sha1 đúng bằng packs/<Tên>.sha1 (đổi pack thì PHẢI cập nhật file .sha1).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_zip  # noqa: E402
import merge  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MAX_FILE = 5 * 1024 * 1024
PNG = b"\x89PNG\r\n\x1a\n"
errors = []


def fail(pack, message):
    errors.append(f"[{pack}] {message}")


def major(value):
    return value[0] if isinstance(value, list) else value


def check_mcmeta(name, root):
    try:
        meta = json.loads((root / "pack.mcmeta").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return fail(name, f"pack.mcmeta lỗi: {error}")
    pack = meta.get("pack", {})
    if not isinstance(pack.get("pack_format"), int):
        fail(name, "thiếu pack_format (client cũ coi pack là hỏng)")
    supported, low, high = pack.get("supported_formats"), pack.get("min_format"), pack.get("max_format")
    if low is None or high is None:
        fail(name, "thiếu min_format/max_format")
    elif supported and (supported.get("min_inclusive") != major(low) or supported.get("max_inclusive") != major(high)):
        fail(name, "supported_formats phải khớp major của min_format/max_format")
    elif supported and not supported["min_inclusive"] <= pack.get("pack_format", -1) <= supported["max_inclusive"]:
        fail(name, "pack_format nằm ngoài supported_formats")
    seen = set()
    for entry in meta.get("overlays", {}).get("entries", []):
        directory = entry.get("directory", "")
        if not re.fullmatch(r"[-_a-zA-Z0-9.]+", directory) or directory in seen:
            fail(name, f"overlay tên sai/trùng: {directory!r}")
        seen.add(directory)
        for key in ("formats", "min_format", "max_format"):
            if key not in entry:
                fail(name, f"overlay {directory}: thiếu {key}")
        shaders = root / directory / "assets" / "minecraft" / "shaders"
        if not shaders.is_dir():
            fail(name, f"overlay {directory}: không có assets/minecraft/shaders")
        for path in (root / directory).rglob("*"):
            if path.is_file() and path.suffix not in (".vsh", ".fsh", ".json", ".glsl"):
                fail(name, f"overlay {directory}: file lạ {path.relative_to(root)}")
    top = {p.name for p in root.iterdir() if p.is_dir()}
    for orphan in sorted(d for d in top if d.startswith("shine_") and d not in seen):
        fail(name, f"thư mục overlay {orphan} không được khai báo trong pack.mcmeta")


def check_files(name, root):
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if path.is_symlink():
            fail(name, f"symlink không được phép: {relative}")
        elif path.is_file():
            if ":" in path.name or path.name.startswith("."):
                fail(name, f"tên file không hợp lệ: {relative}")
            size = path.stat().st_size
            if size == 0 or size > MAX_FILE:
                fail(name, f"{relative}: kích thước bất thường ({size} byte)")
            head = path.read_bytes()[:8]
            if path.suffix == ".png" and head != PNG:
                fail(name, f"{relative}: không phải PNG")
            elif path.suffix == ".ogg" and head[:4] != b"OggS":
                fail(name, f"{relative}: không phải OGG")
            elif path.suffix in (".json", ".mcmeta"):
                try:
                    json.loads(path.read_text(encoding="utf-8"))
                except ValueError as error:
                    fail(name, f"{relative}: JSON lỗi ({error})")
    if not any(root.glob("*LICENSE*")):
        fail(name, "thiếu file giấy phép của bên thứ ba (*LICENSE*) trong gốc pack")


def check_zip(name, root):
    expected = (ROOT / "packs" / f"{name}.sha1")
    if not expected.is_file():
        return fail(name, f"thiếu packs/{name}.sha1")
    _, digest = make_zip.build(name, ROOT / "dist")
    if expected.read_text().split()[0] != digest:
        fail(name, f"sha1 zip tái lập {digest} khác packs/{name}.sha1 - cập nhật file .sha1 (và CHANGELOG) khi đổi pack")


def main():
    packs = sorted(p for p in (ROOT / "packs").iterdir() if p.is_dir())
    if not packs:
        raise SystemExit("không có pack nào trong packs/")
    errors.extend(merge.check(merge.manifest()))  # packs/<name> phải đúng bằng kết quả gộp parts/
    for root in packs:
        check_mcmeta(root.name, root)
        check_files(root.name, root)
        check_zip(root.name, root)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"check OK ({len(packs)} pack)")


if __name__ == "__main__":
    main()

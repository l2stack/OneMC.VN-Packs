#!/usr/bin/env python3
"""Đóng gói packs/<tên>/ thành zip TÁI LẬP ĐƯỢC (cùng nội dung -> cùng sha1).

Dùng: python3 scripts/make_zip.py TaiXiu [thư-mục-đầu-ra]   -> in "<sha1>  <tên>-pack.zip"
Quy ước cố định: file sắp theo đường dẫn, mốc thời gian 1980-01-01, quyền 0644, deflate mức 9, pack.mcmeta ở gốc zip.
"""
import hashlib
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent.parent


def build(name, out_dir):
    source = ROOT / "packs" / name
    if not (source / "pack.mcmeta").is_file():
        raise SystemExit(f"packs/{name}/pack.mcmeta không tồn tại")
    target = Path(out_dir) / f"{name}-pack.zip"
    target.parent.mkdir(parents=True, exist_ok=True)
    files = sorted(p.relative_to(source) for p in source.rglob("*") if p.is_file())
    with ZipFile(target, "w") as archive:
        for relative in files:
            info = ZipInfo(relative.as_posix())
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, (source / relative).read_bytes(), ZIP_DEFLATED, 9)
    return target, hashlib.sha1(target.read_bytes()).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    path, digest = build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ROOT / "dist")
    print(f"{digest}  {path.name}")

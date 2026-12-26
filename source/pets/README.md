# Bo suu tap pet (144 con)

- `petkit.py`: bo khung (doc docstring dau file). Moi pet la `pet_NNN_slug.py`, chay tu thu muc nay.
- Ket qua: `models/pet_NNN_slug.bbmodel` (7 animation), `previews/pet_NNN_slug.png`, mot dong trong `PETS.md`.
- Chi tao o may: khong commit, khong release, khong dua vao resource pack neu chua duoc yeu cau.

## Quy tac thiet ke
- Khong trung voi bat ky dong nao trong `PETS.md` (ca y tuong lan hinh dang). Khong chep nhan vat co ban quyen.
- Luan phien loai: may moc, loi nang luong, con vat, sinh vat huyen thoai, thuc vat, do vat song, thuc an,
  thien the, nguyen to, tinh linh, sinh vat bien, con trung...
- Hinh khoi phai nhan ra ngay, co chi tiet (khoang 30-90 cube), bang mau 4-7 mau hai hoa.
- Co it nhat vai xuong dong theo vai tro (wing, spin, ring, float, tail, eye...).
- Xem anh preview truoc khi xong; sua neu khoi roi rac, lech, hoac kho nhan ra.
- Mat, mieng, phu kien tren be mat phai la xuong CON cua khoi mang no (vd eye con cua head/core); chuyen dong tinh tien cua chung <= 0.5.
- Dat `p.spawn_style, p.despawn_style` (assemble, drop, rise, comet, glitch, bloom) hop voi pet, doi kieu so voi vai con gan nhat.
- Du 17 animation nhu tinh linh (petkit tu sinh). Canh quat/xoay nhanh: moi frame toi da ~45 do.
- Dua vao pack: `make_pets_pack.py` (chi khi duoc yeu cau release).

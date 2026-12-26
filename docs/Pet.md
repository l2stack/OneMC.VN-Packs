# Pack Pet

Model pet đi theo người chơi (module BuffPet). Sáu pet nguyên bản của OneMC.VN: **tinh linh** (dưới đây) và 5 pet trong mục cuối.

- Nguồn: `source/tinhlinh/tinhlinh_01_v6.bbmodel` → `bake_frames.js` (chạy trong Blockbench, ghi `frames.json`, nén thành `frames.json.gz`) → `python source/tinhlinh/make_pet_part.py` → `parts/Pet/`.
- Bảng frame, CMD và nhịp của từng animation: [`source/tinhlinh/pet_frames.json`](../source/tinhlinh/pet_frames.json).
- 1.21.4+: `item_model` = `onemc:pet/tinhlinh` (nghỉ) hoặc `onemc:pet/tinhlinh_<anim>_<n>`; mọi bản: `amethyst_shard` + `custom_model_data` 7501 (nghỉ), 7502–7798 (frame).
- Animation chạy bằng cách module đổi model theo `frame_ticks`. Vị trí (bay vòng, lượn) do module di chuyển entity; model không chứa dịch chuyển gốc.
- Mặt ở -Z trong file model; với ItemDisplay đặt yaw = hướng muốn nhìn (không cộng 180).
- Model item Java chỉ xoay một trục theo bậc 22,5° nên chuyển động thô hơn bản Blockbench.
- Gợi ý scale 0.35–0.45.
- Cánh, hạt và chớp mắt là texture động (`tinhlinh_fx`, `tinhlinh_face` + `.mcmeta`): tự chạy trên mọi model, kể cả model nghỉ 7501.

## Pet khác (v2.8.0)

| id | Tên | CMD nghỉ |
|---|---|---|
| loi_tinh_van | Lõi Tinh Vân | 8000 |
| cao_lua | Cáo Lửa Ba Đuôi | 8400 |
| nam_den_long | Nấm Đèn Lồng | 8800 |
| drone_buu_ta | Drone Bưu Tá | 9200 |
| sua_sao_dem | Sứa Sao Đêm | 9600 |

- Cùng 17 animation và cách đổi frame như tinh linh; CMD từng frame: [`source/pets/pets_pack.json`](../source/pets/pets_pack.json).
- `item_model` = `onemc:pet/<id>` hoặc `onemc:pet/<id>_<anim>_<n>`.
- Dựng lại: `python source/tinhlinh/make_pet_part.py` rồi `python source/pets/make_pets_pack.py`.

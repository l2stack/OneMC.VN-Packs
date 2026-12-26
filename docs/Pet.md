# Pack Pet

Model pet đi theo người chơi (module BuffPet). Một pet: **tinh linh** (nhân vật nguyên bản của OneMC.VN).

- Nguồn: `source/tinhlinh/tinhlinh_01_v6.bbmodel` → `bake_frames.js` (chạy trong Blockbench, ghi `frames.json`, nén thành `frames.json.gz`) → `python source/tinhlinh/make_pet_part.py` → `parts/Pet/`.
- Bảng frame, CMD và nhịp của từng animation: [`source/tinhlinh/pet_frames.json`](../source/tinhlinh/pet_frames.json).
- 1.21.4+: `item_model` = `onemc:pet/tinhlinh` (nghỉ) hoặc `onemc:pet/tinhlinh_<anim>_<n>`; mọi bản: `amethyst_shard` + `custom_model_data` 7501 (nghỉ), 7502–7798 (frame).
- Animation chạy bằng cách module đổi model theo `frame_ticks`. Vị trí (bay vòng, lượn) do module di chuyển entity; model không chứa dịch chuyển gốc.
- Mặt ở -Z trong file model; với ItemDisplay đặt yaw = hướng muốn nhìn (không cộng 180).
- Model item Java chỉ xoay một trục theo bậc 22,5° nên chuyển động thô hơn bản Blockbench.
- Gợi ý scale 0.35–0.45.
- Cánh, hạt và chớp mắt là texture động (`tinhlinh_fx`, `tinhlinh_face` + `.mcmeta`): tự chạy trên mọi model, kể cả model nghỉ 7501.

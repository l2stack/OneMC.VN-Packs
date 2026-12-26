# Pack Pet

Model pet đi theo người chơi (module BuffPet). Hiện có một pet: **tinh linh** (nhân vật nguyên bản của OneMC.VN).

- Nguồn: `source/tinhlinh/tinhlinh_01_v6.bbmodel` → `python source/tinhlinh/make_pet_part.py` → `parts/Pet/`.
- 1.21.4+: `item_model` = `onemc:pet/tinhlinh`; hoặc `amethyst_shard` + `custom_model_data` 7501.
- 1.20.5 → 1.21.3: `amethyst_shard` + `custom_model_data` 7501.
- Model **tĩnh** (không có animation; chuyển động do module điều khiển). Mặt quay về -Z trong file model.
- Cao khoảng 37 pixel model (~2,3 block ở scale 1); gợi ý scale 0.35–0.45.

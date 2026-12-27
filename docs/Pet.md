# Pack Pet

Model pet đi theo người chơi (module BuffPet). Pet nguyên bản của OneMC.VN: **tinh linh** (dưới đây) và 54 pet trong mục cuối.

- Nguồn: `source/tinhlinh/tinhlinh_01_v6.bbmodel` → `bake_frames.js` (chạy trong Blockbench, ghi `frames.json`, nén thành `frames.json.gz`) → `python source/tinhlinh/make_pet_part.py` → `parts/Pet/`.
- Bảng frame, CMD và nhịp của từng animation: [`source/tinhlinh/pet_frames.json`](../source/tinhlinh/pet_frames.json).
- 1.21.4+: `item_model` = `onemc:pet/tinhlinh` (chỉ thế nghỉ); đổi frame ở mọi bản bằng `amethyst_shard` + `custom_model_data` 7501 (nghỉ), 7502–7798 (frame).
- Animation chạy bằng cách module đổi model theo `frame_ticks`. Vị trí (bay vòng, lượn) do module di chuyển entity; model không chứa dịch chuyển gốc.
- Mặt ở -Z trong file model; với ItemDisplay đặt yaw = hướng muốn nhìn (không cộng 180).
- Model item Java chỉ xoay một trục theo bậc 22,5° nên chuyển động thô hơn bản Blockbench.
- Gợi ý scale 0.35–0.45.
- Cánh, hạt và chớp mắt là texture động (`tinhlinh_fx`, `tinhlinh_face` + `.mcmeta`): tự chạy trên mọi model, kể cả model nghỉ 7501.

## Pet khác (54 con, v2.9.0)

### Thần thoại (7)

| id | Tên | CMD nghỉ |
|---|---|---|
| nguyet_than | Nguyet Than Lien Hoa | 11600 |
| thanh_giong | Thanh Giong | 30000 |
| phu_thuy | Phu Thuy Trang Khuyet | 36400 |
| au_co | Au Co | 40400 |
| lac_long_quan | Lac Long Quan | 40800 |
| than_tai | Than Tai | 48800 |
| tuyet_nu | Tuyet Nu Hoa Du | 49200 |

### Huyền thoại (11)

| id | Tên | CMD nghỉ |
|---|---|---|
| ky_lan_loi | Ky Lan Loi Dinh | 12000 |
| chu_tuoc | Chu Tuoc Xich Diem | 13600 |
| bach_ho | Bach Ho Kim Phong | 16400 |
| ca_chep_hoa_rong | Ca Chep Hoa Rong | 31200 |
| nghe | Nghe Than Canh Cong | 33600 |
| thien_ma | Thien Ma Cuc Quang | 36000 |
| khong_tuoc | Khong Tuoc Ngoc | 38400 |
| kim_o | Kim O Thai Duong | 49600 |
| lan_mua | Lan Mua Khai Xuan | 50400 |
| ca_voi | Ca Voi Dao May | 57600 |
| kim_quy | Kim Quy Ho Guom | 58000 |

### Sử thi (15)

| id | Tên | CMD nghỉ |
|---|---|---|
| loi_tinh_van | Loi Tinh Van | 8000 |
| cao_lua | Cao Lua Ba Duoi | 8400 |
| rong_bang | Rong Bang Con | 10400 |
| sach_phep | Sach Phep Biet Bay | 10800 |
| hanh_tinh | Tieu Hanh Tinh Vanh Dai | 11200 |
| dong_ho_cat | Dong Ho Cat Thoi Gian | 12400 |
| den_keo_quan | Den Keo Quan | 28000 |
| may_gap_thu | May Gap Thu | 29200 |
| khinh_khi_cau | Khinh Khi Cau Phieu Luu | 30800 |
| den_than | Den Than Tham Bay | 32400 |
| trong_dong | Trong Dong Linh | 35600 |
| may_game | May Game Thung | 51200 |
| tau_ngam | Tau Ngam Tham Hiem | 51600 |
| cau_tuyet | Qua Cau Tuyet | 52000 |
| dan_tranh | Dan Tranh Linh Am | 59200 |

### Thường (21)

| id | Tên | CMD nghỉ |
|---|---|---|
| nam_den_long | Nam Den Long | 8800 |
| drone_buu_ta | Drone Buu Ta | 9200 |
| sua_sao_dem | Sua Sao Dem | 9600 |
| tra_sua | Ly Tra Sua | 10000 |
| ech_la_sen | Ech La Sen | 12800 |
| oc_sen | Oc Sen Mang Nha | 13200 |
| banh_bao | Banh Bao Xung Tre | 15200 |
| meo_thung | Meo Tam The Thung Giay | 16000 |
| vit_phao | Vit Vang Phao Boi | 17200 |
| gau_truc | Gau Truc Om Truc | 19200 |
| canh_cut | Canh Cut Khan Len | 20000 |
| cun_shiba | Cun Shiba | 22000 |
| heo_dat | Heo Dat | 23200 |
| ca_noc | Ca Noc Phong | 27600 |
| tho_ca_rot | Tho Ca Rot | 32000 |
| axolotl | Axolotl Hong | 45200 |
| gau_truc_do | Gau Truc Do | 52800 |
| banh_chung | Banh Chung Tet | 54400 |
| dua_hau | Dua Hau Mat Lanh | 54800 |
| su_tu | Su Tu Con | 61600 |
| phin_ca_phe | Phin Ca Phe Sua | 63200 |

- 7 pet thần thoại có thêm `attack` (12 frame, chạy một lần, mỗi frame khoảng 1,45 tick, CMD nghỉ +298 … +309), bắt đầu và kết thúc ở thế `idle`. Chiêu bay theo hướng mặt pet.
- Cùng 17 animation và cách đổi frame như tinh linh; CMD từng frame: [`source/pets/pets_pack.json`](../source/pets/pets_pack.json).
- `item_model` = `onemc:pet/<id>` (thế nghỉ); frame đổi bằng `custom_model_data`.
- Dựng lại: `python source/tinhlinh/make_pet_part.py` rồi `python source/pets/make_pets_pack.py`.
- Để máy 2 GB chạy được (`source/pets/compose.py`, v2.11.0): client 1.21.4+ ghép frame bằng `minecraft:composite` từ tối đa 4 bộ phận dùng chung; client cũ hơn dùng model nguyên khối ít thế đứng hơn. Bỏ mặt bị che kín, texture động tách riêng còn 4 frame. CMD không đổi.

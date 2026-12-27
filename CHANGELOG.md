# Changelog

Định dạng theo [Keep a Changelog](https://keepachangelog.com/vi/1.1.0/); phiên bản theo tag `<Pack>-v<major>.<minor>.<patch>`.

## [OneMC-v3.0.0] — 2026-12-27

sha1 zip: `0d8b05ceb79ebdcc10df34ee01bf9b2029cd63b9`

### Bỏ
- Toàn bộ pack thành phần Pet (54 pet và tinh linh): model, texture, animation, `item_model` `onemc:pet/*` và các `custom_model_data` của pet trên `amethyst_shard` (7501–7798, từ 8001 trở lên), kèm `docs/Pet.md`. Linh vật của module Mascot chuyển sang đầu người chơi nên không cần resource pack.
- Pack từ 33,4 MB còn 12,7 MB; nội dung trùng từng byte với OneMC-v2.3.1 (TaiXiu, JackPot, TienLen, Tools, Roulette).

## [OneMC-v2.11.0] — 2026-12-27

sha1 zip: `31b8662e2680f3d2ebb5a8182eaf039286b2b3c7`

### Đổi
- Làm nhẹ pack Pet (cả tinh linh) cho máy cấp 2 GB RAM: client 1.21.4+ ghép mỗi frame từ các bộ phận dùng chung (`minecraft:composite`), số mặt phải nạp còn khoảng 0,8 triệu (v2.10.0: 1,9 triệu). CMD giữ nguyên.
- Animation ít thế đứng hơn (`idle`, `sleep`, `greet`, `despawn` thưa rõ nhất); client dưới 1.21.4 dùng model nguyên khối còn thưa hơn.

### Bỏ
- `item_model` theo từng frame (`onemc:pet/<id>_<anim>_<n>`); còn `onemc:pet/<id>` là thế nghỉ. Đổi frame bằng `custom_model_data`.

## [OneMC-v2.10.0] — 2026-12-27

sha1 zip: `0d2f59666c0338f3c74794c7667a1d94c3b3496a`

### Thêm
- Animation `attack` cho 7 pet thần thoại (tụ lực, lao tới, chiêu riêng bay về phía mặt pet): 12 frame, chạy một lần, CMD nghỉ +298 … +309.
- `source/pets/pets_pack.json` có thêm `name_vi` (tên có dấu) và `tier` (hạng) cho từng pet.

## [OneMC-v2.9.0] — 2026-12-27

sha1 zip: `daae3d3e579bf4ba515cd6c7f5ec0d407d42b569`

### Thêm
- 49 pet mới, nâng pack Pet lên 54 pet + tinh linh (7 thần thoại, 11 huyền thoại, 15 sử thi, 21 thường — tính cả 5 pet của v2.8.0), mỗi con đủ 17 animation. Bảng CMD ở `docs/Pet.md`.

### Đổi
- Pet được làm nhẹ cho máy yếu: dùng chung model giữa các frame cùng thế đứng, bỏ mặt bị che kín, texture động tách riêng. 5 pet của v2.8.0 giữ nguyên CMD nhưng một số animation ít frame hơn.

## [OneMC-v2.8.0] — 2026-12-27
sha1 zip: `e5f391d63a0597dcb8a0c2f98600ecbbeec484db`

### Thêm
- 5 pet mới, mỗi con đủ 17 animation theo frame: Lõi Tinh Vân, Cáo Lửa Ba Đuôi, Nấm Đèn Lồng, Drone Bưu Tá, Sứa Sao Đêm (CMD 8000, 8400, 8800, 9200, 9600 trên `amethyst_shard`); spawn/despawn mỗi con một kiểu

## [OneMC-v2.7.0] — 2026-12-27
sha1 zip: `72531a0a8599cdc3bb661d0ca4daa9a7d7b5a374`

### Sửa
- Pet: mắt/miệng ẩn không còn lòi khỏi mặt, vạt váy không còn chĩa ra, bớt giật (xương con đi theo xương cha, góc ổn định giữa các frame, cánh khép mở liên tục); CMD không đổi

## [OneMC-v2.6.0] — 2026-12-27
sha1 zip: `5a6c38445dcf0af72e976c4dcea6e93e161b8d92`

### Thêm
- Pet: texture động (cánh khép mở và phát sáng, hạt lấp lánh, chớp mắt), chạy trên client, không cần module đổi frame

### Đổi
- Pet: các frame có lại nhịp nhấp nhô của thân; CMD không đổi

## [OneMC-v2.5.0] — 2026-12-27
sha1 zip: `de9c280fe80f2d11ec9165edc24b777f5dbc09b4`

### Thêm
- Pet: 297 model frame cho 17 animation (`custom_model_data` 7502–7798 trên `amethyst_shard`); bảng trong `source/tinhlinh/pet_frames.json`

### Đổi
- Pet: model nghỉ (7501) thu còn 91% để vừa mọi frame

## [OneMC-v2.4.0] — 2026-12-26
sha1 zip: `d4ecc4bb209a4b2b15ea0be5e44893e800fe3fc5`

### Thêm
- Part Pet: model tĩnh tinh linh (`onemc:pet/tinhlinh`, hoặc `custom_model_data` 7501 trên `amethyst_shard`)

## [OneMC-v2.3.1] — 2026-12-26
sha1 zip: `0d8b05ceb79ebdcc10df34ee01bf9b2029cd63b9`

### Đổi
- Roulette: vẽ lại bảng hướng dẫn (font, màu, cỡ chữ); toạ độ không đổi

## [OneMC-v2.3.0] — 2026-12-26
sha1 zip: `6448739ae1a98e57c4d4ab5135b632e1e51cccf3`

### Đổi
- Roulette: bàn phẳng trở lại (bỏ nghiêng và `stand`), ngắn hơn 20%, bảng hướng dẫn nghiêng chữ to; toạ độ ô cược và khoảng cách bánh xe đổi (cần module cập nhật)

## [OneMC-v2.2.0] — 2026-12-26
sha1 zip: `e3b3a4d835309d1c66f8bd2ab4a21776e24d9977`

### Đổi
- Roulette: mặt bàn nghiêng 45° quanh trục dài (cần module hỗ trợ), bỏ chân bàn, thêm giá đỡ `stand` (7413) và bảng hướng dẫn trên bàn

## [OneMC-v2.1.1] — 2026-12-26
sha1 zip: `ff0733794172e49106b933f3fe92271f7eb0bbc4`

### Đổi
- Roulette: vùng chọn chip có chồng chip kèm mệnh giá, nút Xoá cược / Cược lại có biểu tượng; thành bàn phía người chơi thấp hơn
- Roulette: bỏ mặt khuất, hết mặt chồng gây nhấp nháy; bi nhỏ hơn để vừa hốc (layout.json: ball 0.18, độ cao 0.27, bán kính đường bi 2.12)

## [OneMC-v2.1.0] — 2026-12-26
sha1 zip: `3dc82144c6018cf597ac229154172a31887701ca`

### Thêm
- Part Roulette: bàn cò quay vật lý (bàn, chảo, bánh xe, bi, chip, marker, dolly), đèn viền động; `custom_model_data` 7401–7412 trên `paper`

## [OneMC-v2.0.0] — 2026-12-26
sha1 zip: `8ea1a753fcda9629aacadc2103bfb03d174ee51e`

### Đổi
- Làm lại toàn bộ dụng cụ Shard: sprite 2D 32x32 (đầu tím Shard, cán gỗ dài, xô sắt đai tím), góc cầm vanilla

### Gỡ
- Mô hình khối 3D, mảnh tinh thể bay và overlay `shards_26_3`
- Workflow CI và release của GitHub Actions; từ bản này kiểm tra và phát hành thủ công

## [OneMC-v1.9.0] — 2026-12-16
sha1 zip: `2dc045cd21a165eff2999451f6fc16598eccfce4`

### Đổi
- Xẻng nuke dựng lại thành xẻng thật (lưỡi khiên, tay cầm chữ D)
- Cúp: lát xoay theo độ dốc, vòm mịn hơn

## [OneMC-v1.8.1] — 2026-12-16
sha1 zip: `5e0034b87f79ee61eaa7b9ff416eb2c97d957220`

### Đổi
- Cúp bớt cong, lát to ở trong nhỏ dần ra ngoài
- Xẻng nuke: lưỡi nhỏ lại 20%

## [OneMC-v1.8.0] — 2026-12-16
sha1 zip: `c6e20aeb240232ed1807d50221e2a72f943abb08`

### Đổi
- Cúp: vòm cong mịn, ghép từ nhiều lát nhỏ
- Xẻng nuke: lưỡi dài hơn, lõm

## [OneMC-v1.7.1] — 2026-12-16
sha1 zip: `a185193bee4ac536dae021ca6d73ec1a5cdfe0d3`

### Đổi
- Cúp cong hơn
- Xẻng nuke: bỏ phần rìa, bản rộng gấp đôi

## [OneMC-v1.7.0] — 2026-12-16
sha1 zip: `b0fba039d80a547bc26ca4415ad7d96db0905cc2`

### Đổi
- Tool bản to hơn, mỏng hơn; texture dày pixel gấp 4 (256x256)
- Animation tinh thể 16 khung; 9 hạt shard nhỏ bay quanh mỗi item

## [OneMC-v1.6.1] — 2026-12-16
sha1 zip: `7300366420f4c93a21aa3f5cec168dfc5b5af396`

### Sửa
- Xô: góc cầm miệng xô hướng lên trên

## [OneMC-v1.6.0] — 2026-12-16
sha1 zip: `559ac4514747b1adf692ad5742928d626aaa34b5`

### Đổi
- Dựng lại skin tool/xô: màu tím chàm + bạc tím, xô thùng mới, tool dày hơn, GUI to hơn
- Sửa góc cầm (rìu chặt cây đã lật hướng)
- Bật shader animation mảnh shard cho client 26.3 (overlay shards_26_3)

## [OneMC-v1.5.2] — 2026-12-16
sha1 zip: `ffac551430264a71b64ee64a50e270183ad5cf64`

### Sửa
- Rìu chặt cây: sửa hướng đầu rìu khi cầm
- Tool dày hơn, to hơn trong GUI

## [OneMC-v1.5.1] — 2026-12-16
sha1 zip: `1587128e584fd0796e03833222b1777b502f62bb`

### Sửa
- Sửa góc cầm (display) của skin shard: góc nhìn thứ nhất/thứ ba, cả hai tay

## [OneMC-v1.5.0] — 2026-12-16
sha1 zip: `5ded984b400d026349fe27cacf948fa91ae49ada`

### Thêm
- Skin 3D shard (tím) cho cúp 3x3, rìu chặt cây, rìu sell, xẻng nuke và xô stack (rỗng / nước / lava), chọn bằng custom_model_data 7301-7307; client chưa có pack vẫn thấy item vanilla.

## [OneMC-v1.4.1] — 2026-12-15
sha1 zip: `03277234203fff742081fe60aca86228800cd7e9`

### Sửa
- TienLen: bộ bài giữa bàn xoè quạt đối xứng quanh tâm theo số lá (trước đây xoay theo vị trí lá nên nghiêng lệch một phía). Cần module TienLen >= 1.2.1.

## [OneMC-v1.4.0] — 2026-12-15
sha1 zip: `5a577ab5cc8c9148e18996b62faf2156e68a9aa7`

### Thêm
- TienLen: lá bài to hơn nhiều (tay bài 28x36, bài giữa bàn 22x30), hạng và chất ở góc trên-trái đọc rõ khi các lá chồng nhau, tay bài chiếm vùng lớn hơn và vùng bấm mới (`hand.hit`).
- Đầu người chơi có skin vẽ trên khung avatar (font `tienlen:hd_*`, tô màu theo ảnh skin; cần module TienLen >= 1.2.0).
### Sửa
- Nút và dòng phòng căn đúng lưới ô rương (có kiểm tra tự động).

## [OneMC-v1.3.2] — 2026-12-15
sha1 zip: `bd274ea433d51468f5720fd33bfa2997af232794`

### Sửa
- TienLen: thêm viền vàng bo góc quanh cửa sổ (che rìa vuông và phần dư của board); dòng phòng trong sảnh thụt vào, không còn chạm viền khung; đổi dòng chữ vẽ cứng ở khung dưới của sảnh thành "Cần đủ tiền ký quỹ".

## [OneMC-v1.3.1] — 2026-12-15
sha1 zip: `81650adaa4510c6c61bdd879e5f2f19e3397b956`

### Thêm
- TienLen: logo ONEMC.VN có shader ánh kim phía trên, ô Discord và Website bên trái, bảng luật Tiến lên (luật chơi, heo và chặt, cách chơi) bên phải, giống TaiXiu/JackPot. Cần module TienLen >= 1.1.0.

## [OneMC-v1.3.0] — 2026-12-15
sha1 zip: `71083dcd7812c6d33710c1ee0b0013cd2e61d5ff`

### Thêm
- TienLen: giao diện sảnh danh sách phòng bằng resource pack (4 dòng phòng theo trạng thái, chấm ghế, chip mức cược, phân trang, nút CHƠI NHANH / TẠO BÀN / LÀM MỚI / ĐÓNG, khung số dư). Cần module TienLen >= 1.1.0.

## [OneMC-v1.2.1] — 2026-12-15
sha1 zip: `4be083b306938f3ac8af0fe17f0e43b8aa9026ec`

### Sửa
- TienLen: bàn chơi không hiển thị (board, banner, khung sáng, mưa xu, lấp lánh) và chữ lệch sang trái: Minecraft không dựng được glyph lớn hơn 256 px nên 17 layer lớn được thu về 1x.

## [OneMC-v1.2.0] — 2026-12-15
sha1 zip: `78aa483cef9242edd5f2095df0c781a14c2c360a`

Cần module TienLen **>= 1.0.0** cho phần mới. TaiXiu và JackPot không đổi.

### Thêm
- Tiến lên miền Nam (part **TienLen**): bàn 2-4 người bằng cửa sổ ảo (font `tienlen:*`). 52 lá bài vẽ riêng có viền, bóng và hình J/Q/K; bài trên tay xòe quạt hai hàng, lá được chọn nhấc lên có viền vàng; bộ bài đánh ra xòe giữa bàn; bài úp của đối thủ chia theo số lá còn lại.
- Khung sáng nhấp nháy khi tới lượt, thẻ BỎ, banner THẮNG/THUA/TỚI TRẮNG, CHẶT!/HEO, mưa xu và tia lấp lánh, các nút ĐÁNH / BỎ LƯỢT / XẾP / RỜI, font lá bay cho hoạt cảnh chia/đánh bài.

### Biết trước
- Chưa thử trên client thật (kiểm tĩnh bằng `verify_pack.py`). Hoạt cảnh lá bay mới có font, module chưa dùng. Chữ có dấu nhỏ ở 1x còn hơi khó đọc.

## [OneMC-v1.1.0] — 2026-12-04
sha1 zip: `6f91f0616b0f8ed8f67ce7378a68316fb095f9ef`

Cần module JackPot **>= 1.3.0** (thêm hai nút chỉnh tiền cược, đổi nhãn tab và bảng thưởng). TaiXiu không đổi.

### Thêm
- JackPot: nút **−** / **+** cạnh ô tiền cược (mờ ở mức nhỏ nhất/lớn nhất, sáng viền khi bấm).

### Đổi
- JackPot: hai tab và tiêu đề ghi **SLOT X3** / **SLOT X5** thay cho "BÀN 3 / BÀN 5"; bảng thưởng x2 → x5 → x10 → x20 → x50.
- JackPot: cần gạt kéo **thẳng xuống** (trước đây gạt chéo, bị lệch); ô tiền cược thu hẹp để nhường chỗ cho hai nút.

## [OneMC-v1.0.0] — 2026-12-04
sha1 zip: `263c1811181953a574d3e19b8173a0e25d5e85f9`

Pack chung của server: gộp `TaiXiu` và `JackPot` (nguồn trong `parts/`). Dùng với module **RSPAPI** và TaiXiu/JackPot bản có RSPAPI; module cũ (tự gửi pack riêng) vẫn dùng release `TaiXiu-v1.0.0` / `JackPot-v1.1.0`.

### Thêm
- `scripts/merge.py` + `merge.json`: gộp các part thành `packs/OneMC`, bắt xung đột; `scripts/test_merge.py`; `check.py` kiểm pack gộp khớp parts.
- Một pack duy nhất cho toàn server (nội dung = TaiXiu v1.0.0 + JackPot v1.1.0, shader `shine_*` dùng chung).

### Đổi
- `packs/TaiXiu`, `packs/JackPot` chuyển thành `parts/TaiXiu`, `parts/JackPot`.

## [JackPot-v1.1.0] — 2026-12-04
sha1 zip: `b2343cdccccf4abf5ace4fe2e1ec29a08fd5f73f`

Cần module JackPot **>= 1.1.0** (bố cục cửa sổ và codepoint đổi; không dùng chung với module 1.0.0).

### Thêm
- Cần gạt nằm **trong** cửa sổ và bấm được (cùng nút QUAY); hai tab chọn bàn ở trên; biển JACKPOT; khung kết quả.
- Logo ONEMC.VN phía trên có hiệu ứng ánh kim (dùng lại 9 overlay shader của pack TaiXiu), hai ô Discord/Website bên trái, bảng thưởng và luật chơi bên phải.
- Cuộn quay mượt hơn: 8 khung rơi (mỗi khung 1 tick, giảm tốc rồi nảy nhẹ) và khung quay mờ chuyển động mạnh hơn.
- Vẽ lại toàn bộ giao diện: chữ động căn giữa trong khung nền tối, biểu tượng bóng bẩy hơn.

### Sửa
- Chữ lệch khung / khó đọc trong bản 1.0.0.

## [JackPot-v1.0.0] — 2026-12-04
sha1 zip: `58ea69babc52639ae0ff9903faafc2ebf69e68c2`

### Thêm
- Giao diện máy xèng hoàn toàn bằng resource pack (cửa sổ ảo + font `jackpot:*`): bàn 3 cuộn và bàn 5 cuộn, biển JACKPOT, đèn bóng chạy, cần gạt, nút QUAY, hai tab chuyển bàn, bảng thưởng.
- Cuộn quay: băng 12 ô, mỗi ô có 7 khung rơi vào vị trí và có 36 khung quay mờ chuyển động cho hoạt cảnh mượt; đường thắng, viền sáng ô trúng, dải JACKPOT lấp lánh, mưa xu.
- 12 âm thanh tổng hợp (kéo cần, vòng quay, dừng cuộn, hồi hộp, thắng nhỏ/vừa/lớn, jackpot, thua, nhận tiền...), CC0.
- Ẩn nhãn "Inventory" và ô sáng khi rê chuột của rương vanilla.

### Biết trước
- Chưa thử trên client thật (kiểm tĩnh bằng `verify_pack.py`); âm thanh sinh bằng code, chưa nghe thử. Gặp lỗi xin mở issue.

## [TaiXiu-v1.0.0] — 2026-12-04
sha1 zip: `b25681332d7ebd91fc89e867eb2efa2892937771`

### Thêm
- Giao diện bàn Tài Xỉu hoàn toàn bằng resource pack (cửa sổ ảo + font `taixiu:*`), viền vàng bo góc, logo ONEMC.VN phía trên.
- Hiệu ứng ánh kim quét ngang qua logo cho Java 1.20.5 → 26.3 (9 overlay shader theo nhóm phiên bản).
- Hai ô thông tin ngoài cửa sổ: Discord (`discord.onemc.vn`) và Website (`www.onemc.vn`) bên trái; bảng luật và cách chơi bên phải.
- Âm thanh (Kenney CC0 + lớp tổng hợp), ẩn nhãn "Inventory" và ô sáng khi rê chuột của rương vanilla.

### Biết trước
- Overlay shader chỉ mới được kiểm tĩnh và thử trên client 26.3; các bản 1.20.5 → 26.2 chưa được thử trên client thật. Gặp lỗi xin mở issue kèm `latest.log` của client.

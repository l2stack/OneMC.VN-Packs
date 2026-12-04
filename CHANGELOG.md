# Changelog

Định dạng theo [Keep a Changelog](https://keepachangelog.com/vi/1.1.0/); phiên bản theo tag `<Pack>-v<major>.<minor>.<patch>`.

## [TaiXiu-v1.0.0] — 2026-12-04
sha1 zip: `b25681332d7ebd91fc89e867eb2efa2892937771`

### Thêm
- Giao diện bàn Tài Xỉu hoàn toàn bằng resource pack (cửa sổ ảo + font `taixiu:*`), viền vàng bo góc, logo ONEMC.VN phía trên.
- Hiệu ứng ánh kim quét ngang qua logo cho Java 1.20.5 → 26.3 (9 overlay shader theo nhóm phiên bản).
- Hai ô thông tin ngoài cửa sổ: Discord (`discord.onemc.vn`) và Website (`www.onemc.vn`) bên trái; bảng luật và cách chơi bên phải.
- Âm thanh (Kenney CC0 + lớp tổng hợp), ẩn nhãn "Inventory" và ô sáng khi rê chuột của rương vanilla.

### Biết trước
- Overlay shader chỉ mới được kiểm tĩnh và thử trên client 26.3; các bản 1.20.5 → 26.2 chưa được thử trên client thật. Gặp lỗi xin mở issue kèm `latest.log` của client.

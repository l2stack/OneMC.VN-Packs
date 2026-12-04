# Pack TaiXiu

Giao diện, âm thanh và hiệu ứng cho game Tài Xỉu của OneMC.VN (module TaiXiu của OneCore). Minecraft Java **1.20.5 → 26.3**.

## Cấu hình module

```yaml
# modules/TaiXiu/config.yml
resource-pack:
  enabled: true
  required: true   # bắt buộc: từ chối hoặc tải lỗi thì client tự thoát khỏi server
  url: 'https://github.com/l2stack/OneMC.VN-Packs/releases/download/TaiXiu-v1.0.0/TaiXiu-pack.zip'
  sha1: 'b25681332d7ebd91fc89e867eb2efa2892937771'
```

Sau đó `core reload TaiXiu`. Đổi `url` hoặc `sha1` tạo id pack mới nên client tự tải lại. `sha1` phải là sha1 của đúng file ở `url`.
Với `required: true`, link phải luôn tải được (dùng link release của GitHub, đừng dùng link có token).

## Nội dung

- **Bàn chơi:** toàn bộ vẽ bằng tiêu đề cửa sổ (font `taixiu:ui`, `taixiu:s_*`, `taixiu:m_19`, `taixiu:g_4`, khoảng trắng `taixiu:sp`).
- **Âm thanh:** 16 sự kiện (chip, xúc xắc, bát, thắng/thua...).
- **Ánh kim trên logo:** vệt sáng quét ngang trái → phải, hơi xéo, mỗi 4 giây. Dùng core shader của chữ:
  `rendertype_text` (≤ 26.1) / `text` (≥ 26.2), đóng thành 9 overlay `shine_*` theo nhóm phiên bản.
  Client 1.21.5 → 26.1 không có `GameTime` trong pipeline chữ nên module gửi pha qua màu của logo; các bản khác tự đọc `GameTime`.
  Bản Minecraft mới hơn chưa có overlay thì logo hiển thị bình thường, không có vệt sáng.
- **Ô ngoài cửa sổ:** Discord và Website xếp bên trái, bảng luật bên phải (vừa trong màn hình 1280×720 ở GUI scale 3).
- Ẩn nhãn "Inventory" và ô sáng khi rê chuột của rương vanilla (ghi đè `lang/*.json` và sprite `slot_highlight`).

## Tương thích

- Mod đổi pipeline chữ hoặc shaderpack (Iris/OptiFine có shader bật) có thể bỏ qua shader ánh kim; logo vẫn hiển thị.
- Pack khác cũng ghi đè shader chữ: chỉ pack có độ ưu tiên cao hơn thắng.

## Báo lỗi

Mở issue theo mẫu, ghi phiên bản Minecraft và dán đoạn lỗi trong `latest.log` (dòng có `shader`, `GLSL`, `pipeline`).

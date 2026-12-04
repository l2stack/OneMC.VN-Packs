# Pack TaiXiu

Giao diện, âm thanh và hiệu ứng cho game Tài Xỉu của OneMC.VN (module TaiXiu của OneCore). Minecraft Java **1.20.5 → 26.3**.

## Cấu hình module

**Từ bản gộp `OneMC` trở đi, pack TaiXiu là một phần của pack chung [OneMC](OneMC.md)** (nguồn trong `parts/TaiXiu/`). Module TaiXiu không còn tự gửi pack: nó hỏi module **RSPAPI** (`modules/RSPAPI/config.yml`) xem người chơi đã cài pack chưa. Xem [OneMC.md](OneMC.md) để lấy url và sha1. Các release `TaiXiu-v*` cũ vẫn tải được cho module bản cũ.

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

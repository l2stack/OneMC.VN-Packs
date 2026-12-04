# Pack JackPot

Giao diện, hoạt cảnh và âm thanh cho máy xèng JackPot của OneMC.VN (module JackPot của OneCore). Minecraft Java **1.20.5 → 26.3**.

## Cấu hình module

```yaml
# modules/JackPot/config.yml
resource-pack:
  enabled: true
  required: true   # bắt buộc: từ chối hoặc tải lỗi thì client tự thoát khỏi server
  url: 'https://github.com/l2stack/OneMC.VN-Packs/releases/download/JackPot-v1.1.0/JackPot-pack.zip'
  sha1: 'b2343cdccccf4abf5ace4fe2e1ec29a08fd5f73f'
```

**Pack v1.1.0 chỉ dùng với module JackPot >= 1.1.0** (bản 1.0.0 dùng pack v1.0.0). Sau đó `core reload JackPot`. Đổi `url` hoặc `sha1` tạo id pack mới nên client tự tải lại. Có thể cài **cùng lúc** với pack TaiXiu (mỗi pack có id riêng).

## Nội dung

- **Bàn chơi:** toàn bộ vẽ bằng tiêu đề cửa sổ (font `jackpot:ui`, `jackpot:s_*`, `jackpot:m_34`, khoảng trắng `jackpot:sp`), cửa sổ rương 9x6 ảo.
- **Cuộn quay:** mỗi cuộn là ảnh 28x78 của băng 12 ô (3 hàng nhìn thấy): 7 khung rơi vào vị trí cho từng ô, 36 khung quay mờ chuyển động.
- **Âm thanh:** 12 sự kiện (`jackpot:lever`, `spin`, `stop`, `tension`, `win_s`, `win_m`, `win_l`, `jackpot`, `lose`, `deny`, `click`, `payout`).
- **Ngoài cửa sổ:** logo ONEMC.VN (có shader ánh kim, 9 overlay `shine_*` dùng chung với pack TaiXiu), ô Discord/Website bên trái, bảng thưởng + luật chơi bên phải.
- Cần gạt nằm trong cửa sổ (vùng bấm do module xử lý), ẩn chữ "Inventory" của rương vanilla.

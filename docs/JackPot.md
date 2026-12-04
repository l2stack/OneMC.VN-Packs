# Pack JackPot

Giao diện, hoạt cảnh và âm thanh cho máy xèng JackPot của OneMC.VN (module JackPot của OneCore). Minecraft Java **1.20.5 → 26.3**.

## Cấu hình module

```yaml
# modules/JackPot/config.yml
resource-pack:
  enabled: true
  required: true   # bắt buộc: từ chối hoặc tải lỗi thì client tự thoát khỏi server
  url: 'https://github.com/l2stack/OneMC.VN-Packs/releases/download/JackPot-v1.0.0/JackPot-pack.zip'
  sha1: '58ea69babc52639ae0ff9903faafc2ebf69e68c2'
```

Sau đó `core reload JackPot`. Đổi `url` hoặc `sha1` tạo id pack mới nên client tự tải lại. Có thể cài **cùng lúc** với pack TaiXiu (mỗi pack có id riêng).

## Nội dung

- **Bàn chơi:** toàn bộ vẽ bằng tiêu đề cửa sổ (font `jackpot:ui`, `jackpot:s_*`, `jackpot:m_34`, khoảng trắng `jackpot:sp`), cửa sổ rương 9x6 ảo.
- **Cuộn quay:** mỗi cuộn là ảnh 28x78 của băng 12 ô (3 hàng nhìn thấy): 7 khung rơi vào vị trí cho từng ô, 36 khung quay mờ chuyển động.
- **Âm thanh:** 12 sự kiện (`jackpot:lever`, `spin`, `stop`, `tension`, `win_s`, `win_m`, `win_l`, `jackpot`, `lose`, `deny`, `click`, `payout`).
- Không dùng shader; chỉ có `pack.mcmeta`, font, texture, âm thanh và bản địa hoá ẩn chữ "Inventory".

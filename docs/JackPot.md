# Pack JackPot

Giao diện, hoạt cảnh và âm thanh cho máy xèng JackPot của OneMC.VN (SLOT X3 / SLOT X5) (module JackPot của OneCore). Minecraft Java **1.20.5 → 26.3**.

## Cấu hình module

**Từ bản gộp `OneMC` trở đi, pack JackPot là một phần của pack chung [OneMC](OneMC.md)** (nguồn trong `parts/JackPot/`). Module JackPot không còn tự gửi pack: nó hỏi module **RSPAPI** (`modules/RSPAPI/config.yml`) xem người chơi đã cài pack chưa. Xem [OneMC.md](OneMC.md) để lấy url và sha1. Các release `JackPot-v*` cũ vẫn tải được cho module bản cũ.

## Nội dung

- **Bàn chơi:** toàn bộ vẽ bằng tiêu đề cửa sổ (font `jackpot:ui`, `jackpot:s_*`, `jackpot:m_50`, khoảng trắng `jackpot:sp`), cửa sổ rương 9x6 ảo.
- **Cuộn quay:** mỗi cuộn là ảnh 28x78 của băng 12 ô (3 hàng nhìn thấy): 7 khung rơi vào vị trí cho từng ô, 36 khung quay mờ chuyển động.
- **Âm thanh:** 12 sự kiện (`jackpot:lever`, `spin`, `stop`, `tension`, `win_s`, `win_m`, `win_l`, `jackpot`, `lose`, `deny`, `click`, `payout`).
- **Ngoài cửa sổ:** logo ONEMC.VN (có shader ánh kim, 9 overlay `shine_*` dùng chung với pack TaiXiu), ô Discord/Website bên trái, bảng thưởng + luật chơi bên phải.
- Nút **−** / **+** cạnh ô tiền cược (50K/250K mỗi lần bấm, vùng bấm do module xử lý); hai tab ghi **SLOT X3** / **SLOT X5**.
- Cần gạt nằm trong cửa sổ, kéo **thẳng xuống** (vùng bấm do module xử lý), ẩn chữ "Inventory" của rương vanilla.

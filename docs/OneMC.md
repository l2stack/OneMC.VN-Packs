# Pack OneMC (pack chung của server)

MỘT resource pack cho cả server onemc.vn, gộp từ các pack thành phần trong `parts/` (hiện có **TaiXiu**, **JackPot** và **TienLen**). Minecraft Java **1.20.5 → 26.3**. Module **RSPAPI** của OneCore gửi pack này, theo dõi ai đã cài, và cho các module khác (TaiXiu, JackPot, ...) móc vào.

## Cấu hình (module RSPAPI)

```yaml
# modules/RSPAPI/config.yml
enabled: true
url: 'https://github.com/l2stack/OneMC.VN-Packs/releases/download/OneMC-v1.3.0/OneMC-pack.zip'
sha1: '71083dcd7812c6d33710c1ee0b0013cd2e61d5ff'
required: true        # bắt buộc khi một tính năng yêu cầu: từ chối/tải lỗi thì client thoát khỏi server
send-on-join: false   # true = gửi pack (dạng gợi ý) ngay khi vào server
```

Đổi `url` hoặc `sha1` tạo id pack mới nên client tự tải lại. `sha1` phải là sha1 của đúng file ở `url`. Link phải luôn tải được: dùng link release của GitHub, đừng dùng link có token.

## Quản lý và gộp pack

```
parts/<Tên>/        pack thành phần đã dựng của từng module (pack.mcmeta ở gốc)
merge.json          tên pack gộp, mô tả, part cung cấp pack.png, danh sách part
scripts/merge.py    gộp parts/ -> packs/<name>/ + packs/<name>.sha1 (--check kiểm, --list liệt kê)
scripts/test_merge.py  thử bộ gộp trên pack giả
```

Thêm hoặc cập nhật một module: dựng pack của module (công cụ riêng của OneCore), chép vào `parts/<Tên>/`, thêm tên vào `parts` của `merge.json` nếu mới, chạy `python3 scripts/merge.py` rồi `python3 scripts/check.py`, thêm mục CHANGELOG, tạo tag `OneMC-v<x.y.z>`.

`merge.py` dừng ngay khi hai part xung đột (cùng đường dẫn khác nội dung, `pack_format`/overlay khai báo khác nhau, khoá lang cùng tên khác giá trị). Font, ảnh và âm thanh của mỗi module nằm ở namespace riêng (`assets/taixiu`, `assets/jackpot`) nên không đụng nhau; shader `shine_*` giống hệt nhau giữa các part nên chỉ giữ một bản.

## Nội dung

- [TaiXiu](TaiXiu.md): bàn Tài Xỉu, logo ánh kim, Discord/Website, bảng luật, âm thanh.
- [JackPot](JackPot.md): máy xèng bàn 3 và bàn 5 cuộn, cuộn quay, âm thanh.
- [TienLen](TienLen.md): Tiến lên miền Nam 2-4 người, bài xòe quạt, hoạt ảnh lượt.
- Dùng chung: 9 overlay shader `shine_*`, ẩn nhãn "Inventory" và ô sáng của rương vanilla.

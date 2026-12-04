# Đóng góp

Cảm ơn bạn đã quan tâm. Kho này phân phối pack **đã dựng**; giữ cho thay đổi nhỏ và kiểm được.

1. Fork, tạo nhánh riêng, sửa trong `packs/<Tên>/`.
2. Chạy `python3 scripts/check.py`. Nếu sha1 khác, script in sha1 mới: ghi vào `packs/<Tên>.sha1` và thêm mục vào `CHANGELOG.md`.
3. Thử trên client thật và ghi phiên bản Minecraft trong PR (shader hỏng có thể làm hỏng toàn bộ chữ của client đó).
4. Mở Pull Request theo mẫu. Không thêm tài nguyên có bản quyền không rõ nguồn; ghi nguồn và giấy phép vào `NOTICE.md`.

Bằng việc gửi đóng góp, bạn đồng ý cấp phép phần đóng góp theo CC BY-NC 4.0 như phần còn lại của kho.
Chỉ chủ kho tạo tag/phát hành.

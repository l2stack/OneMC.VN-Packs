# OneMC.VN-Packs

Kho lưu trữ resource pack công khai của máy chủ **onemc.vn** (https://www.onemc.vn · Discord: https://discord.onemc.vn).

> **Giấy phép: [CC BY-NC 4.0](LICENSE) — được dùng, chia sẻ, chỉnh sửa với ghi công; _CẤM sử dụng cho mục đích thương mại_.**
> Chi tiết ở mục [Giấy phép](#giấy-phép) và [NOTICE.md](NOTICE.md).

*English summary: public resource packs of the OneMC.VN Minecraft server. Licensed CC BY-NC 4.0: share and adapt with attribution, **non-commercial use only**. Third-party parts keep their own licences (see NOTICE.md).*

## Danh sách pack

| Pack | Dùng cho | Minecraft | Tài liệu |
|---|---|---|---|
| **TaiXiu** | Game Tài Xỉu của OneMC.VN (giao diện bàn chơi, âm thanh, logo ánh kim, bảng luật) | Java 1.20.5 → 26.3 | [docs/TaiXiu.md](docs/TaiXiu.md) |
| **JackPot** | Máy xèng JackPot bàn 3 và bàn 5 cuộn của OneMC.VN (giao diện, hoạt cảnh cuộn quay, âm thanh) | Java 1.20.5 → 26.3 | [docs/JackPot.md](docs/JackPot.md) |

Bản đóng gói sẵn (`<Pack>-pack.zip`) nằm ở mục **[Releases](../../releases)**, không nằm trong cây git.

## Tải và dùng

1. Vào [Releases](../../releases), tải `<Pack>-pack.zip` của phiên bản mới nhất.
2. Hoặc dùng thẳng link của release làm URL pack cho máy chủ, ví dụ trong `server.properties`:
   ```properties
   resource-pack=https://github.com/l2stack/OneMC.VN-Packs/releases/download/TaiXiu-v1.0.0/TaiXiu-pack.zip
   resource-pack-sha1=b25681332d7ebd91fc89e867eb2efa2892937771
   ```
3. **Luôn kiểm sha1** (`sha1sum TaiXiu-pack.zip`) và đặt đúng `sha1` khi cấu hình; sha1 ghi ở ghi chú của từng release và ở [`packs/TaiXiu.sha1`](packs/TaiXiu.sha1).

Lưu ý: dùng link của **release** (cố định, không hết hạn). Đừng dùng link `raw.githubusercontent.com` của nhánh (đổi theo commit) hay link host có token (hết hạn sau chưa tới 1 giờ). Mỗi bản phát hành mới có URL mới nên client tự tải lại.

## Cấu trúc kho

```
packs/<Tên>/        nội dung pack (pack.mcmeta ở gốc thư mục này, đúng như trong zip)
packs/<Tên>.sha1    sha1 của zip tái lập được; phải cập nhật mỗi khi pack đổi
scripts/make_zip.py đóng gói zip tái lập được (cùng nội dung -> cùng sha1)
scripts/check.py    kiểm tra pack (CI chạy file này)
docs/               tài liệu từng pack
.github/            CI, workflow phát hành, mẫu issue/PR
```

## Đóng góp và phát hành

- Sửa pack: sửa trong `packs/<Tên>/`, chạy `python3 scripts/check.py`. Script sẽ báo sha1 mới, ghi vào `packs/<Tên>.sha1` và thêm mục vào [CHANGELOG.md](CHANGELOG.md). Xem [CONTRIBUTING.md](CONTRIBUTING.md).
- Phát hành: đẩy tag dạng `<Pack>-v<phiên bản>` (ví dụ `TaiXiu-v1.0.0`). Workflow `Release` kiểm tra, đóng gói và tạo GitHub Release kèm zip và sha1.
- Pack được sinh ra từ công cụ dựng riêng của OneMC.VN; kho này chứa **bản đã dựng** để phân phối. Nếu bạn sửa tay, hãy cho biết trong PR.

## Giấy phép

Công trình gốc trong kho này (hình ảnh, giao diện, bố cục, mã shader do OneMC.VN viết thêm, tài liệu) được cấp phép theo
**[Creative Commons Ghi công – Phi thương mại 4.0 Quốc tế (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/deed.vi)**, văn bản đầy đủ ở [LICENSE](LICENSE).

- **Được phép:** tải về, dùng trên máy chủ/client của bạn, chia sẻ, chỉnh sửa, với điều kiện **ghi công** (nêu OneMC.VN, kèm link kho này, nêu rõ nếu bạn có sửa) và **không dùng cho mục đích thương mại**.
- **Không được phép:** bán pack, đưa vào sản phẩm/gói trả phí, đặt sau paywall hoặc rank/kit/crate trả tiền, dùng để quảng cáo kiếm tiền, hay thu phí truy cập mà pack là một phần giá trị. Nếu không chắc, hãy hỏi trước qua Discord.
- **Thương hiệu:** tên "OneMC.VN", logo OneMC và chữ ONEMC.VN trong pack **không** được cấp quyền thương hiệu (giấy phép CC không cấp quyền này). Bản chỉnh sửa phải bỏ hoặc thay các thành phần thương hiệu và không được gây hiểu nhầm là sản phẩm chính thức của OneMC.VN.
- **Thành phần của bên thứ ba** giữ nguyên giấy phép riêng và **không** thuộc giấy phép CC BY-NC của kho này: âm thanh Kenney (CC0), phông Noto Sans Mono (SIL OFL 1.1), shader gốc của Mojang. Xem [NOTICE.md](NOTICE.md).

*Minecraft là nhãn hiệu của Mojang Synergies AB / Microsoft. Dự án này không do Mojang hay Microsoft tạo ra, tán thành hay tài trợ.*

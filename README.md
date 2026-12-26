# OneMC.VN-Packs

Kho lưu trữ resource pack công khai của máy chủ **onemc.vn** (https://www.onemc.vn · Discord: https://discord.onemc.vn).

> **Giấy phép: [CC BY-NC 4.0](LICENSE) — được dùng, chia sẻ, chỉnh sửa với ghi công; _CẤM sử dụng cho mục đích thương mại_.**
> Chi tiết ở mục [Giấy phép](#giấy-phép) và [NOTICE.md](NOTICE.md).

*English summary: public resource packs of the OneMC.VN Minecraft server. Licensed CC BY-NC 4.0: share and adapt with attribution, **non-commercial use only**. Third-party parts keep their own licences (see NOTICE.md).*

## Danh sách pack

| Pack | Dùng cho | Minecraft | Tài liệu |
|---|---|---|---|
| **OneMC** | MỘT pack chung cho cả server, gộp từ các pack thành phần bên dưới (module RSPAPI gửi và theo dõi) | Java 1.20.5 → 26.3 | [docs/OneMC.md](docs/OneMC.md) |
| ↳ **TaiXiu** (`parts/TaiXiu`) | Game Tài Xỉu (giao diện bàn chơi, âm thanh, logo ánh kim, bảng luật) | cùng | [docs/TaiXiu.md](docs/TaiXiu.md) |
| ↳ **JackPot** (`parts/JackPot`) | Máy xèng JackPot bàn 3 và bàn 5 cuộn (giao diện, hoạt cảnh cuộn quay, âm thanh) | cùng | [docs/JackPot.md](docs/JackPot.md) |
| ↳ **Pet** (`parts/Pet`) | Model pet đi theo người chơi (tinh linh) | cùng | [docs/Pet.md](docs/Pet.md) |

Từ `OneMC-v1.0.0` chỉ phát hành pack **OneMC**; release `TaiXiu-v*`, `JackPot-v*` cũ vẫn tải được cho module bản cũ.

Bản đóng gói sẵn (`OneMC-pack.zip`) nằm ở mục **[Releases](../../releases)**, không nằm trong cây git.

## Tải và dùng

1. Vào [Releases](../../releases), tải `OneMC-pack.zip` của phiên bản mới nhất.
2. Hoặc dùng thẳng link của release làm URL pack cho máy chủ, ví dụ trong `server.properties`:
   ```properties
   resource-pack=https://github.com/l2stack/OneMC.VN-Packs/releases/download/OneMC-v2.3.1/OneMC-pack.zip
   resource-pack-sha1=0d8b05ceb79ebdcc10df34ee01bf9b2029cd63b9
   ```
3. **Luôn kiểm sha1** (`sha1sum OneMC-pack.zip`) và đặt đúng `sha1` khi cấu hình; sha1 ghi ở ghi chú của từng release và ở [`packs/OneMC.sha1`](packs/OneMC.sha1).

Lưu ý: dùng link của **release** (cố định, không hết hạn). Đừng dùng link `raw.githubusercontent.com` của nhánh (đổi theo commit) hay link host có token (hết hạn sau chưa tới 1 giờ). Mỗi bản phát hành mới có URL mới nên client tự tải lại.

## Cấu trúc kho

```
parts/<Tên>/        pack thành phần đã dựng của từng module (nguồn để gộp)
merge.json          cấu hình pack gộp (tên, mô tả, danh sách part)
packs/OneMC/        pack gộp = kết quả của scripts/merge.py (pack.mcmeta ở gốc, đúng như trong zip)
packs/OneMC.sha1    sha1 của zip tái lập được; merge.py cập nhật
scripts/merge.py    gộp parts/ -> packs/OneMC (--check, --list); scripts/test_merge.py thử bộ gộp
scripts/make_zip.py đóng gói zip tái lập được (cùng nội dung -> cùng sha1)
scripts/check.py    kiểm tra pack gộp và khớp parts/ (chạy trước khi phát hành)
docs/               tài liệu từng pack
.github/            mẫu issue/PR
```

## Đóng góp và phát hành

- Sửa pack: sửa part trong `parts/<Tên>/`, chạy `python3 scripts/merge.py` (dựng lại `packs/OneMC/` và `.sha1`) rồi `python3 scripts/check.py`, thêm mục vào [CHANGELOG.md](CHANGELOG.md). Xem [CONTRIBUTING.md](CONTRIBUTING.md) và [docs/OneMC.md](docs/OneMC.md).
- Phát hành (thủ công): `python3 scripts/check.py`, `python3 scripts/make_zip.py OneMC dist`, rồi `gh release create <Pack>-v<phiên bản> dist/OneMC-pack.zip` kèm sha1 trong ghi chú.
- Pack được sinh ra từ công cụ dựng riêng của OneMC.VN; kho này chứa **bản đã dựng** để phân phối. Nếu bạn sửa tay, hãy cho biết trong PR.

## Giấy phép

Công trình gốc trong kho này (hình ảnh, giao diện, bố cục, mã shader do OneMC.VN viết thêm, tài liệu) được cấp phép theo
**[Creative Commons Ghi công – Phi thương mại 4.0 Quốc tế (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/deed.vi)**, văn bản đầy đủ ở [LICENSE](LICENSE).

- **Được phép:** tải về, dùng trên máy chủ/client của bạn, chia sẻ, chỉnh sửa, với điều kiện **ghi công** (nêu OneMC.VN, kèm link kho này, nêu rõ nếu bạn có sửa) và **không dùng cho mục đích thương mại**.
- **Không được phép:** bán pack, đưa vào sản phẩm/gói trả phí, đặt sau paywall hoặc rank/kit/crate trả tiền, dùng để quảng cáo kiếm tiền, hay thu phí truy cập mà pack là một phần giá trị. Nếu không chắc, hãy hỏi trước qua Discord.
- **Thương hiệu:** tên "OneMC.VN", logo OneMC và chữ ONEMC.VN trong pack **không** được cấp quyền thương hiệu (giấy phép CC không cấp quyền này). Bản chỉnh sửa phải bỏ hoặc thay các thành phần thương hiệu và không được gây hiểu nhầm là sản phẩm chính thức của OneMC.VN.
- **Thành phần của bên thứ ba** giữ nguyên giấy phép riêng và **không** thuộc giấy phép CC BY-NC của kho này: âm thanh Kenney (CC0), phông Noto Sans Mono (SIL OFL 1.1), shader gốc của Mojang. Xem [NOTICE.md](NOTICE.md).

*Minecraft là nhãn hiệu của Mojang Synergies AB / Microsoft. Dự án này không do Mojang hay Microsoft tạo ra, tán thành hay tài trợ.*

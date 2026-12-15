# Pack TienLen

Giao diện bàn Tiến lên miền Nam cho module TienLen của OneCore. Là một phần của pack chung [OneMC](OneMC.md) (nguồn `parts/TienLen/`). Minecraft Java **1.20.5 → 26.3**.

## Nội dung

- Bàn vẽ bằng tiêu đề cửa sổ rương 9x6 ảo (font `tienlen:ui`, khoảng trắng `tienlen:sp`, chữ `s_*`/`m_*`/`g_*`).
- 52 lá + lưng bài. Tay bài xòe quạt hai hàng (mỗi vị trí một font xoay riêng, `h1_*`/`h2_*`, bản nhấc lên `*_up`), bộ bài giữa bàn `p_*`, lá bay `f_<y>` (y 18..198 bước 3) và bóng `shadow_<y>`.
- Bốn chỗ ngồi: khung sáng 2 khung nhấp nháy, avatar, bài úp theo số lá (1, 2, 3-5, 6-9, 10-13), thẻ BỎ.
- Banner kết quả, CHẶT!/HEO, mưa xu, lấp lánh, nút ĐÁNH/BỎ LƯỢT/XẾP/RỜI.
- Hợp đồng toạ độ nằm trong `layout.json` của module TienLen (sinh cùng bộ dựng pack).

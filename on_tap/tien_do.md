# Tiến Độ Xây Dựng Bộ Tài Liệu Ôn Tập CK1 (5 Môn)

> **Cập nhật lần cuối:** 2026-12-26 — **Đã cập nhật lại toàn bộ môn CE224 theo 4 file `.docx` mới của giảng viên** (bản slide cũ lưu tại `ce224/_luu_tru_slide_cu/`).
> Chi tiết từng task xem tại [../Context.md](../Context.md).
> Trang tổng hợp mở bằng trình duyệt: [index.html](index.html).

## Tổng kết sản phẩm theo môn

| Môn học | Thư mục | Lý thuyết / Thuật toán | Hình vẽ | Trắc nghiệm | Đề luyện thi | Trạng thái |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **CE224** — Thiết kế hệ thống nhúng | `ce224/` | 5 file (12 CĐ + tích hợp) | 14 PNG gốc | 4 bộ (128 câu) | 6 đề (2 gốc + 4 thử, 75p · 30 TN + 1 TL) | ✔ Cập nhật theo 4 docx |
| **NT538** — Giải thuật xử lý song song | `nt538/` | 10 thuật toán | 11 PNG | *(Không làm)* | *(Không làm)* | ✔ Hoàn tất |
| **CE118** — Thiết kế luận lý số | `ce118/` | 4 chương (593 dòng) | 16 PNG | 4 file (120 câu) | *(Không làm)* | ✔ Hoàn tất |
| **CE124** — Các thiết bị & mạch điện tử | `ce124/` | 8 file / 7 chương (773 dòng) | 12 PNG | 8 file (240 câu) | 6 đề (40 TN + 4 TL/đề) | ✔ Hoàn tất |
| **NT209** — Lập trình hệ thống | `nt209/` | 5 chương (768 dòng) | 5 PNG | 5 file (175 câu) | *(Không làm)* | ✔ Hoàn tất |
| **Tổng cộng** | **5 thư mục** | **36 tài liệu** | **68 PNG** | **26 bộ (859 câu)** | **12 đề (480 TN + 48 TL)** | **100%** |

## Kiểm tra chất lượng tổng hợp
- [x] `validate_json.py`: **38/38 file JSON PASS, 0 FAIL** *(3 cảnh báo minor `longest-option bias` ở `ce224/trac_nghiem/chuong_03, 04, 07.json` từ bản cũ)*.
- [x] Kiểm tra ảnh Markdown: **41 file `.md`, 65 tham chiếu ảnh, 0 liên kết hỏng**.
- [x] Tỷ lệ trùng lặp đề thi vs trắc nghiệm chương: **CE224 = 0/240 (0.00%)**, **CE124 = 0/240 (0.00%)**.
- [x] Không chỉnh sửa, xóa hay đổi tên bất kỳ file gốc nào trong 5 thư mục môn học.

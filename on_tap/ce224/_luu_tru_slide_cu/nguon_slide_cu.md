# Tổng Hợp Nguồn & Rà Soát Chất Lượng — CE224 (Thiết Kế Hệ Thống Nhúng)

> Cập nhật sau khi hoàn tất bổ sung Chương 2, cân bằng `chuong_08.json`, mở rộng 6 đề thi (`CE224-10`) lên **40 câu trắc nghiệm + 4 câu tự luận** mỗi đề và rà soát lại toàn bộ (`CE224-11`). Mọi số liệu dưới đây được kiểm chứng trực tiếp bằng script trên các file trong `CK1/on_tap/ce224/` và thư mục gốc `CK1/Thiết kế hệ thống nhúng/`.

## 1. Danh mục tài liệu gốc

Thư mục gốc: `CK1/Thiết kế hệ thống nhúng/` (không chỉnh sửa, xóa hay đổi tên file gốc).

| File gốc | Kích thước | Ánh xạ tài liệu ôn tập |
| --- | ---: | --- |
| `CE224 - Tuan 1.pptx` | 1.1M | `ly_thuyet/chuong_01.md`, `trac_nghiem/chuong_01.json` |
| `Chuong 2 - To chuc He thong nhung (CE224).pptx.pdf` | 1.7M | `ly_thuyet/chuong_02.md`, `trac_nghiem/chuong_02.json` |
| `CE224 - Tuan 3.pptx` | 1.1M | `ly_thuyet/chuong_03.md`, `trac_nghiem/chuong_03.json` |
| `CE224 - Tuan 4.pptx` | 1.3M | `ly_thuyet/chuong_04.md`, `trac_nghiem/chuong_04.json` |
| `CE224 - Tuan 5.pptx` | 1.1M | `ly_thuyet/chuong_05.md`, `trac_nghiem/chuong_05.json` |
| `CE224 - Tuan 6.pptx` | 1.3M | `ly_thuyet/chuong_06.md`, `trac_nghiem/chuong_06.json` |
| `CE224 - Tuan 7.pptx` | 1.1M | `ly_thuyet/chuong_07.md`, `trac_nghiem/chuong_07.json` |
| `CE224 - Tuan 8.pptx` | 1.3M | `ly_thuyet/chuong_08.md`, `trac_nghiem/chuong_08.json` |
| `CE224 - Tuan 9.pptx` | 1.3M | `ly_thuyet/chuong_09.md`, `trac_nghiem/chuong_09.json` |

- **Lưu ý nguồn `Tuan 0`:** Trước đây có `CE224 - Tuan 0.pptx` (563K, đã được dùng cho thông tin môn học/cấu trúc thi ở đầu `ly_thuyet/chuong_01.md`), hiện **không còn trong thư mục gốc** `CK1/Thiết kế hệ thống nhúng/`.
- **Lưu ý nguồn `Tuan 10`:** `CE224 - Tuan 10.pptx` **chưa có** trong thư mục gốc nên chưa có nội dung chương 10.

## 2. Nguồn ngoài thực sự đã đọc

- Không sử dụng nguồn ngoài bổ sung (0 dòng gắn nhãn `[Bổ sung]` trên toàn bộ 9 file lý thuyết `chuong_01.md`..`chuong_09.md`). Toàn bộ nội dung lý thuyết, câu hỏi trắc nghiệm và đề thi bám sát các file tài liệu gốc liệt kê ở Mục 1.

## 3. Thống kê tài liệu đã tạo

### 3.1. Lý thuyết (`ly_thuyet/`)

| File | Số dòng |
| --- | ---: |
| `chuong_01.md` | 221 |
| `chuong_02.md` | 217 |
| `chuong_03.md` | 215 |
| `chuong_04.md` | 231 |
| `chuong_05.md` | 252 |
| `chuong_06.md` | 191 |
| `chuong_07.md` | 253 |
| `chuong_08.md` | 245 |
| `chuong_09.md` | 202 |
| **Tổng** | **2.027 dòng (9 chương)** |

### 3.2. Trắc nghiệm chương (`trac_nghiem/`)

Tổng cộng: **324 câu hỏi** trên 9 file JSON (kèm 9 file HTML offline tương ứng). Toàn bộ 9 file đều **PASS** `validate_json.py`.

| File | Số câu | Phân bố độ khó (`nhan_biet` / `hieu_ap_dung` / `van_dung`) | Phân bố `answer_index` (`0`/`1`/`2`/`3`) |
| --- | ---: | --- | --- |
| `chuong_01.json` | 40 | 16 / 16 / 8 | 10 / 10 / 10 / 10 |
| `chuong_02.json` | 36 | 14 / 15 / 7 | 9 / 9 / 9 / 9 |
| `chuong_03.json` | 36 | 14 / 15 / 7 | 9 / 10 / 9 / 8 |
| `chuong_04.json` | 35 | 14 / 14 / 7 | 9 / 9 / 9 / 8 |
| `chuong_05.json` | 36 | 14 / 15 / 7 | 9 / 9 / 9 / 9 |
| `chuong_06.json` | 36 | 14 / 15 / 7 | 9 / 9 / 9 / 9 |
| `chuong_07.json` | 35 | 14 / 14 / 7 | 9 / 9 / 9 / 8 |
| `chuong_08.json` | 35 | 14 / 14 / 7 | 9 / 9 / 9 / 8 *(đã cân bằng lại)* |
| `chuong_09.json` | 35 | 14 / 14 / 7 | 9 / 9 / 9 / 8 |

### 3.3. Đề luyện thi (`de_thi/`)

Tổng cộng: **6 đề** (mỗi đề gồm **40 câu trắc nghiệm + 4 câu tự luận** = **240 câu trắc nghiệm** và **24 câu tự luận**, kèm 6 file HTML offline tương ứng). Toàn bộ 6 đề đều **PASS** `validate_json.py` và **không còn cảnh báo** (`longest-option bias` hoặc tham chiếu chữ cái A/B/C/D trong `explanation`).

Mỗi đề đều giữ nguyên 24 câu trắc nghiệm cũ và 4 câu tự luận cũ, đồng thời bổ sung **16 câu mới** (trong đó có ít nhất **4 câu về Chương 2** và phần còn lại phủ đều các chương 1, 3–9).

| File | MC | Tự luận | Phân bố độ khó MC (`nhan_biet` / `hieu_ap_dung` / `van_dung`) | Phân bố `answer_index` (`0`/`1`/`2`/`3`) | Đáp án dài nhất tuyệt đối | Trùng chính xác với file chương |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| `de_01.json` | 40 | 4 | 16 / 16 / 8 | 10 / 10 / 10 / 10 | 11 / 40 (27,5%) | 0 / 40 (0,0%) |
| `de_02.json` | 40 | 4 | 16 / 16 / 8 | 10 / 10 / 10 / 10 | 7 / 40 (17,5%) | 0 / 40 (0,0%) |
| `de_03.json` | 40 | 4 | 16 / 17 / 7 | 10 / 10 / 10 / 10 | 14 / 40 (35,0%) | 0 / 40 (0,0%) |
| `de_04.json` | 40 | 4 | 16 / 16 / 8 | 10 / 10 / 10 / 10 | 10 / 40 (25,0%) | 0 / 40 (0,0%) |
| `de_05.json` | 40 | 4 | 16 / 16 / 8 | 10 / 10 / 10 / 10 | 16 / 40 (40,0%) | 0 / 40 (0,0%) |
| `de_06.json` | 40 | 4 | 16 / 16 / 8 | 10 / 10 / 10 / 10 | 8 / 40 (20,0%) | 0 / 40 (0,0%) |

- Các câu tính toán mới trong `de_01`..`de_06` đã được kiểm chứng bằng script Python `hinh/script/verify_de_ch2_add.py` (PASS).

### 3.4. Hình minh họa (`hinh/`)

- Đã tạo **24 hình PNG** phục vụ lý thuyết và câu hỏi cho cả 9 chương 1–9 (kèm thư mục `hinh/script/`).

## 4. Kết quả kiểm tra schema & tỷ lệ trùng câu

- **`validate_json.py` — Đề thi (`de_01..de_06.json`):** `6/6 PASS`, **0 cảnh báo** (đã xử lý xong `longest-option bias` ở `de_02.json`: giảm từ `13/24 = 54,2%` xuống `7/40 = 17,5%`).
- **`validate_json.py` — Trắc nghiệm chương (`chuong_01..chuong_09.json`):** `9/9 PASS` (`chuong_08.json` đã sửa phân bố `answer_index` từ `7/16/9/3` thành `9/9/9/8`).
- **Trùng chính xác giữa đề thi và trắc nghiệm chương:** `0 / 240` (**0,0%**, đạt yêu cầu `<= 20%`). Có 2 cặp tương tự cao (`>= 0,85`) do cùng chủ đề thuật ngữ nhưng khác câu hỏi/đáp án.
- **Trùng chính xác giữa từng cặp đề thi (`de_01`..`de_06`, 15 cặp):** `0` câu trùng trên mọi cặp (**0,0%**).

## 5. Danh mục thiếu & lưu ý chất lượng

### 5.1. Tài liệu gốc
- **`CE224 - Tuan 0.pptx`:** Không còn trong thư mục gốc `CK1/Thiết kế hệ thống nhúng/` (nội dung giới thiệu môn học/cấu trúc thi đã lưu trong đầu `ly_thuyet/chuong_01.md`).
- **`CE224 - Tuan 10.pptx`:** Chưa có trong thư mục gốc nên chưa có nội dung chương 10.

### 5.2. Lưu ý chất lượng còn lại
- Ba file trắc nghiệm chương (`chuong_03.json`: `22/36`, `chuong_04.json`: `17/35`, `chuong_07.json`: `18/35`) vẫn còn cảnh báo `longest-option bias` ở `validate_json.py` (không ảnh hưởng tính đúng/sai, có thể rà soát lại nếu cần).
- Cả 6 đề thi `de_01..de_06.json` và HTML tương ứng đều sạch cảnh báo và sẵn sàng ôn luyện.

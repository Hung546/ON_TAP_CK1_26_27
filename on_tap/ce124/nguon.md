# Tổng Hợp Nguồn & Rà Soát Chất Lượng — CE124 (Các Thiết Bị và Mạch Điện Tử)

## 1. Danh mục tài liệu gốc đã đọc

Thư mục gốc: `CK1/Thiết kế mạch điện tử/` (14 file PDF = 475 trang + 1 file DOCX, không sửa/xóa/đổi tên file gốc).

| File gốc | Ghi chú số chương bên trong | Ánh xạ tài liệu ôn tập |
| :--- | :--- | :--- |
| `Buổi 01. Chương 01 - Đại cương và các linh kiện điện tử cơ bản.pdf` | Ch.1 | `ly_thuyet/chuong_01.md`, `trac_nghiem/chuong_01.json` |
| `Buồi 02. Chương 02 - Diode.pdf` | Ch.2 | `ly_thuyet/chuong_02.md`, `trac_nghiem/chuong_02.json` |
| `Buồi 03. Chương 03 - Transistor.pdf` | Ch.3 | `ly_thuyet/chuong_03.md`, `trac_nghiem/chuong_03.json` |
| `Buồi 04. Chương 04 - Transistor tt.pdf` | Ch.4 | `ly_thuyet/chuong_04.md`, `trac_nghiem/chuong_04.json` |
| `Buổi 05. Chương 05 - Transistor hiệu ứng trường (FET).pdf` | Ch.5 | `ly_thuyet/chuong_05.md`, `trac_nghiem/chuong_05.json` |
| `Buổi 06. Chương 05 - Transistor hiệu ứng trường (FET) (tt).pdf` | Bài tập FET | `ly_thuyet/chuong_05.md`, `trac_nghiem/chuong_05.json` |
| `Buổi 07 -TestGK.pdf` | Ngân hàng GK (80 tr) | Tham chiếu dạng câu hỏi Ch.1–Ch.5 |
| `Buổi 08. Chương 6 - Mạch khuếch đại thuật toán Opamp.pdf` | Ch.6 | `ly_thuyet/chuong_06_opamp_cb.md`, `trac_nghiem/chuong_06_opamp_cb.json` |
| `Buổi 09. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` | **Ch.7** *(lệch số chương)* | `ly_thuyet/chuong_06_opamp_cb.md`, `trac_nghiem/chuong_06_opamp_cb.json` |
| `Buổi 10. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` | **Ch.8** *(lệch số chương)* | `ly_thuyet/chuong_06_ung_dung.md`, `trac_nghiem/chuong_06_ung_dung.json` |
| `Buổi 11. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` | **Ch.9** *(lệch số chương)* | `ly_thuyet/chuong_06_ung_dung.md`, `trac_nghiem/chuong_06_ung_dung.json` |
| `Buổi 12 - Ôn tập chương 6.pdf` | Ôn tập Ch.6 | `ly_thuyet/chuong_06_ung_dung.md` |
| `Buổi 13. Chương 7 - Mạch lọc.pdf` | **Ch.9** *(trùng Buổi 11)* | `ly_thuyet/chuong_07.md`, `trac_nghiem/chuong_07.json` |
| `Buổi 14. Chương 7 - Mạch lọc tt (lọc tích cực).pdf` | **Ch.11** *(lệch số chương)* | `ly_thuyet/chuong_07.md`, `trac_nghiem/chuong_07.json` |
| `đề thi CK -HKII-2024-2025-hoàn chỉnh.docx` | Tiêu đề bên trong: **HKI 2024–2025** (75 phút, 6 đ TN + 4 đ TL 2 bài) | Tham chiếu dạng đề thi thật |

## 2. Thống kê sản phẩm đã tạo

- **Lý thuyết (`ly_thuyet/`):** **8 file** (773 dòng) covering Ch.1–Ch.7 (`chuong_06` tách thành `opamp_cb` và `ung_dung`).
- **Hình vẽ (`hinh/`):** **12 hình PNG** (mạch điện `schemdraw` + đặc tuyến/đường tải/Bode `matplotlib`), **0 liên kết ảnh hỏng**.
- **Trắc nghiệm (`trac_nghiem/`):** **8 file JSON + 8 file HTML**, tổng **240 câu** (30 câu/file, `12/12/6`, `8/8/7/7`), **`validate_json.py` 8/8 PASS, 0 cảnh báo**.
- **Đề luyện thi (`de_thi/`):** **6 đề JSON + 6 file HTML**, mỗi đề **40 TN + 4 TL** (tổng **240 TN + 24 TL**), `16/16/8`, `10/10/10/10`, **`validate_json.py` 6/6 PASS, 0 cảnh báo**.
- **Tỷ lệ trùng câu:**
  - Giữa đề thi và trắc nghiệm chương: **`0 / 240 (0,00%)`** (đạt yêu cầu `≤ 20%`).
  - Giữa các đề thi (`de_01`..`de_06`, 15 cặp): **`0` câu trùng**.

## 3. Kết quả kiểm chứng tính toán bằng Python

- `hinh/script/verify_theory_calc.py`: **51/51 PASS**.
- `hinh/script/verify_quizzes.py`: **166/166 assertions PASS** (141 câu tính toán; đã sửa `ce124_c07_q29` từ `7.28 kHz` → `7.12 kHz`).
- `hinh/script/verify_exams.py`: **144/144 câu tính toán TN PASS**, kiểm chứng 24 bài TL và biểu điểm (4,0 đ/đề) **0 lỗi**.

## 4. Lỗi gốc trong slide đã ghi chú minh bạch

- `Buồi 02` tr. 49 (bài Zener): hình slide không ghi giá trị nguồn $V_i$ → bài mẫu ghi rõ giả thiết $V_i = 30\,\text{V}$.
- `Buồi 03` tr. 20: ghi thiếu dấu chia ở $\beta = \alpha(1-\alpha)$ → đúng là $\beta = \alpha/(1-\alpha)$.
- `Buồi 03` tr. 73: ghi nhầm `3.59 Ohm` thay vì `3.59 kΩ`.
- `Buổi 05` tr. 36: ghi nhầm "D-MOSFET" trong mục cấu tạo E-MOSFET.
- `Buổi 09` tr. 8: ghi nhầm Voltage Follower là trường hợp đặc biệt của mạch đảo → đúng là mạch **không đảo**.

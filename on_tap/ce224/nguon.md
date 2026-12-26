# Tổng Hợp Nguồn & Rà Soát Chất Lượng — CE224 (Cập Nhật Theo 4 File DOCX Giảng Viên)

> **Cập nhật:** 2026-12-26 — **Bám sát 100% phạm vi 4 file `.docx` mới** do giảng viên dặn đề thi chỉ ra đúng trong các tài liệu này.
> **Lưu trữ bản cũ:** Toàn bộ tài liệu biên soạn theo slide `.pptx` trước đây đã được giữ an toàn tại `_luu_tru_slide_cu/` (tách khỏi trang chủ `index.html` để tránh học lệch phạm vi).

## 1. Nguồn chính thức duy nhất đang dùng

Thư mục gốc: `CK1/Thiết kế hệ thống nhúng/` (không sửa, xóa hay đổi tên file gốc):

| File gốc | Vai trò |
| :--- | :--- |
| `CE224_On_tap.docx` *(V5, 12 chuyên đề + bài tích hợp + đáp số tự luyện)* | Quy định toàn bộ phạm vi lý thuyết, công thức, nhãn `[MỞ RỘNG]`, bài tích hợp băng tải |
| `CE224_De_tham_khao_A_B.docx` | Hướng dẫn tự luận chuẩn chấm `2,50 điểm` (`a: 1,00`, `b: 1,00`, `c: 0,50`) kèm sơ đồ |
| `CE224_De_A.docx` | Đề tham khảo gốc A — **75 phút**, không tài liệu, được dùng máy tính cầm tay, **30 TN (7,5 đ) + 1 TL (2,5 đ)** |
| `CE224_De_B.docx` | Đề tham khảo gốc B — **75 phút**, không tài liệu, được dùng máy tính cầm tay, **30 TN (7,5 đ) + 1 TL (2,5 đ)** |

## 2. Sản phẩm ôn tập hiện hành (`on_tap/ce224/`)

### 2.1. Lý thuyết (`ly_thuyet/` — 5 file `.md` + 5 file `.html`)
1. `01_tin_hieu_va_phan_cung.md` — Chuyên đề 1–4 (sơ đồ khối, ADC, Timer/tràn `[MỞ RỘNG]`, Cache trực tiếp/AMAT + Flash/SRAM, chống dội, bit GPIO).
2. `02_giao_tiep_va_fsm.md` — Chuyên đề 5–6 (UART 8N1, SPI, I2C, CRC, framing, DMA/cache coherency, FSM, FIFO, ring buffer).
3. `03_thoi_gian_thuc_va_pipeline.md` — Chuyên đề 7–9 (lịch tác vụ, `R`, deadline, `U`, jitter, semaphore đếm, deadlock, ISR/queue, race condition, `volatile`, pipeline, đa lõi).
4. `04_iot_pin_va_kiem_thu.md` — Chuyên đề 10–12 (buffer mất mạng `[MỞ RỘNG]`, gateway, MQTT chống trùng, dòng/pin `[MỞ RỘNG]`, `R_max`, watchdog, đo log, mất điện).
5. `05_bai_tich_hop_va_tu_luan_mau.md` — Bài tích hợp *bộ đếm băng tải* + mẫu giải chuẩn Đề A & B kèm rubric + bảng đính chính 5 giải thích gốc + checklist 30 giây.

### 2.2. Hình vẽ (`hinh/`)
- **14 sơ đồ gốc** trích trực tiếp từ `.docx` (`docx_cd01_so_do_khoi.png` .. `docx_cd12_kiem_thu.png`, `docx_de_a_fifo.png`, `docx_de_b_counter_uart.png`).

### 2.3. Trắc nghiệm luyện tập theo 4 nhóm chuyên đề (`trac_nghiem/` — 4 bộ, 128 câu mới)
| File | Phạm vi | Số câu | Độ khó (`NB/HAD/VD`) | Đáp án (`0/1/2/3`) | Kiểm chứng |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `nhom_01_tin_hieu_phan_cung.json` / `.html` | CĐ 1–4 | 32 | `12 / 12 / 8` | `8 / 8 / 8 / 8` | PASS (0 cảnh báo) |
| `nhom_02_giao_tiep_fsm.json` / `.html` | CĐ 5–6 | 32 | `12 / 12 / 8` | `8 / 8 / 8 / 8` | PASS (0 cảnh báo) |
| `nhom_03_thoi_gian_thuc.json` / `.html` | CĐ 7–9 | 32 | `12 / 12 / 8` | `8 / 8 / 8 / 8` | PASS (0 cảnh báo) |
| `nhom_04_iot_pin_kiem_thu.json` / `.html` | CĐ 10–12 | 32 | `12 / 12 / 8` | `8 / 8 / 8 / 8` | PASS (0 cảnh báo) |

### 2.4. Đề thi tương tác (`de_thi/` — 6 đề chuẩn 75 phút · 30 TN + 1 TL)
| File | Loại | Thời gian / điểm | Đáp án (`0/1/2/3`) | Kiểm chứng |
| :--- | :--- | :---: | :---: | :---: |
| `de_a_goc.json` / `.html` | **Đề tham khảo gốc A** (nguyên văn) | 75 phút · `7,5 / 2,5` | `8 / 8 / 7 / 7` | PASS (0 cảnh báo) |
| `de_b_goc.json` / `.html` | **Đề tham khảo gốc B** (nguyên văn) | 75 phút · `7,5 / 2,5` | `8 / 8 / 7 / 7` | PASS (0 cảnh báo) |
| `de_luyen_01.json` / `.html` | Đề luyện mô phỏng 01 (TL: bộ đếm + UART) | 75 phút · `7,5 / 2,5` | `8 / 8 / 7 / 7` | PASS (0 cảnh báo) |
| `de_luyen_02.json` / `.html` | Đề luyện mô phỏng 02 (TL: IoT buffer + pin) | 75 phút · `7,5 / 2,5` | `8 / 8 / 7 / 7` | PASS (0 cảnh báo) |
| `de_luyen_03.json` / `.html` | Đề luyện mô phỏng 03 (TL: ADC/SPI → FIFO RAM) | 75 phút · `7,5 / 2,5` | `8 / 8 / 7 / 7` | PASS (0 cảnh báo) |
| `de_luyen_04.json` / `.html` | Đề luyện mô phỏng 04 (TL: lấy mẫu + FSM + PWM/UART) | 75 phút · `7,5 / 2,5` | `8 / 8 / 7 / 7` | PASS (0 cảnh báo) |

## 3. Đính chính 5 dòng giải thích gốc trong `CE224_De_A.docx` & `CE224_De_B.docx`

Toàn bộ **60 chữ cái trong bảng đáp án gốc đều đúng**; tuy nhiên 5 dòng giải thích trong file `.docx` gốc bị diễn giải nhầm (đã đính chính & ghi chú rõ trong `de_a_goc.json`, `de_b_goc.json` và `05_bai_tich_hop_va_tu_luan_mau.md`):
- **Đề A · Câu 11 (`C` = 20 ms):** gốc ghi nhầm sang `2400 bit/s` (`200 ms`), thực tế đề cho `2400 byte/s` (`48/2400 = 20 ms`).
- **Đề A · Câu 17 (`C` = 10 ms):** gốc ghi nhầm "các nhánh song song", thực tế là `3 + max(4, 7) = 10 ms` (1 nhánh).
- **Đề A · Câu 18 (`C` = R):** gốc ghi nhầm "theo thứ tự phụ thuộc", thực tế là FIFO `[P,Q,R] → [R,S] → R`.
- **Đề A · Câu 23 (`D` = Semaphore đếm 2):** gốc ghi lẫn "token/bucket".
- **Đề B · Câu 16 (`B` = X):** gốc ghi nhầm "theo phụ thuộc", thực tế là FSM vòng `(1 + 5) mod 3 = 0 → X`.

## 4. Kết quả kiểm chứng tự động
- `hinh/script/verify_docx_quizzes.py`: **73/73** câu tính toán PASS, **0** từ khóa ngoài phạm vi, **0** trùng Đề A/B gốc.
- `hinh/script/verify_docx_exams.py`: **64/64** câu tính toán TN + 4 bài TL PASS, **0** từ khóa ngoài phạm vi, **0** trùng/gần trùng (`>= 0.85`) trên cả 15 cặp đề.
- `validate_json.py`: **10/10 file JSON hiện hành của CE224 PASS, 0 cảnh báo**.

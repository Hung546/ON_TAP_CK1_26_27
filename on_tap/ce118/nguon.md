# Nguồn tài liệu và báo cáo kiểm tra — CE118 (Thiết kế luận lý số)

> **Mã môn đối chiếu trên slide:** `CE_118` (khớp với `CE118`).  
> **Thư mục nguồn gốc (không chỉnh sửa/xóa/đổi tên):** `/home/hung/UIT/CK1/Thiết kế luận lí số/` (7 file PDF, tổng **230 trang**).  
> **Đề thi luyện tập:** **Không tạo** cho CE118 theo đúng quy tắc trong `PLAN.md`.

---

## 1. Bảng ánh xạ nguồn gốc → sản phẩm

| Chương | File PDF gốc | Số trang | Lý thuyết | Số dòng | Hình vẽ (PNG) | Trắc nghiệm | Số câu | HTML tương tác |
| :-: | :--- | :-: | :--- | :-: | :-: | :--- | :-: | :--- |
| **Ch.1** | `Chapter01_Sequential Logic-advanced .pdf` *(có dấu cách thừa trước `.pdf`)* | 66 | [chuong_01.md](ly_thuyet/chuong_01.md) | 179 | 4 | [chuong_01.json](trac_nghiem/chuong_01.json) | 30 | [chuong_01.html](trac_nghiem/chuong_01.html) |
| **Ch.2** | `Chapter02_StorageComponents - Part1.pdf` (31 tr)<br>`Chapter02_StorageComponents - Part2.pdf` (12 tr) | 43 | [chuong_02.md](ly_thuyet/chuong_02.md) | 142 | 4 | [chuong_02.json](trac_nghiem/chuong_02.json) | 30 | [chuong_02.html](trac_nghiem/chuong_02.html) |
| **Ch.3** | `Chapter03_RegisterTransferDesign_Part1.pdf` (21 tr)<br>`Chapter03_RegisterTransferDesign_Part2.pdf` (36 tr)<br>`Chapter03_RegisterTransferDesign_Part3.pdf` (25 tr) | 82 | [chuong_03.md](ly_thuyet/chuong_03.md) | 136 | 4 | [chuong_03.json](trac_nghiem/chuong_03.json) | 30 | [chuong_03.html](trac_nghiem/chuong_03.html) |
| **Ch.4** | `Chapter04_ProcessorDesign.pdf` | 39 | [chuong_04.md](ly_thuyet/chuong_04.md) | 136 | 4 | [chuong_04.json](trac_nghiem/chuong_04.json) | 30 | [chuong_04.html](trac_nghiem/chuong_04.html) |
| **Tổng** | **7 PDF** | **230** | **4 file** | **593** | **16 ảnh** | **4 JSON** | **120** | **4 HTML** |

---

## 2. Danh sách hình vẽ (`ce118/hinh/` kèm script trong `ce118/hinh/script/`)
- `gen_ch01.py` → `c01_latch_ff_timing.png`, `c01_fsm_moore_mealy.png`, `c01_implication_table.png`, `c01_kmap_mod3.png`.
- `gen_ch02.py` → `c02_ripple_counter_timing.png`, `c02_ram_expansion.png`, `c02_stack_fifo_ram.png`, `c02_datapath_ones_counter.png`.
- `gen_ch03.py` → `c03_asm_sra.png`, `c03_left_edge_sra.png`, `c03_compat_graph_sra.png`, `c03_scheduling_sra.png`.
- `gen_ch04.py` → `c04_addressing_modes.png`, `c04_instruction_cycle.png`, `c04_risc_pipeline_forwarding.png`, `c04_risc_branch_prediction.png`.

---

## 3. Kết quả kiểm tra chất lượng
- **Kiểm chứng tính toán bằng Python:** Toàn bộ các phép tính ở 24 câu `van_dung` (số FF, chu kỳ/tần số/duty cycle clock, chuỗi kích thích `T-FF`, trễ Ripple Counter và `F_max`, ghép chip RAM và Decoder, mô phỏng FIFO, xấp xỉ SRA, đỉnh lifetime Left-edge, `mobility` & số chu kỳ scheduling, số chu kỳ & speedup pipeline RISC có/không data-forwarding và branch prediction) đều **PASS assertion**.
- **Kiểm tra schema (`on_tap/scripts/validate_json.py`):**

| File JSON | Trạng thái | Số câu | Phân bố đáp án `0/1/2/3` | Phân bố mức độ | Cảnh báo |
| :--- | :-: | :-: | :---: | :---: | :-: |
| `chuong_01.json` | ✔ PASS | 30 | `{0: 8, 1: 8, 2: 7, 3: 7}` | `12 / 12 / 6` (40/40/20%) | 0 |
| `chuong_02.json` | ✔ PASS | 30 | `{0: 8, 1: 8, 2: 7, 3: 7}` | `12 / 12 / 6` (40/40/20%) | 0 |
| `chuong_03.json` | ✔ PASS | 30 | `{0: 8, 1: 8, 2: 7, 3: 7}` | `12 / 12 / 6` (40/40/20%) | 0 |
| `chuong_04.json` | ✔ PASS | 30 | `{0: 8, 1: 8, 2: 7, 3: 7}` | `12 / 12 / 6` (40/40/20%) | 0 |

---

## 4. Lưu ý đối chiếu slide gốc
1. **Lỗi chính tả nhỏ phát hiện trên slide Chương 1 (đã ghi chú trong `chuong_01.md`):**
   - `p54–p55` (Encoding B, bộ đếm Modulo-3): slide ghi `Q1(next)` có hạng tử `Q1'Q0'C'D'`, trong khi theo bảng trạng thái khi `CD = 0X` giữ nguyên `S1 (00)` nên hạng tử đúng là `Q1'Q0'CD'`.
   - `p61 & p64`: biểu thức `J0` gõ lặp `Q1D'` hai lần thay vì `Q1D + Q1'D'`.
2. **Quy ước Stack trên RAM 1K (`Ch.2 P1, p28`):** slide quy định `Full` khi `Top = 1023` nên ô nhớ `1023` không bao giờ được nạp.
3. **Phạm vi môn:** Slide bắt đầu từ *Sequential Logic – Advanced* (`Ch.1`), nên phần đại số Boole và K-map được minh họa trực tiếp từng bước trong ví dụ rút gọn bộ đếm Modulo-3 ở `chuong_01.md`.
4. **Nguồn ngoài:** Không sử dụng nguồn web ngoài (các đề CE118 cũ trên Studocu trước mốc 2024 theo ghi chú trong `00_ke_hoach.md`).

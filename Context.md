# Context & Kế Hoạch Task — Bộ Tài Liệu Ôn Tập CK1 (UIT)

> **Cập nhật:** 2026-12-22
> **Quy tắc gốc:** [PLAN.md](./PLAN.md)
> **Quy ước đánh dấu:** `[x]` = đã hoàn thành · `[ ]` = chưa làm / cần thực hiện · `[~]` = đang có sẵn bản nháp nhưng cần rà soát/bổ sung.
> **Mỗi môn nằm trong một thư mục riêng biệt** bên trong `on_tap/`:
> - `on_tap/ce224/` — Thiết kế hệ thống nhúng (CE224)
> - `on_tap/nt538/` — Giải thuật xử lý song song và phân bố (NT538 — chỉ tài liệu theo thuật toán)
> - `on_tap/ce118/` — Thiết kế luận lý số (CE118 — không làm đề thi)
> - `on_tap/ce124/` — Các thiết bị và mạch điện tử (CE124)
> - `on_tap/nt209/` — Lập trình hệ thống (NT209 — không làm đề thi, chỉ dùng nguồn có sẵn)
>
> **Lưu ý:** Không sửa, xóa hay đổi tên bất kỳ file gốc nào trong các thư mục môn học. Sau khi hoàn thành mỗi task, đánh dấu `[x]` ngay vào file này và cập nhật `on_tap/tien_do.md`.

---

## 0. Hạ Tầng Dùng Chung (`on_tap/`)

- [x] `H01` — Thiết lập môi trường ảo Python `on_tap/.venv/` và cài đủ thư viện: `pymupdf`, `python-pptx`, `python-docx`, `matplotlib`, `numpy`, `schemdraw`, `networkx`, `graphviz`, `pillow` *(đã kiểm tra: toàn bộ `OK`)*.
- [x] `H02` — Có sẵn script sinh HTML `on_tap/scripts/build_html.py`, kiểm tra JSON `on_tap/scripts/validate_json.py`, và 3 template (`quiz.html`, `exam.html`, `index.html`).
- [x] `H03` — Khảo sát 4 môn ban đầu (CE224, NT538, CE118, CE124) trong `on_tap/00_ke_hoach.md`.
- [x] `H04` — Khảo sát bổ sung môn **NT209** (7 PDF, 272 trang) và file mới của **CE224** (`Chuong 2 - To chuc He thong nhung (CE224).pptx.pdf`, 64 trang); đã ghi nhận đầy đủ trong `Context.md` và `nguon.md` của từng môn.
- [x] `H05` — Cập nhật `on_tap/scripts/validate_json.py` & `build_html.py` hỗ trợ đầy đủ cả 5 môn (đã sinh `on_tap/index.html`).

---

## 1. Môn 1: CE224 — Thiết kế hệ thống nhúng (`on_tap/ce224/`)

**Thư mục gốc:** `Thiết kế hệ thống nhúng/` (hiện có: `Tuan 1`, `Chuong 2 (PDF 64 trang)`, `Tuan 3`..`Tuan 9`).
**Ghi chú phát hiện khi rà soát nhanh (2026-12-22):**
1. **Thiếu hoàn toàn Chương 2:** Chưa có `ly_thuyet/chuong_02.md`, hình vẽ Ch.2, `trac_nghiem/chuong_02.json` & `.html`.
2. **File `CE224 - Tuan 0.pptx` không còn trong thư mục gốc** (dù `chuong_01.md` & `nguon.md` có tham chiếu); vẫn thiếu `Tuan 10`.
3. **`trac_nghiem/chuong_08.json` lệch đáp án nặng:** `ans={0: 7, 1: 16, 2: 9, 3: 3}` (cần cân bằng lại ~`9/9/9/8`).
4. **Cảnh báo `longest-option bias`** từ `validate_json.py`:
   - `chuong_03.json`: 22/36 câu đáp án đúng dài nhất
   - `chuong_04.json`: 17/35 câu đáp án đúng dài nhất
   - `chuong_07.json`: 18/35 câu đáp án đúng dài nhất
   - `de_02.json`: 13/24 câu đáp án đúng dài nhất
5. **Đề thi `de_01`..`de_06` hiện có 24 TN + 4 TL/đề** — cần xác nhận/mở rộng lên **40 TN + 4 TL/đề** theo `PLAN.md` mục D và bổ sung câu hỏi từ Chương 2.

### 1.1. Các phần đã có sẵn (cần rà soát đối chiếu, sửa lỗi nếu có)
- [x] `CE224-01` — Đã biên soạn nháp `ly_thuyet/chuong_01, 03..09.md` (1.810 dòng, 8 chương) và 21 hình PNG kèm script.
- [x] `CE224-02` — Đã biên soạn nháp `trac_nghiem/chuong_01, 03..09.json` + `.html` (288 câu hỏi) và các script `verify_q_c01..c09.py`.
- [x] `CE224-03` — Đã biên soạn nháp `de_thi/de_01..de_06.json` + `.html` (6 đề × 24 TN + 4 TL) và `verify_de_01..06.py`.

### 1.2. Task bổ sung, rà soát và sửa lỗi CE224
- [x] `CE224-04` — Đọc toàn bộ `Chuong 2 - To chuc He thong nhung (CE224).pptx.pdf` (64 trang, render ảnh các trang có sơ đồ/hình/công thức) và lập bảng ánh xạ trùng lặp với Chương 1/3/7 (tránh lặp ý).
- [x] `CE224-05` — Soạn `on_tap/ce224/ly_thuyet/chuong_02.md` theo đúng cấu trúc `PLAN.md` mục A (mục tiêu → kiến thức trọng tâm ★ → cơ chế → ví dụ → lỗi hay nhầm → tóm tắt công thức, ghi số trang slide).
- [x] `CE224-06` — Vẽ hình minh họa cho Chương 2 vào `on_tap/ce224/hinh/` (kèm script trong `hinh/script/`), kiểm tra trực quan không đè chữ/nối sai.
- [x] `CE224-07` — Soạn `on_tap/ce224/trac_nghiem/chuong_02.json` (36 câu, phân bố 14/15/7, đáp án `9/9/9/9`, không longest-option bias), viết `verify_q_c02.py` kiểm tính toán, chạy `validate_json.py` và sinh `chuong_02.html`.
- [x] `CE224-08` — Rà soát & đối chiếu lại `ly_thuyet/chuong_01.md` và `chuong_03.md`..`chuong_09.md`: 0 liên kết ảnh hỏng, cập nhật tham chiếu Ch.2 ở `chuong_03.md`, ghi chú `Tuan 0` không còn trong thư mục gốc ở `chuong_01.md`.
- [x] `CE224-09` — Cân bằng lại `answer_index` của `trac_nghiem/chuong_08.json` từ `7/16/9/3` thành `9/9/9/8` và sinh lại `chuong_08.html`; chạy toàn bộ 15 script `verify_*.py` đều PASS. *(Ghi chú: 4 file cũ có cảnh báo minor `longest-option bias` sẽ được lưu ý trong `nguon.md`.)*
- [x] `CE224-10` — Rà soát `de_thi/de_01..de_06`: đã mở rộng từ 24 lên **40 câu TN + 4 câu TL/đề** (thêm 96 câu mới, mỗi đề ≥ 4 câu Ch.2), đáp án cân bằng tuyệt đối `10/10/10/10`, 0 cảnh báo `validate_json.py`, đã sửa `longest-option bias` ở `de_02.json`, tỷ lệ trùng 0.0%, đã chạy `verify_de_ch2_add.py` và sinh lại 6 file HTML.
- [x] `CE224-11` — Cập nhật `on_tap/ce224/nguon.md` với thống kê mới đầy đủ (9 chương, 324 câu TN, 6 đề × 40+4, 24 hình PNG, tình trạng `Tuan 0`/`Tuan 10`, kết quả validate & kiểm tra).

### 1.3. Cập nhật toàn bộ theo 4 file `.docx` mới của giảng viên *(2026-12-26)*
- [x] `CE224-12` — Đọc trọn bộ `CE224_On_tap.docx`, `CE224_De_tham_khao_A_B.docx`, `CE224_De_A.docx`, `CE224_De_B.docx`; trích xuất 14 sơ đồ gốc `docx_*.png`; lưu trữ bản slide cũ sang `_luu_tru_slide_cu/`.
- [x] `CE224-13` — Biên soạn lại 5 file lý thuyết bám sát 100% 4 file `.docx` (`01_tin_hieu_va_phan_cung.md` .. `05_bai_tich_hop_va_tu_luan_mau.md`) + xuất HTML (`0/15` ảnh hỏng).
- [x] `CE224-14` — Tạo 2 đề tham khảo gốc nguyên văn (`de_a_goc`, `de_b_goc`: **75 phút · 30 TN 7,5 đ + 1 TL 2,5 đ**), kiểm chứng & đính chính 5 dòng giải thích gốc bị diễn giải nhầm.
- [x] `CE224-15` — Tạo 4 bộ trắc nghiệm chuyên đề mới (`nhom_01`..`nhom_04`: 4 × 32 = **128 câu**, `8/8/8/8`, `73/73` tính toán PASS, 0 từ khóa ngoài phạm vi, 0 cảnh báo) + HTML.
- [x] `CE224-16` — Tạo 4 đề thi thử mô phỏng (`de_luyen_01`..`de_luyen_04`: chuẩn **75 phút · 30 TN + 1 TL**, `64/64` tính toán TN + 4 TL PASS, 0 trùng/gần trùng, 0 cảnh báo) + HTML.
- [x] `CE224-17` — Cập nhật `ce224/nguon.md`, rebuild toàn bộ `.md → .html` (38 file) và `on_tap/index.html` (`71/71` link hợp lệ, **10/10 JSON CE224 PASS, 0 cảnh báo**).

---

## 2. Môn 2: NT538 — Giải thuật xử lý song song và phân bố (`on_tap/nt538/`)

**Thư mục gốc:** `Giải thuật xử lí song song/` (`Lecture1.pptx`, `L2.pptx`, `L3.pptx`, `L4.pptx`, `L5.pptx`, `Slide-masterTheorem-1.pdf`).
**Quy định đặc biệt (`PLAN.md` mục B):** CHỈ tạo tài liệu theo từng thuật toán (`thuat_toan/<ten>.md`, mỗi file đúng **4 mục**: Ý tưởng thuật toán · Mã giả & giải thích · Tính độ phức tạp · Ví dụ từng bước kèm hình). **Không** tạo lý thuyết theo chương, **không** tạo trắc nghiệm, **không** tạo đề thi.

- [x] `NT538-01` — Kiểm tra mã nguồn/đọc đầy đủ các slide ít chữ của `L2`, `L3`, `L4`, `L5` và rà soát danh sách 10 thuật toán đầy đủ không sót; ghi chú trung thực các lỗi/typo trong slide gốc.
- [x] `NT538-02` — `thuat_toan/parallel_reduce.md` (kèm hình mảng/cây qua từng bước + script kiểm chứng).
- [x] `NT538-03` — `thuat_toan/prefix_sum.md` (Scan / chia để trị, kèm 2 hình + script).
- [x] `NT538-04` — `thuat_toan/parallel_fibonacci.md` (Fork-Join, cây DAG Work/Span, kèm hình + script).
- [x] `NT538-05` — `thuat_toan/matrix_multiplication.md` (lặp song song & đệ quy 8-way/binary-fold, kèm hình + script).
- [x] `NT538-06` — `thuat_toan/flatten.md` (dùng prefix sum, kèm hình + script).
- [x] `NT538-07` — `thuat_toan/tableau_edit_distance.md` (4-way & 9-way D&C, kèm hình + script).
- [x] `NT538-08` — `thuat_toan/parallel_filter.md` (Filtering / Packing, kèm hình + script).
- [x] `NT538-09` — `thuat_toan/parallel_quicksort.md` (dùng Filter partition, kèm hình + script).
- [x] `NT538-10` — `thuat_toan/parallel_mergesort.md` (Parallel Merge & Parallel Mergesort, kèm hình + script).
- [x] `NT538-11` — `thuat_toan/deterministic_parallelism.md` (priority write theo vòng `Θ(log n)`, Knuth shuffle / List contraction theo `L5.pptx`, kèm hình + script).
- [x] `NT538-12` — Tạo `on_tap/nt538/thuat_toan/README.md` (chỉ mục lục 10 thuật toán), `on_tap/nt538/nguon.md`, và chạy `verify_algorithms.py` (**10/10 PASS**).

---

## 3. Môn 3: CE118 — Thiết kế luận lý số (`on_tap/ce118/`)

**Thư mục gốc:** `Thiết kế luận lí số/` (7 PDF, 230 trang: `Chapter01`..`Chapter04`).
**Quy định (`PLAN.md`):** Lý thuyết + trắc nghiệm từng chương (JSON + HTML). **Không** tạo đề thi.

- [x] `CE118-01` — Khảo sát chi tiết nội dung & lập bảng ánh xạ trùng lặp; ghi chú trung thực các typo slide gốc (`Ch.1 p54–55`, `p61/p64`, `Ch.2 P1 p28`).
- [x] `CE118-02` — Lý thuyết `ly_thuyet/chuong_01.md` (179 dòng) + 4 hình PNG (`latch_ff_timing`, `fsm_moore_mealy`, `implication_table`, `kmap_mod3`).
- [x] `CE118-03` — Lý thuyết `ly_thuyet/chuong_02.md` (142 dòng) + 4 hình PNG (`ripple_counter_timing`, `ram_expansion`, `stack_fifo_ram`, `datapath_ones_counter`).
- [x] `CE118-04` — Lý thuyết `ly_thuyet/chuong_03.md` (136 dòng) + 4 hình PNG (`asm_sra`, `left_edge_sra`, `compat_graph_sra`, `scheduling_sra`).
- [x] `CE118-05` — Lý thuyết `ly_thuyet/chuong_04.md` (136 dòng) + 4 hình PNG (`addressing_modes`, `instruction_cycle`, `risc_pipeline_forwarding`, `risc_branch_prediction`).
- [x] `CE118-06` — Trắc nghiệm `trac_nghiem/chuong_01.json` + `.html` (30 câu, `8/8/7/7`, `12/12/6`, 0 cảnh báo).
- [x] `CE118-07` — Trắc nghiệm `trac_nghiem/chuong_02.json` + `.html` (30 câu, `8/8/7/7`, `12/12/6`, 0 cảnh báo).
- [x] `CE118-08` — Trắc nghiệm `trac_nghiem/chuong_03.json` + `.html` (30 câu, `8/8/7/7`, `12/12/6`, 0 cảnh báo).
- [x] `CE118-09` — Trắc nghiệm `trac_nghiem/chuong_04.json` + `.html` (30 câu, `8/8/7/7`, `12/12/6`, 0 cảnh báo).
- [x] `CE118-10` — Tạo `on_tap/ce118/nguon.md` và rà soát chất lượng toàn môn (24 câu `van_dung` kiểm chứng Python PASS, `validate_json.py` 4/4 PASS).

---

## 4. Môn 4: CE124 — Các thiết bị và mạch điện tử (`on_tap/ce124/`)

**Thư mục gốc:** `Thiết kế mạch điện tử/` (13 PDF, 469 trang + `đề thi CK -HKII-2024-2025-hoàn chỉnh.docx`).
**Quy định (`PLAN.md`):** Lý thuyết + trắc nghiệm từng chương (JSON + HTML) + **5–6 đề luyện thi** (40 TN + 4 TL/đề).

- [x] `CE124-01` — Đọc kỹ `đề thi CK -HKII-2024-2025-hoàn chỉnh.docx` (cấu trúc thật HKI 2024–2025: 75 phút, TN 6 đ + TL 2 bài 4 đ), `Buổi 07 -TestGK.pdf`, `Buổi 12 - Ôn tập chương 6.pdf`; đối chiếu lệch số chương ở Buổi 09–14.
- [x] `CE124-02` — Lý thuyết `ly_thuyet/chuong_01.md` (87 dòng, 1 hình).
- [x] `CE124-03` — Lý thuyết `ly_thuyet/chuong_02.md` (120 dòng, 3 hình).
- [x] `CE124-04` — Lý thuyết `ly_thuyet/chuong_03.md` (106 dòng, 2 hình).
- [x] `CE124-05` — Lý thuyết `ly_thuyet/chuong_04.md` (83 dòng, 1 hình).
- [x] `CE124-06` — Lý thuyết `ly_thuyet/chuong_05.md` (96 dòng, 1 hình).
- [x] `CE124-07` — Lý thuyết `ly_thuyet/chuong_06_opamp_cb.md` (91 dòng, 1 hình).
- [x] `CE124-08` — Lý thuyết `ly_thuyet/chuong_06_ung_dung.md` (90 dòng, 1 hình).
- [x] `CE124-09` — Lý thuyết `ly_thuyet/chuong_07.md` (100 dòng, 2 hình) + `verify_theory_calc.py` (**51 passed, 0 failed**).
- [x] `CE124-10` — Trắc nghiệm `chuong_01`..`chuong_04` (`.json` + `.html`, 4 × 30 = 120 câu, `12/12/6`, `8/8/7/7`, 0 cảnh báo `validate_json.py`).
- [x] `CE124-11` — Trắc nghiệm `chuong_05`, `chuong_06_opamp_cb`, `chuong_06_ung_dung`, `chuong_07` (`.json` + `.html`, 4 × 30 = 120 câu, `12/12/6`, `8/8/7/7`, 0 cảnh báo; `verify_quizzes.py` **166/166 PASS**).
- [x] `CE124-12` — Biên soạn đề luyện thi `de_01`..`de_03` (40 TN + 4 TL/đề, `16/16/8`, `10/10/10/10`, `.json` + `.html`, 0 cảnh báo).
- [x] `CE124-13` — Biên soạn đề luyện thi `de_04`..`de_06` (40 TN + 4 TL/đề, `16/16/8`, `10/10/10/10`, `.json` + `.html`, 0 cảnh báo; `verify_exams.py` **144/144 PASS**, trùng 0% với file chương & giữa các đề).
- [x] `CE124-14` — Tạo `on_tap/ce124/nguon.md` và rà soát chất lượng toàn môn.

---

## 5. Môn 5: NT209 — Lập trình hệ thống (`on_tap/nt209/`)

**Thư mục gốc:** `NT209/` (7 PDF, tổng 272 trang):
- `DeCuong.NT209-LapTrinhHeThong-LanDTH.pdf` (8 trang)
- `C2 - Bieu dien DL.pdf` (23 trang)
- `3- GioiThieuHopNgu.pdf` (46 trang)
- `Tuan04-machine-control.pdf` (53 trang)
- `Tuan05-machine-exercise.pdf` (30 trang)
- `Tuan06-machine-procedure.pdf` (55 trang)
- `Tuan07-8-9-procedure64-reverse.pdf` (57 trang)

**Quy định (`PLAN.md`):** Chỉ dùng các nguồn có sẵn (không dùng nguồn ngoài). Lý thuyết + trắc nghiệm từng chương (JSON + HTML). Dùng `gcc`/`objdump` (đã có sẵn trên máy) để biên dịch và đối chiếu hợp ngữ, giữ đúng cú pháp (Intel/AT&T, 32/64-bit) theo slide. **Không** tạo đề thi.

- [x] `NT209-01` — Khảo sát chi tiết toàn bộ 7 PDF (gồm đề cương `DeCuong.NT209`, cú pháp AT&T vs Intel, 32-bit vs 64-bit), lập bảng ánh xạ trùng lặp giữa các tuần và ghi nhận lỗi in ấn trong `C2 - Bieu dien DL.pdf`.
- [x] `NT209-02` — Lý thuyết `ly_thuyet/chuong_01_bieu_dien_dl.md` (176 dòng) + hình `ch01_endianness_ieee754.png`.
- [x] `NT209-03` — Lý thuyết `ly_thuyet/chuong_02_hop_ngu.md` (141 dòng, Intel & AT&T song song x86-64) + hình `ch02_registers_hierarchy.png`.
- [x] `NT209-04` — Lý thuyết `ly_thuyet/chuong_03_dieu_khien.md` (175 dòng, AT&T IA32/x86-64 + BT `Tuan05`) + hình `ch03_control_flow.png`.
- [x] `NT209-05` — Lý thuyết `ly_thuyet/chuong_04_thu_tuc_stack.md` (135 dòng, stack frame IA32) + hình `ch04_ia32_stack_frame.png`.
- [x] `NT209-06` — Lý thuyết `ly_thuyet/chuong_05_proc64_reverse.md` (141 dòng, x86-64 procedure + RE) + hình `ch05_x86_64_stack_and_call.png`.
- [x] `NT209-07` — Trắc nghiệm `trac_nghiem/chuong_01`..`chuong_03` (3 × 35 câu = 105 câu, `9/9/9/8`, `14/14/7`, `.json` + `.html`, 0 cảnh báo).
- [x] `NT209-08` — Trắc nghiệm `trac_nghiem/chuong_04`..`chuong_05` (2 × 35 câu = 70 câu, `9/9/9/8`, `14/14/7`, `.json` + `.html`, 0 cảnh báo).
- [x] `NT209-09` — Tạo `on_tap/nt209/nguon.md`, kiểm chứng `gcc 15.2.0`/`objdump` 9 hàm C ví dụ, thêm `nt209` vào `validate_json.py` & `build_html.py`.

---

## 6. Hoàn Thiện & Kiểm Tra Tổng Thể

- [x] `FIN-01` — Sinh lại `on_tap/index.html` liên kết đầy đủ cả 5 môn (CE224, NT538 thuật toán, CE118, CE124, NT209).
- [x] `FIN-02` — Chạy kiểm tra tổng hợp: `validate_json.py` **38/38 PASS, 0 FAIL** (3 cảnh báo minor `longest-option bias` ở file CE224 cũ), **0/65 liên kết ảnh hỏng** trên 41 file `.md`, **0% trùng** đề thi vs trắc nghiệm.
- [x] `FIN-03` — Cập nhật `on_tap/tien_do.md` và báo cáo tổng kết.

---

## Bảng Theo Dõi Nhanh

| Môn | Thư mục | Lý thuyết / Thuật toán | Trắc nghiệm | Đề thi | Trạng thái |
| --- | --- | :---: | :---: | :---: | --- |
| CE224 | `on_tap/ce224/` | 5/5 file docx *(14 hình gốc)* | 4/4 *(128 câu mới, 0 cảnh báo)* | 6/6 *(2 gốc + 4 thử, 75p · 30+1)* | ✔ Cập nhật theo 4 docx |
| NT538 | `on_tap/nt538/` | 10/10 thuật toán *(11 hình, 10/10 PASS)* | Không làm | Không làm | ✔ Hoàn tất |
| CE118 | `on_tap/ce118/` | 4/4 chương *(593 dòng, 16 hình)* | 4/4 *(120 câu, 0 cảnh báo)* | Không làm | ✔ Hoàn tất |
| CE124 | `on_tap/ce124/` | 8/8 file *(773 dòng, 12 hình)* | 8/8 *(240 câu, 0 cảnh báo)* | 6/6 *(40 TN + 4 TL/đề)* | ✔ Hoàn tất |
| NT209 | `on_tap/nt209/` | 5/5 chương *(768 dòng, 5 hình, gcc OK)* | 5/5 *(175 câu, 0 cảnh báo)* | Không làm | ✔ Hoàn tất |

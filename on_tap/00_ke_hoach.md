# Kế Hoạch Khảo Sát & Xây Dựng Bộ Tài Liệu Ôn Tập (Bước 1)

> **Trạng thái:** Đã hoàn thành Bước 1 (khảo sát toàn bộ 36 file đầu vào của 4 môn). **Chờ người dùng duyệt** các điểm mơ hồ trước khi bắt đầu tạo nội dung.
> **Nguồn yêu cầu:** [context.md](../context.md)

---

## 1. Kiểm Tra Mã Môn & File Đầu Vào

| STT | Tên thư mục gốc | Mã giả định | Mã ghi trong slide | Trạng thái | Số file | Tổng trang/slide |
| :-: | :--- | :---: | :---: | :--- | :-: | :-: |
| 1 | `Thiết kế hệ thống nhúng/` | `CE224` | **`CE224`** | ✔ Khớp | 9 PPTX | 320 slide |
| 2 | `Giải thuật xử lí song song/` | `NT538` | *(Không ghi — slide ghi `Parallel Algorithms: Theory and Practice`; PDF phụ ghi `CMPS 6610/4610`)* | ⚠ Cần xác nhận mã môn | 5 PPTX + 1 PDF | 197 slide + 12 trang |
| 3 | `Thiết kế luận lí số/` | `CE118` | **`CE_118`** | ✔ Khớp | 7 PDF | 230 trang |
| 4 | `Thiết kế mạch điện tử/` | `CE124` | *(Không ghi — slide ghi `Các Thiết Bị và Mạch Điện Tử`, GV Trịnh Lê Huy – Trần Quang Nguyên, Khoa KTMT – UIT)* | ⚠ Cần xác nhận mã môn | 13 PDF + 1 DOCX | 469 trang + 1 đề thi |

> **Lưu ý:** Không có file gốc nào bị sửa, xóa hoặc đổi tên. Tất cả 36 file đều đọc được cấu trúc/chữ; các trang/slide ít chữ (chứa sơ đồ/hình/công thức) sẽ được render ảnh qua `pdftoppm` / trích XML media để đọc đầy đủ khi làm từng task.

### Kiểm tra môi trường công cụ hiện tại
| Công cụ / Thư viện | Trạng thái | Ghi chú |
| :--- | :---: | :--- |
| `python3`, `pdftotext`, `pdfinfo`, `pdftoppm` | ✔ Có sẵn | Đủ khảo sát PDF & render trang ảnh |
| `pymupdf` (`fitz`), `python-pptx`, `python-docx` | ✖ Chưa cài | Cần tạo venv cục bộ (`Task_1`) |
| `schemdraw`, `matplotlib`, `numpy`, `networkx`, `graphviz`, `pillow` | ✖ Chưa cài | Bắt buộc cho vẽ mạch điện, đặc tuyến, FSM, cây đệ quy |
| `dot` (Graphviz binary), `libreoffice`, `unzip` | ✖ Chưa cài | PPTX/DOCX đọc được bằng Python `zipfile`; nếu không cài được `dot`, dùng `matplotlib`/`networkx`/Mermaid |

---

## 2. Danh Sách File, Chương & Phát Hiện Quan Trọng Từng Môn

### Môn 1: CE224 — Thiết kế hệ thống nhúng (`CK1/on_tap/ce224/`)

| File gốc | Slide | Chương / Chủ đề chính | Ghi chú |
| :--- | :-: | :--- | :--- |
| `CE224 - Tuan 0.pptx` | 22 | Giới thiệu môn, thang điểm, lộ trình 10 tuần, board STM32F407VET6, cấu trúc thi cuối kỳ | **Cấu trúc thi thật (s19):** 12 TN (6 đ) + 2 TL (4 đ), **được dùng tài liệu giấy** |
| `CE224 - Tuan 1.pptx` | 37 | **Chương 1:** Giới thiệu hệ thống nhúng, thành phần, ADC/DAC/PWM, board STM32F407, quy trình thiết kế | Đủ chữ (0 slide ít chữ) |
| *(Thiếu Tuần 2)* | — | *Theo Tuần 0 s8: Tổ chức hệ thống nhúng, Von Neumann/Harvard, các loại VXL (Ch.1–2)* | ⚠ **Thiếu file** — cần user xác nhận có bổ sung không |
| `CE224 - Tuan 3.pptx` | 36 | **Tuần 3 (Ch.2–3):** CPU, Cortex-M4, Pipeline, ILP, Cơ chế I/O, NVIC, Cache, AMAT, ART Accelerator | Có ví dụ tính AMAT (s29–30) |
| `CE224 - Tuan 4.pptx` | 39 | **Tuần 4 (Ch.3–4):** Hệ thống bus, AHB/APB, DMA, Bộ nhớ, Memory Map, Linker script, GPIO, UART, PWM, Gỡ lỗi | Có công thức Ohm, PWM, baud rate |
| `CE224 - Tuan 5.pptx` | 37 | **Tuần 5 (Ch.3–4):** DFG/CDFG, Biên dịch C→ARM Thumb, Mô hình bộ nhớ C, `volatile`, MPU, WCET, DWT, Kiểm thử | Có ví dụ đo DWT & bảng nguồn |
| `CE224 - Tuan 6.pptx` | 40 | **Tuần 6 (Ch.6–7):** RTOS, Đa nhiệm, Thread/Mutex/Deadlock, TCB, FreeRTOS STM32F407, RM & EDF, Priority Inversion | Có bài tính RM/EDF (s32–33) |
| `CE224 - Tuan 7.pptx` | 35 | **Tuần 7 (Ch.2, 7):** Đa vi xử lý, Định luật Amdahl, UMA/NUMA/Crossbar/Omega, Spinlock, MESI, Hu & Richard | Có bài tính Amdahl & định thời đa lõi |
| `CE224 - Tuan 8.pptx` | 37 | **Tuần 8 (Ch.4):** Hệ nhúng phân tán, OSI, Bus arbitration, UART/SPI/I²C/CAN/Ethernet, Không dây & IoT | Có công thức bit time / baud |
| `CE224 - Tuan 9.pptx` | 37 | **Tuần 9 (Ch.1, 8):** Design flow, HW/SW co-design, Đặc tả & QA, Ví dụ quản lý vào ra, Mô hình hoá FSM | Có FSM điều nhiệt, đèn giao thông, chống dội |
| *(Thiếu Tuần 10)* | — | *Theo Tuần 0 s9: Hệ thống nhúng trong IoT; báo cáo đồ án (Ch.5)* | ⚠ **Thiếu file** (một phần IoT đã có ở Tuần 8 s32–34) |

**Dạng bài tính toán & thiết kế (CE224):** Độ phân giải/lượng tử hóa ADC, chu kỳ & duty cycle PWM, AMAT cache, tách trường địa chỉ Tag/Index/Offset, tần số clock APB/AHB, định luật Ohm giới hạn dòng GPIO, tốc độ baud/thời gian khung UART, WCET/chu kỳ DWT, hệ số sử dụng CPU và định thời RM/EDF, định luật Amdahl, sơ đồ khối/FSM/design flow.

---

### Môn 2: NT538 — Giải thuật xử lý song song và phân bố (`CK1/on_tap/nt538/`)

| File gốc | Slide/Trang | Nội dung chính | Slide ít chữ (cần xem ảnh) |
| :--- | :-: | :--- | :--- |
| `Lecture1.pptx` | 30 slide | **Ch.1:** Tổng quan song song, multi-core, Reduce warm-up, Scheduler, Mô hình Work–Depth, cận $W/p + D$ | Không (0) — lưu ý file nặng **36.49 MB** |
| `L2.pptx` | 44 slide | **Ch.2:** Prefix Sum (Scan), Mô hình PRAM, Fork-Join, Atomic Primitives, Fibonacci, Cilk & PBBS | s5, s15, s22, s34 (4 slide) |
| `L3.pptx` | 38 slide | **Ch.3:** Matrix Multiplication, Master Theorem, Recursion Tree, Flatten, Tableau/Edit Distance DP, Filtering/Packing | s5, s21, s35 (3 slide) |
| `Slide-masterTheorem-1.pdf` | 12 trang | Phụ lục `CMPS 6610/4610`: 3 trường hợp Master Theorem & ví dụ (merge sort, binary search...) | Không (0) |
| `L4.pptx` | 34 slide | **Ch.4:** Parallel Sorting (Quicksort dùng Filter partition, Parallel Merge, Parallel Mergesort, phân tích Work/Depth) | s15, s23 (2 slide) |
| `L5.pptx` | 51 slide | **Ch.5:** Race hazards, Determinacy Races, Lock/CAS, Deterministic Parallelism, Knuth shuffle / List contraction | s7, s47 (2 slide) |

**Danh sách TẤT CẢ thuật toán trong slide (10 file trong `nt538/thuat_toan/`):**
1. `parallel_reduce.md` — Parallel Reduce (2 thuật toán trong Lecture 1 & L2)
2. `prefix_sum.md` — Parallel Prefix Sum / Scan (chia để trị & thuật toán còn lại trong L2)
3. `parallel_fibonacci.md` — Parallel Fibonacci Fork-Join (L2)
4. `matrix_multiplication.md` — Parallel Matrix Multiplication (lặp song song & đệ quy 8-way/binary-fold trong L3)
5. `flatten.md` — Parallel Flatten dùng prefix sum (L3)
6. `tableau_edit_distance.md` — Constructing a Tableau / Edit Distance DP (4-way & 9-way D&C trong L3)
7. `parallel_filter.md` — Parallel Filtering / Packing (L3 & L4)
8. `parallel_quicksort.md` — Parallel Quicksort dùng Filter partition (L4)
9. `parallel_mergesort.md` — Parallel Merge & Parallel Mergesort (L4)
10. `deterministic_parallelism.md` — Deterministic Parallelism (priority write theo vòng $\Theta(\log n)$) + Knuth Shuffle / List Contraction (L5)

**Dạng bài tính toán & phân tích (NT538):** Lập & giải công thức truy hồi Work/Span (Master Theorem, Recursion Tree), tính parallelism $W/S$ và cận thời gian chạy $T_p$, chạy tay mảng/DAG qua từng bước, xác định determinacy race, viết mã giả fork-join/parallel_for.

---

### Môn 3: CE118 — Thiết kế luận lý số (`CK1/on_tap/ce118/`)

*(Không tạo đề thi theo yêu cầu trong `context.md`)*

| File gốc | Trang | Chương / Nội dung chính | Trang ít chữ (cần xem ảnh) |
| :--- | :-: | :--- | :--- |
| `Chapter01_Sequential Logic-advanced .pdf` | 66 | **Chương 1:** Latch/FF, phân tích mạch tuần tự, FSM Moore/Mealy, quy trình tổng hợp, Implication Table, mã hóa trạng thái, chọn FF, timing *(lưu ý tên file có dấu cách thừa)* | Không (0) |
| `Chapter02_StorageComponents - Part1.pdf` | 31 | **Chương 2 (P1):** Register, Shift Register, Counter đồng bộ/bất đồng bộ/BCD/mixed-mode, Register-file, RAM, Stack, FIFO | p26 |
| `Chapter02_StorageComponents - Part2.pdf` | 12 | **Chương 2 (P2):** Datapath đơn giản & 3-port register-file, thiết kế One's-counter | p10, p11 |
| `Chapter03_RegisterTransferDesign_Part1.pdf` | 21 | **Chương 3 (P1):** Mô hình FSMD, biểu đồ ASM, quy tắc ASM, state-action table, One's-counter | p6, p13 |
| `Chapter03_RegisterTransferDesign_Part2.pdf` | 36 | **Chương 3 (P2):** Tổng hợp RT, thuật toán Left-edge, Compatibility graph, Graph-partitioning, chia sẻ Register / FU / Bus (ví dụ SRA) | Không (0) |
| `Chapter03_RegisterTransferDesign_Part3.pdf` | 25 | **Chương 3 (P3):** Chaining, Multicycling, Pipelining (FU & Datapath & FSMD), Scheduling (ASAP, List, Resource/Time-constrained) | p8, p19 |
| `Chapter04_ProcessorDesign.pdf` | 39 | **Chương 4:** Instruction Set, Addressing modes, CISC 16-bit (ASM & schematic), RISC 32-bit, Data-forwarding, Branch prediction | Không (0) |

> **Phát hiện phạm vi:** Slide CE118 bắt đầu từ *mạch tuần tự nâng cao* (Ch.1–Ch.4). Đại số Boole và bìa Karnaugh là kiến thức nền môn trước nhưng sẽ được minh họa từng bước khi rút gọn phương trình kích thích/ngõ ra trong Chương 1–3.

**Dạng bài tính toán & thiết kế (CE118):** Rút gọn trạng thái bằng Implication Table, ước lượng cost/delay theo mã hóa trạng thái và loại FF (D, SR, JK, T), tính trễ truyền lan trong Ripple Counter, mở rộng độ rộng/dung lượng RAM, xây dựng FSMD/ASM & bảng state-action, tối ưu phần cứng bằng Left-edge / Graph-partitioning, lập lịch ASAP/List/RC/TC, tính số chu kỳ pipeline có/không data-forwarding & branch prediction.

---

### Môn 4: CE124 — Các thiết bị và mạch điện tử (`CK1/on_tap/ce124/`)

| File gốc | Trang | Số chương trên tên file | Số chương **bên trong slide** | Nội dung chính |
| :--- | :-: | :---: | :---: | :--- |
| `Buổi 01. Chương 01 - Đại cương và các linh kiện điện tử cơ bản.pdf` | 38 | Ch.1 | Ch.1 | Tổng quan môn, giáo trình Floyd (2007), linh kiện cơ bản, bài tập ôn (p35–37) |
| `Buồi 02. Chương 02 - Diode.pdf` | 50 | Ch.2 | Ch.2 | Vật liệu bán dẫn, P-N, đặc tuyến & mô hình Diode, chỉnh lưu, lọc nguồn, Zener |
| `Buồi 03. Chương 03 - Transistor.pdf` | 98 | Ch.3 | Ch.3 | BJT, cấu tạo, đặc tuyến, các dạng mắc, vùng hoạt động, phân cực, đường tải DC |
| `Buồi 04. Chương 04 - Transistor tt.pdf` | 15 | Ch.4 | Ch.4 | Mạch tương đương AC của BJT, phân tích mạch khuếch đại |
| `Buổi 05. Chương 05 - Transistor hiệu ứng trường (FET).pdf` | 43 | Ch.5 | Ch.5 | JFET & MOSFET, cấu tạo, đặc tuyến, phân cực |
| `Buổi 06. Chương 05 - Transistor hiệu ứng trường (FET) (tt).pdf` | 7 | Ch.5 (tt) | *(Bài tập)* | 7 bài tập JFET / D-MOSFET |
| `Buổi 07 -TestGK.pdf` | 80 | *(Ôn GK)* | *(Đề GK)* | Ngân hàng câu hỏi trắc nghiệm giữa kỳ (Silicon, Diode, BJT, JFET, MOSFET) |
| `Buổi 08. Chương 6 - Mạch khuếch đại thuật toán Opamp.pdf` | 33 | Ch.6 | Ch.6 | Cấu tạo, đặc tính, chế độ hoạt động & thông số Op-Amp |
| `Buổi 09. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` | 23 | Ch.6 (tt) | **Ch.7** ⚠ | Hồi tiếp âm trong Op-Amp |
| `Buổi 10. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` | 17 | Ch.6 (tt) | **Ch.8** ⚠ | Mạch so sánh, cộng/trừ, tích phân, vi phân |
| `Buổi 11. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` | 21 | Ch.6 (tt) | **Ch.9** ⚠ | Mạch đa hài, dao động tạo sóng sin / xung |
| `Buổi 12 - Ôn tập chương 6.pdf` | 14 | Ôn Ch.6 | Ôn Ch.6 | Bài tập ôn tập so sánh, cộng/trừ, tích/vi phân |
| `Buổi 13. Chương 7 - Mạch lọc.pdf` | 13 | Ch.7 | **Ch.9** ⚠ *(trùng)* | Khái niệm mạch lọc, đáp ứng tần số, mạch lọc thụ động RC |
| `Buổi 14. Chương 7 - Mạch lọc tt (lọc tích cực).pdf` | 23 | Ch.7 (tt) | **Ch.11** ⚠ | Mạch lọc tích cực thông thấp, thông cao, đa hồi tiếp thông dải / triệt thông |
| `đề thi CK -HKII-2024-2025-hoàn chỉnh.docx` | 157 đoạn, 11 ảnh | `HKII` | **`HKI 2024–2025`** ⚠ | 75 phút, Trắc nghiệm (6 đ) + Tự luận 2 bài (4 đ); gồm nhiều đề/bộ câu hỏi ghép lại |

> **Lưu ý chuẩn hóa chương CE124:** Đánh số file ôn tập theo 7 chương logic (khớp tên file buổi học), tách Chương 6 thành `chuong_06_opamp_cb.md` (`Buổi 08–09`) và `chuong_06_ung_dung.md` (`Buổi 10–12`), và ghi chú số chương gốc trên slide ở đầu mỗi file.

**Dạng bài tính toán & thiết kế (CE124):** Điện trở/RLC cơ bản, phân tích mạch Diode (mô hình lý tưởng/thực/Zener, chỉnh lưu, lọc nguồn, gợn áp), điểm tĩnh $Q$ & đường tải DC của BJT, phân tích tín hiệu nhỏ AC ($A_v, Z_i, Z_o$), phương trình Shockley & $g_m$ của JFET/D-MOSFET, độ lợi Op-Amp hồi tiếp âm, ngưỡng mạch so sánh/Schmitt trigger, mạch cộng/trừ/tích/vi phân, tần số dao động đa hài/sóng sin, tần số cắt $f_c$, băng thông $BW$, bậc & độ dốc roll-off của mạch lọc.

---

## 3. Trạng Thái Nguồn Tham Khảo Ngoài

*Tuân thủ quy tắc: chỉ dùng nguồn từ 2024 đến nay; chỉ trích dẫn nguồn thực sự đã mở đọc; trang cần đăng nhập thì liệt kê để người dùng tự tải.*

| Môn | Nguồn trong `context.md` | Trạng thái | Ghi chú |
| :---: | :--- | :---: | :--- |
| CE124 | Đề thi CK HKI 2024–2025 (đã có file DOCX cục bộ) | ✔ Đã đọc sơ bộ | Cần xem thêm 11 ảnh mạch trong DOCX khi làm đề luyện |
| CE124 | Studocu (3 link), GitHub `Kuro-Nguyen/MachLab` | ⏳ Chưa mở đọc | Studocu thường yêu cầu đăng nhập — user tự tải vào `tai-lieu-ngoai/` nếu muốn dùng |
| NT538 | `svuit.org` NT538, GitHub `HaNguyenHieuAn/NT538_GTXLSS`, `MurazeKrinas/ParallelProgramming` | ⏳ Chưa mở đọc | Sẽ kiểm tra trực tiếp khi thực hiện task `nt538/nguon.md` |
| CE118 | `ktmt.uit.edu.vn/.../ce118`, Studocu Lab 3, CollegeSidekick Lab 2 | ⏳ Chưa mở đọc | Đề thi CE118 cũ trên Studocu (2014–2017) trước mốc 2024 → không dùng làm đề chuẩn |
| CE224 | Studocu câu hỏi ôn tập HK2 2023–2024 (khác trường) | ⏳ Chưa mở đọc | Chưa tìm được đề cuối kỳ CE224 UIT công khai từ 2024 |

---

## 4. Điểm Cần Người Dùng Xác Nhận Trước Khi Làm (Bước 2)

1. **Xác nhận mã môn học:** Slide môn *Giải thuật xử lí song song* không ghi `NT538` và slide *Các thiết bị và mạch điện tử* không ghi `CE124`. Có tiếp tục dùng định danh thư mục `nt538` và `ce124` như `context.md` không?
2. **Tài liệu còn thiếu của CE224:** Thiếu file `Tuần 2` và `Tuần 10`. Bạn có muốn bổ sung 2 file này vào thư mục gốc trước khi chạy task, hay bỏ qua Tuần 2 và ghi chú thiếu trong `tien_do.md`?
3. **Cấu trúc đề luyện thi (CE224 & CE124):**
   - **CE224:** Slide Tuần 0 s19 ghi cấu trúc đề thật là **12 TN (6 đ) + 2 TL (4 đ)**, được dùng tài liệu giấy; còn `context.md` mặc định **40 TN (6 đ) + 4 TL (4 đ)**. Bạn muốn đề luyện thi CE224 theo `40 + 4` (luyện rộng) hay theo `12 + 2` (giống đề thật)?
   - **CE124:** Đề DOCX thực tế là **75 phút, 6 đ TN + 4 đ TL (2 bài)**; bạn muốn giữ `40 TN + 4 TL` (90 phút) hay chỉnh theo `75 phút, 2 bài TL`?
4. **Cài đặt thư viện Python vẽ hình:** Hiện máy chưa có `venv` với `pymupdf`, `python-pptx`, `schemdraw`, `matplotlib`, `numpy`, `networkx`, `graphviz`, `pillow`. Bạn đồng ý cho tạo `.venv` cục bộ trong `CK1/on_tap/` (hoặc cài qua `pip` / `uv` nếu mạng cho phép)?
5. **Thứ tự & phạm vi thực hiện:** Kế hoạch chi tiết 89 task nhỏ (mỗi task 1 môn, 1 chương / 1 thuật toán / 1 đề) nằm tại [CONTEXT.md](../../.gemini/CONTEXT.md). Theo `context.md`, sẽ dừng sau môn đầu tiên (CE224) để bạn góp ý độ dài & độ khó. Bạn xác nhận bắt đầu từ `Task_1` → `Task_25` (Hạ tầng + CE224)?

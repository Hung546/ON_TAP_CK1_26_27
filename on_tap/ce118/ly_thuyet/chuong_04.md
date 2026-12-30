# Chương 4: Thiết kế bộ xử lý (Processor Design)

> **Nguồn slide:** `Chapter04_ProcessorDesign.pdf` (39 trang).  
> **Người mới bắt đầu?** Xem [00. Nhập môn CE118 từ con số 0](00_nhap_mon_ce118.html) | Pipelining xem [Chương 3](chuong_03.html#3-3-chaining-multicycling-va-pipelining) | Datapath 3-port RF xem [Chương 2](chuong_02.html#3-5-datapath-va-controller-vi-du-one-s-counter).

---

## 0. Hiểu từ con số 0 *(cho người mới)*

Chương 4 gom hết kiến thức 3 chương trước để **ráp thành 1 con CPU thật**: biết đọc lệnh (`Load`, `Add`, `Branch`), biết lấy dữ liệu ở đâu (**6 chế độ định địa chỉ**), và biết chạy kiểu **dây chuyền (`Pipeline`)** cho nhanh gấp gần 4 lần!

![Hiểu Pipeline 4 tầng và 6 chế độ định địa chỉ cho người mới](../hinh/beginner_c04_pipeline_addressing.png)

---

## 1. Mục tiêu chương
- Phân biệt **Processor**, **ASIC** (bộ tăng tốc chuyên dụng) và **ASIP** (bộ xử lý có tập lệnh chuyên biệt). (p4)
- So sánh hiệu năng và kích thước mã theo số trường địa chỉ (**3-address, 2-address, 1-address, Register-Register**). (p9–p13)
- Phân biệt **6 chế độ định địa chỉ** (*Addressing modes*): Implied, Immediate, Direct, Indirect, Relative, Indexed. (p14–p15)
- Nắm quy trình thiết kế bộ xử lý từ **Instruction Set → IS flowchart → Component allocation → ASM chart → Schematic**. (p17–p28)
- So sánh **CISC 16-bit** vs **RISC 32-bit** và tính toán chu kỳ thực thi trên **RISC 4-stage pipeline** có/không **Data-forwarding** và **Branch prediction**. (p18, p29–p38)

---

## 2. Kiến thức trọng tâm (★ Dễ thi)

| Chủ đề | Mức độ | Căn cứ từ slide |
| :--- | :---: | :--- |
| **★ Số trường địa chỉ & số lần truy cập bộ nhớ** | Cao | p9–p13; ví dụ tính `C = (a+b)(a−b)` cho cả 5 kiểu mã lệnh |
| **★ 6 chế độ định địa chỉ (Addressing modes)** | Rất cao | p14–p15; đặc biệt phân biệt `Relative` và `Indexed` |
| **★ So sánh CISC vs RISC** | Rất cao | p18; đánh đổi giữa kích thước mã và độ phức tạp/pipeline |
| **★ Pipeline RISC 4 tầng: `4n` vs `n + 3` chu kỳ** | Rất cao | p29, p32–p33 |
| **★ Data-forwarding (F1, F2) & giảm No-op** | Rất cao | p34–p36; `sum = a + b; total = sum + c` (14 chu kỳ vs 9 chu kỳ) |
| **★ Branch prediction & Pipeline flush** | Rất cao | p37–p38; so sánh nhánh taken / not taken |

---

## 3. Cơ chế và phương pháp

### 3.1. Phân loại bộ xử lý và Tập lệnh (ISA, p4–p13)
- **Processor (p4):** điều khiển toàn hệ thống, đồng bộ I/O và thực hiện tác vụ tính toán.
- **ASIC (Application-Specific Integrated Circuit):** bộ đồng xử lý/tăng tốc (*accelerator*) chạy tác vụ chuyên biệt nhanh hơn nhiều so với CPU đa dụng.
- **ASIP (Application-Specific Instruction Processor):** bộ xử lý có bổ sung tập lệnh chuyên biệt cho một nhóm ứng dụng.
- **4 nhóm lệnh tiêu biểu (p7–p8):** *Register* (số học, logic, dịch bit), *Move* (`Load`/`Store`), *Control* (`Jump`/`Branch`), và *Miscellaneous* (`No-op`, `Clear`, `Status`).

#### So sánh số trường địa chỉ trên biểu thức `C = (a + b)(a − b)` (p9–p13)

| Kiểu tập lệnh | Số lệnh | Truy cập lệnh (fetch) | Truy cập dữ liệu (data) | Nhận xét chính |
| :--- | :---: | :---: | :---: | :--- |
| **3-address (bộ nhớ)** (p9) | 3 | 9 *(giả sử mỗi lệnh 3 từ)* | 9 | Mã rất ngắn nhưng độ dài bit lệnh lớn (80–90 bit) |
| **2-address (bộ nhớ)** (p10) | 5 | 10 | 13 | Cần biến tạm `X` trong RAM |
| **1-address (Accumulator)** (p11) | 7 | 7 | 7 | Lưu tạm trong thanh ghi `ACC` |
| **2-address (Register-file)** (p12) | 7 | 7 | **3** (`2 Load + 1 Store`) | Giảm mạnh truy cập bộ nhớ dữ liệu |
| **3-address reg + 2-address mem** (p13) | 6 | 6 | **3** (`2 Load + 1 Store`) | Cân bằng tốt nhất giữa số lệnh và truy cập RAM |

---

### 3.2. Các chế độ định địa chỉ — Addressing Modes (p14–p15)

![6 chế độ định địa chỉ trong CE118](../hinh/c04_addressing_modes.png)

*Cách đọc hình:* Phân biệt điểm dễ nhầm nhất (slide p15):
- **Relative:** địa chỉ hiệu dụng = `PC + Offset` (dùng cho lệnh rẽ nhánh `Branch`) hoặc `Base + Offset` (tra bảng).
- **Indexed:** địa chỉ hiệu dụng = `Base + RF[Index]` (dùng duyệt mảng, truy cập `stack`/`queue`).

---

### 3.3. Quy trình thiết kế bộ xử lý & So sánh CISC vs RISC (p17–p32)
Quy trình 4 bước (lặp được nhiều lần, p17):
1. **Instruction Set (IS):** xác định thao tác và định dạng bit từng lệnh.
2. **IS Flowchart:** mô tả chính xác trình tự thao tác của từng lệnh (chưa phụ thuộc phần cứng/clock).
3. **ASM Chart (scheduled IS chart):** phân chia thao tác từng lệnh vào các chu kỳ clock cụ thể.
4. **Design Datapath / Schematic:** cấp phát linh kiện (Memory, RF, ALSU, `IR`, `PC`, `AR`, `DR`, `Status`, CU) và nối dây/MUX theo ASM chart.

| Tiêu chí | CISC (vd 16-bit, p18–p28) | RISC (vd 32-bit, p18, p29–p32) |
| :--- | :--- | :--- |
| Tập lệnh | Phức tạp, mạnh, nhiều chế độ địa chỉ | Đơn giản, cố định (chỉ Immediate & Relative) |
| Kích thước chương trình | Ngắn hơn | Dài hơn |
| Datapath & Control Unit | Phức tạp | Đơn giản |
| Số chu kỳ / lệnh | Nhiều chu kỳ | Gần 1 chu kỳ (nhờ pipeline) |
| Chu kỳ clock | Dài hơn | Ngắn hơn |
| Hiệu quả Pipeline | Kém | **Rất tốt** |

> **Vai trò của `AR` và `DR` (p25):** trong CISC 16-bit, thêm thanh ghi địa chỉ `AR` và thanh ghi dữ liệu `DR` giúp *rút ngắn chu kỳ clock* và tăng hiệu năng bộ xử lý.

![Pipeline 4 tầng của bộ xử lý RISC 32-bit](../hinh/c04_instruction_cycle.png)

*Cách đọc hình:* RISC gộp chung bước lấy toán hạng với lấy địa chỉ, gộp thực thi phép toán với tính địa chỉ hiệu dụng → rút chu trình lệnh còn **4 tầng**: `IF → ID/RF → EX/EA → WB/MEM` (p29). Với `n` lệnh độc lập:
- Không pipeline (tuần tự): **`4n` chu kỳ**.
- Pipeline 4 tầng lý tưởng: **`n + 3` chu kỳ**. (p33)

---

### 3.4. Data-Forwarding (p34–p36)
Khi lệnh sau dùng ngay kết quả của lệnh trước (**data dependency** / phụ thuộc dữ liệu RAW):
- Nếu **không có Data-Forwarding (p34):** phải chèn các lệnh **`No-op`** để chờ lệnh trước ghi xong vào Register-file (`WB`).
- Nếu **có Data-Forwarding (p35–p36):** bổ sung 2 đường chuyển tiếp (bypass) trực tiếp từ đầu ra tầng sau quay về đầu vào tầng trước:
  - **F1 (1-stage forward path):** chuyển tiếp kết quả cách 1 tầng.
  - **F2 (2-stage forward path):** chuyển tiếp kết quả cách 2 tầng.

![So sánh pipeline RISC có và không có Data-Forwarding](../hinh/c04_risc_pipeline_forwarding.png)

*Cách đọc hình:* Trên đoạn lệnh `sum = a + b; total = sum + c`:
- **Không forwarding (p34):** có **11 lệnh** (gồm **5 lệnh `No-op`**, chiếm `5/11 ≈ 45%`), hoàn tất hết chu kỳ 13 (**14 chu kỳ**: `0..13`).
- **Có forwarding (p35–p36):** chỉ **6 lệnh** (`0 No-op`), hoàn tất hết chu kỳ 8 (**9 chu kỳ**: `0..8`), tăng tốc `14 / 9 ≈ 1.56×`.

---

### 3.5. Branch Prediction & Pipeline Flush (p37–p38)
Khi gặp lệnh rẽ nhánh có điều kiện (`Bgoeq a, b, +offset`), ở chu kỳ nạp tiếp theo chưa có kết quả so sánh (đến tầng `EX`/chu kỳ 2 mới có `Status`):
- **Không dự đoán nhánh (p37):** chèn **3 lệnh `No-op`** sau `Bgoeq` và **3 lệnh `No-op`** sau `Jump`. Tổng cộng dù nhánh *not taken* hay *taken* đều mất đến chu kỳ 10 để nạp lệnh đích `112`.
- **Có dự đoán nhánh — luôn dự đoán NOT taken (p38):** bỏ hết `No-op`, cứ nạp tuần tự các lệnh sau `Bgoeq`:
  - Nếu **đoán ĐÚNG (NOT taken, `a < b`):** chỉ tốn **1 flush** sau lệnh `Jump` → nạp lệnh kế tiếp (`106`) ở chu kỳ 7 (8 chu kỳ).
  - Nếu **đoán SAI (TAKEN, `a ≥ b`):** phải **pipeline flush** 2 lệnh đã nạp sai sau `Bgoeq` → hoàn tất ở chu kỳ 8 (9 chu kỳ).

![Hiệu quả Branch Prediction trên đoạn if (a >= b)](../hinh/c04_risc_branch_prediction.png)

---

## 4. Ví dụ giải từng bước

### Ví dụ: Tính số chu kỳ thực thi & tốc độ tăng tốc (Speedup)
Cho chương trình gồm `n = 20` lệnh độc lập chạy trên bộ xử lý RISC 4 tầng pipeline:
1. Chạy tuần tự (không pipeline): `T_seq = 4 × n = 4 × 20 = 80` chu kỳ.
2. Chạy pipeline lý tưởng: `T_pipe = n + 3 = 20 + 3 = 23` chu kỳ.
3. Hệ số tăng tốc (Speedup): `S = 80 / 23 ≈ 3.48×` (tiệm cận `4×` khi `n → ∞`).

---

## 5. Lỗi hay nhầm
1. **Nhầm `Indirect` và `Direct`:** `Direct` lấy `Mem[Addr]`; `Indirect` lấy **`Mem[Mem[Addr]]`** (2 lần truy cập bộ nhớ cho dữ liệu).
2. **Nhầm công thức `n + 3` thành `n + 4`:** pipeline `k` tầng cho `n` lệnh độc lập tốn **`n + k − 1`** chu kỳ; với `k = 4` là `n + 3` (tính từ chu kỳ 0 thì kết thúc ở cuối chu kỳ `n + 2`).
3. **Nghĩ Data-forwarding giảm được độ dài chương trình về 0 stall trong mọi trường hợp:** nó chỉ loại bỏ các `No-op` do phụ thuộc dữ liệu từ ALU/RF có đường bypass; với *branch hazard* vẫn cần *branch prediction* hoặc *pipeline flush*.
4. **Nhầm `ASIC` và `ASIP`:** `ASIC` là mạch cứng chuyên dụng (bộ tăng tốc offload tác vụ); `ASIP` vẫn là một *processor* lập trình được nhưng có thêm lệnh chuyên biệt.

---

## 6. Tóm tắt công thức
- Thời gian chạy `n` lệnh độc lập trên RISC `k = 4` tầng:
  - Tuần tự: `T_seq = 4n` chu kỳ. (p33)
  - Pipeline lý tưởng: `T_pipe = n + k − 1 = n + 3` chu kỳ. (p33)
  - Speedup: `S = T_seq / T_pipe = 4n / (n + 3)` → tiệm cận `4` khi `n` lớn.
- Tỷ lệ `No-op` trong ví dụ không forwarding (p34): `5 / 11 ≈ 45.5%`.
- Speedup ví dụ Data-forwarding (p34–p35): `14 / 9 ≈ 1.56×`.

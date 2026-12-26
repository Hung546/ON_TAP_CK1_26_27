# Chương 3 (Tuần 3): CPU, Pipeline, Cơ chế I/O và Bộ nhớ Cache

> **Nguồn chính:** `CE224 - Tuan 3.pptx` (36 slide) — CE224 Thiết kế hệ thống nhúng, UIT.
> **Ghi chú dữ liệu nguồn:** Kiến thức nền về kiến trúc Von Neumann/Harvard, phân loại ROM/RAM và 3 trục bus xem tại [Chương 2](chuong_02.md). Một số kiến thức liên quan đến NVIC/EXTI và bộ nhớ sẽ được mở rộng thêm ở Tuần 4.
> **Board thực hành:** STM32F407VET6 "Black board" (ARM Cortex-M4F, 168 MHz).

---

## 1. Mục tiêu chương (`s2`)

Sau khi học xong chương này, người học cần:
1. Mô tả các khối chức năng bên trong một bộ xử lý (CPU) và tập thanh ghi lõi **ARM Cortex-M4**.
2. Giải thích nguyên lý **pipeline** 3 tầng, các trở ngại đường ống (**pipeline hazard**) và kỹ thuật xử lý.
3. So sánh **4 hình thức song song mức lệnh** (ILP — *Instruction-Level Parallelism*) và vai trò của DSP/MAC.
4. Phân biệt **I/O instruction** và **memory-mapped I/O**, **polling** và **ngắt (interrupt)** cùng trình tự xử lý ngắt trên Cortex-M4 (NVIC).
5. Tách đúng các trường địa chỉ cache (`t`, `s`, `b`), tính dung lượng cache `C` và **chi phí truy cập bộ nhớ trung bình (AMAT)**.
6. Hiểu cách **ART Accelerator** trên STM32F407 bù đắp việc không có cache dữ liệu từ Flash ở 168 MHz.

---

## 2. Kiến thức trọng tâm & Cơ chế

### 2.1. Tổng quan bộ xử lý và mô hình CPU (`s3–s8`)

- **Master & Slave Processor (`s4`):**
  - *Master processor*: điều khiển trung tâm (trên STM32F407 Black là lõi **Cortex-M4F 168 MHz**).
  - *Slave processor*: làm việc dưới sự điều khiển của master (USB OTG, Ethernet MAC, 2 bộ DMA, SDIO, hoặc MCU riêng trên module ngoài NRF24L01).
- **Kiến trúc tập lệnh (ISA — *Instruction Set Architecture*) (`s4`):** định nghĩa tập lệnh CPU thực thi và ràng buộc cấu trúc, nhưng **không ràng buộc thời gian** (hai chip cùng ISA có thể cho hiệu năng rất khác nhau).
- **Các kiến trúc CPU phổ biến (`s5`):**
  - **ARM Cortex-A** (32/64-bit, MMU, cache nhiều cấp, Linux/Android) · **Cortex-R** (real-time cứng, TCM, kháng lỗi) · **Cortex-M** (MCU, Thumb-2, NVIC, tiêu thụ thấp — STM32).
  - **x86/x86-64** (CISC, hiệu năng cao) · **RISC-V** (ISA mở) · **MIPS** (RISC cổ điển) · **AVR/PIC** (8-bit, Harvard, Arduino UNO).
- **Mô hình một bộ vi xử lý (`s6`):** gồm ALU, bộ giải mã lệnh (*instruction decoder*), tập thanh ghi (*register file*), bộ tuần tự (*sequencer*), và cổng truy nhập nối ra bus địa chỉ (một chiều) và bus dữ liệu (hai chiều). Cortex-M4 bổ sung: FPU, khối nhân/chia phần cứng, NVIC và MPU tùy chọn.

#### ★ Tập thanh ghi Cortex-M4 (`s7`) — *dễ thi trắc nghiệm nhận biết/hiểu*

| Thanh ghi | Vai trò | Ghi chú quan trọng |
|---|---|---|
| `R0–R7` | Thanh ghi thấp (*low registers*) | Mọi lệnh Thumb 16-bit đều truy cập được |
| `R8–R12` | Thanh ghi cao (*high registers*) | Chỉ một số lệnh Thumb-2 32-bit truy cập |
| `R13` (`SP`) | Con trỏ ngăn xếp (*Stack Pointer*) | Có 2 bản: `MSP` (chính) và `PSP` (tiến trình/RTOS) |
| `R14` (`LR`) | Thanh ghi liên kết (*Link Register*) | Lưu địa chỉ trả về sau `BL`; lưu `EXC_RETURN` khi vào ngắt |
| `R15` (`PC`) | Bộ đếm chương trình (*Program Counter*) | **Đọc PC cho địa chỉ lệnh hiện tại + 4** (hệ quả pipeline) |
| `xPSR` | Thanh ghi trạng thái | Cờ `N, Z, C, V, Q`; số hiệu ngoại lệ; bit `T` luôn = 1 |
| `PRIMASK` / `FAULTMASK` | Mặt nạ ngắt | `PRIMASK = 1` cấm mọi ngắt có thể che |
| `BASEPRI` | Ngưỡng ưu tiên ngắt | Chỉ cấm ngắt có mức ưu tiên thấp hơn ngưỡng |
| `CONTROL` | Điều khiển lõi | Chọn `MSP`/`PSP`, mức đặc quyền, ngữ cảnh FPU |

- **Điều khiển cứng (Hardwired) vs Vi chương trình (Microprogrammed) (`s8`):**
  - *Hardwired (RISC, Cortex-M4):* sinh trực tiếp tín hiệu điều khiển bằng mạch logic → nhanh nhất, thời gian dự đoán được, nhưng khó sửa/thêm lệnh.
  - *Microprogrammed (CISC):* dịch lệnh máy thành chuỗi vi lệnh trong ROM điều khiển → dễ mở rộng, chậm hơn.
- **Tập lệnh Thumb-2 (`s8`):** trộn lệnh **16-bit** và **32-bit** trong cùng luồng lệnh → đạt mật độ mã gọn của 16-bit và hiệu năng của 32-bit.

---

### 2.2. Pipeline và Song song mức lệnh (ILP) (`s9–s16`)

#### Pipeline 3 tầng của Cortex-M4 (`s10`)
- 3 tầng: **Fetch (F) – Decode (D) – Execute (E)**. Tại trạng thái ổn định (ví dụ chu kỳ 4), có **3 lệnh liên tiếp** cùng tồn tại trong pipeline.
- Pipeline **không** làm một lệnh riêng lẻ chạy nhanh hơn, mà tăng **thông lượng** (*throughput*).
- Vi xử lý đa dụng thường dùng pipeline 5 tầng (`F – D – E – Memory – Write-back`); DSP thường thêm 1–2 tầng cho phép nhân và ALU tính địa chỉ riêng.
- Hệ quả: đọc `PC` trên Cortex-M cho giá trị **lệnh hiện tại + 4**.

#### ★ Trở ngại đường ống (Pipeline Hazards) & cách xử lý (`s11–s13`)

![Pipeline 3 tầng Cortex-M4 và các trở ngại dữ liệu/điều khiển](../hinh/c03_pipeline_hazard.png)

- **Trở ngại dữ liệu (*data hazard*):** lệnh B đọc thanh ghi mà lệnh A chưa kịp ghi (ví dụ: `ADD r0, r1, r2` ngay trước `SUB r3, r0, r4`).
- **Trở ngại điều khiển (*control hazard*):** lệnh rẽ nhánh làm đổi `PC`, khiến các lệnh đã nạp/giải mã phía sau bị sai và phải **xả (*flush*)** pipeline.
- **Các kỹ thuật xử lý:**
  - *Đường ống tường minh:* chèn `NOP` (bong bóng / *bubble*). DSP hay dùng để giữ thời gian chính xác, dễ dự đoán.
  - *Khóa liên động (*interlock*):* phần cứng tự trì hoãn (*stall*) lệnh B.
  - *Chuyển tiếp (*forwarding*):* đưa thẳng kết quả từ ngõ ra ALU tới lệnh sau để giảm chu kỳ chờ.
  - *Thực thi không theo thứ tự (out-of-order)* & *thực thi suy đoán (speculative execution)*: tăng tốc trung bình nhưng làm thời gian thay đổi theo dữ liệu → **khó phân tích WCET**.
- **Nhánh bị trì hoãn (*delayed branch*) & Dự đoán rẽ nhánh (`s13`):**
  - Với vòng lặp, bộ dự đoán đúng > 90%. Cortex-M4 không có bộ dự đoán phức tạp, chỉ có *prefetch* và nhánh suy đoán đơn giản.
  - **Lời khuyên cho hard real-time:** ưu tiên tính lặp lại được, đo WCET trên board thật, giảm rẽ nhánh trong vòng lặp nóng, dùng khối điều kiện **IT block** thay cho nhánh ngắn.

#### Bốn hình thức song song mức lệnh (ILP) (`s14`)

| Hình thức | Cơ chế | Ưu điểm | Hạn chế |
|---|---|---|---|
| **Lệnh CISC** | Gộp nhiều thao tác trong 1 lệnh (`MAC`, `FIRS`, `RPT`) | Rất hiệu quả cho lọc số | Khó cho trình biên dịch; thời gian khó đoán |
| **Subword / SIMD** | Chia ALU rộng thành nhiều làn hẹp 8/16-bit | Tăng tốc ảnh, âm thanh | Chỉ hợp dữ liệu nhỏ, đồng nhất |
| **Superscalar** | Phần cứng tự phát hiện & phát nhiều lệnh/chu kỳ | Tương thích ngược, không cần sửa mã | Thời gian rất khó dự đoán |
| **VLIW** | 1 lệnh dài chỉ định rõ việc từng đơn vị chức năng | Thời gian lặp lại, dự đoán được | Trình biên dịch/lập trình viên gánh phức tạp |

> Hệ nhúng thường ưu tiên **VLIW** hơn superscalar; đa lõi (*multi-core*) là song song ở mức tác vụ (*task-level*), cao hơn ILP.

#### Ví dụ DSP/MAC trên Cortex-M4 (`s15–s16`)
- Một bộ xử lý được gọi là **DSP** khi thực hiện được **1 tap FIR trong 1 chu kỳ lệnh** (nhân 2 số + cộng tích lũy + tăng 2 con trỏ).
- Lệnh tiêu biểu trên Cortex-M4F: `SMLAL` (nhân tích lũy 64-bit), `SMLAD` (2 MAC 16-bit/chu kỳ), `UADD8` (cộng 4 byte song song), `QADD16` (cộng bão hòa 2 × 16-bit), `PKHBT` / `SSAT`.

---

### 2.3. Các cơ chế nhập xuất (I/O) (`s17–s22`)

- **Cấu trúc thanh ghi ngoại vi (`s18`):** gồm thanh ghi *dữ liệu* (`DR`), *trạng thái* (`SR`: `TXE`, `RXNE`), và *cấu hình/điều khiển* (`CR1–CR3`, `BRR`, `MODER`, `PUPDR`).
- **I/O Instruction vs Memory-Mapped I/O (`s19`):**
  - *I/O instruction (ví dụ x86 `IN`/`OUT`):* không gian địa chỉ riêng, không chiếm RAM/Flash, nhưng cần thêm lệnh và chân điều khiển, khó dùng con trỏ C.
  - *Memory-mapped I/O (STM32):* ngoại vi nằm ở địa chỉ bộ nhớ cố định (vd. `GPIOA = 0x4002 0000`, `USART1 = 0x4001 1000`), dùng lệnh `LDR`/`STR` bình thường.
- **Lập trình C trên STM32 (`s20`):**
  - **Bắt buộc dùng `volatile`** để cấm trình biên dịch tối ưu bỏ lệnh đọc thanh ghi phần cứng.
  - Dùng `BSRR` để set/reset chân GPIO nguyên tử (không cần đọc–sửa–ghi).
  - Nút `K0` (chân `PE4`) nối GND khi nhấn → *active-low* (đọc mức `0`).
- **Polling vs Interrupt (`s21`):**
  - *Busy-wait / Polling:* đơn giản, dễ phân tích thời gian, nhưng chiếm CPU liên tục và tốn điện.
  - *Interrupt:* thiết bị chủ động báo CPU (gồm *interrupt request* và *interrupt acknowledge*), tiết kiệm CPU và điện năng, nhưng phức tạp hơn (tranh chấp dữ liệu, độ trễ ngắt).
- **Trình tự một lần ngắt trên Cortex-M4 (`s22`):**
  - NVIC của STM32F407 hỗ trợ **82 nguồn ngắt maskable + 16 ngoại lệ hệ thống**, **4 bit ưu tiên (16 mức)**.
  - 4 bước: (1) Yêu cầu ngắt → (2) Bắt tay & phần cứng **tự đẩy** `R0–R3, R12, LR, PC, xPSR` vào stack, nạp `EXC_RETURN` vào `LR` → (3) Chạy ISR từ bảng vector & xóa cờ ngắt ngoại vi → (4) Tự khôi phục ngữ cảnh (hỗ trợ **tail-chaining** nối thẳng sang ngắt kế tiếp).

---

### 2.4. Bộ nhớ Cache & Ánh xạ Cache (`s23–s30`)

- **Nguyên lý (`s24`):** cache lưu bản sao dữ liệu gần CPU, hoạt động hiệu quả nhờ **cục bộ thời gian** (*temporal locality*) và **cục bộ không gian** (*spatial locality*).
  - **Scratchpad** là lựa chọn thay thế: phần mềm chủ động quản lý → thời gian dự đoán được, nhưng lập trình cực hơn.

#### ★ Tổ chức cache và tách trường địa chỉ (`s25`) — *cực kỳ hay thi*

![Cấu trúc tách trường địa chỉ cache](../hinh/c03_cache_address.png)

Với cấu hình `(m, S, E, B)` (địa chỉ `m` bit, `S` tập, `E` dòng/tập, `B` byte/block):
- Số bit block offset: `b = log₂(B)`
- Số bit set index: `s = log₂(S)` (đặt ở **giữa** địa chỉ để các khối liền kề rơi vào các tập khác nhau, giảm xung đột)
- Số bit tag: `t = m − s − b`
- Dung lượng dữ liệu cache: `C = S × E × B` (byte)

Ba bước xác định hit/miss: **(1) Set selection** → **(2) Line matching** (so `tag` & `valid bit = 1`) → **(3) Word selection**.

#### Ba kiểu ánh xạ & chính sách thay thế (`s26–s27`)

| Tiêu chí | Direct-mapped | Fully associative | Set-associative (`N`-way) |
|---|---|---|---|
| Số dòng mỗi tập (`E`) | `1` | `C / B` (1 tập duy nhất) | `2, 4, 8…` |
| Trường địa chỉ | `tag + index + offset` | `tag + offset` | `tag + index + offset` |
| Số bộ so sánh tag | `1` | Bằng số dòng | Bằng `E` |
| Lỗi xung đột | Nhiều nhất | Không có | Ít |
| Chi phí phần cứng | Thấp nhất | Cao nhất | Trung bình |
| Chính sách thay thế | Không cần chọn | `Random`, `LRU`, `FIFO` | `Random`, `LRU`, `FIFO` |

#### Kỹ thuật ghi cache (`s28`)
- **Write-through:** ghi đồng thời vào cả cache và bộ nhớ chính → nhất quán cao, đơn giản, nhưng chậm (thường kèm *write buffer*).
- **Write-back (+ dirty bit):** chỉ ghi xuống bộ nhớ chính khi một block *bẩn* (`dirty = 1`) bị thay thế → giảm ghi, tiết kiệm băng thông/năng lượng, nhưng bộ nhớ chính có thể cũ (**nguy hiểm khi dùng DMA hoặc đa lõi** nếu không quản lý nhất quán).

#### ★ Hiệu năng cache & AMAT (`s29–s30`) — *dạng bài tự luận rất hay ra thi*

```text
AMAT = (1 − miss_rate) × hit_cost + miss_rate × miss_cost
```

![Biểu đồ so sánh AMAT cho cache 2 KB, 4 KB, 8 KB](../hinh/c03_amat_chart.png)

- **Kết luận ngược trực giác (slide 29 notes):** tăng cache từ `4 KB` lên `8 KB` lại làm **AMAT xấu đi** (`4,105` → `4,890` chu kỳ) vì **chi phí hit tăng nhanh hơn mức giảm tỷ lệ miss**. Do đó luôn tồn tại một **kích thước cache tối ưu** cho mỗi ứng dụng.

---

### 2.5. Cache trên STM32F407: ART Accelerator (`s31–s33`)

- STM32F407 (Cortex-M4) **không có cache dữ liệu** như Cortex-A. Thay vào đó ST tích hợp **ART Accelerator** cho luồng lệnh từ Flash:
  - **Cache lệnh:** `64 dòng × 128 bit` (`ICEN`) + bộ đệm nạp trước (**prefetch**, `PRFTEN`) + cache dữ liệu hằng số nhỏ (`DCEN`).
  - **Flash wait-state:** ở `168 MHz`, `3,3 V` cần **5 wait-state (`5 WS`)**; nhờ ART đạt gần như **0 WS hiệu dụng**.
  - **CCM RAM:** `64 KB`, nối riêng D-bus, `0 WS`, nhưng **DMA và ngoại vi không truy cập được**.
- **Thứ tự cấu hình bắt buộc (`s33`):** phải đặt `FLASH_ACR_LATENCY_5WS` và chờ ghi nhận **trước khi** nâng SYSCLK lên `168 MHz` (nếu làm ngược lại chip đọc sai lệnh và treo ngay).

---

## 3. Ví dụ giải từng bước

### Ví dụ 1 — Tách trường địa chỉ cache (`s25` & notes)
1. Cho `(m, S, E, B) = (32, 8, 1, 8)`:
   - `s = log₂(8) = 3` bit (`bit [5:3]`)
   - `b = log₂(8) = 3` bit (`bit [2:0]`)
   - `t = 32 − 3 − 3 = 26` bit (`bit [31:6]`)
   - `C = 8 × 1 × 8 = 64 byte`.
2. Cho `(m, S, E, B) = (32, 64, 4, 32)`:
   - `s = log₂(64) = 6`, `b = log₂(32) = 5`, `t = 32 − 6 − 5 = 21`
   - `C = 64 × 4 × 32 = 8192 byte = 8 KB`.

### Ví dụ 2 — Tính AMAT (`s29`)
Với `miss_cost = 20` chu kỳ:
- `2 KB` (`miss = 15%`, `hit = 2`): `0,85 × 2 + 0,15 × 20 = 1,70 + 3,00 = 4,700 chu kỳ`
- `4 KB` (`miss = 6,5%`, `hit = 3`): `0,935 × 3 + 0,065 × 20 = 2,805 + 1,300 = 4,105 chu kỳ` *(tối ưu)*
- `8 KB` (`miss = 5,565%`, `hit = 4`): `0,94435 × 4 + 0,05565 × 20 = 3,7774 + 1,1130 = 4,890 chu kỳ`

*(Đã kiểm chứng bằng script Python `c03_amat_chart.py`.)*

### Ví dụ 3 — Hướng dẫn nhanh Bài tập Tuần 3 (`s35`)
- **Câu 2:** `miss = 15%`, `hit = 3`, `miss_cost = 25` → `AMAT = 0,85 × 3 + 0,15 × 25 = 2,55 + 3,75 = 6,300 chu kỳ`.
- **Câu 3:** `(m, S, E, B) = (32, 8, 1, 8)` → `s = 3, b = 3, t = 26, C = 64 B`. Mảng `int data[16]` có `16 × 4 = 64 byte`. Vì mỗi block `B = 8 byte`, duyệt tuần tự từ `0x0` nạp `64 / 8 = 8` block → xảy ra **8 cache miss** (miss bắt buộc / *cold miss*).
- **Câu 4:** Dùng bit **giữa** làm `set index` để các block liên tiếp ánh xạ vào các tập khác nhau (tận dụng locality, giảm xung đột). Nếu dùng bit cao, cả vùng nhớ liên tiếp có chung bit cao sẽ dồn vào cùng 1 tập → xung đột liên tục.

---

## 4. Lỗi hay nhầm

- Nhầm rằng pipeline làm **1 lệnh** chạy nhanh hơn (sai — nó tăng *throughput* toàn luồng lệnh).
- Quên rằng đọc `PC` trên Cortex-M trả về `địa chỉ lệnh hiện tại + 4`.
- Quên từ khóa `volatile` khi truy cập thanh ghi memory-mapped I/O bằng C.
- Đặt `set index` ở bit cao thay vì bit giữa địa chỉ cache.
- Cho rằng cache càng lớn thì AMAT chắc chắn càng nhỏ (quên rằng `hit_cost` cũng tăng).
- Nâng clock lên `168 MHz` **trước** khi đặt `FLASH_LATENCY_5` trên STM32F407.
- Đặt buffer DMA vào **CCM RAM** (DMA không truy cập được vùng này).

---

## 5. Tóm tắt công thức

| Đại lượng | Công thức |
|---|---|
| Dung lượng cache | `C = S × E × B` (byte) |
| Số bit offset | `b = log₂(B)` |
| Số bit set index | `s = log₂(S)` (với fully associative: `S = 1 ⇒ s = 0`) |
| Số bit tag | `t = m − s − b` |
| Chi phí truy cập trung bình | `AMAT = (1 − miss_rate) × hit_cost + miss_rate × miss_cost` |

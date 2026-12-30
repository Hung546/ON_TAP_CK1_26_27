# Chương 2: Các thành phần lưu trữ (Storage Components)

> **Nguồn slide:** `Chapter02_StorageComponents - Part1.pdf` (31 trang) và `Chapter02_StorageComponents - Part2.pdf` (12 trang).  
> **Người mới bắt đầu?** Xem [00. Nhập môn CE118 từ con số 0](00_nhap_mon_ce118.html) | Nguyên lý Latch/FF và FSM xem [Chương 1](chuong_01.html).

---

## 0. Hiểu từ con số 0 *(cho người mới)*

Chương 2 chỉ trả lời 1 câu hỏi rất dễ hiểu: **Ghép nhiều Flip-Flop (mỗi cái nhớ 1 bit) lại với nhau thì tạo ra được những đồ dùng gì?** Hãy nhớ bằng 4 đồ vật quen thuộc sau trước khi vào công thức:

![Hiểu Register, RAM, Stack và FIFO bằng đồ vật đời thường](../hinh/beginner_c02_memory_stack_fifo.png)

---

## 1. Mục tiêu chương
- Thiết kế và đọc bảng hoạt động của **Register**, **Shift Register with Parallel Load (SRwPL)**, **Synchronous/Asynchronous/BCD/Mixed-mode Counter**. (P1 p4–p19)
- Tính toán **trễ truyền lan cộng dồn** và **tần số xung nhịp tối đa `F_max`** trong bộ đếm bất đồng bộ (Ripple Counter). (P1 p16–p17)
- Hiểu cấu trúc **Register-file** (1-port và 3-port: 1 write, 2 read) và tổ chức **SRAM/DRAM**. (P1 p20–p23)
- Thực hiện **mở rộng độ rộng bit** và **mở rộng dung lượng từ nhớ** của RAM. (P1 p24–p25)
- Trình bày nguyên lý **Push-down Stack (LIFO)** và **FIFO Queue** dùng thanh ghi dịch hoặc RAM. (P1 p26–p31)
- Kết hợp **Datapath** (với 3-port Register-file, ALU, Shifter) và **Controller (FSM)** qua ví dụ **One's-counter**. (P2 p3–p11)

---

## 2. Kiến thức trọng tâm (★ Dễ thi)

| Chủ đề | Mức độ | Căn cứ từ slide |
| :--- | :---: | :--- |
| **★ Ripple Counter: điều kiện `T_clk ≥ N·t_pd` & `F_max`** | Rất cao | P1 p16–p17; bài toán tính toán đặc trưng rất hay ra thi |
| **★ Mở rộng RAM (độ rộng bit & dung lượng)** | Rất cao | P1 p24–p25; `16K×32` và `64K×8` từ chip `16K×8` |
| **★ Bộ đếm đồng bộ vs bất đồng bộ, BCD, Mixed-mode** | Cao | P1 p9–p19 |
| **Shift Register with Parallel Load (SRwPL)** | Cao | P1 p7–p8; dùng lại trong Stack (p27) và One's-counter (Ch.3) |
| **Push-down Stack & FIFO Queue trên RAM** | Cao | P1 p26–p31; chú ý quy ước `Top`, `Front`, `Back`, điều kiện Full/Empty |
| **★ Datapath + Controller (One's-counter)** | Cao | P2 p3–p11; nền tảng trực tiếp cho mô hình FSMD ở Chương 3 |

---

## 3. Cơ chế và phương pháp

### 3.1. Thanh ghi và thanh ghi dịch (P1 p4–p8)
- **Register (p4):** mở rộng Flip-Flop theo từng bit để lưu 1 từ dữ liệu (`Q_i = I_i` tại cạnh `CLK`). Có thể thêm tín hiệu `Set/Reset` bất đồng bộ (p5) hoặc `Load` song song (`Load=0` giữ dữ liệu, `Load=1` nạp mới, p6).
- **Serial-in, Parallel-out Shift Register (p7):** chuyển luồng dữ liệu nối tiếp thành song song (dùng `MUX 2-to-1`).
- **Shift Register with Parallel Load (SRwPL, p8):** dùng `MUX 4-to-1` với 2 bit điều khiển `S1 S0`:
  - `D_0 = S1'S0'Q_0 + S1'S0I_0 + S1S0'I_R + S1S0Q_1`
  - `D_i = S1'S0'Q_i + S1'S0I_i + S1S0'Q_{i-1} + S1S0Q_{i+1}` (`1 ≤ i ≤ 2`)
  - `D_3 = S1'S0'Q_3 + S1'S0I_3 + S1S0'Q_2 + S1S0I_L`
  - 4 chế độ chuẩn: `00` Giữ (Hold), `01` Nạp song song (Load), `10` Dịch phải (Shift right), `11` Dịch trái (Shift left).

![4 chế độ điều khiển S1 S0 của thanh ghi dịch đa năng SRwPL](../hinh/beginner_c02_srwpl_modes.png)

*Cách đọc hình:* Vẽ theo thứ tự `[Q0][Q1][Q2][Q3]` cho khớp phương trình slide (`D_i = Q_{i-1}` là dịch sang phải →, `D_i = Q_{i+1}` là dịch sang trái ←). Nhìn mũi tên là thuộc ngay cả 4 chế độ!

---

### 3.2. Bộ đếm (Counter) và trễ Ripple Counter (P1 p9–p19)
- **Bộ đếm nhị phân đồng bộ 4-bit (p9–p11):** dùng các khối Half-Adder (HA) mắc nối tiếp: `D_i = Q_i ⊕ C_i`, `C_{i+1} = Q_i · C_i`. Tất cả FF dùng chung `CLK` nên đổi trạng thái *đồng thời*. Phiên bản `presettable` (p11) hỗ trợ nạp song song giá trị đầu.
- **Bộ đếm BCD (p12):**
  - Đếm lên: `0 → 1 → … → 9 (1001) → 0`.
  - Đếm xuống: `0 → 9 → 8 → … → 1 → 0`.
  - Cơ chế: nạp `0` khi đang ở `9 (1001)` và `D = 0`; nạp `9` khi đang ở `0 (0000)` và `D = 1`.

![So sánh Counter Đồng bộ vs Ripple và vòng đếm BCD 0 đến 9](../hinh/beginner_c02_sync_vs_ripple_bcd.png)

*Cách đọc hình:* Đồng bộ = cả 3 FF nghe **chung 1 còi `CLK`** (đổi cùng lúc). Ripple = **quân domino** (`Q` tầng trước kích `CLK` tầng sau nên trễ cộng dồn `N × t_pd`). BCD = dùng 4 FF nhưng cắt vòng tại số `9`.
- **So sánh Đồng bộ vs Bất đồng bộ (p13):**

| Tiêu chí | Đồng bộ (Synchronous) | Bất đồng bộ (Ripple / Asynchronous) |
| :--- | :--- | :--- |
| Clock | Chung `CLK` cho mọi FF | Ngõ ra `Q` tầng trước kích `CLK` tầng sau |
| Thời điểm đổi trạng thái | Đồng thời | Lệch nhau theo trễ cộng dồn |
| Chi phí / cổng | Nhiều cổng hơn | Đơn giản, ít linh kiện nhất |
| Tốc độ | Cao hơn | Bị giới hạn bởi `N × t_pd` |

- **Điều kiện hoạt động đúng của Ripple Counter (p16–p17):**
  - `T_clock ≥ N × t_pd`
  - `F_max = 1 / (N × t_pd)`
  - Trong đó `N` là số Flip-Flop, `t_pd` là trễ truyền lan của 1 Flip-Flop.
- **Mixed-mode Counter (p18–p19):** kết hợp ưu điểm cả hai loại (vd bộ đếm 8-bit: đồng bộ với các *slice* bất đồng bộ 4-bit ở p18, hoặc bất đồng bộ nối tiếp các *slice* đồng bộ 4-bit ở p19).

![Giản đồ xung Ripple Counter 3-bit với t_pd = 50 ns](../hinh/c02_ripple_counter_timing.png)

*Cách đọc hình:* Ở hình trên (`T = 1000 ns ≥ 150 ns`), mọi bit ổn định trước cạnh lấy mẫu tiếp theo nên chuỗi `CBA` đếm đúng `000→001→010→011→100`. Ở hình dưới (`T = 100 ns < 150 ns`), trễ cộng dồn `3×50 = 150 ns` vượt quá chu kỳ `CLK`, khiến trạng thái `CBA = 100` không kịp xuất hiện đúng hạn.

---

### 3.3. Register-file, RAM và mở rộng bộ nhớ (P1 p20–p25)
- **Register-file (p20–p21):** vùng lưu trữ tạm tốc độ cao. Loại **3-port** (1 Write port, 2 Read ports, p21) cho phép trong *mỗi chu kỳ clock* đọc đồng thời 2 toán hạng và ghi 1 kết quả.
- **RAM (p22–p23):** điều khiển qua `CS` (Chip Select) và `RWS` (Read/Write Select: `0 = Read`, `1 = Write`).
  - **SRAM (Static RAM):** không mất dữ liệu theo thời gian (khi còn cấp nguồn).
  - **DRAM (Dynamic RAM):** phải làm tươi (*refresh*) định kỳ.

![Cấu trúc Register-file 3-port và 2 chân điều khiển RAM CS, RWS](../hinh/beginner_c02_ram_and_regfile.png)

*Cách đọc hình:* Bên trái là **Register-file 3-port** (vừa đọc `R0`, `R1`, vừa ghi kết quả vào `R2` trong **đúng 1 nhịp `CLK`**). Bên phải là ý nghĩa 2 chân điều khiển RAM (`CS` bật chip, `RWS = 0` Đọc / `1` Ghi) cùng khác biệt nhanh SRAM vs DRAM.
- **Quy trình mở rộng RAM (p24–p25):**
  1. **Mở rộng độ rộng bit (`M × (k·B)` từ `M × B`):** dùng `k` chip *song song*, nối **chung** bus địa chỉ, `CS`, `RWS`; ghép các bus dữ liệu riêng biệt.
  2. **Mở rộng dung lượng từ nhớ (`(k·M) × B` từ `M × B`):** dùng `k` chip, nối **chung** bus địa chỉ thấp (`log2(M)` bit) và bus dữ liệu (tri-state); dùng `⌈log2(k)⌉` bit địa chỉ cao qua bộ giải mã **Decoder** để kích hoạt đúng 1 chip qua `CS_i`.

![Mở rộng RAM theo độ rộng bit và theo dung lượng](../hinh/c02_ram_expansion.png)

*Cách đọc hình:* Bên trái ghép 4 chip `16K×8` song song để được `16K×32` (bus địa chỉ chung `A[13:0]`, tách `D[31:0]`). Bên phải dùng Decoder `2-to-4` trên `A[15:14]` để chọn 1 trong 4 bank `16K×8`, ghép thành `64K×8` (chung `A[13:0]` và `D[7:0]`).

---

### 3.4. Stack (LIFO) và FIFO Queue (P1 p26–p31)
- **Push-down Stack — LIFO (p26–p28):**
  - Bằng **SRwPL** (4 từ, p27): `Push` = dịch phải + đếm lên; `Pop` = dịch trái + đếm xuống.
  - Bằng **RAM 1K** (p28): dùng con trỏ `Top`:
    - `Push`: `RAM[Top] ← Data; Top ← Top + 1`
    - `Pop`: `Top ← Top − 1; Data ← RAM[Top]` *(slide ghi `RAM(Top−1) → Data; Decrement Top`)*
    - Điều kiện theo slide p28: `Empty` khi `Top = 0`; `Full` khi `Top = 1023` (lưu ý: theo quy ước này ô địa chỉ `1023` không bao giờ được nạp!).
- **FIFO Queue (p29–p31):**
  - Bằng **thanh ghi dịch** (4 từ, p30): `Write` = dịch phải + đếm lên; `Read` = không dịch + đếm xuống.
  - Bằng **RAM 1K** (p31): dùng 2 con trỏ `Front` (đọc) và `Back` (ghi):
    - `Write`: `RAM[Back] ← Data; Back ← Back + 1`
    - `Read`: `Data ← RAM[Front]; Front ← Front + 1`
    - Theo slide p31: `Full/Empty` đều xảy ra khi `Front = Back` (thực tế cần thêm 1 cờ phân biệt đầy/rỗng).

![Nguyên lý Stack và FIFO trên RAM 1K](../hinh/c02_stack_fifo_ram.png)

![Diễn hoạt từng bước con trỏ Stack Top và FIFO Front Back](../hinh/beginner_c02_stack_fifo_steps.png)

*Cách đọc hình:* Nhìn từ trái qua phải qua 4 bước (`Rỗng → Push/Ghi 10 → Push/Ghi 20 → Pop/Đọc`): ở **Stack** thì `20` ra trước và `Top` lùi `2 → 1`; ở **FIFO** thì `10` ra trước và `Front` tiến `0 → 1` (còn `Back` giữ nguyên ở `2`).

---

### 3.5. Datapath và Controller — Ví dụ One's-counter (P2 p3–p11)
Mọi bộ xử lý/IC chuyên dụng gồm 2 khối chính:
- **Datapath (đường dữ liệu, P2 p3–p4):** thực hiện tính toán số học/logic/dịch bit (gồm Register/Register-file, ALU, Shifter). Dùng **từ điều khiển (Control word)** gồm các trường `IE, WA, WE, RAA, REA, RAB, REB, S[2:0], Sh[2:0], OE`.
- **Controller (bộ điều khiển, P2 p7–p9):** là một FSM sinh ra chuỗi Control word theo từng chu kỳ và nhận tín hiệu trạng thái (`Status`, vd `Data ≠ 0`) từ Datapath để quyết định chuyển trạng thái.

![Sơ đồ Datapath 3-port Register-file và Controller cho One's-counter](../hinh/c02_datapath_ones_counter.png)

*Cách đọc hình:* Ở mỗi chu kỳ clock, Controller (dựa trên trạng thái `Q2Q1Q0`, `Start` và `Status: Data ≠ 0`) xuất Control word điều khiển MUX, RF 3-port, ALU, Shifter và thanh ghi ngõ ra `OE`.

---

## 4. Ví dụ giải từng bước

### Ví dụ 1: Tính tần số cực đại Ripple Counter
Một Ripple Counter `N = 4` bit dùng FF có `t_pd = 25 ns`. Hỏi chu kỳ nhỏ nhất và tần số tối đa?
1. Tổng trễ cộng dồn: `T_min = N × t_pd = 4 × 25 = 100 ns`.
2. Tần số tối đa: `F_max = 1 / T_min = 1 / (100 × 10^-9 s) = 10 MHz`.

### Ví dụ 2: Mở rộng bộ nhớ RAM `256K × 16` từ chip `64K × 8`
1. Số chip theo độ rộng bit: `k_w = 16 / 8 = 2` chip song song cho mỗi bank.
2. Số bank theo dung lượng: `k_d = 256K / 64K = 4` bank.
3. Tổng số chip: `N = 2 × 4 = 8` chip `64K × 8`.
4. Bus địa chỉ tổng: `256K = 2^18` → cần `18` bit địa chỉ (`A[15:0]` nối chung cho 8 chip, `A[17:16]` đưa vào Decoder `2-to-4` tạo 4 tín hiệu `CS0..CS3`).

---

## 5. Lỗi hay nhầm
1. **Dùng công thức `F_max = 1/t_pd` cho Ripple Counter:** sai vì quên nhân số tầng `N`! Phải là `F_max = 1 / (N × t_pd)`.
2. **Nhầm số bit địa chỉ khi mở rộng độ rộng bit:** mở rộng từ `16K×8` lên `16K×32` **không** tăng số bit địa chỉ (vẫn 14 bit `A[13:0]`).
3. **Nhầm Stack và FIFO:** Stack là **LIFO** (1 con trỏ `Top`), FIFO là **FIFO** (2 con trỏ `Front` và `Back`).
4. **Bỏ quên điều kiện `Top = 1023` trong slide p28:** với bộ RAM `1K` (`0..1023`), slide quy ước đầy khi `Top = 1023` nên ô `1023` không được nạp (dung lượng dùng được 1023 từ).

---

## 6. Tóm tắt công thức
- Ripple Counter: `T_clock ≥ N × t_pd`; `F_max = 1 / (N × t_pd)`. (P1 p16)
- Dung lượng RAM `2^m × B` bit: `m` bit địa chỉ, `B` bit dữ liệu.
- Số chip cần để ghép RAM `D_target × W_target` từ chip `D_chip × W_chip`: `N = (D_target / D_chip) × (W_target / W_chip)`. (P1 p24–p25)
- Số bit chọn bank (đưa vào Decoder): `k = log2(D_target / D_chip)`.

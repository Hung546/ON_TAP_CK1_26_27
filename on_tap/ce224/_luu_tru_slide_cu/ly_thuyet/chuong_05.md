# CE224 — Chương 5 (Tuần 5): Thiết kế chương trình nhúng & Phân tích hệ thống

> **Nguồn chính:** `CE224 - Tuan 5.pptx` (37 slide, Khoa Kỹ thuật Máy tính, ĐH CNTT – ĐHQG-HCM)  
> **Board thực hành:** STM32F407VET6 “Black board” (ARM Cortex-M4F, 168 MHz, Flash 512 KB, SRAM 128 KB, CCM RAM 64 KB) *(s1, s12, s22)*  
> **Tài liệu tham khảo ghi trên slide:** Đoàn Duy, Lê Hoài Nghĩa – *Giáo trình Thiết kế hệ thống nhúng*, UIT 2020; E. Lee & S. Seshia – *Introduction to Embedded Systems*, 2nd ed.; ST RM0090 *(s37)*.

---

## 1. Mục tiêu chương *(s2)*

Sau khi học xong Chương 5, cần đạt được:
1. Vẽ được đồ thị luồng dữ liệu (**DFG** – Data Flow Graph) của một khối cơ bản (basic block) sau khi chuyển sang dạng gán đơn (single assignment / SSA).
2. Mô tả đầy đủ 4 công đoạn biên dịch và chuỗi tệp tin từ `.c` đến `.bin/.hex`.
3. Giải thích mô hình bộ nhớ C: stack frame, heap, `.data`/`.bss`/`.rodata`, căn lề (alignment), thứ tự byte (endianness) và bảo vệ bộ nhớ (**MPU** – Memory Protection Unit) trên Cortex-M4.
4. Áp dụng đúng `volatile`, `const`, và các tùy chọn tối ưu biên dịch (`-O0`, `-O2`, `-Os`, `-mfloat-abi=hard`).
5. Đo thời gian thực thi bằng `DWT->CYCCNT` (và 3 phương pháp khác), ước lượng thời gian thực thi xấu nhất (**WCET** – Worst-Case Execution Time), nắm 4 chế độ nguồn STM32F407.
6. Xây dựng test case từ use case → luồng sự kiện → scenario → test case; áp dụng 4 mức kiểm thử và unit test với **Unity**.

---

## 2. Kiến thức trọng tâm *(đánh dấu `★` phần dễ thi + căn cứ)*

| Mức độ | Chủ đề trọng tâm | Căn cứ từ slide |
| :---: | :--- | :--- |
| `★` | **DFG, Single Assignment (SSA) & Critical Path**: đổi tên biến, xác định đường dài nhất, số thanh ghi tối thiểu, chèn lệnh lấp khe pipeline | s4–s8, Bài tập 1 *(s36)* |
| `★` | **CDFG & độ phủ nhánh**: nút quyết định, cạnh quay ngược vòng lặp, số bộ dữ liệu kiểm thử | s7, Bài tập 2 *(s36)* |
| `★` | **Chuỗi biên dịch `arm-none-eabi-gcc`**: `.c → .i → .s → .o → .elf → .bin/.hex`, vai trò `.map`, `size`, `objdump`, `nm`, `readelf` | s10–s13, Bài tập 3 *(s36)* |
| `★` | **Mô hình bộ nhớ C**: `.text`, `.rodata`, `.data`, `.bss`, Heap, Stack; lỗi trả về con trỏ biến cục bộ | s15–s17, Bài tập 4 *(s36)* |
| `★` | **Alignment (padding trong struct) & Endianness** (`__REV`, `__REV16`) | s18 |
| `★` | **Từ khóa `volatile` & tính nguyên tử**: 2 loại lỗi (thiếu/thừa), `const` trong Flash, FPU đơn chính xác vs phần mềm | s22–s23, s27, Bài tập 5 *(s36)* |
| `★` | **WCET & đo chu kỳ `DWT->CYCCNT`**: `dt / 168.0f` (µs), tràn sau ~25 s, 4 cách đo trên board | s24–s26 |
| `—` | **MPU 8 vùng** (`RNR`, `RBAR`, `RASR`, `CTRL`) và **4 chế độ nguồn STM32F407** (`Run`, `Sleep`, `Stop`, `Standby`) | s20, s28 |
| `★` | **4 mức kiểm thử & Unity**: use case → test case, unit test trên host vs target/HIL | s30–s34, Bài tập 6 *(s36)* |

---

## 3. Cơ chế & phương pháp

### 3.1. Mô hình luồng dữ liệu: DFG & CDFG *(s4–s8)*

Ba mức mô hình chương trình *(s4)*:
- **Khối cơ bản (basic block) → DFG**: dãy lệnh chạy tuần tự, không có rẽ nhánh vào giữa hoặc ra giữa.
- **Chương trình có rẽ nhánh / vòng lặp → CDFG** (Control/Data Flow Graph).
- **Nhiều hàm gọi nhau → Call graph**.

Quy tắc vẽ **DFG** *(s4–s6)*:
- Đỉnh (node) = phép toán; cạnh (edge) = giá trị dữ liệu chảy từ nơi sinh ra tới nơi sử dụng.
- Cạnh chỉ biểu diễn **phụ thuộc dữ liệu thật sự**, không áp đặt thứ tự lệnh → cho phép sắp xếp lại lệnh.
- **Điều kiện bắt buộc:** mỗi biến chỉ được gán **đúng một lần** trong khối (dạng gán đơn – **single assignment / SSA**). Nếu một biến bị gán lại, phải đổi tên (`x1`, `x2`, …).
- **Đường găng (critical path):** chuỗi phụ thuộc dài nhất → giới hạn tốc độ dù có bao nhiêu ALU.
- **Số cạnh cắt ngang tại một thời điểm** = số giá trị phải giữ sống → gợi ý số thanh ghi tối thiểu cần dùng.

![DFG và CDFG Chương 5](../hinh/c05_dfg_example.png)

**CDFG** *(s7)*:
- Ghép các khối cơ bản (hình chữ nhật, bên trong là DFG) với nút quyết định (hình thoi).
- Vòng lặp biểu diễn bằng cạnh quay ngược (back-edge) về nút điều kiện.
- Số đường thực thi (path) tăng theo hàm mũ với số rẽ nhánh → ứng dụng để phân tích độ phủ nhánh và tìm **WCET**.

**Ứng dụng sắp xếp lệnh giảm xung đột pipeline (data hazard)** *(s8)*:
- Cortex-M4 có pipeline 3 tầng (`Fetch – Decode – Execute`). Lệnh dùng ngay kết quả vừa nạp bằng `LDR` sẽ bị **stall** 1 chu kỳ.
- Dựa vào DFG, chèn lệnh **không phụ thuộc** vào giữa (lấp khe – delay slot):
  ```asm
  ; Trước khi sắp xếp: bị STALL 2 lần
  LDR  r1, [r0]       ; nạp a[i]
  ADD  r2, r2, r1     ; STALL 1 chu kỳ
  LDR  r3, [r0, #4]   ; nạp a[i+1]
  ADD  r4, r4, r3     ; STALL 1 chu kỳ

  ; Sau khi sắp xếp lại dựa trên DFG: hết stall
  LDR  r1, [r0]
  LDR  r3, [r0, #4]   ; lấp khe
  ADD  r2, r2, r1
  ADD  r4, r4, r3
  ```
- Trên STM32F407: nhờ kiến trúc **Harvard**, nạp lệnh từ Flash và đọc dữ liệu từ SRAM diễn ra song song; đặt dữ liệu nóng vào **CCM RAM** giúp giảm tranh chấp bus với DMA trên SRAM chính.

---

### 3.2. Từ mã C đến mã máy ARM Thumb (`arm-none-eabi-gcc`) *(s10–s13)*

![Quy trình biên dịch và bố cục bộ nhớ C](../hinh/c05_compile_memory.png)

**Bốn công đoạn biên dịch** *(s10–s11)*:

| Bước | Công đoạn | Công cụ / Cờ lệnh | Công việc chính | Đầu ra |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Tiền xử lý | `cpp` / `gcc -E` | Chèn `#include`, thay `#define`, xử lý `#if/#ifdef`, xóa comment | `.i` (thuần C) |
| 2 | Biên dịch | `cc1` / `gcc -S -O2` | Từ vựng → token → cây AST → kiểm tra ngữ nghĩa → tối ưu → sinh mã | `.s` (hợp ngữ ARM) |
| 3 | Hợp dịch | `as` / `gcc -c` | Dịch sang mã máy, tạo bảng ký hiệu và mục tái định vị (relocation) | `.o` (ELF object) |
| 4 | Liên kết | `ld` (+ linker script) | Gộp `.o`, `libc`, `HAL`, phân bổ địa chỉ, giải quyết tham chiếu ngoài | `.elf` → `.bin`/`.hex` |

- `.elf` chứa thông tin gỡ lỗi (**DWARF**) cho GDB; `.bin` chỉ là ảnh nhị phân thuần nạp vào Flash (`arm-none-eabi-objcopy -O binary app.elf app.bin`).
- **`.map`** liệt kê địa chỉ của từng hàm/biến — công cụ số 1 khi truy tìm lỗi bộ nhớ *(s11)*.

**Bộ công cụ `arm-none-eabi` thường dùng** *(s12)*:
- `gcc -Os -g3`: tối ưu kích thước, giữ thông tin gỡ lỗi.
- `size app.elf`: xem dung lượng `text` / `data` / `bss` so với Flash 512 KB và SRAM 128 KB.
- `objdump -d app.elf > app.list`: tháo rời (disassemble) xem mã Thumb-2 thực tế.
- `nm -S --size-sort app.elf`: liệt kê ký hiệu và kích thước, tìm hàm/biến chiếm nhiều bộ nhớ.
- `readelf -S app.elf`: xem danh sách section và địa chỉ nạp.
- `gdb + openocd`: nạp, đặt breakpoint, xem thanh ghi qua ST-LINK (`target extended-remote localhost:3333`).

**Đặc điểm mã ARM Thumb-2 (ví dụ `swap`)** *(s13)*:
- ARM là kiến trúc **load/store**: chỉ `LDR`/`STR` truy cập bộ nhớ.
- Quy ước **AAPCS**: tham số vào `r0`, `r1`, …; giá trị trả về ở `r0`.
- `int` = 4 byte nên `v[k]` tính bằng `LSLS r3, r1, #2` rồi cộng `r0`.
- Thumb-2 trộn lệnh 16-bit và 32-bit → gọn hơn ARM thuần khoảng **30%**.

---

### 3.3. Mô hình bộ nhớ của ngôn ngữ C *(s15–s20)*

**Bốn nơi lưu dữ liệu** *(s15)*:
- **`.text` (Flash):** mã máy Thumb-2 và bảng vector ngắt.
- **`.rodata` (Flash):** biến `const` và chuỗi ký tự — ghi vào sẽ gây **HardFault**.
- **`.data` / `.bss` (SRAM):** biến toàn cục và `static` (khác 0 ở `.data`, bằng 0 ở `.bss`).
- **Stack (SRAM, mọc xuống):** tham số hàm, biến cục bộ, địa chỉ trả về, thanh ghi bảo toàn.
- **Heap (SRAM, mọc lên):** vùng nhớ do `malloc()`/`free()` cấp phát lúc chạy; con trỏ giữ địa chỉ vẫn nằm trên stack.

**Stack frame & tràn ngăn xếp (stack overflow)** *(s16)*:
- Khi vào ngắt (ISR), phần cứng Cortex-M tự đẩy **8 word** (`R0–R3`, `R12`, `LR`, `PC`, `xPSR`) = 32 byte vào stack đang dùng (nhiều hơn nếu có FPU).
- CubeIDE mặc định `_Min_Stack_Size = 1 KB` cho STM32F407.
- Kỹ thuật **stack painting**: tô stack bằng mẫu **`0xAA`** rồi đo mức dùng cao nhất.
- Tránh **đệ quy** trong hệ nhúng vì độ sâu phụ thuộc dữ liệu.

**Căn lề (alignment) & thứ tự byte (endianness)** *(s18)*:
- `int` 4 byte thường đặt tại địa chỉ chia hết cho 4 (hex tận cùng `0, 4, 8, c`).
- Trình biên dịch tự chèn byte đệm (**padding**) trong `struct`; xếp trường từ **lớn đến nhỏ** để tiết kiệm RAM.
- Cortex-M4 cho phép `LDR`/`STR` thường không căn lề (nhưng chậm hơn), còn `LDM`/`STM` và lệnh FPU **bắt buộc căn lề** (sai → **UsageFault**).
- **Little-endian** (ARM, x86): byte thấp nằm ở địa chỉ thấp (`0x12345678` → `p[0]=0x78, p[1]=0x56, p[2]=0x34, p[3]=0x12`). Giao thức mạng dùng **big-endian**. Chuyển đổi bằng lệnh phần cứng `__REV(x)` / `__REV16(v)`.

**Heap (`malloc`/`free`)** *(s19)*:
- Chi phí thời gian không xác định trước, nguy cơ **rò rỉ bộ nhớ** (memory leak) và **phân mảnh** (fragmentation).
- **Khuyến nghị:** ưu tiên cấp phát tĩnh hoặc memory pool cố định kích thước; **không bao giờ gọi `malloc`/`free` trong ISR**. Nếu buộc phải dùng thì cấp phát một lần lúc khởi động.

**MPU (Memory Protection Unit)** *(s20)*:
- Cortex-M4 / STM32F407 có MPU tùy chọn với **8 vùng** lập trình được.
- Mỗi vùng cấu hình: địa chỉ nền, kích thước (lũy thừa 2, từ **32 byte**), quyền đọc/ghi cho privileged/unprivileged, cấm thực thi (`XN`).
- Vi phạm quyền sinh **MemManage fault** (`MemManage_Handler`). Khác MMU ở chỗ MPU **không dịch địa chỉ** và **không có bộ nhớ ảo** nên nhanh và xác định.
- Thanh ghi chính: `MPU->RNR` (chọn vùng 0–7), `MPU->RBAR` (địa chỉ nền), `MPU->RASR` (kích thước + quyền + enable), `MPU->CTRL |= 1`.
- Ứng dụng: đặt vùng cấm truy cập ngay dưới đáy stack để bắt stack overflow ngay lập tức.

---

### 3.4. Tối ưu mã, `volatile`, WCET & năng lượng *(s22–s28)*

**Nguyên tắc tối ưu** *(s22)*: đo trước khi tối ưu (80% thời gian nằm ở 20% mã), tối ưu thuật toán trước tối ưu mã sau.
- **`const`** → đẩy sang `.rodata` (Flash 512 KB) để tiết kiệm SRAM (128 KB).
- **Cờ biên dịch:** `-O0` (gỡ lỗi), `-O2` (tốc độ), `-Os` (kích thước), `-flto` (liên kết toàn chương trình).
- **Bảng tra (LUT) & `static inline`**: đánh đổi Flash lấy tốc độ CPU.
- **Số thực & FPU:** Cortex-M4F có FPU đơn chính xác (`-mfpu=fpv4-sp-d16 -mfloat-abi=hard`) → luôn thêm hậu tố `f` cho hằng số float (`3.14f`) để tránh bị nâng lên `double`.

**Từ khóa `volatile`** *(s23)*:
- Nghĩa là: *“giá trị có thể thay đổi ngoài tầm kiểm soát của đoạn mã này”* → cấm trình biên dịch giữ giá trị trong thanh ghi.
- **Bắt buộc dùng cho:** (1) thanh ghi ngoại vi, (2) biến ISR ghi – `main` đọc, (3) bộ nhớ dùng chung với DMA.
- **`volatile` KHÔNG đảm bảo tính nguyên tử (atomicity):** muốn cập nhật nguyên tử phải dùng `__disable_irq()`/`__enable_irq()` hoặc `LDREX`/`STREX`.
- **Tránh dùng thừa:** trong vòng lặp tính tổng nên gom vào biến tạm không `volatile`, xong mới gán ra ngoài.

**WCET & đo thời gian trên STM32F407 @ 168 MHz** *(s24–s26)*:
- Hệ thời gian thực quan tâm **WCET** (Worst-Case Execution Time), không phải thời gian trung bình.
- 2 phương pháp: **phân tích tĩnh** (đếm chu kỳ theo CDFG — an toàn nhưng bi quan) và **đo thực nghiệm** (chính xác nhưng chỉ đúng với tập dữ liệu đã thử).
- Nguồn gây biến thiên: rẽ nhánh theo dữ liệu, cache/ART, wait-state Flash, tranh chấp bus với DMA, ngắt xen vào.
- Ở 168 MHz: **1 chu kỳ ≈ 5,95 ns**; ALU đơn giản: 1 chu kỳ; `LDR`/`STR` SRAM: 2 chu kỳ; vào/ra ISR: ~12+12 chu kỳ; chia nguyên 32-bit: 2–12 chu kỳ; `VMUL.F32`: 1 chu kỳ *(s24)*.

| Kỹ thuật đo *(s26)* | Độ phân giải | Ưu điểm / Hạn chế |
| :--- | :--- | :--- |
| **`DWT->CYCCNT`** | 1 chu kỳ (5,95 ns) | Chính xác nhất, không cần dây; tràn sau ~25 s ở 168 MHz; cần debug enable; trừ sai số đo 4–6 chu kỳ |
| **Timer tự do (`TIM2` 32-bit)** | 1 tick timer | Đo được khoảng rất dài; tốn 1 timer |
| **Toggle GPIO + oscilloscope/LA** | ns (theo máy đo) | Thấy được cả ngắt và jitter; dùng `GPIOA->BSRR`; cần máy đo + 1 chân rỗi |
| **SWO / ITM trace** | Sự kiện | `printf` không chặn qua PB3-SWO; cần ST-LINK hỗ trợ SWV |

**Các chế độ nguồn STM32F407** *(s28)*:

| Chế độ | Dòng tiêu thụ điển hình | Trạng thái & cách đánh thức |
| :--- | :--- | :--- |
| **Run (168 MHz)** | ~87 mA | Toàn bộ chạy; giảm clock hoặc tắt ngoại vi không dùng |
| **Sleep (`WFI`/`WFE`)** | ~30 mA | CPU dừng, ngoại vi & clock vẫn chạy; mọi ngắt đánh thức |
| **Stop** | vài trăm µA | Clock tắt, SRAM & thanh ghi giữ nguyên; đánh thức bằng `EXTI`/`RTC` |
| **Standby** | vài µA | Chỉ backup domain & RTC sống; đánh thức bằng `WKUP` (`PA0`), reset toàn bộ |

---

### 3.5. Kiểm thử hệ thống nhúng & Unity *(s30–s34)*

**Quy trình từ yêu cầu đến test case** *(s30)*:
`Use case` → `Luồng sự kiện` (chính / thay thế / ngoại lệ) → `Scenario` (dữ liệu cụ thể) → `Test case` (điều kiện đầu + dữ liệu vào + kết quả mong đợi + cách quan sát).

**Host unit test vs Target / HIL** *(s32)*:
- **Unit test trên host (Unity / Ceedling / CppUTest):** biên dịch bằng `gcc` trên PC, mock phần cứng; chạy nhanh trong vài giây, đo độ phủ mã (`gcov`), dễ đưa vào CI; không bắt được lỗi thời gian, thanh ghi, điện.
- **Test trên target & HIL (Hardware-in-the-Loop):** nạp lên STM32F407 thật, bắt lỗi phần cứng/clock/ngắt/stack overflow; HIL nối board với mô phỏng môi trường để thử tình huống nguy hiểm.

**Bốn mức kiểm thử** *(s34)*:
1. **Unit test:** 1 hàm/module, chạy trên host, mục tiêu phủ hết nhánh của CDFG.
2. **Integration test:** driver + logic + giao thức, chạy trên board thật.
3. **System test:** toàn hệ thống theo use case (gồm cả thời gian và năng lượng).
4. **Regression test:** chạy lại sau mỗi lần sửa; mỗi lỗi đã sửa biến thành 1 test mới.

---

## 4. Ví dụ giải từng bước

### Ví dụ 1: Chuyển sang SSA, tìm critical path & số thanh ghi tối thiểu *(s5–s6, Bài tập 1 s36)*
Cho khối cơ bản: `w = a + b;  x = a - c;  y = x + d;  x = a + c;  z = y + e;`
1. **Đổi tên sang dạng gán đơn (SSA):** biến `x` bị gán 2 lần → đổi thành `x1` và `x2`:
   ```c
   w  = a + b;
   x1 = a - c;
   y  = x1 + d;
   x2 = a + c;   // giá trị "sống" cuối của x khi ra khỏi khối
   z  = y + e;
   ```
2. **Critical path:** chuỗi phụ thuộc dài nhất là `a → x1 → y → z` (cũng có thể từ `c → x1 → y → z`), độ dài **3 phép toán**.
3. **Tối ưu lịch lệnh:** `w` và `x2` độc lập với chuỗi chính → có thể đặt xen để lấp khe pipeline.

### Ví dụ 2: Tính kích thước `struct` do alignment *(s18)*
```c
struct Bad  { char a; int b; char c; }; // 1 + (3 pad) + 4 + 1 + (3 pad) = 12 byte
struct Good { int b; char a; char c; }; // 4 + 1 + 1 + (2 pad cuối)       =  8 byte
```
Sắp xếp trường từ lớn đến nhỏ (`int` trước `char`) giúp giảm **4 byte** trên mỗi phần tử.

### Ví dụ 3: So sánh FPU cứng vs phần mềm khi nhân 1000 số `float` @ 168 MHz *(s27)*
| Cấu hình biên dịch | Số chu kỳ | Thời gian (`dt / 168`) | Nhận xét |
| :--- | :---: | :---: | :--- |
| `-mfloat-abi=hard` (`float`) | **1 060** | **~6,3 µs** | Nhanh nhất (gấp **~21×** so với soft) |
| Dùng `double` (dù bật FPU) | 3 200 | ~19,0 µs | FPU M4F chỉ hỗ trợ đơn chính xác |
| `-mfloat-abi=soft` (`float`) | 22 400 | ~133,3 µs | Mô phỏng bằng phần mềm |

---

## 5. Lỗi hay nhầm

1. **Quên đổi tên biến trước khi vẽ DFG** → tạo vòng lặp giả hoặc sai phụ thuộc dữ liệu khi biến bị gán lại *(s4–s5)*.
2. **Trả về con trỏ tới biến cục bộ (`return &b;`)** → vùng nhớ trên stack bị ghi đè khi hàm khác hoặc ISR chạy. Sửa bằng trả về giá trị hoặc truyền con trỏ đầu ra `out`; hạn chế dùng `static` vì làm mất tính tái nhập (reentrant) *(s17)*.
3. **Tưởng `volatile` đảm bảo tính nguyên tử** → sai; vẫn có thể bị ngắt xen giữa câu lệnh đọc–sửa–ghi *(s23)*.
4. **Dùng thừa `volatile` trong vòng lặp tính toán** → mỗi vòng đều đọc/ghi RAM, làm chậm mã *(s23)*.
5. **Viết hằng số thực không có hậu tố `f` (`3.14` thay vì `3.14f`)** → biểu thức bị nâng lên `double`, mất lợi thế FPU đơn chính xác *(s27)*.
6. **Gọi `malloc`/`free` trong ISR** → thời gian không xác định, dễ deadlock/hỏng heap *(s19)*.
7. **Chỉ kiểm thử dựa vào mã nguồn thay vì use case** → dễ chỉ kiểm lại chính giả định sai của mình *(s30)*.

---

## 6. Tóm tắt công thức & thông số cần nhớ

- **Chu kỳ CPU @ 168 MHz:** `T = 1 / 168 MHz ≈ 5,95 ns`; chuyển chu kỳ sang µs: **`t (µs) = dt / 168.0f`** *(s24–s25)*.
- **Thời gian tràn `DWT->CYCCNT` (32-bit):** `2^32 / 168×10^6 ≈ 25,56 s` *(s25)*.
- **Sai số phép đo `DWT->CYCCNT`:** trừ khoảng **4–6 chu kỳ** *(s25)*.
- **Kích thước context tự đẩy khi vào ISR (Cortex-M):** **8 word = 32 byte** *(s16)*.
- **MPU Cortex-M4:** **8 vùng**, kích thước lũy thừa 2 từ **32 byte** trở lên *(s20)*.
- **Stack painting:** mẫu **`0xAA`**, `_Min_Stack_Size` mặc định CubeIDE = **1 KB** *(s16)*.
- **Little-endian:** `0x12345678` → `[0x78, 0x56, 0x34, 0x12]` từ địa chỉ thấp đến cao *(s18)*.

# Chương 7: Đa vi xử lý (Multiprocessors)

> **Nguồn chính:** `CE224 - Tuan 7.pptx` (35 slide) — Board thực hành: STM32F407VET6 “Black board” (ARM Cortex-M4F, 168 MHz).  
> **Tham khảo giáo trình (s35):** Đoàn Duy, Lê Hoài Nghĩa – *Giáo trình Thiết kế hệ thống nhúng*, UIT 2020; E. Lee & S. Seshia – *Introduction to Embedded Systems*, 2nd ed.; ST RM0090 Reference Manual.

---

## 1. Mục tiêu chương (s2)

Sau khi học xong chương này, sinh viên cần:
- Giải thích giới hạn song song mức lệnh (ILP), tường công suất (power wall) và áp dụng **định luật Amdahl**.
- Phân biệt **song song** (*parallel*) và **đồng thời** (*concurrent*); phân biệt đa vi xử lý (*multiprocessor*) và đa lõi (*multicore*).
- So sánh các kiến trúc kết nối: UMA bus dùng chung, crossbar, mạng đa tầng (omega) và NUMA/CC-NUMA.
- Viết và giải thích được **spinlock** bằng `LDREX/STREX` trên ARM Cortex, cùng giao thức đồng nhất cache **MESI**.
- Trình bày 3 mô hình hệ điều hành đa xử lý và 3 chiến lược định thời đa xử lý.
- Áp dụng **định thời mức Hu** và giải thích **bất thường Richard (Graham)**.
- Nhận ra tính song song sẵn có trên STM32F407 qua ma trận bus AHB và Timer + ADC + DMA.

---

## 2. Kiến thức trọng tâm (`★` dễ thi)

| Mục | Nội dung | Mức độ | Căn cứ |
|---|---|---|---|
| ★ 2.1 | Định luật Amdahl: tính tăng tốc $S(N)$, trần $1/(1-P)$ và tìm $P$ | Rất dễ thi | s5, s34 (BT1) |
| ★ 2.2 | Phân biệt *concurrent* vs *parallel*; phụ thuộc dữ liệu | Dễ thi | s7 |
| ★ 2.3 | So sánh chi phí & đặc điểm: UMA bus, Crossbar ($n^2$), Omega ($\frac{n}{2}\log_2 n$), NUMA/CC-NUMA | Rất dễ thi | s11–15, s34 (BT2) |
| ★ 2.4 | Spinlock `LDREX/STREX` + `DMB` + `WFE/SEV`; vì sao `volatile` không đủ | Rất dễ thi | s17–18, s34 (BT5) |
| ★ 2.5 | Giao thức đồng nhất cache **MESI** (M/E/S/I), snooping vs directory | Rất dễ thi | s19 |
| ★ 2.6 | Định thời mức Hu (critical path) & vẽ giản đồ Gantt | Rất dễ thi | s25, s34 (BT3) |
| ★ 2.7 | Bất thường Richard (Graham): tính không đơn điệu của định thời đa xử lý | Dễ thi | s26–27, s34 (BT4) |
| 2.8 | 3 mô hình OS đa xử lý & khoá nhân (BKL vs fine-grained) | Hay hỏi TN | s22–23 |
| 2.9 | Zynq-7000, STM32H7 và đa master trên STM32F407 (Timer+ADC+DMA) | Hay hỏi TN/TH | s29–32, s34 (BT6) |

---

## 3. Cơ chế & phương pháp chi tiết

### 3.1. Vì sao cần đa vi xử lý & Định luật Amdahl (s4–5)

**Bốn động lực chính (s4):**
1. **Nhu cầu ứng dụng:** xử lý ảnh, video, mạng nơ-ron, điều khiển nhiều trục, radar vượt quá năng lực một lõi.
2. **Công nghệ bán dẫn (tường công suất — power wall):** mật độ công suất giới hạn xung nhịp ở vài GHz. Trong hệ nhúng, công suất động $P_{\text{dyn}} \propto V^2 \cdot f$, nên **2 lõi ở 100 MHz** tiêu thụ ít điện hơn **1 lõi ở 200 MHz**.
3. **Giới hạn ILP:** *superscalar* và *VLIW* chỉ khai thác được vài lệnh độc lập mỗi chu kỳ; thêm đơn vị chức năng cho lợi ích giảm dần.
4. **Cách ly chức năng:** tác vụ thời gian thực (real-time) chạy trên lõi riêng, ứng dụng người dùng chạy trên lõi khác để không can thiệp lẫn nhau.

**Cái giá phải trả (s4):** chương trình tuần tự không tự nhanh hơn; phải chia tác vụ, đồng bộ hoá, giữ đồng nhất cache; cache đa cấp chia sẻ làm thời gian khó dự đoán (không thích hợp cho thời gian thực cứng).

**★ Định luật Amdahl (s5):**  
Với $P$ là tỷ lệ phần chương trình **song song hoá được** ($0 \le P \le 1$) và $N$ là số lõi:
$$S(N) = \frac{1}{(1 - P) + \dfrac{P}{N}}, \qquad S_{\max} = \lim_{N \to \infty} S(N) = \frac{1}{1 - P}$$

![Đồ thị tăng tốc theo định luật Amdahl](../hinh/c07_amdahl_speedup.png)

*Hình 1: Đường cong tăng tốc $S(N)$ theo định luật Amdahl cho $P = 50\%, 75\%, 85\%, 90\%, 95\%$. Phần tuần tự $(1-P)$ đặt trần tuyệt đối cho hiệu năng.*

### 3.2. Các mức độ song song & Concurrent vs Parallel (s6–9)

Slide 6 trình bày **6 mức độ song song** trong hệ thống tính toán:
1. **Mức bit (bit-level):** tăng độ rộng đường dữ liệu $8 \to 16 \to 32 \to 64$ bit.
2. **Mức lệnh (ILP):** pipeline, superscalar, VLIW, subword (SIMD/DSP của Cortex-M4).
3. **Mức luồng (thread-level):** nhiều luồng chia sẻ bộ nhớ chạy trên nhiều lõi hoặc SMT (*hyper-threading*).
4. **Mức tác vụ (task-level):** các tác vụ độc lập chạy trên các vi xử lý khác nhau (một lõi điều khiển động cơ, lõi kia xử lý mạng).
5. **Mức dữ liệu (data-level):** cùng một phép toán trên nhiều phần tử (SIMD, GPU, vector processor).
6. **Mức hệ thống (system-level):** nhiều nút tính toán nối mạng (cluster, hệ phân tán, mạng cảm biến, edge–cloud).

**★ Song song (*parallel*) vs Đồng thời (*concurrent*) (s7):**
- **Đồng thời (*concurrent*):** các phần thực thi đồng thời về mặt **logic**, có thể vẫn đan xen trên **một CPU**.
- **Song song (*parallel*):** các phần thực thi đồng thời về mặt **vật lý** trên phần cứng riêng biệt (nhiều lõi/chip).
- Quan hệ: **song song ⇒ luôn đồng thời**, nhưng đồng thời trên 1 lõi thì **không** song song.
- Trong hệ nhúng, đồng thời quan trọng hơn hiệu năng vì thế giới vật lý diễn ra đồng thời.

**Phụ thuộc dữ liệu — Ví dụ 2.5 (s7):**
```c
// Độc lập -> chạy song song được
piSquared = pi * pi;
piCubed   = pi * pi * pi;

// Phụ thuộc -> bắt buộc tuần tự
piSquared = pi * pi;
piCubed   = piSquared * pi;
```

**Phân biệt khái niệm phần cứng (s8–9):**
- **Đa vi xử lý (*multiprocessor*):** nhiều chip CPU riêng trên cùng bo mạch dùng chung bộ nhớ.
- **Đa lõi (*multicore*):** nhiều lõi CPU trên cùng một chip (vd: Cortex-A53 4 lõi, STM32H7 M7+M4, ESP32).
- **SMT (*simultaneous multithreading*):** một lõi có nhiều tập thanh ghi, luân phiên lệnh của nhiều luồng (Intel Hyper-Threading).
- **Đa master trên bus:** nhiều khối có thể khởi tạo giao dịch bus (STM32F407: CPU + 2 DMA + Ethernet + USB HS).
- **Đồng xử lý (*co-processor*):** khối chuyên dụng (FPU, CRC, mật mã, NPU).
- **Đồng nhất (*homogeneous*):** SMP (các lõi giống hệt nhau, cùng tập lệnh).
- **Không đồng nhất (*heterogeneous*):** ARM big.LITTLE, Xilinx Zynq-7000 (2×Cortex-A9 + FPGA), STM32H7 (M7 + M4), ESP32 (2×Xtensa + ULP), TI OMAP4440. Ưu điểm: tác vụ thời gian thực có lõi riêng để tránh bị ứng dụng người dùng làm nhiễu.

### 3.3. Kiến trúc phần cứng kết nối đa vi xử lý (s11–15)

| Kiến trúc / Topology | Đặc điểm chính | Chi phí / Số phần tử | Độ trễ / Điểm nghẽn | Mở rộng |
|---|---|---|---|---|
| **UMA bus dùng chung** (s11) | Mọi CPU truy cập mọi ô nhớ cùng thời gian qua 1 bus | Rẻ nhất | Tranh chấp bus; bão hoà ở 4–8 CPU (không cache) | Kém |
| **Crossbar** (s12) | Không chặn (*non-blocking*), mọi hoán vị nguồn–đích chạy song song | $n \times m$ ($n^2$ điểm giao) | Xung đột khi 2 CPU cùng truy cập 1 module nhớ | Nhỏ (STM32F407 AHB: 8×7) |
| **Mạng đa tầng / Omega** (s13) | $\log_2 n$ tầng chuyển mạch $2\times 2$ (*perfect shuffle*), định tuyến theo bit đích | $\frac{n}{2}\log_2 n$ chuyển mạch | Độ trễ $\log_2 n$; **có thể chặn (*blocking*)** dù đích khác nhau | Trung bình–khá |
| **NUMA / CC-NUMA** (s14) | Mỗi nút có bộ nhớ cục bộ; cùng không gian địa chỉ; thư mục (*directory*) giữ đồng nhất cache | Theo số nút + bộ nhớ thư mục | Cục bộ nhanh, từ xa chậm hơn 2–10 lần | Rất tốt (hàng trăm nút) |
| **Mesh 2D / Torus / NoC** (s15) | Nối 4 láng giềng (torus có vòng biên giảm nửa đường kính); NoC dùng router + gói tin trên chip | Tuyến tính theo $n$ | Đường kính mesh: $2(\sqrt{n}-1)$ | Chuẩn SoC nhiều lõi |

### 3.4. Đồng bộ hoá & Spinlock `LDREX/STREX` (s17–18)

Trên hệ **đơn lõi**, tắt ngắt đủ để tạo vùng tới hạn; trên hệ **đa lõi**, tắt ngắt **không đủ** vì lõi khác vẫn chạy. Cần lệnh đọc–sửa–ghi **nguyên tử** ở mức phần cứng:
- `TSL / TAS` (*Test and Set Lock*): đọc giá trị cũ và ghi `1` trong một giao dịch bus khoá.
- `SWP / XCHG`: hoán đổi thanh ghi với ô nhớ.
- `LDREX / STREX` (ARMv7): đọc độc quyền (*load-exclusive*) và ghi có điều kiện (*store-exclusive*), **không cần khoá bus**.
- `CAS` (*Compare and Swap*): nền tảng cho cấu trúc dữ liệu không khoá (*lock-free*).

**★ Cài đặt spinlock trên ARM Cortex (s18):**
```c
#include "cmsis_gcc.h"

/* lock = 0: ranh; lock = 1: dang bi giu */
void spin_lock(volatile uint32_t *lock) {
  uint32_t status;
  do {
    while (__LDREXW(lock) != 0)   // doc doc quyen (exclusive)
      __WFE();                    // ngu cho su kien de tiet kiem dien
    status = __STREXW(1, lock);   // ghi co dieu kien (0 = thanh cong, 1 = that bai)
  } while (status != 0);          // that bai -> lap lai toan bo chu trinh
  __DMB();                        // rao can bo nho (Data Memory Barrier)
}

void spin_unlock(volatile uint32_t *lock) {
  __DMB();                        // dam bao ghi trong vung toi han hoan tat truoc khi nha khoa
  *lock = 0;
  __SEV();                        // danh thuc cac loi dang ngu o WFE
}
```
- **Vì sao `volatile` không đủ (s17 notes):** `volatile` chỉ ngăn trình biên dịch tối ưu hoá lệnh đọc/ghi, **không** đảm bảo tính nguyên tử và **không** tạo rào cản bộ nhớ.
- **Khi nào dùng spinlock:** chỉ khi vùng tới hạn **rất ngắn**; nếu dài, nên dùng mutex của OS để chặn (block) tác vụ thay vì quay vòng đốt CPU/điện.
- Trên STM32H7 hai lõi có sẵn **HSEM** (*Hardware Semaphore*) ở mức thanh ghi.

### 3.5. Giao thức đồng nhất cache MESI (s19)

| Trạng thái | Ý nghĩa khối dữ liệu trong cache hiện tại | Cache khác có bản sao? |
|---|---|---|
| **M** – Modified | Đã bị sửa (*dirty*), khác bộ nhớ chính; cache này phải ghi lại | Không (duy nhất) |
| **E** – Exclusive | Sạch (*clean*), giống bộ nhớ chính; chỉ cache này giữ | Không (duy nhất) |
| **S** – Shared | Sạch (*clean*), giống bộ nhớ chính | Có (nhiều cache cùng đọc) |
| **I** – Invalid | Không hợp lệ, phải nạp lại từ bộ nhớ hoặc cache khác | Không xác định |

- Khi một lõi muốn **GHI** vào khối ở trạng thái **S**, nó phát thông điệp vô hiệu hoá (*invalidate*) để mọi bản sao khác chuyển sang **I**, rồi khối của nó mới chuyển sang **M**.
- **Snooping:** mọi cache cùng nghe bus (chỉ hợp hệ nhỏ vì lưu lượng broadcast lớn).
- **Directory:** thư mục ghi nhận nút nào giữ bản sao, chỉ gửi *invalidate* tới đúng các nút đó (hợp CC-NUMA lớn).
- **False sharing (s19 notes):** hai biến khác nhau nằm chung một dòng cache khiến hai lõi liên tục vô hiệu hoá dòng cache của nhau dù không dùng chung dữ liệu.

### 3.6. Hệ điều hành đa xử lý & Chiến lược định thời (s20–27)

**Bốn kỹ thuật phân bổ tác vụ (s20):**
1. **Phân chia (*partitioning*):** gán tĩnh tác vụ cho lõi ngay khi thiết kế (mỗi lõi có ready queue riêng; dễ phân tích khả định thời; là bài toán bin packing — NP-khó).
2. **Cân bằng tải (*load balancing*):** chuyển tác vụ sang lõi rảnh (tốt cho thông lượng trung bình, khó đảm bảo deadline cứng).
3. **Ái lực (*affinity*):** giữ tác vụ ở lõi cũ để tận dụng cache nóng (`sched_setaffinity`, `vTaskCoreAffinitySet`).
4. **Di chuyển (*migration*):** toàn cục (chạy lõi bất kỳ), hạn chế (giữa các lần thực thi), hoặc không di chuyển (phân chia tĩnh).

**Ba mô hình OS đa xử lý (s22):**
- **Mỗi CPU một OS:** mỗi lõi chạy một bản sao nhân riêng (đơn giản, không tranh chấp nhân; khó cân bằng tải). *Ví dụ: STM32H7 chạy 2 ảnh firmware M7 và M4 giao tiếp qua shared memory + HSEM.*
- **Chủ – tớ (*master–slave*):** 1 CPU chạy toàn bộ nhân, các CPU khác chỉ chạy tác vụ người dùng (không tranh chấp nhân nhưng CPU chủ dễ nghẽn).
- **Đa xử lý đối xứng (*SMP*):** 1 bản nhân duy nhất, CPU nào cũng chạy được mã nhân (cân bằng tải tốt, mở rộng tốt nhất; cần khoá bảo vệ nhân). *Ví dụ: Linux, FreeRTOS SMP trên ESP32, RP2040.*

**Khoá trong nhân (s23):**
- **Khoá nhân duy nhất (BKL — Big Kernel Lock):** 1 spinlock toàn cục cho cả nhân; dễ cài đặt nhưng tuần tự hoá mọi lời gọi hệ thống.
- **Khoá mịn (*fine-grained locking*):** mỗi cấu trúc dữ liệu nhân có khoá riêng; tăng song song nhưng dễ deadlock nếu không quy ước thứ tự lấy khoá. Bổ sung bằng biến nguyên tử, RCU (*read-copy-update*), dữ liệu *per-CPU*.

**Ba chiến lược định thời đa xử lý (s24):**
- **Chia sẻ thời gian (*time sharing*):** 1 hàng đợi chung; cân bằng tải tự động nhưng tranh chấp hàng đợi và mất cache affinity.
- **Chia sẻ không gian (*space sharing*):** cấp 1 nhóm CPU cho 1 ứng dụng đa luồng chạy không trưng dụng; không có context switch nhưng lãng phí CPU khi chờ I/O.
- **Định thời theo nhóm (*gang scheduling*):** các luồng cùng ứng dụng chạy đồng thời trong các khe thời gian (*time slot*) đồng bộ toàn hệ thống.

**★ Định thời mức Hu (Hu's level scheduling) (s25):**
- Mức (*level*) của tác vụ $\tau_i$ là **tổng thời gian thực thi lớn nhất** trên một đường đi từ $\tau_i$ đến tác vụ lá (không có tác vụ phụ thuộc sau nó).
- Mức càng lớn → ưu tiên càng cao (thuộc họ *critical path*). Bộ định thời danh sách (*list scheduler*) cấp tác vụ ưu tiên cao nhất cho lõi rảnh trước.

**★ Bất thường Richard (Graham) — Định lý 7.4 (s26):**
Định thời đa xử lý là **không đơn điệu** (*non-monotonic*): với bài toán gốc (9 tác vụ, 3 vi xử lý, makespan = 12):
- Giảm **mọi** thời gian thực thi đi 1 đơn vị → makespan **tăng** lên 13.
- Thêm vi xử lý thứ 4 (+33% năng lực) → makespan **tăng** lên 15.
- Bỏ bớt ràng buộc ưu tiên → makespan **tăng** lên 16.
Ngoài ra, **bất thường do mutex (s27):** giảm thời gian thực thi của một tác vụ có thể đảo thứ tự lấy mutex giữa hai tác vụ khác và làm tổng thời gian thực thi tăng lên.

### 3.7. SoC đa lõi & Đa master STM32F407 (s29–32)

- **Xilinx Zynq-7000 (s29):** không đồng nhất — PS (2×Cortex-A9 đến 1 GHz) + PL (FPGA) nối qua bus chuẩn **AXI**.
- **STM32F407 (s30–32):** tuy chỉ có **1 lõi CPU**, nhưng có **8 master** trên ma trận bus AHB đa lớp (CPU + 2 DMA + Ethernet MAC + USB HS...). Nhiều cặp master–slave chạy **song song thật sự** nếu không trùng slave.
- **Vùng CCM 64 KB:** chỉ CPU truy cập được (DMA **không** truy cập được) → dùng cho stack/dữ liệu nóng để tránh tranh chấp bus với DMA.
- **Mẫu song song không cần lõi thứ 2 — Timer + ADC + DMA (s31):**
  - `TIM2` kích hoạt `ADC1` định kỳ (vd 10 kHz), `DMA2 Stream0` ghi kết quả vào `buf[256]` trong SRAM thường.
  - Dùng **double buffering**: `HAL_ADC_ConvHalfCpltCallback` xử lý nửa đầu trong khi DMA ghi nửa sau; `HAL_ADC_ConvCpltCallback` xử lý nửa sau. Jitter lấy mẫu gần bằng 0.

---

## 4. Ví dụ giải từng bước (từ Bài tập s34)

### Ví dụ 1 (Bài tập 1, s34) — Định luật Amdahl
**Đề bài:** Chương trình có $P = 85\%$ song song hoá được. Tính $S(N)$ với $N = 2, 4, 16, 64$ và trần tăng tốc. Cần $P$ bao nhiêu để đạt $S(16) = 10\times$?

**Lời giải (đã kiểm bằng script Python `c07_amdahl_speedup.py`):**
- Với $P = 0.85$, $1 - P = 0.15$:
  - $N = 2$: $S(2) = \frac{1}{0.15 + 0.85/2} = \frac{1}{0.575} \approx \mathbf{1.74\times}$
  - $N = 4$: $S(4) = \frac{1}{0.15 + 0.85/4} = \frac{1}{0.3625} \approx \mathbf{2.76\times}$
  - $N = 16$: $S(16) = \frac{1}{0.15 + 0.85/16} \approx \mathbf{4.92\times}$
  - $N = 64$: $S(64) = \frac{1}{0.15 + 0.85/64} \approx \mathbf{6.12\times}$
  - Trần tăng tốc: $S_{\max} = \frac{1}{0.15} \approx \mathbf{6.67\times}$
- Để đạt $S(16) = 10$:
  $$\frac{1}{(1 - P) + P/16} = 10 \implies 1 - \frac{15}{16}P = 0.1 \implies P = \frac{0.9}{15/16} = \mathbf{0.96\ (96\%)}$$

### Ví dụ 2 (Bài tập 3, s34) — Định thời mức Hu
**Đề bài:** $\tau_1 \to \{\tau_2, \tau_3\}$, $\tau_2 \to \{\tau_4, \tau_5\}$, $\tau_3 \to \tau_6$; mọi $e_i = 1$. Tính mức Hu và vẽ giản đồ Gantt trên 2 và 3 vi xử lý.

**Lời giải:**
- Tính ngược từ các tác vụ lá:
  - $L(\tau_4) = L(\tau_5) = L(\tau_6) = 1$
  - $L(\tau_2) = 1 + \max(L(\tau_4), L(\tau_5)) = 2$; $L(\tau_3) = 1 + L(\tau_6) = 2$
  - $L(\tau_1) = 1 + \max(L(\tau_2), L(\tau_3)) = 3$
- **Trên 2 vi xử lý:**
  - $t \in [0,1)$: P1 chạy $\tau_1$, P2 rảnh.
  - $t \in [1,2)$: P1 chạy $\tau_2$, P2 chạy $\tau_3$.
  - $t \in [2,3)$: P1 chạy $\tau_4$, P2 chạy $\tau_5$.
  - $t \in [3,4)$: P1 chạy $\tau_6$, P2 rảnh. → **Makespan = 4**.
- **Trên 3 vi xử lý:**
  - $t \in [0,1)$: P1 chạy $\tau_1$.
  - $t \in [1,2)$: P1 chạy $\tau_2$, P2 chạy $\tau_3$.
  - $t \in [2,3)$: P1 chạy $\tau_4$, P2 chạy $\tau_5$, P3 chạy $\tau_6$. → **Makespan = 3** (bằng đúng độ dài đường găng).

![Đồ thị ưu tiên và giản đồ Gantt định thời mức Hu](../hinh/c07_hu_scheduling.png)

*Hình 2: Đồ thị DAG với mức Hu và so sánh makespan khi chạy trên 2 vi xử lý (makespan = 4) vs 3 vi xử lý (makespan = 3).*

---

## 5. Lỗi hay nhầm

- **Nhầm `volatile` là đủ để đồng bộ đa lõi:** `volatile` không tạo tính nguyên tử và không thay thế rào cản bộ nhớ (`__DMB()`).
- **Nhầm `STREX` trả về `1` là thành công:** trong ARM, `__STREXW` trả về **`0` khi thành công** và `1` khi thất bại.
- **Đặt buffer DMA trong vùng CCM 64 KB của STM32F407:** DMA không có đường truy cập tới CCM RAM; phải đặt buffer trong SRAM thường.
- **Cho rằng thêm lõi / giảm thời gian thực thi luôn giảm makespan:** sai do bất thường Richard (Graham) và bất thường do mutex.
- **Nhầm đồng thời (*concurrent*) với song song (*parallel*):** 2 task FreeRTOS trên 1 lõi STM32F407 là *concurrent*, không phải *parallel*.

---

## 6. Tóm tắt công thức

| Công thức | Ý nghĩa |
|---|---|
| $S(N) = \dfrac{1}{(1-P) + P/N}$ | Tăng tốc tối đa theo định luật Amdahl (s5) |
| $S_{\max} = \dfrac{1}{1-P}$ | Trần tăng tốc khi $N \to \infty$ (s5) |
| $P_{\text{dyn}} \propto V^2 \cdot f$ | Công suất động của mạch CMOS (s4) |
| Crossbar: $n \times m$ (hay $n^2$) | Số điểm giao của mạng crossbar (s12–13) |
| Omega: $\dfrac{n}{2}\log_2 n$ | Số chuyển mạch $2\times 2$ trong mạng đa tầng (s13) |
| Độ trễ Omega: $\log_2 n$ | Số tầng phải đi qua (s13) |
| Đường kính Mesh 2D: $2(\sqrt{n}-1)$ | Khoảng cách xa nhất giữa 2 nút trên lưới 2D (s15) |

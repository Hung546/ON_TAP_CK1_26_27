# CE224 — Chương 6 (Tuần 6): Hệ điều hành thời gian thực (RTOS), FreeRTOS & Định thời RM/EDF

> **Nguồn chính:** `CE224 - Tuan 6.pptx` (40 slide, Khoa Kỹ thuật Máy tính – UIT, ĐHQG-HCM).
> **Board thực hành:** STM32F407VET6 "Black board" (ARM Cortex-M4F, 168 MHz, 192 KB SRAM, không có MMU, chỉ có MPU).

---

## 1. Mục tiêu chương *(Tuần 6, s2)*

- Phân biệt **hệ điều hành thời gian thực (RTOS — Real-Time Operating System)** với hệ điều hành đa dụng (general-purpose OS) và nêu 5 yêu cầu cơ bản của RTOS.
- Giải thích **tranh chấp (race condition)**, **mutex**, **tắc nghẽn (deadlock)** và **4 điều kiện Coffman**.
- Mô tả mô hình trạng thái tác vụ (task state machine), **khối điều khiển tác vụ (TCB)** và cơ chế chuyển ngữ cảnh trên ARM Cortex-M (`MSP`/`PSP`, `PendSV`, `R4–R11`).
- Sử dụng được các đối tượng cốt lõi của **FreeRTOS** trên STM32F407: task, queue, semaphore, mutex.
- Kiểm tra khả định thời (schedulability) của tập tác vụ định kỳ bằng **Rate Monotonic (RM)** và **Earliest Deadline First (EDF)**.
- Nhận diện **đảo ngược ưu tiên (priority inversion)** và các giao thức khắc phục (**kế thừa ưu tiên** & **trần ưu tiên**).

---

## 2. Kiến thức trọng tâm *(đánh dấu `★` phần dễ thi)*

| Mức độ | Chủ đề trọng tâm | Slide nguồn | Căn cứ dễ ra thi |
| :--- | :--- | :--- | :--- |
| `★` | 5 yêu cầu RTOS & so sánh RTOS vs HĐH chuẩn | s6–s7 | Câu hỏi lý thuyết phân biệt thông lượng vs tính đúng hạn (WCET) |
| `★` | Race condition, deadlock & 4 điều kiện Coffman | s14–s15 | Hay hỏi điều kiện cần xảy ra deadlock & cách phá bỏ |
| `★` | Mô hình trạng thái task & chuyển ngữ cảnh Cortex-M (`MSP`/`PSP`, `PendSV`) | s20–s22 | Trọng tâm kiến trúc ARM Cortex-M kết hợp FreeRTOS |
| `★` | Phân biệt FreeRTOS Queue / Binary Semaphore / Counting Semaphore / Mutex | s24–s27 | Bẫy thi: semaphore nhị phân **không** có priority inheritance, mutex **không** dùng trong ISR |
| `★` | Định thời **RM** (ngưỡng Liu & Layland) & **EDF** ($\mu \le 1$) | s31–s34 | Dạng bài tính toán & vẽ giản đồ Gantt chắc chắn xuất hiện |
| `★` | Đảo ngược ưu tiên (Mars Pathfinder), kế thừa ưu tiên & trần ưu tiên | s35–s36 | Câu hỏi tình huống & so sánh 2 giao thức |

---

## 3. Nội dung chi tiết & cơ chế

### 3.1. Bốn nhóm hệ điều hành trong hệ thống nhúng *(s4–s5)*

| Nhóm HĐH | Đặc điểm chính | Tài nguyên yêu cầu | Ví dụ / Ứng dụng |
| :--- | :--- | :--- | :--- |
| **Hệ điều hành nhúng (Embedded OS)** | Rút gọn từ HĐH đa dụng; có tiến trình, file, mạng, driver | Cần **MMU**, RAM hàng chục MB | Linux nhúng, Windows IoT (router, gateway, camera IP) |
| **HĐH cho nút cảm biến** | Hướng sự kiện, ngôn ngữ `nesC`, tối ưu ngủ mặc định | RAM vài KB | **TinyOS** (mạng cảm biến không dây) |
| **HĐH cho thẻ thông minh** | Máy ảo Java thu gọn, cách ly applet, bảo mật/mật mã | Rất nhỏ, chuyên biệt | **JavaCard** (thẻ ngân hàng, SIM, CCCD) |
| **RTOS** | Đáp ứng đúng hạn, hành vi dự đoán được, chạy trên MCU không MMU | Nhân vài KB Flash/RAM | **FreeRTOS**, Zephyr, VxWorks, QNX, Keil RTX |

- **4 nhân tố lựa chọn HĐH nhúng** *(s5)*: Chức năng, Năng lượng (tickless idle), Giá thành, Tương thích.
- Trên STM32F407 (192 KB SRAM, không MMU): chỉ phù hợp **RTOS**; nhân FreeRTOS chỉ tốn **6–12 KB Flash, ~1 KB RAM** và liên kết chung với ứng dụng thành một ảnh nhị phân duy nhất.

### 3.2. RTOS là gì? 5 yêu cầu & 4 hướng tiếp cận *(s6–s9)*

> **Đúng đắn của hệ thời gian thực** = đúng kết quả logic **VÀ** đúng thời điểm tạo ra kết quả.

**5 yêu cầu cơ bản của RTOS** *(s6)*:
1. Đáp ứng đúng hạn (**deadline**) cho mọi tác vụ thời gian thực cứng.
2. **Dự đoán được (predictable)**: thời gian mỗi dịch vụ nhân bị chặn trên (bounded).
3. Kích thước nhỏ, nằm gọn trong Flash/SRAM của MCU.
4. Sử dụng ngắt hiệu quả, độ trễ ngắt (interrupt latency) nhỏ và có giới hạn.
5. Chuyển ngữ cảnh nhanh, chi phí (overhead) thấp và ổn định.

**Số liệu tiêu biểu FreeRTOS trên Cortex-M4 168 MHz** *(s6)*: độ trễ ngắt `< 1 µs`, chuyển ngữ cảnh `~ 1 µs` (lưu/nạp `R4–R11` qua `PendSV`), chu kỳ tick mặc định `1 ms` (`configTICK_RATE_HZ = 1000`).

**So sánh RTOS vs HĐH đa dụng (Windows/Linux)** *(s7)*:
- **Mục tiêu tối ưu:** WCET & tính đúng hạn vs thông lượng & đáp ứng trung bình.
- **Định thời:** Ưu tiên cố định, trưng dụng ngay lập tức vs công bằng/chia sẻ thời gian.
- **Bộ nhớ:** Vật lý tĩnh, không phân trang vs bộ nhớ ảo, phân trang, swap.
- **Xử lý quá tải:** Kiểm soát nhận (*admission control*) vs chậm dần đều/treo.

**4 hướng tiếp cận bảo đảm tính thời gian thực** *(s9)*: Kiểm soát nhận (*admission control*), phân biệt cứng/mềm, đặt trước tài nguyên (*resource reservation*), và phản chiếu (*reflection*).

### 3.3. Đa nhiệm: luồng, tiến trình, race condition & deadlock *(s11–s18)*

- **Ba tầng đồng thời** *(s11)*: Tầng cao (mô hình tính toán), **Tầng giữa** (tiến trình, tác vụ, đồng bộ hóa — trọng tâm Chương 6), Tầng thấp (pipeline, đa lõi — Chương 2 & Tuần 7).
- **Đa nhiệm hợp tác (cooperative)** vs **trưng dụng (preemptive)** *(s13)*:
  - *Hợp tác:* chỉ chuyển luồng khi luồng tự gọi dịch vụ HĐH → dễ gây đói tài nguyên (*starvation*).
  - *Trưng dụng:* ISR định kỳ của timer (`SysTick` tạo **jiffy**) gọi scheduler. Jiffy ngắn → chính xác hơn nhưng tốn chi phí chuyển ngữ cảnh.
- **Tranh chấp (race condition) & Mutex** *(s14)*: Xảy ra khi nhiều luồng truy cập đồng thời tài nguyên chung mà thứ tự truy cập làm đổi kết quả. Cần bọc **vùng tới hạn (critical section)** bằng `mutex`, kể cả thao tác **chỉ đọc**.
- **Tắc nghẽn (deadlock) & 4 điều kiện Coffman** *(s15)* — phải thỏa **ĐỒNG THỜI**:
  1. **Loại trừ tương hỗ (mutual exclusion)**
  2. **Giữ và chờ (hold and wait)**
  3. **Không trưng dụng (no preemption)**
  4. **Chờ vòng tròn (circular wait)**
  - Phá bỏ bất kỳ 1 điều kiện nào cũng tránh được deadlock.
- **Đồng nhất bộ nhớ (memory consistency)** *(s16)*: Trình biên dịch và phần cứng có thể sắp xếp lại lệnh (out-of-order, ghi đệm), nên tính nhất quán tuần tự không tự động được bảo đảm. Phải dùng `mutex` hoặc biến nguyên tử (*atomic*).
- **Tiến trình vs Luồng vs Truyền thông điệp** *(s17)*: Tiến trình cần **MMU** để cách ly bộ nhớ. Cortex-M4 không có MMU (chỉ có MPU), nên FreeRTOS dùng mô hình **luồng chia sẻ không gian bộ nhớ**.
- **Producer / Consumer với biến điều kiện** *(s18)*: Phải dùng vòng lặp **`while (size == 0)`** quanh `pthread_cond_wait(&sent, &mutex)` thay vì `if`, vì khi luồng được đánh thức, điều kiện có thể đã bị luồng khác làm sai.

### 3.4. Trạng thái tác vụ, TCB & chuyển ngữ cảnh trên Cortex-M *(s20–s22)*

![Mô hình chuyển trạng thái tác vụ (Task State FSM)](../hinh/c06_task_fsm.png)

- **Các trạng thái tác vụ** *(s20)*: `NEW` → `READY` ⇄ `RUNNING` → `WAITING/BLOCKED` hoặc `TERMINATE`. FreeRTOS có thêm trạng thái **`SUSPENDED`** (gọi `vTaskSuspend()` / `vTaskResume()`).
  - Chuyển đổi **tự nguyện**: `RUNNING → WAITING` (gọi `vTaskDelay`, `xQueueReceive`...).
  - Chuyển đổi **ép buộc**: `RUNNING → READY` (bị tác vụ ưu tiên cao hơn trưng dụng hoặc hết tick).
- **Khối điều khiển tác vụ (TCB — Task Control Block)** *(s21)* lưu: Task ID/tên, trạng thái, độ ưu tiên (`0` là thấp nhất trong FreeRTOS), con trỏ stack (`pxTopOfStack`), ngữ cảnh CPU (`R0–R12, SP, LR, PC, xPSR`, và `S0–S31` nếu dùng FPU), nút danh sách liên kết, thời điểm đánh thức (tick).
- **Chuyển ngữ cảnh trên ARM Cortex-M** *(s22)*:
  - Dùng **2 con trỏ stack**: **`MSP`** (Main Stack Pointer) cho nhân và ISR; **`PSP`** (Process Stack Pointer) cho tác vụ người dùng.
  - **`PendSV`** đặt ở mức ưu tiên **thấp nhất** để chỉ chuyển ngữ cảnh sau khi mọi ISR đã xử lý xong.
  - Phần cứng tự động lưu/khôi phục 8 thanh ghi (`R0–R3, R12, LR, PC, xPSR`); phần mềm chỉ cần lưu/khôi phục **`R4–R11`** (và `S16–S31` với *lazy stacking* nếu dùng FPU). Tổng chi phí `~1 µs` ở 168 MHz.

### 3.5. FreeRTOS trên STM32F407 *(s24–s27)*

| Đối tượng | Hàm khởi tạo / sử dụng chính | Đặc điểm quan trọng |
| :--- | :--- | :--- |
| **Task** | `xTaskCreate(fn, name, stack_words, arg, prio, &h)` | Vòng lặp vô hạn `for(;;)`, **không được return**. Stack tính theo **word (4 byte)** trên Cortex-M (`128` words = `512` byte). Ưu tiên `0` thấp nhất (idle task). |
| **Queue** | `xQueueCreate(len, item_size)`, `xQueueSend`, `xQueueReceive` | **Sao chép** dữ liệu vào hàng đợi, an toàn luồng. Không truyền con trỏ tới biến cục bộ. |
| **Semaphore** | `xSemaphoreCreateBinary()`, `xSemaphoreGiveFromISR()` | Báo hiệu sự kiện từ ISR sang tác vụ hoặc đếm tài nguyên giống nhau. **Không dùng cho loại trừ tương hỗ.** |
| **Mutex** | `xSemaphoreCreateMutex()`, `xSemaphoreTake`, `xSemaphoreGive` | Bảo vệ tài nguyên dùng chung (UART, SPI, LCD). **Có kế thừa ưu tiên**. Phải nhả bởi chính tác vụ đã lấy. **Không dùng trong ISR.** |

- **Lưu ý ISR trong FreeRTOS** *(s27)*: Chỉ gọi hàm có hậu tố `FromISR`, ưu tiên ngắt phải có số logic `>= configMAX_SYSCALL_INTERRUPT_PRIORITY`, và gọi `portYIELD_FROM_ISR(woken)` để chuyển ngữ cảnh ngay nếu cần.
- **`vTaskDelay` vs `HAL_Delay`** *(s25)*: `vTaskDelay` đưa task về `BLOCKED` nhường CPU cho task khác/idle; `HAL_Delay` chiếm CPU quay vòng (*busy-wait*).

### 3.6. Định thời tác vụ: Ký hiệu, RM & EDF *(s29–s34)*

- **Ký hiệu cơ bản** *(s29)*: `r_i` (release time), `s_i` (start time), `f_i` (finish time), `e_i` (execution time / WCET), `d_i` (deadline), `p_i` (period), `o_i = f_i - r_i` (response time), `L_max = max(f_i - d_i)` (độ trễ tối đa), **hiệu suất sử dụng CPU**:
  $$\mu = \sum_{i=1}^{n} \frac{e_i}{p_i}$$
- **Định thời khả thi (feasible)**: $f_i \le d_i$ với mọi lần thực thi.
- **Rate Monotonic — RM (Liu & Layland, 1973)** *(s31)*:
  - Ưu tiên **cố định**: chu kỳ $p_i$ càng nhỏ → ưu tiên càng cao. Tối ưu trong lớp ưu tiên cố định.
  - **Điều kiện ĐỦ** (không phải cần):
    $$\mu = \sum_{i=1}^{n} \frac{e_i}{p_i} \le n\left(2^{1/n} - 1\right)$$
    Với $n=2$: ngưỡng $= 0.8284$. Khi $n \to \infty$: ngưỡng $\to \ln 2 \approx 0.693$.
  - Nếu $n(2^{1/n}-1) < \mu \le 1$: **chưa kết luận được**, phải vẽ giản đồ Gantt trong một siêu chu kỳ ($\text{LCM}$) hoặc phân tích thời điểm tới hạn (*critical instant*).
- **Earliest Deadline First — EDF (Horn, 1974)** *(s33)*:
  - Ưu tiên **động**: luôn chạy tác vụ đã đến có deadline $d_i$ sớm nhất.
  - Với tác vụ định kỳ $d_i = p_i$, **điều kiện CẦN VÀ ĐỦ**:
    $$\mu = \sum_{i=1}^{n} \frac{e_i}{p_i} \le 1$$

| Tiêu chí | Rate Monotonic (RM) | Earliest Deadline First (EDF) |
| :--- | :--- | :--- |
| Loại ưu tiên | Cố định theo chu kỳ $p_i$ | Động theo deadline $d_i$ |
| Điều kiện khả thi | Đủ: $\mu \le n(2^{1/n}-1)$ | Cần & đủ: $\mu \le 1$ (khi $d_i = p_i$) |
| Hiệu suất CPU tối đa xấu nhất | $69.3\%$ | $100\%$ |
| Số lần trưng dụng | Nhiều hơn | Ít hơn |
| Hành vi khi quá tải | Tác vụ chu kỳ dài trễ trước (dự đoán được) | Hiệu ứng domino, khó dự đoán |
| Hỗ trợ RTOS | FreeRTOS, RTX, VxWorks, ITRON | Litmus-RT, Linux PREEMPT_RT |

### 3.7. Đảo ngược ưu tiên & giao thức khắc phục *(s35–s36)*

- **Đảo ngược ưu tiên (priority inversion)** *(s35)*: Tác vụ ưu tiên **cao** bị chặn trong khi tác vụ ưu tiên **trung bình** (không dùng chung khóa) đang chạy do chiếm CPU của tác vụ ưu tiên **thấp** đang giữ khóa.
- **Sự cố Mars Pathfinder (4/7/1997)**: Watchdog reset liên tục do tác vụ khí tượng (ưu tiên thấp) giữ khóa bus dữ liệu bị tác vụ trung bình trưng dụng. NASA khắc phục từ xa bằng cách bật **kế thừa ưu tiên** trong VxWorks.

| Tiêu chí | Kế thừa ưu tiên (Priority Inheritance) | Trần ưu tiên (Priority Ceiling) |
| :--- | :--- | :--- |
| Nguyên tắc | Task giữ khóa tạm nhận ưu tiên của task đang chờ khóa | Mỗi khóa có mức trần = ưu tiên cao nhất của các task có thể lấy nó |
| Ngăn đảo ngược ưu tiên | Có | Có |
| Ngăn tắc nghẽn (deadlock) | **Không** | **Có** (ngăn chu trình chờ vòng tròn) |
| Chi phí / yêu cầu | Thấp, dễ cài đặt | Phải biết trước mọi task nào dùng khóa nào |
| Thực tế | FreeRTOS `xSemaphoreCreateMutex`, VxWorks | VxWorks, RTEMS, tùy chọn POSIX |

---

## 4. Ví dụ giải từng bước *(đã kiểm chứng bằng Python)*

Script kiểm chứng và vẽ hình: [`c06_gantt_rm_edf.py`](../hinh/script/c06_gantt_rm_edf.py)

![Giản đồ Gantt RM và EDF](../hinh/c06_gantt_rm_edf.png)

### Ví dụ 1 — RM *(Slide 32)*: $\tau_1(e_1=1, p_1=2)$, $\tau_2(e_2=1, p_2=3)$
1. Tính $\mu = \frac{1}{2} + \frac{1}{3} = 0.8333$.
2. So sánh ngưỡng Liu & Layland ($n=2$): $2(2^{1/2}-1) \approx 0.8284$. Vì $0.8284 < 0.8333 \le 1$, **chưa kết luận được**, phải vẽ giản đồ Gantt trên siêu chu kỳ $\text{LCM}(2, 3) = 6$.
3. Mô phỏng theo từng đơn vị thời gian (`τ1` ưu tiên cao hơn vì $p_1 < p_2$):
   - `[0,1)`: `τ1` (xong job 1, deadline 2)
   - `[1,2)`: `τ2` (xong job 1, deadline 3)
   - `[2,3)`: `τ1` (xong job 2, deadline 4)
   - `[3,4)`: `τ2` (xong job 2, deadline 6)
   - `[4,5)`: `τ1` (xong job 3, deadline 6)
   - `[5,6)`: `IDLE`
4. **Kết luận:** 0 lần trễ deadline → **RM khả thi** (trường hợp biên).

### Ví dụ 2 — EDF *(Slide 33)*: $\tau_1(e_1=1, p_1=4)$, $\tau_2(e_2=7, p_2=10)$
1. Tính $\mu = \frac{1}{4} + \frac{7}{10} = 0.95 \le 1$ → **EDF chắc chắn khả thi**.
2. Điểm mấu chốt tại $t = 8$: `τ1` mới xuất hiện có $d_1 = 12$, còn `τ2` chưa chạy xong có $d_2 = 10$. Vì $10 < 12$, **EDF ưu tiên chạy `τ2`** trước `τ1` ở `[8,9)`, sau đó `τ1` chạy `[9,10)`.
3. Kết quả kiểm chứng Python trên $\text{LCM}(4, 10) = 20$:
   `['τ1', 'τ2', 'τ2', 'τ2', 'τ1', 'τ2', 'τ2', 'τ2', 'τ2', 'τ1', 'τ2', 'τ2', 'τ1', 'τ2', 'τ2', 'τ2', 'τ1', 'τ2', 'τ2', 'IDLE']` → **0 lần trễ hạn**, `3` lần trưng dụng.

---

## 5. Lỗi hay nhầm

1. **Nhầm ngưỡng Liu & Layland là điều kiện cần:** $\mu > n(2^{1/n}-1)$ **chưa chắc** không khả thi (như Ví dụ 1: $0.833 > 0.828$ vẫn khả thi). Chỉ khi $\mu > 1$ mới chắc chắn không khả thi.
2. **Dùng binary semaphore thay cho mutex:** Binary semaphore không có cơ chế kế thừa ưu tiên, dễ bị đảo ngược ưu tiên.
3. **Gọi `xSemaphoreTake` (mutex) trong ISR:** Cấm dùng mutex trong ISR; chỉ dùng `FromISR` với semaphore/queue.
4. **Quên đơn vị stack trong `xTaskCreate`:** Trên Cortex-M, tham số kích thước stack tính theo **word (4 byte)**, không phải byte.
5. **Dùng `if` thay vì `while` quanh `pthread_cond_wait`:** Dễ gặp lỗi *spurious wakeup* hoặc bị luồng khác thay đổi trạng thái trước khi chạy lại.

---

## 6. Tóm tắt công thức & từ khóa

- **Hiệu suất sử dụng CPU:** $\mu = \sum_{i=1}^{n} \dfrac{e_i}{p_i}$
- **Điều kiện đủ RM:** $\mu \le n\left(2^{1/n} - 1\right)$ ($n=2 \Rightarrow 0.8284$; $n \to \infty \Rightarrow \ln 2 \approx 0.693$)
- **Điều kiện cần và đủ EDF ($d_i = p_i$):** $\mu \le 1$
- **Thời gian phản hồi:** $o_i = f_i - r_i$; **Độ trễ tối đa:** $L_{\max} = \max(f_i - d_i)$
- **Từ khóa:** `TCB`, `MSP/PSP`, `PendSV`, `SysTick`, `jiffy`, `race condition`, `Coffman`, `mutex`, `priority inheritance`, `priority ceiling`, `RM`, `EDF`, `LCM`.

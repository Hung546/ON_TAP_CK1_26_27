# CE224 — Chương 1: Tổng quan hệ thống nhúng, ADC/DAC/PWM & STM32F407

> **Nguồn chính:** `CE224 - Tuan 0.pptx` (22 slide — *đã đọc ở phiên khảo sát trước, hiện không còn trong thư mục gốc*), `CE224 - Tuan 1.pptx` (37 slide).  
> **Ký hiệu:** `★` đánh dấu nội dung trọng tâm, dễ xuất hiện trong đề thi cuối kỳ.

---

## 1. Mục tiêu chương
- Phát biểu được định nghĩa, đặc trưng của hệ thống nhúng (Embedded System) và phân biệt với máy tính đa dụng (*Tuần 1, s2, s4, s6*).
- Phân loại ràng buộc thời gian thực (hard/soft real-time) và vai trò tầng thiết bị đầu cuối trong IoT (*Tuần 1, s7, s9*).
- Nhận diện 4 thành phần cơ bản: cảm biến, thiết bị xử lý, cơ cấu chấp hành, phản hồi; hiểu mô hình Von Neumann và 3 loại bus (*Tuần 1, s11–14*).
- Giải thích và tính toán được ADC, DAC, PWM, cũng như vai trò của mạch công suất & cách ly (*Tuần 1, s17–20*).
- Nắm được thông số chính, sơ đồ chân cơ bản, bản đồ bộ nhớ, trình tự reset, polling vs interrupt và HAL vs CMSIS trên **STM32F407VET6 "Black board"** (*Tuần 1, s22–30*).
- Mô tả 3 giai đoạn lặp lại của quy trình thiết kế hệ thống nhúng (*Tuần 1, s32*).

---

## 2. Thông tin môn học & Cấu trúc thi cuối kỳ *(Tuần 0, s5, s8–10, s19)*

### 2.1. Thang điểm đánh giá *(Tuần 0, s5)*
| Thành phần | Trọng số | Hình thức đánh giá |
| --- | :---: | --- |
| Đồ án (thay giữa kỳ) | 15% | Sản phẩm nhúng trên board STM32F407 + báo cáo nhóm (báo cáo tuần 10) |
| Quá trình | 15% | Phát biểu, bài tập, chuyên cần, tiến độ đồ án |
| Thực hành | 20% | Bài thực hành hàng buổi + kiểm tra thực hành |
| **Thi cuối kỳ** | **50%** | **12 câu trắc nghiệm (6 đ) + 2 câu tự luận (4 đ)** |

- Thời lượng: 45 tiết lý thuyết (15 tuần, 10 tuần nội dung) + 30 tiết thực hành (*Tuần 0, s5*).

### 2.2. Lộ trình 10 tuần lý thuyết *(Tuần 0, s8–9)*
- **Tuần 1:** Giới thiệu hệ thống nhúng, thành phần, ADC/DAC, quy trình thiết kế (Ch.1).
- **Tuần 2:** Tổ chức hệ thống nhúng, kiến trúc Von Neumann/Harvard, các loại VXL (Ch.1–2). *(Lưu ý: thư mục hiện thiếu slide Tuần 2).*
- **Tuần 3:** CPU, pipeline, ILP, I/O, ánh xạ cache (Ch.2–3).
- **Tuần 4:** Bus, bộ nhớ, GPIO, ngắt, giao tiếp nối tiếp (Ch.3–4).
- **Tuần 5:** Thiết kế chương trình nhúng, mô hình bộ nhớ C, WCET, tối ưu (Ch.3–4).
- **Tuần 6:** Hệ điều hành nhúng (RTOS), tác vụ, đồng bộ hóa, định thời (Ch.6–7).
- **Tuần 7:** Đa vi xử lý, xử lý song song, chia sẻ tài nguyên, định thời đa lõi (Ch.2, 7).
- **Tuần 8:** Mạng và giao tiếp (UART, SPI, I²C, CAN, Ethernet, không dây) (Ch.4).
- **Tuần 9:** Phương pháp thiết kế và mô hình hóa hệ thống nhúng (Ch.1, 8).
- **Tuần 10:** Hệ thống nhúng trong IoT; báo cáo đồ án (Ch.5). *(Lưu ý: thư mục hiện thiếu slide Tuần 10).*

### 2.3. Tài liệu học tập chính *(Tuần 0, s10)*
- Đoàn Duy, Lê Hoài Nghĩa — *Giáo trình Thiết kế hệ thống nhúng*, NXB ĐHQG-HCM / UIT, 2020.
- E. A. Lee, S. A. Seshia — *Introduction to Embedded Systems – A Cyber-Physical Systems Approach*, 2nd ed., MIT Press, 2017.
- Joseph Yiu — *The Definitive Guide to ARM Cortex-M3 and Cortex-M4 Processors*.
- Tài liệu ST: **RM0090** (Reference Manual STM32F405/407), Datasheet STM32F407VET6, Schematic board Black F407VET6, STM32Cube HAL.

### 2.4. ★ Cấu trúc đề thi cuối kỳ *(Tuần 0, s19)*
- **Được sử dụng tài liệu giấy**, **KHÔNG** dùng thiết bị điện tử.
- **Phần 1 — Trắc nghiệm (6 điểm):** 12 câu × 0,5 điểm. Tập trung: khái niệm, phân loại, thông số kỹ thuật, kiến trúc máy tính & tổ chức hệ thống nhúng, SoC/IC/cảm biến, các loại bộ nhớ & cache.
- **Phần 2 — Tự luận (4 điểm):** 2 câu × 2 điểm. Thường là bài tính toán hoặc thiết kế: tính AMAT, tính tần số clock APB, vẽ & phân tích sơ đồ khối hệ thống, phân tích định thời tác vụ, quy trình thiết kế, quá trình biên dịch mã nguồn thành file chạy.

---

## 3. Kiến thức trọng tâm & Cơ chế / Phương pháp

### 3.1. ★ Khái niệm hệ thống nhúng & so sánh với máy tính đa dụng *(Tuần 1, s4–6)*
- **Định nghĩa:** Hệ thống nhúng (Embedded System) là sự kết hợp giữa phần cứng, phần mềm và các thành phần khác (cơ khí, truyền động…) nhằm thực hiện một **chức năng chuyên biệt** nằm bên trong một hệ thống lớn hơn (*Tuần 1, s4*).
- Ba xu thế thúc đẩy: tự động hóa (automotive), hệ thống thông minh, vạn vật kết nối (IoT) (*Tuần 1, s4*).
- Ứng dụng tiêu biểu: công nghiệp (PLC, robot), ô tô (70–100 ECU trên xe hiện đại), tiêu dùng, y tế, viễn thông, hàng không – quốc phòng (*Tuần 1, s5*).

| Tiêu chí | Hệ thống nhúng | Máy tính đa dụng (PC, server) |
| --- | --- | --- |
| Chức năng | Chuyên biệt, cố định khi xuất xưởng | Đa dạng, cài đặt ứng dụng tùy ý |
| Tài nguyên | Hữu hạn (vài chục–vài trăm MHz, KB–MB RAM) | Dồi dào (GHz, GB RAM, bộ nhớ ảo, cache nhiều cấp) |
| Ràng buộc | Giá thành, kích thước, công suất tiêu thụ | Ưu tiên hiệu năng trung bình (throughput) |
| Tương tác | Trực tiếp với thế giới vật lý (cảm biến, actuator) | Chủ yếu qua bàn phím, màn hình, mạng |
| Thời gian | Thời gian thực, phản hồi đúng hạn | Trễ vài trăm ms thường chấp nhận được |
| Vòng đời | Dài (5–20 năm), chạy 24/7, khó cập nhật | Nâng cấp HW/SW thường xuyên |

### 3.2. ★ Ràng buộc thời gian thực (Real-time) & Mô hình IoT *(Tuần 1, s7–9)*
- **Hard real-time:** Phản hồi **bắt buộc** xảy ra trước *deadline*; trễ deadline = hệ thống sai/hỏng (vd: túi khí, ABS, điều khiển bay, máy tạo nhịp tim). Chìa khóa là **tính dự đoán được (predictability)**.
- **Soft real-time:** Phản hồi trước deadline trong hầu hết trường hợp; trễ chỉ làm giảm chất lượng (đo bằng QoS, tỷ lệ trễ deadline) (vd: phát video, âm thanh, giao diện người dùng).
- **Hệ quả thiết kế:** Ưu tiên tính đúng đắn hơn tốc độ trung bình; **WCET (Worst-Case Execution Time)** quan trọng hơn thời gian trung bình.
- **Lựa chọn thiết kế theo sản lượng *(Tuần 1, s8)*:**
  - Sản lượng lớn (> 10.000) → tối ưu **chi phí sản xuất trên 1 đơn vị** (chọn MCU rẻ, tối ưu code).
  - Sản lượng nhỏ (< 100) → tối ưu **chi phí phát triển** (dùng module, board có sẵn).
- **Mô hình 3 tầng IoT *(Tuần 1, s9)*:**
  1. **Tầng 1 — Thiết bị đầu cuối:** cảm biến, thiết bị thông minh, xe, nhà thông minh *(trọng tâm CE224)*.
  2. **Tầng 2 — Hạ tầng kết nối:** router, gateway, AP (Wi-Fi, BLE, Zigbee, LoRa, 4G/5G, MQTT).
  3. **Tầng 3 — Cloud:** lưu trữ, xử lý dữ liệu lớn, AI/ML, dashboard.

### 3.3. ★ Sơ đồ khối hệ thống nhúng, Von Neumann & 3 loại Bus *(Tuần 1, s11–14)*
![Sơ đồ khối hệ thống nhúng cơ bản](../hinh/c01_so_do_khoi_htn.png)

- **4 thành phần cơ bản *(Tuần 1, s11–12)*:**
  1. **Cảm biến (Sensor):** thu nhận thông tin môi trường đầu vào.
  2. **Thiết bị xử lý (Processing Unit):** tính toán → phát tín hiệu điều khiển.
  3. **Cơ cấu chấp hành (Actuator):** tạo tác động vật lý lên môi trường.
  4. **Vòng phản hồi (Feedback):** đo lại kết quả để điều chỉnh liên tục (ví dụ máy lạnh dùng điều khiển On/Off có trễ — *hysteresis* ±0,5 °C để tránh bật/tắt liên tục).
- **Bên trong thiết bị xử lý — mô hình Von Neumann *(Tuần 1, s13)*:** CPU, Bộ nhớ (chương trình + dữ liệu), Thiết bị vào/ra (I/O), và Bus liên thông. Trên STM32F407, tất cả tích hợp trong một chip (SoC/MCU).
- **3 loại bus *(Tuần 1, s14)*:**
  - **Bus địa chỉ (Address Bus):** một chiều (CPU → bộ nhớ/ngoại vi). N bit địa chỉ → định địa chỉ tối đa $2^N$ vị trí.
  - **Bus dữ liệu (Data Bus):** hai chiều. Độ rộng bus dữ liệu quyết định loại VXL: 8-bit (8051, AVR, PIC16), 16-bit (MSP430, PIC24), 32-bit (ARM Cortex-M, RISC-V, ESP32).
  - **Bus điều khiển (Control Bus):** đọc/ghi, clock, ngắt, ready, reset…
- **Ghi chú Cortex-M4:** bus địa chỉ 32-bit → không gian địa chỉ **4 GB** (`0x0000 0000` – `0xFFFF FFFF`); bus dữ liệu 32-bit; kiến trúc **Harvard** (tách riêng I-bus và D-bus) *(Tuần 1, s14)*.

### 3.4. ★ Ba mức phần mềm nhúng *(Tuần 1, s15)*
1. **Bare-metal (không HĐH):** vòng lặp vô hạn + ngắt, toàn bộ nằm trong Flash, đơn giản, dự đoán được, tốn ít tài nguyên.
2. **Ứng dụng + driver:** lớp driver (HAL) che giấu thanh ghi, dễ chuyển mã (vd: STM32Cube HAL, Arduino core).
3. **Hệ điều hành (RTOS / Linux nhúng):** quản lý nhiều tác vụ, bộ nhớ, thiết bị. RTOS (FreeRTOS, Zephyr, RTX) đáp ứng thời gian thực; Linux nhúng dùng cho mạng, file, GUI.

### 3.5. ★ Chuyển đổi tín hiệu tương tự ↔ số (ADC / DAC / PWM) *(Tuần 1, s17–19)*
![Minh họa lấy mẫu và lượng tử hóa ADC](../hinh/c01_adc_quantization.png)

- **ADC (Analog-to-Digital Converter) *(Tuần 1, s17–18)*:**
  - 4 thông số quan trọng: (1) tốc độ lấy mẫu $f_s \ge 2 f_{max}$ (định lý **Nyquist**), (2) độ phân giải (số bit $n$), (3) thời gian chuyển đổi, (4) sai số (offset, gain, INL/DNL).
  - 3 cách có ADC: tích hợp trong module cảm biến (DS18B20, MPU6050), chip ADC rời (MCP3208 12-bit, ADS1216 24-bit), hoặc tích hợp trong MCU.
  - Trên **STM32F407**: `3 × ADC 12-bit`, tốc độ tối đa `2,4 MSPS` mỗi bộ (`7,2 MSPS` chế độ triple interleaved), 16 kênh ngoài + cảm biến nhiệt nội, `VREFINT`, `VBAT`.
  - Công thức:
    $$\text{LSB} = \frac{V_{ref}}{2^n}, \qquad \text{raw} = \frac{V_{in}}{\text{LSB}}, \qquad V_{in} = \frac{\text{raw} \cdot V_{ref}}{2^n}$$
  - Sai số lượng tử tối đa: $\pm \frac{1}{2}\text{LSB}$.
  - Thời gian chuyển đổi STM32F407: $T_{conv} = \dfrac{T_{sample} + 12\text{ chu kỳ}}{f_{ADCCLK}}$ với $f_{ADCCLK} \le 36\text{ MHz}$.
  - Cảm biến nhiệt nội STM32F407: $T(°C) = \dfrac{V_{sense} - 0,76}{0,0025} + 25$.
- **DAC (Digital-to-Analog Converter) *(Tuần 1, s19)*:**
  - Công thức: $V_{out} = \dfrac{D \cdot V_{ref}}{2^n}$.
  - STM32F407 có `2 kênh DAC 12-bit` (chân `PA4`, `PA5`), hỗ trợ DMA.
- **PWM (Pulse Width Modulation) *(Tuần 1, s19)*:**
  - Điều chế độ rộng xung: tín hiệu số 2 mức, thay đổi tỷ lệ thời gian mức cao (*duty cycle*) → điện áp trung bình tỷ lệ thuận với duty cycle.
  - Rẻ, hiệu suất cao, chạy bằng timer phần cứng (không tốn CPU). Trên STM32F407, TIM1/TIM8 có PWM bù cho cầu H.

### 3.6. Mạch công suất & mạch cách ly *(Tuần 1, s20)*
- Chân GPIO STM32F407 chỉ cấp mức **3,3 V**, tối đa ~`25 mA/chân` (tổng ~`120 mA`). Một số chân chịu 5 V (`FT`) ở chế độ input; **không** cấp áp vào chân ADC > `VDDA`.
- Nối trực tiếp tải lớn (động cơ, relay, đèn) gây cháy chân MCU hoặc sinh dòng ngược (**back-EMF**) phá hỏng vi điều khiển.
- Giải pháp: dùng **mạch công suất** (transistor, MOSFET, cầu H L298/DRV8833, relay, triac) + **cách ly** (opto-coupler PC817, relay, biến áp) + **diode dập (flyback)** song song cuộn dây.

### 3.7. ★ Board STM32F407VET6 "Black" & Bản đồ bộ nhớ *(Tuần 1, s22–27)*
- **Thông số chính *(Tuần 1, s22)*:**
  - CPU: **ARM Cortex-M4F**, `168 MHz` (từ thạch anh HSE `8 MHz` qua PLL), có FPU + lệnh DSP, `210 DMIPS`.
  - Bộ nhớ: `512 KB Flash` (`0x0800 0000`), `192 KB SRAM` (`128 KB` chính tại `0x2000 0000` + `64 KB CCM` tại `0x1000 0000`).
  - Ngoại vi: `82 chân GPIO` (LQFP100), `3 × ADC 12-bit`, `2 × DAC 12-bit`, `14 timer` + SysTick + 2 watchdog, `6 USART/UART`, `3 SPI`, `3 I²C`, `2 CAN`, `16 kênh DMA` (2 bộ × 8 stream), USB OTG, Ethernet, SDIO, FSMC.
- **Sơ đồ chân quan trọng *(Tuần 1, s24)*:**
  - `LED D2 / D3`: `PA6 / PA7` (**active-low**: ghi `0` → sáng).
  - `Nút K0 / K1`: `PE4 / PE3` (nối GND khi nhấn → bật pull-up nội, đọc `0`).
  - `Nút K_UP`: `PA0` (nối 3V3 khi nhấn → pull-down, đọc `1`; đánh thức từ Standby).
  - `SWD Debug`: `PA13 (SWDIO)`, `PA14 (SWCLK)` — **không** dùng làm GPIO.
  - `SPI Flash W25Q16 (2 MB)`: `PB3/PB4/PB5` + `CS PB0` (SPI1).
- **Bản đồ bộ nhớ (Memory Map 4 GB) *(Tuần 1, s26)*:**
  - `0x0000 0000`: Code (alias của Flash/System memory/SRAM tùy chân BOOT).
  - `0x0800 0000`: Flash 512 KB (bảng vector ngắt nằm ở đầu).
  - `0x1000 0000`: CCM RAM 64 KB (chỉ CPU truy cập, **không** dùng được với DMA).
  - `0x1FFF 0000`: System memory (Bootloader ROM của ST).
  - `0x2000 0000`: SRAM (112 KB + 16 KB).
  - `0x4000 0000`: Ngoại vi — APB1 (`0x4000 0000`), APB2 (`0x4001 0000`), AHB1 (`0x4002 0000`: GPIO, RCC, DMA), AHB2 (`0x5000 0000`: USB).
  - `0x6000 0000`: FSMC (bộ nhớ ngoài / LCD).
  - `0xE000 0000`: Cortex-M private (SysTick `0xE000 E010`, NVIC `0xE000 E100`, SCB).
- **Trình tự sau khi nhấn RESET *(Tuần 1, s27)*:**
  1. CPU đọc 2 word đầu của bảng vector tại `0x0000 0000` (alias Flash): `[0]` nạp vào `MSP` (`_estack`), `[1]` nhảy vào `Reset_Handler`.
  2. `Reset_Handler` gọi `SystemInit()` (bật FPU, reset RCC), copy `.data` từ Flash sang SRAM, xóa `.bss = 0`, gọi `__libc_init_array`, rồi gọi `main()`.
  3. Sau reset: mọi GPIO ở chế độ input nổi (trừ SWD), **clock ngoại vi TẮT** — phải bật trong `RCC` trước khi dùng.

### 3.8. Polling vs Interrupt & HAL vs CMSIS *(Tuần 1, s28–30)*
| Tiêu chí | Polling (Thăm dò) | Interrupt (Ngắt) |
| --- | --- | --- |
| Cơ chế | CPU liên tục kiểm tra cờ trạng thái | Ngoại vi tự báo CPU khi có sự kiện |
| Ưu điểm | Đơn giản, dễ dự đoán | Đáp ứng nhanh, tiết kiệm năng lượng (`__WFI()`) |
| Nhược điểm | Tốn 100% CPU kể cả khi rảnh | Phức tạp hơn, phải xóa cờ ngắt (`EXTI->PR`) |

| Tiêu chí | STM32Cube HAL | Thanh ghi (CMSIS) |
| --- | --- | --- |
| Mức trừu tượng | Cao — hàm C che giấu thanh ghi | Thấp — thao tác trực tiếp bit (`MODER`, `ODR`, `BSRR`) |
| Ưu điểm | Cùng API giữa các dòng STM32, dễ chuyển mã | Mã nhỏ gọn, tốc độ nhanh, dễ gỡ lỗi phần cứng |
| Nhược điểm | Tốn bộ nhớ hơn, chậm hơn | Khó chuyển mã sang dòng chip khác |

- **Mẹo thanh ghi `BSRR` *(Tuần 1, s30)*:** ghi `1` vào bit `[n]` → set chân `n` lên mức 1; ghi `1` vào bit `[n+16]` → reset chân `n` về mức 0. Thao tác **nguyên tử (atomic)**, không cần đọc-sửa-ghi.

### 3.9. Quy trình thiết kế hệ thống nhúng 3 giai đoạn *(Tuần 1, s32)*
Quy trình gồm 3 giai đoạn liên kết chặt chẽ và **lặp lại**:
1. **Xây dựng mô hình (Modeling):** mô phỏng/giả lập, kiểm tra tính năng so với yêu cầu, vẽ mạch nguyên lý (schematic). Công cụ: Matlab/Simulink, Proteus, Altium.
2. **Thiết kế (Designing):** tạo hệ thống thực (PCB, nguồn, kết nối), lập trình điều khiển, tinh chỉnh theo tín hiệu thực. Công cụ: Altium, KiCad, STM32CubeIDE.
3. **Phân tích – đánh giá (Analysis & Evaluation):** tách từng thành phần để đo kiểm, kết luận đúng/sai → quay lại sửa mô hình và thiết kế. Công cụ: oscilloscope, logic analyzer, unit test.

---

## 4. Ví dụ giải từng bước *(từ bài tập Tuần 1, s36)*

### Ví dụ 1: Tính toán ADC 12-bit
**Đề:** ADC 12-bit, $V_{ref} = 3,3\text{ V}$.
- **(a)** Tính bước lượng tử `LSB`.
- **(b)** Đọc được `raw = 1234` → điện áp $V_{in}$ bằng bao nhiêu?
- **(c)** Cần đo tín hiệu tần số $f_{max} = 1\text{ kHz}$ → tốc độ lấy mẫu tối thiểu?

**Giải *(đã kiểm chứng bằng Python)*:**
1. Số mức lượng tử: $2^{12} = 4096$ mức.
2. **(a)** $\text{LSB} = \dfrac{3,3}{4096} \approx 0,000806\text{ V} = \mathbf{0,806\text{ mV}}$. (Sai số lượng tử tối đa: $\pm \frac{1}{2}\text{LSB} \approx \pm 0,403\text{ mV}$).
3. **(b)** $V_{in} = \dfrac{1234 \times 3,3}{4096} \approx \mathbf{0,9942\text{ V}}$.
4. **(c)** Theo định lý Nyquist: $f_s \ge 2 \times f_{max} = 2 \times 1\text{ kHz} = \mathbf{2\text{ kHz}}$ (2 kSPS).

### Ví dụ 2: Xác định địa chỉ `GPIOA->ODR` và giá trị ghi `BSRR`
**Đề:** Trên board STM32F407 Black (`D2 = PA6`, `D3 = PA7`, active-low), xác định địa chỉ `GPIOA->ODR` và giá trị ghi `GPIOA->BSRR` để **bật D2** và **tắt D3** cùng lúc.

**Giải:**
1. `GPIOA` nằm trên AHB1 tại địa chỉ cơ sở `0x4002 0000`, offset của `ODR` là `0x14` → `GPIOA->ODR = 0x4002 0014` *(Tuần 1, s26)*.
2. Do LED **active-low**:
   - Bật `D2 (PA6)` → kéo xuống `0` → reset bit 6 → ghi `1` vào bit `6 + 16 = 22` (`0x0040 0000`).
   - Tắt `D3 (PA7)` → kéo lên `1` → set bit 7 → ghi `1` vào bit `7` (`0x0000 0080`).
3. Giá trị ghi nguyên tử: `GPIOA->BSRR = (1u << 22) | (1u << 7) = 0x0040 0080`.

---

## 5. Lỗi hay nhầm
- **Quên bật clock ngoại vi:** Sau reset, clock mọi ngoại vi đều tắt. Ghi `GPIOA->MODER` hoặc `GPIOA->ODR` khi chưa bật `RCC_AHB1ENR_GPIOAEN` sẽ không có tác dụng *(Tuần 1, s27, s29–30)*.
- **Nhầm LED active-low:** Trên board Black, ghi `0` (`GPIO_PIN_RESET`) thì LED **sáng**, ghi `1` thì LED **tắt** *(Tuần 1, s24, s29)*.
- **Dùng sai chân `PA13/PA14`:** Đây là chân nạp/gỡ lỗi SWD, không được cấu hình làm GPIO thường *(Tuần 1, s24)*.
- **Nhầm `CCM RAM` dùng được với DMA:** `CCM RAM` (`0x1000 0000`, 64 KB) chỉ CPU truy cập trực tiếp, DMA **không** truy cập được *(Tuần 1, s26)*.
- **Lấy mẫu đúng bằng $f_{max}$:** Theo Nyquist phải lấy mẫu $f_s \ge 2 f_{max}$ để tránh hiện tượng chồng phổ (aliasing) *(Tuần 1, s17)*.
- **Nối trực tiếp động cơ/relay vào chân GPIO:** Quá dòng (GPIO chỉ ~25 mA/chân) và back-EMF gây hỏng MCU *(Tuần 1, s20)*.

---

## 6. Tóm tắt công thức
| Đại lượng | Công thức | Ghi chú |
| --- | --- | --- |
| Không gian địa chỉ | $2^N$ vị trí | $N$ = số bit bus địa chỉ (`32-bit → 4 GB`) |
| Tốc độ lấy mẫu Nyquist | $f_s \ge 2 f_{max}$ | Tối thiểu để khôi phục tín hiệu |
| Bước lượng tử ADC | $\text{LSB} = V_{ref} / 2^n$ | STM32F407 (12-bit, 3,3 V): `0,806 mV` |
| Sai số lượng tử tối đa | $\pm \frac{1}{2}\text{LSB}$ | STM32F407: `±0,403 mV` |
| Quy đổi ADC → Điện áp | $V_{in} = \text{raw} \cdot V_{ref} / 2^n$ | `raw` ∈ `[0, 2^n - 1]` |
| Thời gian chuyển đổi ADC | $T_{conv} = (T_{sample} + 12) / f_{ADCCLK}$ | $f_{ADCCLK} \le 36\text{ MHz}$ |
| Điện áp ngõ ra DAC | $V_{out} = D \cdot V_{ref} / 2^n$ | STM32F407: 2 kênh 12-bit (`PA4`, `PA5`) |
| Cảm biến nhiệt nội STM32 | $T = (V_{sense} - 0,76)/0,0025 + 25$ | Đơn vị: °C, $V_{sense}$ (V) |

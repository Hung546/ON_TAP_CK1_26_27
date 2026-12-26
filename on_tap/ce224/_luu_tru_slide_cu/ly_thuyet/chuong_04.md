# CE224 — Chương 4 (Tuần 4): Hệ thống Bus, Kiến trúc Bộ nhớ và Thành phần Nhập Xuất

> **Nguồn chính:** `CE224 - Tuan 4.pptx` (39 slides, minh họa trên board **STM32F407VET6 "Black board"** — ARM Cortex-M4F, 168 MHz) *(s1)*.

---

## 1. Mục tiêu chương *(s2)*

Sau khi học xong chương này, bạn cần nắm được:
- Mô tả ba loại bus của vi điều khiển và chu kỳ đọc/ghi 4 pha của bus CPU.
- Giải thích ma trận bus AHB (8×7), sự khác nhau giữa AHB/APB1/APB2 và vai trò của DMA.
- Phân biệt Von Neumann và Harvard; so sánh các công nghệ bộ nhớ SRAM, DRAM, ROM, EEPROM, Flash NOR/NAND.
- Đọc hiểu bản đồ bộ nhớ (memory map) 4 GB của STM32F407 và bố trí các section `.isr_vector`, `.text`, `.rodata`, `.data`, `.bss`, heap, stack qua linker script (`.ld`).
- Cấu hình và lập trình GPIO (push-pull, open-drain, pull-up/pull-down, định luật Ohm), UART (khung dữ liệu, baud rate) và PWM trên STM32F407 bằng cả HAL lẫn thanh ghi (CMSIS).
- Phân biệt kiểm thử (test) và gỡ lỗi (debug), áp dụng quy trình gỡ lỗi 5 bước có kỷ luật.

---

## 2. Hệ thống bus của vi điều khiển và DMA *(s3–s8)*

### 2.1. Ba loại bus cơ bản *(s4)*
- **Bus địa chỉ (Address bus):** CPU phát địa chỉ để chọn ô nhớ hoặc thanh ghi ngoại vi; $N$ bit địa chỉ cho phép truy cập $2^N$ vị trí.
- **Bus dữ liệu (Data bus):** Hai chiều, mang lệnh và dữ liệu; độ rộng quyết định năng lực xử lý mỗi lần truyền (32 bit trên STM32F407).
- **Bus điều khiển (Control bus):** Mang tín hiệu đọc/ghi (`RD`/`WR`), xung nhịp, sẵn sàng (`READY`), yêu cầu ngắt, reset.
- Bus là **kênh dùng chung (shared)** nên luôn cần cơ chế phân xử truy cập (MAC). Việc chia sẻ bus luôn ảnh hưởng đến thời gian thực thi của phần mềm.

### 2.2. ★ Chu kỳ bus 4 pha *(s5)*
Mỗi lệnh truy cập bộ nhớ được phần cứng dịch thành một **chu kỳ bus (bus cycle)** gồm 4 pha:
1. **Phát địa chỉ:** CPU đặt địa chỉ lên bus địa chỉ; bộ giải mã chọn đúng thiết bị (chip select — `CS#`). Địa chỉ phải giữ ổn định suốt chu kỳ.
2. **Khẳng định tín hiệu điều khiển:**
   - Đọc: kích hoạt `RD` (`OE`).
   - Ghi: đặt dữ liệu lên bus rồi kích hoạt `WR`.
3. **Chờ thiết bị đáp ứng:** Bộ nhớ chậm chèn **wait-state (WS)**; tín hiệu `READY` báo dữ liệu đã hợp lệ. (Flash STM32F407 ở 168 MHz cần **5 WS**, được ART Accelerator che lấp).
4. **Chốt dữ liệu:** CPU chốt dữ liệu vào thanh ghi (đọc) hoặc thiết bị chốt dữ liệu vào ô nhớ (ghi), rồi nhả tín hiệu điều khiển.

![Giản đồ thời gian chu kỳ đọc bus 4 pha](../hinh/c04_bus_cycle.png)

### 2.3. ★ Ma trận bus AHB 8×7 và phân chia APB1/APB2 *(s6–s7)*
- **Ma trận bus AHB** trên STM32F407 có cấu trúc **8 master × 7 slave**, cho phép nhiều đường truyền song song để giảm tranh chấp.
- **AHB (Advanced High-performance Bus, 168 MHz):** Nối lõi CPU, DMA, Flash, SRAM, GPIO.
- **APB (Advanced Peripheral Bus):** Chậm hơn, đơn giản hơn, dành cho ngoại vi:
  - **APB1 = 42 MHz** (`AHB/4`).
  - **APB2 = 84 MHz** (`AHB/2`).
- **Quy tắc quan trọng cho Timer:** Clock của timer trên APB được **nhân đôi** khi hệ số chia APB > 1:
  - Timer trên APB1 nhận **TIMCLK = 84 MHz** (`42 × 2`).
  - Timer trên APB2 nhận **TIMCLK = 168 MHz** (`84 × 2`).
- **CCM RAM (64 KB):** Chỉ nối vào D-bus của CPU — **DMA không truy cập được**.

| Bus | Tần số | Ngoại vi tiêu biểu *(s7)* |
| :--- | :---: | :--- |
| **AHB1** | 168 MHz | `GPIOA–GPIOE`, `RCC`, `DMA1/DMA2`, `CRC`, Flash interface |
| **AHB2** | 168 MHz | `USB OTG FS`, `DCMI`, `RNG`, hash/crypto |
| **AHB3** | 168 MHz | `FSMC` (SRAM/NOR/LCD ngoài) |
| **APB1** | 42 MHz | `TIM2–TIM7`, `TIM12–TIM14`, `USART2/3`, `UART4/5`, `SPI2/3`, `I2C1–3`, `CAN`, `DAC` |
| **APB2** | 84 MHz | `TIM1`, `TIM8–TIM11`, `USART1/USART6`, `SPI1`, `ADC1–3`, `SDIO`, `SYSCFG`, `EXTI` |

### 2.4. ★ DMA — Truy cập bộ nhớ trực tiếp *(s8)*
- **Direct Memory Access (DMA)** cho phép ngoại vi trao đổi dữ liệu trực tiếp với bộ nhớ mà không cần CPU thực hiện từng lần truyền.
- STM32F407 có **2 bộ DMA × 8 stream × 8 channel**; mỗi stream có FIFO và chế độ burst.
  - **DMA1:** Chỉ phục vụ ngoại vi APB1/APB2.
  - **DMA2:** Thêm khả năng **memory-to-memory** và phục vụ `ADC`/`SPI1`/`USART1`.
- **Chế độ hoạt động:** `normal` (một lần), `circular` (vòng, thường dùng cho ADC/audio), `double-buffer`.
- Khi truyền xong, DMA sinh ngắt **TC (Transfer Complete)** → gọi callback (ví dụ `HAL_UART_TxCpltCallback`).
- **Đánh đổi:** CPU rảnh hơn, nhưng khi CPU và DMA cùng truy cập một slave thì ma trận bus phải phân xử → thời gian thực thi **khó phân tích WCET**.

---

## 3. Công nghệ và phân cấp bộ nhớ *(s9–s15)*

### 3.1. Von Neumann vs Harvard *(s10)*
| Tiêu chí | Von Neumann | Harvard |
| :--- | :--- | :--- |
| Không gian nhớ & bus | Chung một không gian nhớ, chung một bus | Tách bộ nhớ chương trình và dữ liệu, mỗi loại có bus riêng |
| Hiệu năng | Có **nút cổ chai Von Neumann** (không thể nạp lệnh và đọc dữ liệu cùng lúc) | Nạp lệnh và đọc/ghi dữ liệu song song → băng thông gấp đôi |
| Bảo mật / linh hoạt | Code có thể tự sửa; rủi ro *buffer overflow* thực thi mã chèn | Phù hợp vi điều khiển (mã trong Flash, dữ liệu trong SRAM) |
| Ví dụ | PC, server | Cortex-M4 dùng **Harvard sửa đổi**: `I-bus`, `D-bus`, `S-bus` riêng nhưng chung không gian địa chỉ 4 GB |

### 3.2. Bộ nhớ khả biến (Volatile): SRAM vs DRAM *(s11)*
- **SRAM (Static RAM):** 6 transistor/bit; giữ dữ liệu chừng nào còn nguồn; nhanh nhất, diện tích lớn, đắt. **Toàn bộ RAM trên chip STM32F407 là SRAM** (192 KB = 112 KB + 16 KB + 64 KB CCM) → thời gian truy cập là hằng số, thuận lợi cho hệ thời gian thực.
- **DRAM (Dynamic RAM):** 1 transistor + 1 tụ/bit; rẻ, mật độ cao, nhưng phải **làm mới (refresh)** định kỳ (điển hình 64 ms/hàng). Khi refresh, truy cập bị chặn → thời gian truy cập biến thiên, khó tính WCET.

### 3.3. Bộ nhớ bất biến (Non-volatile) & bảng so sánh *(s12–s13)*
- **ROM / mask ROM:** Ghi cố định tại nhà máy (firmware).
- **PROM:** Ghi 1 lần (đốt cầu chì). **EPROM:** Xóa bằng tia cực tím.
- **EEPROM:** Ghi/xóa bằng điện theo từng byte; ghi chậm, giới hạn số lần ghi (`~10^5–10^6`).
- **Flash (Fujio Masuoka, Toshiba, ~1980):** Xóa theo khối.
  - **NOR Flash:** Đọc theo byte như RAM (**execute-in-place — XIP**), xóa/ghi chậm, `< 10^6` lần ghi. Dùng chứa mã trong MCU.
  - **NAND Flash:** Rẻ hơn, mật độ cao hơn, phải đọc/ghi theo khối (≥ 512 B), `< 10^7` lần ghi. Dùng cho thẻ SD, USB.

| Loại | Khả biến | Tốc độ đọc / ghi | Mật độ – chi phí – số lần ghi *(s13)* |
| :--- | :---: | :--- | :--- |
| SRAM | Có | Nhanh nhất, đọc = ghi | Mật độ thấp, đắt nhất; ghi không giới hạn |
| DRAM | Có (cần refresh) | Nhanh, có wait khi refresh | Mật độ cao, rẻ; ghi không giới hạn |
| ROM / mask ROM | Không | Đọc nhanh, không ghi được | Rẻ khi số lượng lớn; 0 lần ghi |
| EEPROM | Không | Đọc nhanh, ghi rất chậm | Mật độ thấp, đắt; `~10^5–10^6` lần |
| NOR Flash | Không | Đọc như RAM, xóa/ghi chậm | Mật độ trung bình; `< 10^6` lần |
| NAND Flash | Không | Đọc/ghi theo khối, nhanh hơn NOR | Mật độ cao nhất, rẻ nhất; `< 10^7` lần |
| Đĩa cứng | Không | Chậm nhất (ms) | Dung lượng rất lớn, cơ khí, hiếm dùng trong nhúng |

### 3.4. Phân cấp bộ nhớ & Scratchpad vs Cache *(s14–s15)*
- Trên board STM32F407 Black: **512 KB NOR Flash** (`0x0800 0000`), **128 KB SRAM chính** (`0x2000 0000`), **64 KB CCM RAM** (`0x1000 0000`), **2 MB SPI NOR Flash W25Q16**, **thẻ micro-SD (SDIO)**, **4 KB Backup SRAM** (pin CR1220), **20 B Backup RTC register**, **ART Accelerator** (64 dòng × 128 bit).
- **Scratchpad** (như CCM RAM): Có không gian địa chỉ riêng, phần mềm chủ động chép dữ liệu vào/ra → hành vi thời gian **dự đoán được**, được ưa chuộng hơn **cache** trong hệ thời gian thực.
- Cortex-M thường **không có MMU/TLB**, nên địa chỉ luận lý trùng địa chỉ vật lý.

---

## 4. Ánh xạ bộ nhớ (Memory Map) và Linker Script *(s16–s20)*

### 4.1. Memory map STM32F407 (không gian 4 GB) *(s17–s18)*
| Vùng | Địa chỉ bắt đầu | Nội dung |
| :--- | :---: | :--- |
| **Code (A)** | `0x0000 0000` | Alias của Flash / System memory / SRAM tùy chân `BOOT0–BOOT1` |
| **Flash** | `0x0800 0000` | 512 KB: bảng vector, `.text`, `.rodata`, bản gốc `.data` |
| **CCM RAM** | `0x1000 0000` | 64 KB scratchpad, chỉ CPU truy cập |
| **System memory** | `0x1FFF 0000` | Bootloader ROM của ST (nạp qua USART1 / USB DFU) |
| **SRAM (B)** | `0x2000 0000` | 112 + 16 KB: `.data`, `.bss`, heap (mọc lên), stack (mọc xuống) |
| **Peripheral (C)** | `0x4000 0000` | APB1 `0x4000 0000`; APB2 `0x4001 0000`; AHB1 `0x4002 0000` (`GPIOA`) |
| **FSMC (D)** | `0x6000 0000` | Bộ nhớ ngoài / LCD TFT 16-bit song song |
| **Private** | `0xE000 0000` | `SysTick` (`0xE000 E010`), `NVIC` (`0xE000 E100`), `SCB`, `DWT`, `ITM` |

- **Bit-banding** *(s18)*: Vùng `0x2200 0000` và `0x4200 0000` cho phép đọc/ghi từng bit của SRAM và ngoại vi bằng một lệnh duy nhất, không cần mặt nạ bit.

![Memory map STM32F407 và bố trí chương trình](../hinh/c04_memory_map.png)

### 4.2. ★ Bố trí chương trình và Linker script (`.ld`) *(s19–s20)*
- `.isr_vector`: Bảng vector ngắt ở đầu Flash; `[0]` = giá trị MSP ban đầu, `[1]` = `Reset_Handler`.
- `.text` và `.rodata`: Mã lệnh và hằng số, nằm trong Flash (XIP).
- `.data`: Biến toàn cục/tĩnh **có khởi tạo khác 0** → có **2 bản**: bản gốc lưu trong Flash (`AT> FLASH`), bản làm việc nằm trong SRAM (`>RAM`). `Reset_Handler` chép từ `_sidata` sang `[_sdata, _edata)`.
- `.bss`: Biến toàn cục/tĩnh **khởi tạo bằng 0** (hoặc không khởi tạo) → **không chiếm chỗ trong Flash**, chỉ được `Reset_Handler` xóa về 0 trong SRAM từ `_sbss` đến `_ebss`.
- Muốn đặt mảng vào CCM RAM: `__attribute__((section(".ccmram")))`.
- Công cụ `arm-none-eabi-size` cho biết kích thước `text` / `data` / `bss` thực tế.

---

## 5. Thiết bị nhập xuất số: GPIO & UART *(s21–s29)*

### 5.1. Memory-mapped I/O & 8 nhóm thanh ghi GPIO *(s22–s23)*
Mỗi ngoại vi là một **port controller** với các thanh ghi dữ liệu, trạng thái, điều khiển ánh xạ vào không gian địa chỉ. **Bắt buộc khai báo con trỏ `volatile`** khi truy cập thanh ghi ngoại vi.
Trước khi dùng bất kỳ GPIO nào phải bật clock: `RCC->AHB1ENR |= RCC_AHB1ENR_GPIOxEN`.

| Thanh ghi | Offset | Chức năng *(s23)* |
| :--- | :---: | :--- |
| `MODER` | `0x00` | 2 bit/chân: `00` input, `01` output, `10` alternate function, `11` analog |
| `OTYPER` | `0x04` | 1 bit/chân: `0` = push-pull, `1` = open-drain |
| `OSPEEDR` | `0x08` | 2 bit/chân: low / medium / fast / high speed |
| `PUPDR` | `0x0C` | 2 bit/chân: `00` không, `01` pull-up, `10` pull-down |
| `IDR` | `0x10` | Chỉ đọc: mức logic thực tế trên 16 chân (sau Schmitt trigger) |
| `ODR` | `0x14` | Đọc/ghi: giá trị đầu ra (đọc-sửa-ghi, **không nguyên tử**) |
| `BSRR` | `0x18` | Ghi 1 vào bit `n` = set, bit `n+16` = reset (**nguyên tử**, an toàn với ngắt) |
| `AFRL`/`AFRH` | `0x20`/`0x24` | 4 bit/chân: chọn `AF0–AF15` (`AF7` = USART1, `AF2` = TIM3) |

### 5.2. ★ Cấu hình điện chân GPIO & định luật Ohm *(s24–s25)*
- **Push-pull:** Hai transistor (một kéo lên VDD, một kéo xuống GND); chủ động cả hai mức. Không được nối chung nhiều đầu ra push-pull → đoản mạch.
- **Open-drain:** Chỉ có transistor kéo xuống; mức cao nhờ điện trở kéo lên. Nhiều thiết bị nối chung một dây an toàn (wired-AND); **bắt buộc cho I²C**.
- **Pull-up / Pull-down:** Điện trở nội `~40 kΩ` tránh đầu vào thả nổi.
  - Nút `K0` (`PE4`) nối GND khi nhấn → cần **pull-up**, nhấn đọc `0`.
  - Nút `K_UP` (`PA0`) nối 3V3 khi nhấn → cần **pull-down**, nhấn đọc `1`.
- **Schmitt trigger:** Bộ so sánh có trễ (hysteresis) ở đầu vào số, làm sạch sườn xung chậm/nhiễu (nhưng **không** thay thế chống rung phím phần mềm 10–20 ms).
- **Định luật Ohm & giới hạn dòng:** $I = V_R / R$. Ví dụ giáo trình: $V_{DD} = 3\text{ V}$, LED sụt áp $2\text{ V} \Rightarrow V_R = 1\text{ V}$. Để $I \le 18\text{ mA}$ cần $R \ge 1/0.018 \approx 56\ \Omega$. Dùng $R = 100\ \Omega \Rightarrow I = 10\text{ mA}$, $P_R = 10\text{ mW}$, $P_{\text{LED}} = 20\text{ mW}$. Trên STM32F407: tối đa ~25 mA/chân, tổng ~120 mA/chip. Tải lớn cần mạch công suất & cách ly quang (`PC817`).

### 5.3. ★ UART: khung dữ liệu và tốc độ baud *(s27–s29)*
- Truyền **nối tiếp (serial)** ít dây, ít bị skew hơn song song, có thể đẩy tần số rất cao.
- Trên STM32F407 Black: **USART1** = `PA9` (TX), `PA10` (RX), nằm trên **APB2 (84 MHz)**, dùng `AF7`.
- **Khung dữ liệu UART:** Đường truyền nghỉ ở mức **cao (1)** → **Start bit = 0** → **8 bit dữ liệu** (LSB trước) → **Parity** (tùy chọn) → **1 hoặc 2 Stop bit = 1**.
- Sai số **baud rate** giữa hai bên vượt quá **2–3%** sẽ hỏng dữ liệu. STM32 dùng thanh ghi `USARTx->BRR` để chia clock.
- Hàm `HAL_UART_Transmit` là hàm chặn (blocking); muốn không chặn thì dùng `_IT` hoặc `_DMA`.

![Sơ đồ khung dữ liệu UART và xung PWM](../hinh/c04_uart_pwm.png)

---

## 6. ★ PWM, cảm biến – cơ cấu chấp hành & gỡ lỗi *(s30–s36)*

### 6.1. PWM (Pulse Width Modulation) *(s31–s33)*
- Chuyển đổi nhanh giữa hai mức điện áp ở tần số cố định, thay đổi độ rộng mức cao để tải (chậm) tự lấy trung bình:
  $$f_{\text{PWM}} = \frac{\text{TIMCLK}}{(\text{PSC} + 1) \times (\text{ARR} + 1)}, \qquad \text{Duty} = \frac{\text{CCR}}{\text{ARR} + 1}$$
- **Ví dụ `TIM3_CH1` (`PA6`, `AF2`)** *(s31–s32)*: `TIM3` thuộc APB1 → `TIMCLK = 84 MHz`. Chọn `PSC = 83` (1 MHz), `ARR = 999` (`f_PWM = 1 kHz`, 1000 mức duty), `CCR1 = 250` (`duty = 25%`).
- Đánh đổi: tăng `ARR` thì **độ phân giải duty tăng** nhưng **tần số giảm**.
- Khi lập trình thanh ghi (CMSIS), bật `OC1PE` và `ARPE` (preload) để `ARR`/`CCR` chỉ cập nhật ở đầu chu kỳ mới, tránh tạo xung méo *(s33)*.

### 6.2. Cảm biến & cơ cấu chấp hành *(s34)*
- Cảm biến: `MPU6050` (I²C1: PB6/PB7), encoder quay (TIM chế độ Encoder 2 kênh A/B), micro (ADC1+DMA circular hoặc I2S), công tắc (GPIO pull-up/pull-down).
- Cơ cấu chấp hành: LED (GPIO/PWM qua trở hạn dòng), động cơ DC (PWM + cầu H `L298`/`DRV8833`), servo (xung 50 Hz, độ rộng `1–2 ms`, chu kỳ `20 ms`).

### 6.3. Kiểm thử vs Gỡ lỗi *(s35–s36)*
- **Kiểm thử (Test):** Phát hiện **sự tồn tại** của lỗi (có kế hoạch, lặp lại được, kết quả đạt/không đạt).
- **Gỡ lỗi (Debug):** Tìm **nguyên nhân và vị trí** lỗi (khám phá).
- Gỡ lỗi nhúng khó vì ít khả năng quan sát, lỗi phụ thuộc thời gian/ngắt, *heisenbug*, lỗi HW/SW lẫn lộn.
- **Tiến trình gỡ lỗi 5 bước:** (1) Tái hiện lỗi → (2) Thu hẹp phạm vi (`git bisect`, tắt từng module) → (3) Lập giả thuyết → (4) Kiểm chứng bằng đo (ST-LINK/GDB, UART/SWO, toggle GPIO + logic analyzer) → (5) Sửa nguyên nhân & thêm test hồi quy.

---

## 7. Ví dụ giải từng bước (bài tập Tuần 4) *(s38)*

### Ví dụ 1 (Bài 4): Bảng bus, tần số bus và TIMCLK
| Ngoại vi | Bus | Tần số bus | TIMCLK |
| :--- | :---: | :---: | :---: |
| `USART1` | APB2 | 84 MHz | — |
| `USART2` | APB1 | 42 MHz | — |
| `TIM3` | APB1 | 42 MHz | **84 MHz** (`42 × 2`) |
| `TIM1` | APB2 | 84 MHz | **168 MHz** (`84 × 2`) |
| `SPI1` | APB2 | 84 MHz | — |
| `ADC1` | APB2 | 84 MHz | — |

### Ví dụ 2 (Bài 5): Tính `PSC` và `ARR` cho `TIM3` tạo PWM 20 kHz (độ phân giải ≥ 100 mức)
`TIM3` nằm trên APB1 nên `TIMCLK = 84 MHz`. Ta cần:
$$(\text{PSC} + 1)(\text{ARR} + 1) = \frac{84\,000\,000}{20\,000} = 4200, \qquad \text{ARR} + 1 \ge 100$$
Hai cặp hợp lệ:
- **Cặp 1 (độ phân giải cao nhất):** `PSC = 0` (`PSC + 1 = 1`) → `ARR = 4199` (`ARR + 1 = 4200` mức duty).
- **Cặp 2:** `PSC = 20` (`PSC + 1 = 21`) → `ARR = 199` (`ARR + 1 = 200` mức duty).

---

## 8. Lỗi hay nhầm

1. **Quên nhân đôi clock cho Timer trên APB:** `TIM3` ở APB1 (42 MHz) nhưng `TIMCLK = 84 MHz`, dẫn đến tính sai `f_PWM` đi 2 lần.
2. **Dùng DMA với CCM RAM:** `CCM 64 KB` chỉ nối vào D-bus của CPU, DMA không thể đọc/ghi vào vùng này.
3. **Quên bật clock ngoại vi (`RCC->AHB1ENR`):** Sau reset, mọi clock ngoại vi đều tắt.
4. **Dùng `ODR` thay vì `BSRR` trong hệ có ngắt:** `ODR |= ...` là thao tác đọc-sửa-ghi không nguyên tử, có thể gây race condition.
5. **Nhầm `.bss` chiếm chỗ Flash:** `.bss` chỉ có kích thước để `Reset_Handler` xóa 0 trong SRAM, **không** tốn bộ nhớ Flash.
6. **Quên `volatile` cho con trỏ thanh ghi ngoại vi hoặc biến dùng chung với ISR.**

---

## 9. Tóm tắt công thức

- Số vị trí địa chỉ với $N$ bit bus địa chỉ: $2^N$.
- Định luật Ohm hạn dòng LED: $I = \dfrac{V_{DD} - V_{\text{LED}}}{R}$, công suất $P = V \cdot I$.
- Tần số PWM trên STM32: $f_{\text{PWM}} = \dfrac{\text{TIMCLK}}{(\text{PSC} + 1)(\text{ARR} + 1)}$.
- Chu kỳ làm việc PWM: $\text{Duty} = \dfrac{\text{CCR}}{\text{ARR} + 1}$.
- `TIMCLK` khi prescaler APB > 1: $\text{TIMCLK} = 2 \times f_{\text{APB}}$ (APB1: 84 MHz, APB2: 168 MHz).

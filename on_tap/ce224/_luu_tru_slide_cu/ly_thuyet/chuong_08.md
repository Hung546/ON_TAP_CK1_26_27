# Chương 8 (Tuần 8): Mạng và giao tiếp trong hệ thống nhúng

> **Nguồn chính:** `CE224 - Tuan 8.pptx` (37 slide) — Thiết kế hệ thống nhúng, ĐH CNTT – ĐHQG-HCM.
> **Board thực hành:** STM32F407VET6 "Black board" (ARM Cortex-M4F, 168 MHz).

---

## 1. Mục tiêu chương *(Tuần 8, s2)*

Sau khi hoàn thành chương này, người học cần:
1. Giải thích được vì sao phải phân tán chức năng trong hệ thống nhúng và các thách thức cốt lõi.
2. Trình bày được 7 lớp của mô hình OSI, đơn vị dữ liệu từng lớp và vai trò của gói tin, giao thức.
3. So sánh được 4 kiến trúc phần cứng mạng (**point-to-point**, **bus**, **crossbar**, **multistage**) và các cơ chế phân xử bus.
4. Phân tích, so sánh và chọn được chuẩn giao tiếp phù hợp (**UART**, **SPI**, **I²C**, **CAN**, **Ethernet**) cho từng bài toán.
5. Hiểu các lựa chọn kết nối không dây (**Wi-Fi**, **BLE**, **NRF24L01**, **LoRa**) và giao thức ứng dụng IoT (**MQTT**, **CoAP**, **HTTP**, **Modbus**).
6. Vận dụng lập trình **UART / SPI / I²C** trên board STM32F407 Black bằng thư viện **HAL**.

---

## 2. Kiến thức trọng tâm & cơ chế chi tiết

### 2.1. Hệ thống nhúng phân tán (Distributed Embedded Systems) *(Tuần 8, s3–s7)*

- **Khái niệm** *(s4)*: Phần mềm nhúng được lưu trữ trên nhiều hệ thống nhúng rời rạc, liên kết qua giao tiếp mạng để phục vụ như **một chương trình thống nhất**.
  - Mỗi nút (**node**) là một hệ thống nhúng hoàn chỉnh: MCU + cảm biến/cơ cấu chấp hành + giao tiếp mạng.
  - **Không có bộ nhớ chung**: mọi trao đổi đều qua **thông điệp (message)** trên mạng.
  - Ví dụ: ô tô hiện đại có **70–100 ECU** nối qua CAN/LIN/FlexRay (chiều dài dây > 2 km, CAN 2.0B tới 1 Mb/s) *(s4, s6)*.
- **Bốn thách thức cốt lõi** *(s4)*:
  1. Trễ truyền và mất gói (ảnh hưởng thời gian thực).
  2. Đồng bộ thời gian giữa các nút.
  3. Phát hiện và chịu lỗi khi một nút chết.
  4. Năng lượng và băng thông hữu hạn.
- **Đặc điểm cơ bản** *(s5)*: chia sẻ tài nguyên, trong suốt (**transparency**), đồng thời (**concurrency**), chịu lỗi (**fault tolerance**), khả năng mở rộng (**scalability**), không đồng nhất (**heterogeneity**).
- **Lý do phải phân tán** *(s6)*:
  - Hiệu năng cao với chi phí thấp (nhiều MCU rẻ thay cho 1 CPU đắt).
  - Xử lý ngay tại chỗ giúp tiết kiệm thời gian liên lạc.
  - **Giảm khối lượng dây dẫn**: 1 bus 2 dây thay cho hàng chục dây điểm–điểm.
  - Tăng khả năng sửa lỗi (dùng 1 CPU debug CPU khác), dễ kiểm thử/tích hợp độc lập, **cách ly lỗi và cách ly điện**.
- **Phân loại mạng nhúng** *(s7)*:
  - **Mạng cảm biến (Sensor network)**: quy mô lớn (hàng trăm–nghìn nút), chạy pin nhiều năm (ngủ sâu + *duty-cycling*).
  - **Mạng ad hoc**: tự tổ chức, không hạ tầng cố định, nút tham gia/rời tuỳ ý (*volatile*).

---

### 2.2. ★ Mô hình OSI 7 lớp & Cấu trúc gói tin *(Tuần 8, s8–s11)*
*(Trọng tâm dễ thi: ánh xạ giao thức nhúng vào đúng lớp OSI và đơn vị dữ liệu từng lớp.)*

- **OSI (Open Systems Interconnection)** do ISO phát triển: phân lớp mạng thành 7 lớp, mỗi lớp chỉ dùng dịch vụ của lớp dưới và cung cấp dịch vụ cho lớp trên *(s9)*.
- Ưu điểm: thay đổi hiện thực một lớp không ảnh hưởng lớp khác (ví dụ đổi Wi-Fi sang Ethernet, ứng dụng giữ nguyên).
- Hệ thống nhúng thường chỉ hiện thực một phần: **UART/SPI/I²C/CAN** dừng ở lớp 1–2; **TCP/IP + MQTT** lên tới lớp 7 *(s9)*.

| Lớp | Chức năng chính | Đơn vị dữ liệu *(s9)* | Ví dụ trong hệ thống nhúng *(s10)* |
| :--- | :--- | :--- | :--- |
| **7. Ứng dụng** | Giao diện cho ứng dụng người dùng | Dữ liệu (*data*) | MQTT, CoAP, HTTP, Modbus TCP |
| **6. Trình diễn** | Mã hoá, nén, bảo mật dữ liệu | Dữ liệu (*data*) | JSON, CBOR, TLS |
| **5. Phiên** | Thiết lập, duy trì, kết thúc phiên | Dữ liệu (*data*) | Phiên MQTT keep-alive |
| **4. Giao vận** | Truyền tin cậy đầu-cuối, kiểm soát luồng | Đoạn (*segment*) | TCP, UDP; API `send_msg`/`recv_msg` |
| **3. Mạng** | Định tuyến, địa chỉ logic giữa các mạng | Gói (*packet*) | IPv4/IPv6, 6LoWPAN, RPL |
| **2. Liên kết dữ liệu** | Đóng khung, địa chỉ MAC, phát hiện lỗi, phân xử | Khung (*frame*) | Ethernet MAC, CAN, I²C, 802.15.4 |
| **1. Vật lý** | Mức điện áp, mã hoá đường truyền, đầu nối | Bit | RS-232/485, PHY 10/100, sóng 2,4 GHz |

- Trên vi điều khiển: **HAL/driver ngoại vi** ≈ lớp 1–2; **LwIP** ≈ lớp 3–4; **MQTT** ≈ lớp 7 *(s10)*.
- **Cấu trúc gói tin** *(s11)*: `Header` (địa chỉ, độ dài, số thứ tự, loại gói) + `Dữ liệu` + `Mã kiểm lỗi (ECC/CRC)`.
  - Dữ liệu dài được chia nhỏ (**fragmentation**) ở nguồn và ghép lại ở đích.
  - $\text{Overhead} = \frac{\text{Số byte điều khiển}}{\text{Tổng số byte}}$ — rất quan trọng với gói nhỏ trong IoT.

---

### 2.3. ★ Kiến trúc phần cứng mạng & Phân xử bus *(Tuần 8, s12–s16)*
*(Trọng tâm dễ thi: so sánh đặc điểm crossbar vs multistage và các cơ chế phân xử bus.)*

Bốn mô hình cơ bản *(s12–s15)*:

| Kiến trúc | Đặc điểm chính | Độ phức tạp phần cứng | Chặn (*blocking*)? | Ví dụ |
| :--- | :--- | :--- | :--- | :--- |
| **Point-to-point** | 1 nguồn nối 1 (hoặc nhiều) đích, không rẽ nhánh | Thấp | Không | UART giữa 2 MCU |
| **Bus** | Đường truyền chung chia sẻ; rẻ, ít dây nhưng phải phân xử | Rất thấp | Có (dùng chung) | I²C, CAN, RS-485 |
| **Crossbar** | Ma trận chuyển mạch $n \times n$, nhiều kết nối đồng thời | **$O(n^2)$** | **Non-blocking** | Ma trận AHB STM32F407 (8×7) |
| **Multistage** | Nhiều tầng phần tử rẽ hướng $2 \times 2$ | **$O(n \log n)$** | Thường **blocking** | Mạng Omega, Butterfly, NoC |

Ba vấn đề bắt buộc phải giải quyết cho mọi mô hình *(s12)*: **Topology** (ai nối với ai), **Communication scheduling** (khi nào được truyền), **Routing** (gói đi đường nào).

**Các cơ chế phân xử bus (Bus Arbitration)** *(s14)*:
- **Master/Slave**: 1 master truy vấn các slave (USB, SPI, I²C đơn master).
- **Kích hoạt theo thời gian (Time-triggered)**: mỗi nút có khe thời gian riêng (TDMA, FlexRay).
- **Token ring**: phải giữ token mới được truyền.
- **Bus arbiter**: mạch xử lý yêu cầu theo ưu tiên (*fixed / fair / round-robin*).
- **CSMA**: nghe sóng mang trước khi truyền, phát hiện xung đột và thử lại (Ethernet, CAN).

**Lập trình dựa trên thông điệp (Message-based programming)** *(s16)*:
- Hai kiểu gọi: **blocking** (chờ gửi xong) và **non-blocking** (trả về ngay, báo qua ngắt/callback).
- Trên STM32 + FreeRTOS: dùng **ISR nhận gói + `xQueueSendFromISR`** đẩy vào hàng đợi (`Queue`) cho tác vụ `net_task` xử lý bằng `xQueueReceive(..., portMAX_DELAY)`.

---

### 2.4. ★ So sánh các chuẩn giao tiếp trên STM32F407 *(Tuần 8, s17–s31)*
*(Trọng tâm rất dễ thi: bảng so sánh, tính thời gian UART, mode SPI, phân xử I²C và CAN.)*

| Chuẩn | Số dây / Tốc độ | Cấu hình | Ứng dụng tiêu biểu | Chân tiêu biểu trên STM32F407 Black |
| :--- | :--- | :--- | :--- | :--- |
| **UART** | 2 (TX, RX); 9,6 k – 4,5 Mbaud | Điểm–điểm, không đồng bộ | Console log, GPS, Wi-Fi AT | `USART1`: PA9 (TX), PA10 (RX) |
| **SPI** | 4 (SCK, MOSI, MISO, CS); tới 42 Mb/s | 1 master, nhiều slave ($3+n$ dây) | Flash W25Q16, NRF24L01, LCD | `SPI1`: PB3/PB4/PB5, CS=PB0; `SPI2`: PB13/14/15 |
| **I²C** | 2 (SCL, SDA); 100 k / 400 k / 1 Mb/s | Đa master, địa chỉ 7 hoặc 10 bit | MPU6050, BME280, EEPROM, RTC | `I2C1`: PB6 (SCL), PB7 (SDA) — AF4 |
| **CAN** | 2 (CANH, CANL); 1 Mb/s @ 40 m; 125 kb/s @ 500 m | Đa master, phân xử theo ID | Ô tô, công nghiệp, chống nhiễu | `CAN1`: PB8 (RX), PB9 (TX) + transceiver SN65HVD230 |
| **USB OTG FS** | 2 (D+, D−); 12 Mb/s | Host/Device | COM ảo (CDC), MSC, HID | PA11, PA12 |
| **Ethernet** | MAC nội + PHY ngoài; 10/100 Mb/s | Bus/switched, CSMA/CD | TCP/IP (LwIP), web server | Cần PHY ngoài (LAN8720) |

#### A. UART — Truyền nối tiếp không đồng bộ *(Tuần 8, s19–s21)*
- Không có dây clock chung; hai bên thoả thuận trước **baud rate**.
- **Khung ký tự**: `1 Start (0)` → `5–9 Data (LSB trước)` → `Parity (tuỳ chọn)` → `1 hoặc 2 Stop (1)`.
- Bộ nhận reset đồng hồ khi thấy cạnh xuống của start bit, lấy mẫu giữa mỗi bit (thường lấy mẫu ×16).
- Sai lệch baud phải **< 2–3%** nếu không sẽ gây lỗi khung (*framing error*).
- **Mức điện áp** *(s20)*:
  - **TTL/CMOS (chân MCU)**: `0 V = 0`, `3,3 V = 1`.
  - **RS-232**: `+3…+15 V = 0`, `−3…−15 V = 1` (đảo & lưỡng cực, ~15 m) → cần IC chuyển mức **MAX232**.
  - **RS-485**: vi sai A/B, ±200 mV, tới 1200 m, tối đa 32 nút trên đôi dây xoắn.
- **Công thức baud trên STM32** *(s21)*:
  $$\text{Baud} = \frac{f_{CK}}{8 \times (2 - \text{OVER8}) \times \text{USARTDIV}}$$
- Ba chế độ HAL: **Polling**, **Interrupt (`_IT`)**, **DMA**. Dùng `_IT` phải gọi lại `HAL_UART_Receive_IT()` trong `HAL_UART_RxCpltCallback()` *(s21)*.

#### B. SPI — Nối tiếp đồng bộ 4 dây *(Tuần 8, s22–s24)*
- **Song công hoàn toàn (full-duplex)**: mỗi xung SCK đồng thời dịch ra 1 bit (MOSI) và dịch vào 1 bit (MISO).
- Không có địa chỉ, không có ACK; chọn slave bằng cách kéo chân **CS/NSS** xuống mức 0.
- Với $n$ slave cần **$3 + n$ dây** *(s23)*.
- **4 chế độ (mode)** theo `CPOL` (mức nghỉ của SCK) và `CPHA` (lấy mẫu ở cạnh thứ 1 hay thứ 2) *(s22)*:
  - **Mode 0** (`CPOL=0, CPHA=0`): SCK nghỉ ở 0, lấy mẫu cạnh lên (phổ biến nhất: W25Q16, MPU6050).
  - **Mode 1** (`CPOL=0, CPHA=1`), **Mode 2** (`CPOL=1, CPHA=0`): ít gặp.
  - **Mode 3** (`CPOL=1, CPHA=1`): SCK nghỉ ở 1, lấy mẫu cạnh lên (W25Q16 hỗ trợ cả mode 0 và 3).

![Sơ đồ kết nối SPI 1 Master nhiều Slave](../hinh/c08_spi_multi_slave.png)

- Ví dụ đọc JEDEC ID Flash W25Q16 *(s24)*: gửi `{0x9F, 0xFF, 0xFF, 0xFF}` qua `HAL_SPI_TransmitReceive`; bỏ qua `rx[0]` (rác), nhận `rx[1]=0xEF` (Winbond), `rx[2]=0x40`, `rx[3]=0x15` (16 Mbit = 2 MB).

#### C. I²C — Bus 2 dây đa master *(Tuần 8, s26–s29)*
- Hai dây **SCL** và **SDA** đều là **open-drain** + điện trở kéo lên **4,7 kΩ** lên 3,3 V *(s26)*.
- Thiết bị chỉ kéo bus xuống 0, không lái lên 1 → tránh xung đột điện.
- **Khung truyền** *(s27)*:
  - `START`: SDA xuống **0** khi SCL = **1**.
  - `STOP`: SDA lên **1** khi SCL = **1**.
  - Byte địa chỉ gồm **7 bit địa chỉ** + **1 bit R/W** (`0 = Ghi`, `1 = Đọc`). Địa chỉ `0x00` là phát quảng bá (*general call*).
  - Mỗi byte truyền đi có **1 bit ACK** ở xung clock thứ 9 (bên nhận kéo SDA = 0). Master phát **NACK** sau byte cuối khi đọc để báo slave dừng gửi.
- **Phân xử không phá huỷ (non-destructive arbitration)** *(s28)*:
  - Mức logic trên bus là **AND** của mọi thiết bị.
  - Master nào phát bit `1` nhưng đọc lại thấy `0` sẽ thua và lập tức nhường bus.
  - Master có **địa chỉ nhỏ hơn** (nhiều bit `0` ở đầu) sẽ thắng.
  - **Clock stretching**: slave chậm giữ SCL = 0 để buộc master chờ.
- **Lưu ý HAL** *(s29)*: địa chỉ truyền vào hàm HAL là **8 bit** (dịch trái địa chỉ 7 bit một bit, ví dụ MPU6050: `0x68 << 1`). Dùng `HAL_I2C_Mem_Read()` để đọc thanh ghi `WHO_AM_I` (`0x75` → trả về `0x68`).

![Khung truyền I2C, giản đồ sóng và so sánh thời gian](../hinh/c08_i2c_frame_timing.png)

#### D. CAN — Bus phân xử theo bit trội *(Tuần 8, s30)*
- Bosch (1986), 2 dây vi sai **CANH/CANL** chống nhiễu rất tốt.
- Tốc độ: **1 Mb/s @ 40 m**, **125 kb/s @ 500 m**.
- Không có địa chỉ đích: mỗi khung mang **ID nội dung**, các nút tự lọc theo ID.
- **Phân xử bit trội (dominant-bit arbitration)**: bit **`0` luôn thắng bit `1`** (ID càng nhỏ thì ưu tiên càng cao).
- Phát hiện lỗi mạnh: CRC, ACK, *bit stuffing*, tự cách ly nút lỗi.

#### E. Ethernet — CSMA/CD *(Tuần 8, s31)*
- Tốc độ phổ biến: 10 / 100 Mb/s, 1 Gb/s.
- Cơ chế **CSMA/CD**: nghe sóng mang → phát hiện xung đột → dừng → chờ ngẫu nhiên theo **backoff mũ nhị phân** rồi truyền lại.
- QoS giảm phi tuyến ở mức tải cao → **không đảm bảo thời gian thực cứng**, nhưng rất tốt ở tải vừa phải.

---

### 2.5. Kết nối không dây & Giao thức ứng dụng IoT *(Tuần 8, s32–s34)*

**Lựa chọn không dây cho STM32F407** *(s33)* — dựa trên 3 tiêu chí: khoảng cách, tốc độ dữ liệu, ngân sách năng lượng:

| Công nghệ / Module | Giao tiếp MCU | Tần số / Tốc độ | Khoảng cách | Tiêu thụ / Ứng dụng |
| :--- | :--- | :--- | :--- | :--- |
| **Wi-Fi (ESP8266/ESP-01)** | UART (lệnh AT) | 2,4 GHz; ~20 Mb/s | 30–50 m | Cao (~200 mA khi phát); lên Internet trực tiếp |
| **BLE (HC-05 / HM-10)** | UART | 2,4 GHz | 10–50 m | Rất thấp (BLE 4.0); cấu hình qua app điện thoại |
| **NRF24L01** | SPI2 (có sẵn header) | 2,4 GHz; tới 2 Mb/s | tới 100 m (PA/LNA) | Rẻ; mạng cảm biến nội bộ |
| **LoRa (SX1278)** | SPI | 433/868/915 MHz; 0,3–50 kb/s | Vài km | Rất thấp (chạy pin nhiều năm); quan trắc diện rộng |

**Giao thức tầng ứng dụng IoT** *(s34)*:

| Giao thức | Mô hình | Tầng giao vận | Đặc điểm / Phù hợp khi |
| :--- | :--- | :--- | :--- |
| **MQTT** | Publish / Subscribe qua broker | TCP | Header 2 byte, QoS 0/1/2, *retain*, *last will* — mặc định cho đồ án CE224 |
| **CoAP** | Request / Response (REST) | UDP | Gói rất nhỏ, có *observe*, hợp 6LoWPAN & mạng mất gói (*lossy*) |
| **HTTP / REST** | Request / Response | TCP | Header lớn (hàng trăm byte), dễ tích hợp web, cấu hình / OTA |
| **Modbus RTU/TCP** | Master / Slave, thanh ghi | Serial / TCP | Đơn giản, chuẩn công nghiệp lâu đời (PLC, đồng hồ đo) |

---

## 3. Ví dụ giải từng bước *(từ Bài tập Tuần 8, s36)*

### Ví dụ 1: Tính thời gian truyền 1 byte và thông lượng UART *(Bài 1, s36)*
> Cấu hình UART `115200 baud`, khung `8N1`. (a) Thời gian truyền 1 byte? (b) Thông lượng dữ liệu hữu ích (byte/s)?

**Giải:**
- Khung `8N1` gồm: 1 start + 8 data + 0 parity + 1 stop = **10 bit / byte**.
- (a) Thời gian truyền 1 bit: $t_{\text{bit}} = \frac{1}{115200} \approx 8{,}68\ \mu\text{s}$.
  $$t_{\text{byte}} = 10 \times \frac{1}{115200} = \mathbf{86{,}81\ \mu\text{s}}$$
- (b) Thông lượng dữ liệu hữu ích:
  $$\text{Throughput} = \frac{115200}{10} = \mathbf{11\,520\ \text{byte/s}}$$
- (c) Nếu đổi sang `9600 baud, 8E2`: khung gồm `1 + 8 + 1 + 2 = 12 bit / byte`.
  $$t_{\text{byte}} = \frac{12}{9600} = \mathbf{1250\ \mu\text{s} = 1{,}25\ \text{ms}}, \quad \text{Throughput} = \frac{9600}{12} = \mathbf{800\ \text{byte/s}}$$

### Ví dụ 2: Phân xử bus I²C đa master *(Bài 2, s36)*
> Hai master cùng phát START: M1 địa chỉ `0x44`, M2 địa chỉ `0x4C`. Ai thắng và ở bit thứ mấy?

**Giải:**
- Chuyển địa chỉ 7 bit sang nhị phân (MSB trước: bit 6 → bit 0):
  - M1 (`0x44`): `1 0 0 0 1 0 0`
  - M2 (`0x4C`): `1 0 0 1 1 0 0`
- So sánh từng bit từ trái sang phải (bit thứ 1 là MSB):
  - Bit 1: M1=`1`, M2=`1` → hoà.
  - Bit 2: M1=`0`, M2=`0` → hoà.
  - Bit 3: M1=`0`, M2=`0` → hoà.
  - **Bit 4**: M1 phát **`0`**, M2 phát **`1`**. Do đặc tính **open-drain (wired-AND)**, đường SDA bị kéo xuống **`0`**. M2 đọc lại thấy `0 ≠ 1` nên biết mình thua và nhường bus.
- **Kết luận**: **M1 (`0x44`) thắng phân xử** ngay tại **bit địa chỉ thứ 4** (tính từ MSB).

### Ví dụ 3: So sánh thời gian chiếm bus SPI vs I²C khi đọc 6 byte *(Bài 4, s36)*
> Đọc 6 byte từ cảm biến với chu kỳ 1 ms: ước lượng thời gian chiếm bus của **SPI 5 MHz** và **I²C 400 kHz**.

**Giải:**
- **SPI 5 MHz**: cần truyền 1 byte địa chỉ/lệnh + 6 byte dữ liệu = 7 byte × 8 xung = 56 xung clock.
  $$t_{\text{SPI}} \approx \frac{56}{5 \times 10^6} = \mathbf{11{,}2\ \mu\text{s}} \quad (\text{chỉ } 1{,}12\% \text{ chu kỳ } 1\text{ ms})$$
- **I²C 400 kHz**: tối thiểu gồm 1 byte địa chỉ+W, 1 byte thanh ghi, Repeated START, 1 byte địa chỉ+R, 6 byte dữ liệu = **9 byte** × 9 xung (kể cả ACK/NACK) = 81 xung clock (chưa tính bit S/Sr/P).
  $$t_{\text{I2C}} \approx \frac{81}{400 \times 10^3} = \mathbf{202{,}5\ \mu\text{s}} \quad (\approx 20{,}3\% \text{ chu kỳ } 1\text{ ms})$$
- **Kết luận**: SPI nhanh hơn I²C khoảng **18 lần** và chiếm dụng bus rất ít, phù hợp khi đọc dữ liệu tần số cao.

---

## 4. Lỗi hay nhầm

1. **Nối thẳng chân UART MCU (TTL 3,3 V) vào cổng COM RS-232 máy tính** → có thể **hỏng chip** vì RS-232 có điện áp lưỡng cực tới ±15 V *(s19)*.
2. **Quên gọi lại `HAL_UART_Receive_IT()` trong callback** → chỉ nhận được đúng 1 byte rồi ngừng *(s21)*.
3. **Truyền sai địa chỉ I²C vào HAL**: HAL yêu cầu **địa chỉ 8 bit** (`addr7 << 1`), không phải địa chỉ 7 bit gốc *(s29)*.
4. **Quên bỏ qua `rx[0]` khi dùng `HAL_SPI_TransmitReceive`** đọc lệnh từ Flash W25Q16 → `rx[0]` chỉ là byte rác nhận trong lúc gửi byte lệnh `0x9F` *(s24)*.
5. **Quên điện trở kéo lên 4,7 kΩ trên bus I²C** → SDA/SCL là open-drain, không thể tự lên mức 1.
6. **Xung đột chân trên board STM32F407 Black**: `PB6/PB7` vừa là `I2C1 (SCL/SDA)` vừa trùng `CE/CSN` của header `NRF24L01` *(s26)*.

---

## 5. Tóm tắt công thức cần nhớ

- **Thời gian 1 bit UART:** $t_{\text{bit}} = \dfrac{1}{\text{baud}}$
- **Thời gian 1 byte UART:** $t_{\text{byte}} = \dfrac{N_{\text{bits/frame}}}{\text{baud}}$ (với `8N1`, $N = 10$; với `8E2`, $N = 12$)
- **Tốc độ baud STM32:** $\text{Baud} = \dfrac{f_{CK}}{8 \times (2 - \text{OVER8}) \times \text{USARTDIV}}$
- **Số dây SPI ($n$ slave):** $3 + n$ dây (SCK, MOSI, MISO + $n$ chân CS)
- **Số điểm chuyển mạch:** Crossbar $\sim O(n^2)$ | Multistage $\sim O(n \log n)$
- **Overhead gói tin:** $\dfrac{\text{Byte điều khiển}}{\text{Tổng byte}}$

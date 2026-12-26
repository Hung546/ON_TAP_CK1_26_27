# Chương 2: Tổ chức Hệ thống nhúng

> **Nguồn chính:** `Chuong 2 - To chuc He thong nhung (CE224).pptx.pdf` (64 trang, gồm 4 tiết) — CE224 Thiết kế hệ thống nhúng, UIT.
> **Tham chiếu chéo để tránh lặp ý:** Một số nội dung chuyên sâu về bus AHB/APB, bản đồ bộ nhớ STM32F407, UART/PWM/GPIO chi tiết và giao tiếp nối tiếp/song song nâng cao được trình bày đầy đủ ở **Chương 3**, **Chương 4**, **Chương 6** và **Chương 8**. Chương này tập trung vào nền tảng tổ chức kiến trúc, phân loại IC, Von Neumann vs Harvard, ROM/RAM, giao tiếp I/O cơ bản, cô lập điện và kỹ thuật kiểm thử/gỡ lỗi.

---

## 1. Mục tiêu chương (`tr.1, 16, 32, 48, 64`)

Sau khi học xong chương này, người học cần:
1. Trình bày được 3 loại yếu tố cấu thành kiến trúc hệ thống (**Module**, **Component & Connector**, **Allocation**), 5 thành phần cơ sở của board nhúng và mô hình phân lớp.
2. Phân biệt các mức độ tích hợp IC (**SSI, MSI, LSI, VLSI, ULSI**) và 4 dạng đóng gói IC phổ biến (**SIP, DIP, Flat pack, QFN**).
3. So sánh kiến trúc **Von Neumann** và **Harvard**, giải thích **nút thắt cổ chai Von Neumann**.
4. Phân biệt các loại bộ nhớ chương trình (**PROM, EPROM, EEPROM, Flash**) và bộ nhớ dữ liệu (**DRAM, SRAM**), nắm bản đồ bộ nhớ (**Memory Map**) và 3 trục bus (**Address, Data, Control**).
5. Phân biệt **Serial I/O** (3 chế độ: Simplex, Half-duplex, Full-duplex) và **Parallel I/O**, hiểu **PWM**, **GPIO**, nhiễu điện và giải pháp cô lập điện bằng **Opto-isolator**.
6. Phân biệt **Testing** và **Debugging**, nhận diện các loại bug kinh điển (kể cả **Heisenbug**, **Concurrency/Deadlock**), áp dụng **Design for Debug**, **Fault Injection** và tiến trình Debug 4 bước.

---

## 2. Tiết 1 — Các yếu tố kiến trúc & Phân loại vi mạch (`tr.2–16`)

### 2.1. Ba loại yếu tố cấu thành kiến trúc hệ thống (`tr.3–7`) ★

Các yếu tố cơ bản thường gặp trong kiến trúc gồm: `Class`, `Layer`, `Kernel`, `Client/Server`, `Process`, `Memory` (`tr.3`). Ở mức khái quát, chúng được nhóm thành **3 loại**:

| Loại yếu tố | Định nghĩa ngắn | Ví dụ điển hình |
| :--- | :--- | :--- |
| **Module** (`tr.4–5`) | Đơn vị hạ tầng cơ bản (cả phần cứng lẫn phần mềm) mà hệ thống cần để chạy đúng | Chip vi điều khiển, tệp mã nguồn, thư viện driver |
| **Component & Connector** (`tr.4, 6`) | Các thành phần thực thi (*component*) nối với nhau qua kênh liên lạc (*connector*) | Bộ xử lý / tiến trình / JVM ↔ Bus / *Message passing* |
| **Allocation** (`tr.4, 7`) | Sự **phân bổ / ánh xạ** các khối phần mềm xuống phần cứng hoặc ngoại vi cụ thể | Task điều khiển động cơ chạy trên MCU lõi ARM, dùng timer/PWM phần cứng |

### 2.2. Năm thành phần cơ sở của board nhúng & Kiến trúc phân lớp (`tr.8–10`)

- **5 thành phần cơ sở (`tr.8`):** `CPU`, `Bộ nhớ` (*Memory*), `Bus hệ thống` (*System Bus*), `Thiết bị vào` (*Input*), `Thiết bị ra` (*Output*).
- **Kiến trúc phân lớp (`tr.9`):**
  1. **Hardware Layer** *(bắt buộc)* — phần cứng nền tảng.
  2. **System Software Layer** *(tùy chọn)* — trình điều khiển, bootloader, RTOS/OS.
  3. **Application Software Layer** *(tùy chọn)* — logic ứng dụng.
- **Bo mạch tham chiếu (*Reference Boards*, `tr.10`):** Nhà sản xuất chip cung cấp sẵn thiết kế chuẩn để kỹ sư tham khảo. Ví dụ trong slide: `AMD x86 (Geode)`, `Net Silicon ARM7`, `Ampro MIPS`, `Ampro PowerPC`.

### 2.3. Mức độ tích hợp và đóng gói vi mạch (IC) (`tr.11–15`) ★

- **Phân loại IC theo mức độ tích hợp (`tr.12–13`):**
  - *Giai đoạn đầu (`tr.12`):* **SSI** (~10 linh kiện/cổng) → **MSI** (~100) → **LSI** (~1.000).
  - *Hiện đại (`tr.13`):* **LSI** (~1.000) → **VLSI** (~10.000) → **ULSI** (~100.000+).
- **4 dạng đóng gói IC phổ biến (`tr.14`):**

| Dạng đóng gói | Đặc điểm nhận dạng | Gắn mạch |
| :--- | :--- | :--- |
| **SIP** (*Single Inline Package*) | 1 hàng chân duy nhất | Xuyên lỗ (hoặc cắm đế) |
| **DIP** (*Dual Inline Package*) | 2 hàng chân song song | Xuyên lỗ |
| **Flat pack** | Chân dẹt ở 2 cạnh | Gắn bề mặt (SMD) |
| **QFN** (*Quad Flat No-leads*) | Chân dẹt ở 4 cạnh, không có chân lộ ra ngoài | Gắn bề mặt (SMD), gọn nhẹ |

- **Case study năng lượng cực thấp (`tr.15`):** Bo mạch `TI MSP430 Experimenter's Board`.

---

## 3. Tiết 2 — Kiến trúc Von Neumann, Harvard & Tổ chức bộ nhớ (`tr.17–32`)

### 3.1. ★ Von Neumann vs Harvard (`tr.18–21`) — *rất dễ thi*

![So sánh kiến trúc Von Neumann và Harvard](../hinh/c02_von_neumann_harvard.png)

*Cách đọc hình:* Hình A dùng chung một đường bus giữa CPU và bộ nhớ duy nhất nên lệnh và dữ liệu phải tranh nhau băng thông. Hình B tách hai bus riêng biệt cho bộ nhớ lệnh và bộ nhớ dữ liệu nên hai thao tác diễn ra song song.

| Tiêu chí | Von Neumann (`tr.18–20`) | Harvard (`tr.18, 21`) |
| :--- | :--- | :--- |
| **Không gian bộ nhớ** | Code và Data **chung** một không gian địa chỉ | Code và Data **tách biệt** hai không gian nhớ |
| **Hệ thống bus** | **1 bus** dùng chung | **2 bus** tách biệt (bus lệnh & bus dữ liệu) |
| **Nút thắt cổ chai** | Có (*Von Neumann bottleneck*): không thể vừa nạp lệnh vừa đọc/ghi dữ liệu cùng lúc | Khắc phục được: nạp lệnh và truy xuất dữ liệu song song |
| **Ví dụ trong slide** | Máy tính đa dụng cổ điển | `Harvard Mark I` (và nhiều vi điều khiển/DSP) |

### 3.2. ★ Phân loại bộ nhớ chương trình (ROM) và bộ nhớ dữ liệu (RAM) (`tr.22–26`)

**Bộ nhớ không mất dữ liệu (ROM — *Non-volatile*):**

| Loại | Cách lập trình / xóa | Đặc điểm chính |
| :--- | :--- | :--- |
| **PROM** (`tr.22`) | Nạp **một lần** (*one-time programmable*) | Không xóa để nạp lại được |
| **EPROM** (`tr.22`) | Xóa bằng **tia UV** qua cửa sổ thạch anh | Phải tháo/chiếu tia cực tím để xóa toàn bộ |
| **EEPROM** (`tr.23`) | Xóa **từng byte** bằng điện | Linh hoạt cho dữ liệu cấu hình nhỏ, ghi chậm hơn |
| **Flash** (`tr.23`) | Xóa theo **Sector / Block** bằng điện | Nhanh hơn EEPROM, mật độ cao, dùng phổ biến lưu firmware |

**Bộ nhớ dữ liệu (RAM — *Volatile*, mất dữ liệu khi cúp điện):**

| Tiêu chí | DRAM (*Dynamic RAM*, `tr.24–26`) | SRAM (*Static RAM*, `tr.26`) |
| :--- | :--- | :--- |
| **Cấu tạo 1 ô nhớ** | **1 transistor + 1 tụ điện** (1T1C) | Mạch **Flip-Flop gồm 6 transistor** (6T) |
| **Cần làm tươi (*Refresh*)?** | **Có** — vì tụ điện bị rò rỉ điện tích theo chu kỳ (`Write → Leak → Refresh → Read`, `tr.25`) | **Không** — giữ trạng thái chừng nào còn cấp nguồn |
| **Tốc độ & mật độ** | Chậm hơn, nhỏ gọn hơn, giá rẻ hơn | Nhanh hơn, chiếm diện tích lớn hơn, đắt hơn |

### 3.3. Không gian bộ nhớ (Memory Map) & Ba trục Bus (`tr.27–31`)

- **Memory Map (`tr.27–28`):** Minh họa trên `ARM Cortex-M3` (Lee & Seshia, Hình 9.1, tr.244):
  - `0x00000000 – 0x1FFFFFFF` (0,5 GB): bộ nhớ chương trình (*Flash*).
  - `0x20000000 – 0x3FFFFFFF` (0,5 GB): bộ nhớ dữ liệu (*SRAM*).
  - `0x40000000 – 0x5FFFFFFF` (0,5 GB): ngoại vi (*memory-mapped registers*).
  - `0x60000000 – 0x9FFFFFFF` (1,0 GB): bộ nhớ dữ liệu ngoài (*DRAM*).
  - `0xA0000000 – 0xDFFFFFFF` (1,0 GB): thiết bị ngoài (*memory-mapped*).
  - `0xE0000000 – 0xFFFFFFFF` (0,5 GB): *private peripheral bus* & ngoại vi hệ thống.
  - *Lưu ý vùng phân lô (`tr.28`):* Các vùng phải **tách biệt rõ ràng** để tránh xung đột địa chỉ; nếu **chồng lấn (*overlapped*)** có thể gây xung đột truy cập. *(Xem thêm Memory Map cụ thể của STM32F407 tại **Chương 4, mục 2.3**.)*
- **Cấu trúc 3 trục Bus cơ bản (`tr.29–31`):** *(Xem thêm hình phần A bên dưới)*
  - **Address Bus (`tr.30`):** Truyền địa chỉ tham chiếu bộ nhớ, **1 chiều** (chỉ từ CPU phát ra). Với $N$ bit địa chỉ, CPU quản lý tối đa:
    $$\text{Số ô nhớ} = 2^N$$
  - **Data Bus (`tr.31`):** Truyền dữ liệu, **2 chiều**, độ rộng phổ biến `8 / 16 / 32-bit`.
  - **Control Bus (`tr.31`):** Truyền các tín hiệu điều khiển dạng xung như `Read`, `Write`, `Interrupt`.

---

## 4. Tiết 3 — Kiến trúc giao tiếp ngoại vi I/O & Cô lập điện (`tr.33–48`)

### 4.1. Serial I/O vs Parallel I/O (`tr.34–40`)

| Đặc điểm | Serial I/O (Nối tiếp) | Parallel I/O (Song song) |
| :--- | :--- | :--- |
| **Số dây dữ liệu** (`tr.35`) | Ít (1 dây/đường truyền chuỗi bit nối tiếp) | Nhiều dây (các bit truyền đồng thời) |
| **Ưu điểm** (`tr.38`) | Truyền xa, ít dây, dễ nối mạng & hỗ trợ cắm nóng (*hot plug*) | Thông lượng tức thời cao ở cự ly ngắn |
| **Ví dụ / minh họa** | UART, SPI, I²C *(xem chi tiết **Chương 8**)* | IC `Intel D8255 PPI` (`tr.40`) |

- **3 chế độ của truyền thông nối tiếp (`tr.37`):**
  1. **Simplex:** truyền **1 chiều** duy nhất.
  2. **Half-duplex:** truyền **2 chiều nhưng luân phiên** (không đồng thời).
  3. **Full-duplex:** truyền **2 chiều đồng thời**.

### 4.2. Điều chế độ rộng xung PWM & Kiến trúc chân GPIO (`tr.41–44`)

- **PWM (*Pulse Width Modulation*, `tr.41–42`):** Giải pháp để CPU số (chỉ xuất mức `0 V` hoặc `V_DD`) điều khiển mượt độ sáng LED hoặc tốc độ động cơ bằng cách băm xung liên tục ở tần số cao:
  - **Period ($T$):** Chu kỳ lặp lại của xung.
  - **Pulse Width ($T_{\text{on}}$):** Độ rộng mức cao (thời gian bật).
  - **Duty Cycle ($D$):** Tỷ lệ phần trăm mức cao trên tổng chu kỳ:
    $$D = \frac{T_{\text{on}}}{T} \times 100\%$$
  *(Xem thêm cách tính bộ đếm Timer/PWM và ví dụ STM32 tại **Chương 4**.)*
- **GPIO (*General Purpose I/O*, `tr.43–44`):**
  - *Input mode:* đọc mức điện áp `V_DD` (logic `1`) hoặc `GND` (logic `0`).
  - *Output mode:* xuất mức điện áp `V_DD` (`1`) hoặc `GND` (`0`).
  - *Khả năng cấp dòng (`tr.44`):* Slide minh họa mạch **open-collector** cho chân GPIO (Lee & Seshia, Hình 10.2, tr.266) — cần chú ý giới hạn dòng điện của chân vi điều khiển để không làm hỏng cổng.

### 4.3. Nhiễu điện & Cô lập điện bằng Opto-isolator (`tr.45–47`) ★

![Hệ thống 3 trục Bus và cô lập điện bằng Opto-isolator](../hinh/c02_bus_opto.png)

*Cách đọc hình:* Phần A tóm tắt hướng tín hiệu của 3 trục bus. Phần B cho thấy **Opto-isolator** ngăn cách về mặt điện giữa vùng áp thấp nhạy cảm (MCU/GPIO) và vùng công suất cao (động cơ, rơ-le) bằng đường truyền ánh sáng nội bộ.

- **Vấn đề (`tr.45`):** Thiết bị công suất (động cơ, rơ-le) tạo ra xung nhiễu điện áp rất lớn khi đóng/ngắt, có thể khiến CPU hoạt động sai hoặc **reset liên tục**.
- **Giải pháp (`tr.46–47`):** Dùng **Opto-isolator** (cách ly quang) gồm:
  - **LED hồng ngoại** (phía mạch vi xử lý — phát sáng khi có tín hiệu), và
  - **Phototransistor** (phía mạch công suất — thu sáng và đóng/ngắt tải).
  - Hai phía **không nối điện trực tiếp**, giúp bảo vệ vi xử lý khỏi nhiễu và điện áp ngược.

---

## 5. Tiết 4 — Kỹ thuật kiểm thử, gỡ lỗi (Test & Debug) (`tr.49–64`)

### 5.1. Phân biệt Testing vs Debugging & Đặc thù trong hệ thống nhúng (`tr.51–55`)

- **Testing (`tr.52–53`):** Hoạt động **tìm lỗi**, nên được thực hiện với **vai trò kiểm thử độc lập** (tách khỏi người viết code để tránh thiên kiến chủ quan).
- **Debugging (`tr.51–52`):** Hoạt động **dò tìm nguyên nhân và vá lỗi (bug)**. Slide nhấn mạnh *không có một phương pháp chính tắc nào trị bách bệnh*.
- **3 lý do khiến Debug trong hệ nhúng đặc biệt khó (`tr.54–55`):**
  1. Không có mối quan hệ trực tiếp rõ ràng giữa biểu hiện bên ngoài (màn hình chớp tắt) và nguyên nhân bên trong (tràn con trỏ bộ nhớ).
  2. Triệu chứng và nguyên nhân thường nằm ở **các module tách rời nhau**.
  3. **Heisenbug:** lỗi xảy ra có vẻ ngẫu nhiên, cực kỳ khó lặp lại để khoanh vùng (đặc biệt khi hành vi thay đổi dưới công cụ gỡ lỗi).

### 5.2. Thiết kế hướng tới Debug, Ép lỗi & Phân loại Bugs kinh điển (`tr.56–60`)

- **Design for Debug (`tr.56`):** Dự trù sẵn điểm kiểm tra (*Logs / Prints*) và viết *test cases* ngay từ lúc bắt đầu viết code.
- **Fault Injection (*Ép lỗi*, `tr.57`):** Chủ động tạo ra điều kiện bất thường (hết bộ nhớ, mất sóng, điện áp sụt...) để ép hệ thống lộ ra các bug hiếm gặp.
- **Phân loại 5 nhóm bug kinh điển (`tr.58–60`):**
  1. **Compile-time:** lỗi cú pháp do trình biên dịch phát hiện ngay.
  2. **Design:** chương trình chạy bình thường nhưng kết quả sai so với thiết kế.
  3. **Program Logic:** vòng lặp vô hạn, rẽ nhánh sai.
  4. **Memory:** con trỏ `NULL`, tràn mảng → dẫn tới sập hệ thống (*crash*).
  5. **Concurrency (Lỗi đồng thời):** ví dụ **Deadlock** — Tiến trình A giữ tài nguyên X chờ Y, trong khi Tiến trình B giữ Y chờ X (`tr.60`). *(Xem thêm 4 điều kiện deadlock tại **Chương 6**.)*

### 5.3. Tiến trình Debug 4 bước & Công cụ Debugger (`tr.61–63`) ★

![Tiến trình Debug 4 bước](../hinh/c02_debug_flow.png)

*Cách đọc hình:* Thực hiện tuần tự từ trái sang phải; không bỏ qua bước 4 (*regression test*) để đảm bảo bản vá không sinh thêm lỗi mới.

- **4 bước chuẩn (`tr.61`):** `1. Reproduce (tái hiện lỗi)` → `2. Cách ly module` → `3. So sánh & sửa code` → `4. Regression test (kiểm thử hồi quy)`.
- **Debugger vs IDE (`tr.62–63`):**
  - **Debugger:** hỗ trợ chạy từng bước lệnh (*step-by-step*), soi trực tiếp thanh ghi và biến trong chip.
  - **JTAG / SWD:** mạch nạp/gỡ lỗi phần cứng giao tiếp trực tiếp với chip nhúng.
  - **IDE:** phần mềm chạy trên máy tính giúp biên tập, biên dịch và điều khiển phiên gỡ lỗi.

---

## 6. Ví dụ tính toán nhanh (theo công thức Chương 2)

1. **Không gian địa chỉ từ Address Bus (`tr.30`):**
   - Một CPU có `Address Bus` rộng `24 bit`, mỗi ô nhớ 1 byte.
   - Số ô nhớ tối đa: $2^{24} = 16\,777\,216 \text{ byte} = 16 \text{ MiB}$.
   - Nếu là MCU 32-bit (`N = 32`): $2^{32} = 4 \text{ GiB}$ (khớp tổng dung lượng `0x00000000`–`0xFFFFFFFF` trên ARM Cortex-M3 ở `tr.27`).
2. **Duty Cycle của PWM (`tr.42`):**
   - Tín hiệu PWM có chu kỳ $T = 20\text{ ms}$ (tần số $f = 50\text{ Hz}$), độ rộng mức cao $T_{\text{on}} = 1{,}5\text{ ms}$ (xung điều khiển servo giữa).
   - $$D = \frac{1{,}5}{20} \times 100\% = 7{,}5\%$$

---

## 7. Lỗi hay nhầm

- **Nhầm giữa SRAM và DRAM:** *SRAM* (6T flip-flop) **không** cần làm tươi (*refresh*) và nhanh hơn; *DRAM* (1T1C) **cần** refresh định kỳ do rò rỉ điện tích tụ điện.
- **Nhầm cách xóa EEPROM và Flash:** *EEPROM* xóa theo **byte**; *Flash* xóa theo **sector/block** (nên nhanh hơn cho firmware).
- **Nhầm chiều Address Bus:** Address Bus luôn **1 chiều** từ CPU phát ra; Data Bus mới là **2 chiều**.
- **Nhầm Testing và Debugging:** Testing để **tìm lỗi** (nên độc lập với người viết code); Debugging để **tìm nguyên nhân và sửa lỗi**.
- **Nhầm JTAG/SWD là phần mềm:** JTAG/SWD là giao diện/mạch nạp–gỡ lỗi **phần cứng**, còn IDE là phần mềm trên máy tính.

---

## 8. Tóm tắt công thức

| Công thức | Ý nghĩa | Tham chiếu |
| :--- | :--- | :---: |
| $\text{Số ô nhớ} = 2^N$ | Dung lượng không gian địa chỉ với $N$ bit Address Bus | `tr.30` |
| $D = \dfrac{T_{\text{on}}}{T} \times 100\%$ | Hệ số công tác (*Duty Cycle*) của tín hiệu PWM | `tr.42` |
| $f = \dfrac{1}{T}$ | Tần số xung PWM từ chu kỳ $T$ | `tr.42` |

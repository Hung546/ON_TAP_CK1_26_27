# Nhóm 2: Giao tiếp và Máy trạng thái *(Chuyên đề 5–6)*

> **Nguồn duy nhất:** `CE224_On_tap.docx` (V5, Chuyên đề 5–6) và phạm vi câu hỏi `CE224_De_A.docx` (câu 9–18) & `CE224_De_B.docx` (câu 9–17).

---

## Chuyên đề 5. Giao tiếp và thời gian truyền (`CE224_On_tap.docx`, tr. 10–11)

### 5.1. Ý tưởng cốt lõi ★
- **Tốc độ truyền (`bit/s` hay `baud`)** cho biết số bit đi trên dây trong 1 giây — *đừng đổi nhầm `bit/s` thành `byte/s`!*
- **UART 8N1:** mỗi byte chiếm **`10 bit`** trên dây (`1 start + 8 data + 1 stop`).
- **SPI:** song công toàn phần (*full-duplex*) — truyền đồng thời `1 bit` mỗi chiều trên cùng `1` xung clock → **`8 clock/byte`** (*không nhân đôi số clock khi gửi & nhận đồng thời!*).
- **I2C:** `8 bit` dữ liệu + **`1 bit ACK/NACK`** ở xung clock thứ 9 → **`9 clock/byte`**. Nếu đề chưa yêu cầu cộng `START/STOP` hay kéo dài xung (*clock stretching*), không tự cộng.

![So sánh khung truyền UART, SPI và I2C](../hinh/docx_cd05_giao_tiep.png)

*Cách đọc hình:* Đếm chính xác số bit/xung **thực sự xuất hiện trên dây** cho từng giao thức trước khi chia cho tốc độ.

### 5.2. Công thức
$$t_{\text{transmit}} = \frac{\text{bits\_on\_wire}}{\text{bit\_rate}} \qquad \text{hoặc} \qquad t_{\text{transmit}} = \frac{\text{bytes}}{\text{byte\_rate hữu ích}}$$
$$\text{UART 8N1: } \text{bits} = 10 \times \text{bytes} \qquad \text{SPI: } 8\text{ clock/byte} \qquad \text{I2C: } 9\text{ clock/byte}$$
$$\text{Tỷ lệ byte hữu ích} = \frac{\text{payload}}{\text{payload} + \text{header}}$$

- **Trong đó:**
  - $t_{\text{transmit}}$ *(s, ms hoặc µs)*: thời gian truyền xong bản tin trên dây.
  - $\text{bits\_on\_wire}$ *(bit)*: tổng số bit thực tế xuất hiện trên đường truyền (gồm cả bit start/stop/ACK nếu giao thức có).
  - $\text{bit\_rate}$ *(bit/s hay baud)*: tốc độ truyền theo **bit mỗi giây** (hoặc tần số xung clock `Hz` với SPI/I2C).
  - $\text{bytes}$ *(byte)*: số byte dữ liệu trong bản tin cần gửi.
  - $\text{byte\_rate hữu ích}$ *(byte/s)*: tốc độ truyền ròng theo byte mỗi giây (dùng trực tiếp, **không** nhân thêm 10 bit/byte).
  - $\text{payload}$ *(byte)*: số byte dữ liệu thực sự mang thông tin đo/điều khiển.
  - $\text{header}$ *(byte)*: số byte tiêu đề / thông tin phụ kèm theo gói tin.

### 5.3. Ví dụ giải theo bước
- **Đề bài:** Cần truyền bản tin `24 byte` qua **UART 8N1** ở tốc độ `38 400 bit/s`, và so sánh với truyền `24 byte` qua **SPI** ở xung clock `1 MHz` (vừa gửi vừa nhận đồng thời).
  **Yêu cầu:** Tính thời gian truyền của UART 8N1 và số xung clock / thời gian truyền của SPI.
- **Lời giải:**
  - **UART 8N1:** `24 byte` × `10 bit/byte` = `240 bit` → $t = 240 / 38400 = 0{,}00625\text{ s} = \mathbf{6{,}25\text{ ms}}$.
  - **SPI:** `24 byte` × `8 clock/byte` = `192 clock` → $t = 192 / 10^6 = \mathbf{192\ \mu\text{s}}$. *(Vì gửi & nhận diễn ra cùng lúc trên 2 dây riêng nên không nhân đôi số clock!)*

### 5.4. Tự luyện & đáp số
- **Đề:** I2C gửi `1` byte địa chỉ + `1` byte chọn thanh ghi + `2` byte dữ liệu; mỗi byte có ACK. Ở `100 kHz`, tính thời gian SCL (chưa tính START/STOP).
- **Hiểu yêu cầu đề:**
  - *Thời gian SCL*: tổng thời gian để đồng hồ `SCL` phát **đủ số xung clock** đẩy hết các byte **và cả bit ACK đi kèm mỗi byte** ra đường dây.
- **Đáp số:** Tổng `4 byte` × `9 clock/byte` = **`36 clock`** → $t = 36 / 100\,000 = \mathbf{360\ \mu\text{s}}$.

### 5.5. Bảng tổng hợp các điểm hay thi *(từ Đề A & Đề B)* ★

| Chủ đề | Ý chốt cần nhớ | Tham chiếu |
| :--- | :--- | :---: |
| **SPI multi-slave** | `3` chip dùng chung SCLK/MOSI, không dùng bộ giải mã → cần **`3` đường CS riêng** | Đề A câu 9 |
| **SPI mode** | Lỗi sai cạnh lấy mẫu → kiểm tra cặp **`CPOL` (mức nghỉ clock) & `CPHA` (cạnh lấy mẫu/đổi dữ liệu)** | Đề A câu 15 |
| **SPI full-duplex** | Gửi & nhận đồng thời `3 byte` mỗi chiều → **`24` xung clock** (`3 × 8`) | Đề B câu 10 |
| **I2C trùng địa chỉ** | Hai cảm biến cố định cùng địa chỉ → tách bằng **bộ chuyển kênh I2C (I2C mux)** | Đề A câu 10 |
| **I2C bit thứ 9** | Dùng cho bên nhận phản hồi **`ACK` hoặc `NACK`** | Đề B câu 11 |
| **Chế độ truyền** | Hai đầu luân phiên phát trên cùng kênh → **bán song công (*half-duplex*)** | Đề B câu 12 |
| **Tốc độ `byte/s` vs `bit/s`** | `48 byte` ở `2400 byte/s` hữu ích → $48/2400 = \mathbf{20\text{ ms}}$ *(Cảnh báo: bảng giải thích gốc Đề A câu 11 ghi nhầm sang `bit/s`!)* | Đề A câu 11 |
| **Tỷ lệ hữu ích (payload)** | `36 byte` dữ liệu + `12 byte` tiêu đề = `48 byte` → $36/48 = \mathbf{75\%}$ | Đề B câu 15 |
| **Đồng bộ khung (framing)** | Nghe giữa luồng byte liên tục → dùng **dấu đầu khung riêng có cơ chế thoát ký tự (*byte stuffing/escape*)** | Đề B câu 13 |
| **CRC** | Phát hiện khung không vượt qua kiểm tra toàn vẹn; bản thân CRC **không** tự chỉ ra vị trí bit lỗi hay mã hóa dữ liệu | Đề A câu 13 |
| **Phân xử bus độc quyền** | Bus phục vụ A (`12 µs`) rồi B (`9 µs`); B chờ ngay khi A bắt đầu → xong sau $12 + 9 = \mathbf{21\ \mu\text{s}}$ | Đề A câu 14 |
| **DMA & double buffering** | DMA ghi 1 vùng, CPU xử lý vùng kia → **dùng 2 vùng nhớ đổi vai** khi hoàn tất | Đề A câu 12 |
| **Cache–DMA coherency** | DMA vừa ghi xong vào RAM, cache cũ còn hợp lệ → **vô hiệu hóa (*invalidate*) dòng cache cũ** trước khi CPU đọc | Đề B câu 14 |

---

## Chuyên đề 6. Máy trạng thái (FSM) và sự kiện (`CE224_On_tap.docx`, tr. 12–13)

### 6.1. Ý tưởng cốt lõi ★
- Một **FSM** ghi nhớ **lịch sử cần thiết**, không chỉ phụ thuộc mức đầu vào tức thời (ví dụ máy bán vé: chỉ in vé khi *đã trả tiền*, Đề A câu 16).
- Mỗi cung chuyển trạng thái cần ghi rõ **sự kiện / điều kiện kích hoạt**.
- Cần xác định rõ: **(1)** trạng thái ban đầu, **(2)** hành động khi vào/ở trạng thái, **(3)** quy tắc cho **sự kiện không hợp lệ** (không có cung → giữ nguyên hoặc theo quy ước), **(4)** ưu tiên nếu **hai sự kiện đến cùng lúc**.
- Nút nhấn vật lý có dội (*bounce*) phải **lọc dội / phát hiện cạnh** trước khi phát sự kiện cho FSM.

![Sơ đồ máy trạng thái Chờ — Đang chạy — Hoàn tất](../hinh/docx_cd06_fsm.png)

*Cách đọc hình:* Chỉ đi theo đúng **1 trạng thái hiện tại** tại mỗi thời điểm; kiểm tra xem sự kiện có cung đi ra từ trạng thái đó hay không.

### 6.2. Công thức
$$\text{state}_{\text{next}} = \delta(\text{state},\ \text{event})$$

- **Trong đó:**
  - $\text{state}$: trạng thái **hiện tại** mà máy đang lưu.
  - $\text{event}$: sự kiện / tín hiệu đầu vào kích hoạt (vd. nhấn nút, hết giờ, hủy).
  - $\delta$: hàm / quy tắc **chuyển trạng thái** (tương ứng các mũi tên trên sơ đồ FSM).
  - $\text{state}_{\text{next}}$: trạng thái **tiếp theo** sau khi xử lý sự kiện.
  - *(Với FSM vòng hoặc bộ đệm vòng kích thước $M$ ô đánh số $0..M-1$):* $\text{idx}_{\text{mới}} = (\text{idx}_{\text{cũ}} + k) \bmod M$, trong đó $k$ là số xung / số lần ghi thêm.

### 6.3. Ví dụ giải theo bước
- **Đề bài:** Một máy có 3 trạng thái `Chờ → Đang chạy → Hoàn tất` (ban đầu ở `Chờ`, đèn tắt).
  **Yêu cầu:** Xác định trạng thái kế tiếp và trạng thái đèn khi nhận lần lượt các sự kiện: `Bắt đầu`, `Bắt đầu` lần nữa, `Hết giờ`, `Xác nhận`.
- **Lời giải:**
  - Từ `Chờ` nhận `Bắt đầu` → sang `Đang chạy`, **bật đèn**.
  - Đang ở `Đang chạy` mà nhận `Bắt đầu` lần nữa (không có cung đi ra) → **giữ nguyên** `Đang chạy`, đèn vẫn sáng.
  - Nhận `Hết giờ` → sang `Hoàn tất`, **đèn nháy**.
  - Nhận `Xác nhận` → về `Chờ`, **tắt đèn**.

### 6.4. Tự luyện & đáp số
- **Đề:** Thêm cung `Hủy` từ `Đang chạy` về `Chờ`, **ưu tiên hơn `Hết giờ`**. Sau `Bắt đầu`, cả `Hủy` và `Hết giờ` cùng đến — nêu trạng thái và đầu ra.
- **Đáp số:** `Chờ → Bắt đầu → Đang chạy`. Khi `Hủy` và `Hết giờ` cùng đến, `Hủy` được ưu tiên nên **về `Chờ` và đèn tắt**.

### 6.5. Các bài toán vòng / hàng đợi kèm theo *(từ Đề A & Đề B)* ★
- **FSM vòng (Đề B câu 16):** `X → Y → Z → X`. Bắt đầu ở `Y`, sau `5` xung: `Y(0) → Z(1) → X(2) → Y(3) → Z(4) → X(5)` → **`X`**. *(Mẹo: đánh số `X=0, Y=1, Z=2` → $(1 + 5) \bmod 3 = 0 \Rightarrow \mathbf{X}$.)*
- **Hàng đợi FIFO (Đề A câu 18):** FIFO chứa `[P, Q, R]` (cũ → mới). Lấy ra `2` lần (`P`, `Q`) còn `[R]`. Thêm `S` → `[R, S]`. Phần tử tiếp theo được lấy là **`R`**.
- **Bộ đệm vòng / ring buffer (Đề B câu 17):** `8` ô đánh số `0–7`, chỉ số ghi đang là `6`. Sau `5` lần ghi: $(6 + 5) \bmod 8 = 11 \bmod 8 = \mathbf{3}$.

---

## Tóm tắt công thức Nhóm 2

| Đại lượng | Công thức | Lưu ý |
| :--- | :--- | :--- |
| Thời gian truyền bit | $t = \text{bits\_on\_wire} / \text{bit\_rate}$ | UART 8N1 = `10`, SPI = `8`, I2C = `9` clock/byte |
| Thời gian truyền `byte/s` | $t = \text{bytes} / \text{byte\_rate}$ | Đọc kỹ đơn vị `byte/s` vs `bit/s`! |
| Tỷ lệ hữu ích (payload) | $\text{payload} / (\text{payload} + \text{header})$ | Đổi ra `%` |
| Chỉ số bộ đệm vòng / FSM vòng | $(idx + k) \bmod M$ | Kiểm tra đánh số từ `0` |

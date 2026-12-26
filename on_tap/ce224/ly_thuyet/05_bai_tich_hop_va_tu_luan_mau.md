# Bài Tích Hợp, Tự Luận Mẫu (Đề A & B) & Tra Cứu Nhanh

> **Nguồn:** `CE224_On_tap.docx` (V5, tr. 26–29) và `CE224_De_tham_khao_A_B.docx` (chuẩn chấm 2,50 điểm).
> **Cấu trúc câu tự luận trong đề thi (2,50 điểm / 75 phút):**
> - **Ý a) Sơ đồ khối** — **`1,00 điểm`** *(4 ý × 0,25 đ)*
> - **Ý b) Tính toán** — **`1,00 điểm`** *(4 bước × 0,25 đ — viết công thức, đổi đơn vị, kết luận)*
> - **Ý c) Kiểm chứng / chọn tham số biên** — **`0,50 điểm`** *(2 ý × 0,25 đ — ghi rõ kết quả mong đợi)*

---

## 0. Hướng dẫn vẽ sơ đồ khối tự luận (quy trình lấy trọn 1,00 điểm)

Chỉ cần **5 bước ngắn** theo đúng rubric `4 × 0,25 đ`:

1. **Vẽ ô chữ nhật theo đúng luồng trái → phải:** `Đầu vào → Xử lý/Đệm → Đầu ra` (nối bằng mũi tên **1 chiều** thể hiện chiều dữ liệu/tín hiệu).
2. **Ghi tên giao tiếp trên mũi tên hoặc thành ô riêng:** `ADC` (tín hiệu analog), `GPIO` (mức logic/nút nhấn), `SPI` / `I2C` / `UART 8N1` (truyền nối tiếp), `PWM` (điều khiển tải).
3. **Ghi rõ vị trí tài nguyên bên trong ô:**
   - Bộ đệm → ghi **`FIFO (trong RAM)`** *(đặt **sau** MCU, **trước** bộ ghi/thẻ nhớ hoặc module truyền)*.
   - Bộ đếm xung → ghi **`Counter phần cứng (trong MCU)`** *(không vẽ nhầm thành polling GPIO)*.
   - Nguồn tải công suất (đèn 12 V, động cơ) → tách **`driver / tầng công suất`** riêng khỏi chân logic MCU.
4. **Đặt `Timer` làm nhánh điều khiển từ dưới/bên cạnh trỏ vào `MCU`**, ghi rõ chu kỳ chụp (vd: `Timer 200 ms: chụp/xóa nguyên tử`) — **tuyệt đối KHÔNG đặt Timer nối tiếp trên đường xung đầu dò**.
5. **Viết 1–2 câu chú thích dưới hình** nêu cơ chế khi bận/khi chụp (vd: *"Khi thẻ bận, MCU vẫn ghi mẫu vào FIFO; khi thẻ sẵn sàng, bộ ghi rút dữ liệu từ FIFO ra thẻ."*).

### 4 mẫu khung vẽ nhanh phủ kín mọi dạng tự luận CE224

| Dạng bài | Khung sơ đồ chuẩn (vẽ nhanh trong 2 phút) |
| :--- | :--- |
| **1. Ghi mẫu khi thẻ/Flash bận** *(Đề A, Đề luyện 03)* | `Cảm biến` → *(SPI/ADC)* → `MCU` → `FIFO (trong RAM)` → `Bộ ghi` → `Thẻ nhớ / Flash` |
| **2. Đếm xung & gửi định kỳ** *(Đề B, Băng tải, Đề luyện 01)* | `Đầu dò xung` → `Counter phần cứng (trong MCU)` → `UART 8N1` → `Bảng hiển thị` + nhánh **`Timer T`** trỏ vào `MCU` |
| **3. Nút IoT mất mạng & pin** *(Đề luyện 02)* | `Cảm biến` → *(SPI/I2C/ADC)* → `MCU` → `Buffer (trong RAM)` → `Module mạng / Gateway` → `Máy chủ` + khối **`Pin`** cấp nguồn chung |
| **4. Lấy mẫu, FSM & điều khiển tải** *(CĐ 1, Đề luyện 04)* | `Cảm biến / Nút nhấn` → *(điều hòa áp / chống dội / ADC)* → `MCU (FSM)` → `PWM` → `Driver (nguồn 12 V riêng)` → `Tải` *(có thể thêm nhánh `UART` báo trạng thái)* |

### 4 lỗi vẽ hay bị trừ điểm
- Thiếu **chiều mũi tên** hoặc mũi tên ngược chiều dữ liệu (`-0,25 đ`).
- Đặt **`Timer` nối tiếp** trên đường xung đầu dò thay vì trỏ vào điều khiển chụp ở MCU (`-0,25 đ`).
- Ghi mỗi chữ `FIFO` hoặc `Buffer` mà **không ghi `trong RAM`** hoặc đặt sai vị trí (`-0,25 đ`).
- Thiếu **tên giao tiếp** (`SPI`, `UART 8N1`, `ADC`, `PWM` + `driver`) (`-0,25 đ`).

---

## 1. Bài tích hợp · Bộ đếm sản phẩm trên băng tải (`CE224_On_tap.docx`, tr. 26–27)

**Đề bài:** Đầu dò tạo xung mức cao **`0,8 ms`** cho mỗi sản phẩm, tối đa **`60` sản phẩm/s**. MCU đọc GPIO mỗi **`2 ms`**. Cứ **`0,5 s`**, gửi số đếm của khoảng vừa qua trong bản tin **`12 byte`** qua **UART 8N1** ở **`9600 bit/s`**. Bỏ qua phụ phí. *(Giả thiết: chụp nguyên tử, không tràn quá 1 vòng giữa 2 lần chụp, UART 8N1 = 10 bit/byte.)*

![Chụp cạnh timer cho bài tích hợp](../hinh/docx_cd03_timer.png)

### Lời giải chuẩn có đối chiếu biên
- **a) Polling GPIO mỗi `2 ms` có đảm bảo đếm đủ xung `0,8 ms` không?**
  - **KHÔNG bảo đảm.** Ví dụ minh họa: xung bắt đầu ngay sau lần đọc ở `0 ms` (vd. `0,01 ms`) và kết thúc ở `0,81 ms`. Lần đọc kế tiếp tại `2 ms` thấy mức thấp → **cả hai lần đọc đều bỏ qua xung**.
- **b) Sơ đồ thay thế bằng bộ đếm phần cứng & cách lấy mẫu ranh giới:**
  - `đầu dò → bộ đếm cạnh lên phần cứng (trong MCU) → chụp số đếm theo timer mỗi 0,5 s → xử lý → UART`.
  - **Chụp giá trị tích lũy nguyên tử**; số đếm của khoảng bằng **hiệu hai ảnh chụp theo modulo** `(count_mới - count_cũ) mod M`. **Không xóa** bộ đếm trong lúc xung đang đến.
- **c) Số bit tối thiểu, thời gian UART & % đường truyền bận:**
  - *Hiểu yêu cầu:*
    - **số bit tối thiểu** = cần ít nhất bao nhiêu bit nhị phân để đánh số đủ mọi giá trị đếm `0..30` (31 số).
    - **% đường truyền bận** = trong `0,5 s`, dây UART phải chạy truyền hết bao nhiêu phần trăm thời gian.
  - Đếm `0..30` có `31` giá trị → cần $\lceil \log_2(31) \rceil = \mathbf{5\text{ bit}}$.
  - UART 8N1: $12 \times 10 = 120\text{ bit}$ → $t = 120 / 9600 = 0{,}0125\text{ s} = \mathbf{12{,}5\text{ ms}}$.
  - Tỷ lệ bận: $12{,}5 / 500 = 0{,}025 = \mathbf{2{,}5\%}$.
- **d) Hai ca kiểm thử phát hiện đếm thiếu / gán nhầm khoảng:**
  - **Ca 1:** Tạo đúng `30` xung trong `1` khoảng → mong đợi số đếm **`30`**.
  - **Ca 2:** Đặt `2` xung sát hai phía ranh giới `0,5 s` → mong đợi mỗi khoảng nhận đúng **`1` xung**; so sánh cả **tổng** lẫn **số theo từng khoảng** để bắt lỗi mất hoặc lặp.

---

## 2. Tự luận mẫu Đề tham khảo A · FIFO khi thẻ nhớ bận (`2,50 điểm`)

**Dữ kiện:** Cảm biến **SPI** tạo **`400` mẫu/s**, mỗi mẫu **`2 byte`**. FIFO trong **RAM** ban đầu **rỗng**, chứa **`256 byte`** hữu ích. Thẻ nhớ bận đúng **`250 ms`**. Tốc độ đều, bỏ qua phụ phí.

### a) Sơ đồ khối (`1,00 điểm`)
![Sơ đồ luồng ghi mẫu khi thẻ nhớ tạm bận](../hinh/docx_de_a_fifo.png)

`Cảm biến → SPI → MCU → FIFO trong RAM → bộ ghi → thẻ nhớ`.
- *Rubric:* Đầu vào/cảm biến & SPI (`0,25`) · MCU nhận mẫu (`0,25`) · FIFO ghi rõ trong RAM, sau MCU và trước bộ ghi/thẻ (`0,25`) · Chiều mũi tên đúng, nêu FIFO đệm khi thẻ bận (`0,25`).

### b) Tính toán (`1,00 điểm`)
- *Hiểu yêu cầu:*
  - **số byte tích lại** = lượng dữ liệu bị dồn trong `250 ms` thẻ bận.
  - **chỗ trống còn lại** = FIFO còn nhét thêm được bao nhiêu byte nữa.
  - **thời gian bận tối đa ($t_{\text{đầy}}$)** = nếu FIFO rỗng và thẻ cứ bận mãi thì sau bao lâu đầy cứng.
$$R = 400 \times 2 = \mathbf{800\text{ byte/s}} \quad (0{,}25)$$
$$250\text{ ms} = 0{,}250\text{ s} \Rightarrow N = 400 \times 0{,}250 = \mathbf{100\text{ mẫu}} \Rightarrow B = 100 \times 2 = \mathbf{200\text{ byte}} \quad (0{,}25)$$
$$B_{\text{trống}} = 256 - 200 = \mathbf{56\text{ byte}} \quad (0{,}25)$$
$$t_{\text{đầy}} = \frac{256}{800} = 0{,}320\text{ s} = \mathbf{320\text{ ms}} \quad (\text{khi FIFO ban đầu rỗng}) \quad (0{,}25)$$

### c) Hai thử nghiệm sát biên (`0,50 điểm`)
- **Thử 1 (đúng sức chứa):** Giữ thẻ bận, đưa vào đúng **`128` mẫu** (`128 × 2 = 256 byte`). Kết quả mong đợi: FIFO vừa đầy, giữ đủ `128` mẫu, chưa mất mẫu (`0,25`).
- **Thử 2 (vượt 1 mẫu):** Đưa tiếp **mẫu thứ `129`** trước khi FIFO được giải phóng. Theo chính sách bỏ mẫu mới: mẫu `129` bị bỏ, `128` mẫu cũ còn nguyên, ghi nhận cờ `overflow/drop` nếu có (`0,25`).

---

## 3. Tự luận mẫu Đề tham khảo B · Bộ đếm phần cứng và UART (`2,50 điểm`)

**Dữ kiện:** Mỗi người qua cổng tạo `1` xung sạch. **Counter phần cứng** trong MCU được đọc & xóa nguyên tử mỗi **`200 ms`**. Sau đó gửi bản tin **`6 byte`** qua **UART 8N1** ở **`1200 bit/s`** đến bảng hiển thị. Bỏ qua xử lý. **Hạn chót `240 ms`**.

### a) Sơ đồ khối (`1,00 điểm`)
![Sơ đồ đếm xung và gửi số đếm định kỳ](../hinh/docx_de_b_counter_uart.png)

`Đầu dò → counter phần cứng (trong MCU) → UART 8N1 → bảng hiển thị`.
**Timer `200 ms` kích hoạt MCU** đọc/xóa nguyên tử — *không đặt timer nối tiếp trên đường xung đầu dò!*
- *Rubric:* Đường xung vào counter (`0,25`) · Counter nằm trong MCU (`0,25`) · Timer 200 ms điều khiển đọc/xóa nguyên tử (`0,25`) · Đường bản tin MCU → UART → bảng hiển thị (`0,25`).

### b) Tính toán (`1,00 điểm`)
- *Hiểu yêu cầu:*
  - **thời gian gửi bản tin ($t_{\text{UART}}$)** = mất bao lâu để đẩy đủ `6 byte` (60 bit) ra dây UART.
  - **cận trên độ trễ** = thời gian lâu nhất từ lúc có 1 người đi qua (ngay sát sau lần chụp vừa xong) cho tới khi bảng hiển thị nhận xong số đếm.
$$\text{UART 8N1: } 10\text{ bit/byte} \Rightarrow 6 \times 10 = \mathbf{60\text{ bit}} \quad (0{,}25)$$
$$t_{\text{UART}} = \frac{60}{1200} = 0{,}050\text{ s} = \mathbf{50\text{ ms}} \quad (0{,}25)$$
$$\text{Cận trên trễ} = \text{chờ kỳ chụp gần } 200\text{ ms} + 50\text{ ms} = \mathbf{250\text{ ms}} \quad (0{,}25)$$
$$250\text{ ms} > 240\text{ ms} \Rightarrow \mathbf{\text{KHÔNG bảo đảm hạn}} \quad (0{,}25)$$

### c) Chọn chu kỳ mới & kiểm tra không chồng bản tin (`0,50 điểm`)
$$T + 50\text{ ms} \le 240\text{ ms} \Rightarrow T \le \mathbf{190\text{ ms}}$$
$$\text{Không chồng bản tin: } T \ge \mathbf{50\text{ ms}}$$
- **Ví dụ chọn $T = 150\text{ ms}$:** cận trễ mới $= 150 + 50 = \mathbf{200\text{ ms}} < 240\text{ ms}$ (`0,25`); truyền xong sau `50 ms`, còn dư **`100 ms`** trước lần gửi kế tiếp nên không chồng nhau (`0,25`). *(Mọi $T \in [50;\ 190]\text{ ms}$ đều hợp lệ nếu chứng minh đủ 2 bất đẳng thức.)*

---

## 4. Lưu ý lỗi in trong bảng giải thích gốc (`CE224_De_A.docx` & `CE224_De_B.docx`)

Khi rà soát chéo toàn bộ **60 câu trắc nghiệm gốc** bằng Python, **tất cả 60 chữ cái trong bảng đáp án đều chính xác**, nhưng có **5 dòng giải thích trong file `.docx` gốc bị diễn giải nhầm**:

| Đề / Câu | Đáp án đúng | Nội dung bảng giải thích gốc (bị nhầm) | Giải thích chuẩn |
| :---: | :---: | :--- | :--- |
| **Đề A · Câu 11** | **`C` (20 ms)** | Ghi nhầm `2400 bit/s`, `480 bit/2400 = 200 ms` | Đề cho **`2400 byte/s` hữu ích** → $48/2400 = 0{,}02\text{ s} = \mathbf{20\text{ ms}}$ |
| **Đề A · Câu 17** | **`C` (10 ms)** | Nói nhầm "các nhánh song song" | Phần chung `3 ms` + **đúng 1 nhánh** (`4` hoặc `7 ms`) → $3 + \max(4,7) = \mathbf{10\text{ ms}}$ |
| **Đề A · Câu 18** | **`C` (R)** | Nói nhầm "theo thứ tự phụ thuộc" | FIFO `[P,Q,R]`, lấy `2` (`P,Q`) còn `[R]`, thêm `S` → `[R,S]`, kế tiếp là **`R`** |
| **Đề A · Câu 23** | **`D` (Semaphore 2)** | Nói lẫn "token/bucket" | **Semaphore đếm** khởi tạo bằng `2` đại diện trực tiếp `2` bộ đệm rảnh |
| **Đề B · Câu 16** | **`B` (X)** | Nói nhầm "theo phụ thuộc" | FSM vòng `X→Y→Z→X`, bắt đầu `Y`, sau `5` xung: $(1+5)\bmod 3 = 0 \Rightarrow$ **`X`** |

---

## 5. Checklist tự soát 30 giây trước khi nộp bài

- [ ] Đã viết **công thức** trước khi thay số?
- [ ] Đã đổi **đơn vị** đồng nhất (`ms ↔ s`, `µs ↔ MHz`, `bit/s ↔ byte/s`, `mV ↔ V`, `giờ ↔ giây`)?
- [ ] Đã kiểm tra **cận biên** (`0..2^N-1`, `mod M`, đúng sức chứa `N` vs vượt `N+1`, đến ngay sau mốc lấy mẫu)?
- [ ] Sơ đồ khối có ghi rõ **chiều mũi tên**, **tên giao tiếp**, **vị trí bộ đệm/RAM**, và **không đặt nhầm timer nối tiếp trên đường xung**?

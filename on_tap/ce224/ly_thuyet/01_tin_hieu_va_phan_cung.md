# Nhóm 1: Tín hiệu và Phần cứng *(Chuyên đề 1–4)*

> **Nguồn duy nhất (theo dặn dò giảng viên):** `CE224_On_tap.docx` (V5, Chuyên đề 1–4) và phạm vi câu hỏi `CE224_De_A.docx` (câu 1–8) & `CE224_De_B.docx` (câu 1–8).
> **Cấu trúc đề thi mới:** **75 phút** · *Không sử dụng tài liệu, được dùng máy tính cầm tay* · **30 câu trắc nghiệm (7,5 đ, 0,25 đ/câu) + 1 câu tự luận (2,5 đ)**.
> **Cách viết:** Giải thích từ con số 0 cho người mới bắt đầu. **Hình khái niệm** nằm ở đầu mỗi chuyên đề (không trộn số bài tập); **hình minh họa đề bài** luôn nằm **ngay sau đề bài** để đọc đề xong nhìn xuống là thấy đúng số.

---

## Bản đồ chuyên đề Nhóm 1

| Chuyên đề | Nội dung cốt lõi | Đánh dấu |
| :---: | :--- | :---: |
| **1** | Từ yêu cầu đến sơ đồ khối · Flash/SRAM · chống dội · đọc bit GPIO · xung ngắn | Trọng tâm |
| **2** | ADC, bước lượng tử, mã số và dung lượng bộ nhớ | Trọng tâm |
| **3** | Timer, chu kỳ, tần số, duty cycle và tràn modulo | Có phần `[MỞ RỘNG]` |
| **4** | Cache ánh xạ trực tiếp, cục bộ thời gian/không gian, hit/miss và AMAT | Trọng tâm |

---

## Chuyên đề 1. Từ yêu cầu đến sơ đồ khối (`CE224_On_tap.docx`, tr. 2–3)

### 1.1. Ý tưởng cốt lõi *(cho người chưa biết gì về nhúng)* ★
Hãy coi một **hệ thống nhúng** giống như **cơ thể người**:
- **Cảm biến** = *Mắt / Tai* (nghe, nhìn thế giới bên ngoài).
- **MCU (vi điều khiển)** = *Bộ não* (nhận thông tin, suy nghĩ và ra lệnh).
- **Tải (đèn, còi, động cơ)** = *Tay / Chân* (thực hiện hành động).

Mọi bài thiết kế đều bắt đầu bằng **3 câu hỏi đơn giản**:
1. **Cần đo gì?** *(đầu vào)*
2. **Bộ não (MCU) phải quyết định gì?** *(xử lý)*
3. **Thiết bị cần làm gì?** *(đầu ra)*

| Thứ bạn nhận ở đầu vào | Hiểu đơn giản | Khối dùng trên MCU |
| :--- | :--- | :--- |
| **Điện áp thay đổi liên tục** *(vd 0,2 V → 2,8 V)* | Giống vặn núm chỉnh âm lượng (*analog*) | **ADC** |
| **Chỉ có 2 mức Tắt / Bật** *(0 V hoặc 3,3 V)* | Giống công tắc đèn (*logic 0 / 1*) | **GPIO** |
| **Chuỗi xung bật–tắt liên tiếp** | Giống tiếng "tích tắc" đếm sản phẩm | **Timer / Counter** |
| **Chuỗi chữ/số gửi qua dây** | Giống nhắn tin giữa 2 chip | **UART / SPI / I2C** |

![Đường tín hiệu và nguồn tải tách biệt](../hinh/docx_cd01_so_do_khoi.png)

*Cách đọc hình:* Tín hiệu đi một chiều từ trái sang phải. Vì chân MCU rất yếu (chỉ chịu áp/dòng nhỏ), **đèn 12 V / động cơ** phải được cấp **nguồn riêng qua tầng công suất (driver)**.

### 1.2. Công thức và quy tắc
$$\text{Đầu vào} \longrightarrow \text{Điều hòa tín hiệu / ADC} \longrightarrow \text{MCU} \longrightarrow \text{PWM / Driver} \longrightarrow \text{Tải}$$
$$\text{Dải áp cảm biến} \subset \text{Dải áp ADC (vd: } 0{,}2\text{–}2{,}8\text{ V} \subset 0\text{–}3{,}3\text{ V)}$$

- **Trong đó:**
  - *Điều hòa tín hiệu*: làm gọn điện áp cảm biến (vd dùng bộ chia áp để giảm `5 V` xuống dưới `3,3 V` kẻo cháy chân MCU).
  - *PWM*: cách MCU "băm" tín hiệu Bật/Tắt rất nhanh để chỉnh đèn sáng/mờ hoặc động cơ nhanh/chậm.
  - *Driver*: "công tắc điện tử" giúp tín hiệu yếu từ MCU đóng/cắt được nguồn tải mạnh (`12 V`).

### 1.3. Ví dụ giải theo bước
- **Đề bài:** Thiết kế hệ thống **đèn tự sáng hơn khi trời tối**. Biết cảm biến ánh sáng xuất ra `0,2–2,8 V` (còn cổng ADC của MCU nhận được `0–3,3 V`), và đèn dùng nguồn `12 V` riêng.
  **Yêu cầu:** Nối sơ đồ khối đúng, giải thích vai trò từng khối và nêu cách kiểm tra mạch hoạt động đúng.
- **Lời giải chậm:**
  1. **Kiểm tra an toàn điện áp trước:** `0,2–2,8 V` đã nằm gọn trong `0–3,3 V` nên **nối thẳng vào ADC được**, không cần giảm áp.
  2. **Chuỗi khối:** `Cảm biến ánh sáng → ADC → MCU (đổi số đo thành độ sáng PWM) → Driver (đóng/cắt nguồn 12 V) → Đèn`.
  3. **Cách kiểm tra:** Che cảm biến từ từ (trời tối dần) và theo dõi đồng thời 3 thứ: **số ADC – độ rộng xung duty – độ sáng đèn** đều thay đổi đúng chiều.

### 1.4. Tự luyện tương tự *(giải nhanh)*
- **Đề bài:** Một cảm biến khác xuất ra `0–5 V`. Người ta dùng mạch chia áp giảm xuống còn tỷ lệ `0,6` để đưa vào ADC (vừa `0–3 V`).
  **Yêu cầu:** Nêu thêm **2 điều kiện phần cứng** vẫn phải kiểm tra trước khi cắm vào MCU.
- **Giải nhanh:**
  - Kiểm tra **sai số điện trở** của mạch chia áp *(điện trở lệch làm áp vượt 3,3 V)*.
  - Kiểm tra **trở kháng nguồn** *(có kéo sụt áp khi ADC đọc không)*.
  - Kiểm tra **điện áp cực đại khi nguồn cấp bị dao động / tăng vọt**.

### 1.5. 5 kiến thức nền rất hay ra trắc nghiệm *(có hình cho người mới)* ★

**A. Lưu trữ khi tắt điện (Đề A câu 5):**
> *Đề gốc (Đề A câu 5):* "Cần giữ mã nhận dạng khi tháo pin, mỗi năm chỉ ghi một lần. Chọn nơi lưu nào?" → Đáp án: **`Flash`**.
- **SRAM / Cache / Thanh ghi CPU:** giống **bàn làm việc** — làm nhanh, nhưng **tắt điện (tháo pin) là mất sạch**.
- **Flash:** giống **sổ tay ghi chép** — **tắt điện vẫn còn**, rất hợp để lưu **mã nhận dạng (ID)** hay firmware (chỉ thỉnh thoảng mới ghi lại).

**B. Chống dội nút nhấn (Đề A câu 2) & Đọc bit GPIO (Đề B câu 3):**
> *Đề gốc (Đề A câu 2):* "Nút nhấn tạo nhiều cạnh trong 4 ms. Mỗi lần nhấn ổn định ít nhất 80 ms. Cách nào lọc được dội?" → Đáp án: **Chờ mức ổn định `8 ms` rồi ghi nhận một lần**.
> *Đề gốc (Đề B câu 3):* "Cổng GPIO có giá trị nhị phân `10110010`. Đánh số từ bit 0 ở bên phải. Những chân nào đang ở mức cao?" → Đáp án: **`1, 4, 5, 7`**.
- Khi bạn bấm 1 nút thật, lá kim loại bên trong bị **rung (nảy) vài mili-giây** nên tín hiệu nhảy `0–1–0–1` liên tục (*dội nút*). Cách chữa: **chờ qua lúc rung rồi mới đọc 1 lần** (chọn thời gian chờ nằm **giữa** *lúc dội* và *lúc bạn giữ tay*).
- Thanh ghi `8-bit` giống **8 bóng đèn xếp hàng**: **luôn đánh số từ PHẢI sang TRÁI bắt đầu bằng `bit 0`**. Ô nào là `1` thì chân đó đang **bật (mức CAO)**.

![Chống dội nút nhấn và cách đọc bit GPIO](../hinh/beginner_cd01_debounce_gpio.png)

*Chốt nhớ:*
- Nút dội `4 ms`, giữ tay ≥ `80 ms` → chờ ổn định **`8 ms`** (nằm giữa `4` và `80`).
- Giá trị GPIO `10110010` → đèn sáng (`1`) ở chân **`1, 4, 5, 7`**.

**C. Vì sao đọc định kỳ (`polling`) dễ bỏ sót xung ngắn? (Đề A câu 6):**
> *Đề gốc (Đề A câu 6):* "Một cảm biến chỉ phát xung dài 40 µs. Đọc chân mỗi 1 ms có rủi ro gì nếu không có mạch chốt?" → Đáp án: **Xung nằm trọn giữa hai lần đọc**.
- **Polling** = cứ vài mili-giây MCU mới "liếc nhìn" chân cảm biến một lần. Nếu xung bật–tắt **quá nhanh**, nó lọt gọn giữa 2 lần liếc nhìn → **mất trắng**!

![Xung ngắn 40 micro giây lọt giữa 2 lần đọc polling 1 ms](../hinh/beginner_cd01_polling_miss.png)

*Cách chữa:* dùng **bộ đếm / mạch chốt phần cứng** (luôn "canh" sẵn ở chân chip nên không sót xung).

**D. Phát hiện rút / mất cảm biến (Đề B câu 5):**
> *Đề gốc (Đề B câu 5):* "Muốn nhận biết lỗi cảm biến bị rút khi dữ liệu hợp lệ luôn đến cách nhau tối đa 15 ms. Chọn cách nào nếu cần báo trong 25 ms kể từ mẫu cuối?"
> - A. Báo sau 10 ms im lặng *(sai: báo nhầm khi cảm biến còn bình thường)*
> - B. Chỉ báo khi số đo bằng 0 *(sai: số 0 có thể là giá trị hợp lệ hoặc giữ nguyên giá trị cũ)*
> - **C. Báo khi im lặng đủ 20 ms** *(đúng)*
> - D. Báo sau 30 ms im lặng *(sai: vượt hạn 25 ms kể từ mẫu cuối)*

![Trục thời gian chọn ngưỡng im lặng phát hiện rút hoặc mất cảm biến](../hinh/beginner_cd01_sensor_timeout.png)

*Chốt nhớ:* Bấm `t = 0` **ngay lúc nhận mẫu hợp lệ cuối cùng** → **`sàn = 15 ms`** (bình thường vẫn im được tới `15 ms`), **`trần = 25 ms`** (hạn chót phải báo kể từ mẫu cuối) → chọn **`20 ms`** ở giữa (không báo nhầm, vẫn kịp hạn).

---

## Chuyên đề 2. ADC, mã số và dung lượng lưu (`CE224_On_tap.docx`, tr. 4–5)

### 2.1. Ý tưởng cốt lõi *(cho người mới)* ★
Bộ não số (MCU) **không hiểu** những con số lẻ liên tục như `1,503 V` — nó chỉ hiểu **số nguyên** (`0, 1, 2, 3...`).
Vì vậy **ADC** giống như **một chiếc thước kẻ chia vạch đều nhau**:
- Cắt dải điện áp từ `0` đến $V_{\text{ref}}$ thành **$2^N$ bậc thang bằng nhau** (đánh số từ `0` đến $2^N - 1$).
- **Độ rộng của 1 bậc thang chính là "bước lượng tử $q$"**.
- Điện áp rơi vào bậc nào thì ADC trả về **mã số nguyên của bậc đó**.

![Khái niệm tổng quát ADC chia bậc thang đều](../hinh/beginner_cd02_ruler_concept.png)

*Cách đọc hình:* Hình trên chỉ giải thích **khái niệm** (chưa gắn số bài tập): mỗi bậc rộng bằng nhau là `q`, mã số tăng dần `0, 1, 2, 3...`.

### 2.2. Công thức
$$q = \frac{V_{\text{ref}}}{2^N}$$
$$\text{code} = \text{clip}\!\left(\left\lfloor \frac{V_{\text{in}}}{q} \right\rfloor,\ 0,\ 2^N - 1\right)$$
$$\text{bytes} = \text{samples} \times \text{bytes\_per\_sample} = \text{tốc độ ghi (byte/s)} \times \text{thời gian (s)}$$

- **Trong đó:**
  - $q$ *(V hoặc mV)*: **bước lượng tử** (độ rộng của 1 bậc thang điện áp).
  - $V_{\text{ref}}$ *(V)*: **điện áp tham chiếu** lớn nhất ADC đo được.
  - $N$ *(bit)*: **số bit** của ADC (cho $2^N$ mức mã, đánh số `0` đến $2^N - 1$).
  - $V_{\text{in}}$ *(V hoặc mV)*: **điện áp đầu vào** cần đổi ra số (phải cùng đơn vị với $q$).
  - $\text{code}$: **mã số nguyên** đầu ra; $\lfloor \cdot \rfloor$ là **cắt phần lẻ (lấy phần nguyên)**; $\text{clip}$ giữ kết quả trong khoảng $[0;\ 2^N - 1]$.
  - $\text{samples}$: tổng số mẫu cần lưu; $\text{bytes\_per\_sample}$ *(byte/mẫu)*: kích thước ô nhớ cấp cho mỗi mẫu *(lưu ý: mẫu `12-bit` nằm trong ô `16-bit` phải tính là **`2 byte/mẫu`**)*.

### 2.3. Giải chi tiết 1 bài gốc (`CE224_On_tap.docx`, tr. 5)
- **Đề bài:** Một ADC `10-bit` có $V_{\text{ref}} = 4{,}096\text{ V}$ đọc điện áp đầu vào $V_{\text{in}} = 1{,}503\text{ V}$ (quy ước lấy phần nguyên). Sau đó cần lưu `250 × 8 = 2000` mẫu, mỗi mẫu chiếm `2 byte`.
  **Yêu cầu:** Tính bước lượng tử $q$, mã số ADC (`code`), khoảng điện áp tương ứng với mã đó, và tổng dung lượng bộ nhớ cần dùng.

![Cầu thang điện áp phóng to cho đúng số đề bài 2.3](../hinh/intuition_adc_stairs.png)

*Cách đọc hình:* Hình vẽ **riêng cho đề 2.3** ($q = 4\text{ mV}$). Vạch đỏ `1,503 V` nằm trên bậc `375` nên cho ra đúng **mã `375`**.

- **Giải chậm từng bước:**
  1. **Tìm độ rộng 1 bậc thang ($q$):** `10-bit` có $2^{10} = 1024$ bậc → $q = 4{,}096 / 1024 = \mathbf{0{,}004\text{ V} = 4\text{ mV}}$.
  2. **Xem $V_{\text{in}}$ đứng ở bậc thứ mấy:** đổi cùng đơn vị mV cho dễ chia: $1503 / 4 = 375{,}75$ → cắt bỏ phần lẻ `.75` → **`code = 375`**.
  3. **Kiểm tra ngược:** bậc `375` chứa từ $375 \times 4 = 1500\text{ mV}$ (`1,500 V`) đến dưới $376 \times 4 = 1504\text{ mV}$ (`1,504 V`) → `1,503 V` nằm gọn bên trong (**đúng!**).
  4. **Tính dung lượng bộ nhớ:** mỗi mẫu `2 byte` → $2000 \times 2 = \mathbf{4000\text{ byte}}$.

### 2.4. Tự luyện tương tự *(giải nhanh)*
- **Đề bài (dựa theo bài gốc):** ADC `12-bit`, $V_{\text{ref}} = 3{,}072\text{ V}$.
  **Yêu cầu:** Tính bước lượng tử $q$, số bước ứng với `3 mV`, và bộ nhớ để lưu `1200` mẫu (mỗi mẫu lưu trong ô `16-bit`).
- **Hiểu yêu cầu đề:**
  - *Bước lượng tử $q$*: độ rộng 1 bậc thang điện áp.
  - *Số bước ứng với `3 mV`*: khi điện áp đổi `3 mV` thì ADC phải **nhảy qua bao nhiêu bậc $q$** (lấy `3 mV / q`).
  - *Bộ nhớ*: tổng số byte cần cấp để cất hết `1200` mẫu (mỗi ô `16-bit = 2 byte`).
- **Giải nhanh:**
  - $q = 3{,}072 / 4096 = \mathbf{0{,}75\text{ mV}}$
  - Số bước $= 3 / 0{,}75 = \mathbf{4\text{ bước}}$
  - Bộ nhớ $= 1200 \times 2\text{ byte} = \mathbf{2400\text{ byte}}$

---

## Chuyên đề 3. Timer, chu kỳ, duty và tràn `[MỞ RỘNG]` (`CE224_On_tap.docx`, tr. 6–7)

> **Lưu ý nhãn `[MỞ RỘNG]`:** Phần chụp timer và modulo qua tràn được đánh dấu *mở rộng*, nhưng phép **đếm vòng modulo** vẫn ra trực tiếp trong Đề A (câu 3) và Đề B (câu 17).

### 3.1. Ý tưởng cốt lõi *(cho người mới)* ★
**Timer** giống như **một chiếc đồng hồ bấm giờ tròn** bên trong MCU:
- Cứ mỗi nhịp clock nhỏ (`T_tick`), kim đồng hồ nhảy thêm **1 vạch** (`0 → 1 → 2 → ... → M−1`).
- Khi chạm vạch cuối `M−1`, nhịp kế tiếp kim **quay về lại `0`** (gọi là **tràn đồng hồ**).
- Muốn đo **chu kỳ $T$** của 1 tín hiệu: bấm mốc từ **cạnh lên này đến cạnh lên kế**.
- Muốn đo **độ rộng mức cao $T_{\text{high}}$**: bấm mốc từ **cạnh lên đến cạnh xuống kế**.

![Khái niệm tổng quát Timer quay vòng như đồng hồ tròn](../hinh/beginner_cd03_timer_concept.png)

*Cách đọc hình:* Hình trên chỉ giải thích **ý tưởng quay vòng** (chưa gắn số bài tập) — giống từ 11 giờ sang 2 giờ mất `3 tiếng`.

![Minh họa cạnh lên và cạnh xuống của xung](../hinh/docx_cd03_timer.png)

### 3.2. Công thức
$$T = \text{ticks} \times T_{\text{tick}} \qquad f = \frac{1}{T} \qquad D = \frac{T_{\text{high}}}{T}$$
$$\text{ticks} = (\text{count}_2 - \text{count}_1) \bmod M$$

- **Trong đó:**
  - $\text{count}_1, \text{count}_2$: số trên đồng hồ ở mốc **trước** và mốc **sau**.
  - $M$ *(vạch)*: tổng số vạch trên đồng hồ ($N$-bit có $M = 2^N$, vd. `8-bit` $\Rightarrow M = 256$).
  - $\text{ticks}$ *(nhịp)*: số vạch kim đã đi qua giữa 2 mốc (chỉ đúng khi ≤ `1` lần tràn).
  - $T_{\text{tick}}$ *(s, ms hoặc µs)*: thời gian giữa 2 vạch liên tiếp ($T_{\text{tick}} = 1 / f_{\text{timer}}$).
  - $T$ *(s, ms hoặc µs)*: **chu kỳ** (thời gian của 1 vòng xung).
  - $f$ *(Hz, kHz)*: **tần số** (số vòng xung lặp lại trong 1 giây).
  - $T_{\text{high}}$: thời gian tín hiệu ở **mức cao (bật)**.
  - $D$: **hệ số công tác (*duty cycle*)** — phần trăm thời gian tín hiệu bật trong 1 chu kỳ.

### 3.3. Giải chi tiết 1 bài gốc (`CE224_On_tap.docx`, tr. 7)
- **Đề bài:** Một timer `8-bit` ($M = 256$) có mỗi nhịp dài `2 µs`. Khi đo một xung vuông, nó chụp được **cạnh lên ở `230`**, **cạnh xuống ở `4`**, và **cạnh lên kế tiếp ở `74`**.
  **Yêu cầu:** Tính thời gian mức cao $T_{\text{high}}$, chu kỳ $T$, tần số $f$, và hệ số công tác (duty cycle) $D$.

![Mặt đồng hồ tròn 256 vạch minh họa đúng số đề 3.3](../hinh/intuition_timer_clock.png)

*Cách đọc hình:* Hình vẽ **riêng cho đề 3.3** (`230 → 4` và `230 → 74`). Cung xanh lá là mức cao, cung cam là trọn 1 chu kỳ.

- **Giải chậm từng bước:**
  1. **Mức cao $T_{\text{high}}$ (từ `230` đến `4`):** đi từ `230` hết vòng `256` là `26` nhịp, đi tiếp từ `0` đến `4` là `4` nhịp → tổng **`30` nhịp** × `2 µs` = **`60 µs`**. *(Viết gọn: $(4 - 230) \bmod 256 = 30$.)*
  2. **Chu kỳ $T$ (từ `230` đến `74`):** `26` nhịp hết vòng + `74` nhịp vòng mới = **`100` nhịp** × `2 µs` = **`200 µs`**.
  3. **Tần số & Duty:**
     - $f = 1 / 200\ \mu\text{s} = \mathbf{5\text{ kHz}}$
     - $D = 60 / 200 = \mathbf{30\%}$ *(tức 30% thời gian xung ở mức cao)*

### 3.4. Tự luyện tương tự *(giải nhanh)*
- **Đề bài (dựa theo bài gốc):** Một timer chạy ở tần số `2 MHz` ($T_{\text{tick}} = 0{,}5\ \mu\text{s}$), đo được chu kỳ dài `800` nhịp và mức cao dài `300` nhịp.
  **Yêu cầu:** Tính $T, f, D$ và giải thích vì sao không cần giả định bộ đếm bắt đầu từ `0`. *(Tương tự Đề A câu 3: bộ đếm `8-bit` đang ở `253`, sau `6` xung tăng sẽ đọc được số mấy?)*
- **Hiểu yêu cầu đề:**
  - *Chu kỳ $T$*: thời gian để hoàn tất **1 vòng xung**.
  - *Tần số $f$*: trong **1 giây** có bao nhiêu vòng xung.
  - *Duty cycle $D$*: trong 1 chu kỳ, tín hiệu **bật mức cao chiếm bao nhiêu %**.
- **Giải nhanh:**
  - $T = 800 \times 0{,}5 = \mathbf{400\ \mu\text{s}}$
  - $f = \mathbf{2{,}5\text{ kHz}}$
  - $D = 300/800 = \mathbf{37{,}5\%}$ *(chỉ cần hiệu giữa 2 mốc nên không cần bắt đầu từ `0`)*
  - *(Đề A câu 3: $(253+6)\bmod 256 = \mathbf{3}$)*

---

## Chuyên đề 4. Cache ánh xạ trực tiếp (`CE224_On_tap.docx`, tr. 8–9)

### 4.1. Ý tưởng cốt lõi *(cho người mới)* ★
**Cache** giống như **một chiếc tủ nhỏ đặt ngay cạnh bàn làm việc của CPU** để lấy dữ liệu cho nhanh (thay vì chạy xuống kho RAM xa lắc):
- **Khối nhớ `K0, K1, K2...` là gì?** Kho RAM được cắt thành từng **"thùng" dữ liệu bằng nhau** (vd `16 byte/thùng`):
  - **`K0` (Khối 0):** chứa các byte địa chỉ `0 → 15`
  - **`K1` (Khối 1):** chứa các byte địa chỉ `16 → 31`
  - **`K2` (Khối 2):** chứa các byte địa chỉ `32 → 47`
  - **`K4` (Khối 4):** chứa các byte địa chỉ `64 → 79` ...
- **Dòng cache (`Ngăn 0, Ngăn 1...`) là gì?** Là các **ngăn tủ** có sẵn trong cache (vd tủ có `N = 4` ngăn thì đánh số **`Ngăn 0, Ngăn 1, Ngăn 2, Ngăn 3`**).
- **Khi nào là `HIT` (trúng)?** Lúc CPU hỏi tìm khối `Kx`, mở đúng ngăn tủ của nó ra thấy **`Kx` ĐANG NẰM SẴN bên trong** → lấy xài ngay, cực nhanh!
- **Khi nào là `MISS` (trượt)?** Mở ngăn tủ ra thấy **trống không** *hoặc* đang chứa **khối khác** (không phải `Kx`) → phải xuống RAM lấy `Kx` lên cất vào ngăn đó (nếu có khối cũ thì **đá khối cũ ra**).
- **Tại sao phải chia lấy nguyên rồi chia lấy dư (`mod`)?**
  - **Chia lấy nguyên `⌊address / B⌋`:** giống xếp chai vào thùng (`16` chai/thùng) — để biết địa chỉ lẻ (vd `18`) **nằm trong thùng `K` số mấy** (`⌊18/16⌋ = 1` → thùng `K1`).
  - **Chia lấy dư `mod N`:** tủ chỉ có `N` ngăn nên thùng dư ra phải **quay vòng xếp lại từ `Ngăn 0`**. Lấy phần dư giúp thùng nào cũng rơi gọn vào `Ngăn 0..N−1` *(vd 4 ngăn: `K0→Ngăn 0`, `K1→Ngăn 1`, `K2→Ngăn 2`, `K3→Ngăn 3`, `K4→Ngăn 0`!)*.
- **Cục bộ thời gian** (*Đề A câu 7*): vừa dùng món đó xong thì lát nữa lại dùng tiếp.
- **Cục bộ không gian** (*Đề B câu 7*): lấy phần tử đầu mảng thì lát nữa hay lấy tiếp phần tử kế bên.

![Ánh xạ khối bộ nhớ vào dòng cache](../hinh/docx_cd04_cache.png)

*Cách đọc hình:* Hai khối khác nhau cùng rơi vào 1 dòng (`khối mod 4 = 0`) thì khối vào sau sẽ **đá khối cũ ra ngoài**.

### 4.2. Công thức
$$\text{memory\_block} = \left\lfloor \frac{\text{address}}{\text{block\_size}} \right\rfloor$$
$$\text{cache\_line} = \text{memory\_block} \bmod \text{number\_of\_lines}$$
$$\text{AMAT} = t_{\text{hit}} + \text{miss\_rate} \times \text{miss\_penalty}$$
$$\text{hit\_rate} = \frac{\text{số lần trúng}}{\text{tổng lần đọc}} = 1 - \text{miss\_rate}$$

- **Trong đó:**
  - $\text{address}$ *(byte)*: địa chỉ ô nhớ CPU cần đọc.
  - $\text{block\_size}$ (viết tắt $B$, *byte*): kích thước của **1 khối dữ liệu (`K`)**.
  - $\text{memory\_block}$: chỉ số **khối bộ nhớ (`K0, K1...`)** chứa địa chỉ đó (cắt phần nguyên).
  - $\text{number\_of\_lines}$ (viết tắt $N$): tổng số **ngăn tủ (dòng cache)** có sẵn.
  - $\text{cache\_line}$: ngăn tủ (`Ngăn 0` đến `Ngăn N − 1`) mà khối phải cất vào.
  - $t_{\text{hit}}$ *(ns)*: thời gian đọc khi **trúng (`HIT`)**.
  - $\text{miss\_rate}$ *(0 → 1)*: tỷ lệ trượt (`số MISS / tổng lượt đọc`).
  - $\text{miss\_penalty}$ *(ns)*: thời gian phải chờ **cộng thêm** khi trượt (`MISS`).
  - $\text{AMAT}$ *(ns)*: thời gian trung bình cho 1 lần CPU đọc dữ liệu.

### 4.3. Giải chi tiết 1 bài gốc (`CE224_On_tap.docx`, tr. 9)
- **Đề bài:** Một cache ánh xạ trực tiếp ban đầu **rỗng**, có `4` dòng (ngăn), mỗi khối dài `16 byte`. CPU đọc lần lượt 5 địa chỉ: **`2, 7, 18, 66, 2`**. Biết đọc trúng mất `2 ns`, nếu trượt phải phạt thêm `30 ns`.
  **Yêu cầu:** Xác định từng lượt là `HIT` hay `MISS`, đếm tổng số lần trượt, và tính thời gian truy cập trung bình `AMAT`.

![4 ngăn tủ minh họa đúng từng lượt của đề 4.3](../hinh/intuition_cache_lockers.png)

*Cách đọc hình:* Hình vẽ **riêng cho đề 4.3** (`2, 7, 18, 66, 2`). Nhìn từ trái sang phải để thấy `K4` đá `K0` khỏi `Ngăn 0`.

- **Giải chậm từng bước:**
  1. `addr = 2` → $\lfloor 2/16 \rfloor = \mathbf{K0}$ (`Khối 0`) → `Ngăn 0 mod 4 = Ngăn 0`. Ngăn trống → **MISS**, nạp `K0`.
  2. `addr = 7` → vẫn là **K0** → `Ngăn 0` đã có sẵn `K0` → **HIT**!
  3. `addr = 18` → $\lfloor 18/16 \rfloor = \mathbf{K1}$ (`Khối 1`) → `Ngăn 1` trống → **MISS**, nạp `K1`.
  4. `addr = 66` → $\lfloor 66/16 \rfloor = \mathbf{K4}$ (`Khối 4`) → `Ngăn 4 mod 4 = Ngăn 0` đang chứa `K0` → **MISS**, **đá `K0` ra** để cất `K4`.
  5. `addr = 2` → lại cần **K0** ở `Ngăn 0`, nhưng `K0` vừa bị đá rồi → **MISS**!
  - **Tính AMAT:** có `4` miss / `5` lượt $\Rightarrow \text{miss\_rate} = 0{,}8$ → $\text{AMAT} = 2 + 0{,}8 \times 30 = \mathbf{26\text{ ns}}$.

### 4.4. Tự luyện tương tự *(giải nhanh)*
- **Đề bài (dựa theo bài gốc):** Cùng cache `4` ngăn rỗng (`B = 16 byte`), CPU đọc chuỗi **`14, 15, 16, 17, 14`**.
  **Yêu cầu:** Cho biết từng lượt là `HIT` hay `MISS`, và giải thích ngắn vì sao lượt cuối lại `HIT`.
- **Hiểu yêu cầu đề:**
  - *Lượt nào `HIT` / `MISS`*: khi CPU hỏi tới địa chỉ đó, khối chứa nó (`K0, K1...`) **đã nằm sẵn trong đúng ngăn tủ** (`Ngăn 0, Ngăn 1...`) hay chưa (có rồi = `HIT`, chưa có = `MISS`).
- **Giải nhanh:** *(quy ước: **`Ngăn 0`, `Ngăn 1`** là dòng cache số `0` và số `1`)*
  - `14` (`Khối 0` → `Ngăn 0`, đang trống → **MISS**, nạp `K0`)
  - `15` (`Khối 0` → `Ngăn 0`, đã có `K0` → **HIT**)
  - `16` (`Khối 1` → `Ngăn 1`, đang trống → **MISS**, nạp `K1`)
  - `17` (`Khối 1` → `Ngăn 1`, đã có `K1` → **HIT**)
  - `14` (`Khối 0` → `Ngăn 0`, vẫn còn `K0` → **HIT** vì `K1` nằm ở `Ngăn 1`, **không đá** `K0`!)

---

## Tóm tắt công thức Nhóm 1

| Đại lượng | Công thức | Lưu ý đơn vị / biên |
| :--- | :--- | :--- |
| Bước lượng tử ADC | $q = V_{\text{ref}} / 2^N$ | Đổi `V` ↔ `mV` nhất quán |
| Mã ADC (cắt phần nguyên) | $\text{clip}(\lfloor V_{\text{in}}/q \rfloor, 0, 2^N - 1)$ | Đọc kỹ quy ước làm tròn hay cắt phần nguyên |
| Dung lượng mẫu | $\text{samples} \times \text{bytes\_per\_sample}$ | Mẫu `12-bit` lưu ô `16-bit` → `2 byte` |
| Thời gian & Duty timer | $T = \text{ticks}\cdot T_{\text{tick}},\ f=1/T,\ D=T_{\text{high}}/T$ | Hiệu modulo $M$ khi ≤ 1 lần tràn |
| Ánh xạ cache trực tiếp | $\text{block}=\lfloor a/B\rfloor,\ \text{line}=\text{block}\bmod N$ | Luôn ghi khối hiện tại trong ngăn |
| AMAT | $t_{\text{hit}} + \text{miss\_rate}\times \text{miss\_penalty}$ | `miss_rate` tính theo `[0..1]` |

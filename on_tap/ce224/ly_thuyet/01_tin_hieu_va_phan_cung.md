# Nhóm 1: Tín hiệu và Phần cứng *(Chuyên đề 1–4)*

> **Nguồn duy nhất (theo dặn dò giảng viên):** `CE224_On_tap.docx` (V5, Chuyên đề 1–4) và phạm vi câu hỏi `CE224_De_A.docx` (câu 1–8) & `CE224_De_B.docx` (câu 1–8).
> **Cấu trúc đề thi mới:** **75 phút** · *Không sử dụng tài liệu, được dùng máy tính cầm tay* · **30 câu trắc nghiệm (7,5 đ, 0,25 đ/câu) + 1 câu tự luận (2,5 đ)**.
> **Ghi chú:** Toàn bộ tài liệu slide cũ đã được lưu trữ tách riêng tại `_luu_tru_slide_cu/` để bạn tập trung 100% vào phạm vi thi.

---

## Bản đồ chuyên đề Nhóm 1

| Chuyên đề | Nội dung cốt lõi | Đánh dấu |
| :---: | :--- | :---: |
| **1** | Từ yêu cầu đến sơ đồ khối · dải điện áp · lưu trữ Flash/SRAM · chống dội nút nhấn | Trọng tâm |
| **2** | ADC, mã số lượng tử hóa và dung lượng lưu trữ | Trọng tâm |
| **3** | Timer, chu kỳ, tần số, duty cycle và chụp modulo qua tràn | Có phần `[MỞ RỘNG]` |
| **4** | Cache ánh xạ trực tiếp, cục bộ thời gian/không gian, hit/miss và AMAT | Trọng tâm |

---

## Chuyên đề 1. Từ yêu cầu đến sơ đồ khối (`CE224_On_tap.docx`, tr. 2–3)

### 1.1. Ý tưởng cốt lõi ★
Luôn bắt đầu bằng **3 câu hỏi thiết kế**:
1. **Cần đo gì?** *(đầu vào)*
2. **Bộ điều khiển phải quyết định gì?** *(xử lý)*
3. **Thiết bị cần tác động ra sao?** *(đầu ra)*

| Loại tín hiệu đầu vào | Khối ngoại vi tương ứng trên MCU |
| :--- | :--- |
| Điện áp analog | **ADC** |
| Mức logic `0 / 1` | **GPIO** *(chú ý chống dội nếu là nút nhấn)* |
| Chuỗi xung | **Timer / Counter** *(bộ đếm/chụp cạnh phần cứng)* |
| Bản tin số | Giao tiếp **UART / SPI / I2C** |

![Đường tín hiệu và nguồn tải tách biệt](../hinh/docx_cd01_so_do_khoi.png)

*Cách đọc hình:* Chuỗi xử lý đi một chiều từ trái sang phải; **tầng công suất (nguồn tải 12 V)** tách riêng khỏi chân logic của MCU.

### 1.2. Công thức & quy tắc
$$\text{đầu vào} \longrightarrow \text{điều hòa tín hiệu / ADC} \longrightarrow \text{MCU} \longrightarrow \text{PWM / driver} \longrightarrow \text{tải}$$
$$\text{cảm biến } 0{,}2\text{–}2{,}8\text{ V} \subset \text{dải ADC } 0\text{–}3{,}3\text{ V}$$

### 1.3. Ví dụ giải theo bước
- **Bài toán:** Đèn sáng hơn khi môi trường tối. Cảm biến xuất `0,2–2,8 V` (nằm trong dải ADC `0–3,3 V`); đèn dùng nguồn `12 V` riêng.
- **Lời giải:** Nối cảm biến → `ADC` → `MCU` đổi số đo thành `duty PWM` → qua **driver** phù hợp để đóng/cắt nguồn tải `12 V`.
- **Kiểm tra:** Đối chiếu dải điện áp trước khi nối; che cảm biến từ từ và theo dõi đồng thời `số ADC – duty – độ sáng`.

### 1.4. Tự luyện & đáp số
- **Đề:** Cảm biến xuất `0–5 V`, bộ chia lý tưởng có tỷ lệ `0,6` → dải vào ADC còn `0–3 V`. Nêu thêm 2 điều kiện phần cứng phải kiểm tra trước khi nối.
- **Đáp số:** *(Dải `0,2–2,8 V` ban đầu không cần giảm áp.)* Với bộ chia tỷ lệ `0,6` đưa về `0–3 V`, cần kiểm tra thêm: **(1) sai số điện trở**, **(2) trở kháng nguồn**, và **(3) điện áp cực đại khi nguồn sai lệch**.

### 1.5. Điểm hay ra trắc nghiệm *(từ Đề A & Đề B)* ★
- **Bộ nhớ không mất dữ liệu (Đề A câu 5):** cần giữ mã nhận dạng khi tháo pin và ít ghi (1 lần/năm) → chọn **Flash** (không chọn SRAM, Cache hay thanh ghi CPU vì đều mất dữ liệu khi tắt nguồn).
- **Chống dội nút nhấn (Đề A câu 2):** nút dội trong `4 ms`, mỗi lần nhấn ổn định ít nhất `80 ms` → chờ mức ổn định khoảng **`8 ms`** (nằm giữa thời gian dội `4 ms` và thời gian giữ `80 ms`) rồi mới ghi nhận **1 lần**.
- **Đọc thanh ghi / bit GPIO (Đề B câu 3):** đánh số **bit 0 ở bên phải**. Ví dụ cổng GPIO có giá trị `10110010`:
  - `bit 7 = 1`, `bit 6 = 0`, `bit 5 = 1`, `bit 4 = 1`, `bit 3 = 0`, `bit 2 = 0`, `bit 1 = 1`, `bit 0 = 0` → các chân mức cao là **`1, 4, 5, 7`**.
- **Phát hiện xung ngắn bằng polling (Đề A câu 6):** cảm biến phát xung dài `40 µs`, đọc chân mỗi `1 ms` → **rủi ro xung nằm trọn giữa hai lần đọc** (cả hai lần đọc đều thấy mức thấp); khắc phục bằng mạch chốt / *input capture* / *counter* phần cứng.
- **Phát hiện mất tín hiệu / rút cảm biến (Đề B câu 5):** dữ liệu hợp lệ cách nhau tối đa `15 ms`, cần báo trong `25 ms` → chọn ngưỡng **im lặng `20 ms`** (nằm giữa `15 ms` và `25 ms`).

---

## Chuyên đề 2. ADC, mã số và dung lượng lưu (`CE224_On_tap.docx`, tr. 4–5)

### 2.1. Ý tưởng cốt lõi ★
ADC lượng tử hóa điện áp liên tục thành một **mã số nguyên**. Với $N$ bit có $2^N$ mã, đánh số từ $0$ đến $2^N - 1$. Lưu ý phân biệt quy ước **lấy phần nguyên** ($\lfloor V_{\text{in}}/q \rfloor$) với quy ước làm tròn — luôn làm đúng quy định của đề.

![Minh họa lượng tử hóa ADC](../hinh/docx_cd02_adc.png)

*Cách đọc hình:* Trục ngang là dải điện áp $0 \to V_{\text{ref}}$, mỗi bậc có độ rộng $q = V_{\text{ref}} / 2^N$ và ánh xạ vào một mã nguyên duy nhất.

### 2.2. Công thức
$$q = \frac{V_{\text{ref}}}{2^N}$$
$$\text{code} = \text{clip}\!\left(\left\lfloor \frac{V_{\text{in}}}{q} \right\rfloor,\ 0,\ 2^N - 1\right)$$
$$\text{bytes} = \text{samples} \times \text{bytes\_per\_sample} = \text{tốc độ ghi (byte/s)} \times \text{thời gian (s)}$$

- **Trong đó:**
  - $q$ *(V hoặc mV)*: **bước lượng tử** (độ phân giải điện áp ứng với 1 mã số ADC).
  - $V_{\text{ref}}$ *(V)*: **điện áp tham chiếu** lớn nhất của dải đo ADC.
  - $N$ *(bit)*: **độ phân giải bit** của ADC (cho $2^N$ mức mã, đánh số từ $0$ đến $2^N - 1$).
  - $V_{\text{in}}$ *(V hoặc mV)*: **điện áp đầu vào** cần chuyển đổi (phải cùng đơn vị với $q$).
  - $\text{code}$: **mã số nguyên** đầu ra sau ADC; hàm $\lfloor \cdot \rfloor$ là **lấy phần nguyên**, còn $\text{clip}(\cdot, 0, 2^N-1)$ là kẹp giá trị không vượt khỏi dải $[0;\ 2^N-1]$.
  - $\text{samples}$: tổng số mẫu cần lưu; $\text{bytes\_per\_sample}$ *(byte/mẫu)*: kích thước ô nhớ cấp cho mỗi mẫu.

> **Lưu ý từ Đề B câu 4:** ADC 12-bit nhưng lưu mỗi mẫu trong ô `16 bit` (`2 byte`) thì dung lượng phải nhân **`2 byte/mẫu`**, *không* lấy `1,5 byte/mẫu`!

### 2.3. Hiểu trực quan & giải chi tiết 1 bài gốc (`CE224_On_tap.docx` tr. 5)

- **Hiểu "bước lượng tử $q$" trong 5 giây:** Hãy tưởng tượng ADC như **một chiếc thước kẻ chia vạch đều nhau**. Dải điện áp từ `0` đến $V_{\text{ref}}$ được chia thành $2^N$ **bậc thang nhỏ bằng nhau** — **độ rộng của đúng 1 bậc thang chính là bước lượng tử $q$**. Ví dụ thước chia vạch `4 mV`: nếu bạn đo được `1503 mV` (nằm giữa vạch `375 = 1500 mV` và vạch `376 = 1504 mV`), theo quy ước **cắt phần nguyên** thì kim rơi về **vạch `375`**!

![Cầu thang điện áp minh họa bước lượng tử q](../hinh/intuition_adc_stairs.png)

*Cách đọc hình:* Mỗi bậc ngang là 1 mã số duy nhất, rộng đúng $q = 4\text{ mV}$. Vạch đỏ `1,503 V` nằm trên bậc `375` nên cho ra mã `375`.

- **Đề gốc:** $V_{\text{ref}} = 4{,}096\text{ V}$, ADC `10-bit`, điện áp vào $V_{\text{in}} = 1{,}503\text{ V}$. Có `250 × 8 = 2000` mẫu, mỗi mẫu lưu `2 byte`.
- **Giải chậm từng bước:**
  1. **Tìm độ rộng 1 bậc thang ($q$):** `10-bit` tạo ra $2^{10} = 1024$ bậc → $q = 4{,}096 / 1024 = \mathbf{0{,}004\text{ V} = 4\text{ mV}}$.
  2. **Xem $V_{\text{in}}$ cao tới bậc mấy:** đổi cùng đơn vị mV cho dễ chia: $1503 / 4 = 375{,}75$ → cắt bỏ phần lẻ `.75`, còn **`code = 375`**.
  3. **Kiểm tra ngược để chắc chắn:** bậc `375` chứa từ $375 \times 4 = 1500\text{ mV}$ đến dưới $376 \times 4 = 1504\text{ mV}$ → `1503 mV` nằm gọn bên trong (đúng!).
  4. **Tính dung lượng bộ nhớ:** cứ 1 mẫu chiếm 1 ô `2 byte` → $2000 \times 2 = \mathbf{4000\text{ byte}}$.

### 2.4. Tự luyện tương tự *(giải nhanh)*
- **Đề (dựa theo bài gốc):** ADC `12-bit`, $V_{\text{ref}} = 3{,}072\text{ V}$. Tính bước lượng tử $q$, số bước ứng với `3 mV`, và bộ nhớ lưu `1200` mẫu (mỗi mẫu lưu trong ô `16-bit`).
- **Hiểu yêu cầu đề:**
  - *Bước lượng tử $q$*: độ rộng 1 bậc thang điện áp (1 mã ADC tương ứng bao nhiêu mV).
  - *Số bước ứng với `3 mV`*: khi điện áp đổi `3 mV` thì ADC phải **nhảy qua bao nhiêu bậc $q$** (lấy `3 mV / q`).
  - *Bộ nhớ*: tổng số byte cần cấp để cất hết `1200` mẫu (mỗi ô `16-bit = 2 byte`).
- **Giải nhanh:**
  - $q = 3{,}072 / 4096 = \mathbf{0{,}75\text{ mV}}$
  - Số bước $= 3 / 0{,}75 = \mathbf{4\text{ bước}}$
  - Bộ nhớ $= 1200 \times 2\text{ byte} = \mathbf{2400\text{ byte}}$

---

## Chuyên đề 3. Timer, chu kỳ, duty và tràn `[MỞ RỘNG]` (`CE224_On_tap.docx`, tr. 6–7)

> **Lưu ý nhãn `[MỞ RỘNG]`:** Phần chụp timer và phép modulo qua tràn được tài liệu đánh dấu *mở rộng* nếu buổi học chưa đi sâu; tuy nhiên phép **đếm vòng modulo** vẫn xuất hiện trực tiếp trong Đề A (câu 3) và Đề B (câu 17).

### 3.1. Ý tưởng cốt lõi ★
- **Đo chu kỳ $T$:** lấy hiệu giữa **hai cạnh lên liên tiếp** (hoặc hai cạnh cùng loại).
- **Đo độ rộng mức cao $T_{\text{high}}$:** lấy hiệu từ **cạnh lên đến cạnh xuống kế tiếp** (Đề B câu 2).
- **Qua tràn 1 vòng:** với bộ đếm $M$ trạng thái ($M = 2^N$, ví dụ 8-bit → $M = 256$), nếu xảy ra **tối đa 1 lần tràn** giữa hai lần chụp:
  $$\text{ticks} = (\text{count}_2 - \text{count}_1) \bmod M$$
- *Điều kiện biên:* Công thức chỉ đúng khi khoảng đo **nhỏ hơn 1 vòng đếm đầy đủ**; nếu nhiều vòng phải đếm thêm số lần tràn.

![Minh họa chụp cạnh timer và tràn](../hinh/docx_cd03_timer.png)

*Cách đọc hình:* Khoảng đo $T_{\text{high}}$ đi từ cạnh lên tới cạnh xuống; chu kỳ $T$ đi từ cạnh lên tới cạnh lên kế tiếp.

### 3.2. Công thức
$$T = \text{ticks} \times T_{\text{tick}} \qquad f = \frac{1}{T} \qquad D = \frac{T_{\text{high}}}{T}$$
$$\text{ticks} = (\text{count}_2 - \text{count}_1) \bmod M$$

- **Trong đó:**
  - $\text{count}_1, \text{count}_2$: giá trị bộ đếm chụp được ở mốc **trước** và mốc **sau**.
  - $M$ *(trạng thái)*: tổng số giá trị bộ đếm (bộ đếm $N$-bit có $M = 2^N$, vd. 8-bit $\Rightarrow M = 256$).
  - $\text{ticks}$ *(nhịp)*: số nhịp clock thực tế đã trôi qua giữa 2 lần chụp (phép $\bmod M$ xử lý đúng khi có tối đa 1 lần tràn).
  - $T_{\text{tick}}$ *(s, ms hoặc µs)*: chu kỳ của 1 nhịp clock timer ($T_{\text{tick}} = 1 / f_{\text{timer}}$).
  - $T$ *(s, ms hoặc µs)*: **chu kỳ** tín hiệu cần đo (từ cạnh lên này tới cạnh lên kế tiếp).
  - $f$ *(Hz, kHz)*: **tần số** tín hiệu ($f = 1/T$, chú ý $T$ đổi về giây khi tính Hz).
  - $T_{\text{high}}$: thời gian tín hiệu ở **mức cao** (cạnh lên tới cạnh xuống kế tiếp).
  - $D$: **hệ số công tác (*duty cycle*)**, viết dạng thập phân (`0,30`) hoặc phần trăm (`30%`).

### 3.3. Hiểu trực quan & giải chi tiết 1 bài gốc (`CE224_On_tap.docx` tr. 7)

- **Hiểu "tràn modulo" trong 5 giây:** Hãy tưởng tượng **timer 8-bit** giống **một mặt đồng hồ tròn có 256 vạch** (`0, 1, ..., 255`). Đếm tới vạch `255`, nhịp kế tiếp kim **quay về lại vạch `0`** (gọi là *tràn*). Muốn biết từ vạch `230` kim đi tới vạch `4` bao nhiêu nhịp, chỉ cần **đếm nốt đoạn đến 256 rồi cộng đoạn từ 0 đến 4**!

![Mặt đồng hồ tròn 256 vạch giải thích timer tràn modulo](../hinh/intuition_timer_clock.png)

- **Đề gốc:** Timer `8-bit` ($M = 256$), mỗi nhịp dài `2 µs`. Chụp được cạnh lên ở `230`, cạnh xuống ở `4`, cạnh lên kế tiếp ở `74`.
- **Giải chậm từng bước:**
  1. **Mức cao $T_{\text{high}}$ (từ `230` đến `4`):** đi từ `230` đến hết vòng `256` là `26` nhịp, đi tiếp từ `0` đến `4` là `4` nhịp → tổng **`30` nhịp** × `2 µs` = **`60 µs`**. *(Viết gọn: $(4 - 230) \bmod 256 = 30$.)*
  2. **Chu kỳ $T$ (từ `230` đến `74`):** `26` nhịp hết vòng + `74` nhịp vòng mới = **`100` nhịp** × `2 µs` = **`200 µs`**.
  3. **Tần số & Duty:**
     - $f = 1 / 200\ \mu\text{s} = \mathbf{5\text{ kHz}}$
     - $D = 60 / 200 = \mathbf{30\%}$ *(nghĩa là 30% thời gian xung bật mức cao)*

### 3.4. Tự luyện tương tự *(giải nhanh)*
- **Đề (dựa theo bài gốc):** Timer `2 MHz` ($T_{\text{tick}} = 0{,}5\ \mu\text{s}$), đo được chu kỳ `800` nhịp và mức cao `300` nhịp. Tính $T, f, D$. *(Cùng dạng Đề A câu 3: 8-bit đang ở `253`, sau `6` xung là bao nhiêu?)*
- **Hiểu yêu cầu đề:**
  - *Chu kỳ $T$*: thời gian dài bao nhiêu để xong **1 vòng xung** (từ cạnh lên này tới cạnh lên kế).
  - *Tần số $f$*: trong **1 giây** xung lặp lại được bao nhiêu vòng.
  - *Duty cycle $D$*: trong 1 chu kỳ, tín hiệu **bật mức cao chiếm bao nhiêu %**.
- **Giải nhanh:**
  - $T = 800 \times 0{,}5 = \mathbf{400\ \mu\text{s}}$
  - $f = \mathbf{2{,}5\text{ kHz}}$
  - $D = 300/800 = \mathbf{37{,}5\%}$ *(không cần bắt đầu từ `0` vì chỉ lấy hiệu)*
  - *(Đề A câu 3: $(253+6)\bmod 256 = \mathbf{3}$)*

---

## Chuyên đề 4. Cache ánh xạ trực tiếp (`CE224_On_tap.docx`, tr. 8–9)

### 4.1. Ý tưởng cốt lõi ★
- Cache lưu bản sao của các khối bộ nhớ. Đọc lại cùng địa chỉ sau vài lệnh là **cục bộ thời gian** (Đề A câu 7); đọc các phần tử liền kề mảng là **cục bộ không gian** (Đề B câu 7).
- **Cẩn thận khái niệm:** *Dòng cache (cache line)* là chỗ chứa; *khối bộ nhớ (memory block)* là dữ liệu đi vào chỗ chứa đó — hai khái niệm khác nhau!

![Ánh xạ khối bộ nhớ vào dòng cache](../hinh/docx_cd04_cache.png)

*Cách đọc hình:* Khối `0` và khối `4` cùng ánh xạ vào dòng `0` ($0 \bmod 4 = 4 \bmod 4 = 0$), nên khối đến sau sẽ **đá** khối cũ ra khỏi dòng `0`.

### 4.2. Công thức
$$\text{memory\_block} = \left\lfloor \frac{\text{address}}{\text{block\_size}} \right\rfloor$$
$$\text{cache\_line} = \text{memory\_block} \bmod \text{number\_of\_lines}$$
$$\text{AMAT} = t_{\text{hit}} + \text{miss\_rate} \times \text{miss\_penalty}$$
$$\text{hit\_rate} = \frac{\text{số lần trúng}}{\text{tổng lần đọc}} = 1 - \text{miss\_rate}$$

- **Trong đó:**
  - $\text{address}$ *(byte)*: địa chỉ ô nhớ mà CPU cần đọc/ghi.
  - $\text{block\_size}$ (viết tắt $B$, *byte*): kích thước của **1 khối bộ nhớ** (bằng kích thước 1 dòng cache).
  - $\text{memory\_block}$: chỉ số **khối bộ nhớ** chứa địa chỉ đó (lấy phần nguyên $\lfloor \cdot \rfloor$).
  - $\text{number\_of\_lines}$ (viết tắt $N$): tổng số **dòng cache** có sẵn.
  - $\text{cache\_line}$: chỉ số dòng cache mà khối bộ nhớ ánh xạ vào ($0 \to N - 1$).
  - $t_{\text{hit}}$ *(ns hoặc chu kỳ)*: thời gian truy cập khi **trúng cache (HIT)**.
  - $\text{miss\_rate}$ *(từ `0` đến `1`)*: tỷ lệ trượt cache (`số miss / tổng số lần truy cập`).
  - $\text{miss\_penalty}$ *(ns hoặc chu kỳ)*: thời gian phạt **cộng thêm** khi trượt cache (MISS) để nạp khối từ bộ nhớ dưới.
  - $\text{AMAT}$ *(ns hoặc chu kỳ)*: thời gian truy cập bộ nhớ trung bình (*Average Memory Access Time*).

### 4.3. Hiểu trực quan & giải chi tiết 1 bài gốc (`CE224_On_tap.docx` tr. 9)

- **Hiểu "Cache ánh xạ trực tiếp" trong 5 giây:** Hãy coi **4 dòng cache** như **4 ngăn tủ (Ngăn 0, 1, 2, 3)**. Bộ nhớ chính có rất nhiều **khối** (`K0, K1, K2, K3, K4...`), nhưng mỗi khối **bắt buộc** cất vào đúng ngăn `số khối mod 4`. Vì vậy `K0` và `K4` đều nhét vào **Ngăn 0** — muốn cất `K4` thì phải **lôi `K0` ra (đá mất `K0`)**!

![4 ngăn tủ giải thích trực quan cache ánh xạ trực tiếp](../hinh/intuition_cache_lockers.png)

- **Đề gốc:** Khối `16 byte`, `4` ngăn tủ (ban đầu rỗng). Đọc lần lượt các địa chỉ: `2, 7, 18, 66, 2`. Thời gian trúng `2 ns`, trượt phạt thêm `30 ns`.
- **Giải chậm từng bước:** *(nhìn đúng 5 khung hình trên từ trái sang phải)*
  1. `addr = 2` → $\lfloor 2/16 \rfloor = \mathbf{K0}$ → Ngăn `0 mod 4 = 0`. Tủ trống → **MISS**, nạp `K0`.
  2. `addr = 7` → vẫn là **K0** → Ngăn `0` đang có sẵn `K0` → **HIT**!
  3. `addr = 18` → $\lfloor 18/16 \rfloor = \mathbf{K1}$ → Ngăn `1` trống → **MISS**, nạp `K1`.
  4. `addr = 66` → $\lfloor 66/16 \rfloor = \mathbf{K4}$ → Ngăn `4 mod 4 = 0` đang chứa `K0` → **MISS**, **đá `K0` ra** để nạp `K4`.
  5. `addr = 2` → lại cần **K0** ở Ngăn `0`, nhưng `K0` vừa bị đá rồi → **MISS**!
  - **AMAT:** `4` miss / `5` lượt $= 0{,}8$ → $2 + 0{,}8 \times 30 = \mathbf{26\text{ ns}}$.

### 4.4. Tự luyện tương tự *(giải nhanh)*
- **Đề (dựa theo bài gốc):** Cùng cache `4` ngăn rỗng (`B = 16`), đọc chuỗi `14, 15, 16, 17, 14`. Lượt nào trúng, vì sao lượt cuối trúng?
- **Hiểu yêu cầu đề:**
  - *Lượt nào trúng (`HIT`)*: khi CPU cần địa chỉ đó thì khối chứa nó **đã nằm sẵn trong đúng ngăn tủ** hay chưa (chưa có = `MISS`).
- **Giải nhanh:** `14` (K0, N0 → **MISS**), `15` (K0, N0 → **HIT**), `16` (K1, N1 → **MISS**), `17` (K1, N1 → **HIT**), `14` (K0, N0 → **HIT** vì `K1` nằm ở Ngăn `1`, **không đá** `K0`!).

---

## Tóm tắt công thức Nhóm 1

| Đại lượng | Công thức | Lưu ý đơn vị / biên |
| :--- | :--- | :--- |
| Bước lượng tử ADC | $q = V_{\text{ref}} / 2^N$ | Đổi `V` ↔ `mV` nhất quán |
| Mã ADC (lấy phần nguyên) | $\text{clip}(\lfloor V_{\text{in}}/q \rfloor, 0, 2^N - 1)$ | Đọc kỹ quy ước làm tròn hay cắt phần nguyên |
| Dung lượng mẫu | $\text{samples} \times \text{bytes\_per\_sample}$ | Mẫu 12-bit lưu ô 16-bit → `2 byte` |
| Thời gian & Duty timer | $T = \text{ticks}\cdot T_{\text{tick}},\ f=1/T,\ D=T_{\text{high}}/T$ | Hiệu modulo $M$ khi ≤ 1 lần tràn |
| Ánh xạ cache trực tiếp | $\text{block}=\lfloor a/B\rfloor,\ \text{line}=\text{block}\bmod N$ | Luôn ghi khối hiện tại trong dòng |
| AMAT | $t_{\text{hit}} + \text{miss\_rate}\times \text{miss\_penalty}$ | Miss rate tính theo `[0..1]` |

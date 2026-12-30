# Giáo án ôn tập CK1 — CE118 *(Bám sát thông báo cô Hồ Ngọc Diễm, 30/12/2026)*

> **Tóm tắt 30 giây về đề thi thật:**
> - **Đồ án: `5` điểm** *(đã báo cáo tại lớp → không làm trong đề thi)*.
> - **Đề thi: `5` điểm** = **Trắc nghiệm** *(hiểu, phân tích, vận dụng — cả **4 chương**)* + **Tự luận** *(chỉ **Chương 1, 2, 3** — trọng tâm: **thiết kế mạch cho giải thuật dựa trên Controller và Datapath**)*.
> - **Quy chế:** **KHÔNG mang tài liệu** → bắt buộc thuộc lòng bảng kích thích FF, công thức `Ripple`/`RAM`/`Pipeline` và khuôn vẽ `ASM → Datapath + Controller`.
> - **Lịch hỏi đáp online với cô:** **Thứ hai `4/1` lúc `13:30`** *(thông báo ghi `4/1/2026`, nhớ kiểm tra lại với lớp vì hôm nay `30/12/2026` → có thể cô gõ nhầm `4/1/2027`!)*.

---

## 1. Chiến lược phân bổ thời gian *(theo đúng tỷ trọng đề)*

| Phần ôn | Mức ưu tiên | Vì sao | Tài liệu dùng ngay |
| :--- | :---: | :--- | :--- |
| **Ch. 1 — Mạch tuần tự & FSM** *(phân tích, thiết kế, tổng hợp)* | **★★★★★** | Có cả **TN lẫn TL** | [00 Nhập môn](00_nhap_mon_ce118.html) · [Chương 1](chuong_01.html) · [Gajski C1](06_bai_tap_gajski_c1.html) |
| **Ch. 2 — Thanh ghi, RF, RAM, Datapath & CU** | **★★★★★** | Có cả **TN lẫn TL** *(đúng khuôn đề!)* | [Chương 2](chuong_02.html) · [Gajski C2](07_bai_tap_gajski_c2.html) |
| **Ch. 3 — FSMD, ASM, Sharing, Chaining/Multicycling/Pipeline** | **★★★★★** | **Trọng tâm số 1 của Tự luận!** | [Chương 3](chuong_03.html) · [Gajski C3](08_bai_tap_gajski_c3.html) |
| **Ch. 4 — Quy trình thiết kế CPU, CISC vs RISC** | **★★★☆☆** | Chủ yếu ôn **TN** *(hiểu, phân tích, vận dụng)* | [Chương 4](chuong_04.html) · [Gajski C4](09_bai_tap_gajski_c4.html) |

---

## 2. Lộ trình học **5 buổi** *(từ `30/12` → buổi Q&A `4/1` lúc `13:30`)*

### Buổi 1 (`30–31/12`, ~2 giờ) — Chốt **Chương 1**: Phân tích & Tổng hợp FSM
- **Mục tiêu:** Tự tay làm được bài thiết kế FSM từ A → Z không nhìn tài liệu.
- **Việc cần làm:**
  1. *(15 phút)* Đọc lại [Bảng kích thích D/T/SR/JK](chuong_01.html#bang-dac-trung-va-bang-kich-thich-4-loai-flip-flop) và thuộc 4 dòng **`0→0`, `0→1`, `1→0`, `1→1`**.
  2. *(35 phút)* Tự làm lại **không nhìn đáp án**: [Bài tổng hợp 1 (4→3 trạng thái, K-map D & JK)](05_bai_tap_tong_hop_tu_a_den_z.html#bai-1-tu-thiet-ke-bo-dem-vong-0-1-2-0-tu-a-z).
  3. *(40 phút)* Luyện 3 bài kinh điển trong [Gajski C1](06_bai_tap_gajski_c1.html): **`6.11`** *(phân tích mạch)*, **`6.12 / 6.13`** *(rút gọn trạng thái)*, **`6.16`** *(bộ đếm D/SR/JK/T)*.
  4. *(30 phút)* Làm [Trắc nghiệm Chương 1 (30 câu)](../trac_nghiem/chuong_01.html).

### Buổi 2 (`1/1`, ~2 giờ) — Chốt **Chương 2**: Lưu trữ + Datapath & Control Unit
- **Mục tiêu:** Thuộc 4 kiểu thành phần lưu trữ, ghép RAM chuẩn xác và hiểu luồng `Datapath ↔ Control Unit`.
- **Việc cần làm:**
  1. *(20 phút)* Xem 4 hình mới trong [Chương 2](chuong_02.html): **`SRwPL`**, **Sync vs Ripple & BCD**, **Register-file 3-port & RAM (`CS, RWS`)**, **con trỏ Stack/FIFO**.
  2. *(35 phút)* Tự làm lại **Bài tổng hợp 2** ([RAM `64K×16`, Ripple `4-bit`, Stack/FIFO](05_bai_tap_tong_hop_tu_a_den_z.html#bai-2-rap-ram-64k-16-bo-dem-ripple-theo-doi-stack-fifo)).
  3. *(35 phút)* Luyện [Gajski C2](07_bai_tap_gajski_c2.html): **`7.1`** *(dạng sóng `Set/Reset`)*, **`7.5`** *(rotate)*, **`7.12`** *(bộ đếm)*, **`7.16 (a–d)`** *(mở rộng RAM)*, **`7.17–7.18`** *(Stack/FIFO)*.
  4. *(30 phút)* Làm [Trắc nghiệm Chương 2 (30 câu)](../trac_nghiem/chuong_02.html).

### Buổi 3 (`2/1`, ~2,5 giờ) — **Trọng tâm Tự luận — Chương 3**: ASM, FSMD & Sharing
- **Mục tiêu:** Biết vẽ đúng **ASM / State-action table** từ 1 giải thuật và tối ưu chi phí bằng **sharing**.
- **Việc cần làm:**
  1. *(20 phút)* Nắm chắc **2 quy tắc ASM**, mô hình **FSMD** (`f_C, f_D, h_C, h_D`), định nghĩa **Lifetime** (*bắt đầu ở `write state + 1`!*).
  2. *(45 phút)* Tự làm lại **Bài tổng hợp 3** ([ASAP/ALAP/RC + Left-Edge](05_bai_tap_tong_hop_tu_a_den_z.html#bai-3-tu-doan-code-nho-lifetime-left-edge-lap-lich-asap-alap-rc)).
  3. *(55 phút)* Luyện [Gajski C3](08_bai_tap_gajski_c3.html): **`8.4`, `8.5`, `8.7`** *(vẽ ASM)*, **`8.10`** *(Left-Edge)*, **`8.11`** *(Graph partitioning trọng số `s/d`)*, **`8.20 & 8.22`** *(lập lịch ASAP/ALAP/RC)*.
  4. *(30 phút)* Làm [Trắc nghiệm Chương 3 (30 câu)](../trac_nghiem/chuong_03.html) — nhớ kỹ phân biệt **Chaining** *(nhiều phép trong 1 nhịp)* vs **Multicycling** *(1 phép qua nhiều nhịp)* vs **Pipelining** *(Unit/Control/Datapath)*.

### Buổi 4 (`3/1`, ~1,5 giờ) — Chốt **Chương 4** *(Trắc nghiệm)*
- **Mục tiêu:** Không mất điểm trắc nghiệm ở phần ISA, Addressing modes, CISC vs RISC, Pipeline.
- **Việc cần làm:**
  1. *(25 phút)* Xem lại bảng **so sánh số trường địa chỉ**, **6 chế độ định địa chỉ** *(phân biệt kỹ `Relative` vs `Indexed`, `Direct` vs `Indirect`)*, bảng **CISC vs RISC**.
  2. *(35 phút)* Tự làm **Bài tổng hợp 4** ([Pipeline `4n` vs `n+3` & Data-Forwarding](05_bai_tap_tong_hop_tu_a_den_z.html#bai-4-chay-code-tren-cpu-risc-4-tang-pipeline)) + **`9.1`, `9.2`, `9.13`, `9.18`** ở [Gajski C4](09_bai_tap_gajski_c4.html).
  3. *(30 phút)* Làm [Trắc nghiệm Chương 4 (30 câu)](../trac_nghiem/chuong_04.html).

### Buổi 5 (`Sáng 4/1`, ~1 giờ) — Tổng duyệt **Khuôn Tự luận & Vào hỏi đáp cô `13:30`**
- Tập viết lại trên giấy trắng **(không tài liệu)**:
  - Bảng kích thích 4 loại FF (`D, T, SR, JK`)
  - 6 bước khuôn thiết kế `Giải thuật → Controller + Datapath` bên dưới
  - Toàn bộ câu sai khi làm lại 4 bộ trắc nghiệm (chế độ **"Chỉ câu sai"**).

---

## 3. Khuôn vàng làm bài **Tự luận (`Ch.1, 2, 3`) — Thiết kế Controller + Datapath**

Gặp đề *"Cho một giải thuật (vd đếm bit `1`, `GCD`, `while...`, xấp xỉ căn...)"*, cứ làm đúng **6 bước theo thứ tự** là ăn điểm từng phần:

1. **Bước 1 — Đọc giải thuật & liệt kê biến/tín hiệu:** tách rõ **đầu vào dữ liệu (`I_D`)**, **đầu vào điều khiển (`Start`, `Reset`...)**, **biến tạm (`V`)**, **tín hiệu trạng thái (`STAT`, vd `Data ≠ 0`, `x < a`)**, **ngõ ra (`O_D`, `Done`)**.
2. **Bước 2 — Vẽ biểu đồ ASM / lập `State-action table`:** mỗi **State Box** = 1 chu kỳ `CLK`; mọi nhánh từ **Decision Box** phải nối về trạng thái hợp lệ! *(Kiểm tra xem đề yêu cầu **State-based (Moore)** hay **Input-based (Mealy)**.)*
3. **Bước 3 — Tối ưu Datapath (nếu đề yêu cầu):**
   - Xác định **Lifetime** từng biến (`write + 1` → `last read`) → chạy **Left-Edge** hoặc **Compatibility Graph** để gom thanh ghi.
   - Chia sẻ **FU / Bus** nếu các phép toán không chạy cùng state.
4. **Bước 4 — Vẽ sơ đồ khối Datapath:** gồm thanh ghi/Register-file, ALU/bộ dịch/bộ so sánh, các MUX chọn nguồn và đường gửi tín hiệu `Status` về Controller.
5. **Bước 5 — Thiết kế Control Unit (từ FSM của ASM!):** rút gọn trạng thái *(nếu thừa)* → mã hóa trạng thái (`2^m ≥ n`) → chọn loại FF (`D`/`JK`/`T`) → lập bảng kích thích → rút gọn K-map tìm phương trình `FF` và các **tín hiệu điều khiển (`Control word`: `Load`, `WE`, `Sel`, `Done`...)**.
6. **Bước 6 — Kiểm tra lại (1 phút cuối):** đếm thử 1 bộ số nhỏ qua từng chu kỳ `s0 → s1 → ...` xem ra đúng kết quả không!

---

## 4. Tờ "PHẢI THUỘC LÒNG" *(vì KHÔNG mang tài liệu!)*

- **Tần số & chu kỳ:** `f = 1 / T` | `Duty = t_w / T` | `T_clk ≥ t_FF + t_logic + t_su`.
- **4 phương trình đặc trưng FF:** `D: Q+ = D` | `T: Q+ = T ⊕ Q` | `SR: Q+ = S + R'Q (SR=0)` | `JK: Q+ = JQ' + K'Q`.
- **Bảng kích thích `(Q → Q+)`:**
  - `0→0`: `D=0` | `T=0` | `SR=0X` | `JK=0X`
  - `0→1`: `D=1` | `T=1` | `SR=10` | `JK=1X`
  - `1→0`: `D=0` | `T=1` | `SR=01` | `JK=X1`
  - `1→1`: `D=1` | `T=0` | `SR=X0` | `JK=X0`
- **Ripple Counter `N` bit:** `T_min = N × t_pd` | `F_max = 1 / (N × t_pd)`.
- **Mở rộng RAM `D_t×W_t` từ `D_c×W_c`:** số chip = `(D_t / D_c) × (W_t / W_c)` | số bit Decoder = `log2(D_t / D_c)`.
- **Sharing & Scheduling:** `mobility = ALAP − ASAP` | `R_min ≥ max_s (số biến sống tại state s)`.
- **RISC `4` tầng pipeline (`n` lệnh độc lập):** tuần tự `4n` | pipeline `n + 3` | tăng tốc `S = 4n / (n + 3)`.
- **Thứ tự Gray bìa K-map:** **`00, 01, 11, 10`**.

---

## 5. 5 câu hỏi nên hỏi cô ở buổi Google Meet (`Thứ 2, 4/1 lúc 13:30`)
1. Xác nhận lại ngày họp là **Thứ hai `4/1/2027`** đúng không ạ? *(do thông báo đang ghi `4/1/2026`)*
2. Trong **`5` điểm đề thi**, tỷ lệ điểm giữa **Trắc nghiệm** và **Tự luận** là bao nhiêu, và thời gian làm bài là mấy phút?
3. Câu **Tự luận** có yêu cầu vẽ schematic **xuống tới mức cổng logic** cho Controller, hay chỉ cần vẽ **khối Datapath + ASM / bảng Control word + phương trình FF**?
4. Có được mang **máy tính cầm tay** vào phòng thi không?
5. Bài **tối ưu Datapath** trong tự luận có yêu cầu vẽ **Compatibility Graph có trọng số `s/d`**, hay chủ yếu dùng **Left-Edge**?

# Bài tập sách Gajski — Chương 1 CE118 *(Ch. 6: Sequential Logic)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 6.16 Problems (tr. 263–265)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **Mức độ chi tiết:** Dịch & tóm tắt đề tiếng Việt dễ hiểu + giải từng bước rõ ràng (mọi bảng trạng thái & phương trình logic đều đã được kiểm chứng bằng Python).  
> **★ Danh sách CÔ GIAO ôn tập (Chương 6):** **`6.2, 6.9, 6.11, 6.13, 6.19`** *(đều đã có đủ lời giải chi tiết + hình gốc bên dưới!)*.

---

## Bài 6.1 — Tính tần số & duty cycle của xung nhịp `CLK`
- **Đề bài:** Tính **tần số (`f`)** và **hệ số chu kỳ (`duty cycle`)** cho xung nhịp có *(độ rộng mức cao `t_w`, chu kỳ `T`)*:
  - (a) `5 ns` và `20 ns`
  - (b) `10 ns` và `100 ns`
  - (c) `100 ns` và `1 ns`
- **Công thức:** `f = 1 / T` | `Duty cycle = (t_w / T) × 100%` *(trong đó `1 ns = 10⁻⁹ s`)*.
- **Giải từng câu:**
  - **(a)** `f = 1 / (20 × 10⁻⁹) =` **`50 MHz`** | `Duty = 5 / 20 =` **`25%`**.
  - **(b)** `f = 1 / (100 × 10⁻⁹) =` **`10 MHz`** | `Duty = 10 / 100 =` **`10%`**.
  - **(c)** **Không hợp lệ (lỗi đánh máy trong sách gốc)!** Vì độ rộng xung mức cao **`t_w = 100 ns` KHÔNG THỂ lớn hơn chu kỳ `T = 1 ns`** *(duty cycle phải luôn nằm trong `[0%, 100%]`)*. *(Nếu sách đảo thứ tự `t_w = 1 ns, T = 100 ns` thì `f = 10 MHz`, `Duty = 1%`.)*

---

## Bài 6.2 ★ `[ĐỀ CÔ GIAO]` — Vẽ dạng sóng `Q` cho SR-Latch `(a) NOR` và `(b) NAND`
- **Đề bài:** Cho dạng sóng đầu vào **`S, R`** từ `t0` đến `t13` ở **Hình P6.2**. Hãy vẽ dạng sóng ngõ ra **`Q`** cho: **(a) SR-Latch dùng cổng NOR** *(tích cực mức cao)* và **(b) SR-Latch dùng cổng NAND** *(tích cực mức thấp)*.

![Hình P6.2 từ sách Gajski](../hinh/gajski_p6_02.png)

- **Luật nhớ trong 5 giây:**
  - **(a) NOR (tích cực cao):** `SR = 10` → **`Set (Q = 1)`** | `01` → **`Reset (Q = 0)`** | `00` → **`Giữ nguyên`** | `11` → **`CẤM (Q = Q' = 0)`**.
  - **(b) NAND (tích cực thấp — đảo ngược với NOR!):** `SR = 01` → **`Set (Q = 1)`** | `10` → **`Reset (Q = 0)`** | `11` → **`Giữ nguyên`** | `00` → **`CẤM (Q = Q' = 1)`**.

![Lời giải dạng sóng SR-Latch NOR và NAND cho Hình P6.2](../hinh/gajski_p6_02_solution.png)

- **Giải thích các khoảng dễ sai nhất:**
  - **Trước `t0` (`SR = 00`):** NOR đang giữ `0`; NAND rơi vào vùng cấm `00` nên ép **`Q_NAND = 1`**.
  - **`t1 → t2` và `t3 → t4` (`SR = 11`):** NOR rơi vào vùng cấm `11` → **`Q_NOR = 0`**; NAND đang ở chế độ **Giữ** nên giữ nguyên **`0`**!
  - **`t5 → t6` (`SR = 00`):** NOR **Giữ `0`**; NAND vào vùng cấm `00` → **`Q_NAND = 1`**.
  - **`t9 → t10` (`SR = 00`):** NOR **Giữ `1`** (vì trước đó vừa Set ở `t8–t9`); NAND vào vùng cấm `00` → **`Q_NAND = 1`**.
  - **`t11 → t12` (`SR = 11`):** NOR vào vùng cấm `11` → **`Q_NOR = 0`**; NAND **Giữ `1`**!

---

## Bài 6.7 — Suy ra phương trình đặc trưng 4 loại Flip-Flop bằng bìa K-map
- **Đề bài:** Từ bảng đặc trưng của 4 loại Flip-Flop (`SR`, `JK`, `D`, `T`), dùng bìa Karnaugh suy ra phương trình `Q+ = Q(t+1)`.

![Bìa K khoanh màu cho phương trình đặc trưng D, T, SR, JK](../hinh/kmap_gajski_6_7.png)

*Cách đọc hình:* Khung khoanh màu nào ứng đúng với hạng tử cùng màu trong công thức phía trên *(chú ý vòng tím `R'Q` ở `SR` và vòng đỏ `K'Q` ở `JK` **cuộn vòng** nối 2 mép trái–phải!)*.
- **D-FF:** `Q+ = D`
- **T-FF:** `Q+ = T'Q + TQ' = T ⊕ Q`
- **SR-FF:** `Q+ = S + R'Q` *(cấm `SR = 11` nên để `X`)*
- **JK-FF:** `Q+ = JQ' + K'Q`

---

## Bài 6.9 ★ `[ĐỀ CÔ GIAO]` — Phân tích bộ đếm Johnson 4-bit *(Figure P6.9)*
- **Đề bài:** Tìm **(a) bảng trạng thái** và **(b) giản đồ trạng thái** cho mạch tuần tự ở **Hình P6.9**.

![Hình P6.9 từ sách Gajski](../hinh/gajski_p6_09.png)

- **Cách đọc mạch:** 4 D-FF mắc nối tiếp dịch sang phải, nhưng **chân `D` đầu tiên (`Q3`) lấy ngược từ `Q0'`**, và có chân `Reset` tích cực mức thấp (`0` → `0000`).
  - Phương trình trạng thái kế tiếp: **`Q3+ = Q0'`** | **`Q2+ = Q3`** | **`Q1+ = Q2`** | **`Q0+ = Q1`**.
- **(a) Bảng trạng thái đầy đủ *(liệt kê hết từ `0000` đến `1111` — đủ `16` dòng, không bao giờ sợ sót!)*:**
  - *Cách tính từng dòng:* lấy bit cuối **`Q0` đảo ngược** đặt lên đầu (`Q3+ = Q0'`), rồi **dịch 3 bit `Q3 Q2 Q1` sang phải** (`Q2+ Q1+ Q0+ = Q3 Q2 Q1`).

| Hiện tại `Q3 Q2 Q1 Q0` | Kế tiếp `Q3+ Q2+ Q1+ Q0+` | Thuộc vòng nào? |
| :---: | :---: | :--- |
| `0000` | `1000` | **Vòng chính** *(bắt đầu từ `Reset`)* |
| `0001` | `0000` | **Vòng chính** |
| `0010` | `1001` | Vòng phụ *(không chạm khi `Reset`)* |
| `0011` | `0001` | **Vòng chính** |
| `0100` | `1010` | Vòng phụ |
| `0101` | `0010` | Vòng phụ |
| `0110` | `1011` | Vòng phụ |
| `0111` | `0011` | **Vòng chính** |
| `1000` | `1100` | **Vòng chính** |
| `1001` | `0100` | Vòng phụ |
| `1010` | `1101` | Vòng phụ |
| `1011` | `0101` | Vòng phụ |
| `1100` | `1110` | **Vòng chính** |
| `1101` | `0110` | Vòng phụ |
| `1110` | `1111` | **Vòng chính** |
| `1111` | `0111` | **Vòng chính** |

- **(b) Giản đồ trạng thái & chức năng *(lần theo bảng trên sẽ thấy tự tách thành 2 vòng kín riêng biệt!)*:**
  - **Vòng chính *(sau khi `Reset` về `0000` — `8` trạng thái)*:**
    **`0000 → 1000 → 1100 → 1110 → 1111 → 0111 → 0011 → 0001 → 0000`**
  - **Vòng phụ *(nếu bị nhiễu nhảy nhầm vào `8` trạng thái còn lại)*:**
    `0010 → 1001 → 0100 → 1010 → 1101 → 0110 → 1011 → 0101 → 0010`
  - **Kết luận:** Đây là **Bộ đếm Johnson (twisted-ring counter) `4-bit` — modulo `8`**.

---

## Bài 6.11 ★ `[ĐỀ CÔ GIAO]` — Phân tích mạch tuần tự đầy đủ *(Figure P6.11)*
- **Đề bài:** Với mạch ở **Hình P6.11** bên dưới, hãy tìm: **(a)** phương trình kích thích, **(b)** phương trình trạng thái kế tiếp, **(c)** bảng trạng thái/ngõ ra, và **(d)** mô tả giản đồ trạng thái.

![Hình P6.11 từ sách Gajski](../hinh/gajski_p6_11.png)

- **Cách đọc mạch (chậm từng dây):**
  - Cổng XOR bên phải tính **`Q0 ⊕ Q1`**.
  - Cổng XOR bên trái nhận `D` và `(Q0 ⊕ Q1)` ⇒ đặt dây giữa là **`W = D ⊕ Q0 ⊕ Q1`**.
  - `T0` nhận **qua cổng NOT** ⇒ `T0 = W'`; `T1` nhận thẳng **`W`**.
  - Ngõ ra: **`Y1 = Q0`**, **`Y0 = Q1`** *(kiểu **Moore**, chỉ phụ thuộc trạng thái `Q0, Q1`!)*.
- **(a) Phương trình kích thích:**
  - `T0 = (D ⊕ Q0 ⊕ Q1)'`
  - `T1 = D ⊕ Q0 ⊕ Q1`
- **(b) Phương trình trạng thái kế tiếp** *(vì T-FF có `Q+ = T ⊕ Q`)*:
  - `Q0+ = T0 ⊕ Q0 = (D ⊕ Q0 ⊕ Q1)' ⊕ Q0 =` **`(D ⊕ Q1)'`** *(rút gọn cực đẹp vì `Q0 ⊕ Q0 = 0`!)*
  - `Q1+ = T1 ⊕ Q1 = (D ⊕ Q0 ⊕ Q1) ⊕ Q1 =` **`D ⊕ Q0`** *(vì `Q1 ⊕ Q1 = 0`!)*
- **(c) Bảng trạng thái / ngõ ra (`Y1 Y0 = Q0 Q1`):**

| `Q0 Q1` | `D = 0` → `Q0+ Q1+` | `D = 1` → `Q0+ Q1+` | Ngõ ra `Y1 Y0` |
| :---: | :---: | :---: | :---: |
| `00` | `10` | `01` | `00` |
| `01` | `00` | `11` | `01` |
| `10` | `11` | `00` | `10` |
| `11` | `01` | `10` | `11` |

- **(d) Giản đồ trạng thái (đọc nhanh):**
  - Với **`D = 0`:** `00 → 10 → 11 → 01 → 00` *(đếm vòng kiểu **Gray code** 2-bit thuận!)*.
  - Với **`D = 1`:** `00 → 01 → 11 → 10 → 00` *(đếm vòng kiểu **Gray code** 2-bit ngược!)*.
  - ⇒ Đây chính là **bộ đếm mã Gray 2-bit lên/xuống** *(kiểu Moore)*!

---

## Bài 6.12 — Rút gọn trạng thái FSM `8 → 4` *(Figure P6.12)*
- **Đề bài:** Tìm FSM tối thiểu từ bảng trạng thái/ngõ ra 8 trạng thái ở **Hình P6.12**.

![Hình P6.12 từ sách Gajski](../hinh/gajski_p6_12.png)

- **Giải từng bước (gộp theo phân hoạch / Implication Table):**
  - **Bước 1 — Nhóm theo cặp ngõ ra `(Y khi x=0, Y khi x=1)`:**
    - `s0`: `(1, 0)` → Nhóm **`A = {s0}`**
    - `s1, s2, s3`: đều `(0, 0)` → Nhóm **`B = {s1, s2, s3}`**
    - `s4, s5, s6, s7`: đều `(0, 1)` → Nhóm **`C = {s4, s5, s6, s7}`**
    - *(Mọi cặp khác nhóm bị gạch `X` ngay!)*
  - **Bước 2 — Kiểm tra "trạng thái kế tiếp rơi vào nhóm nào?"** *(chỉ cần kiểm trong nhóm `B` và nhóm `C`)*:
    - Trong **`B = {s1, s2, s3}`:**
      - `s1`: `x=0 → s0` (**nhóm `A`**!), `x=1 → s4` (`C`)
      - `s2`: `x=0 → s1` (**nhóm `B`**!), `x=1 → s5` (`C`)
      - `s3`: `x=0 → s1` (**nhóm `B`**!), `x=1 → s5` (`C`)
      - ⇒ **`s1` tách riêng** vì nhảy sang `A`, khác `s2, s3` nhảy sang `B`! Nhóm `B` tách thành **`{s1}`** và **`{s2, s3}`**.
    - Trong **`C = {s4, s5, s6, s7}`:**
      - `s4, s5`: `x=0 → s2` (`{s2, s3}`), `x=1 → s6` (`C`)
      - `s6, s7`: `x=0 → s3` (`{s2, s3}`), `x=1 → s7` (`C`)
      - ⇒ **Cả 4 trạng thái `s4, s5, s6, s7` đều nhảy về đúng cùng nhóm!**
- **Kết quả tối thiểu:** **`8` trạng thái giảm còn `4` trạng thái** *(giảm từ `3` FF xuống chỉ còn **`2` FF**!)*:
  - `S_A = {s0}` | `S_B = {s1}` | `S_C = {s2, s3}` | `S_D = {s4, s5, s6, s7}`.

---

## Bài 6.13 ★ `[ĐỀ CÔ GIAO]` — Rút gọn trạng thái FSM `6 → 3` bằng CẢ 2 cách *(Figure P6.13)*
- **Đề bài:** Rút gọn FSM ở **Hình P6.13** bằng **(a) Phân hoạch trạng thái (State partitioning)** và **(b) Implication Table**.

![Hình P6.13 từ sách Gajski](../hinh/gajski_p6_13.png)

- **(a) Cách 1 — State Partitioning (siêu nhanh!):**
  - **`P0` (nhìn dãy ngõ ra ở `AB = 00, 01, 10`):**
    - `s0, s2` đều cho **`(1, 0, 1)`** → Nhóm `0 = {s0, s2}`
    - `s1, s3, s4, s5` đều cho **`(0, 1, 1)`** → Nhóm `1 = {s1, s3, s4, s5}`
  - **`P1` (xét nhóm kế tiếp khi `AB = 00, 01, 10`):**
    - Nhóm `0`: `s0 → (s4, s2, s1) = (1, 0, 1)` | `s2 → (s1, s0, s3) = (1, 0, 1)` → **Giữ `{s0, s2}`!**
    - Nhóm `1`:
      - `s1 → (s2, s5, s4) = (0, 1, 1)`
      - `s3 → (s2, s5, s4) = (0, 1, 1)`
      - `s4 → (s0, s5, s1) = (0, 1, 1)`
      - **`s5 → (s2, s4, s2) = (0, 1, 0)`** ← **KHÁC ở cột `AB = 10`!** ⇒ Tách **`s5`** ra đứng riêng!
  - **`P2`:** kiểm tra lại `s1, s3, s4` trên `{0:{s0,s2}, 1:{s1,s3,s4}, 2:{s5}}`: cả 3 đều ra `(0, 2, 1)` → **DỪNG!**
- **(b) Cách 2 — Implication Table:**
  - Vòng 1: gạch `X` mọi cặp nối giữa `{s0, s2}` và `{s1, s3, s4, s5}` (khác output).
  - Vòng 2: các ô còn sống `(s2, s0)`, `(s3, s1)`, `(s4, s1)`, `(s4, s3)` đều chỉ kéo theo các cặp cùng nhóm; riêng `(s5, s1)`, `(s5, s3)`, `(s5, s4)` khi `AB = 10` kéo theo **`(s4, s2)` hoặc `(s1, s2)`** — đều **đã bị gạch `X`!**
  - Vòng 3: gạch `X` cả 3 ô dính `s5` → không gạch thêm được nữa → dừng!
- **Kết quả:** **`6` trạng thái giảm còn `3` trạng thái:** **`{s0, s2}`**, **`{s1, s3, s4}`**, **`{s5}`** *(cần `2` FF)*.

---

## Bài 6.14 — Mã hóa trạng thái bằng 3 cách *(Figure P6.14)*
- **Đề bài:** Cho giản đồ trạng thái **5 trạng thái (`s0..s4`)** ở **Hình P6.14**. Tìm mã hóa theo: **(a) Minimum-bit-change**, **(b) Prioritized adjacency**, **(c) One-hot**.

![Hình P6.14 từ sách Gajski](../hinh/gajski_p6_14.png)

- **Đọc các cung chuyển chính từ hình:**
  - `s0`: `0→s0`, `1→s1`
  - `s1`: `0→s2`, `1→s3`
  - `s2`: `0→s0`, `1→s3`
  - `s3`: `0→s4`, `1→s3`
  - `s4`: `0→s0`, `1→s3`
- **(a) Minimum-bit-change (dùng `3` FF):** chọn mã sao cho các cặp có **nhiều mũi tên qua lại nhất** (`s3 ↔ s4`, `s1 → s3`, `s2 → s3`, `s2 → s0`, `s4 → s0`) cách nhau đúng **1 bit** (*Hamming = 1*):
  - Ví dụ tốt: `s0 = 000`, `s1 = 001`, `s2 = 010`, `s3 = 011`, `s4 = 100` *(hoặc tối ưu hơn cho cạnh `s3–s4`: `s0=000, s1=010, s2=001, s3=011, s4=111` — khi đó `s0→s1`, `s2→s0`, `s2→s3`, `s1→s3`, `s3→s4` đều chỉ đổi **1 bit**!)*.
- **(b) Prioritized adjacency (dùng `3` FF):**
  - *Mức 1 (cùng trạng thái kế tiếp với cùng đầu vào):* `s2` và `s4` (cùng `0→s0`, `1→s3`), `s1, s2, s3, s4` (cùng `1→s3`).
  - *Mức 2 (cùng cha):* `(s0, s3)` từ `s2, s4`; `(s2, s3)` từ `s1`; `(s0, s1)` từ `s0`.
  - Chọn mã thỏa nhiều cặp kề nhau nhất: **`s0 = 000`, `s1 = 101`, `s2 = 001`, `s3 = 011`, `s4 = 010`** *(cặp `s2–s4` cùng mã gần, `s2–s3`, `s3–s4`, `s1–s3`, `s0–s2`, `s0–s4` đều cách đúng `1` bit!)*.
- **(c) One-hot (dùng `5` FF — mỗi trạng thái 1 bit `1`):**
  - `s0 = 00001` | `s1 = 00010` | `s2 = 00100` | `s3 = 01000` | `s4 = 10000`.
  - *(Đánh đổi: logic đơn giản, chạy nhanh nhất nhưng tốn `5` FF thay vì `3` FF.)*

---

## Bài 6.16 — Bộ đếm `0, 1, 3, 6, 10, 15, 0...` với cả 4 loại Flip-Flop
- **Đề bài:** Thiết kế bộ đếm theo chu trình `0 → 1 → 3 → 6 → 10 → 15 → 0` dùng mã nhị phân tự nhiên (`4` FF: `Q3 Q2 Q1 Q0`) với **(a) D-FF**, **(b) SR-FF**, **(c) JK-FF**, **(d) T-FF**.
- **Bảng chuyển trạng thái & kích thích** *(10 trạng thái không dùng còn lại là `X` — don't care!)*:

| Hiện tại `Q3..Q0` | Kế tiếp `Q+` | `D3 D2 D1 D0` | `S3R3` `S2R2` `S1R1` `S0R0` | `J3K3` `J2K2` `J1K1` `J0K0` | `T3 T2 T1 T0` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0000` (`0`) | `0001` (`1`) | `0001` | `0X 0X 0X 10` | `0X 0X 0X 1X` | `0001` |
| `0001` (`1`) | `0011` (`3`) | `0011` | `0X 0X 10 X0` | `0X 0X 1X X0` | `0010` |
| `0011` (`3`) | `0110` (`6`) | `0110` | `0X 10 X0 01` | `0X 1X X0 X1` | `0101` |
| `0110` (`6`) | `1010` (`10`) | `1010` | `10 01 X0 0X` | `1X X1 X0 0X` | `1100` |
| `1010` (`10`) | `1111` (`15`) | `1111` | `X0 10 X0 10` | `X0 1X X0 1X` | `0101` |
| `1111` (`15`) | `0000` (`0`) | `0000` | `01 01 01 01` | `X1 X1 X1 X1` | `1111` |

- **Phương trình rút gọn** *(đã kiểm chứng đúng trên cả 6 trạng thái hợp lệ bằng Python!)*:
  - **(a) D-FF:** `D3 = Q0' Q1` | `D2 = Q1 Q2'` | `D1 = Q0 Q2' + Q0' Q1` | `D0 = Q1' + Q0' Q3`
  - **(b) SR-FF:** `S3 = Q0' Q1, R3 = Q0` | `S2 = Q1 Q2', R2 = Q2` | `S1 = Q0 Q1', R1 = Q0 Q2` | `S0 = Q0' Q2', R0 = Q0 Q1`
  - **(c) JK-FF *(gọn nhất!)*:** `J3 = Q2, K3 = Q0` | `J2 = Q1, K2 = 1` | `J1 = Q0, K1 = Q0 Q2` | `J0 = Q2', K0 = Q1`
  - **(d) T-FF:** `T3 = Q2` | `T2 = Q1` | `T1 = Q0 Q2 + Q0 Q1'` | `T0 = Q3 + Q0 Q1 + Q0' Q2'`

---

## Bài 6.18 — Mạch kiểm tra chẵn lẻ (Parity Checker) có `Reset` bất đồng bộ
- **Đề bài:** Thiết kế mạch đếm số bit `1` trong luồng đầu vào `X`. Xuất **`Y = 1`** nếu đã nhận **số lẻ** các bit `1`. Có tín hiệu **`Reset` bất đồng bộ** đưa về trạng thái đầu. Dùng **(a) D**, **(b) JK**, **(c) T**.
- **Mô hình FSM (Moore — chỉ cần `2` trạng thái = `1` FF `Q`):**
  - `S_even (Q = 0, Y = 0)`: đang có số **chẵn** bit `1`.
  - `S_odd  (Q = 1, Y = 1)`: đang có số **lẻ** bit `1`.
  - Quy luật: gặp `X = 0` → giữ nguyên `Q`; gặp `X = 1` → **đảo bit `Q`** (`Q+ = Q ⊕ X`).
- **Phương trình cho từng loại FF** *(nối `Reset` vào chân bất đồng bộ `Clear`/`Reset` của FF)*:
  - **(a) D-FF:** **`D = Q ⊕ X`**, `Y = Q`.
  - **(b) JK-FF:** **`J = X, K = X`** *(đúng chế độ giữ khi `00`, đảo khi `11`!)*, `Y = Q`.
  - **(c) T-FF *(đẹp nhất!)*:** **`T = X`**, `Y = Q`.

---

## Bài 6.19 ★ `[ĐỀ CÔ GIAO]` — Thiết kế mạch nhận diện chuỗi có **ít nhất 3 bit `1`**
- **Đề bài:** Thiết kế mạch có ngõ vào **`X`**, ngõ ra **`Y`**, và tín hiệu **`Reset`** bất đồng bộ. Mạch bật **`Y = 1`** nếu tín hiệu `X` đã bằng **`1` ít nhất 3 chu kỳ clock** *(không nhất thiết liên tiếp!)* kể từ khi nhả `Reset`.
  - **(a)** Vẽ/mô tả giản đồ trạng thái. **(b)** Rút gọn số trạng thái. **(c)** Mã hóa trạng thái giảm logic tổ hợp. **(d)** Viết phương trình & mô tả sơ đồ mạch bằng **`D-FF`**.
- **(a) Giản đồ trạng thái (Moore — 4 trạng thái đếm số lượng bit `1` đã gặp):**
  - `s0` *(`0` bit `1`, `Y = 0`)*: `X = 0 → s0` | `X = 1 → s1`
  - `s1` *(`1` bit `1`, `Y = 0`)*: `X = 0 → s1` | `X = 1 → s2`
  - `s2` *(`2` bit `1`, `Y = 0`)*: `X = 0 → s2` | `X = 1 → s3`
  - `s3` *(`≥ 3` bit `1`, **`Y = 1`**)*: `X = 0 → s3` | `X = 1 → s3` *(kẹt luôn ở `s3` đến khi bấm `Reset`!)*
- **(b) Rút gọn trạng thái:** Cả 4 trạng thái **đã tối thiểu** (`s3` khác output `Y=1`; `s0, s1, s2` cần số lượng bit `1` khác nhau để tới `s3` → không gộp được cặp nào!).
- **(c) Mã hóa trạng thái (chọn mã Gray để giảm logic):**
  - **`s0 = 00`** | **`s1 = 01`** | **`s2 = 11`** | **`s3 = 10`** *(lợi thế: `Y = Q1 Q0'` chỉ 1 cổng AND!)*.
- **(d) Bìa K khoanh màu & phương trình `D-FF` *(đã kiểm chứng khớp cả 8/8 dòng bằng Python!)*:**

![Bìa K khoanh màu cho Gajski 6.19: D1, D0, Y](../hinh/kmap_gajski_6_19.png)

  - **`D1 = Q1 Q0' + Q1 X' + Q0 X`**
  - **`D0 = Q1' Q0 + Q1' X + Q0 X'`**
  - **`Y  = Q1 Q0'`**
  - *Sơ đồ mạch:* gồm **`2` D-FF (`Q1, Q0`)** có chung `CLK` và nối `Reset` vào chân bất đồng bộ (`Clear`) của cả hai; phía trước ghép các cổng AND/OR/NOT tính `D1, D0` và 1 cổng AND tính `Y = Q1 Q0'`.

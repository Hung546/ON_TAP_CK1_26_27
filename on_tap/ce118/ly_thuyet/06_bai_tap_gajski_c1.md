# Bài tập sách Gajski — Chương 1 CE118 *(Ch. 6: Sequential Logic)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 6.16 Problems (tr. 263–265)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **Mức độ chi tiết:** Dịch & tóm tắt đề tiếng Việt dễ hiểu + giải từng bước rõ ràng (mọi bảng trạng thái & phương trình logic đều đã được kiểm chứng bằng Python).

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

## Bài 6.7 — Suy ra phương trình đặc trưng 4 loại Flip-Flop bằng bìa K-map
- **Đề bài:** Từ bảng đặc trưng của 4 loại Flip-Flop (`SR`, `JK`, `D`, `T`), dùng bìa Karnaugh suy ra phương trình `Q+ = Q(t+1)`.
- **Giải từng loại (hàng `Q`, cột là đầu vào):**
  1. **D-FF:** `D = 0 → Q+ = 0`; `D = 1 → Q+ = 1` ⇒ **`Q+ = D`**.
  2. **T-FF:** `(T=0, Q=0)→0`; `(0,1)→1`; `(1,0)→1`; `(1,1)→0` ⇒ **`Q+ = T'Q + TQ' = T ⊕ Q`**.
  3. **SR-FF** *(cấm `SR = 11` nên điền `X` ở `SR = 11`!)*:
     - Các ô `Q+ = 1`: `(S=1, R=0, Q=0)`, `(1, 0, 1)`, `(0, 0, 1)` + don't care `(1, 1, 0)`, `(1, 1, 1)`.
     - Gom 4 ô `S = 1` ⇒ `S`; gom 2 ô `R=0, Q=1` ⇒ `R'Q`.
     - Kết quả: **`Q+ = S + R'Q`** *(kèm điều kiện cấm `SR = 0`)*.
  4. **JK-FF:**
     - Các ô `Q+ = 1`: `(J=1, K=0, Q=0)`, `(1, 1, 0)`, `(0, 0, 1)`, `(1, 0, 1)`.
     - Gom `(J=1, Q=0)` ⇒ `JQ'`; gom `(K=0, Q=1)` ⇒ `K'Q`.
     - Kết quả: **`Q+ = JQ' + K'Q`**.

---

## Bài 6.11 — Phân tích mạch tuần tự đầy đủ *(Figure P6.11)*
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

## Bài 6.13 — Rút gọn trạng thái FSM `6 → 3` bằng CẢ 2 cách *(Figure P6.13)*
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

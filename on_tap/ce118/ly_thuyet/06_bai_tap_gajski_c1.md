# Bài tập sách Gajski — Chương 1 CE118 *(Ch. 6: Sequential Logic)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 6.16 Problems (tr. 263–265)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **Mức độ chi tiết:** Dịch & tóm tắt đề tiếng Việt dễ hiểu + giải từng bước hoàn toàn cơ học, không đi tắt, không mẹo XOR (mọi bảng trạng thái & phương trình logic đều đã được kiểm chứng bằng Python).  
> **★ Danh sách CÔ GIAO ôn tập (Chương 6):** **`6.2, 6.9, 6.11, 6.13, 6.19`** *(đều đã có đủ lời giải chi tiết + hình gốc bên dưới!)*.

---

> ### Quy trình tổng quát (áp dụng cho mọi bài Chương 1)
>
> **A. Bài toán Phân tích (cho sơ đồ mạch → tìm bảng/giản đồ trạng thái) — 4 bước cố định:**
> 1. **Đọc phương trình kích thích** cho từng chân vào của Flip-Flop (`D`, `T`, `S/R`, `J/K`) và phương trình ngõ ra (`Y`).
> 2. **Lập bảng chân trị đầy đủ** liệt kê đủ `2^(số FF + số ngõ vào)` dòng (không bỏ sót dòng nào!), rồi tính giá trị từng chân kích thích ở mỗi dòng.
> 3. **Dùng bảng đặc trưng Flip-Flop** (hoặc phương trình `Q+`) để suy ra trạng thái kế tiếp `Q+` cho từng dòng.
> 4. **Gom thành bảng trạng thái rút gọn** và lần theo mũi tên để vẽ/mô tả giản đồ trạng thái (vòng chính trước, rồi chọn trạng thái nhỏ nhất chưa dùng để lần tiếp nếu còn!).
>
> **B. Bài toán Tổng hợp / Thiết kế (cho mô tả chữ → vẽ mạch) — 5 bước cố định:**
> 1. **Xây dựng bảng/giản đồ trạng thái** (xác định rõ Moore hay Mealy, trạng thái ban đầu / `Reset`).
> 2. **Rút gọn trạng thái** (phân hoạch `P0 → P1 → P2...` hoặc bảng kéo theo `Implication Table`) để đạt số trạng thái tối thiểu.
> 3. **Mã hóa trạng thái** sang mã nhị phân (số FF `k = ⌈log2(N)⌉`, chọn mã Gray / tối thiểu đổi bit / liền kề / One-hot tùy yêu cầu).
> 4. **Lập bảng chuyển trạng thái & kích thích đầy đủ** (`hiện tại | ngõ vào → kế tiếp | chân kích thích FF | ngõ ra`), các mã không dùng điền `X`.
> 5. **Lập bìa K-map cho từng chân kích thích và từng ngõ ra**, khoanh nhóm, viết phương trình tối giản và nối mạch.

---

## Bài 6.1 — Tính tần số & duty cycle của xung nhịp `CLK`
- **Đề bài:** Tính **tần số (`f`)** và **hệ số chu kỳ (`duty cycle`)** cho xung nhịp có *(độ rộng mức cao `t_w`, chu kỳ `T`)*:
  - (a) `5 ns` và `20 ns`
  - (b) `10 ns` và `100 ns`
  - (c) `100 ns` và `1 ns`
- **Công thức & quy đổi đơn vị:**
  - `1 ns = 10^-9 s`
  - `1 MHz = 10^6 Hz`
  - `f = 1 / T`
  - `Duty cycle = (t_w / T) × 100%`
- **Giải từng câu (thay số từng bước):**
  - **(a)** `t_w = 5 ns = 5 × 10^-9 s` | `T = 20 ns = 20 × 10^-9 s`
    - `f = 1 / (20 × 10^-9 s) = 0.05 × 10^9 Hz = 50 × 10^6 Hz =` **`50 MHz`**
    - `Duty cycle = (5 ns / 20 ns) × 100% = 0.25 × 100% =` **`25%`**
  - **(b)** `t_w = 10 ns = 10 × 10^-9 s` | `T = 100 ns = 100 × 10^-9 s`
    - `f = 1 / (100 × 10^-9 s) = 0.01 × 10^9 Hz = 10 × 10^6 Hz =` **`10 MHz`**
    - `Duty cycle = (10 ns / 100 ns) × 100% = 0.10 × 100% =` **`10%`**
  - **(c)** `t_w = 100 ns` | `T = 1 ns` → **Không hợp lệ (lỗi đánh máy trong sách gốc)!**
    - Vì độ rộng xung mức cao **`t_w = 100 ns > T = 1 ns`**, mà trong một chu kỳ thì `0 ≤ t_w ≤ T` (duty cycle phải nằm trong `[0%, 100%]`).
    - *(Ghi chú thêm: nếu đề in nhầm thứ tự thành `t_w = 1 ns`, `T = 100 ns` thì `f = 1 / (100 × 10^-9 s) = 10 MHz` và `Duty cycle = (1 / 100) × 100% = 1%`.)*

---

## Bài 6.2 ★ `[ĐỀ CÔ GIAO]` — Vẽ dạng sóng `Q` cho SR-Latch `(a) NOR` và `(b) NAND`
- **Đề bài:** Cho dạng sóng đầu vào **`S, R`** từ `t0` đến `t13` ở **Hình P6.2**. Hãy vẽ dạng sóng ngõ ra **`Q`** cho: **(a) SR-Latch dùng cổng NOR** *(tích cực mức cao)* và **(b) SR-Latch dùng cổng NAND** *(tích cực mức thấp)*.

![Hình P6.2 từ sách Gajski](../hinh/gajski_p6_02.png)

- **Luật tra bảng cơ học (giả sử trạng thái ban đầu trước `t0` là `Q = 0`):**
  - **(a) NOR (tích cực mức cao):**
    - `SR = 00` → Giữ nguyên `Q` trước đó
    - `SR = 01` → Reset → `Q = 0`
    - `SR = 10` → Set → `Q = 1`
    - `SR = 11` → Cấm → `Q = 0` *(cả `Q = Q' = 0`)*
  - **(b) NAND (tích cực mức thấp):**
    - `SR = 00` → Cấm → `Q = 1` *(cả `Q = Q' = 1`)*
    - `SR = 01` → Set → `Q = 1`
    - `SR = 10` → Reset → `Q = 0`
    - `SR = 11` → Giữ nguyên `Q` trước đó

- **Bảng dò từng khoảng thời gian từ trái sang phải (`< t0` đến `> t13`):**

| Khoảng thời gian | `S` | `R` | Luật NOR → `Q_NOR` | Luật NAND → `Q_NAND` |
| :---: | :---: | :---: | :--- | :--- |
| `< t0` | `0` | `0` | Giữ `Q_đầu = 0` → **`0`** | Cấm `00` → **`1`** |
| `t0 → t1` | `1` | `0` | Set (`10`) → **`1`** | Reset (`10`) → **`0`** |
| `t1 → t2` | `1` | `1` | Cấm `11` → **`0`** | Giữ (`0` từ `t0→t1`) → **`0`** |
| `t2 → t3` | `1` | `0` | Set (`10`) → **`1`** | Reset (`10`) → **`0`** |
| `t3 → t4` | `1` | `1` | Cấm `11` → **`0`** | Giữ (`0` từ `t2→t3`) → **`0`** |
| `t4 → t5` | `0` | `1` | Reset (`01`) → **`0`** | Set (`01`) → **`1`** |
| `t5 → t6` | `0` | `0` | Giữ (`0` từ `t4→t5`) → **`0`** | Cấm `00` → **`1`** |
| `t6 → t7` | `1` | `0` | Set (`10`) → **`1`** | Reset (`10`) → **`0`** |
| `t7 → t8` | `1` | `1` | Cấm `11` → **`0`** | Giữ (`0` từ `t6→t7`) → **`0`** |
| `t8 → t9` | `1` | `0` | Set (`10`) → **`1`** | Reset (`10`) → **`0`** |
| `t9 → t10` | `0` | `0` | Giữ (`1` từ `t8→t9`) → **`1`** | Cấm `00` → **`1`** |
| `t10 → t11` | `0` | `1` | Reset (`01`) → **`0`** | Set (`01`) → **`1`** |
| `t11 → t12` | `1` | `1` | Cấm `11` → **`0`** | Giữ (`1` từ `t10→t11`) → **`1`** |
| `t12 → t13` | `1` | `0` | Set (`10`) → **`1`** | Reset (`10`) → **`0`** |
| `> t13` | `0` | `0` | Giữ (`1` từ `t12→t13`) → **`1`** | Cấm `00` → **`1`** |

- **Vẽ dạng sóng dựa thẳng vào 2 cột `Q_NOR` và `Q_NAND` ở bảng trên:**

![Lời giải dạng sóng SR-Latch NOR và NAND cho Hình P6.2](../hinh/gajski_p6_02_solution.png)

- **Chỗ dễ sai nhất cần liếc kiểm tra lại:**
  - NOR chỉ bị ép về `0` khi `SR = 11` (`t1→t2`, `t3→t4`, `t7→t8`, `t11→t12`); khi `SR = 00` thì **giữ giá trị trước đó** (`<t0` giữ `0`, `t5→t6` giữ `0`, `t9→t10` giữ `1`, `>t13` giữ `1`).
  - NAND chỉ bị ép lên `1` khi `SR = 00` (`<t0`, `t5→t6`, `t9→t10`, `>t13`); khi `SR = 11` thì **giữ giá trị trước đó** (`t1→t2` giữ `0`, `t3→t4` giữ `0`, `t7→t8` giữ `0`, `t11→t12` giữ `1`).

---

## Bài 6.7 — Suy ra phương trình đặc trưng 4 loại Flip-Flop bằng bìa K-map
- **Đề bài:** Từ bảng đặc trưng đầy đủ của 4 loại Flip-Flop (`D`, `T`, `SR`, `JK`), lập bìa Karnaugh để suy ra phương trình `Q+ = Q(t+1)`.

- **Bước 1 — Lập đầy đủ bảng đặc trưng (4 dòng cho D/T, 8 dòng cho SR/JK):**

**1. D-FF (4 dòng)**

| `Q` | `D` | `Q+` | Ý nghĩa |
| :---: | :---: | :---: | :--- |
| `0` | `0` | `0` | Nạp `0` |
| `0` | `1` | `1` | Nạp `1` |
| `1` | `0` | `0` | Nạp `0` |
| `1` | `1` | `1` | Nạp `1` |

**2. T-FF (4 dòng)**

| `Q` | `T` | `Q+` | Ý nghĩa |
| :---: | :---: | :---: | :--- |
| `0` | `0` | `0` | Giữ nguyên |
| `0` | `1` | `1` | Đảo bit |
| `1` | `0` | `1` | Giữ nguyên |
| `1` | `1` | `0` | Đảo bit |

**3. SR-FF (8 dòng)**

| `Q` | `S` | `R` | `Q+` | Ý nghĩa |
| :---: | :---: | :---: | :---: | :--- |
| `0` | `0` | `0` | `0` | Giữ nguyên |
| `0` | `0` | `1` | `0` | Reset |
| `0` | `1` | `0` | `1` | Set |
| `0` | `1` | `1` | `X` | Cấm (`don't care`) |
| `1` | `0` | `0` | `1` | Giữ nguyên |
| `1` | `0` | `1` | `0` | Reset |
| `1` | `1` | `0` | `1` | Set |
| `1` | `1` | `1` | `X` | Cấm (`don't care`) |

**4. JK-FF (8 dòng)**

| `Q` | `J` | `K` | `Q+` | Ý nghĩa |
| :---: | :---: | :---: | :---: | :--- |
| `0` | `0` | `0` | `0` | Giữ nguyên |
| `0` | `0` | `1` | `0` | Reset |
| `0` | `1` | `0` | `1` | Set |
| `0` | `1` | `1` | `1` | Đảo bit |
| `1` | `0` | `0` | `1` | Giữ nguyên |
| `1` | `0` | `1` | `0` | Reset |
| `1` | `1` | `0` | `1` | Set |
| `1` | `1` | `1` | `0` | Đảo bit |

- **Bước 2 — Đưa từng giá trị `Q+` vào bìa K-map (chú ý thứ tự cột `SR`, `JK` là `00, 01, 11, 10`):**

![Bìa K khoanh màu cho phương trình đặc trưng D, T, SR, JK](../hinh/kmap_gajski_6_7.png)

- **Bước 3 — Đọc phương trình từ các vòng khoanh màu trên bìa:**
  - **D-FF:** `Q+ = D`
  - **T-FF:** `Q+ = T'Q + TQ' = T ⊕ Q`
  - **SR-FF:** `Q+ = S + R'Q` *(tận dụng 2 ô `X` ở cột `SR = 11` để khoanh khối `2×2` thành `S`; vòng tím `R'Q` cuộn nối 2 cột `00` và `10` ở hàng `Q = 1`!)*
  - **JK-FF:** `Q+ = JQ' + K'Q` *(vòng xanh `JQ'` nối 2 ô `11, 10` ở hàng `Q = 0`; vòng đỏ `K'Q` cuộn nối 2 cột `00` và `10` ở hàng `Q = 1`!)*

---

## Bài 6.9 ★ `[ĐỀ CÔ GIAO]` — Phân tích bộ đếm Johnson 4-bit *(Figure P6.9)*
- **Đề bài:** Tìm **(a) bảng trạng thái** và **(b) giản đồ trạng thái** cho mạch tuần tự ở **Hình P6.9**.

![Hình P6.9 từ sách Gajski](../hinh/gajski_p6_09.png)

- **Bước 1 — Đọc phương trình kích thích và trạng thái kế tiếp (từ trái sang phải):**
  - Mỗi ô là D-FF nên `Q_i+ = D_i`.
  - Dây phản hồi từ `Q0'` vòng về chân `D` của FF đầu tiên (`Q3`); 3 FF sau nhận trực tiếp ngõ ra FF liền trước; chân `Reset` tích cực mức thấp (đưa về `0000`).
  - Phương trình trạng thái kế tiếp:
    - `Q3+ = Q0'`
    - `Q2+ = Q3`
    - `Q1+ = Q2`
    - `Q0+ = Q1`

- **(a) Bước 2 — Lập bảng trạng thái đầy đủ `16` dòng (`0000` đến `1111`, không bỏ sót dòng nào):**
  - *Thao tác cơ học cho từng dòng:* lấy bit cuối `Q0` **đảo ngược** đặt lên vị trí đầu (`Q3+`), sau đó **dịch 3 bit `Q3 Q2 Q1` sang phải** (`Q2+ Q1+ Q0+`).

| STT | Hiện tại `Q3 Q2 Q1 Q0` | `Q3+ = Q0'` | `Q2+ Q1+ Q0+ = Q3 Q2 Q1` | Kế tiếp `Q3+ Q2+ Q1+ Q0+` | Thuộc vòng |
| :---: | :---: | :---: | :---: | :---: | :--- |
| 0 | `0000` | `1` | `000` | `1000` | **Vòng chính** *(từ `Reset`)* |
| 1 | `0001` | `0` | `000` | `0000` | **Vòng chính** |
| 2 | `0010` | `1` | `001` | `1001` | Vòng phụ *(bắt đầu tìm)* |
| 3 | `0011` | `0` | `001` | `0001` | **Vòng chính** |
| 4 | `0100` | `1` | `010` | `1010` | Vòng phụ |
| 5 | `0101` | `0` | `010` | `0010` | Vòng phụ |
| 6 | `0110` | `1` | `011` | `1011` | Vòng phụ |
| 7 | `0111` | `0` | `011` | `0011` | **Vòng chính** |
| 8 | `1000` | `1` | `100` | `1100` | **Vòng chính** |
| 9 | `1001` | `0` | `100` | `0100` | Vòng phụ |
| 10 | `1010` | `1` | `101` | `1101` | Vòng phụ |
| 11 | `1011` | `0` | `101` | `0101` | Vòng phụ |
| 12 | `1100` | `1` | `110` | `1110` | **Vòng chính** |
| 13 | `1101` | `0` | `110` | `0110` | Vòng phụ |
| 14 | `1110` | `1` | `111` | `1111` | **Vòng chính** |
| 15 | `1111` | `0` | `111` | `0111` | **Vòng chính** |

- **(b) Bước 3 — Lần theo từng mũi tên để tìm giản đồ trạng thái:**
  - **Lần Vòng chính (bắt đầu từ trạng thái `Reset` là `0000`, đánh dấu từng dòng đã đi qua):**
    - `0000 → 1000 → 1100 → 1110 → 1111 → 0111 → 0011 → 0001 → 0000` *(đã đi qua đúng `8` trạng thái: `0, 8, 12, 14, 15, 7, 3, 1`)*.
  - **Lần Vòng phụ (quét bảng từ trên xuống, chọn dòng NHỎ NHẤT chưa được đánh dấu là `0010`):**
    - `0010 → 1001 → 0100 → 1010 → 1101 → 0110 → 1011 → 0101 → 0010` *(đi qua nốt `8` trạng thái còn lại: `2, 9, 4, 10, 13, 6, 11, 5`)*.
  - Kiểm tra tổng: `8 + 8 = 16` trạng thái, phủ kín 100% bảng, không trùng lặp!
  - **Kết luận:** Đây là **Bộ đếm Johnson (twisted-ring counter) `4-bit` — modulo `8`**.

---

## Bài 6.11 ★ `[ĐỀ CÔ GIAO]` — Phân tích mạch tuần tự đầy đủ *(Figure P6.11)*
- **Đề bài:** Với mạch ở **Hình P6.11** bên dưới, hãy tìm: **(a)** phương trình kích thích, **(b)** phương trình trạng thái kế tiếp, **(c)** bảng trạng thái/ngõ ra, và **(d)** mô tả giản đồ trạng thái.

![Hình P6.11 từ sách Gajski](../hinh/gajski_p6_11.png)

- **Bước 1 — Lần từng dây để đọc đúng cổng logic:**
  - Cổng XOR bên phải nhận `Q0` và `Q1` → ngõ ra là `Q0 ⊕ Q1`.
  - Cổng XOR bên trái nhận `D` và `(Q0 ⊕ Q1)` → đặt dây giữa là **`W = D ⊕ (Q0 ⊕ Q1) = D ⊕ Q0 ⊕ Q1`**.
  - Dây `W` đi qua **cổng NOT** vào chân `T0` → `T0 = W'`.
  - Dây `W` đi **thẳng** vào chân `T1` → `T1 = W`.
  - Ngõ ra: **`Y1 = Q0`** và **`Y0 = Q1`** *(kiểu **Moore**, vì chỉ phụ thuộc trạng thái `Q0, Q1`, không phụ thuộc trực tiếp `D`)*.

- **(a) Phương trình kích thích:**
  - `T0 = (D ⊕ Q0 ⊕ Q1)'`
  - `T1 = D ⊕ Q0 ⊕ Q1`

- **(b) Tìm bảng trạng thái & phương trình trạng thái kế tiếp (theo CẢ 2 cách!):**

  **Cách 1 — Bảng chân trị cơ học đủ `8` dòng (an toàn tuyệt đối, KHÔNG cần bất kỳ mẹo XOR nào!):**
  - Với T-FF: `T = 0` thì giữ nguyên `Q+ = Q`; `T = 1` thì đảo `Q+ = Q'` (tức `Q+ = T ⊕ Q`).

| `Q0` | `Q1` | `D` | `Q0 ⊕ Q1` | `W = D ⊕ (Q0 ⊕ Q1)` | `T0 = W'` | `T1 = W` | `Q0+ = T0 ⊕ Q0` | `Q1+ = T1 ⊕ Q1` | `Y1 Y0 = Q0 Q1` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | `0` | `0` | `1` | `0` | `1` | `0` | `00` |
| `0` | `0` | `1` | `0` | `1` | `0` | `1` | `0` | `1` | `00` |
| `0` | `1` | `0` | `1` | `1` | `0` | `1` | `0` | `0` | `01` |
| `0` | `1` | `1` | `1` | `0` | `1` | `0` | `1` | `1` | `01` |
| `1` | `0` | `0` | `1` | `1` | `0` | `1` | `1` | `1` | `10` |
| `1` | `0` | `1` | `1` | `0` | `1` | `0` | `0` | `0` | `10` |
| `1` | `1` | `0` | `0` | `0` | `1` | `0` | `0` | `1` | `11` |
| `1` | `1` | `1` | `0` | `1` | `0` | `1` | `1` | `0` | `11` |

  **Cách 2 — Biến đổi đại số từng dòng (để đối chiếu và ghi vào bài tự luận):**
  - *Biến đổi `Q0+`:*
    1. `Q0+ = T0 ⊕ Q0 = (D ⊕ Q0 ⊕ Q1)' ⊕ Q0`
    2. Dùng luật `(A ⊕ B)' = A' ⊕ B`, **chỉ đẩy dấu `'` vào đúng 1 biến `D`:**
       `Q0+ = (D' ⊕ Q0 ⊕ Q1) ⊕ Q0`
    3. Gom cặp `Q0 ⊕ Q0` (tính giao hoán + kết hợp):
       `Q0+ = D' ⊕ Q1 ⊕ (Q0 ⊕ Q0)`
    4. Vì `Q0 ⊕ Q0 = 0` và `X ⊕ 0 = X`:
       `Q0+ = D' ⊕ Q1`
    5. Đưa dấu `'` ra ngoài (lại dùng `A' ⊕ B = (A ⊕ B)'`):
       **`Q0+ = (D ⊕ Q1)' = D'Q1' + DQ1`** *(bằng `1` khi `D = Q1` — khớp cả 8/8 dòng ở bảng trên!)*
    - *Cảnh báo bẫy đại số:* **TUYỆT ĐỐI KHÔNG** phân phối dấu `'` vào cả 2 vế thành `A' ⊕ B'`, vì `A' ⊕ B' = A ⊕ B` (hai lần đảo tự triệt tiêu nhau, sai hoàn toàn!). Khi đảo biểu thức XOR, luôn chỉ đảo **1 biến duy nhất** (ở đây là `D`).
  - *Biến đổi `Q1+`:*
    1. `Q1+ = T1 ⊕ Q1 = (D ⊕ Q0 ⊕ Q1) ⊕ Q1`
    2. Gom cặp `Q1 ⊕ Q1`:
       `Q1+ = D ⊕ Q0 ⊕ (Q1 ⊕ Q1)`
    3. Vì `Q1 ⊕ Q1 = 0`:
       **`Q1+ = D ⊕ Q0 = D'Q0 + DQ0'`** *(bằng `1` khi `D ≠ Q0` — khớp cả 8/8 dòng ở bảng trên!)*

- **(c) Bảng trạng thái / ngõ ra gom thành `4` dòng (`Y1 Y0 = Q0 Q1`):**

| Hiện tại `Q0 Q1` | `D = 0` → `Q0+ Q1+` | `D = 1` → `Q0+ Q1+` | Ngõ ra `Y1 Y0` |
| :---: | :---: | :---: | :---: |
| `00` | `10` | `01` | `00` |
| `01` | `00` | `11` | `01` |
| `10` | `11` | `00` | `10` |
| `11` | `01` | `10` | `11` |

- **(d) Giản đồ trạng thái (lần từ bảng `4` dòng):**
  - Với **`D = 0`:** `00 → 10 → 11 → 01 → 00` *(mỗi bước chỉ đổi đúng 1 bit — đếm mã Gray 2-bit theo 1 chiều)*.
  - Với **`D = 1`:** `00 → 01 → 11 → 10 → 00` *(đi ngược lại đúng vòng mã Gray 2-bit đó)*.
  - *(Lưu ý: chọn xuất phát từ `00` chỉ là quy ước cho dễ đọc; vì mạch không có chân `Reset` và cả 4 trạng thái tạo thành 1 vòng kín nên bắt đầu từ bất kỳ trạng thái nào cũng mô tả cùng 1 giản đồ!)*
  - **Kết luận:** Mạch là **bộ đếm mã Gray 2-bit thuận/nghịch (lên/xuống)** kiểu Moore *(ngõ vào `D` chọn chiều đếm)*.

---

## Bài 6.12 — Rút gọn trạng thái FSM `8 → 4` *(Figure P6.12)*
- **Đề bài:** Tìm FSM tối thiểu từ bảng trạng thái/ngõ ra 8 trạng thái ở **Hình P6.12**.

![Hình P6.12 từ sách Gajski](../hinh/gajski_p6_12.png)

- **Bước 0 — Chép lại bảng gốc để kiểm tra từng cột không bị nhìn nhầm:**

| Hiện tại | `x = 0` (Kế tiếp / Ngõ ra) | `x = 1` (Kế tiếp / Ngõ ra) | Cặp ngõ ra `(Y|0, Y|1)` |
| :---: | :---: | :---: | :---: |
| `s0` | `s0 / 1` | `s4 / 0` | `(1, 0)` |
| `s1` | `s0 / 0` | `s4 / 0` | `(0, 0)` |
| `s2` | `s1 / 0` | `s5 / 0` | `(0, 0)` |
| `s3` | `s1 / 0` | `s5 / 0` | `(0, 0)` |
| `s4` | `s2 / 0` | `s6 / 1` | `(0, 1)` |
| `s5` | `s2 / 0` | `s6 / 1` | `(0, 1)` |
| `s6` | `s3 / 0` | `s7 / 1` | `(0, 1)` |
| `s7` | `s3 / 0` | `s7 / 1` | `(0, 1)` |

- **Xem nhanh bằng Implication Table hình tam giác *(cho bạn thích kẻ bảng gạch `X` — ra đúng y hệt `4` nhóm!)*:**

![Implication Table hình tam giác cho Gajski 6.12](../hinh/implication_gajski_6_12.png)

- **Bước 1 — Phân hoạch `P0` (gom theo cặp ngõ ra `(Y|x=0, Y|x=1)`):**
  - Nhóm **`A = {s0}`** vì ngõ ra = `(1, 0)`.
  - Nhóm **`B = {s1, s2, s3}`** vì ngõ ra = `(0, 0)`.
  - Nhóm **`C = {s4, s5, s6, s7}`** vì ngõ ra = `(0, 1)`.
  - ⇒ `P0 = { A={s0}, B={s1, s2, s3}, C={s4, s5, s6, s7} }`.

- **Bước 2 — Phân hoạch `P1` (kiểm tra TỪNG trạng thái ở TỪNG cột `x=0` và `x=1` xem trạng thái kế tiếp rơi vào nhóm nào của `P0`):**
  - Nhóm `A = {s0}`: chỉ có 1 trạng thái → giữ nguyên `{s0}`.
  - Nhóm `B = {s1, s2, s3}`:
    - `s1`: `x=0 → s0` (`A`) | `x=1 → s4` (`C`) → chữ ký **`(A, C)`**
    - `s2`: `x=0 → s1` (`B`) | `x=1 → s5` (`C`) → chữ ký **`(B, C)`**
    - `s3`: `x=0 → s1` (`B`) | `x=1 → s5` (`C`) → chữ ký **`(B, C)`**
    - ⇒ Cột `x=0` làm **`s1` khác `s2, s3`**! Tách `B` thành **`B1 = {s1}`** và **`B2 = {s2, s3}`**.
  - Nhóm `C = {s4, s5, s6, s7}`:
    - `s4`: `x=0 → s2` (`B`) | `x=1 → s6` (`C`) → chữ ký **`(B, C)`**
    - `s5`: `x=0 → s2` (`B`) | `x=1 → s6` (`C`) → chữ ký **`(B, C)`**
    - `s6`: `x=0 → s3` (`B`) | `x=1 → s7` (`C`) → chữ ký **`(B, C)`**
    - `s7`: `x=0 → s3` (`B`) | `x=1 → s7` (`C`) → chữ ký **`(B, C)`**
    - ⇒ Cả 4 trạng thái đều cho `(B, C)` → tạm giữ nguyên `C = {s4, s5, s6, s7}`.
  - ⇒ `P1 = { A={s0}, B1={s1}, B2={s2, s3}, C={s4, s5, s6, s7} }`.

- **Bước 3 — Phân hoạch `P2` (vì `B` vừa bị tách, BẮT BUỘC kiểm tra lại mọi nhóm có `≥ 2` trạng thái theo `P1`):**
  - Nhóm `B2 = {s2, s3}`:
    - `s2`: `x=0 → s1` (`B1`) | `x=1 → s5` (`C`) → **`(B1, C)`**
    - `s3`: `x=0 → s1` (`B1`) | `x=1 → s5` (`C`) → **`(B1, C)`**
    - ⇒ Giống nhau, giữ `B2 = {s2, s3}`.
  - Nhóm `C = {s4, s5, s6, s7}`:
    - `s4`: `x=0 → s2` (`B2`) | `x=1 → s6` (`C`) → **`(B2, C)`**
    - `s5`: `x=0 → s2` (`B2`) | `x=1 → s6` (`C`) → **`(B2, C)`**
    - `s6`: `x=0 → s3` (`B2`) | `x=1 → s7` (`C`) → **`(B2, C)`**
    - `s7`: `x=0 → s3` (`B2`) | `x=1 → s7` (`C`) → **`(B2, C)`**
    - ⇒ Giống nhau, giữ `C = {s4, s5, s6, s7}`.
  - ⇒ `P2 = P1` (không tách thêm được nữa) → **DỪNG!**

- **Kết quả tối thiểu (`8 → 4` trạng thái, giảm từ `3` FF xuống `2` FF):**
  - Đặt `S0 = {s0}` | `S1 = {s1}` | `S2 = {s2, s3}` | `S3 = {s4, s5, s6, s7}`.

| Trạng thái mới | `x = 0` | `x = 1` |
| :---: | :---: | :---: |
| `S0 = {s0}` | `S0 / 1` | `S3 / 0` |
| `S1 = {s1}` | `S0 / 0` | `S3 / 0` |
| `S2 = {s2, s3}` | `S1 / 0` | `S3 / 0` |
| `S3 = {s4, s5, s6, s7}` | `S2 / 0` | `S3 / 1` |

---

## Bài 6.13 ★ `[ĐỀ CÔ GIAO]` — Rút gọn trạng thái FSM `6 → 3` bằng CẢ 2 cách *(Figure P6.13)*
- **Đề bài:** Rút gọn FSM ở **Hình P6.13** bằng **(a) Phân hoạch trạng thái (State partitioning)** và **(b) Implication Table**.

![Hình P6.13 từ sách Gajski](../hinh/gajski_p6_13.png)

- **Bước 0 — Chép lại bảng gốc để kiểm tra từng cột:**

| Hiện tại | `AB = 00` | `AB = 01` | `AB = 10` | Bộ ngõ ra `(Y|00, Y|01, Y|10)` |
| :---: | :---: | :---: | :---: | :---: |
| `s0` | `s4 / 1` | `s2 / 0` | `s1 / 1` | `(1, 0, 1)` |
| `s1` | `s2 / 0` | `s5 / 1` | `s4 / 1` | `(0, 1, 1)` |
| `s2` | `s1 / 1` | `s0 / 0` | `s3 / 1` | `(1, 0, 1)` |
| `s3` | `s2 / 0` | `s5 / 1` | `s4 / 1` | `(0, 1, 1)` |
| `s4` | `s0 / 0` | `s5 / 1` | `s1 / 1` | `(0, 1, 1)` |
| `s5` | `s2 / 0` | `s4 / 1` | `s2 / 1` | `(0, 1, 1)` |

- **(a) Cách 1 — State Partitioning (kiểm tra đủ 3 cột `AB = 00, 01, 10`):**
  - **`P0` (theo bộ ngõ ra):**
    - Nhóm **`G0 = {s0, s2}`** vì đều cho `(1, 0, 1)`.
    - Nhóm **`G1 = {s1, s3, s4, s5}`** vì đều cho `(0, 1, 1)`.
  - **`P1` (nhóm kế tiếp của từng trạng thái theo `P0`):**
    - Trong `G0 = {s0, s2}`:
      - `s0`: `00 → s4 (G1)` | `01 → s2 (G0)` | `10 → s1 (G1)` → **`(G1, G0, G1)`**
      - `s2`: `00 → s1 (G1)` | `01 → s0 (G0)` | `10 → s3 (G1)` → **`(G1, G0, G1)`**
      - ⇒ Giữ nguyên **`G0 = {s0, s2}`**.
    - Trong `G1 = {s1, s3, s4, s5}`:
      - `s1`: `00 → s2 (G0)` | `01 → s5 (G1)` | `10 → s4 (G1)` → **`(G0, G1, G1)`**
      - `s3`: `00 → s2 (G0)` | `01 → s5 (G1)` | `10 → s4 (G1)` → **`(G0, G1, G1)`**
      - `s4`: `00 → s0 (G0)` | `01 → s5 (G1)` | `10 → s1 (G1)` → **`(G0, G1, G1)`**
      - `s5`: `00 → s2 (G0)` | `01 → s4 (G1)` | `10 → s2 (G0)` → **`(G0, G1, G0)`** ← **KHÁC ở cột `AB = 10`!**
      - ⇒ Tách `G1` thành **`G1 = {s1, s3, s4}`** và **`G2 = {s5}`**.
  - **`P2` (kiểm tra lại theo `P1 = { G0={s0,s2}, G1={s1,s3,s4}, G2={s5} }`):**
    - Trong `G0 = {s0, s2}`:
      - `s0`: `00 → s4 (G1)` | `01 → s2 (G0)` | `10 → s1 (G1)` → **`(G1, G0, G1)`**
      - `s2`: `00 → s1 (G1)` | `01 → s0 (G0)` | `10 → s3 (G1)` → **`(G1, G0, G1)`**
      - ⇒ Giữ nguyên `G0`.
    - Trong `G1 = {s1, s3, s4}`:
      - `s1`: `00 → s2 (G0)` | `01 → s5 (G2)` | `10 → s4 (G1)` → **`(G0, G2, G1)`**
      - `s3`: `00 → s2 (G0)` | `01 → s5 (G2)` | `10 → s4 (G1)` → **`(G0, G2, G1)`**
      - `s4`: `00 → s0 (G0)` | `01 → s5 (G2)` | `10 → s1 (G1)` → **`(G0, G2, G1)`**
      - ⇒ Giữ nguyên `G1`.
    - `G2 = {s5}`: chỉ 1 trạng thái → giữ nguyên.
    - ⇒ `P2 = P1` → **DỪNG!**

- **(b) Cách 2 — Implication Table (bảng tam giác gạch `X` trực quan):**

![Implication Table hình tam giác cho Gajski 6.13](../hinh/implication_gajski_6_13.png)

  *Chi tiết kiểm tra từng ô (đủ toàn bộ `15` cặp không thứ tự):*

| Cặp | So ngõ ra | Cặp kéo theo *(bỏ cặp trùng chính nó hoặc `(si, si)`)* | Vòng 1 | Vòng 2 | Kết luận |
| :---: | :---: | :--- | :---: | :---: | :---: |
| `(s1, s0)` | Khác | — | **`X`** | — | Không tương đương |
| `(s2, s0)` | Giống | `00:(s4,s1)` \| `01:(s2,s0)` tự trỏ \| `10:(s3,s1)` | Chờ `(s4,s1), (s3,s1)` | Còn sống | **Tương đương** |
| `(s2, s1)` | Khác | — | **`X`** | — | Không tương đương |
| `(s3, s0)` | Khác | — | **`X`** | — | Không tương đương |
| `(s3, s1)` | Giống | `00:(s2,s2)` \| `01:(s5,s5)` \| `10:(s4,s4)` | `✓` *(luôn đúng)* | Còn sống | **Tương đương** |
| `(s3, s2)` | Khác | — | **`X`** | — | Không tương đương |
| `(s4, s0)` | Khác | — | **`X`** | — | Không tương đương |
| `(s4, s1)` | Giống | `00:(s2,s0)` \| `01:(s5,s5)` \| `10:(s4,s1)` tự trỏ | Chờ `(s2,s0)` | Còn sống | **Tương đương** |
| `(s4, s2)` | Khác | — | **`X`** | — | Không tương đương |
| `(s4, s3)` | Giống | `00:(s2,s0)` \| `01:(s5,s5)` \| `10:(s4,s1)` | Chờ `(s2,s0), (s4,s1)` | Còn sống | **Tương đương** |
| `(s5, s0)` | Khác | — | **`X`** | — | Không tương đương |
| `(s5, s1)` | Giống | `00:(s2,s2)` \| `01:(s5,s4)` \| `10:(s4,s2)` | Chờ `(s5,s4), (s4,s2)` | **`X`** *(vì `(s4,s2)` đã `X`)* | Không tương đương |
| `(s5, s2)` | Khác | — | **`X`** | — | Không tương đương |
| `(s5, s3)` | Giống | `00:(s2,s2)` \| `01:(s5,s4)` \| `10:(s4,s2)` | Chờ `(s5,s4), (s4,s2)` | **`X`** *(vì `(s4,s2)` đã `X`)* | Không tương đương |
| `(s5, s4)` | Giống | `00:(s2,s0)` \| `01:(s5,s4)` tự trỏ \| `10:(s2,s1)` | Chờ `(s2,s0), (s2,s1)` | **`X`** *(vì `(s2,s1)` đã `X`)* | Không tương đương |

  - Vòng 3 kiểm tra lại 4 ô còn sống `(s2,s0), (s3,s1), (s4,s1), (s4,s3)`: mọi cặp chúng phụ thuộc đều còn sống → không gạch thêm được ô nào → **DỪNG!**
  - Các cặp tương đương còn lại: `(s2,s0)` ⇒ **`{s0, s2}`**; `(s3,s1), (s4,s1), (s4,s3)` ⇒ **`{s1, s3, s4}`**; còn lại đứng riêng **`{s5}`**.

- **Kết quả tối thiểu (`6 → 3` trạng thái, cần `2` FF):**

| Trạng thái mới | `AB = 00` | `AB = 01` | `AB = 10` |
| :---: | :---: | :---: | :---: |
| `G0 = {s0, s2}` | `G1 / 1` | `G0 / 0` | `G1 / 1` |
| `G1 = {s1, s3, s4}` | `G0 / 0` | `G2 / 1` | `G1 / 1` |
| `G2 = {s5}` | `G0 / 0` | `G1 / 1` | `G0 / 1` |

---

## Bài 6.14 — Mã hóa trạng thái bằng 3 cách *(Figure P6.14)*
- **Đề bài:** Cho giản đồ trạng thái **5 trạng thái (`s0..s4`)** ở **Hình P6.14**. Tìm mã hóa theo: **(a) Minimum-bit-change**, **(b) Prioritized adjacency**, **(c) One-hot**.

![Hình P6.14 từ sách Gajski](../hinh/gajski_p6_14.png)

- **Bước 1 — Đọc toàn bộ cung chuyển từ Hình P6.14:**

| Hiện tại | `x = 0` (Kế tiếp / Ngõ ra) | `x = 1` (Kế tiếp / Ngõ ra) |
| :---: | :---: | :---: |
| `s0` | `s0 / 0` *(tự vòng)* | `s1 / 0` |
| `s1` | `s2 / 0` | `s3 / 0` |
| `s2` | `s0 / 0` | `s3 / 0` |
| `s3` | `s4 / 0` | `s3 / 1` *(tự vòng)* |
| `s4` | `s0 / 0` | `s3 / 1` |

- **Bước 2 — Bảng đếm số lần chuyển giữa 2 trạng thái khác nhau (bỏ tự vòng `s0→s0`, `s3→s3` vì luôn đổi `0` bit):**

| Cặp trạng thái | Các cung chuyển tương ứng | Tổng trọng số `w` |
| :---: | :--- | :---: |
| **`(s3, s4)`** | `s3 → s4` (`0/0`) và `s4 → s3` (`1/1`) | **`2`** *(cao nhất!)* |
| `(s0, s1)` | `s0 → s1` (`1/0`) | `1` |
| `(s0, s2)` | `s2 → s0` (`0/0`) | `1` |
| `(s0, s4)` | `s4 → s0` (`0/0`) | `1` |
| `(s1, s2)` | `s1 → s2` (`0/0`) | `1` |
| `(s1, s3)` | `s1 → s3` (`1/0`) | `1` |
| `(s2, s3)` | `s2 → s3` (`1/0`) | `1` |

- **(a) Minimum-bit-change (dùng `3` FF — ưu tiên cặp `w = 2` trước rồi đến các cặp `w = 1`):**
  - Chọn mã tối ưu: **`s0 = 000`** | **`s1 = 001`** | **`s2 = 011`** | **`s3 = 101`** | **`s4 = 100`**.
  - Kiểm tra khoảng cách Hamming từng cạnh:
    - `s3(101) – s4(100)`: `d = 1` (`w = 2` → đóng góp `2`)
    - `s0(000) – s1(001)`: `d = 1` (`w = 1` → đóng góp `1`)
    - `s0(000) – s4(100)`: `d = 1` (`w = 1` → đóng góp `1`)
    - `s1(001) – s2(011)`: `d = 1` (`w = 1` → đóng góp `1`)
    - `s1(001) – s3(101)`: `d = 1` (`w = 1` → đóng góp `1`)
    - `s0(000) – s2(011)`: `d = 2` (`w = 1` → đóng góp `2`)
    - `s2(011) – s3(101)`: `d = 2` (`w = 1` → đóng góp `2`)
  - **Tổng Hamming có trọng số = `2 + 1 + 1 + 1 + 1 + 2 + 2 = 10`** *(mức nhỏ nhất có thể với mã 3-bit!)*.

- **(b) Prioritized adjacency (dùng `3` FF — xếp ưu tiên theo 2 luật Gajski):**
  - *Luật 1 (ưu tiên cao nhất — cùng trạng thái kế tiếp với cùng đầu vào):*
    - Với `x = 0 → s0`: `{s0, s2, s4}` → muốn gần `(s0,s2)`, `(s0,s4)`, `(s2,s4)`.
    - Với `x = 1 → s3`: `{s1, s2, s3, s4}` → muốn gần `(s1,s2)`, `(s1,s3)`, `(s1,s4)`, `(s2,s3)`, `(s2,s4)`, `(s3,s4)`.
  - *Luật 2 (cùng trạng thái cha/tiền nhiệm):*
    - Từ `s0`: `(s0, s1)` | Từ `s1`: `(s2, s3)` | Từ `s2`: `(s0, s3)` | Từ `s3`: `(s3, s4)` | Từ `s4`: `(s0, s3)`.
  - *(Lưu ý toán học: trên khối lập phương 3-bit không thể có tam giác `3` đỉnh đều cách nhau `1` bit, nên không thể thỏa mãn đồng thời mọi cặp trong `{s0,s2,s4}` hoặc `{s1,s2,s3,s4}`.)*
  - Chọn mã thỏa nhiều cặp nhất: **`s0 = 000`** | **`s1 = 011`** | **`s2 = 001`** | **`s3 = 101`** | **`s4 = 100`**.
  - Kiểm tra thực tế:
    - Cặp đạt `d = 1` ở Luật 1 (`5/8` cặp): `s0–s2`, `s0–s4`, `s1–s2`, `s2–s3`, `s3–s4` *(riêng `s2–s4` là `d=2`, `s1–s3` là `d=2`, `s1–s4` là `d=3`)*.
    - Cặp đạt `d = 1` ở Luật 2 (`2/4` cặp): `s2–s3`, `s3–s4`.
    - *(Và tổng Hamming có trọng số cũng đạt tối thiểu **`10`**!)*

- **(c) One-hot (dùng `5` FF — mỗi trạng thái có đúng 1 bit `1`):**
  - `s0 = 00001` | `s1 = 00010` | `s2 = 00100` | `s3 = 01000` | `s4 = 10000`.
  - *(Đánh đổi: tốn `5` FF thay vì `3` FF, nhưng mạch tổ hợp phía trước cực ngắn và dễ kiểm tra.)*

---

## Bài 6.16 — Bộ đếm `0, 1, 3, 6, 10, 15, 0...` với cả 4 loại Flip-Flop
- **Đề bài:** Thiết kế bộ đếm theo chu trình `0 → 1 → 3 → 6 → 10 → 15 → 0` dùng mã nhị phân tự nhiên (`4` FF: `Q3 Q2 Q1 Q0`) với **(a) D-FF**, **(b) SR-FF**, **(c) JK-FF**, **(d) T-FF**.
- **Bảng kích thích dùng để điền từng ô (tra cơ học `Q → Q+`):**
  - **D:** `0→0: 0` | `0→1: 1` | `1→0: 0` | `1→1: 1` *(luôn bằng `Q+`)*
  - **SR:** `0→0: 0X` | `0→1: 10` | `1→0: 01` | `1→1: X0`
  - **JK:** `0→0: 0X` | `0→1: 1X` | `1→0: X1` | `1→1: X0`
  - **T:** `0→0: 0` | `0→1: 1` | `1→0: 1` | `1→1: 0` *(bằng `Q ⊕ Q+`)*
- **Bảng chuyển trạng thái & kích thích *(6 dòng hợp lệ; 10 dòng còn lại = `X`)*:**

| Hiện tại `Q3..Q0` | Kế tiếp `Q+` | `D3 D2 D1 D0` | `S3R3` `S2R2` `S1R1` `S0R0` | `J3K3` `J2K2` `J1K1` `J0K0` | `T3 T2 T1 T0` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0000` (`0`) | `0001` (`1`) | `0001` | `0X 0X 0X 10` | `0X 0X 0X 1X` | `0001` |
| `0001` (`1`) | `0011` (`3`) | `0011` | `0X 0X 10 X0` | `0X 0X 1X X0` | `0010` |
| `0011` (`3`) | `0110` (`6`) | `0110` | `0X 10 X0 01` | `0X 1X X0 X1` | `0101` |
| `0110` (`6`) | `1010` (`10`) | `1010` | `10 01 X0 0X` | `1X X1 X0 0X` | `1100` |
| `1010` (`10`) | `1111` (`15`) | `1111` | `X0 10 X0 10` | `X0 1X X0 1X` | `0101` |
| `1111` (`15`) | `0000` (`0`) | `0000` | `01 01 01 01` | `X1 X1 X1 X1` | `1111` |

- **Cách làm tổng quát trên giấy (không bỏ bước):**
  - Với mỗi chân vào FF (tổng cộng: `4` bìa cho D, `8` bìa cho SR, `8` bìa cho JK, `4` bìa cho T), vẽ 1 bìa K `4×4` (hàng `Q3 Q2`, cột `Q1 Q0` theo thứ tự Gray `00, 01, 11, 10`).
  - Điền `0, 1, X` vào **6 ô** thuộc tập `{0, 1, 3, 6, 10, 15}` đúng theo bảng trên.
  - Điền **`X` (don't care)** vào **10 ô không dùng còn lại**: `{2, 4, 5, 7, 8, 9, 11, 12, 13, 14}`.
  - Khoanh các nhóm `1` lớn nhất có thể (kết hợp tự do với các ô `X`) rồi đọc ra phương trình rút gọn.

- **Phương trình rút gọn *(đã kiểm chứng khớp cả `6/6` trạng thái hợp lệ bằng Python!)*:**
  - **(a) D-FF:**
    - `D3 = Q0' Q1`
    - `D2 = Q1 Q2'`
    - `D1 = Q0 Q2' + Q0' Q1`
    - `D0 = Q1' + Q0' Q3`
  - **(b) SR-FF:**
    - `S3 = Q0' Q1` | `R3 = Q0`
    - `S2 = Q1 Q2'` | `R2 = Q2`
    - `S1 = Q0 Q1'` | `R1 = Q0 Q2`
    - `S0 = Q0' Q2'` | `R0 = Q0 Q1`
  - **(c) JK-FF *(gọn nhất!)*:**
    - `J3 = Q2` | `K3 = Q0`
    - `J2 = Q1` | `K2 = 1`
    - `J1 = Q0` | `K1 = Q0 Q2`
    - `J0 = Q2'` | `K0 = Q1`
  - **(d) T-FF:**
    - `T3 = Q2`
    - `T2 = Q1`
    - `T1 = Q0 Q2 + Q0 Q1'`
    - `T0 = Q3 + Q0 Q1 + Q0' Q2'`

---

## Bài 6.18 — Mạch kiểm tra chẵn lẻ (Parity Checker) có `Reset` bất đồng bộ
- **Đề bài:** Thiết kế mạch đếm số bit `1` trong luồng đầu vào `X`. Xuất **`Y = 1`** nếu đã nhận **số lẻ** các bit `1`. Có tín hiệu **`Reset` bất đồng bộ** đưa về trạng thái đầu. Dùng **(a) D**, **(b) JK**, **(c) T**.
- **Bước 1 — Mô hình FSM (Moore — `2` trạng thái = `1` FF `Q`):**
  - `S_even (Q = 0, Y = 0)`: đã nhận số **chẵn** bit `1`.
  - `S_odd  (Q = 1, Y = 1)`: đã nhận số **lẻ** bit `1`.
  - Quy luật: gặp `X = 0` → giữ nguyên `Q`; gặp `X = 1` → đảo bit `Q`.
- **Bước 2 — Bảng trạng thái & kích thích đầy đủ `4` dòng (`Q, X`):**

| `Q` | `X` | `Q+` | `Y` | `D` | `J, K` | `T` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | `0` | `0` | `0, X` | `0` |
| `0` | `1` | `1` | `0` | `1` | `1, X` | `1` |
| `1` | `0` | `1` | `1` | `1` | `X, 0` | `0` |
| `1` | `1` | `0` | `1` | `0` | `X, 1` | `1` |

- **Bước 3 — Đọc phương trình cho từng loại FF *(nối `Reset` vào chân bất đồng bộ `Clear`/`Reset` của FF)*:**
  - **(a) D-FF:** nhìn cột `D` (`0, 1, 1, 0`) → **`D = Q'X + QX' = Q ⊕ X`** | **`Y = Q`**.
  - **(b) JK-FF:** cột `J` là `0, 1, X, X` → **`J = X`**; cột `K` là `X, X, 0, 1` → **`K = X`** | **`Y = Q`**.
  - **(c) T-FF *(đơn giản nhất!)*:** nhìn cột `T` (`0, 1, 0, 1`) → **`T = X`** | **`Y = Q`**.

---

## Bài 6.19 ★ `[ĐỀ CÔ GIAO]` — Thiết kế mạch nhận diện chuỗi có **ít nhất 3 bit `1`**
- **Đề bài:** Thiết kế mạch có ngõ vào **`X`**, ngõ ra **`Y`**, và tín hiệu **`Reset`** bất đồng bộ. Mạch bật **`Y = 1`** nếu tín hiệu `X` đã bằng **`1` ít nhất 3 chu kỳ clock** *(không nhất thiết liên tiếp!)* kể từ khi nhả `Reset`.
  - **(a)** Vẽ/mô tả giản đồ trạng thái. **(b)** Rút gọn số trạng thái. **(c)** Mã hóa trạng thái giảm logic tổ hợp. **(d)** Viết phương trình & mô tả sơ đồ mạch bằng **`D-FF`**.
- **(a) Giản đồ trạng thái (Moore — 4 trạng thái đếm số lượng bit `1` đã gặp):**
  - `s0` *(`0` bit `1`, `Y = 0`)*: `X = 0 → s0` | `X = 1 → s1`
  - `s1` *(`1` bit `1`, `Y = 0`)*: `X = 0 → s1` | `X = 1 → s2`
  - `s2` *(`2` bit `1`, `Y = 0`)*: `X = 0 → s2` | `X = 1 → s3`
  - `s3` *(`≥ 3` bit `1`, **`Y = 1`**)*: `X = 0 → s3` | `X = 1 → s3` *(giữ luôn ở `s3` cho đến khi có `Reset`!)*
- **(b) Rút gọn trạng thái:**
  - `P0` theo ngõ ra: `{s0, s1, s2}` (`Y = 0`) | `{s3}` (`Y = 1`).
  - `P1`: `s2` khi `X = 1` nhảy sang `{s3}`, trong khi `s0, s1` ở lại nhóm `0` → tách `{s2}`!
  - `P2`: `s1` khi `X = 1` nhảy sang `{s2}`, trong khi `s0` ở lại `{s0, s1}` → tách `{s1}`!
  - ⇒ Cả 4 trạng thái **`{s0}, {s1}, {s2}, {s3}` đã tối thiểu**, không gộp được cặp nào.
- **(c) Mã hóa trạng thái (chọn mã Gray để giảm logic):**
  - **`s0 = 00`** | **`s1 = 01`** | **`s2 = 11`** | **`s3 = 10`** *(lợi thế: `Y = Q1 Q0'` chỉ cần đúng 1 cổng AND!)*.
- **(d) Bảng chuyển trạng thái đã mã hóa đầy đủ `8` dòng (`D1 = Q1+`, `D0 = Q0+`):**

| Trạng thái hiện tại `s` | `Q1 Q0` | `X` | Trạng thái kế tiếp | `Q1+ Q0+` | `D1` | `D0` | Ngõ ra `Y` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `s0` | `00` | `0` | `s0` | `00` | `0` | `0` | `0` |
| `s0` | `00` | `1` | `s1` | `01` | `0` | `1` | `0` |
| `s1` | `01` | `0` | `s1` | `01` | `0` | `1` | `0` |
| `s1` | `01` | `1` | `s2` | `11` | `1` | `1` | `0` |
| `s2` | `11` | `0` | `s2` | `11` | `1` | `1` | `0` |
| `s2` | `11` | `1` | `s3` | `10` | `1` | `0` | `0` |
| `s3` | `10` | `0` | `s3` | `10` | `1` | `0` | `1` |
| `s3` | `10` | `1` | `s3` | `10` | `1` | `0` | `1` |

- **Đưa `8` dòng trên vào bìa K khoanh màu cho `D1, D0, Y`:**

![Bìa K khoanh màu cho Gajski 6.19: D1, D0, Y](../hinh/kmap_gajski_6_19.png)

- **Phương trình rút gọn *(đã kiểm chứng khớp cả `8/8` dòng bằng Python!)*:**
  - **`D1 = Q1 Q0' + Q1 X' + Q0 X`**
  - **`D0 = Q1' Q0 + Q1' X + Q0 X'`**
  - **`Y  = Q1 Q0'`**
- **Mô tả sơ đồ mạch:** gồm **`2` D-FF (`Q1, Q0`)** có chung `CLK` và nối `Reset` vào chân bất đồng bộ (`Clear`) của cả hai FF; phía trước ghép các cổng AND/OR/NOT tính `D1, D0` và 1 cổng AND tính `Y = Q1 Q0'`.

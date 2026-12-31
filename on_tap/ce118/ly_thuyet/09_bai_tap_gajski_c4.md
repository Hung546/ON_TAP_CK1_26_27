# Bài tập sách Gajski — Chương 4 CE118 *(Ch. 9: Processor Design)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 9.12 Problems (tr. 432–433)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **★ Danh sách CÔ GIAO ôn tập (Chương 9):** **`9.1, 9.2`** *(đã giải đủ cả 2 ngay bên dưới!)*.

> **Quy trình tổng quát (áp dụng cho mọi bài Chương 4)**
> 1. **Đếm truy cập dữ liệu RAM (Data Memory Accesses):** Luôn ghi rõ giả định hằng số là **immediate** (`0` đọc RAM) hay lưu trong RAM (`+1` đọc RAM); **không** đếm lần nạp mã lệnh (*instruction fetch*) trừ khi đề yêu cầu. Lập bảng từng lệnh `# | Lệnh | Đọc RAM | Ghi RAM | Tổng truy cập dữ liệu | Ý nghĩa`:
>    - `3-addr` (`OP dst, s1, s2`): mỗi biến nguồn ở RAM = `+1` đọc; biến đích ở RAM = `+1` ghi.
>    - `2-addr` (`OP dst, src`): với lệnh tính toán (`ADD`, `MUL`, `SUB`), `dst` vừa **đọc** (`+1`) vừa **ghi** (`+1`); riêng `MOV dst, src` chỉ **đọc** `src` (`+1`) và **ghi** `dst` (`+1`).
>    - `1-addr` (`OP operand`): thanh ghi `ACC` tốn `0` RAM; chỉ đếm `operand` nếu là biến trong RAM.
> 2. **Tối thiểu hóa truy cập RAM khi có Register-file:** Đọc mỗi biến đầu vào từ RAM vào thanh ghi **đúng 1 lần** (`LOAD`), tính toàn bộ giá trị trung gian trong thanh ghi (`0` RAM), rồi ghi kết quả ra RAM **đúng 1 lần** (`STORE`). Số lần truy cập dữ liệu RAM tối thiểu = `(số biến đầu vào khác nhau) + (số biến đầu ra)` (khi hằng là immediate).
> 3. **Tra cứu nhanh chế độ địa chỉ (Addressing Modes):**
>    - `Direct`: địa chỉ ghi cứng trong lệnh, không đổi được trong vòng lặp (buộc phải trải vòng lặp — *unroll*).
>    - `Relative` (`Base(R_off)`): `EA = Base + R_off`, mã lệnh gọn nhưng phải tự tăng `R_off` trong mỗi vòng lặp.
>    - `Indexed auto-increment` (`(Rn)+`): truy cập `M[Rn]` rồi phần cứng tự tăng `Rn`, ngắn gọn và tốn ít lệnh thực thi động nhất khi duyệt mảng.
> 4. **Công thức Pipeline 4 tầng (`IF → ID → EX → WB`) cho `n` lệnh không hazard:**
>    - Không pipeline (tuần tự): **`4n` chu kỳ** (`n` lệnh × `4` tầng).
>    - Có pipeline (lý tưởng): **`n + 3` chu kỳ** (lệnh đầu mất `4` chu kỳ, `n - 1` lệnh sau mỗi lệnh thêm `1` chu kỳ).
> 5. **Trace hazard / nhánh theo chu kỳ:** Kẻ bảng các cột `t0, t1, t2, ...`, mỗi hàng 1 lệnh, điền `IF / ID / EX / WB / NOP / FLUSH`. Với pipeline 4 tầng, điều kiện nhánh được xác định ở cuối tầng `EX` (`t2` của lệnh nhánh). Luôn kiểm tra **data hazard** giữa 2 lệnh liền kề (ghi rõ có giả định *forwarding* hay không). Tổng chu kỳ cho khoảng `t0..t_k` bằng **`k + 1`**.

---

## Bài 9.1 ★ `[ĐỀ CÔ GIAO]` — Tính `y = x² + 2x + 3` theo 3 kiểu lệnh *(KHÔNG có Register-file)*

- **Đề bài:** Viết chuỗi lệnh tính **`y = x² + 2x + 3`** (tức `x*x + 2*x + 3`) dùng **(a) 3-address**, **(b) 2-address**, **(c) 1-address (Accumulator `ACC`)**. Đếm số lệnh và số lần truy cập dữ liệu bộ nhớ *(biến `x`, hằng `2, 3`, biến tạm `T1, T2`, biến `y`)*.
- **Giả định rõ ràng (dùng chung cho cả `(a)`, `(b)`, `(c)`):**
  - Không có Register-file đa dụng ⇒ các biến `x`, `y`, `T1`, `T2` đều nằm trong **RAM**.
  - Các hằng số `2`, `3` là **immediate** (nằm trong mã lệnh ⇒ `0` đọc dữ liệu RAM). Trong bảng có ghi chú thêm kết quả **nếu hằng `2, 3` nằm trong RAM**.
  - Đếm máy móc theo **từng toán hạng** xuất hiện trong lệnh (mỗi toán hạng biến nguồn ở RAM = `1` lần đọc; mỗi toán hạng biến đích ở RAM = `1` lần ghi).

### (a) Lệnh **3-address** *(không có thanh ghi tạm → dùng `T1, T2` trong RAM)*

| # | Lệnh | Đọc RAM | Ghi RAM | Tổng truy cập dữ liệu | Ý nghĩa |
|---:|---|---:|---:|---:|---|
| 1 | `MUL T1, x, x` | `2` (`x`, `x`) | `1` (`T1`) | `3` | `T1 = x²` |
| 2 | `MUL T2, 2, x` | `1` (`x`) *(+1 nếu `2` ở RAM)* | `1` (`T2`) | `2` *(3 nếu `2` ở RAM)* | `T2 = 2x` |
| 3 | `ADD T1, T1, T2` | `2` (`T1`, `T2`) | `1` (`T1`) | `3` | `T1 = x² + 2x` |
| 4 | `ADD y, T1, 3` | `1` (`T1`) *(+1 nếu `3` ở RAM)* | `1` (`y`) | `2` *(3 nếu `3` ở RAM)* | `y = x² + 2x + 3` |
| **Tổng** | **`4` lệnh** | **`6`** *(8 nếu hằng ở RAM)* | **`4`** | **`10`** *(12 nếu hằng ở RAM)* | Đọc `6` + Ghi `4` = `10` |

> *Ghi chú:* Ở lệnh `1` (`MUL T1, x, x`), đếm máy móc theo từng toán hạng `Src1, Src2` trong RAM cho `2` lần đọc `x` (tổng **`10`**). Nếu CPU có bộ đệm giữ lại giá trị `x` vừa đọc thì chỉ còn `1` lần đọc `x` (tổng `9`). Khi làm bài thi nên ghi rõ giả định đếm theo từng toán hạng.

### (b) Lệnh **2-address** *(chú ý: `OP dst, src` tính là `dst = dst OP src`, nên `dst` vừa đọc vừa ghi)*

| # | Lệnh | Đọc RAM | Ghi RAM | Tổng truy cập dữ liệu | Ý nghĩa |
|---:|---|---:|---:|---:|---|
| 1 | `MOV T1, x` | `1` (`x`) | `1` (`T1`) | `2` | `T1 = x` |
| 2 | `MUL T1, x` | `2` (`T1`, `x`) | `1` (`T1`) | `3` | `T1 = T1 * x = x²` |
| 3 | `MOV T2, 2` | `0` *(+1 nếu `2` ở RAM)* | `1` (`T2`) | `1` *(2 nếu `2` ở RAM)* | `T2 = 2` |
| 4 | `MUL T2, x` | `2` (`T2`, `x`) | `1` (`T2`) | `3` | `T2 = T2 * x = 2x` |
| 5 | `ADD T1, T2` | `2` (`T1`, `T2`) | `1` (`T1`) | `3` | `T1 = T1 + T2 = x² + 2x` |
| 6 | `ADD T1, 3` | `1` (`T1`) *(+1 nếu `3` ở RAM)* | `1` (`T1`) | `2` *(3 nếu `3` ở RAM)* | `T1 = T1 + 3` |
| 7 | `MOV y, T1` | `1` (`T1`) | `1` (`y`) | `2` | `y = T1 = x² + 2x + 3` |
| **Tổng** | **`7` lệnh** | **`9`** *(11 nếu hằng ở RAM)* | **`7`** | **`16`** *(18 nếu hằng ở RAM)* | Đọc `9` + Ghi `7` = `16` |

### (c) Lệnh **1-address** *(có 1 thanh ghi tích lũy `ACC` → thao tác với `ACC` tốn `0` RAM)*

| # | Lệnh | Đọc RAM | Ghi RAM | Tổng truy cập dữ liệu | Ý nghĩa |
|---:|---|---:|---:|---:|---|
| 1 | `LOAD x` | `1` (`x`) | `0` | `1` | `ACC = x` |
| 2 | `MUL x` | `1` (`x`) | `0` | `1` | `ACC = ACC * x = x²` |
| 3 | `STORE T1` | `0` | `1` (`T1`) | `1` | `T1 = ACC (= x²)` |
| 4 | `LOAD x` | `1` (`x`) | `0` | `1` | `ACC = x` |
| 5 | `MUL 2` | `0` *(+1 nếu `2` ở RAM)* | `0` | `0` *(1 nếu `2` ở RAM)* | `ACC = ACC * 2 = 2x` |
| 6 | `ADD T1` | `1` (`T1`) | `0` | `1` | `ACC = ACC + T1 = x² + 2x` |
| 7 | `ADD 3` | `0` *(+1 nếu `3` ở RAM)* | `0` | `0` *(1 nếu `3` ở RAM)* | `ACC = ACC + 3` |
| 8 | `STORE y` | `0` | `1` (`y`) | `1` | `y = ACC = x² + 2x + 3` |
| **Tổng** | **`8` lệnh** | **`4`** *(6 nếu hằng ở RAM)* | **`2`** | **`6`** *(8 nếu hằng ở RAM)* | Đọc `4` + Ghi `2` = `6` |

### Tóm tắt so sánh Bài 9.1 *(KHÔNG có Register-file)*

| Kiểu lệnh | Số lệnh | Đọc RAM | Ghi RAM | Tổng truy cập dữ liệu RAM *(hằng imm)* | Tổng nếu hằng ở RAM |
|---|---:|---:|---:|---:|---:|
| **(a) 3-address** | **`4`** | `6` | `4` | **`10`** | `12` |
| **(b) 2-address** | **`7`** | `9` | `7` | **`16`** | `18` |
| **(c) 1-address (`ACC`)** | **`8`** | `4` | `2` | **`6`** | `8` |

---

## Bài 9.2 ★ `[ĐỀ CÔ GIAO]` — Làm lại Bài `9.1` khi **CÓ Register-file** *(tối thiểu truy cập RAM!)*

- **Quy tắc tối thiểu hóa:** Đọc `x` từ RAM **đúng 1 lần** vào thanh ghi, tính toàn bộ `x²`, `2x`, `x² + 2x`, `x² + 2x + 3` bằng thanh ghi (`0` RAM), rồi ghi `y` ra RAM **đúng 1 lần**. ⇒ Số lần truy cập dữ liệu RAM tối thiểu đạt **`2`** (`LOAD x` + `STORE y`) cho **cả 3 kiểu lệnh** khi hằng `2, 3` là immediate!
- *(Với hằng `2, 3` nằm trong RAM, mỗi hằng phải đọc thêm `1` lần → tối thiểu `4` lần truy cập dữ liệu RAM.)*

### (a) Lệnh **1-address (`ACC`)** *(có thêm Register-file `R1, R2`)*

> *Giải thích:* Trong máy `1-address` có Register-file, toán hạng duy nhất của lệnh có thể là ô RAM (`x`, `y`), thanh ghi (`R1`, `R2`), hoặc hằng immediate (`2`, `3`). Thao tác giữa `ACC` và `R1, R2` tốn **`0` RAM**.

| # | Lệnh | Đọc RAM | Ghi RAM | Tổng truy cập dữ liệu | Ý nghĩa |
|---:|---|---:|---:|---:|---|
| 1 | `LOAD x` | `1` (`x`) | `0` | `1` | `ACC = x` *(lần đọc RAM duy nhất)* |
| 2 | `STORE R1` | `0` | `0` | `0` | `R1 = ACC (= x)` |
| 3 | `MUL R1` | `0` | `0` | `0` | `ACC = ACC * R1 = x²` |
| 4 | `STORE R2` | `0` | `0` | `0` | `R2 = ACC (= x²)` |
| 5 | `LOAD R1` | `0` | `0` | `0` | `ACC = R1 (= x)` |
| 6 | `MUL 2` | `0` *(+1 nếu `2` ở RAM)* | `0` | `0` *(1 nếu `2` ở RAM)* | `ACC = ACC * 2 = 2x` |
| 7 | `ADD R2` | `0` | `0` | `0` | `ACC = ACC + R2 = x² + 2x` |
| 8 | `ADD 3` | `0` *(+1 nếu `3` ở RAM)* | `0` | `0` *(1 nếu `3` ở RAM)* | `ACC = ACC + 3` |
| 9 | `STORE y` | `0` | `1` (`y`) | `1` | `y = ACC` *(lần ghi RAM duy nhất)* |
| **Tổng** | **`9` lệnh** | **`1`** *(3 nếu hằng ở RAM)* | **`1`** | **`2`** *(4 nếu hằng ở RAM)* | Đạt mức tối thiểu **`2`** |

> *Mẹo phụ (nếu rút gọn biểu thức Horner `y = x(x + 2) + 3`):* Chỉ cần `1` thanh ghi `R1` và `6` lệnh (`LOAD x`, `STORE R1`, `ADD 2`, `MUL R1`, `ADD 3`, `STORE y`) vẫn đạt đúng **`2`** lần truy cập RAM! Tuy nhiên khi làm bài thi, cách trực tiếp `9` lệnh ở bảng trên dễ viết máy móc và không dễ sai.

### (b) Lệnh **2-address** *(có Register-file `R1, R2`)*

| # | Lệnh | Đọc RAM | Ghi RAM | Tổng truy cập dữ liệu | Ý nghĩa |
|---:|---|---:|---:|---:|---|
| 1 | `LOAD R1, x` | `1` (`x`) | `0` | `1` | `R1 = x` *(lần đọc RAM duy nhất)* |
| 2 | `MOV R2, R1` | `0` | `0` | `0` | `R2 = x` |
| 3 | `MUL R2, R1` | `0` | `0` | `0` | `R2 = R2 * R1 = x²` |
| 4 | `MUL R1, 2` | `0` *(+1 nếu `2` ở RAM)* | `0` | `0` *(1 nếu `2` ở RAM)* | `R1 = R1 * 2 = 2x` |
| 5 | `ADD R2, R1` | `0` | `0` | `0` | `R2 = R2 + R1 = x² + 2x` |
| 6 | `ADD R2, 3` | `0` *(+1 nếu `3` ở RAM)* | `0` | `0` *(1 nếu `3` ở RAM)* | `R2 = R2 + 3` |
| 7 | `STORE y, R2` | `0` | `1` (`y`) | `1` | `y = R2` *(lần ghi RAM duy nhất)* |
| **Tổng** | **`7` lệnh** | **`1`** *(3 nếu hằng ở RAM)* | **`1`** | **`2`** *(4 nếu hằng ở RAM)* | Đạt mức tối thiểu **`2`** |

### (c) Lệnh **3-address** *(có Register-file `R1, R2, R3`)*

| # | Lệnh | Đọc RAM | Ghi RAM | Tổng truy cập dữ liệu | Ý nghĩa |
|---:|---|---:|---:|---:|---|
| 1 | `LOAD R1, x` | `1` (`x`) | `0` | `1` | `R1 = x` *(lần đọc RAM duy nhất)* |
| 2 | `MUL R2, R1, R1` | `0` | `0` | `0` | `R2 = x * x = x²` |
| 3 | `MUL R3, R1, 2` | `0` *(+1 nếu `2` ở RAM)* | `0` | `0` *(1 nếu `2` ở RAM)* | `R3 = x * 2 = 2x` |
| 4 | `ADD R2, R2, R3` | `0` | `0` | `0` | `R2 = x² + 2x` |
| 5 | `ADD R2, R2, 3` | `0` *(+1 nếu `3` ở RAM)* | `0` | `0` *(1 nếu `3` ở RAM)* | `R2 = x² + 2x + 3` |
| 6 | `STORE y, R2` | `0` | `1` (`y`) | `1` | `y = R2` *(lần ghi RAM duy nhất)* |
| **Tổng** | **`6` lệnh** | **`1`** *(3 nếu hằng ở RAM)* | **`1`** | **`2`** *(4 nếu hằng ở RAM)* | Đạt mức tối thiểu **`2`** *(cân bằng nhất)* |

### So sánh trực diện Bài 9.1 (không RF) vs Bài 9.2 (có RF) *(hằng là immediate)*

| Kiểu lệnh | Số lệnh (9.1 / 9.2) | Truy cập dữ liệu RAM (9.1) | Truy cập dữ liệu RAM (9.2) | Giảm được |
|---|---|---|---|---|
| **(a) 1-address** | `8` / `9` *(Horner: `6`)* | `6` | **`2`** | Giảm `4` lần (`66.7%`) |
| **(b) 2-address** | `7` / `7` | `16` | **`2`** | Giảm `14` lần (`87.5%`) |
| **(c) 3-address** | `4` / `6` | `10` | **`2`** | Giảm `8` lần (`80.0%`) |

---

## Bài 9.3 — Thao tác `Stack`, `FIFO Queue`, và `LIFO Queue` bằng lệnh **3-address**

- **Ký hiệu dùng chung:** `M[addr]` là ô nhớ RAM tại địa chỉ `addr`. Mảng chứa `N` phần tử chiếm các ô `Base` đến `Base + N - 1`, đặt `Limit = Base + N`.

### (a) Push-down Stack *(LIFO — vào sau, ra trước)*

- **Ý nghĩa con trỏ:** `Top` luôn trỏ tới **ô trống kế tiếp sẽ ghi vào** (khởi tạo `Top = Base`).
  - Kiểm tra **rỗng**: `Top == Base` (khi Pop phải chặn nếu `Top <= Base`).
  - Kiểm tra **đầy**: `Top == Limit` (khi Push phải chặn nếu `Top >= Limit`).
- **Chuỗi lệnh 3-address:**
  ```text
  ; --- PUSH (ghi giá trị val vào đỉnh stack) ---
  1. BGE  Top, Limit, STACK_FULL   ; kiểm tra đầy: nếu Top >= Limit thì dừng
  2. MOV  M[Top], val              ; ghi val vào ô trống hiện tại M[Top]
  3. ADD  Top, Top, 1              ; đẩy con trỏ Top tiến tới ô trống kế tiếp

  ; --- POP (đọc giá trị đỉnh stack vào out) ---
  1. BLE  Top, Base, STACK_EMPTY   ; kiểm tra rỗng: nếu Top <= Base thì dừng
  2. SUB  Top, Top, 1              ; lùi con trỏ Top về phần tử mới nhất
  3. MOV  out, M[Top]              ; đọc phần tử ra biến out
  ```
- *Lưu ý hướng địa chỉ:* Nếu đề quy ước ngăn xếp phát triển **xuống địa chỉ thấp** (*push-down* theo nghĩa giảm địa chỉ), chỉ cần đổi thứ tự/dấu: Push làm `SUB Top, Top, 1` rồi `MOV M[Top], val`; Pop làm `MOV out, M[Top]` rồi `ADD Top, Top, 1`.
- **Ví dụ minh họa (`Base = 100`, `N = 4`, `Limit = 104`, ban đầu `Top = 100`):**
  1. **Push `10`:** `100 < 104` (OK) → `M[100] = 10` → `Top = 101`.
  2. **Push `20`:** `101 < 104` (OK) → `M[101] = 20` → `Top = 102`.
  3. **Pop `out`:** `102 > 100` (OK) → `Top = 101` → `out = M[101] = 20` *(vào sau `20` ra trước)*.
  4. **Pop `out`:** `101 > 100` (OK) → `Top = 100` → `out = M[100] = 10` *(giờ `Top == Base` → rỗng)*.

### (b) FIFO Queue *(First-In, First-Out — hàng đợi vào trước, ra trước)*

- **Ý nghĩa con trỏ (mô hình hàng đợi vòng cỡ `N`):**
  - `Front`: chỉ số phần tử **cũ nhất** sắp được đọc ra (khởi tạo `Front = 0`).
  - `Back`: chỉ số **ô trống kế tiếp** sắp được ghi vào (khởi tạo `Back = 0`).
  - `Count`: số phần tử hiện có (khởi tạo `Count = 0`). Dùng `Count` để **phân biệt rạch ròi** trạng thái rỗng (`Count == 0`) và đầy (`Count == N`), tránh nhầm lẫn khi `Front == Back`!
- **Chuỗi lệnh 3-address:**
  ```text
  ; --- WRITE / ENQUEUE (ghi giá trị val vào cuối hàng đợi) ---
  1. BGE  Count, N, FIFO_FULL          ; kiểm tra đầy: nếu Count >= N thì dừng
  2. ADD  Addr, Base, Back             ; tính địa chỉ tuyệt đối = Base + Back
  3. MOV  M[Addr], val                 ; ghi val vào cuối hàng đợi
  4. ADD  Back, Back, 1                ; tiến chỉ số Back lên 1
  5. MOD  Back, Back, N                ; quay vòng về 0 khi chạm N (bỏ dòng này nếu tuyến tính)
  6. ADD  Count, Count, 1              ; tăng số phần tử đang có

  ; --- READ / DEQUEUE (đọc giá trị ở đầu hàng đợi vào out) ---
  1. BEQ  Count, 0, FIFO_EMPTY         ; kiểm tra rỗng: nếu Count == 0 thì dừng
  2. ADD  Addr, Base, Front            ; tính địa chỉ tuyệt đối = Base + Front
  3. MOV  out, M[Addr]                 ; đọc phần tử cũ nhất ra biến out
  4. ADD  Front, Front, 1              ; tiến chỉ số Front lên 1
  5. MOD  Front, Front, N              ; quay vòng về 0 khi chạm N (bỏ dòng này nếu tuyến tính)
  6. SUB  Count, Count, 1              ; giảm số phần tử đang có
  ```
- *Ghi chú:* Nếu tập lệnh không có `MOD`, thay bằng kiểm tra tràn chỉ số: `BLT Back, N, SKIP` → `MOV Back, 0` (tương tự cho `Front`).
- **Ví dụ minh họa (`Base = 200`, `N = 4`, ban đầu `Front = 0`, `Back = 0`, `Count = 0`):**
  1. **Write `10`:** `Count = 0 < 4` (OK) → `Addr = 200`, `M[200] = 10` → `Back = 1`, `Count = 1`.
  2. **Write `20`:** `Count = 1 < 4` (OK) → `Addr = 201`, `M[201] = 20` → `Back = 2`, `Count = 2`.
  3. **Read `out`:** `Count = 2 ≠ 0` (OK) → `Addr = 200`, `out = M[200] = 10` → `Front = 1`, `Count = 1` *(vào trước `10` ra trước)*.
  4. **Read `out`:** `Count = 1 ≠ 0` (OK) → `Addr = 201`, `out = M[201] = 20` → `Front = 2`, `Count = 0` *(rỗng)*.

### (c) LIFO Queue *(Last-In, First-Out — cùng nguyên lý với Stack)*

- **Ý nghĩa con trỏ:** `Tail` luôn trỏ tới **ô trống kế tiếp sau phần tử vừa ghi mới nhất** (khởi tạo `Tail = Base`).
  - Kiểm tra **rỗng**: `Tail == Base`.
  - Kiểm tra **đầy**: `Tail == Limit`.
- **Chuỗi lệnh 3-address:**
  ```text
  ; --- WRITE (ghi giá trị val vào cuối hàng đợi LIFO) ---
  1. BGE  Tail, Limit, LIFO_FULL   ; kiểm tra đầy: nếu Tail >= Limit thì dừng
  2. MOV  M[Tail], val             ; ghi val vào ô trống hiện tại M[Tail]
  3. ADD  Tail, Tail, 1            ; tiến con trỏ Tail lên 1

  ; --- READ (đọc giá trị mới nhất ra out) ---
  1. BLE  Tail, Base, LIFO_EMPTY   ; kiểm tra rỗng: nếu Tail <= Base thì dừng
  2. SUB  Tail, Tail, 1            ; lùi con trỏ Tail về phần tử vừa ghi gần nhất
  3. MOV  out, M[Tail]             ; đọc phần tử đó ra biến out
  ```
- **Ví dụ minh họa (`Base = 300`, `N = 4`, `Limit = 304`, ban đầu `Tail = 300`):**
  1. **Write `10`:** `300 < 304` (OK) → `M[300] = 10` → `Tail = 301`.
  2. **Write `20`:** `301 < 304` (OK) → `M[301] = 20` → `Tail = 302`.
  3. **Read `out`:** `302 > 300` (OK) → `Tail = 301` → `out = M[301] = 20` *(vào sau `20` ra trước)*.
  4. **Read `out`:** `301 > 300` (OK) → `Tail = 300` → `out = M[300] = 10` *(rỗng)*.
- **Điểm cần nhớ:** `(a) Push-down Stack` và `(c) LIFO Queue` có **cùng hành vi logic** (vào sau ra trước); khác nhau chủ yếu ở tên gọi con trỏ (`Top` vs `Tail`) và hướng tăng/giảm nếu đề quy định stack "push down" về phía địa chỉ nhỏ hơn.

---

## Bài 9.6 — Tính tích vô hướng `S = ∑(i=1..100) a[i] * x[i]` *(lệnh 2-address)*

- **Giả định:** Mỗi phần tử mảng chiếm `1` ô địa chỉ (nếu hệ thống định địa chỉ theo byte và mỗi phần tử `4` byte thì thay bước `+1` bằng `+4`). Hai mảng bắt đầu tại `BaseA` (chứa `a1..a100`) và `BaseX` (chứa `x1..x100`).

### (a) **Direct addressing** *(địa chỉ trực tiếp — ghi cứng trong lệnh)*

Vì địa chỉ ô nhớ nằm cố định trong từng lệnh, ta **không thể dùng 1 vòng lặp chuẩn** để quét `a1..a100` (nếu cố sửa trực tiếp mã lệnh — *self-modifying code* — thì vi phạm an toàn và phá cache/pipeline). Do đó phải **trải vòng lặp (unroll) 100 lần**:

```text
MOV  SUM, #0          ; (1)   SUM = 0
; --- i = 1 ---
MOV  T, a1            ; (2)   T = a[1]
MUL  T, x1            ; (3)   T = a[1] * x[1]
ADD  SUM, T           ; (4)   SUM = SUM + T
; --- i = 2 ---
MOV  T, a2            ; (5)   T = a[2]
MUL  T, x2            ; (6)   T = a[2] * x[2]
ADD  SUM, T           ; (7)   SUM = SUM + T
; ... lặp lại y hệt thêm 97 cụm nữa cho i = 3..99 ...
; --- i = 100 ---
MOV  T, a100          ; (299) T = a[100]
MUL  T, x100          ; (300) T = a[100] * x[100]
ADD  SUM, T           ; (301) SUM = SUM + T
```

- **Tổng số lệnh tĩnh (trong bộ nhớ):** `1 + 100 × 3 =` **`301` lệnh**! *(Nếu `1000` phần tử → `3001` lệnh — mã chương trình phình rất lớn.)*
- **Tổng số lệnh thực thi động:** **`301` lệnh** (không tốn lệnh quản lý vòng lặp `CNT`/`SUB`/`BNZ`).

### (b) **Relative addressing** *(địa chỉ tương đối `Base(R_off)`)*

Địa chỉ hiệu dụng `EA = Base + R_off`. Do không có tự tăng, mỗi vòng lặp **bắt buộc phải có lệnh cộng tay `ADD R_off, #1`**:

```text
MOV  SUM, #0            ; (1) khởi tạo tổng S = 0
MOV  R_off, #0          ; (2) offset bắt đầu từ 0
MOV  CNT, #100          ; (3) bộ đếm 100 phần tử
LOOP:
  MOV  T, BaseA(R_off)  ; (4) T = M[BaseA + R_off] = a[i]
  MUL  T, BaseX(R_off)  ; (5) T = T * M[BaseX + R_off] = a[i] * x[i]
  ADD  SUM, T           ; (6) SUM = SUM + T
  ADD  R_off, #1        ; (7) tự tăng offset lên 1 (hoặc #4 nếu 4 byte/pt)
  SUB  CNT, #1          ; (8) giảm bộ đếm vòng lặp
  BNZ  LOOP             ; (9) lặp lại khi CNT ≠ 0
```

- **Tổng số lệnh tĩnh:** `3` lệnh khởi tạo + **`6` lệnh thân vòng** = **`9` lệnh**.
- **Tổng số lệnh thực thi động (100 vòng):** `3 + 100 × 6 =` **`603` lệnh**.

### (c) **Indexed auto-increment addressing** *(chỉ số tự tăng `(Rn)+`)*

Ký hiệu `(R1)+` nghĩa là đọc `M[R1]` rồi phần cứng **tự tăng `R1 = R1 + 1`** ngay trong cùng lệnh (tương tự `(R2)+`). Nhờ đó bỏ được lệnh `ADD R_off, #1` trong vòng lặp:

```text
MOV  SUM, #0            ; (1) khởi tạo tổng S = 0
MOV  R1, #BaseA         ; (2) R1 trỏ tới đầu mảng A (a[1])
MOV  R2, #BaseX         ; (3) R2 trỏ tới đầu mảng X (x[1])
MOV  CNT, #100          ; (4) bộ đếm 100 phần tử
LOOP:
  MOV  T, (R1)+         ; (5) T = M[R1], rồi tự tăng R1 = R1 + 1
  MUL  T, (R2)+         ; (6) T = T * M[R2], rồi tự tăng R2 = R2 + 1
  ADD  SUM, T           ; (7) SUM = SUM + T
  SUB  CNT, #1          ; (8) CNT = CNT - 1
  BNZ  LOOP             ; (9) lặp lại khi CNT ≠ 0
```

- **Tổng số lệnh tĩnh:** `4` lệnh khởi tạo + **`5` lệnh thân vòng** = **`9` lệnh**.
- **Tổng số lệnh thực thi động (100 vòng):** `4 + 100 × 5 =` **`504` lệnh** *(ít hơn Relative **`99` lệnh** thực thi động!)*.

### Bảng so sánh tổng hợp Bài 9.6

| Chế độ địa chỉ | Lệnh khởi tạo | Lệnh trong vòng | Tổng lệnh tĩnh | Tổng lệnh thực thi (100 pt) | Nhận xét |
|---|---:|---:|---:|---:|---|
| **(a) Direct** | `1` | *(unroll)* | **`301`** | `301` | Mã chương trình rất lớn, không mở rộng được |
| **(b) Relative** | `3` | `6` | **`9`** | `603` | Mã ngắn nhưng tốn thêm lệnh tăng `R_off` mỗi vòng |
| **(c) Indexed auto-increment** | `4` | **`5`** | **`9`** | **`504`** | **Tối ưu nhất:** mã ngắn và giảm vòng lặp gọn sạch |

---

## Bài 9.13 — Mở rộng số thanh ghi trong Register-file

- **Đề bài:** Muốn hỗ trợ Register-file có `N` thanh ghi gồm **(a) 16**, **(b) 32**, **(c) 64**, **(d) 256** thanh ghi thì mỗi trường chọn thanh ghi (`Src1`, `Src2`, `Dst`) cần bao nhiêu bit? Phân tích tác động lên lệnh **3-address độ dài cố định `32-bit`**.
- **Công thức:** Tìm số bit `k` sao cho `2^k = N`, tức **`k = log2(N)`**. Với lệnh 3-address có `3` trường thanh ghi (`Dst, Src1, Src2`), tổng số bit dành cho thanh ghi là **`3 × k`**, số bit còn lại cho **`Opcode + Immediate/Offset`** là **`32 - 3k`**.

### Phép tính cụ thể và bảng ngân sách bit (`32-bit`, lệnh 3-address)

| Câu | Số thanh ghi `N` | Kiểm tra `2^k = N` | Bit / trường `k = log2(N)` | Tổng bit `3` trường (`3 × k`) | Bit còn lại (`32 - 3k`) cho `Opcode + Immediate/Offset` |
|---|---:|---|---:|---:|---:|
| **(a)** | `16` | `2^4 = 16` | **`4` bit** | **`12` bit** | **`20` bit** *(rất rộng rãi)* |
| **(b)** | `32` | `2^5 = 32` | **`5` bit** | **`15` bit** | **`17` bit** *(chuẩn MIPS/RISC)* |
| **(c)** | `64` | `2^6 = 64` | **`6` bit** | **`18` bit** | **`14` bit** *(bắt đầu chật)* |
| **(d)** | `256` | `2^8 = 256` | **`8` bit** | **`24` bit** | **`8` bit** *(quá ít!)* |

- **Hệ quả thiết kế:**
  - Nếu giữ nguyên độ dài lệnh `32-bit`, tăng `N` làm phần `Opcode + Immediate/Offset` co lại rất nhanh.
  - Ở trường hợp **(d) `256` thanh ghi**, `3` trường đã chiếm hết `24/32` bit; nếu `Opcode` cần `6` bit thì `Immediate/Offset` chỉ còn `8 - 6 = 2` bit (không đủ dùng cho hằng số hay địa chỉ nhảy). Lúc này phải **tăng độ dài lệnh** (ví dụ `64-bit`) hoặc **chuyển sang khuôn dạng 2-address** (`2 × 8 = 16` bit, còn `16` bit cho `Opcode + Immediate/Offset`).

---

## Bài 9.18 — Tính `abs(x)` trên **RISC 4 tầng pipeline** *(có vs không Branch Prediction)*

- **Đề bài:** Viết chương trình tính `y = |x|` (`if x < 0 then y = -x else y = x`) trên máy RISC 4 tầng (**`IF → ID → EX → WB`**). So sánh số chu kỳ khi:
  - **(a) Không dự đoán nhánh** (chèn `3 NOP` sau lệnh nhánh `BGE`).
  - **(b) Có dự đoán nhánh** (luôn đoán ***NOT taken*** — không nhảy).

- **Chương trình RISC mẫu:**
  ```text
  100: BGE    x, 0, +2    ; nếu x >= 0 thì nhảy tới địa chỉ 100 + 2 = 102
  101: SUB    x, 0, x     ; nếu x < 0 thì đảo dấu: x = 0 - x = -x
  102: STORE  y, x        ; lưu kết quả y = x
  ```
- **Quy ước timeline:** Lệnh `100: BGE` chạy `IF(t0) → ID(t1) → EX(t2) → WB(t3)`. Điều kiện nhánh `x >= 0` và địa chỉ đích `102` được xác định tại **cuối tầng `EX` (cuối `t2`)**.

---

### (a) KHÔNG dự đoán nhánh *(chèn `3 NOP` sau `100: BGE`)*

Chèn `3 NOP` ngay sau `BGE` để chờ lệnh nhánh đi hết cả `4` tầng (`t0..t3`) trước khi nạp lệnh tiếp theo ở `t4`.

#### Trường hợp 1: `x < 0` (*NOT taken* — thực thi `100 → 101 → 102`)

| Lệnh | `t0` | `t1` | `t2` | `t3` | `t4` | `t5` | `t6` | `t7` | `t8` |
|---|---|---|---|---|---|---|---|---|---|
| `100: BGE x, 0, +2` | `IF` | `ID` | `EX` | `WB` | | | | | |
| `NOP 1` | | `IF` | `ID` | `EX` | `WB` | | | | |
| `NOP 2` | | | `IF` | `ID` | `EX` | `WB` | | | |
| `NOP 3` | | | | `IF` | `ID` | `EX` | `WB` | | |
| `101: SUB x, 0, x` | | | | | `IF` | `ID` | `EX` | `WB` | |
| `102: STORE y, x` | | | | | | `IF` | `ID` | `EX` | `WB` |

→ Hoàn tất ở cuối **`t8`** ⇒ **`9` chu kỳ** (`t0..t8`, tức `8 - 0 + 1 = 9`).

#### Trường hợp 2: `x ≥ 0` (*TAKEN* — nhảy thẳng `100 → 102`, bỏ qua `101`)

| Lệnh | `t0` | `t1` | `t2` | `t3` | `t4` | `t5` | `t6` | `t7` | `t8` |
|---|---|---|---|---|---|---|---|---|---|
| `100: BGE x, 0, +2` | `IF` | `ID` | `EX` | `WB` | | | | | |
| `NOP 1` | | `IF` | `ID` | `EX` | `WB` | | | | |
| `NOP 2` | | | `IF` | `ID` | `EX` | `WB` | | | |
| `NOP 3` | | | | `IF` | `ID` | `EX` | `WB` | | |
| `102: STORE y, x` | | | | | `IF` | `ID` | `EX` | `WB` | |

→ Hoàn tất ở cuối **`t7`** ⇒ **`8` chu kỳ** (`t0..t7`, tức `7 - 0 + 1 = 8`).

> *Ghi chú chặt chẽ:* Nếu mạch điều khiển cho phép nạp lệnh mới ngay khi nhánh xong `EX` (`t2`) thì chỉ cần `2 NOP` (lệnh kế tiếp bắt đầu `IF` ở `t3`, giảm `1` chu kỳ mỗi trường hợp: `8` và `7`). Cách chèn `3 NOP` ở trên là cách bảo thủ (chờ nhánh đi hết `4` tầng `IF..WB`).

---

### (b) CÓ dự đoán nhánh — luôn đoán ***NOT taken***

Không chèn `NOP`: ngay ở `t1` nạp tiếp `101: SUB`, ở `t2` nạp tiếp `102: STORE`.

#### Trường hợp 1: Đoán ĐÚNG — `x < 0` (*NOT taken*, thực thi `100 → 101 → 102`)

| Lệnh | `t0` | `t1` | `t2` | `t3` | `t4` | `t5` | `t6` | `t7` | `t8` |
|---|---|---|---|---|---|---|---|---|---|
| `100: BGE x, 0, +2` | `IF` | `ID` | `EX` | `WB` | | | | | |
| `101: SUB x, 0, x` | | `IF` | `ID` | `EX` | `WB` | | | | |
| `102: STORE y, x` | | | `IF` | `ID` | `EX` | `WB` | | | |

- Ở cuối **`t2`**, `BGE` xác nhận `x < 0` (không nhảy) ⇒ **đoán đúng**, không cần hủy lệnh nào!
- Hoàn tất ở cuối **`t5`** ⇒ **`6` chu kỳ** (`t0..t5`, khớp công thức pipeline lý tưởng `n + 3 = 3 + 3 = 6`).

#### Trường hợp 2: Đoán SAI — `x ≥ 0` (*TAKEN*, phải nhảy tới `102: STORE`)

| Lệnh | `t0` | `t1` | `t2` | `t3` | `t4` | `t5` | `t6` | `t7` | `t8` |
|---|---|---|---|---|---|---|---|---|---|
| `100: BGE x, 0, +2` | `IF` | `ID` | `EX` | `WB` | | | | | |
| `101: SUB x, 0, x` *(đoán sai)* | | `IF` | `ID` | **`FLUSH`** | | | | | |
| `102: STORE y, x` *(bản nạp theo nhánh sai)* | | | `IF` | **`FLUSH`** | | | | | |
| `102: STORE y, x` *(nạp lại từ đích nhảy `102`)* | | | | `IF` | `ID` | `EX` | `WB` | | |

- Ở cuối **`t2`** (`EX` của `BGE`), máy phát hiện `x ≥ 0` (**phải nhảy** tới `102`).
- Sang đầu **`t3`**, hủy (`FLUSH`) 2 lệnh đã nạp theo nhánh đoán sai (`101: SUB` chưa vào `EX`/`WB` nên chưa làm hỏng thanh ghi `x`, và slot `102` nạp tuần tự ở `t2`), đồng thời nạp lại `102: STORE` từ địa chỉ đích nhảy ở **`t3`**.
- Hoàn tất ở cuối **`t6`** ⇒ **`7` chu kỳ** (`t0..t6`, tức `6 - 0 + 1 = 7`).

---

### Lưu ý quan trọng về Data Hazard (`101: SUB` ghi `x`, `102: STORE` đọc `x`)

- Trong các kịch bản có thực thi `101: SUB` (**trường hợp `x < 0`**):
  - `101: SUB x, 0, x` tính xong `x` mới ở cuối tầng **`EX`** (`t3` ở `(b)` / `t6` ở `(a)`) và ghi vào thanh ghi ở tầng **`WB`** (`t4` / `t7`).
  - `102: STORE y, x` cần đọc `x` ngay ở **`ID`** / **`EX`** của chu kỳ kế tiếp.
  - **Với giả định CÓ *forwarding* (`EX → EX`):** `x` mới từ đầu ra ALU của `SUB` được chuyển thẳng cho `STORE` mà **không tốn stall**, nên số chu kỳ vẫn đúng là **`6`** (câu `b`) và **`9`** (câu `a`). *(Đây là giả định chuẩn khi đề chỉ tập trung đánh giá control hazard của dự đoán nhánh.)*
  - **Nếu KHÔNG có *forwarding*:** `STORE` phải chờ `SUB` hoàn tất `WB` (thêm `1` đến `2` chu kỳ stall tùy thanh ghi có hỗ trợ ghi nửa đầu / đọc nửa sau chu kỳ hay không).
- Trong các kịch bản **`x ≥ 0`**, lệnh `101: SUB` không được commit (bị bỏ qua hoặc bị `FLUSH`), nên **không xảy ra data hazard** trên `x`.

### Kết luận so sánh Bài 9.18

| Kịch bản | `x < 0` (*NOT taken*) | `x ≥ 0` (*TAKEN*) | Nhận xét |
|---|---|---|---|
| **(a) Không dự đoán (`3 NOP`)** | `9` chu kỳ (`t0..t8`) | `8` chu kỳ (`t0..t7`) | Chậm ở cả 2 nhánh do luôn tốn `3 NOP` |
| **(b) Dự đoán *NOT taken*** | **`6` chu kỳ** (`t0..t5`) | **`7` chu kỳ** (`t0..t6`) | Nhanh hơn **`3` chu kỳ** (`x < 0`, giảm `33.3%`) và **`1` chu kỳ** (`x ≥ 0`, giảm `12.5%`) so với `(a)`! |

> **Kết luận:** Trong bài `abs(x)` trên pipeline 4 tầng với `3 NOP`, **có dự đoán nhánh (*NOT taken*) luôn nhanh hơn hoặc thắng ở cả 2 trường hợp** (`6 < 9` và `7 < 8`; ngay cả khi so với cách chèn tối thiểu `2 NOP`, đoán đúng vẫn nhanh hơn `2` chu kỳ và đoán sai hòa `7 = 7`).

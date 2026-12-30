# Bài tập sách Gajski — Chương 3 CE118 *(Ch. 8: Register-Transfer Design)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 8.16 Problems (tr. 385–386)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **★ Danh sách CÔ GIAO ôn tập (Chương 8):** **`8.5, 8.8, 8.9, 8.10`** *(đã giải đầy đủ hết bên dưới!)*.

---

## Bài 8.4 — Biểu đồ ASM cho bộ đếm thập phân (`0..9`) có 3 ngõ ra `L5, E5, G5`
- **Đề bài:** Vẽ mô tả ASM cho bộ đếm `0 → 1 → ... → 9 → 0` có 3 ngõ ra: **`L5`** (`Count < 5`), **`E5`** (`Count = 5`), **`G5`** (`Count > 5`).
- **Lời giải (cấu trúc ASM chuẩn):**
  - **State `S0` (State Box):** `Count = 0` → chuyển sang `S1`.
  - **State `S1` (lặp mỗi nhịp):**
    - Hộp điều kiện **`Count < 5 ?`**:
      - *Nhánh `1` (Đúng):* Conditional Output Box **`L5 = 1`**, `E5 = 0, G5 = 0` → `Count = Count + 1` → quay lại `S1`.
      - *Nhánh `0` (Sai):* nối sang hộp điều kiện **`Count = 5 ?`**:
        - *Nhánh `1` (Đúng):* Conditional Output Box **`E5 = 1`**, `L5 = 0, G5 = 0` → `Count = Count + 1` → quay lại `S1`.
        - *Nhánh `0` (Sai, tức `Count > 5`):* Conditional Output Box **`G5 = 1`**, `L5 = 0, E5 = 0` → kiểm tra **`Count = 9 ?`**:
          - Nếu `1`: `Count = 0` → `S1`.
          - Nếu `0`: `Count = Count + 1` → `S1`.
- *(Kiểm tra 2 quy tắc ASM: mọi nhánh đều dẫn về trạng thái hợp lệ `S1`, không có nhánh treo!)*

---

## Bài 8.5 ★ `[ĐỀ CÔ GIAO]` — Bộ đếm đổi modulo theo tín hiệu `range`
- **Đề bài:** Thiết kế ASM cho bộ đếm đếm **`mod 4`** (`0..3`) khi **`range = 0`**, và **`mod 7`** (`0..6`) khi **`range = 1`**.
- **Lời giải:**
  - **State `S_count`:** kiểm tra **`range = 0 ?`**:
    - *Nhánh `1` (`mod 4`):* nếu `Count ≥ 3` → `Count = 0`; ngược lại → `Count = Count + 1` → quay lại `S_count`. *(Dùng `≥ 3` để an toàn ngay cả khi `range` đổi từ `1` sang `0` lúc `Count = 5`!)*
    - *Nhánh `0` (`mod 7`):* nếu `Count ≥ 6` → `Count = 0`; ngược lại → `Count = Count + 1` → quay lại `S_count`.

---

## Bài 8.7 — Biểu đồ ASM cho vòng lặp `while x < a` *(làm nền cho bài 8.20 & 8.22!)*
- **Đề bài:** Chuyển đoạn code sau thành biểu đồ ASM:
  ```text
  loop:
    while x < a do
      x1 = x + dx
      u1 = u - 3*x*u*dx - 3*y*dx
      y1 = y + u*dx
      x = x1; u = u1; y = y1
    end while
  ```
- **Cách tách trạng thái ASM (mỗi trạng thái thực hiện các phép không phụ thuộc nhau):**
  - **`S_cond`:** Decision Box **`x < a ?`** → nếu `0` thì thoát/dừng (`S_done`); nếu `1` thì sang `S1`.
  - **`S1`:** tính sẵn các phép nhân & cộng đầu:
    - `t1 = 3 * x`, `t2 = u * dx`, `t3 = 3 * y`, `x1 = x + dx`
  - **`S2`:** `t4 = t1 * t2` *(`= 3·x·u·dx`)*, `t5 = t3 * dx` *(`= 3·y·dx`)*, `y1 = y + t2`
  - **`S3`:** `t6 = u - t4`
  - **`S4`:** `u1 = t6 - t5` → cập nhật `x = x1; u = u1; y = y1` → quay lại **`S_cond`**.
  *(Đây chính là bài toán giải phương trình vi phân HAL nổi tiếng trong sách Gajski!)*

---

## Bài 8.8 ★ `[ĐỀ CÔ GIAO]` — Biểu đồ ASM cho **bộ nhân Shift-and-Add** *(rất sát đề tự luận!)*
- **Đề bài:** Vẽ biểu đồ ASM mô tả bộ nhân **dịch và cộng (shift-and-add)**: kiểm tra bit thấp nhất (`LSB`) của số nhân **`MR`**; nếu bằng **`1`** thì cộng số bị nhân **`MD`** vào tích riêng **`PP`**; sau đó dịch phải **`(PP, MR)`** đi `1` bit.
- **Lời giải ASM (5 bước cực rõ — giả sử nhân 2 số `n`-bit):**
  - **`S0` (State Box — Khởi tạo):** `PP = 0`, `Count = n` *(số bit)*, nạp `MD` và `MR` → sang `S1` *(khi `Start = 1`)*.
  - **`S1` (Kiểm tra bit thấp nhất):**
    - Decision Box **`MR[0] = 1 ?`**:
      - *Nhánh `1` (Đúng):* Conditional Output Box / State: **`PP = PP + MD`** *(nhớ giữ bit carry `C`!)*.
      - *Nhánh `0` (Sai):* giữ nguyên `PP`.
    - Sang `S2`.
  - **`S2` (Dịch phải & giảm đếm):**
    - Dịch phải ghép cặp `(C, PP, MR) >> 1` *(bit `PP[0]` rơi sang `MR[n-1]`, bit `C` rơi vào `PP[n-1]`)*.
    - `Count = Count - 1`.
    - Decision Box **`Count = 0 ?`**:
      - *Nhánh `0` (chưa đủ `n` vòng):* quay lại **`S1`**.
      - *Nhánh `1` (đủ `n` vòng):* bật **`Done = 1`** → quay về **`S0`** *(kết quả `2n`-bit nằm ở `(PP, MR)`)*.
- *Kiểm tra nhanh bằng số nhỏ:* `MD = 5 (0101)`, `MR = 3 (0011)`, `n = 4` → 4 vòng ra đúng `(PP, MR) = 0000 1111 = 15`!

---

## Bài 8.9 ★ `[ĐỀ CÔ GIAO]` — Thiết kế các khối thư viện chuyên biệt *(Library components)*
- **Đề bài:** Thiết kế các khối thực hiện đúng 4 chức năng sau:
  - **(a)** Trị tuyệt đối + dịch phải `3` bit (`|x| >> 3`)
  - **(b)** Trị tuyệt đối + dịch phải `1` hoặc `3` bit (`|x| >> 1` hoặc `|x| >> 3`)
  - **(c)** Cộng + dịch phải `3` bit (`(a + b) >> 3`)
  - **(d)** Cộng + dịch phải `1` hoặc `3` bit (`(a + b) >> 1` hoặc `(a + b) >> 3`)
- **Lời giải cực gọn (tư duy phần cứng thực tế — dịch phải cố định = chỉ NỐI DÂY, tốn `0` cổng!):**
  - **Khối trị tuyệt đối `ABS(x)`:** kiểm tra bit dấu `x[n-1]`; nếu `x[n-1] = 0` → giữ nguyên `x`; nếu `x[n-1] = 1` → lấy bù 2 (`x' + 1`, dùng `1` bộ bù + `1` bộ `MUX 2-to-1`).
  - **Khối dịch phải cố định `>> k`:** **KHÔNG cần thanh ghi dịch!** Chỉ nối dây lùi đi `k` vị trí (bit `i` mới lấy từ bit `i + k` cũ; `k` bit trái chèn `0` nếu không dấu hoặc nhân bản bit dấu nếu có dấu).
  - **(a) `|x| >> 3`:** nối thẳng `ABS` → nối dây dịch phải `3` bit.
  - **(b) `|x| >> 1` hoặc `>> 3`:** `ABS` → đưa vào **`1` bộ `MUX 2-to-1`** chọn giữa đầu dây `>> 1` (`Sel = 0`) và đầu dây `>> 3` (`Sel = 1`).
  - **(c) `(a + b) >> 3`:** `Adder (a + b)` → nối dây dịch phải `3` bit.
  - **(d) `(a + b) >> 1` hoặc `>> 3`:** `Adder (a + b)` → **`1` bộ `MUX 2-to-1`** chọn giữa đầu dây `>> 1` (`Sel = 0`) và đầu dây `>> 3` (`Sel = 1`).

---

## Bài 8.10 ★ `[ĐỀ CÔ GIAO]` — Thuật toán **Left-Edge** gán `t1..t8` *(Figure P8.10 — rất hay thi!)*
- **Đề bài:** Dùng **Left-Edge algorithm** để gán 8 biến `t1..t8` vào số thanh ghi ít nhất dựa trên bảng lifetime ở **Hình P8.10**.

![Hình P8.10 từ sách Gajski](../hinh/gajski_p8_10.png)

- **Bước 1 — Đọc lifetime từng biến từ bảng:**
  - `t1`: `s0–s3` (dài **`4`**)
  - `t2`: `s0–s2` (dài **`3`**)
  - `t3`: `s1–s4` (dài **`4`**)
  - `t4`: `s3–s4` (dài **`2`**)
  - `t5`: `s4–s6` (dài **`3`**)
  - `t6`: `s4–s5` (dài **`2`**)
  - `t7`: `s5–s6` (dài **`2`**)
  - `t8`: `s6–s7` (dài **`2`**)
- **Kiểm tra đỉnh đồng thời (cận dưới số thanh ghi):**
  - `s0`: 2 | `s1`: 3 | `s2`: 3 | `s3`: 3 | **`s4`: `4` (`t3, t4, t5, t6`)** | `s5`: 3 | `s6`: 3 | `s7`: 1.
  - ⇒ Cận dưới chắc chắn **`≥ 4` thanh ghi**.
- **Bước 2 — Sắp xếp tăng dần theo `cạnh trái` *(nếu trùng thì biến DÀI hơn đứng trước!)*:**
  `t1 (s0–s3)`, `t2 (s0–s2)`, `t3 (s1–s4)`, `t4 (s3–s4)`, `t5 (s4–s6)`, `t6 (s4–s5)`, `t7 (s5–s6)`, `t8 (s6–s7)`.
- **Bước 3 — Gom vào thanh ghi (đã kiểm chứng bằng Python!):**
  - **`R1`:** `t1 (s0–s3)` + `t5 (s4–s6)` *(còn trống `s7`, nhưng `t8` đã bị... xem dưới!)*
  - **`R2`:** `t2 (s0–s2)` + `t4 (s3–s4)` + `t7 (s5–s6)`
  - **`R3`:** `t3 (s1–s4)` + `t8 (s6–s7)`
  - **`R4`:** `t6 (s4–s5)`
- **Kết luận:** Gán tối thiểu **`4` thanh ghi** *(đúng bằng cận dưới `4`!)*.

---

## Bài 8.11 — **Graph Partitioning** trên Compatibility Graph *(Figure P8.11)*
- **Đề bài:** Gom nhóm các đỉnh trong **Hình P8.11 (a), (b), (c)** sao cho **không gom 2 đỉnh nối nét đứt** (*xung đột*), ưu tiên gom các đỉnh có **cạnh nét liền trọng số `s/d` lớn nhất** trước *(trọng số siêu đỉnh = tổng trọng số các cạnh từ siêu đỉnh tới từng đỉnh)*.

![Hình P8.11 từ sách Gajski](../hinh/gajski_p8_11.png)

- **Quy tắc làm tay chuẩn (mọi bài dạng này đều làm đúng 3 bước):**
  1. **Tìm cạnh nét liền lớn nhất** *(ưu tiên tổng `s + d` cao nhất, thường ưu tiên `s` trước nếu đề theo slide)*.
  2. **Gộp 2 đầu cạnh đó thành 1 siêu đỉnh `{u, v}`**:
     - Mọi cạnh **nét đứt** nối với `u` hoặc `v` trở thành **nét đứt của `{u, v}`**.
     - Nếu có đỉnh `w` nối **nét liền** tới cả `u` và `v` → **cộng dồn trọng số** `(s1+s2)/(d1+d2)`.
     - Nếu đỉnh `w` nối **1 nét đứt + 1 nét liền** tới `{u, v}` → **nét đứt thắng** (không thể gộp `w` vào `{u, v}`!).
  3. **Lặp lại cho tới khi giữa mọi siêu đỉnh đều là nét đứt** (không gộp được nữa).
- **Áp dụng minh họa trên đồ thị (a) (8 đỉnh: trên 3, giữa 2, dưới 3):**
  - Cạnh lớn nhất là **`2/2`** (nối đỉnh giữa-dưới và đỉnh phải-giữa) → gộp thành siêu đỉnh `S1`.
  - Tiếp tục gộp cạnh **`2/1`** (đỉnh trên-trái với dưới-phải, và đỉnh trên-giữa với dưới-giữa) nếu không đụng nét đứt!
  - Kết quả nhận được **ít nhất 2–3 nhóm không chứa nét đứt** (mỗi nhóm = 1 thanh ghi / 1 FU dùng chung).
- **Áp dụng trên (b):** ưu tiên cạnh **`3/2`** (phải-giữa với phải-dưới) và **`3/1`** (trên-trái với trái-giữa; trên-giữa với phải-giữa) → gom trước khi xét `2/1`, `1/3`, `1/2`, `1/1`.
- **Áp dụng trên (c):** ưu tiên cạnh **`2/1`** (trên-giữa với trên-phải; trên-phải với phải-giữa; trái-giữa với trên-giữa; trên-trái với dưới-phải) rồi **`2/0`**, **`1/1`**; nhớ **tránh hình thoi nét đứt** ở giữa!

---

## Bài 8.20 & 8.22 — Lập lịch **ASAP, ALAP** và **RC** cho vòng lặp Bài `8.7`
*(Phép toán trong thân vòng lặp: **`m1 = 3·x`, `m2 = u·dx`, `m3 = 3·y`, `a1 = x+dx`** → **`m4 = m1·m2`, `m5 = m3·dx`, `a2 = y+m2`** → **`s1 = u − m4`** → **`s2 = s1 − m5`**.)*
*(Tổng cộng: **`5` phép nhân (`*`)** và **`4` phép cộng/trừ (`+/-`)**.)*

### Bài 8.20 — Lịch **ASAP** và **ALAP** (không giới hạn tài nguyên)

| Chu kỳ | **ASAP** (làm sớm nhất) | **ALAP** (làm trễ nhất, hạn 4 chu kỳ) |
| :---: | :--- | :--- |
| **`s1`** | `m1 = 3*x`, `m2 = u*dx`, `m3 = 3*y`, `a1 = x+dx` | `m1 = 3*x`, `m2 = u*dx` |
| **`s2`** | `m4 = m1*m2`, `m5 = m3*dx`, `a2 = y+m2` | `m4 = m1*m2`, `m3 = 3*y` |
| **`s3`** | `s1 = u - m4` | `s1 = u - m4`, `m5 = m3*dx` |
| **`s4`** | `s2 = s1 - m5` | `s2 = s1 - m5`, `a1 = x+dx`, `a2 = y+m2` |

- **Độ linh động `mobility = ALAP − ASAP`:**
  - Đường tới hạn (`mobility = 0`): `m1, m2, m4, s1, s2` *(bắt buộc đúng lịch!)*.
  - **`m3`**: `s1 → s2` (**`mobility = 1`**).
  - **`m5`**: `s2 → s3` (**`mobility = 1`**).
  - **`a2`**: `s2 → s4` (**`mobility = 2`**).
  - **`a1`**: `s1 → s4` (**`mobility = 3`**!).

### Bài 8.22 — Lịch **Resource-Constrained (RC)** *(ưu tiên `mobility` nhỏ trước!)*
- **(a) `3` bộ nhân (`MUL`) + `2` bộ cộng/trừ (`ALU`):**
  - `s1`: `m1, m2, m3` *(đủ 3 MUL)* + `a1` *(1 ALU)*
  - `s2`: `m4, m5` *(2 MUL)* + `a2` *(1 ALU)*
  - `s3`: `s1` *(1 ALU)*
  - `s4`: `s2` *(1 ALU)* → **Tổng: `4` chu kỳ!** *(bằng ASAP dù cắt bớt tài nguyên!)*
- **(b) `2` `MUL` + `2` `ALU`:**
  - `s1`: `m1, m2` *(2 MUL, ưu tiên đường tới hạn!)* + `a1` *(1 ALU)*
  - `s2`: `m4, m3` *(2 MUL)* + `a2` *(1 ALU)*
  - `s3`: `m5` *(1 MUL)* + `s1` *(1 ALU)*
  - `s4`: `s2` *(1 ALU)* → **Vẫn chỉ `4` chu kỳ!** *(tận dụng đúng `mobility(m3)=1, mobility(m5)=1`!)*
- **(c) `2` `MUL` + `1` `ALU`:**
  - `s1`: `m1, m2` *(2 MUL)* + `a1` *(1 ALU)*
  - `s2`: `m4, m3` *(2 MUL)* + `a2` *(1 ALU)*
  - `s3`: `m5` *(1 MUL)* + `s1` *(1 ALU)*
  - `s4`: `s2` *(1 ALU)* → **Vẫn đúng `4` chu kỳ!** *(Nhờ `a1, a2, s1, s2` không trùng nhau, **tiết kiệm hẳn 1 ALU mà không chậm nhịp nào!**)*

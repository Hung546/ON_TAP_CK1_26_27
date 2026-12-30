# Bài tập sách Gajski — Chương 4 CE118 *(Ch. 9: Processor Design)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 9.12 Problems (tr. 432–433)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **★ Danh sách CÔ GIAO ôn tập (Chương 9):** **`9.1, 9.2`** *(đã giải đủ cả 2 ngay bên dưới!)*.

---

## Bài 9.1 ★ `[ĐỀ CÔ GIAO]` — Tính `y = x² + 2x + 3` theo 3 kiểu lệnh *(KHÔNG có Register-file)*
- **Đề bài:** Viết chuỗi lệnh tính **`y = x² + 2x + 3`** (tức `x*x + 2*x + 3`) dùng **(a) 3-address**, **(b) 2-address**, **(c) 1-address (Accumulator `ACC`)**. Đếm số lệnh và số lần truy cập dữ liệu bộ nhớ *(biến `x`, hằng, biến tạm `T1, T2`, `y`)*.

### (a) Lệnh **3-address** *(không có thanh ghi tạm → dùng `T1, T2` trong RAM)*
```text
1. MUL  T1, x, x      ; T1 = x²     (đọc x, x; ghi T1 -> 3 lần RAM)
2. MUL  T2, 2, x      ; T2 = 2x     (đọc x; ghi T2 -> 2 lần RAM, 2 là hằng)
3. ADD  T1, T1, T2    ; T1 = x²+2x  (đọc T1, T2; ghi T1 -> 3 lần RAM)
4. ADD  y,  T1, 3     ; y  = T1+3   (đọc T1; ghi y -> 2 lần RAM)
```
→ **`4` lệnh**, **`10` lần truy cập dữ liệu RAM** *(nếu tính cả hằng số `2`, `3` trong RAM thì thêm `2` lần)*.

### (b) Lệnh **2-address**
```text
1. MOV  T1, x         ; T1 = x       (2)
2. MUL  T1, x         ; T1 = x²      (3: đọc T1, x; ghi T1)
3. MOV  T2, 2         ; T2 = 2       (1)
4. MUL  T2, x         ; T2 = 2x      (3)
5. ADD  T1, T2        ; T1 = x²+2x   (3)
6. ADD  T1, 3         ; T1 = T1+3    (2)
7. MOV  y,  T1        ; y  = T1      (2)
```
→ **`7` lệnh**, **`16` lần truy cập dữ liệu RAM**.

### (c) Lệnh **1-address** *(có 1 thanh ghi `ACC`)*
```text
1. LOAD  x            ; ACC = x      (1)
2. MUL   x            ; ACC = x²     (1)
3. STORE T1           ; T1 = x²      (1)
4. LOAD  x            ; ACC = x      (1)
5. MUL   2            ; ACC = 2x     (0 nếu immediate, 1 nếu từ RAM)
6. ADD   T1           ; ACC = x²+2x  (1)
7. ADD   3            ; ACC = T1+3   (0 nếu immediate)
8. STORE y            ; y = ACC      (1)
```
→ **`8` lệnh**, **`6` lần truy cập dữ liệu RAM** *(8 nếu hằng `2, 3` nằm trong RAM)*.

---

## Bài 9.2 ★ `[ĐỀ CÔ GIAO]` — Làm lại Bài `9.1` khi **CÓ Register-file** *(tối thiểu truy cập RAM!)*
- **Mẹo:** Đọc `x` **đúng 1 lần** vào thanh ghi `R1`, tính hết trong thanh ghi, rồi ghi `y` ra RAM **đúng 1 lần**! ⇒ Chỉ **`2` lần truy cập dữ liệu RAM** cho cả kiểu 2-addr và 3-addr!

### (b) **2-address** *(với `R1, R2`)*
```text
1. LOAD R1, x         ; đọc x (1 lần RAM)
2. MOV  R2, R1        ; R2 = x
3. MUL  R2, R1        ; R2 = x²
4. MUL  R1, 2         ; R1 = 2x
5. ADD  R2, R1        ; R2 = x² + 2x
6. ADD  R2, 3         ; R2 = x² + 2x + 3
7. STORE y, R2        ; ghi y (1 lần RAM)
```
→ **`7` lệnh**, chỉ **`2` lần truy cập dữ liệu RAM**!

### (c) **3-address** *(với `R1, R2, R3`)*
```text
1. LOAD R1, x         ; đọc x (1 lần RAM)
2. MUL  R2, R1, R1    ; R2 = x²
3. MUL  R3, R1, 2     ; R3 = 2x
4. ADD  R2, R2, R3    ; R2 = x² + 2x
5. ADD  R2, R2, 3     ; R2 = x² + 2x + 3
6. STORE y, R2        ; ghi y (1 lần RAM)
```
→ **`6` lệnh**, chỉ **`2` lần truy cập dữ liệu RAM** *(cân bằng tốt nhất!)*.

---

## Bài 9.3 — Thao tác `Stack` & `FIFO` bằng lệnh **3-address**
*(Ký hiệu `M[ptr]` là ô RAM tại địa chỉ con trỏ `ptr`.)*
- **(a) Push-down Stack** *(tương đương `(c)` LIFO — cùng 1 nguyên lý!)*:
  - **Push (`val`):** `MOV M[Top], val` → `ADD Top, Top, 1`
  - **Pop (`out`):** `SUB Top, Top, 1` → `MOV out, M[Top]`
- **(b) FIFO Queue:**
  - **Write (`val`):** `MOV M[Back], val` → `ADD Back, Back, 1`
  - **Read (`out`):** `MOV out, M[Front]` → `ADD Front, Front, 1`
- *(Kiểm tra nhanh: nếu mảng vòng cỡ `N` thì dùng phép `mod N` sau mỗi lần cộng/trừ!)*

---

## Bài 9.6 — Tính tích vô hướng `S = ∑(i=1..100) a[i] · x[i]` *(2-address)*
- **Ý tưởng:** Dùng vòng lặp `100` lần (`CNT = 100`, `SUM = 0`). Sự khác biệt nằm ở **cách trỏ tới phần tử mảng `a[i]` và `x[i]`**:
  - **(a) Direct:** địa chỉ ghi cứng trong lệnh nên **phải tự sửa địa chỉ lệnh** hoặc lặp 100 đoạn code riêng (rất dở, tốn mã lệnh!).
  - **(b) Relative:** dùng `Base + Offset` (phải tự giữ biến `offset` riêng rồi cộng tay `offset = offset + 1` mỗi vòng).
  - **(c) Indexed có tự tăng (`auto-increment`) *(tốt nhất!)*:**
    ```text
    MOV  SUM, #0
    MOV  R1, #BaseA     ; trỏ đầu mảng A
    MOV  R2, #BaseX     ; trỏ đầu mảng X
    MOV  CNT, #100
    LOOP:
      MOV  T, (R1)+     ; đọc A[i] rồi tự tăng R1!
      MUL  T, (R2)+     ; nhân X[i] rồi tự tăng R2!
      ADD  SUM, T       ; cộng dồn vào SUM
      SUB  CNT, #1
      BNZ  LOOP         ; lặp lại khi CNT ≠ 0
    ```
    → **Ngắn, sạch, không phải tự tính địa chỉ mỗi vòng!**

---

## Bài 9.13 — Mở rộng số thanh ghi trong Register-file
- **Đề bài:** Muốn hỗ trợ Register-file có **(a) 16**, **(b) 32**, **(c) 64**, **(d) 256** thanh ghi thì **mỗi trường chọn thanh ghi** (`Src1`, `Src2`, `Dst`) cần bao nhiêu bit?
- **Công thức:** `số bit = log2(số thanh ghi)`:
  - **(a) `16` thanh ghi:** `log2(16) =` **`4` bit**/trường *(tăng `3×4 = 12` bit cho lệnh 3-address)*.
  - **(b) `32` thanh ghi:** `log2(32) =` **`5` bit**/trường *(tổng `15` bit)*.
  - **(c) `64` thanh ghi:** `log2(64) =` **`6` bit**/trường *(tổng `18` bit)*.
  - **(d) `256` thanh ghi:** `log2(256) =` **`8` bit**/trường *(tổng `24` bit)*.
- **Hệ quả thiết kế:** Nếu giữ nguyên độ dài lệnh `32-bit`, tăng số bit cho trường thanh ghi sẽ làm **giảm số bit còn lại cho `Opcode` hoặc `Immediate/Offset`**!

---

## Bài 9.18 — Tính `abs(x)` trên **RISC 4 tầng pipeline** *(có vs không Branch Prediction)*
- **Đề bài:** Viết chương trình tính `y = |x|` (`if x < 0 then y = -x else y = x`) trên RISC 4 tầng (`IF → ID → EX → WB`), so sánh số chu kỳ khi **(a) Không dự đoán nhánh** vs **(b) Có dự đoán nhánh (luôn đoán *NOT taken*)**.
- **Chương trình RISC mẫu:**
  ```text
  100: BGE  x, 0, +2      ; nếu x >= 0 nhảy tới 102 (lưu thẳng y = x)
  101: SUB  x, 0, x       ; nếu x < 0 thì đảo dấu: x = -x
  102: STORE y, x         ; lưu kết quả y
  ```
- **(a) KHÔNG dự đoán nhánh** *(phải chèn `3 No-op` chờ `BGE` biết kết quả nhảy hay không ở `EX`)*:
  - Dù `x ≥ 0` hay `x < 0`, lệnh `102` cũng hoàn tất rất chậm vì tốn **3 chu kỳ trống (`No-op`)** ngay sau lệnh `BGE` (`100`)!
  - Nhánh `x < 0` (*not taken*): `BGE` (`t0..t3`) → `3 NOP` (`t1..t3`) → `SUB` (`t4..t7`) → `STORE` (`t5..t8`) ⇒ **`9` chu kỳ**.
- **(b) CÓ dự đoán nhánh — luôn đoán *NOT taken*:**
  - Nạp thẳng `101: SUB` ở `t1`, `102: STORE` ở `t2` mà **không chèn `NOP`!**
  - **Nếu đoán ĐÚNG (`x < 0` — NOT taken):** `BGE` (`t0..t3`), `SUB` (`t1..t4`), `STORE` (`t2..t5`) ⇒ chỉ **`6` chu kỳ** *(nhanh hơn `3` chu kỳ — **giảm 33%**!)*
  - **Nếu đoán SAI (`x ≥ 0` — TAKEN):** đến cuối **`t2`** (`EX` của `BGE`) mới phát hiện cần nhảy tới `102` → **`flush` (hủy bỏ)** lệnh `SUB` đang chạy sai → nạp lại `102: STORE` ở `t3` (`t3..t6`) ⇒ **`7` chu kỳ** *(vẫn nhanh hơn **2 chu kỳ** so với chèn `3 No-op`!)*.
- **Kết luận:** Trong ví dụ `abs(x)`, **có dự đoán nhánh LUÔN thắng ở cả 2 trường hợp** (`6` hoặc `7` chu kỳ so với `9` chu kỳ)!

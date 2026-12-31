# Bài tập sách Gajski — Chương 3 CE118 *(Ch. 8: Register-Transfer Design)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 8.16 Problems (tr. 385–386)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **★ Danh sách CÔ GIAO ôn tập (Chương 8):** **`8.5, 8.8, 8.9, 8.10`** *(đã giải đầy đủ từng bước theo phương pháp tổng quát bên dưới!)*.

> **Quy trình tổng quát (áp dụng cho mọi bài Chương 3):**
> 1. **Biểu đồ ASM (2 quy tắc bắt buộc):** *(1)* Tại mỗi trạng thái, các nhánh điều kiện phải **loại trừ nhau và phủ đủ mọi trường hợp** (không mập mờ); *(2)* Mọi nhánh phải đi tới **đúng 1 trạng thái kế tiếp hợp lệ** (không có nhánh treo, không có vòng rẽ nhánh không quay qua State Box).
> 2. **Khoảng sống (Lifetime) của biến:** Nếu đề cho đoạn code/lịch phép toán thì biến sống từ **`chu kỳ ghi + 1`** đến **`chu kỳ đọc cuối cùng`**. Nếu đề đã cho sẵn bảng `×` (như Hình P8.10) thì đọc trực tiếp các ô `×`.
> 3. **Left-Edge Algorithm (gán thanh ghi tối thiểu):** Sắp xếp biến tăng dần theo **`cạnh trái`** *(trùng cạnh trái thì biến **dài hơn** đứng trước)*. Với từng thanh ghi `R1, R2, ...`, duyệt từ đầu danh sách và nhét mọi biến có `start > end_trước` vào cùng thanh ghi cho tới hết.
> 4. **Compatibility Graph Partitioning:** *(1)* Chọn cạnh **nét liền** có trọng số **`s/d` lớn nhất**; *(2)* Gộp 2 đầu `{u, v}` thành siêu đỉnh (**nét đứt thắng nét liền**; 2 nét liền nối cùng đỉnh `w` thì **cộng dồn `(s1+s2)/(d1+d2)`**); *(3)* Lặp lại tới khi không còn cạnh nét liền (chỉ còn nét đứt hoặc rời nhau).
> 5. **List Scheduling (RC — giới hạn tài nguyên):** Ở mỗi chu kỳ `s_k`, liệt kê tập **`Ready`** (mọi phép toán đã có đủ dữ liệu đầu vào), phân theo loại khối (`M`, `A`), sắp xếp tăng dần theo **`mobility = ALAP - ASAP`** (nhỏ nhất ưu tiên trước), rồi chọn tối đa đúng số khối tài nguyên cho phép.

---

## Bài 8.4 — Biểu đồ ASM cho bộ đếm thập phân (`0..9`) có 3 ngõ ra `L5, E5, G5`
- **Đề bài:** Vẽ mô tả ASM cho bộ đếm `0 → 1 → ... → 9 → 0` có 3 ngõ ra: **`L5`** (`Count < 5`), **`E5`** (`Count = 5`), **`G5`** (`Count > 5`).
- **Dạng 1 — Cấu trúc lưu đồ ASM:**
  - **State `S0` (State Box — Khởi tạo):** `Count = 0` (`L5 = 0, E5 = 0, G5 = 0`) → chuyển sang **`S1`**.
  - **State `S1` (State Box — Đếm lặp mỗi nhịp):**
    - Decision Box **`Count < 5 ?`**:
      - *Nhánh `1` (Đúng, `Count ∈ {0..4}`):* Conditional Output Box **`L5 = 1, E5 = 0, G5 = 0`**, `Count = Count + 1` → quay lại **`S1`**.
      - *Nhánh `0` (Sai, `Count ≥ 5`):* Decision Box **`Count = 5 ?`**:
        - *Nhánh `1` (Đúng, `Count = 5`):* Conditional Output Box **`E5 = 1, L5 = 0, G5 = 0`**, `Count = Count + 1` → quay lại **`S1`**.
        - *Nhánh `0` (Sai, `Count ∈ {6..9}`):* Conditional Output Box **`G5 = 1, L5 = 0, E5 = 0`**, rồi Decision Box **`Count = 9 ?`**:
          - *Nhánh `1` (`Count = 9`):* `Count = 0` → quay lại **`S1`**.
          - *Nhánh `0` (`Count ∈ {6..8}`):* `Count = Count + 1` → quay lại **`S1`**.
- **Dạng 2 — Bảng State–Action (trình bày song song khi đi thi):**

| State | Condition | Output `(L5, E5, G5)` | Next Action | Next State |
| :---: | :--- | :---: | :--- | :---: |
| **`S0`** | *(luôn luôn)* | `(0, 0, 0)` | `Count = 0` | `S1` |
| **`S1`** | `Count < 5` | `(1, 0, 0)` | `Count = Count + 1` | `S1` |
| **`S1`** | `Count = 5` | `(0, 1, 0)` | `Count = Count + 1` | `S1` |
| **`S1`** | `Count > 5` và `Count ≠ 9` | `(0, 0, 1)` | `Count = Count + 1` | `S1` |
| **`S1`** | `Count = 9` | `(0, 0, 1)` | `Count = 0` | `S1` |

- *(Kiểm tra 2 quy tắc ASM: 4 điều kiện ở `S1` chia `0..9` thành `{0..4}`, `{5}`, `{6..8}`, `{9}` hoàn toàn rời nhau và phủ đủ; mọi dòng đều chuyển về `S1` hợp lệ.)*

---

## Bài 8.5 ★ `[ĐỀ CÔ GIAO]` — Bộ đếm đổi modulo theo tín hiệu `range`
- **Đề bài:** Thiết kế ASM cho bộ đếm đếm **`mod 4`** (`0..3`) khi **`range = 0`**, và **`mod 7`** (`0..6`) khi **`range = 1`**.
- **Dạng 1 — Cấu trúc lưu đồ ASM:**
  - **State `S0` (Khởi tạo):** `Count = 0` → sang **`S_count`**.
  - **State `S_count` (Đếm mỗi nhịp):**
    - Decision Box **`range = 0 ?`**:
      - *Nhánh `1` (chế độ `mod 4`):* Decision Box **`Count ≥ 3 ?`**:
        - *Nhánh `1`:* `Count = 0` → quay lại **`S_count`**.
        - *Nhánh `0`:* `Count = Count + 1` → quay lại **`S_count`**.
      - *Nhánh `0` (chế độ `mod 7`):* Decision Box **`Count ≥ 6 ?`**:
        - *Nhánh `1`:* `Count = 0` → quay lại **`S_count`**.
        - *Nhánh `0`:* `Count = Count + 1` → quay lại **`S_count`**.
- **Dạng 2 — Bảng State–Action:**

| State | Condition | Output | Next Action | Next State |
| :---: | :--- | :---: | :--- | :---: |
| **`S0`** | *(luôn luôn)* | — | `Count = 0` | `S_count` |
| **`S_count`** | `range = 0` và `Count ≥ 3` | — *(ngõ ra là `Count`)* | `Count = 0` | `S_count` |
| **`S_count`** | `range = 0` và `Count < 3` | — *(ngõ ra là `Count`)* | `Count = Count + 1` | `S_count` |
| **`S_count`** | `range = 1` và `Count ≥ 6` | — *(ngõ ra là `Count`)* | `Count = 0` | `S_count` |
| **`S_count`** | `range = 1` và `Count < 6` | — *(ngõ ra là `Count`)* | `Count = Count + 1` | `S_count` |

- *(Lưu ý an toàn: dùng `Count ≥ 3` thay vì `Count = 3` để nếu `range` đổi từ `1` sang `0` đúng lúc `Count = 4, 5, 6` thì bộ đếm lập tức quay về `0`, không bị kẹt đếm tràn!)*

---

## Bài 8.7 — Biểu đồ ASM cho vòng lặp `while x < a` *(nền cho Bài 8.20 & 8.22)*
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
- **Bước 1 — Tách biểu thức thành các phép toán cơ bản & kiểm tra phụ thuộc:**

| Biến / phép toán | Biểu thức | Chờ các biến đã có trước | Có thể tính sớm nhất ở |
| :---: | :--- | :--- | :---: |
| **`t1`** | `3 * x` | `x` (đầu vào) | **`S1`** |
| **`t2`** | `u * dx` | `u, dx` (đầu vào) | **`S1`** |
| **`t3`** | `3 * y` | `y` (đầu vào) | **`S1`** |
| **`x1`** | `x + dx` | `x, dx` (đầu vào) | **`S1`** |
| **`t4`** | `t1 * t2` *(`= 3*x*u*dx`)* | **`t1, t2`** (xong ở `S1`) | **`S2`** |
| **`t5`** | `t3 * dx` *(`= 3*y*dx`)* | **`t3`** (xong ở `S1`), `dx` | **`S2`** |
| **`y1`** | `y + t2` | **`t2`** (xong ở `S1`), `y` | **`S2`** |
| **`t6`** | `u - t4` | **`t4`** (xong ở `S2`), `u` | **`S3`** |
| **`u1`** | `t6 - t5` | **`t6`** (xong ở `S3`), **`t5`** (xong ở `S2`) | **`S4`** |
| **Gán cuối** | `x = x1; u = u1; y = y1` | `x1, y1, u1` | Cuối **`S4`** |

- **Bước 2 — Ghép thành các trạng thái ASM (`S_cond, S1..S4`):**
  - **`S_cond`:** Decision Box **`x < a ?`** → nếu `0` thì thoát sang **`S_done`** *(vòng lặp dừng khi `x ≥ a`, với `dx > 0`)*; nếu `1` thì sang **`S1`**.
  - **`S1`:** `t1 = 3*x`; `t2 = u*dx`; `t3 = 3*y`; `x1 = x + dx` → sang **`S2`**.
  - **`S2`:** `t4 = t1*t2`; `t5 = t3*dx`; `y1 = y + t2` → sang **`S3`**.
  - **`S3`:** `t6 = u - t4` → sang **`S4`**.
  - **`S4`:** `u1 = t6 - t5`; `x = x1; u = u1; y = y1` → quay lại **`S_cond`**.
  - *(Ghi nhớ: không ghi đè trực tiếp lên `x, u, y` trước `S4` vì `S2` vẫn đọc `y` và `S3` vẫn đọc `u`!)*

---

## Bài 8.8 ★ `[ĐỀ CÔ GIAO]` — Biểu đồ ASM cho **bộ nhân Shift-and-Add** *(rất sát đề tự luận!)*
- **Đề bài:** Vẽ biểu đồ ASM mô tả bộ nhân **dịch và cộng (shift-and-add)** `n`-bit: kiểm tra bit thấp nhất (`LSB`) của số nhân **`MR`**; nếu bằng **`1`** thì cộng số bị nhân **`MD`** vào tích riêng **`PP`**; sau đó dịch phải ghép cặp **`(C, PP, MR)`** đi `1` bit.
- **Cấu trúc ASM (3 trạng thái chuẩn):**
  - **`S0` (State Box — Chờ & Khởi tạo):** Khi `Start = 0` giữ nguyên ở `S0`. Khi `Start = 1`: `C = 0`, `PP = 0`, `Count = n`, nạp `MD` và `MR`, `Done = 0` → sang **`S1`**.
  - **`S1` (State Box — Cộng có điều kiện):**
    - Decision Box **`MR[0] = 1 ?`**:
      - *Nhánh `1` (Đúng):* `(C, PP) = PP + MD` *(lưu carry tràn vào flip-flop `C`)*.
      - *Nhánh `0` (Sai):* giữ nguyên `PP`, đặt `C = 0`.
    - Sang **`S2`**.
  - **`S2` (State Box — Dịch phải & Kiểm tra kết thúc):**
    - Dịch phải đồng thời 1 bit: `(C, PP, MR) ← (0, C, PP, MR[n-1..1])` *(cụ thể: `PP[0]` rơi sang `MR[n-1]`, `C` rơi vào `PP[n-1]`, xóa `C = 0`)*.
    - `Count = Count - 1`.
    - Decision Box **`Count = 0 ?`**:
      - *Nhánh `0` (chưa đủ `n` vòng):* quay lại **`S1`**.
      - *Nhánh `1` (đủ `n` vòng):* bật **`Done = 1`** → quay về **`S0`** *(kết quả `2n`-bit nằm ở cặp `(PP, MR)`)*.

- **Bảng trace từng bit kiểm chứng cho `MD = 5 (0101)`, `MR = 3 (0011)`, `n = 4`:**

| Bước | `MR[0]` | Thao tác | `C` | `PP` | `MR` | `Count` | `Done` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **Khởi tạo (`S0`)** | — | Nạp `PP=0, MD=0101, MR=0011, Count=4` | `0` | `0000` | `0011` | `4` | `0` |
| **Vòng 1 (`S1`)** | **`1`** | Cộng: `0000 + 0101 = 0 0101` | `0` | `0101` | `0011` | `4` | `0` |
| **Vòng 1 (`S2`)** | — | Dịch phải `(0, 0101, 0011) >> 1`; `Count-1` | `0` | `0010` | `1001` | `3` | `0` |
| **Vòng 2 (`S1`)** | **`1`** | Cộng: `0010 + 0101 = 0 0111` | `0` | `0111` | `1001` | `3` | `0` |
| **Vòng 2 (`S2`)** | — | Dịch phải `(0, 0111, 1001) >> 1`; `Count-1` | `0` | `0011` | `1100` | `2` | `0` |
| **Vòng 3 (`S1`)** | **`0`** | Không cộng (`C = 0`, giữ `PP`) | `0` | `0011` | `1100` | `2` | `0` |
| **Vòng 3 (`S2`)** | — | Dịch phải `(0, 0011, 1100) >> 1`; `Count-1` | `0` | `0001` | `1110` | `1` | `0` |
| **Vòng 4 (`S1`)** | **`0`** | Không cộng (`C = 0`, giữ `PP`) | `0` | `0001` | `1110` | `1` | `0` |
| **Vòng 4 (`S2`)** | — | Dịch phải `(0, 0001, 1110) >> 1`; `Count-1` | `0` | **`0000`** | **`1111`** | **`0`** | **`1`** |

- **Kết quả cuối:** `(PP, MR) = 0000 1111` (nhị phân) = **`15`** = `5 × 3` *(đúng tuyệt đối!)*.

---

## Bài 8.9 ★ `[ĐỀ CÔ GIAO]` — Thiết kế các khối thư viện chuyên biệt *(Library components)*
- **Đề bài:** Thiết kế các khối thực hiện đúng 4 chức năng sau:
  - **(a)** Trị tuyệt đối + dịch phải `3` bit (`|x| >> 3`)
  - **(b)** Trị tuyệt đối + dịch phải `1` hoặc `3` bit (`|x| >> 1` hoặc `|x| >> 3`)
  - **(c)** Cộng + dịch phải `3` bit (`(a + b) >> 3`)
  - **(d)** Cộng + dịch phải `1` hoặc `3` bit (`(a + b) >> 1` hoặc `(a + b) >> 3`)
- **Nguyên tắc phần cứng:** Dịch phải **cố định** `k` bit **KHÔNG cần thanh ghi dịch** (tốn **`0` cổng logic**) — chỉ cần **nối chéo dây** lùi `k` vị trí!
- **Bảng nối dây chính xác từng bit trên ví dụ `8`-bit** (đầu vào `B = b7 b6 b5 b4 b3 b2 b1 b0`, đầu ra `Y = y7 y6 y5 y4 y3 y2 y1 y0`):

| Phép dịch | Kiểu số | `y7` | `y6` | `y5` | `y4` | `y3` | `y2` | `y1` | `y0` | Bit bị bỏ |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`>> 1`** | **Không dấu** (logic) | **`0`** | `b7` | `b6` | `b5` | `b4` | `b3` | `b2` | `b1` | `b0` |
| **`>> 1`** | **Có dấu** (số học) | **`b7`** | `b7` | `b6` | `b5` | `b4` | `b3` | `b2` | `b1` | `b0` |
| **`>> 3`** | **Không dấu** (logic) | **`0`** | **`0`** | **`0`** | `b7` | `b6` | `b5` | `b4` | `b3` | `b2, b1, b0` |
| **`>> 3`** | **Có dấu** (số học) | **`b7`** | **`b7`** | **`b7`** | `b7` | `b6` | `b5` | `b4` | `b3` | `b2, b1, b0` |

- *(Lưu ý kiểu số: sau khối **`ABS(x)`**, kết quả `|x|` luôn là số **không âm** nên dùng hàng **Không dấu** — chèn `0` vào các bit trái, kể cả biên bù 2 `|-128| = 1000_0000` dịch logic vẫn ra `64` và `16`. Sau khối **`Adder (a + b)`**, nếu cộng không dấu thì chèn `0` (nếu có giữ `Cout` thì nối `Cout` vào vị trí bit `0` trái nhất để không mất tràn); nếu cộng có dấu bù 2 thì nhân bản bit dấu `b7` vào các bit trái!)*
- **Sơ đồ chuỗi khối cho 4 câu:**
  - **Khối con `ABS(x)`:** kiểm tra bit dấu `x[n-1]`; dùng `1` bộ bù 2 (`~x + 1`) + `1` bộ **`MUX 2-to-1`** (chọn `x` khi `x[n-1] = 0`, chọn `~x + 1` khi `x[n-1] = 1`).
  - **(a) `|x| >> 3`:** `x` → **`ABS`** → nối dây cố định **`>> 3`** (chèn `0` trái) → `Y`.
  - **(b) `|x| >> 1` hoặc `>> 3`:** `x` → **`ABS`** → rẽ nhánh thành 2 bó dây (`>> 1` và `>> 3`) → **`MUX 2-to-1`** (`Sel = 0` chọn `>> 1`, `Sel = 1` chọn `>> 3`) → `Y`.
  - **(c) `(a + b) >> 3`:** `a, b` → **`Adder (a + b)`** → nối dây cố định **`>> 3`** → `Y`.
  - **(d) `(a + b) >> 1` hoặc `>> 3`:** `a, b` → **`Adder (a + b)`** → rẽ nhánh thành 2 bó dây (`>> 1` và `>> 3`) → **`MUX 2-to-1`** (`Sel = 0` chọn `>> 1`, `Sel = 1` chọn `>> 3`) → `Y`.

---

## Bài 8.10 ★ `[ĐỀ CÔ GIAO]` — Thuật toán **Left-Edge** gán `t1..t8` *(Figure P8.10 — rất hay thi!)*
- **Đề bài:** Dùng **Left-Edge algorithm** để gán 8 biến `t1..t8` vào số thanh ghi ít nhất dựa trên bảng lifetime ở **Hình P8.10**.

![Hình P8.10 từ sách Gajski](../hinh/gajski_p8_10.png)

- **Bước 1 — Đọc lifetime trực tiếp từ dấu `×` trong bảng:** *(đề đã vẽ sẵn khoảng sống nên không cộng `+1` nữa!)*
  `t1: s0–s3 (dài 4)` | `t2: s0–s2 (dài 3)` | `t3: s1–s4 (dài 4)` | `t4: s3–s4 (dài 2)` | `t5: s4–s6 (dài 3)` | `t6: s4–s5 (dài 2)` | `t7: s5–s6 (dài 2)` | `t8: s6–s7 (dài 2)`.
- **Kiểm tra số biến sống đồng thời (cận dưới số thanh ghi):**
  - `s0: 2 (t1,t2)` | `s1: 3 (t1,t2,t3)` | `s2: 3 (t1,t2,t3)` | `s3: 3 (t1,t3,t4)` | **`s4: 4 (t3,t4,t5,t6)`** | `s5: 3 (t5,t6,t7)` | `s6: 3 (t5,t7,t8)` | `s7: 1 (t8)`.
  - ⇒ Cận dưới chắc chắn là **`≥ 4` thanh ghi**.
- **Bước 2 — Sắp xếp tăng dần theo `cạnh trái` *(trùng cạnh trái thì biến DÀI hơn đứng trước)*:**
  `t1 (s0–s3)`, `t2 (s0–s2)`, `t3 (s1–s4)`, `t4 (s3–s4)`, `t5 (s4–s6)`, `t6 (s4–s5)`, `t7 (s5–s6)`, `t8 (s6–s7)`.
- **Bước 3 — Nhật ký xếp biến từng bước (kiểm tra `start > end_trước`):**

| Thanh ghi | Biến được xét | Khoảng sống | `end_trước` | So sánh `start > end_trước` | Kết luận |
| :---: | :---: | :---: | :---: | :--- | :--- |
| **`R1`** | `t1` | `s0–s3` | `-1` *(trống)* | `0 > -1` (Đúng) | **NHẬN `t1`** → `end = 3` |
| **`R1`** | `t2` | `s0–s2` | `3` | `0 > 3` (Sai) | Đụng `t1` → để lại |
| **`R1`** | `t3` | `s1–s4` | `3` | `1 > 3` (Sai) | Đụng `t1` → để lại |
| **`R1`** | `t4` | `s3–s4` | `3` | `3 > 3` (Sai) | Đụng `t1` tại `s3` → để lại |
| **`R1`** | `t5` | `s4–s6` | `3` | `4 > 3` (Đúng) | **NHẬN `t5`** → `end = 6` |
| **`R1`** | `t6` | `s4–s5` | `6` | `4 > 6` (Sai) | Đụng `t5` → để lại |
| **`R1`** | `t7` | `s5–s6` | `6` | `5 > 6` (Sai) | Đụng `t5` → để lại |
| **`R1`** | `t8` | `s6–s7` | `6` | `6 > 6` (Sai) | Đụng `t5` tại `s6` → để lại |
| **`R2`** | `t2` | `s0–s2` | `-1` *(trống)* | `0 > -1` (Đúng) | **NHẬN `t2`** → `end = 2` |
| **`R2`** | `t3` | `s1–s4` | `2` | `1 > 2` (Sai) | Đụng `t2` → để lại |
| **`R2`** | `t4` | `s3–s4` | `2` | `3 > 2` (Đúng) | **NHẬN `t4`** → `end = 4` |
| **`R2`** | `t6` | `s4–s5` | `4` | `4 > 4` (Sai) | Đụng `t4` tại `s4` → để lại |
| **`R2`** | `t7` | `s5–s6` | `4` | `5 > 4` (Đúng) | **NHẬN `t7`** → `end = 6` |
| **`R2`** | `t8` | `s6–s7` | `6` | `6 > 6` (Sai) | Đụng `t7` tại `s6` → để lại |
| **`R3`** | `t3` | `s1–s4` | `-1` *(trống)* | `1 > -1` (Đúng) | **NHẬN `t3`** → `end = 4` |
| **`R3`** | `t6` | `s4–s5` | `4` | `4 > 4` (Sai) | Đụng `t3` tại `s4` → để lại |
| **`R3`** | `t8` | `s6–s7` | `4` | `6 > 4` (Đúng) | **NHẬN `t8`** → `end = 7` |
| **`R4`** | `t6` | `s4–s5` | `-1` *(trống)* | `4 > -1` (Đúng) | **NHẬN `t6`** → `end = 5` |

- **Kết luận cuối:** **`R1 = {t1, t5}`**, **`R2 = {t2, t4, t7}`**, **`R3 = {t3, t8}`**, **`R4 = {t6}`** → tối thiểu **`4` thanh ghi** *(đúng bằng cận dưới tại `s4`!)*.

---

## Bài 8.11 — **Graph Partitioning** trên Compatibility Graph *(Figure P8.11)*
- **Đề bài:** Gom nhóm các đỉnh trong **Hình P8.11 (a), (b), (c)** sao cho **không gom 2 đỉnh nối nét đứt** (xung đột).

![Hình P8.11 từ sách Gajski](../hinh/gajski_p8_11.png)

- **Ký hiệu tọa độ 8 đỉnh (lưới `3×3` bỏ ô giữa):**  
  Hàng trên: **`TL`** (trên-trái), **`TM`** (trên-giữa), **`TR`** (trên-phải) | Hàng giữa: **`ML`** (giữa-trái), **`MR`** (giữa-phải) | Hàng dưới: **`BL`** (dưới-trái), **`BM`** (dưới-giữa), **`BR`** (dưới-phải).
- **Thuật toán tổng quát (3 bước lặp):**
  1. Trong các cạnh **nét liền** còn lại, chọn cạnh có trọng số **`s/d` lớn nhất** *(ưu tiên **`s`** lớn trước; bằng nhau thì ưu tiên **`d`** lớn trước)*.
  2. Gộp 2 đầu `{u, v}` thành 1 siêu đỉnh mới; với mọi đỉnh/siêu đỉnh `w` khác:
     - Nếu `w` có ít nhất **1 cạnh nét đứt** tới `u` hoặc `v` ⇒ cạnh `{u, v}–w` thành **nét đứt** (**nét đứt thắng nét liền**).
     - Nếu `w` có **2 cạnh nét liền** (`s1/d1` và `s2/d2`) tới `u` và `v` ⇒ cộng dồn thành **`(s1+s2)/(d1+d2)`**.
     - Nếu `w` chỉ có 1 cạnh nét liền tới `u` (hoặc `v`) ⇒ giữ nguyên trọng số cạnh đó.
  3. Lặp lại cho tới khi **không còn cạnh nét liền nào** (giữa các siêu đỉnh chỉ còn nét đứt hoặc không có cạnh).

### Trace chi tiết từng bước câu **(a)**
- **Liệt kê đầy đủ cạnh của Hình (a):**
  - *4 cạnh nét đứt (CẤM gộp):* `TL--TM`, `TR--MR`, `BR--BM`, `BL--ML`.
  - *8 cạnh nét liền:* `BM–MR (2/2)`, `TL–BR (2/1)`, `TM–BM (2/1)`, `ML–TR (1/2)`, `TM–TR (1/1)`, `MR–BR (1/1)`, `BM–BL (1/1)`, `ML–TL (1/1)`.

| Bước | Cạnh nét liền lớn nhất | Siêu đỉnh sau gộp | Cập nhật cạnh nối tới siêu đỉnh mới |
| :---: | :--- | :--- | :--- |
| **1** | **`MR–BM (2/2)`** | **`{BM, MR}`** | Nét đứt: `TR` *(từ MR)*, `BR` *(từ BM)*. Nét liền: `TM (2/1)`, `BL (1/1)`. |
| **2** | **`TL–BR (2/1)`** *(đồng hạng `TM–{BM,MR}`)* | **`{BR, TL}`** | Nét đứt: `TM` *(từ TL)*, `{BM,MR}` *(từ BR)*. Nét liền: `ML (1/1)`. |
| **3** | **`TM–{BM, MR} (2/1)`** | **`{BM, MR, TM}`** | Nét đứt: `{BR,TL}` *(từ TL--TM & BR--BM)*, **`TR`** *(nét đứt `TR--MR` thắng nét liền `TM–TR: 1/1`!)*. Nét liền: `BL (1/1)`. |
| **4** | **`TR–ML (1/2)`** | **`{ML, TR}`** | Nét đứt: `{BM,MR,TM}` *(từ TR)*, `BL` *(từ ML)*. Nét liền: `{BR,TL} (1/1)` *(từ TL–ML)*. |
| **5** | **`{BR, TL}–{ML, TR} (1/1)`** *(đồng hạng `{BM,MR,TM}–BL`)* | **`{BR, ML, TL, TR}`** | Nét đứt: `{BM,MR,TM}`, `BL`. Nét liền: không còn tới nhóm này. |
| **6** | **`{BM, MR, TM}–BL (1/1)`** | **`{BL, BM, MR, TM}`** | Giữa 2 siêu đỉnh còn lại chỉ còn **nét đứt** → **DỪNG!** |

- **Kết quả (a): `2` nhóm tối ưu** (0 xung đột): **`{TL, ML, TR, BR}`** và **`{TM, BM, MR, BL}`**.

### Trace ngắn gọn câu **(b)**
- *Nét đứt:* `TL--TM`, `TR--MR`, `BR--BM`, `BL--ML`.  
- *Nét liền:* `MR–BR (3/2)`, `TL–ML (3/1)`, `TM–MR (3/1)`, `ML–TM (2/1)`, `BL–BM (2/1)`, `TM–TR (1/3)`, `MR–BM (1/2)`, `BM–ML (1/1)`.
- **Bước 1:** Gộp **`MR–BR (3/2)`** → `{BR, MR}` (nét liền còn `TM: 3/1`; nét đứt: `TR`, `BM`).
- **Bước 2:** Gộp **`TL–ML (3/1)`** → `{ML, TL}` (nét liền còn `BM: 1/1`; nét đứt: `TM`, `BL`).
- **Bước 3:** Gộp **`TM–{BR, MR} (3/1)`** → `{BR, MR, TM}` (nét đứt với `{ML,TL}`, `TR`, `BM`; hết nét liền).
- **Bước 4:** Gộp **`BL–BM (2/1)`** → `{BL, BM}` (nét đứt với `{ML,TL}` và `{BR,MR,TM}`; hết nét liền).
- **Kết quả (b):** **`4` nhóm:** **`{ML, TL}`**, **`{BR, MR, TM}`**, **`{BL, BM}`**, **`{TR}`** *(lưu ý thêm: `TR` không có cạnh nét đứt với `{ML, TL}` hay `{BL, BM}`, nên theo thuật toán chỉ gộp cạnh nét liền sẽ dừng ở `4` nhóm; nếu bài cho phép gom đỉnh cô lập không xung đột thì có thể gộp thêm `TR` vào `{ML, TL}` hoặc `{BL, BM}` thành `3` nhóm)*.

### Trace ngắn gọn câu **(c)**
- *Nét đứt (hình thoi giữa):* `TM--ML`, `TM--MR`, `BM--ML`, `BM--MR`.  
- *Nét liền:* `TL–BR (2/1)`, `TM–TR (2/1)`, `TR–MR (2/1)`, `BR–BM (2/0)`, `TL–TM (1/1)`, `BL–TR (1/1)`, `MR–BR (1/0)`, `BM–BL (1/0)`, `BL–ML (1/0)`, `ML–TL (0/1)`.
- **Bước 1:** Gộp **`TL–BR (2/1)`** → `{BR, TL}` (nét liền: `TM: 1/1`, `ML: 0/1`, `MR: 1/0`, `BM: 2/0`).
- **Bước 2:** Gộp **`TM–TR (2/1)`** → `{TM, TR}` (nét liền: `{BR,TL}: 1/1`, `BL: 1/1`; nét đứt: `ML`, `MR` vì `TM--ML`, `TM--MR` thắng `TR–MR: 2/1`!).
- **Bước 3:** Gộp **`{BR, TL}–BM (2/0)`** → `{BM, BR, TL}` (nét liền: `{TM,TR}: 1/1`, `BL: 1/0`; nét đứt: `ML`, `MR`).
- **Bước 4:** Gộp **`{BM, BR, TL}–{TM, TR} (1/1)`** → `{BM, BR, TL, TM, TR}` (nét liền tới `BL` được cộng dồn: `1/0 + 1/1 = 2/1`; nét đứt: `ML`, `MR`).
- **Bước 5:** Gộp **`{BM, BR, TL, TM, TR}–BL (2/1)`** → `{BL, BM, BR, TL, TM, TR}` (còn nét đứt tới `ML` và `MR` → **DỪNG**).
- **Kết quả (c):** **`3` nhóm:** **`{TL, TM, TR, BL, BM, BR}`**, **`{ML}`**, **`{MR}`** *(0 xung đột; lưu ý `ML` và `MR` không có nét đứt nối nhau nhưng cũng không có nét liền)*.

---

## Bài 8.20 & 8.22 — Lập lịch **ASAP, ALAP** và **RC (List Scheduling)** cho vòng lặp Bài `8.7`
*(Đổi tên 2 phép trừ thành `sub1, sub2` để không bị trùng tên với chu kỳ `s1..s4`! Tổng cộng **`5` phép nhân (`M`)** và **`4` phép cộng/trừ (`A`)**.)*

### Danh sách phụ thuộc (viết trước khi lập bảng ASAP / ALAP)

| Phép toán | Biểu thức | Tương ứng Bài 8.7 | Phụ thuộc vào (`depends on`) | Loại khối (`unit`) |
| :---: | :--- | :---: | :--- | :---: |
| **`m1`** | `3 * x` | `t1` | *(không)* | **`M`** |
| **`m2`** | `u * dx` | `t2` | *(không)* | **`M`** |
| **`m3`** | `3 * y` | `t3` | *(không)* | **`M`** |
| **`a1`** | `x + dx` | `x1` | *(không)* | **`A`** |
| **`m4`** | `m1 * m2` | `t4` | **`m1, m2`** | **`M`** |
| **`m5`** | `m3 * dx` | `t5` | **`m3`** | **`M`** |
| **`a2`** | `y + m2` | `y1` | **`m2`** | **`A`** |
| **`sub1`** | `u - m4` | `t6` | **`m4`** | **`A`** |
| **`sub2`** | `sub1 - m5` | `u1` | **`sub1, m5`** | **`A`** |

### Bài 8.20 — Lịch **ASAP**, **ALAP** *(hạn 4 chu kỳ)* và **Mobility**

| Chu kỳ | **ASAP** (làm sớm nhất) | **ALAP** (làm trễ nhất, hạn `s4`) |
| :---: | :--- | :--- |
| **`s1`** | `m1`, `m2`, `m3`, `a1` | `m1`, `m2` |
| **`s2`** | `m4`, `m5`, `a2` | `m4`, `m3` |
| **`s3`** | `sub1` | `sub1`, `m5` |
| **`s4`** | `sub2` | `sub2`, `a1`, `a2` |

- **Bảng độ linh động `mobility = ALAP - ASAP`:**
  - `m1`: `1 - 1 =` **`0`** | `m2`: `1 - 1 =` **`0`** | `m4`: `2 - 2 =` **`0`** | `sub1`: `3 - 3 =` **`0`** | `sub2`: `4 - 4 =` **`0`** *(đường tới hạn `m1/m2 → m4 → sub1 → sub2`)*
  - `m3`: `2 - 1 =` **`1`** | `m5`: `3 - 2 =` **`1`** | `a2`: `4 - 2 =` **`2`** | `a1`: `4 - 1 =` **`3`**.

### Bài 8.22 — Lịch **Resource-Constrained (RC)** theo từng chu kỳ *(ưu tiên `mobility` nhỏ trước!)*

**(a) Giới hạn: `3` bộ nhân (`3M`) và `2` bộ cộng/trừ (`2A`)**

| Chu kỳ | `Ready (M)` kèm `(mob)` | Chọn `M` *(≤ 3)* | `Ready (A)` kèm `(mob)` | Chọn `A` *(≤ 2)* | Kiểm tra tải |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **`s1`** | `m1(0), m2(0), m3(1)` | **`m1, m2, m3`** | `a1(3)` | **`a1`** | `3M, 1A` (OK) |
| **`s2`** | `m4(0), m5(1)` | **`m4, m5`** | `a2(2)` | **`a2`** | `2M, 1A` (OK) |
| **`s3`** | *(rỗng)* | — | `sub1(0)` | **`sub1`** | `0M, 1A` (OK) |
| **`s4`** | *(rỗng)* | — | `sub2(0)` | **`sub2`** | `0M, 1A` (OK) |

→ **Tổng: `4` chu kỳ** *(đạt bằng ASAP)*.

**(b) Giới hạn: `2` bộ nhân (`2M`) và `2` bộ cộng/trừ (`2A`)**

| Chu kỳ | `Ready (M)` kèm `(mob)` | Chọn `M` *(≤ 2)* | `Ready (A)` kèm `(mob)` | Chọn `A` *(≤ 2)* | Kiểm tra tải |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **`s1`** | `m1(0), m2(0), m3(1)` | **`m1, m2`** *(hoãn `m3`)* | `a1(3)` | **`a1`** | `2M, 1A` (OK) |
| **`s2`** | `m4(0), m3(1)` | **`m4, m3`** | `a2(2)` | **`a2`** | `2M, 1A` (OK) |
| **`s3`** | `m5(1)` | **`m5`** | `sub1(0)` | **`sub1`** | `1M, 1A` (OK) |
| **`s4`** | *(rỗng)* | — | `sub2(0)` | **`sub2`** | `0M, 1A` (OK) |

→ **Tổng: vẫn chỉ `4` chu kỳ** *(nhờ tận dụng `mobility(m3) = 1` và `mobility(m5) = 1`!)*.

**(c) Giới hạn: `2` bộ nhân (`2M`) và `1` bộ cộng/trừ (`1A`)**

| Chu kỳ | `Ready (M)` kèm `(mob)` | Chọn `M` *(≤ 2)* | `Ready (A)` kèm `(mob)` | Chọn `A` *(≤ 1)* | Kiểm tra tải |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **`s1`** | `m1(0), m2(0), m3(1)` | **`m1, m2`** *(hoãn `m3`)* | `a1(3)` | **`a1`** | `2M, 1A` (OK) |
| **`s2`** | `m4(0), m3(1)` | **`m4, m3`** | `a2(2)` | **`a2`** | `2M, 1A` (OK) |
| **`s3`** | `m5(1)` | **`m5`** | `sub1(0)` | **`sub1`** | `1M, 1A` (OK) |
| **`s4`** | *(rỗng)* | — | `sub2(0)` | **`sub2`** | `0M, 1A` (OK) |

→ **Tổng: vẫn đúng `4` chu kỳ!** *(Vì 4 phép cộng/trừ `a1, a2, sub1, sub2` đã tự rơi vào 4 chu kỳ tách biệt nhau nên **giảm từ `2 ALU` xuống `1 ALU` mà không tăng thêm nhịp nào!**)*

# Bài tập tổng hợp CE118 từ A → Z *(Giải chi tiết từng dòng cho người mới)*

> **Cách dùng trang này:** Mỗi chương có **đúng 1 bài tập bao quát toàn bộ kiến thức cốt lõi**, giải chậm từng dòng như đang ngồi kèm trực tiếp — không nhảy bước, không bỏ qua phép biến đổi, kèm **hình vẽ riêng cho đúng số liệu của bài**! Đọc xong 4 bài này là bạn tự làm lại được gần hết dạng bài thi CE118.

---

## Bài 1 *(Chương 1)* — Tự thiết kế bộ đếm vòng `0 → 1 → 2 → 0` từ A → Z

### Đề bài
Một nhóm thiết kế vẽ nháp **bộ đếm vòng 3 nấc** *(đếm `0 → 1 → 2 → 0`)* có tín hiệu cho phép **`En`**:
- Khi **`En = 0`**: đứng yên tại chỗ và xuất **`Y = 0`**.
- Khi **`En = 1`**: tiến lên 1 nấc (`S0 → S1 → S2 → S0`), riêng lúc **tràn từ `S2` về `S0`** thì phát xung báo **`Y = 1`** *(kiểu **Mealy** — ngõ ra nằm trên mũi tên)*.
- Trong bản nháp ban đầu, nhóm vẽ lỡ thành **4 trạng thái** `S0, S1, S2, S3` như bảng dưới:

| Hiện tại | Khi `En = 0` *(kế tiếp / `Y`)* | Khi `En = 1` *(kế tiếp / `Y`)* |
| :---: | :---: | :---: |
| `S0` | `S0 / 0` | `S1 / 0` |
| `S1` | `S1 / 0` | `S2 / 0` |
| `S2` | `S2 / 0` | `S0 / 1` |
| `S3` | `S3 / 0` | `S1 / 0` |

**Yêu cầu:**
1. Dùng **Implication Table** kiểm tra và gộp trạng thái thừa *(giảm từ 4 xuống còn ít nhất mấy trạng thái?)*.
2. Cần tối thiểu **mấy Flip-Flop** để nhớ? Mã hóa nhị phân cho các trạng thái.
3. Lập đầy đủ **bảng chuyển trạng thái & bảng kích thích** cho cả **`D-FF`** lẫn **`JK-FF`**.
4. Điền **bìa Karnaugh (K-map)** để rút ra phương trình `D1, D0, J1, K1, J0, K0` và ngõ ra `Y`.
5. So sánh nhanh chọn **`D-FF` hay `JK-FF`** gọn hơn, và viết điều kiện **chu kỳ xung nhịp `T_clk`**.

### Hiểu yêu cầu đề *(bằng lời đời thường)*
- **Implication Table:** là cái bảng tam giác để **"bắt cặp tìm anh em sinh đôi"** — hai trạng thái nào cho ra cùng kết quả `Y` và nhảy đi giống hệt nhau thì gộp làm 1 cho đỡ tốn mạch!
- **Cần mấy Flip-Flop (`m`):** `1` FF chỉ nhớ được `2` trạng thái (`0` hoặc `1`), `2` FF nhớ được `2² = 4` trạng thái (`00, 01, 10, 11`).
- **Bảng kích thích:** biết trạng thái **đang đứng (`Q`)** và trạng thái **muốn nhảy tới (`Q+`)** → hỏi phải cấp vào chân `D` hoặc `J, K` số mấy (`0`, `1` hay `X` = tùy ý)?
- **Bìa K-map:** xếp các số `0, 1, X` vào ô theo **mã Gray** (`00, 01, 11, 10`) để rút gọn biểu thức logic ngắn nhất.

![Hình minh họa giải bài tổng hợp Chương 1: FSM 4 về 3, Implication Table, K-map và D/JK](../hinh/capstone_c01_fsm_full_flow.png)

### Giải chi tiết từng bước

#### Bước 1 — Rút gọn trạng thái bằng Implication Table
Ta kẻ bảng tam giác dưới với **hàng `S1, S2, S3`** và **cột `S0, S1, S2`** (có tổng cộng 6 cặp cần xét):
- **Vòng 1 — Kiểm tra ngõ ra `Y` ở cặp `(En=0, En=1)`:**
  - `S0` cho `(0, 0)`
  - `S1` cho `(0, 0)`
  - `S2` cho `(0, 1)` *(khác hẳn 3 trạng thái kia!)*
  - `S3` cho `(0, 0)`
  - ⇒ Gạch **`X`** ngay mọi cặp dính tới **`S2`**: `(S2, S0)`, `(S2, S1)`, `(S3, S2)`.
- **Vòng 2 — Với 3 cặp còn lại, nhìn cột "trạng thái kế tiếp":**
  - Cặp **`(S1, S0)`**: khi `En = 1`, `S1` nhảy sang `S2`, còn `S0` nhảy sang `S1`. Ta kiểm tra ô **`(S2, S1)`** → ô này **đã bị gạch `X` ở vòng 1!** ⇒ Gạch **`X`** luôn ô **`(S1, S0)`**.
  - Cặp **`(S3, S1)`**: khi `En = 1`, `S3` nhảy sang `S1`, còn `S1` nhảy sang `S2` → kéo theo cặp **`(S2, S1)`** (đã bị `X`!) ⇒ Gạch **`X`** luôn ô **`(S3, S1)`**.
  - Cặp **`(S3, S0)`**:
    - Khi `En = 0`: `S3 → S3`, `S0 → S0` *(chính là cặp `(S3, S0)` đang xét — hợp lệ!)*.
    - Khi `En = 1`: `S3 → S1`, `S0 → S1` *(cùng 1 trạng thái `S1` — khớp 100%!)*.
    - ⇒ **GIỮ `(S3, S0)` — hai trạng thái này y hệt nhau!**
- **Kết luận Bước 1:** Gộp `{S0, S3}` thành `S0` → chỉ còn **`3` trạng thái**: **`{S0, S1, S2}`**.

#### Bước 2 — Chọn số Flip-Flop & mã hóa nhị phân
- Vì có `3` trạng thái: `2¹ = 2 < 3 ≤ 4 = 2²` → cần tối thiểu **`2` Flip-Flop** (đặt tên **`Q1` và `Q0`**).
- Gán mã nhị phân *(tự nhiên, dễ nhớ)*:
  - **`S0 = 00`** (`Q1 = 0, Q0 = 0`)
  - **`S1 = 01`** (`Q1 = 0, Q0 = 1`)
  - **`S2 = 10`** (`Q1 = 1, Q0 = 0`)
  - Còn mã **`11` không bao giờ dùng** → mọi kết quả ở hàng `11` đều điền **`X` (*don't care* — "sao cũng được")** để giúp rút gọn mạch!

#### Bước 3 — Lập bảng chuyển trạng thái & bảng kích thích (`D` và `JK`)
Nhắc lại quy tắc lấy `D` và `J, K` từ cặp **`Q → Q+`**:
- **D-FF:** `D = Q+` *(muốn ra số mấy thì cấp đúng số đó vào `D`!)*.
- **JK-FF:**
  - `0 → 0`: `J = 0, K = X`
  - `0 → 1`: `J = 1, K = X`
  - `1 → 0`: `J = X, K = 1`
  - `1 → 1`: `J = X, K = 0`

| `Q1 Q0` | `En` | Kế tiếp `Q1+ Q0+` | `Y` | **`D1 D0`** | **`J1 K1`** | **`J0 K0`** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `00` (`S0`) | `0` | `00` | `0` | `0 0` | `0 X` | `0 X` |
| `00` (`S0`) | `1` | `01` | `0` | `0 1` | `0 X` | `1 X` |
| `01` (`S1`) | `0` | `01` | `0` | `0 1` | `0 X` | `X 0` |
| `01` (`S1`) | `1` | `10` | `0` | `1 0` | `1 X` | `X 1` |
| `10` (`S2`) | `0` | `10` | `0` | `1 0` | `X 0` | `0 X` |
| `10` (`S2`) | `1` | `00` | **`1`** | `0 0` | `X 1` | `0 X` |
| `11` *(bỏ)* | `0` | `XX` | `X` | `X X` | `X X` | `X X` |
| `11` *(bỏ)* | `1` | `XX` | `X` | `X X` | `X X` | `X X` |

#### Bước 4 — Rút gọn biểu thức bằng bìa K-map *(tận dụng hàng `11 = X X`!)*
Nhớ thứ tự hàng mã Gray: **`00 → 01 → 11 → 10`** (hàng `10` nằm cạnh hàng `11`, không nằm cạnh `01`).
1. **Cho `D-FF`:** *(nhìn hình Bước 4–5 ở trên để thấy đúng các ô!)*
   - **`D1`:** ô `1` nằm ở `(01, En=1)` *(gom chung với ô `X` ở `(11, En=1)` → ra **`Q0 En`**)* và `(10, En=0)` *(gom chung với ô `X` ở `(11, En=0)` → ra **`Q1 En'`**)*.
     ⇒ **`D1 = Q1 En' + Q0 En`**
   - **`D0`:** ô `1` nằm ở `(01, En=0)` *(gom với `(11, En=0)` → **`Q0 En'`**)* và `(00, En=1)` *(đứng một mình → **`Q1' Q0' En`**)*.
     ⇒ **`D0 = Q0 En' + Q1' Q0' En`**
2. **Cho `JK-FF`:** *(cực dễ vì cột `0` và cột `1` đầy ô `X`!)*
   - **`J1`:** có `0` ở `(00,0)`, `(00,1)`, `(01,0)` và `1` ở `(01,1)` *(còn lại là `X`)* ⇒ **`J1 = Q0 En`**
   - **`K1`:** có `0` ở `(10,0)` và `1` ở `(10,1)` *(còn lại toàn `X`!)* ⇒ **`K1 = En`**
   - **`J0`:** có `0` ở `(00,0)`, `(10,0)`, `(10,1)` và `1` ở `(00,1)` *(còn lại là `X`)* ⇒ **`J0 = Q1' En`**
   - **`K0`:** có `0` ở `(01,0)` và `1` ở `(01,1)` *(còn lại toàn `X`!)* ⇒ **`K0 = En`**
3. **Ngõ ra Mealy `Y`:**
   - Chỉ có duy nhất `1` ở `(10, En=1)` *(gom chung với ô `X` ở `(11, En=1)`)* ⇒ **`Y = Q1 En`**.

#### Bước 5 — Kết luận & kiểm tra định thời
- **`D-FF` vs `JK-FF`:** `D-FF` dễ hiểu, chỉ 1 dây/FF; nhưng **`JK-FF`** ở bài này **tối ưu hơn nhiều** (cả `K1` và `K0` đều nối thẳng vào `En`, gần như không tốn cổng logic!).
- **Điều kiện chu kỳ `CLK` an toàn:**
  $$T_{\text{clk}} \ge t_{\text{FF}} + t_{\text{logic}} + t_{\text{su}}$$
  *(Trong đó `t_FF` là trễ xuất dữ liệu của FF, `t_logic` là trễ lớn nhất của cổng logic tính đầu vào FF, `t_su` là thời gian dữ liệu phải đứng yên **trước** cạnh lên `CLK`.)*

---

## Bài 2 *(Chương 2)* — Ráp RAM `64K × 16`, bộ đếm Ripple & theo dõi Stack/FIFO

### Đề bài
Bạn được giao dựng một mạch ghi dữ liệu nhỏ với 3 yêu cầu sau:
1. Dùng bộ đếm **bất đồng bộ (Ripple Counter) `4-bit`**, biết mỗi Flip-Flop có trễ truyền lan **`t_pd = 25 ns`**.
2. Ghép bộ nhớ **RAM `64K × 16`** từ các chip có sẵn **`16K × 8`**.
3. Dùng **Stack (LIFO)** và **FIFO Queue** *(mỗi cái rỗng ban đầu, chỉ số bắt đầu từ `0`)*, lần lượt thực hiện: **nạp `10` → nạp `20` → nạp `30` → lấy ra `1` lần**.

**Yêu cầu:**
1. Tính **chu kỳ xung nhịp nhỏ nhất `T_min`** và **tần số tối đa `F_max`** để Ripple Counter đếm đúng. So sánh nhanh với Counter đồng bộ.
2. Tính **số chip `16K × 8` cần dùng**, **số bank**, **tổng số đường địa chỉ**, các đường địa chỉ nào **nối chung**, các đường nào đưa vào **Decoder** (và Decoder cỡ mấy?).
3. Cho biết **giá trị lấy ra** và **vị trí con trỏ** (`Top` của Stack, `Front` và `Back` của FIFO) sau 4 thao tác trên.

### Hiểu yêu cầu đề
- **RAM `64K × 16`:** có **`64K = 65 536` ô nhớ** (chiều dài/sâu), mỗi ô chứa **`16 bit`** (chiều rộng).
- **Chip `16K × 8`:** mỗi chip chỉ có `16K` ô nhớ, mỗi ô chứa `8 bit` → vừa **hẹp hơn** (thiếu bit rộng) vừa **ngắn hơn** (thiếu số ô).
- **Ripple Counter:** FF sau phải chờ FF trước đổi xong mới tới lượt mình → trễ bị **cộng dồn**!

![Hình minh họa giải bài tổng hợp Chương 2: RAM 64Kx16, Ripple Counter 4-bit, Stack vs FIFO](../hinh/capstone_c02_system_ram_counter.png)

### Giải chi tiết từng bước

#### Phần 1 — Ripple Counter `4-bit` (`t_pd = 25 ns`)
1. **Tổng trễ cộng dồn** (4 tầng nối tiếp `FF0 → FF1 → FF2 → FF3`):
   - `T_min = N × t_pd = 4 × 25 ns =` **`100 ns`**.
2. **Tần số xung nhịp tối đa:**
   - Đổi `100 ns = 100 × 10⁻⁹ s = 10⁻⁷ s`.
   - `F_max = 1 / T_min = 1 / 10⁻⁷ = 10⁷ Hz =` **`10 MHz`**.
3. **So sánh với Counter đồng bộ:** Counter đồng bộ cấp chung `CLK` cho cả 4 FF nên đổi trạng thái **cùng lúc** (chạy nhanh hơn nhiều, nhưng tốn thêm cổng logic).

#### Phần 2 — Ghép chip `16K × 8` thành RAM `64K × 16`
1. **Mở rộng chiều rộng (mỗi hàng cần mấy chip song song?):**
   - `k_w = 16 / 8 =` **`2` chip/hàng** *(chip A giữ 8 bit thấp `D[7:0]`, chip B giữ 8 bit cao `D[15:8]`; 2 chip này luôn bật **CÙNG lúc**)*.
2. **Mở rộng chiều dài / dung lượng (cần mấy hàng/bank?):**
   - `k_d = 64K / 16K =` **`4` bank** (`Bank 0, Bank 1, Bank 2, Bank 3`).
3. **Tổng số chip cần mua:**
   - `N = k_w × k_d = 2 × 4 =` **`8` chip `16K × 8`**.
4. **Chia đường địa chỉ (`A`):**
   - Tổng số ô nhớ là `64K = 64 × 1024 = 2⁶ × 2¹⁰ = 2¹⁶` → tổng cần **`16` đường địa chỉ (`A[15:0]`)**.
   - Mỗi chip `16K = 2¹⁴` → dùng **`14` bit thấp `A[13:0]` nối CHUNG** cho cả 8 chip.
   - Còn dư **`2` bit cao `A[15:14]`** (`2` bit chọn được `2² = 4` bank) → đưa vào **`Decoder 2-to-4`** để tạo 4 dây chọn chip `CS0, CS1, CS2, CS3`.

#### Phần 3 — Theo dõi Stack (LIFO) vs FIFO sau `10 → 20 → 30 → lấy ra`
1. **Stack (LIFO — 1 con trỏ `Top` bắt đầu ở `0`):**
   - `Push 10`: ghi `RAM[0] = 10`, tăng `Top = 1`
   - `Push 20`: ghi `RAM[1] = 20`, tăng `Top = 2`
   - `Push 30`: ghi `RAM[2] = 30`, tăng `Top = 3`
   - **`Pop` (lấy ra):** giảm `Top = 2`, đọc `RAM[2]` → **lấy ra số `30`** *(vào SAU cùng ra TRƯỚC!)*.
2. **FIFO Queue (2 con trỏ `Front = 0, Back = 0`):**
   - `Write 10`: ghi `RAM[0] = 10`, tăng `Back = 1`
   - `Write 20`: ghi `RAM[1] = 20`, tăng `Back = 2`
   - `Write 30`: ghi `RAM[2] = 30`, tăng `Back = 3`
   - **`Read` (lấy ra):** đọc `RAM[0]` → **lấy ra số `10`** *(vào TRƯỚC ra TRƯỚC!)*, tăng `Front = 1` (`Back` vẫn là `3`).

*(Liên hệ cuối chương 2: khi ráp CPU mini, **Datapath** chứa các thanh ghi/RAM/ALU/Shifter này để tính toán, còn **Controller (FSM Chương 1)** phát ra tín hiệu điều khiển từng nhịp cho chúng làm việc!)*

---

## Bài 3 *(Chương 3)* — Từ đoạn code nhỏ → Lifetime → Left-Edge → Lập lịch ASAP/ALAP/RC

### Đề bài
Xét đoạn tính toán gồm 6 phép toán với số liệu mẫu **`a = 6, b = 2, c = 4, d = 2`**:
1. `t1 = a + b` *(dùng bộ cộng/trừ `AU`)*
2. `t2 = c + d` *(dùng `AU`)*
3. `t3 = t1 - t2` *(dùng `AU`)*
4. `t4 = t2 >> 1` *(dùng bộ dịch bit `Shifter` — chia 2 lấy nguyên)*
5. `t5 = t3 + a` *(dùng `AU`)*
6. `out = t5 + t4` *(dùng `AU`)*

*(Giả sử đầu vào `a, b, c, d` đã có sẵn từ trước nhịp `s1`; mỗi phép toán tốn `1` chu kỳ; kết quả `out` xuất ở cuối.)*

**Yêu cầu:**
1. Tính giá trị từng biến (`t1, t2, t3, t4, t5, out`).
2. Lập lịch **ASAP** (sớm nhất), **ALAP** (trễ nhất) và tính **độ linh động `mobility`** của mọi phép toán.
3. Dựa trên lịch **ASAP**, xác định **Lifetime** của 9 biến (`a, b, c, d, t1, t2, t3, t4, t5`) rồi chạy thuật toán **Left-Edge** tìm số thanh ghi tối thiểu.
4. Lập lịch **Resource-Constrained (RC)** nếu bị giới hạn chỉ còn **`1` bộ `AU` + `1` bộ `Shifter`**.

### Hiểu yêu cầu đề
- **ASAP (*As Soon As Possible*):** có đủ nguyên liệu là làm **ngay lập tức** (coi như có vô hạn bếp nấu).
- **ALAP (*As Late As Possible*):** tính ngược từ giờ giao hàng về đầu — phép nào **trì hoãn được** mà không làm trễ tổng số nhịp?
- **`mobility = ALAP − ASAP`:** khoảng thời gian được phép **"co giãn"** (`mobility = 0` là việc gấp trên *đường tới hạn*, không được phép dời!).
- **Lifetime của biến:** tính từ **trạng thái ngay sau** khi ghi xong (*write state + 1*) cho đến **trạng thái cuối cùng** có người đọc nó (*last read state*).

![Hình minh họa giải bài tổng hợp Chương 3: Left-Edge 4 thanh ghi và lập lịch ASAP/ALAP/RC](../hinh/capstone_c03_asm_left_edge_sched.png)

### Giải chi tiết từng bước

#### Bước 1 — Kiểm tra giá trị số
- `t1 = 6 + 2 =` **`8`**
- `t2 = 4 + 2 =` **`6`**
- `t3 = 8 - 6 =` **`2`**
- `t4 = 6 >> 1 =` **`3`** *(dịch phải 1 bit = chia 2)*
- `t5 = 2 + 6 =` **`8`**
- `out = 8 + 3 =` **`11`**

#### Bước 2 — Lập lịch ASAP, ALAP và tính `mobility`
- **ASAP (không giới hạn tài nguyên):**
  - **`s1`:** `t1 = a + b`, `t2 = c + d` *(không chờ ai)*
  - **`s2`:** `t3 = t1 - t2`, `t4 = t2 >> 1` *(chờ `t1, t2` xong ở `s1`)*
  - **`s3`:** `t5 = t3 + a` *(chờ `t3` xong ở `s2`)*
  - **`s4`:** `out = t5 + t4` *(chờ `t5, t4` xong)* → **Tổng: `4` chu kỳ!**
- **ALAP (giữ nguyên hạn `4` chu kỳ, tính ngược từ `s4`):**
  - `out` ở `s4` → cần `t5` và `t4` có mặt **trước `s4`** → **`t5` ở `s3`**, còn **`t4` muộn nhất là `s3`** *(được phép dời từ `s2` sang `s3`!)*
  - `t5` cần `t3` → `t3` ở `s2` → cần `t1, t2` ở `s1`.

| Phép toán | `ASAP` | `ALAP` | **`mobility = ALAP − ASAP`** | Ghi chú |
| :---: | :---: | :---: | :---: | :--- |
| `t1 = a + b` | `s1` | `s1` | **`0`** | Đường tới hạn (không dời) |
| `t2 = c + d` | `s1` | `s1` | **`0`** | Đường tới hạn |
| `t3 = t1 - t2` | `s2` | `s2` | **`0`** | Đường tới hạn |
| **`t4 = t2 >> 1`** | **`s2`** | **`s3`** | **`1`** | **Linh động — được phép dời sang `s3`!** |
| `t5 = t3 + a` | `s3` | `s3` | **`0`** | Đường tới hạn |
| `out = t5 + t4` | `s4` | `s4` | **`0`** | Đường tới hạn |

#### Bước 3 — Xác định Lifetime & chạy thuật toán Left-Edge *(trên lịch ASAP)*
- **Liệt kê Lifetime từng biến** *(nhắc lại: biến mới ghi xong ở cuối nhịp nào thì sống từ nhịp **kế tiếp**!)*:
  - `a`: có sẵn từ đầu, đọc cuối cùng ở `s3` → **`s1–s3`** (dài `3`)
  - `b, c, d`: có sẵn từ đầu, đọc ở `s1` → **`s1`** (dài `1`)
  - `t1, t2`: ghi cuối `s1`, đọc ở `s2` → **`s2`** (dài `1`)
  - `t4`: ghi cuối `s2`, đọc ở `s4` → **`s3–s4`** (dài **`2`**)
  - `t3`: ghi cuối `s2`, đọc ở `s3` → **`s3`** (dài **`1`**)
  - `t5`: ghi cuối `s3`, đọc ở `s4` → **`s4`** (dài `1`)
- **Sắp xếp tăng dần theo nhịp bắt đầu** *(nếu trùng thì ưu tiên biến **sống lâu hơn** đứng trước!)*:
  `a (s1–s3)`, `b (s1)`, `c (s1)`, `d (s1)`, `t1 (s2)`, `t2 (s2)`, **`t4 (s3–s4)`**, `t3 (s3)`, `t5 (s4)`.
- **Nhét từng biến vào thanh ghi (không trùng giờ là nhét chung!):**
  - **`R1`:** `a (s1–s3)` + `t5 (s4)`
  - **`R2`:** `b (s1)` + `t1 (s2)` + `t4 (s3–s4)` *(vì `t4` dài hơn nên được ưu tiên vào `R2` trước `t3`!)*
  - **`R3`:** `c (s1)` + `t2 (s2)` + `t3 (s3)`
  - **`R4`:** `d (s1)`
- **Kết luận:** Từ **`9` biến**, ta gom gọn còn đúng **`4` thanh ghi** *(bằng đúng số biến cùng sống nhiều nhất ở `s1`: `a, b, c, d`)*.

#### Bước 4 — Lập lịch RC *(chỉ có `1 AU` + `1 Shifter`)*
- **`s1`:** `t1 = a + b` *(dùng `AU`; `t2` phải chờ vì hết `AU`!)*
- **`s2`:** `t2 = c + d` *(dùng `AU`)*
- **`s3`:** `t3 = t1 - t2` *(dùng `AU`)* **VÀ** `t4 = t2 >> 1` *(dùng `Shifter` — **khác loại** nên chạy song song luôn!)*
- **`s4`:** `t5 = t3 + a` *(dùng `AU`)*
- **`s5`:** `out = t5 + t4` *(dùng `AU`)*
- **Kết luận:** Giảm từ `2 AU` xuống **`1 AU`** → chỉ phải đánh đổi thêm đúng **`1` chu kỳ** (`4 → 5` chu kỳ)!

---

## Bài 4 *(Chương 4)* — Chạy code trên CPU RISC 4 tầng Pipeline

### Đề bài
Xét bộ xử lý **RISC 4 tầng** (`IF → ID → EX → WB`) cho chương trình gồm:
1. Một đoạn gồm **`n = 12` lệnh hoàn toàn độc lập**.
2. Đoạn lệnh **bị phụ thuộc dữ liệu**:
   - Lệnh 1: `ADD sum, a, b`
   - Lệnh 2: `ADD total, sum, c` *(cần dùng ngay `sum` vừa tính xong ở Lệnh 1!)*
3. Một câu hỏi nhận diện **chế độ định địa chỉ** cho 3 lệnh: `ADD R1, #5` | `LOAD R2, (100)` | `LOAD R3, (Base + R4)`.

**Yêu cầu:**
1. Tính số chu kỳ chạy `12` lệnh độc lập khi **không pipeline** vs **có pipeline lý tưởng**, và hệ số tăng tốc **`Speedup`**.
2. Cho biết đoạn 2 lệnh `ADD` tốn mấy chu kỳ khi **không có Data-Forwarding** (cần chèn mấy `No-op`?) vs khi **có Data-Forwarding (`F1`)**.
3. Gọi đúng tên **3 chế độ định địa chỉ** ở ý 3.

### Hiểu yêu cầu đề
- **Pipeline `4` tầng:** `IF` *(lấy lệnh)* → `ID` *(giải mã & đọc thanh ghi)* → `EX` *(tính toán trong ALU)* → `WB` *(ghi kết quả lại vào thanh ghi)*.
- **Phụ thuộc dữ liệu (`RAW`):** Lệnh 2 muốn **đọc `sum`** nhưng Lệnh 1 còn đang tính dở, chưa kịp ghi `sum` ở bước `WB`.
- **Data-Forwarding (`F1`):** kéo thêm **1 đường dây tắt** đưa kết quả `sum` từ cuối tầng `EX` của Lệnh 1 quay thẳng về đầu tầng `EX` của Lệnh 2!

![Hình minh họa giải bài tổng hợp Chương 4: KHÔNG vs CÓ Data-Forwarding](../hinh/capstone_c04_pipeline_trace.png)

### Giải chi tiết từng bước

#### Phần 1 — `n = 12` lệnh độc lập trên RISC `4` tầng
1. **Không pipeline (chạy lần lượt từng lệnh một):**
   - `T_seq = 4 × n = 4 × 12 =` **`48` chu kỳ**.
2. **Có pipeline lý tưởng (`k = 4` tầng):**
   - `T_pipe = n + k - 1 = n + 3 = 12 + 3 =` **`15` chu kỳ** *(lệnh đầu mất 4 nhịp, 11 lệnh sau mỗi nhịp xong thêm 1 lệnh!)*.
3. **Hệ số tăng tốc (`Speedup`):**
   - `S = T_seq / T_pipe = 48 / 15 =` **`3,20×`** *(càng nhiều lệnh `n` thì càng tiệm cận `4×`)*.

#### Phần 2 — Đoạn code phụ thuộc `sum = a + b; total = sum + c`
1. **KHÔNG có Data-Forwarding:**
   - Lệnh 1 (`ADD sum, a, b`): chạy `IF (t0) → ID (t1) → EX (t2) →` **`WB (t3)`**.
   - Lệnh 2 chỉ được phép đọc `sum` từ **`ID (t4)`** *(sau khi `WB` ở `t3` đã ghi xong!)*.
   - Vì vậy giữa Lệnh 1 và Lệnh 2 phải chèn **`2` lệnh `No-op`** (`t1`, `t2`) để câu giờ!
   - Lệnh 2 chạy: `IF (t3) → ID (t4) → EX (t5) → WB (t6)` → **Tổng `7` chu kỳ (`t0 → t6`)**.
2. **CÓ Data-Forwarding (`F1`):**
   - Cuối **`t2`** (`EX` của Lệnh 1) đã tính xong `sum` rồi! Đường dây tắt **`F1`** chuyển thẳng `sum` sang đầu **`t3`** (`EX` của Lệnh 2).
   - **Không cần chèn `No-op` nào (`0` stall)!**
   - Lệnh 2 chạy: `IF (t1) → ID (t2) → EX (t3) → WB (t4)` → **Tổng chỉ `5` chu kỳ (`t0 → t4`)** *(nhanh hơn `2` chu kỳ ngay chỉ với 2 lệnh!)*.

#### Phần 3 — Gọi tên 3 chế độ định địa chỉ
- `ADD R1, #5` → **`Immediate`** *(đưa thẳng con số `5` ngay trong lệnh)*.
- `LOAD R2, (100)` → **`Direct`** *(chỉ thẳng tới ô nhớ số `100` để lấy dữ liệu)*.
- `LOAD R3, (Base + R4)` → **`Indexed`** *(lấy địa chỉ đầu mảng `Base` cộng biến chỉ số `R4` — chuyên dùng duyệt mảng!)*.

*(Mẹo nhớ phân biệt `Direct` vs `Indirect`: `Direct` là vào thẳng phòng `100` lấy đồ; còn `Indirect` là vào phòng `100` đọc tờ giấy ghi số phòng khác rồi mới chạy sang phòng đó lấy đồ — tốn **2 lần đọc RAM**!)*

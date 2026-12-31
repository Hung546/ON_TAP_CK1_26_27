# Bài tập sách Gajski — Chương 2 CE118 *(Ch. 7: Storage Components)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 7.15 Problems (tr. 316–317)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **★ Danh sách CÔ GIAO ôn tập (Chương 7):** **`7.2, 7.5, 7.8, 7.14, 7.15, 7.16, 7.19`** *(đã giải đầy đủ hết bên dưới!)*.

---

## Bài 7.1 — Giản đồ sóng `D-FF` có `Set` và `Reset` *(Figure P7.1)*
- **Đề bài:** Từ dạng sóng `Clock`, `Data`, `Set`, `Reset` ở **Hình P7.1**, vẽ dạng sóng ngõ ra **`Q`** của D-FF tích cực cạnh lên *(lưu ý `Set` và `Reset` tích cực mức **THẤP `0`** — vừa nhìn hình thấy bình thường cả 2 giữ mức `1`, chỉ kéo xuống `0` khi kích hoạt!)*.

![Hình P7.1 từ sách Gajski](../hinh/gajski_p7_01.png)

- **Cách đọc từng nhịp (theo đúng thứ tự từ trái sang phải):**
  1. **`Reset` kéo xuống `0`** (quanh cạnh lên 1): ép ngay **`Q = 0`** *(bất kể `Data = 1` hay `Clock`!)*.
  2. **`Set` kéo xuống `0`** (quanh cạnh lên 2): ép ngay **`Q = 1`** *(ghi đè mọi thứ!)*.
  3. **Cạnh lên 3:** lúc này `Set = 1, Reset = 1` (không kích) → lấy mẫu `Data = 0` ⇒ **`Q` xuống `0`**.
  4. **Cạnh lên 4:** `Set = 1, Reset = 1` → lấy mẫu `Data = 1` ⇒ **`Q` lên `1`**.
  5. **`Reset` kéo xuống `0`** (giữa cạnh 4 và 5): ép ngay **`Q = 0`** tức thì *(không chờ `Clock`!)*.
  6. **Cạnh lên 5:** `Set` vừa kéo xuống `0` → ép ngay **`Q = 1`** tức thì *(kể cả khi `Data` đang rớt về `0` sau đó, miễn `Set = 0` thì `Q` vẫn giữ `1`!)*.
- **Mẹo nhớ:** `Set/Reset` bất đồng bộ **luôn thắng `Clock` và `Data`**!

---

## Bài 7.2 ★ `[ĐỀ CÔ GIAO]` — Thanh ghi có **2 tín hiệu `Load`** từ 2 nguồn dữ liệu
- **Đề bài:** Thiết kế thanh ghi có **2 tín hiệu nạp (`L1`, `L2`)** cho phép nạp dữ liệu từ **2 nguồn khác nhau (`A` và `B`)**.
- **Giải (dùng `MUX 3-to-1` trước mỗi `D-FF` — 100% mạch chuẩn!):**
  - Với mỗi bit `i`, chân `D_i` chọn 1 trong 3 giá trị:
    - **`L1 = 0, L2 = 0`:** giữ nguyên **`Q_i`**
    - **`L1 = 1, L2 = 0`:** nạp từ nguồn **`A_i`**
    - **`L1 = 0, L2 = 1`:** nạp từ nguồn **`B_i`**
    - *(Quy ước ưu tiên nếu `L1 = L2 = 1`: chọn `A_i` hoặc cấm cả hai cùng lên `1`.)*
  - Phương trình đầu vào *(khi ưu tiên `L1`)*: **`D_i = L1' L2' Q_i + L1 A_i + L1' L2 B_i`**.

---

## Bài 7.3 — Khác nhau giữa `Reset` thanh ghi và `Load` toàn bit `0`
- **Đề bài:** Giải thích sự khác biệt giữa việc **Reset** thanh ghi và việc **nạp toàn bộ số `0`** (`Load 0000...`).
- **Trả lời ngắn gọn, dễ nhớ:**
  - **`Reset` (thường bất đồng bộ):** xóa `Q = 0` **NGAY LẬP TỨC** khi tín hiệu `Reset` kích hoạt, **không cần chờ cạnh `CLK`** và không cần cấp dữ liệu `0` ở đầu vào `Data`.
  - **`Load` toàn `0` (đồng bộ):** phải đưa toàn bộ các bit `I_i = 0`, bật `Load = 1`, rồi **chờ tới cạnh `CLK` tiếp theo** thì `Q` mới đổi về `0`.

---

## Bài 7.5 ★ `[ĐỀ CÔ GIAO]` — Ghép thanh ghi dịch 4-bit thành thanh ghi **xoay trái / xoay phải (Rotate)**
- **Đề bài:** Dùng một thanh ghi dịch 4-bit (`SRwPL`), nối dây sao cho nó **xoay trái hoặc xoay phải 1 bit**.
- **Giải:** Chỉ cần **nối vòng bit bị rơi ra quay ngược lại đầu vào phía đối diện**!
  - **Xoay phải (`Q0 → Q1 → Q2 → Q3 → Q0`):** nối **`I_R = Q3`** *(bit rời khỏi đầu `Q3` quay lại chui vào `Q0`)*.
  - **Xoay trái (`Q0 ← Q1 ← Q2 ← Q3 ← Q0`):** nối **`I_L = Q0`** *(bit rời khỏi đầu `Q0` quay lại chui vào `Q3`)*.
  - *Ví dụ kiểm tra:* `Q3Q2Q1Q0 = 1010` → xoay phải 1 nhịp → `0101`.

---

## Bài 7.8 ★ `[ĐỀ CÔ GIAO]` — Bộ đếm nhị phân chỉ đếm **(a) số CHẴN**, **(b) số LẺ**
- **Đề bài:** Thiết kế bộ đếm nhị phân `(a) 0, 2, 4, 6, 8...` và `(b) 1, 3, 5, 7, 9...`.
- **Mẹo cực hay (không cần vẽ K-map phức tạp!):**
  - Mọi số chẵn đều có **bit cuối `Q0 = 0`**; mọi số lẻ đều có **bit cuối `Q0 = 1`**!
  - **(a) Đếm số chẵn (`0, 2, 4...`):** cố định **`Q0 = 0`**, còn các bit cao **`(Q_n-1 ... Q1)`** chỉ cần là một **bộ đếm nhị phân bình thường `(n-1)` bit** (khởi tạo `0000`)!
  - **(b) Đếm số lẻ (`1, 3, 5...`):** cố định **`Q0 = 1`**, còn các bit cao **`(Q_n-1 ... Q1)`** là bộ đếm nhị phân bình thường `(n-1)` bit (khởi tạo `0001`)!

---

## Bài 7.9 — Mạch phát hiện khi bộ đếm 4-bit đạt giá trị `7, 14, 15, 0`
- **Đề bài:** Thiết kế mạch logic báo `1` khi bộ đếm 4-bit (`Q3 Q2 Q1 Q0`) bằng **(a) 7**, **(b) 14**, **(c) 15**, **(d) 0**.
- **Giải (chỉ cần đổi ra nhị phân 4-bit rồi dùng đúng 1 cổng AND 4 ngõ vào!):**
  - **(a) `7 = 0111`:** `F = Q3' · Q2 · Q1 · Q0`
  - **(b) `14 = 1110`:** `F = Q3 · Q2 · Q1 · Q0'`
  - **(c) `15 = 1111`:** `F = Q3 · Q2 · Q1 · Q0`
  - **(d) `0 = 0000`:** `F = Q3' · Q2' · Q1' · Q0'` *(hoặc `NOR(Q3, Q2, Q1, Q0)`)*

---

## Bài 7.12 — Bộ đếm `1, 5, 9, 11, 13, 15, 1, 5...` *(D-FF)*
- **Đề bài:** Thiết kế bộ đếm 4-bit (`Q3 Q2 Q1 Q0`) lặp chu trình `1 → 5 → 9 → 11 → 13 → 15 → 1`.
- **Bảng chuyển trạng thái** *(10 trạng thái không dùng còn lại là `X` — don't care!)*:

| Hiện tại (`Q3..Q0`) | Kế tiếp (`Q+`) |
| :---: | :---: |
| `1` (`0001`) | `5` (`0101`) |
| `5` (`0101`) | `9` (`1001`) |
| `9` (`1001`) | `11` (`1011`) |
| `11` (`1011`) | `13` (`1101`) |
| `13` (`1101`) | `15` (`1111`) |
| `15` (`1111`) | `1` (`0001`) |

- **Bìa K 4×4 khoanh màu & phương trình `D-FF` *(đã kiểm chứng khớp cả 6/6 trạng thái bằng Python!)*:**

![Bìa K 4x4 khoanh màu cho Gajski 7.12: D3, D2, D1, D0](../hinh/kmap_gajski_7_12.png)

  - **`D3 = Q2 Q1' + Q3 Q2'`**
  - **`D2 = Q3' Q2' + Q3 Q2' Q1 + Q3 Q2 Q1'`** *(viết gọn: `Q3' Q2' + Q3 (Q2 ⊕ Q1)`)*
  - **`D1 = Q3 Q1'`**
  - **`D0 = 1`** *(vòng xanh lá gom hết 16 ô — vì cả 6 số đều LẺ nên `Q0` luôn bằng `1`!)*

---

## Bài 7.13 — Bộ đếm bất đồng bộ (Ripple) `4-bit`
- **Đề bài:** Dựng bộ đếm Ripple 4-bit dùng **(a) D-FF**, **(b) JK-FF**.
- **Nguyên tắc:** nối ngõ ra **`Q`** của tầng trước vào chân **`CLK`** của tầng sau *(nếu FF kích cạnh **xuống**; nếu kích cạnh **lên** thì nối **`Q'`** vào `CLK` tầng sau để đếm lên!)*.
- **Cấu hình mỗi Flip-Flop để luôn đảo bit (toggle):**
  - **(a) D-FF:** nối vòng **`D_i = Q_i'`** trên từng FF *(mỗi xung vào `CLK` của FF đó sẽ làm nó tự lật `0 ↔ 1`)*.
  - **(b) JK-FF:** cố định **`J_i = 1, K_i = 1`** trên cả 4 FF.

---

## Bài 7.14 ★ `[ĐỀ CÔ GIAO]` — Bộ đếm bất đồng bộ (Ripple) thập phân **`modulo-100`**
- **Đề bài:** Thiết kế bộ đếm **Ripple thập phân modulo `100`** (đếm `00 → 99 → 00`).
- **Giải (ghép 2 bộ đếm BCD `0..9` nối tiếp nhau!):**
  - **Tầng 1 (chữ số hàng đơn vị `BCD_units`):** đếm `0 → 9 → 0` theo xung `CLK` chính.
  - **Mỗi bộ BCD `0..9`:** dựng từ bộ đếm Ripple `4-bit` (`Q3 Q2 Q1 Q0`) + **1 cổng `NAND` bắt số `10` (`1010 = Q3 · Q1`)** nối vào chân **`Reset` bất đồng bộ** của 4 FF → vừa chạm `10` là **reset ngay về `0000`**.
  - **Nối sang Tầng 2 (chữ số hàng chục `BCD_tens`):** lấy tín hiệu tràn/đặt lại từ hàng đơn vị (`Q3` chuyển `1 → 0` ở cuối số `9`!) cấp làm **`CLK`** cho `BCD_tens` → cứ hàng đơn vị đếm đủ `10` nhịp là hàng chục tăng `1`!
  - Kết quả đếm chính xác **`00, 01, ..., 09, 10, ..., 99, 00`** *(trễ tối đa qua cả 8 FF)*.

---

## Bài 7.15 ★ `[ĐỀ CÔ GIAO]` — Thiết kế **Register-file `8 × 4`** nhiều cổng *(1W/2R, 2W/1R, 2W/2R)*
- **Đề bài:** Thiết kế tập thanh ghi **`8` thanh ghi × `4` bit/thanh ghi** với: **(a) `1` Write + `2` Read ports**, **(b) `2` Write + `1` Read ports**, **(c) `2` Write + `2` Read ports**.
- **Quy tắc chung cực dễ thuộc (không bao giờ quên!):**
  - **Lưu trữ lõi:** dùng **`8` thanh ghi `4-bit`** (`R0..R7`).
  - **Mỗi cổng ĐỌC (`Read port`):** cần **`1` Decoder `3-to-8`** *(hoặc **`4` bộ `MUX 8-to-1`**, mỗi bit 1 MUX)* để chọn đúng 1 trong 8 thanh ghi đưa ra bus `4-bit` *(có chân cho phép `RE`)*.
  - **Mỗi cổng GHI (`Write port`):** cần **`1` Decoder `3-to-8`** *(chân enable = `WE`)* giải mã địa chỉ `WA[2:0]` thành 8 dây **`Load_0 .. Load_7`**.
- **Áp dụng cho từng câu:**
  - **(a) `1` Write + `2` Read:** `8` thanh ghi `4-bit` + **`1` Decoder `3-to-8` ghi** + **`2` cụm `MUX 8-to-1` (4 bit/cụm)** để đọc `RA`, `RB` cùng lúc *(giống mẫu 3-port trên slide Chương 2!)*.
  - **(b) `2` Write + `1` Read:** `8` thanh ghi `4-bit` + **`2` Decoder `3-to-8` ghi** *(mỗi thanh ghi nhận thêm `MUX 2-to-1` chọn giữa dữ liệu `WD1` và `WD2`, `Load_i = Load1_i OR Load2_i` — nhớ quy ước ưu tiên nếu 2 cổng cùng ghi 1 thanh ghi!)* + **`1` cụm `MUX 8-to-1` đọc**.
  - **(c) `2` Write + `2` Read:** kết hợp `(a)` và `(b)`: `8` thanh ghi `4-bit` + **`2` Decoder `3-to-8` ghi** (kèm `MUX 2-to-1` chọn nguồn ghi trước mỗi thanh ghi) + **`2` cụm `MUX 8-to-1` đọc**.

---

## Bài 7.16 ★ `[ĐỀ CÔ GIAO]` — Mở rộng bộ nhớ RAM *(đủ cả 4 câu!)*
- **Công thức chung:** từ chip `D_chip × W_chip` ghép thành `D_target × W_target`:
  - Số chip ngang (mở rộng bit): `k_w = W_target / W_chip`
  - Số bank dọc (mở rộng số ô): `k_d = D_target / D_chip`
  - Tổng số chip: **`N = k_w × k_d`** | Bit chọn bank đưa vào Decoder: **`log2(k_d)`**.

| Câu | Đề bài | `k_w` | `k_d` | Tổng chip | Đường địa chỉ chung | Decoder |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **(a)** | `256K×8` từ `256K×1` | `8` | `1` | **`8`** | `A[17:0]` (18 bit) | **Không cần** *(nối chung `CS`)* |
| **(b)** | `64K×32` từ `64K×8` | `4` | `1` | **`4`** | `A[15:0]` (16 bit) | **Không cần** *(nối chung `CS`)* |
| **(c)** | `1M×1` từ `256K×1` | `1` | `4` | **`4`** | `A[17:0]` (18 bit) | **`2-to-4`** nhận `A[19:18]` |
| **(d)** | `256K×8` từ `64K×8` | `1` | `4` | **`4`** | `A[15:0]` (16 bit) | **`2-to-4`** nhận `A[17:16]` |

---

## Bài 7.17 & 7.18 — Sửa giới hạn đầy/rỗng của Stack và FIFO trên RAM `1K`
- **Bài 7.17 (Stack dùng ĐỦ cả `1024` từ `0..1023`):**
  - *Vấn đề bản slide:* nếu chỉ dùng 1 bộ đếm 10-bit `Top` (`0..1023`) thì không phân biệt được rỗng (`0` từ) và đầy (`1024` từ) → slide đành dừng ở `1023` (mất 1 ô!).
  - **Cách sửa:** thêm **1 bit cờ `Empty` (hoặc dùng bộ đếm 11-bit `Count` từ `0` đến `1024`)**:
    - `Empty`: `Count == 0`
    - `Full`: `Count == 1024` *(nạp đủ trọn `1024` ô `0..1023`!)*
    - `Push`: nếu không `Full` → ghi `RAM[Top]`, tăng `Top` (`mod 1024`), tăng `Count`.
    - `Pop`: nếu không `Empty` → giảm `Top` (`mod 1024`), đọc `RAM[Top]`, giảm `Count`.
- **Bài 7.18 (FIFO `1K` rỗng khi `Front == Back`, đầy khi lệch `1` ô):**
  - Rỗng (`Empty`): **`Front == Back`**.
  - Đầy (`Full`): **`(Back + 1) mod 1024 == Front`** *(chừa trống đúng 1 ô phân cách để `Back` không đuổi kịp `Front` — tránh nhầm đầy với rỗng; dùng được `1023` ô dữ liệu thực tế!)*.

---

## Bài 7.19 ★ `[ĐỀ CÔ GIAO]` — Thiết kế **Datapath đơn giản** tính 3 biểu thức tổng `∑`
- **Đề bài:** Thiết kế Datapath đơn giản có thể tính lần lượt 3 biểu thức:
  - **(a)** `S = ∑(i=1..n) a_i · x_i` *(tích vô hướng)*
  - **(b)** `S = ∑(i=1..n) a_i · x_i + b_i` *(tích vô hướng + cộng hệ số)*
  - **(c)** `S = ∑(i=1..n) (x_i² + x_i + c_i)` *(đa thức bậc 2 cộng dồn)*
- **Lời giải theo khối (siêu dễ vẽ trong bài thi Tự luận!):**
  - **(a) `∑ a_i · x_i`:**
    - Cần: `2` thanh ghi/cổng đầu vào **`a_i`, `x_i`** → **bộ nhân `MUL`** (`p = a_i · x_i`) → **bộ cộng `ADD`** (`sum + p`) → **thanh ghi tích lũy `ACC`** *(khởi tạo `0`, nối vòng đầu ra `ACC` quay lại `ADD`!)*.
    - Bộ đếm vòng lặp `i` chạy `1 → n`.
  - **(b) `∑ (a_i · x_i + b_i)`:**
    - Giữ nguyên Datapath `(a)`, chỉ **chèn thêm `1` bộ cộng `ADD`** *(hoặc dùng `MUX` trước bộ cộng sẵn có để cộng thêm **`b_i`** ở nhịp thứ 2!)* trước khi cộng dồn vào **`ACC`**.
  - **(c) `∑ (x_i² + x_i + c_i)`:**
    - Mẹo siêu gọn (**Hooc-ne / nhân thừa số**): **`x_i² + x_i + c_i = x_i · (x_i + 1) + c_i`**!
    - Dùng `1` bộ **`MUL`** *(cả 2 ngõ vào nối `x_i` để tính `x_i²`, hoặc `x_i` và `x_i + 1`)* + **`1` bộ `ADD`** + **`MUX`** chọn nguồn (`x_i`, `c_i`, `ACC`) + thanh ghi **`ACC`** cộng dồn qua `n` nhịp! *(Tốn đúng 1 `MUL`, 1 `ADD`, 1 `ACC` + các `MUX` — vừa rẻ vừa chuẩn mực!)*

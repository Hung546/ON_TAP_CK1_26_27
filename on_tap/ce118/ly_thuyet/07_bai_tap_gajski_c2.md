# Bài tập sách Gajski — Chương 2 CE118 *(Ch. 7: Storage Components)*

> **Nguồn:** *Principles of Digital Design* — Daniel Gajski, **Section 7.15 Problems (tr. 316–317)** *(file PDF gốc đã được đưa vào `.gitignore`, không push lên GitHub)*.  
> **★ Danh sách CÔ GIAO ôn tập (Chương 7):** **`7.2, 7.5, 7.8, 7.14, 7.15, 7.16, 7.19`** *(đã giải đầy đủ hết bên dưới!)*.

> **Quy trình tổng quát (áp dụng cho mọi bài Chương 2)**
> 1. **Thiết kế bộ đếm đồng bộ (`D-FF`):** Viết bảng chuyển trạng thái đầy đủ (`Hiện tại -> Kế tiếp`) rồi chép sang cột `D_i = Q_i+`. Trạng thái không dùng điền `X` (don't care) trên bìa K 4×4, khoanh nhóm và đọc phương trình SOP.
> 2. **Phân tích mạch tuần tự / bộ đếm bất đồng bộ (Ripple):** Kiểm tra theo thứ tự ưu tiên: **tín hiệu bất đồng bộ (`Set`/`Reset`) trước**, sau đó mới tới **cạnh tích cực của `CLK`**, giữa các cạnh thì **giữ nguyên trạng thái cũ**. Với Ripple counter, vẽ từng nhịp `0, 1, 2, 3, 4` theo từng tầng FF để thấy rõ tầng sau chỉ lật khi ngõ ra tầng trước tạo đúng cạnh kích.
> 3. **Mở rộng bộ nhớ RAM:** Tính `k_w = W_target / W_chip` (số chip ghép ngang), `k_d = D_target / D_chip` (số bank ghép dọc), tổng chip `N = k_w × k_d`. Nếu `k_d > 1`, cần Decoder `log2(k_d)-to-k_d` nhận các bit địa chỉ cao để chọn `CS`.
> 4. **Thiết kế Register-file `M × W`:** Lõi luôn có `M` thanh ghi `W`-bit. Mỗi **cổng Ghi** thêm `1` Decoder `log2(M)-to-M` (nếu có từ 2 cổng Ghi trở lên thì thêm `MUX` chọn nguồn ghi và cổng `OR` gộp tín hiệu `Load` trước mỗi thanh ghi). Mỗi **cổng Đọc** thêm `1` cụm `MUX M-to-1` rộng `W` bit.

---

## Bài 7.1 — Giản đồ sóng `D-FF` có `Set` và `Reset` *(Figure P7.1)*
- **Đề bài:** Từ dạng sóng `Clock`, `Data`, `Set`, `Reset` ở **Hình P7.1**, vẽ dạng sóng ngõ ra **`Q`** của D-FF tích cực cạnh lên *(cả `Set` và `Reset` đều tích cực mức **THẤP `0`** — trạng thái nghỉ là `1`, khi kéo xuống `0` mới kích hoạt!)*.

![Hình P7.1 từ sách Gajski](../hinh/gajski_p7_01.png)

- **Bảng dò từng khoảng thời gian (từ trái sang phải, không bỏ sót nhịp nào):**

| Giai đoạn | `Reset` | `Set` | `Clock` | `Data` | `Q` | Lý do |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1. Khởi đầu (trước khi `Reset` xuống `0`) | `1` | `1` | `0` | `0 -> 1` | `Q0` *(chưa rõ)* | Không có kích bất đồng bộ và chưa có cạnh lên `Clock` nên giữ nguyên trạng thái trước đó |
| 2. Trước cạnh lên 1 (`Reset` vừa xuống `0`) | **`0`** | `1` | `0` | `1` | **`0`** | `Reset` bất đồng bộ tích cực mức thấp -> ép `Q = 0` ngay lập tức |
| 3. Tại cạnh lên 1 | **`0`** | `1` | **`↑`** | `1` | **`0`** | `Reset = 0` ghi đè cả `Clock ↑` và `Data = 1` |
| 4. Sau cạnh lên 1 đến trước khi `Set` xuống `0` | `1` | `1` | `1 -> 0` | `1` | **`0`** | Không có kích bất đồng bộ, không có cạnh lên `Clock` -> giữ `Q = 0` |
| 5. Trước cạnh lên 2 (`Set` vừa xuống `0`) | `1` | **`0`** | `0` | `1` | **`1`** | `Set` bất đồng bộ tích cực mức thấp -> ép `Q = 1` ngay lập tức |
| 6. Tại cạnh lên 2 | `1` | **`0`** | **`↑`** | `1` | **`1`** | `Set = 0` đang kích -> tiếp tục giữ `Q = 1` |
| 7. Giữa cạnh 2 và 3 (`Set` về `1`, `Data` xuống `0`) | `1` | `1` | `1 -> 0` | `1 -> 0` | **`1`** | Chưa có cạnh lên `Clock` mới nên `Data` đổi xuống `0` không làm `Q` đổi |
| 8. Tại cạnh lên 3 | `1` | `1` | **`↑`** | **`0`** | **`0`** | Cả `Set` và `Reset` đều nghỉ (`1`) -> lấy mẫu `Data = 0` |
| 9. Giữa cạnh 3 và 4 (`Data` lên `1`) | `1` | `1` | `1 -> 0` | `0 -> 1` | **`0`** | Chưa có cạnh lên `Clock` mới -> giữ `Q = 0` |
| 10. Tại cạnh lên 4 | `1` | `1` | **`↑`** | **`1`** | **`1`** | Cả `Set` và `Reset` đều nghỉ (`1`) -> lấy mẫu `Data = 1` |
| 11. Giữa cạnh 4 và 5 (`Reset` kéo xuống `0`) | **`0`** | `1` | `0` | `1` | **`0`** | `Reset = 0` bất đồng bộ -> xóa `Q = 0` ngay, không chờ `Clock` |
| 12. Tại cạnh lên 5 | **`0`** *(vừa lên `1` sát sau vạch)* | `1` | **`↑`** | `1` | **`0`** | Trong hình gốc, `Reset` vẫn còn ở `0` ngay vạch đứt số 5 (lên `1` sát sau vạch) -> `Reset` vẫn thắng, giữ `Q = 0` |
| 13. Sau cạnh lên 5 (`Set` kéo xuống `0`, `Clock` vẫn `1`) | `1` | **`0`** | `1` | `1` | **`1`** | `Set = 0` bất đồng bộ -> ép `Q = 1` ngay lập tức |
| 14. Sau khi xung `Clock` 5 xuống `0` (`Data` xuống `0`) | `1` | **`0`** | `0` | `1 -> 0` | **`1`** | `Set = 0` vẫn đang kích nên ghi đè `Data = 0`, giữ `Q = 1` |
| 15. Cuối giản đồ (`Set` trở về `1`) | `1` | `1` | `0` | `0` | **`1`** | Không có kích bất đồng bộ, không có cạnh lên `Clock` -> giữ `Q = 1` |

> **Lưu ý kiểm tra cạnh 5:** Do nét in sách gốc rất sát, ở vạch đứt số 5 nếu học viên đọc `Reset` kết thúc **ngay trước** cạnh lên 5 thì tại cạnh 5 mạch lấy mẫu `Data = 1` (`Q` lên `1` sớm hơn một chút); còn đọc đúng theo vị trí pixel của hình (cạnh lên của `Reset` nằm **bên phải** vạch đứt số 5) thì `Q` vẫn ở `0` tại cạnh 5 và chỉ lên `1` khi `Set` kéo xuống `0`.

- **Quy tắc chung:** `Set` và `Reset` bất đồng bộ **luôn có quyền ưu tiên cao hơn `Clock` và `Data`**.

---

## Bài 7.2 ★ `[ĐỀ CÔ GIAO]` — Thanh ghi có **2 tín hiệu `Load`** từ 2 nguồn dữ liệu
- **Đề bài:** Thiết kế thanh ghi có **2 tín hiệu nạp (`L1`, `L2`)** cho phép nạp dữ liệu từ **2 nguồn khác nhau (`A` và `B`)**.
- **Bước 1 — Lập bảng chân trị cho từng bit `i` (`Q_i` là giá trị hiện tại, `D_i` là ngõ vào `D-FF` thứ `i`):**
  - Chọn quy ước **ưu tiên `L1`** khi cả hai tín hiệu cùng bật (`L1 = L2 = 1` thì nạp `A_i`).

| `L1` | `L2` | Hoạt động | Giá trị cần đưa vào `D_i` |
| :---: | :---: | :--- | :---: |
| `0` | `0` | Giữ nguyên trạng thái cũ | `Q_i` |
| `0` | `1` | Nạp từ nguồn `B` | `B_i` |
| `1` | `0` | Nạp từ nguồn `A` | `A_i` |
| `1` | `1` | Ưu tiên nạp từ nguồn `A` | `A_i` |

- **Bước 2 — Viết biểu thức SOP đầy đủ (tổng các tích minterm theo 4 dòng bảng):**
  - `D_i = L1' L2' Q_i + L1' L2 B_i + L1 L2' A_i + L1 L2 A_i`

- **Bước 3 — Rút gọn bằng đại số Boole (tương đương khoanh 2 ô `L1 = 1` trên bìa K 2×2 theo `(L1, L2)`):**
  - Hai số hạng cuối cùng chung thừa số `L1 A_i`:
    - `L1 L2' A_i + L1 L2 A_i = L1 A_i (L2' + L2) = L1 A_i`
  - **Phương trình cuối cùng cho mỗi bit `i`:**
    - **`D_i = L1' L2' Q_i + L1' L2 B_i + L1 A_i`**
  - *Ghi chú nếu đề bài **cấm** trạng thái `L1 = L2 = 1`:* ô `(1, 1)` điền `X` (don't care) trên bìa K theo `(L1, L2)`. Nếu khoanh `X` với `(1, 0)` vẫn ra đúng `D_i = L1' L2' Q_i + L1' L2 B_i + L1 A_i`; nếu khoanh thêm `X` với `(0, 1)` thì ra `D_i = L1' L2' Q_i + L2 B_i + L1 A_i` (nhưng khi đó nếu lỡ bật cả `L1 = L2 = 1` sẽ bị chập `A_i OR B_i`).

- **Bước 4 — Sơ đồ phần cứng cho mỗi bit `i`:**
  - Dùng `1` bộ **`MUX 3-to-1`** (hoặc `MUX 4-to-1` với cả 2 ngõ chọn `10` và `11` đều nối vào `A_i`) đặt trước chân `D` của mỗi `D-FF`:
    - Đường chọn `S1 = L1`, `S0 = L2`
    - Ngõ vào `00`: nối `Q_i` (vòng phản hồi)
    - Ngõ vào `01`: nối `B_i`
    - Ngõ vào `10` và `11`: nối `A_i`

---

## Bài 7.3 — Khác nhau giữa `Reset` thanh ghi và `Load` toàn bit `0`
- **Đề bài:** Giải thích sự khác biệt giữa việc **Reset** thanh ghi và việc **nạp toàn bộ số `0`** (`Load 0000...`).

| Tiêu chí | `Reset` bất đồng bộ | `Load 0000...` đồng bộ |
| :--- | :--- | :--- |
| **Thời điểm `Q` về `0`** | **Ngay lập tức** khi tín hiệu `Reset` kích hoạt (có độ trễ cổng rất nhỏ) | Phải **chờ tới cạnh tích cực tiếp theo của `CLK`** |
| **Phụ thuộc `CLK`** | **Không** phụ thuộc cạnh `CLK` | **Có** phụ thuộc cạnh `CLK` |
| **Dữ liệu đầu vào `I_i`** | **Không cần** cấp dữ liệu `0` ở ngõ vào dữ liệu | Phải đặt **tất cả bit `I_i = 0`** và bật `Load = 1` |
| **Độ ưu tiên** | Cao hơn `Load`, `Data` và `CLK` | Chỉ thực hiện được khi `Reset` không kích hoạt |
| **Ứng dụng điển hình** | Khởi tạo mạch khi cấp nguồn, xóa khẩn cấp | Xóa thanh ghi theo đúng nhịp máy của datapath/CPU |

---

## Bài 7.5 ★ `[ĐỀ CÔ GIAO]` — Ghép thanh ghi dịch 4-bit thành thanh ghi **xoay trái / xoay phải (Rotate)**
- **Đề bài:** Dùng một thanh ghi dịch 4-bit (`SRwPL`), nối dây sao cho nó **xoay trái hoặc xoay phải 1 bit**.
- **Quy ước thứ tự ô trong `SRwPL` (giống sách Gajski):** 4 Flip-Flop xếp từ trái sang phải là **`Q0, Q1, Q2, Q3`**.
  - Khi **dịch phải**, dữ liệu đi từ trái sang phải: `I_R -> Q0 -> Q1 -> Q2 -> Q3` (bit rơi ra là `Q3`).
  - Khi **dịch trái**, dữ liệu đi từ phải sang trái: `Q0 <- Q1 <- Q2 <- Q3 <- I_L` (bit rơi ra là `Q0`).

- **Nối dây cụ thể để thành Rotate:**
  - **Xoay phải (`Q0 -> Q1 -> Q2 -> Q3 -> Q0`):** nối **`I_R = Q3`** *(bit rời khỏi đầu phải `Q3` quay vòng về nạp vào đầu trái `Q0`)*.
  - **Xoay trái (`Q0 <- Q1 <- Q2 <- Q3 <- Q0`):** nối **`I_L = Q0`** *(bit rời khỏi đầu trái `Q0` quay vòng về nạp vào đầu phải `Q3`)*.

- **Bảng bit-by-bit minh họa (lấy mẫu không đối xứng `Q0 Q1 Q2 Q3 = 1 1 0 0` để thấy rõ chiều xoay):**

| Phép xoay | Nối dây vòng | Trước 1 cạnh `CLK` (`Q0 Q1 Q2 Q3`) | Quan hệ chuyển bit | Sau 1 cạnh `CLK` (`Q0+ Q1+ Q2+ Q3+`) |
| :--- | :---: | :---: | :--- | :---: |
| **Xoay phải** | `I_R = Q3` | `1  1  0  0` | `Q0+ = I_R = Q3 = 0`<br>`Q1+ = Q0 = 1`<br>`Q2+ = Q1 = 1`<br>`Q3+ = Q2 = 0` | **`0  1  1  0`** |
| **Xoay trái** | `I_L = Q0` | `1  1  0  0` | `Q0+ = Q1 = 1`<br>`Q1+ = Q2 = 0`<br>`Q2+ = Q3 = 0`<br>`Q3+ = I_L = Q0 = 1` | **`1  0  0  1`** |

- *Kiểm tra thêm:* nếu thực hiện xoay phải 4 nhịp liên tiếp trên `1100`: `1100 -> 0110 -> 0011 -> 1001 -> 1100` (quay về đúng giá trị ban đầu).

---

## Bài 7.8 ★ `[ĐỀ CÔ GIAO]` — Bộ đếm nhị phân chỉ đếm **(a) số CHẴN**, **(b) số LẺ**
- **Đề bài:** Thiết kế bộ đếm nhị phân `(a) 0, 2, 4, 6, 8...` và `(b) 1, 3, 5, 7, 9...`.
- **Cách làm tổng quát (không nhảy bước):** xét mẫu **3-bit (`Q2 Q1 Q0`)**, lập bảng chuyển trạng thái đầy đủ rồi suy ra phương trình `D-FF` (`D_i = Q_i+`).

### (a) Bộ đếm số chẵn (`0 -> 2 -> 4 -> 6 -> 0`)
- Các trạng thái lẻ (`1, 3, 5, 7`) không dùng -> điền `X` khi rút gọn bìa K.

| Hiện tại (`Q2 Q1 Q0`) | Thập phân | Kế tiếp (`Q2+ Q1+ Q0+`) | Thập phân | `D2` | `D1` | `D0` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0 0 0` | `0` | `0 1 0` | `2` | `0` | `1` | `0` |
| `0 1 0` | `2` | `1 0 0` | `4` | `1` | `0` | `0` |
| `1 0 0` | `4` | `1 1 0` | `6` | `1` | `1` | `0` |
| `1 1 0` | `6` | `0 0 0` | `0` | `0` | `0` | `0` |

- **Đọc trực tiếp phương trình từ bảng (với các trạng thái lẻ là `X`):**
  - `D0 = 0` *(mọi hàng đều bằng `0`)* -> `Q0` luôn giữ **`0`**.
  - `D1 = Q1'` *(khi `Q1=0` thì `D1=1`, khi `Q1=1` thì `D1=0`)*.
  - `D2 = Q2' Q1 + Q2 Q1' = Q2 ⊕ Q1`.
- **Nhận xét tổng quát cho `n` bit:** phương trình của `(Q_{n-1} ... Q1)` hoàn toàn giống **một bộ đếm nhị phân bình thường `(n-1)` bit**, còn `Q0` cố định bằng **`0`** (nối `D0 = 0` hoặc nối trực tiếp `Q0` xuống mass `0`, khởi tạo `00...00`).

### (b) Bộ đếm số lẻ (`1 -> 3 -> 5 -> 7 -> 1`)
- Các trạng thái chẵn (`0, 2, 4, 6`) không dùng -> điền `X` khi rút gọn bìa K.

| Hiện tại (`Q2 Q1 Q0`) | Thập phân | Kế tiếp (`Q2+ Q1+ Q0+`) | Thập phân | `D2` | `D1` | `D0` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0 0 1` | `1` | `0 1 1` | `3` | `0` | `1` | `1` |
| `0 1 1` | `3` | `1 0 1` | `5` | `1` | `0` | `1` |
| `1 0 1` | `5` | `1 1 1` | `7` | `1` | `1` | `1` |
| `1 1 1` | `7` | `0 0 1` | `1` | `0` | `0` | `1` |

- **Đọc trực tiếp phương trình từ bảng (với các trạng thái chẵn là `X`):**
  - `D0 = 1` *(mọi hàng đều bằng `1`)* -> `Q0` luôn giữ **`1`**.
  - `D1 = Q1'`.
  - `D2 = Q2' Q1 + Q2 Q1' = Q2 ⊕ Q1`.
- **Nhận xét tổng quát cho `n` bit:** giữ nguyên bộ đếm nhị phân `(n-1)` bit cho các bit cao **`(Q_{n-1} ... Q1)`**, còn `Q0` cố định bằng **`1`** (nối `D0 = 1` hoặc nối trực tiếp `Q0` lên nguồn `1`, khởi tạo `00...01`).

---

## Bài 7.9 — Mạch phát hiện khi bộ đếm 4-bit đạt giá trị `7, 14, 15, 0`
- **Đề bài:** Thiết kế mạch logic báo `1` khi bộ đếm 4-bit (`Q3 Q2 Q1 Q0`) bằng **(a) 7**, **(b) 14**, **(c) 15**, **(d) 0**.
- **Cách làm:** đổi giá trị thập phân sang nhị phân 4-bit (`Q3 Q2 Q1 Q0`), bit nào bằng `1` lấy biến thường `Q_i`, bit nào bằng `0` lấy biến đảo `Q_i'`, rồi ghép qua 1 cổng `AND` 4 ngõ vào:

| Câu | Số thập phân | Nhị phân 4-bit (`Q3 Q2 Q1 Q0`) | Biểu thức `AND` | Ghi chú cổng tương đương |
| :---: | :---: | :---: | :--- | :--- |
| **(a)** | `7` | `0 1 1 1` | `F = Q3' Q2 Q1 Q0` | 1 cổng `AND` 4 ngõ vào + 1 cổng `NOT` tại `Q3` |
| **(b)** | `14` | `1 1 1 0` | `F = Q3 Q2 Q1 Q0'` | 1 cổng `AND` 4 ngõ vào + 1 cổng `NOT` tại `Q0` |
| **(c)** | `15` | `1 1 1 1` | `F = Q3 Q2 Q1 Q0` | 1 cổng `AND` 4 ngõ vào (không cần `NOT`) |
| **(d)** | `0` | `0 0 0 0` | `F = Q3' Q2' Q1' Q0'` | Hoặc dùng 1 cổng `NOR(Q3, Q2, Q1, Q0)` |

---

## Bài 7.12 — Bộ đếm `1, 5, 9, 11, 13, 15, 1, 5...` *(D-FF)*
- **Đề bài:** Thiết kế bộ đếm 4-bit (`Q3 Q2 Q1 Q0`) lặp chu trình `1 -> 5 -> 9 -> 11 -> 13 -> 15 -> 1`.
- **Bảng chuyển trạng thái và đầu vào `D-FF` (`D_i = Q_i+`):**

| Hiện tại (`Q3 Q2 Q1 Q0`) | Kế tiếp (`Q+`) | `D3` | `D2` | `D1` | `D0` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `1` (`0001`) | `5` (`0101`) | `0` | `1` | `0` | `1` |
| `5` (`0101`) | `9` (`1001`) | `1` | `0` | `0` | `1` |
| `9` (`1001`) | `11` (`1011`) | `1` | `0` | `1` | `1` |
| `11` (`1011`) | `13` (`1101`) | `1` | `1` | `0` | `1` |
| `13` (`1101`) | `15` (`1111`) | `1` | `1` | `1` | `1` |
| `15` (`1111`) | `1` (`0001`) | `0` | `0` | `0` | `1` |

> **Lưu ý khi điền bìa K 4×4:** `10` trạng thái không dùng còn lại gồm **`0, 2, 3, 4, 6, 7, 8, 10, 12, 14`** đều điền dấu **`X` (don't care)** trên cả 4 bìa K của `D3, D2, D1, D0`.

- **Bìa K 4×4 khoanh màu & phương trình `D-FF` *(đã kiểm chứng khớp cả 6/6 trạng thái bằng Python!)*:**

![Bìa K 4x4 khoanh màu cho Gajski 7.12: D3, D2, D1, D0](../hinh/kmap_gajski_7_12.png)

- **`D3 = Q2 Q1' + Q3 Q2'`**
- **`D2 = Q3' Q2' + Q3 Q2' Q1 + Q3 Q2 Q1'`** *(dạng tương đương: `Q3' Q2' + Q3 (Q2 ⊕ Q1)`)*
- **`D1 = Q3 Q1'`**
- **`D0 = 1`** *(gom cả 16 ô vì cả 6 số đều lẻ nên `Q0` luôn bằng `1`)*

---

## Bài 7.13 — Bộ đếm bất đồng bộ (Ripple) `4-bit`
- **Đề bài:** Dựng bộ đếm Ripple 4-bit dùng **(a) D-FF**, **(b) JK-FF**.
- **Quy ước chọn cạnh:** dùng 4 Flip-Flop **tích cực cạnh xuống (`1 -> 0`)** để khi nối trực tiếp `Q_i` sang `CLK_{i+1}` thì mạch **đếm lên**. *(Nếu dùng FF tích cực cạnh lên `0 -> 1` thì nối `Q_i'` sang `CLK_{i+1}` để vẫn đếm lên!)*

- **Danh sách nối dây chi tiết cho từng Flip-Flop:**

| Tầng FF | Nguồn chân `CLK` | Câu (a) dùng `D-FF` | Câu (b) dùng `JK-FF` |
| :---: | :---: | :---: | :---: |
| **`FF0`** *(bit `Q0`)* | `CLK_chính` | `D0 = Q0'` | `J0 = 1, K0 = 1` |
| **`FF1`** *(bit `Q1`)* | `Q0` | `D1 = Q1'` | `J1 = 1, K1 = 1` |
| **`FF2`** *(bit `Q2`)* | `Q1` | `D2 = Q2'` | `J2 = 1, K2 = 1` |
| **`FF3`** *(bit `Q3`)* | `Q2` | `D3 = Q3'` | `J3 = 1, K3 = 1` |

- **Bảng diễn biến 5 nhịp đầu (thấy rõ hiệu ứng gợn sóng từ `FF0` lan dần sang `FF3`):**

| Nhịp xung `CLK_chính` | Trạng thái `Q3 Q2 Q1 Q0` | Giải thích lan truyền |
| :---: | :---: | :--- |
| Khởi tạo | `0 0 0 0` | Reset tất cả FF về `0` |
| Xung 1 *(cạnh xuống)* | **`0 0 0 1`** | `FF0` lật `0 -> 1` (không tạo cạnh xuống cho `FF1`) |
| Xung 2 *(cạnh xuống)* | **`0 0 1 0`** | `FF0` lật `1 -> 0` (tạo cạnh xuống cho `FF1`) -> `FF1` lật `0 -> 1` |
| Xung 3 *(cạnh xuống)* | **`0 0 1 1`** | `FF0` lật `0 -> 1` (không tạo cạnh xuống cho `FF1`) |
| Xung 4 *(cạnh xuống)* | **`0 1 0 0`** | `FF0` lật `1 -> 0` -> kéo `FF1` lật `1 -> 0` -> kéo `FF2` lật `0 -> 1` |

---

## Bài 7.14 ★ `[ĐỀ CÔ GIAO]` — Bộ đếm bất đồng bộ (Ripple) thập phân **`modulo-100`**
- **Đề bài:** Thiết kế bộ đếm **Ripple thập phân modulo `100`** (đếm `00 -> 99 -> 00`).

### Bước 1 — Dựng 1 tầng đếm BCD (`mod 10`, đếm `0..9`)
1. Khởi đầu từ bộ đếm **Ripple 4-bit** (`Q3 Q2 Q1 Q0`, `FF` kích cạnh xuống, nối dây như Bài 7.13).
2. Mạch bình thường sẽ đếm `0000` (`0`) tới `1001` (`9`), rồi sang **`1010` (`10`)**.
3. Số `10 = 1010` là **trạng thái đầu tiên có đồng thời `Q3 = 1` và `Q1 = 1`**. Do đó dùng đúng **1 cổng `NAND` 2 ngõ vào** nhận `(Q3, Q1)`:
   - Khi đang đếm `0..9`: đầu ra `NAND` luôn bằng `1` (không reset).
   - Vừa chạm `1010` (`Q3 = 1, Q1 = 1`): đầu ra `NAND` kéo xuống **`0`**, nối thẳng vào chân **`Reset'` bất đồng bộ tích cực mức thấp** của cả 4 FF -> xóa ngay cả tầng về **`0000`**.
4. Nhờ vậy tầng này lặp chính xác chu trình **`0 -> 1 -> 2 -> ... -> 9 -> 0`**.

### Bước 2 — Ghép 2 tầng BCD thành bộ đếm `mod 100` (`00..99`)
- **Tầng 1 (hàng đơn vị `BCD_units`: `Q3 Q2 Q1 Q0`):** chân `CLK` của `FF0` nhận xung **`CLK_chính`**.
- **Tầng 2 (hàng chục `BCD_tens`: `T3 T2 T1 T0`):** có cấu tạo **giống hệt tầng 1** (cũng có `NAND(T3, T1)` nối về `Reset'` của 4 FF hàng chục).
- **Dây nối giữa tầng 1 và tầng 2:** lấy ngõ ra **`Q3` của `BCD_units`** nối vào chân **`CLK` của `FF0` trong `BCD_tens`** *(nếu dùng FF kích cạnh lên thì lấy **`Q3'`**)*.
  - Lý do: khi hàng đơn vị đi qua `8 -> 9` thì `Q3 = 1`; khi vừa nhảy từ `9` về `0` (qua xung reset `1010 -> 0000`), `Q3` rơi **`1 -> 0`** đúng 1 lần -> tạo 1 cạnh xuống làm hàng chục tăng thêm `1`.
- **Kiểm tra chuyển mốc:** `08 -> 09 -> (chạm thoáng qua 1010, NAND kéo 0 reset hàng đơn vị về 0000, Q3 rơi 1 -> 0 kích hàng chục) -> 10 -> ... -> 99 -> 00`.

---

## Bài 7.15 ★ `[ĐỀ CÔ GIAO]` — Thiết kế **Register-file `8 × 4`** nhiều cổng *(1W/2R, 2W/1R, 2W/2R)*
- **Đề bài:** Thiết kế tập thanh ghi **`8` thanh ghi × `4` bit/thanh ghi** với: **(a) `1` Write + `2` Read ports**, **(b) `2` Write + `1` Read ports**, **(c) `2` Write + `2` Read ports**.
- **Bảng đối chiếu số lượng linh kiện và tín hiệu giao tiếp:**

| Cấu hình | Thanh ghi `4-bit` | Decoder ghi `3-to-8` | MUX chọn nguồn ghi | Cổng `OR` gộp `Load` | Cụm MUX đọc `8-to-1` (rộng `4-bit`) | Tín hiệu cổng Ghi | Tín hiệu cổng Đọc |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **(a) `1W + 2R`** | `8` thanh ghi (`R0..R7`) | **`1`** (enable `WE`) | `0` | `0` | **`2` cụm** *(tức `8` MUX `8-to-1` 1-bit)* | `WA[2:0]`, `WE`, `WD[3:0]` | `RA1[2:0]`, `RE1`, `RD1[3:0]`;<br>`RA2[2:0]`, `RE2`, `RD2[3:0]` |
| **(b) `2W + 1R`** | `8` thanh ghi (`R0..R7`) | **`2`** (enable `WE1`, `WE2`) | **`8` cụm `MUX 2-to-1`** (rộng `4-bit`) | **`8` cổng `OR`** (`Load_i = Load1_i OR Load2_i`) | **`1` cụm** *(tức `4` MUX `8-to-1` 1-bit)* | `WA1[2:0]`, `WE1`, `WD1[3:0]`;<br>`WA2[2:0]`, `WE2`, `WD2[3:0]` | `RA[2:0]`, `RE`, `RD[3:0]` |
| **(c) `2W + 2R`** | `8` thanh ghi (`R0..R7`) | **`2`** (enable `WE1`, `WE2`) | **`8` cụm `MUX 2-to-1`** (rộng `4-bit`) | **`8` cổng `OR`** (`Load_i = Load1_i OR Load2_i`) | **`2` cụm** *(tức `8` MUX `8-to-1` 1-bit)* | `WA1[2:0]`, `WE1`, `WD1[3:0]`;<br>`WA2[2:0]`, `WE2`, `WD2[3:0]` | `RA1[2:0]`, `RE1`, `RD1[3:0]`;<br>`RA2[2:0]`, `RE2`, `RD2[3:0]` |

- **Lưu ý quy ước ưu tiên cho `(b)` và `(c)`:** mỗi thanh ghi `R_i` có `MUX 2-to-1` chọn giữa `WD1` và `WD2`. Nếu hai cổng ghi cùng trỏ vào `1` thanh ghi (`Load1_i = Load2_i = 1`), phải chọn trước 1 cổng ưu tiên (ví dụ ưu tiên cổng 1: chân chọn `S = Load1_i`, khi `S = 1` lấy `WD1`, ngược lại lấy `WD2`). *(Với mỗi cổng đọc có chân cho phép `RE`, có thể nối `RE` vào ngõ cho phép buffer ba trạng thái hoặc vào chân `Enable` của cụm MUX).*

---

## Bài 7.16 ★ `[ĐỀ CÔ GIAO]` — Mở rộng bộ nhớ RAM *(đủ cả 4 câu!)*
- **Công thức chung:** từ chip `D_chip × W_chip` ghép thành `D_target × W_target`:
  - Số chip ngang (mở rộng độ rộng bit): `k_w = W_target / W_chip`
  - Số bank dọc (mở rộng số ô nhớ): `k_d = D_target / D_chip`
  - Tổng số chip: **`N = k_w × k_d`**
  - Số bit địa chỉ vào mỗi chip: `log2(D_chip)` | Số bit địa chỉ đưa vào Decoder chọn bank: **`log2(k_d)`**.

| Câu | Đề bài | `k_w` | `k_d` | Tổng chip | Đường địa chỉ chung vào chip | Decoder chọn `CS` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **(a)** | `256K×8` từ `256K×1` | `8` | `1` | **`8`** | `A[17:0]` (18 bit) | **Không cần** *(nối chung `CS`)* |
| **(b)** | `64K×32` từ `64K×8` | `4` | `1` | **`4`** | `A[15:0]` (16 bit) | **Không cần** *(nối chung `CS`)* |
| **(c)** | `1M×1` từ `256K×1` | `1` | `4` | **`4`** | `A[17:0]` (18 bit) | **`2-to-4`** nhận `A[19:18]` |
| **(d)** | `256K×8` từ `64K×8` | `1` | `4` | **`4`** | `A[15:0]` (16 bit) | **`2-to-4`** nhận `A[17:16]` |

### Ví dụ làm tay đầy đủ — Câu `(d)`: ghép `256K×8` từ chip `64K×8`
1. **Tính số chip ngang (mở rộng độ rộng dữ liệu):**
   - `k_w = W_target / W_chip = 8 / 8 = 1` *(không cần ghép ngang, mỗi bank chỉ gồm `1` chip).*
2. **Tính số bank dọc (mở rộng dung lượng từ):**
   - `k_d = D_target / D_chip = 256K / 64K = 4` bank.
3. **Tính tổng số chip cần dùng:**
   - `N = k_w × k_d = 1 × 4 = 4` chip (`Chip 0, Chip 1, Chip 2, Chip 3`).
4. **Tính số đường địa chỉ:**
   - Mỗi chip `64K = 64 × 1024 = 2^6 × 2^10 = 2^16` ô -> cần `log2(2^16) = 16` bit địa chỉ thấp **`A[15:0]`**, nối **song song** tới tất cả 4 chip.
   - Toàn mạch `256K = 256 × 1024 = 2^8 × 2^10 = 2^18` ô -> cần `log2(2^18) = 18` bit địa chỉ **`A[17:0]`**.
   - Số bit dư để chọn bank: `log2(k_d) = log2(4) = 2` bit cao **`A[17:16]`**.
5. **Nối Decoder và bus điều khiển:**
   - Dùng `1` bộ **Decoder `2-to-4`**: ngõ vào nhận **`A[17:16]`**, chân `Enable` nối tín hiệu `CS_tổng` (nếu có).
   - 4 ngõ ra `Y0, Y1, Y2, Y3` lần lượt nối vào `CS0, CS1, CS2, CS3` của 4 chip (tương ứng 4 vùng địa chỉ `00`, `01`, `10`, `11`).
   - Bus dữ liệu `D[7:0]` và tín hiệu `R/W'` nối **chung song song** cho cả 4 chip (tại mỗi thời điểm chỉ có đúng 1 chip được chọn nên không xung đột bus).

---

## Bài 7.17 & 7.18 — Sửa giới hạn đầy/rỗng của Stack và FIFO trên RAM `1K`

### Bài 7.17 — Stack dùng ĐỦ cả `1024` từ (`0..1023`)
- **Vấn đề bản cũ:** nếu chỉ dùng con trỏ 10-bit `Top` (`0..1023`) thì khi rỗng (`0` từ) và khi đầy (`1024` từ) `Top` đều quay về `0` -> không phân biệt được, buộc phải bỏ phí 1 ô (chỉ chứa được `1023` từ).
- **Cách sửa chuẩn:** thêm bộ đếm 11-bit **`Count`** (`0..1024`) theo dõi chính xác số phần tử đang có *(hoặc thêm 1 bit cờ `Empty`/`Full`)*:
  - Rỗng (`Empty`): **`Count == 0`**
  - Đầy (`Full`): **`Count == 1024`** *(chứa trọn đủ `1024` ô `0..1023`)*
  - `Push(x)`: nếu không `Full` -> ghi `RAM[Top] = x`, `Top = (Top + 1) mod 1024`, `Count = Count + 1`.
  - `Pop()`: nếu không `Empty` -> `Top = (Top - 1) mod 1024`, đọc `RAM[Top]`, `Count = Count - 1`.

- **Diễn biến minh họa 4 bước (`Push`/`Pop`):**

| Bước | Thao tác | `Top` sau thao tác | `Count` sau thao tác | `Empty` | `Full` | Ghi chú |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `0` | Khởi tạo | `0` | `0` | `1` | `0` | Stack rỗng |
| `1` | `Push(A)` | `1` | `1` | `0` | `0` | Ghi `A` vào `RAM[0]` |
| `2` | `Push(B)` | `2` | `2` | `0` | `0` | Ghi `B` vào `RAM[1]` |
| `3` | `Pop()` | `1` | `1` | `0` | `0` | Giảm `Top` về `1`, đọc `RAM[1] = B` |
| `4` | *(đến biên đầy)* `Push` ô cuối `RAM[1023]` | `0` | **`1024`** | `0` | **`1`** | `Top` vòng về `0` nhưng nhờ `Count == 1024` nên biết chắc là **ĐẦY** |

### Bài 7.18 — FIFO `1K` rỗng khi `Front == Back`, đầy khi lệch `1` ô
- **Quy tắc dùng 2 con trỏ `Front` (đầu đọc) và `Back` (đầu ghi):**
  - Rỗng (`Empty`): **`Front == Back`**
  - Đầy (`Full`): **`(Back + 1) mod 1024 == Front`** *(chừa trống đúng `1` ô phân cách để `Back` không đuổi kịp `Front`, chứa được `1023` phần tử thực tế)*
  - `Write(x)`: nếu không `Full` -> ghi `RAM[Back] = x`, `Back = (Back + 1) mod 1024`.
  - `Read()`: nếu không `Empty` -> đọc `RAM[Front]`, `Front = (Front + 1) mod 1024`.

- **Diễn biến minh họa 4 bước (`Write`/`Read`):**

| Bước | Thao tác | `Front` | `Back` | `Empty` | `Full` | Ghi chú |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `0` | Khởi tạo | `0` | `0` | **`1`** | `0` | `Front == Back` -> FIFO rỗng |
| `1` | `Write(A)` | `0` | `1` | `0` | `0` | Ghi `A` vào `RAM[0]` |
| `2` | `Write(B)` | `0` | `2` | `0` | `0` | Ghi `B` vào `RAM[1]` |
| `3` | `Read()` | `1` | `2` | `0` | `0` | Đọc `RAM[0] = A`, giải phóng ô `0` |
| `4` | *(đến biên đầy)* `Write` tiếp tới ô `RAM[1023]` | `1` | `0` | `0` | **`1`** | `(Back + 1) mod 1024 = (0 + 1) mod 1024 = 1 == Front` -> chừa trống `RAM[0]`, chứa đủ `1023` ô `RAM[1..1023]` |

---

## Bài 7.19 ★ `[ĐỀ CÔ GIAO]` — Thiết kế **Datapath đơn giản** tính 3 biểu thức tổng `∑`
- **Đề bài:** Thiết kế Datapath đơn giản có thể tính lần lượt 3 biểu thức:
  - **(a)** `S = ∑(i=1..n) (a_i * x_i)` *(tích vô hướng)*
  - **(b)** `S = ∑(i=1..n) (a_i * x_i + b_i)` *(tích vô hướng + cộng hệ số)*
  - **(c)** `S = ∑(i=1..n) (x_i * x_i + x_i + c_i)` *(đa thức bậc 2 cộng dồn)*

### (a) `S = ∑(i=1..n) (a_i * x_i)`
- **Các khối Datapath cần có:**
  - Thanh ghi đầu vào `A` (chứa `a_i`), `X` (chứa `x_i`)
  - Thanh ghi tạm `T` (tùy chọn, để tách nhịp nhân và nhịp cộng) và thanh ghi tích lũy `ACC` (chứa tổng `S`)
  - `1` bộ nhân `MUL`, `1` bộ cộng `ADD`
  - Bộ đếm chỉ số `i` + bộ so sánh `i <= n`

| Trạng thái | Phép chuyển thanh ghi (RTL) | Giải thích |
| :---: | :--- | :--- |
| **`s0`** | `ACC <- 0`, `i <- 1` | Khởi tạo tổng bằng `0` và chỉ số vòng lặp |
| **`s1`** | `A <- a_i`, `X <- x_i` | Nạp cặp phần tử thứ `i` từ bộ nhớ/ngoài |
| **`s2`** | `T <- A * X` | Nhân `a_i * x_i` bằng bộ `MUL` |
| **`s3`** | `ACC <- ACC + T`, `i <- i + 1` | Cộng dồn vào `ACC` bằng bộ `ADD` và tăng `i`; nếu `i <= n` quay lại `s1`, ngược lại sang `s4` |
| **`s4`** | `Out <- ACC` *(Done)* | Xuất kết quả `S` |

### (b) `S = ∑(i=1..n) (a_i * x_i + b_i)`
- **Các khối Datapath cần có (tái sử dụng `1` bộ `ADD` bằng `MUX`):**
  - Thanh ghi đầu vào `A` (`a_i`), `X` (`x_i`), `B` (`b_i`)
  - Thanh ghi tạm `T`, thanh ghi tích lũy `ACC`
  - `1` bộ nhân `MUL`, `1` bộ cộng `ADD`, `1` bộ **`MUX 2-to-1`** đặt ở một ngõ vào của `ADD` (chọn giữa `B` và `ACC`)
  - Bộ đếm chỉ số `i` + bộ so sánh `i <= n`

| Trạng thái | Phép chuyển thanh ghi (RTL) | Giải thích |
| :---: | :--- | :--- |
| **`s0`** | `ACC <- 0`, `i <- 1` | Khởi tạo tổng và chỉ số |
| **`s1`** | `A <- a_i`, `X <- x_i`, `B <- b_i` | Nạp đủ 3 toán hạng thứ `i` |
| **`s2`** | `T <- A * X` | Tính tích `a_i * x_i` bằng `MUL` |
| **`s3`** | `T <- T + B` | `MUX` chọn `B` -> dùng `ADD` tính `a_i * x_i + b_i` |
| **`s4`** | `ACC <- ACC + T`, `i <- i + 1` | `MUX` chọn `ACC` -> cộng dồn vào `ACC`; nếu `i <= n` quay lại `s1`, ngược lại sang `s5` |
| **`s5`** | `Out <- ACC` *(Done)* | Xuất kết quả `S` |

### (c) `S = ∑(i=1..n) (x_i * x_i + x_i + c_i)` *(cách làm thẳng trực tiếp, không dùng mẹo)*
- **Các khối Datapath cần có:**
  - Thanh ghi đầu vào `X` (`x_i`), `C` (`c_i`)
  - Thanh ghi tạm `T` (giữ kết quả trung gian từng nhịp), thanh ghi tích lũy `ACC`
  - `1` bộ nhân `MUL` (cả 2 ngõ vào nối `X` để tính `x_i * x_i`), `1` bộ cộng `ADD`
  - `2` bộ `MUX` ở 2 ngõ vào của `ADD`: ngõ vào 1 chọn giữa `T` và `ACC`; ngõ vào 2 chọn giữa `X`, `C` và `T`
  - Bộ đếm chỉ số `i` + bộ so sánh `i <= n`

| Trạng thái | Phép chuyển thanh ghi (RTL) | Giải thích |
| :---: | :--- | :--- |
| **`s0`** | `ACC <- 0`, `i <- 1` | Khởi tạo tổng và chỉ số |
| **`s1`** | `X <- x_i`, `C <- c_i` | Nạp `x_i` và `c_i` |
| **`s2`** | `T <- X * X` | Tính trực tiếp `x_i * x_i` bằng bộ `MUL` |
| **`s3`** | `T <- T + X` | `MUX` chọn `(T, X)` -> dùng `ADD` tính `x_i * x_i + x_i` |
| **`s4`** | `T <- T + C` | `MUX` chọn `(T, C)` -> dùng `ADD` tính `x_i * x_i + x_i + c_i` |
| **`s5`** | `ACC <- ACC + T`, `i <- i + 1` | `MUX` chọn `(ACC, T)` -> cộng dồn vào `ACC`; nếu `i <= n` quay lại `s1`, ngược lại sang `s6` |
| **`s6`** | `Out <- ACC` *(Done)* | Xuất kết quả `S` |

- *Ghi chú tối ưu (không bắt buộc):* nếu muốn tiết kiệm `1` nhịp xung mỗi vòng lặp, có thể biến đổi `x_i * x_i + x_i + c_i = x_i * (x_i + 1) + c_i` rồi tính `T <- X + 1`, `T <- X * T`, `T <- T + C` trước khi cộng dồn vào `ACC`. Khi thi tự luận cứ viết cách thẳng ở trên là dễ kiểm tra và ít nhầm nhất.

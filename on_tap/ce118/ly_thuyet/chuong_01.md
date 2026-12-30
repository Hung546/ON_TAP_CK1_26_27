# Chương 1: Mạch tuần tự nâng cao (Sequential Logic – Advanced)

> **Nguồn slide:** `Chapter01_Sequential Logic-advanced .pdf` (66 trang, mã môn trong slide: `CE_118`).  
> **Người mới bắt đầu?** Xem trước [00. Nhập môn CE118 từ con số 0](00_nhap_mon_ce118.html) (~5 phút) để nắm hết ký hiệu trước khi học chi tiết chương này.  
> **Lưu ý:** Slide CE118 bắt đầu từ mạch tuần tự nâng cao (p2–p3); đại số Boole và bìa Karnaugh (K-map) là kiến thức nền và được minh họa từng bước ngay trong ví dụ rút gọn ở mục 4.

---

## 0. Hiểu từ con số 0 *(cho người mới chưa biết gì)*

- **Mạch tuần tự khác gì mạch thường?** Mạch thường *(cổng AND/OR)* **không có trí nhớ** — đổi đầu vào là đầu ra đổi liền. Mạch tuần tự có thêm **ô nhớ `1` bit (`Latch` / `Flip-Flop`)** nên nhớ được quá khứ.
- **Flip-Flop (`FF`)** giống máy ảnh chụp đúng 1 khoảnh khắc (`CLK` nhảy `0 → 1`); **Latch** giống cửa sổ mở suốt lúc `CLK = 1` nên dễ dính nhiễu.

![Hiểu Latch, Flip-Flop, t_su và t_h bằng ví dụ đời thường](../hinh/beginner_c01_latch_vs_ff.png)

- **FSM (Máy trạng thái hữu hạn)** chỉ là bảng luật cho biết *"đang ở trạng thái nào + gặp đầu vào gì → nhảy sang trạng thái nào và xuất kết quả gì"*. Vì trong slide có nhiều kiểu viết tắt (`S0 (00) / Y=0`, `Cnt=1 / Y=1`, `CD=0X`, `Q+`, `C'`), hãy nhìn bảng giải mã này trước khi đọc mục 3.3:

![Cách đọc mọi kiểu viết FSM: Moore, Mealy, bảng trạng thái và ký hiệu viết tắt](../hinh/beginner_c01_fsm_notations.png)

---

## 1. Mục tiêu chương
- Phân biệt mạch tổ hợp và mạch tuần tự; phân biệt **Latch** (nhạy mức) và **Flip-Flop** (nhạy cạnh / master-slave), cùng các thông số định thời `t_su`, `t_h`, `t_pd`. (p6–p20)
- Thực hiện đúng quy trình **phân tích mạch tuần tự** (từ sơ đồ logic → phương trình kích thích → bảng trạng thái → giản đồ trạng thái). (p22–p26)
- Mô hình hóa hệ thống bằng **Máy trạng thái hữu hạn (FSM)** kiểu **Moore** và **Mealy**. (p27–p34)
- Thực hiện đúng quy trình **tổng hợp mạch tuần tự**: thu nhận FSM → rút gọn trạng thái (**Implication Table**) → mã hóa trạng thái (**minimum-bit-change, prioritized adjacency, one-hot**) → chọn Flip-Flop (`D, SR, JK, T`) → rút gọn K-map & đánh giá cost/delay/timing. (p36–p65)

---

## 2. Kiến thức trọng tâm (★ Dễ thi)

| Chủ đề | Mức độ | Căn cứ từ slide |
| :--- | :---: | :--- |
| **★ Latch vs Flip-Flop & timing (`t_su`, `t_h`)** | Rất cao | Chiếm 15 trang (p6–p20); nền tảng tránh lỗi shifting |
| **★ Phân tích & mô hình FSM Moore vs Mealy** | Rất cao | p22–p34; câu hỏi chuẩn về phương trình ngõ ra `h: S→O` hay `h: S×I→O` |
| **★ Rút gọn trạng thái bằng Implication Table** | Rất cao | p40–p44; dạng bài tự luận/trắc nghiệm tính số trạng thái tối thiểu |
| **★ Mã hóa trạng thái (3 heuristic) & so sánh cost/delay** | Cao | p45–p57; ví dụ Modulo-3 up/down so sánh trực tiếp Encoding A/B/C |
| **★ Chọn loại Flip-Flop (bảng kích thích D/SR/JK/T)** | Rất cao | p58–p63; câu hỏi biến đổi phương trình kích thích cho từng loại FF |
| **Tối ưu hóa & giản đồ thời gian (timing diagram)** | Trung bình | p64–p65 |

---

## 3. Cơ chế và phương pháp

### 3.1. Tín hiệu xung nhịp, Latch và Flip-Flop (p6–p20)
- **Mạch tuần tự (Sequential circuit):** chứa phần tử nhớ; ngõ ra phụ thuộc vào đầu vào hiện tại và/hoặc trạng thái lưu trong phần tử nhớ. Gồm hai loại: **bất đồng bộ (asynchronous)** (đổi trạng thái theo đầu vào) và **đồng bộ (synchronous)** (đổi trạng thái tại thời điểm cố định do `CLK` quy định). (p6)
- **Thông số tín hiệu `CLK` (p7):**
  - Chu kỳ xung nhịp `T` (clock period): thời gian giữa hai cạnh cùng hướng liên tiếp.
  - Tần số `f = 1 / T` (MHz hoặc GHz).
  - Độ rộng xung `t_w` (clock width): khoảng thời gian `CLK = 1`.
  - Hệ số chu kỳ (duty cycle) = `t_w / T`.
- **Latch (nhạy mức — level-sensitive, p8–p11):**
  - **SR-Latch (NOR, p8):** mức tích cực cao (`S=1, R=0` → Set `Q=1`; `S=0, R=1` → Reset `Q=0`; `S=0, R=0` → Giữ; `S=1, R=1` → Cấm).
  - **SR-Latch (NAND, p9):** mức tích cực thấp.
  - **Gated SR-Latch (p10) & Gated D-Latch (p11):** có tín hiệu cho phép `C`; khi `C = 1`, ngõ ra `Q` *trong suốt* theo `D`.
  - **Thời gian thiết lập (`t_su`, setup time):** thời gian tối thiểu đầu vào phải ổn định *trước* cạnh tắt `C` (hoặc cạnh lấy mẫu `CLK`).
  - **Thời gian giữ (`t_h`, hold time):** thời gian tối thiểu đầu vào phải ổn định *sau* cạnh lấy mẫu.
- **Flip-Flop (FF, nhạy cạnh / MS, p12–p16):**
  - Khắc phục lỗi dịch sai (*erroneous shifting*) do latch trong suốt suốt độ rộng xung `CLK` khi trễ `t_PLH ≠ t_PHL` (ví dụ p13: `t_PLH = 4.0 ns`, `t_PHL = 3.0 ns`).
  - Hai kiểu chính: **Master-Slave (MS)** (p14–p15) và **Edge-Triggered (ET)** (p16).
  - **Đầu vào bất đồng bộ (p19–p20):** `Set`/`Preset` và `Reset`/`Clear` ghi đè trạng thái FF ngay lập tức, không chờ cạnh `CLK`.

![So sánh Gated D-Latch và Positive Edge-Triggered D-FF](../hinh/c01_latch_ff_timing.png)

*Cách đọc hình:* Trong khoảng `CLK = 1` (tô vàng), Gated D-Latch thay đổi ngay theo nhiễu trên `D`, còn Positive Edge-Triggered D-FF chỉ lấy mẫu `D` đúng tại các cạnh lên `↑` (đường nét đứt). Vùng xanh/đỏ quanh `t = 9` minh họa cửa sổ `t_su` và `t_h`.

#### Bảng đặc trưng và bảng kích thích 4 loại Flip-Flop (p17–p18, p59)

| Loại FF | Phương trình đặc trưng `Q(t+1)` | `0 → 0` | `0 → 1` | `1 → 0` | `1 → 1` | Đặc điểm chọn FF (p58) |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **D** | `Q+ = D` | `D = 0` | `D = 1` | `D = 0` | `D = 1` | 1 dây nối/FF, dễ thiết kế |
| **T** | `Q+ = T ⊕ Q` | `T = 0` | `T = 1` | `T = 1` | `T = 0` | 1 dây nối/FF, rất hợp mạch đếm |
| **SR** | `Q+ = S + R'Q` (`SR = 0`) | `S=0, R=X` | `S=1, R=0` | `S=0, R=1` | `S=X, R=0` | Logic đầu vào gọn nhưng cần 2 dây/FF |
| **JK** | `Q+ = JQ' + K'Q` | `J=0, K=X` | `J=1, K=X` | `J=X, K=1` | `J=X, K=0` | Đạt cost/delay nhỏ nhất thường gặp, 2 dây/FF |

---

### 3.2. Quy trình phân tích mạch tuần tự (p22–p26)
1. **Bước 1 — Viết phương trình kích thích (excitation equations):** xác định biểu thức Boole đầu vào mỗi FF từ sơ đồ logic.
2. **Bước 2 — Viết phương trình trạng thái kế tiếp (next-state equations):** thay phương trình kích thích vào phương trình đặc trưng của loại FF tương ứng (với D-FF thì `Q_next = D`).
3. **Bước 3 — Viết phương trình ngõ ra (output equations):** biểu diễn ngõ ra theo trạng thái hiện tại (Moore) hoặc trạng thái + đầu vào (Mealy).
4. **Bước 4 — Lập bảng chuyển trạng thái (next-state table) và vẽ giản đồ trạng thái (state diagram):** liệt kê toàn bộ tổ hợp `(Trạng thái hiện tại, Đầu vào)` → `(Trạng thái kế tiếp, Ngõ ra)`.
5. **Bước 5 — Vẽ giản đồ xung (timing diagram) & kết luận chức năng mạch.**

---

### 3.3. Mô hình FSM: Moore và Mealy (p27–p34)
FSM được định nghĩa bởi bộ 5 phần tử: `⟨S, I, O, f, h⟩` (p27):
- `S = Q1 × Q2 × … × Qm`: tập trạng thái (`2^m` tổ hợp tối đa với `m` FF).
- `I = A1 × A2 × … × Ak`: tập đầu vào.
- `O = Y1 × Y2 × … × Yn`: tập ngõ ra.
- `f : S × I → S`: hàm trạng thái kế tiếp.
- `h`: hàm ngõ ra:
  - **Moore-type:** `h : S → O` — ngõ ra *chỉ* phụ thuộc trạng thái hiện tại (ổn định hơn, ghi `Tên / Ngõ ra` bên trong vòng tròn trạng thái).
  - **Mealy-type:** `h : S × I → O` — ngõ ra phụ thuộc trạng thái hiện tại *và* đầu vào (phản ứng nhanh hơn, thường ít trạng thái hơn, ghi `Đầu vào / Ngõ ra` trên cung chuyển).

![So sánh đồ thị trạng thái FSM Moore và Mealy](../hinh/c01_fsm_moore_mealy.png)

*Cách đọc hình:* Với cùng bộ đếm Modulo-4, máy Moore phát `Y = 1` ở trạng thái `S3` (`Y = Q0·Q1`, p28–29), còn máy Mealy chỉ phát `Y = 1` trên cạnh rời `S3` khi `Cnt = 1` (`Y = Q0·Q1·Cnt`, p30–31).

---

### 3.4. Quy trình tổng hợp mạch tuần tự (p36–p65)
1. **Bước 1 — Thu nhận FSM (FSM capture):** từ đặc tả bằng lời vẽ state diagram / lập state table.
2. **Bước 2 — Rút gọn trạng thái (State minimization, p40–p44):** gộp các trạng thái tương đương bằng **Implication Table** để giảm số trạng thái và có thể giảm số FF.
   - Hai trạng thái `s_j, s_k` **tương đương** khi thỏa đồng thời: (1) cùng ngõ ra với mọi đầu vào `i`: `h(s_j, i) = h(s_k, i)`; (2) có trạng thái kế tiếp tương đương với mọi đầu vào `i`: `f(s_j, i) ≡ f(s_k, i)`.
3. **Bước 3 — Mã hóa trạng thái (State encoding, p45–p57):** với `n` trạng thái có hơn `n!` cách mã hóa (vd `4! = 24`), không thể duyệt hết nên dùng 3 heuristic:
   - **Minimum-bit-change:** gán mã sao cho tổng số bit thay đổi trên tất cả các cung chuyển là nhỏ nhất (p46).
   - **Prioritized adjacency (p47–p48):** gán mã kề nhau (khoảng cách Hamming = 1) theo 3 mức ưu tiên: (1) các trạng thái có *cùng trạng thái kế tiếp* với cùng đầu vào; (2) các *trạng thái kế tiếp của cùng một trạng thái*; (3) các trạng thái có *cùng ngõ ra* với cùng đầu vào.
   - **One-hot (Hot-one, p49):** mỗi trạng thái dùng 1 FF riêng (chỉ 1 bit bằng `1`). Tổ hợp logic đơn giản, nhanh nhưng tốn FF khi `n` lớn.
4. **Bước 4 — Chọn phần tử nhớ (FF selection, p58–p63):** lập bảng kích thích cho từng loại FF (`D, SR, JK, T`), rút gọn K-map để so sánh cost/delay.
5. **Bước 5 — Tối ưu hóa logic & kiểm tra thời gian (Optimization & timing, p64–p65):** triển khai mạng 2 mức NAND/NOR và vẽ timing diagram kiểm tra độ trễ tới hạn.

---

## 4. Ví dụ giải từng bước

### Ví dụ 1: Rút gọn FSM 6 trạng thái bằng Implication Table (p44)
Cho bảng chuyển trạng thái FSM 6 trạng thái `{u0, u1, u2, d0, d1, d2}` với 2 đầu vào `C, D`:

| Hiện tại | `CD = 0X` | `CD = 10` | `CD = 11` |
| :---: | :---: | :---: | :---: |
| `u0` | `u0 / 0` | `u1 / 0` | `d2 / 1` |
| `u1` | `u0 / 0` | `u2 / 0` | `d0 / 0` |
| `u2` | `u2 / 0` | `u0 / 1` | `d1 / 0` |
| `d0` | `d0 / 0` | `u1 / 0` | `d2 / 1` |
| `d1` | `d2 / 0` | `u2 / 0` | `d0 / 0` |
| `d2` | `d2 / 0` | `u0 / 1` | `d1 / 0` |

**Các bước giải:**
1. **Lập bảng tam giác dưới:** hàng `u1..d2`, cột `u0..d1`.
2. **Vòng 1 — Loại cặp khác ngõ ra (đánh `X`):**
   - `u0, d0` cùng output `(0, 0, 1)`; `u1, d1` cùng output `(0, 0, 0)`; `u2, d2` cùng output `(0, 1, 0)`. Mọi cặp khác nhóm đều bị gạch `X`.
3. **Vòng 2 — Ghi cặp trạng thái kế tiếp kéo theo (implication):**
   - Ô `(u0, d0)`: xét `CD=0X` → `(u0, d0)` (chính nó); `CD=10` → `(u1, u1)`; `CD=11` → `(d2, d2)` → **luôn khớp**.
   - Ô `(u2, d2)`: xét `CD=0X` → `(u2, d2)` (chính nó); `CD=10` → `(u0, u0)`; `CD=11` → `(d1, d1)` → **luôn khớp**.
   - Ô `(u1, d1)`: xét `CD=0X` → `(u0, d2)`; `CD=10` → `(u2, u2)`; `CD=11` → `(d0, d0)`. Ghi cặp kéo theo `⟨u0, d2⟩`.
4. **Vòng 3 — Lan truyền dấu `X`:** vì ô `(u0, d2)` đã bị đánh `X`, gạch `X` luôn ô `(u1, d1)`. Không còn thay đổi → dừng.
5. **Kết luận:** còn lại 4 lớp tương đương: `⟨u0, d0⟩`, `⟨u1⟩`, `⟨d1⟩`, `⟨u2, d2⟩` (giảm từ 6 xuống 4 trạng thái).

![Implication Table rút gọn FSM 6 trạng thái còn 4](../hinh/c01_implication_table.png)

*Cách đọc hình:* Các ô xanh là cặp tương đương giữ lại; ô vàng chứa cặp phụ thuộc `⟨u0, d2⟩` bị loại ở vòng lan truyền do ô `(u0, d2)` có dấu `X` đỏ.

---

### Ví dụ 2: So sánh Encoding A/B/C & chọn FF cho bộ đếm Modulo-3 Up/Down (p50–p63)
Bộ đếm Modulo-3 gồm 3 trạng thái `S0, S1, S2`; `C=0` giữ nguyên, `C=1, D=0` đếm lên (`Y=1` khi `S2→S0`), `C=1, D=1` đếm xuống (`Y=1` khi `S0→S2`).

| Encoding | `S0` | `S1` | `S2` | Phương trình tiêu biểu (p52–p57) | Total Cost | Max Input Delay | Max Output Delay |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **A — Minimum-bit-change** | `00` | `01` | `10` | `Q1+ = Q1C' + Q0CD' + Q1'Q0'CD`<br>`Q0+ = Q0C' + Q1CD + Q1'Q0'CD'`<br>`Y = Q1CD' + Q1'Q0'CD` | 66 | 4.0 ns | 3.6 ns |
| **B — Prioritized adjacency** | `01` | `00` | `10` | `Q1+ = Q1C' + Q0CD + Q1'Q0'C'D'` *(theo slide p54–55)*<br>`Q0+ = Q0C' + Q1CD' + Q1'Q0'CD`<br>`Y = Q0CD + Q1CD'` | **64** | 4.0 ns | **3.2 ns** |
| **C — One-hot (3 FF)** | `001` | `010` | `100` | `Q2+ = Q2C' + Q0CD + Q1CD'`<br>`Y = Q0CD + Q2CD'` | 82 | **3.6 ns** | **3.2 ns** |

![Bìa Karnaugh rút gọn bộ đếm Modulo-3 Up/Down — Encoding A](../hinh/c01_kmap_mod3.png)

*Cách đọc hình:* Trạng thái `Q1Q0 = 11` không dùng nên điền don't care `X` để gom nhóm lớn hơn trên bìa 4 biến (`Q1Q0` theo mã Gray hàng, `CD` theo mã Gray cột):
- `Q1(next)`: nhóm xanh dương `(10, 00–01)` → `Q1C'`; nhóm xanh lá `(01–11, 10)` → `Q0CD'`; ô đỏ `(00, 11)` → `Q1'Q0'CD`.
- `Q0(next)`: nhóm xanh dương `(01–11, 00–01)` → `Q0C'`; nhóm xanh lá `(11–10, 11)` → `Q1CD`; ô đỏ `(00, 10)` → `Q1'Q0'CD'`.
- `Y`: nhóm xanh dương `(11–10, 10)` → `Q1CD'`; ô đỏ `(00, 11)` → `Q1'Q0'CD`.

**Lưu ý nhỏ trong slide gốc (đã đối chiếu):** ở slide p54–55 cho Encoding B, biểu thức `Q1(next)` ghi `Q1'Q0'C'D'` — kiểm tra bảng trạng thái `S1(00)` khi `CD=0X` thì giữ `S1(00)` nên `Q1(next)` phải bằng `0` ở `CD=00`; hạng tử đúng theo bảng là `Q1'Q0'CD'` (khi `S1` đếm lên sang `S2(10)`). Tương tự ở p61 & p64, `J0` có chỗ gõ nhầm lặp `Q1D'` hai lần thay vì `Q1D + Q1'D'`.

**So sánh chọn Flip-Flop trên Encoding A (p60–p63):**

| Loại FF | Phương trình kích thích (p60–p63) | Cost (FF logic) | Max Delay |
| :---: | :--- | :---: | :---: |
| **D** | `D1 = Q1C' + Q0CD' + Q1'Q0'CD`, `D0 = Q0C' + Q1CD + Q1'Q0'CD'` | 24 + 24 = 48 | 4.0 ns |
| **T** | `T1 = Q1C + Q0'CD + Q0CD'`, `T0 = Q0C + Q1CD + Q1'CD'` | 22 + 22 = 44 | 3.6 ns |
| **SR** | `S1 = Q0CD' + Q1'Q0'CD`, `R1 = Q1C`; `S0 = Q1CD + Q1'Q0'CD'`, `R0 = Q0C` | 18+4+18+4 = 44 | 3.6 ns |
| **JK** | `J1 = Q0CD' + Q0'CD = (C' + Q0D + Q0'D')'`, `K1 = C`; `J0 = Q1CD + Q1'CD'`, `K0 = C` | **12+0+12+0 = 24** | **2.4 ns** |

→ **JK-FF** cho cost và delay nhỏ nhất trong ví dụ này vì các cột chuyển `1→0` và `1→1` đều nhận don't care `X` giúp rút gọn `K1 = K0 = C`.

---

## 5. Lỗi hay nhầm
1. **Nhầm Latch với Flip-Flop:** Latch *nhạy mức* (trong suốt suốt thời gian `CLK = 1`), còn Flip-Flop chỉ *lấy mẫu tại cạnh* `CLK`.
2. **Nhầm Moore và Mealy:** Moore `h: S → O` (ngõ ra không đổi ngay khi đầu vào đổi giữa chu kỳ), Mealy `h: S × I → O` (ngõ ra đổi ngay theo đầu vào).
3. **Dừng Implication Table quá sớm:** phải lặp bước lan truyền dấu `X` cho đến khi không còn ô nào bị gạch thêm; bỏ sót lan truyền sẽ gộp nhầm hai trạng thái không tương đương.
4. **Quên trạng thái không dùng (unused state) là `X` trên K-map:** nếu không khai thác `X`, phương trình kích thích sẽ dài và tốn cổng hơn.
5. **Đọc sai thứ tự hàng/cột mã Gray trên K-map:** thứ tự luôn là `00, 01, 11, 10` (không phải `00, 01, 10, 11`).

---

## 6. Tóm tắt công thức
- Tần số & chu kỳ xung nhịp: `f = 1 / T`; `Duty cycle = t_w / T`. (p7)
- Số trạng thái tối đa với `m` Flip-Flop: `N_max = 2^m` (One-hot cần `n` FF cho `n` trạng thái). (p27, p49)
- Mô hình FSM: `⟨S, I, O, f, h⟩`, với `f: S × I → S`, Moore `h: S → O`, Mealy `h: S × I → O`. (p27)
- Phương trình đặc trưng: `D: Q+ = D` | `T: Q+ = T ⊕ Q` | `SR: Q+ = S + R'Q (SR=0)` | `JK: Q+ = JQ' + K'Q`. (p17–p18, p59)
- Số cách mã hóa `n` trạng thái phân biệt: tối thiểu `n!` (p45).
- Chi phí/trễ chuẩn so sánh Encoding A/B/C: xem bảng mục 4 (p53, p55, p57).

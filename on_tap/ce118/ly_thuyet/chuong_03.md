# Chương 3: Đặc tả và thiết kế mức chuyển thanh ghi (Register Transfer Design)

> **Nguồn slide:** `Chapter03_RegisterTransferDesign_Part1.pdf` (21 trang), `Part2.pdf` (36 trang), `Part3.pdf` (25 trang).  
> **Người mới bắt đầu?** Xem [00. Nhập môn CE118 từ con số 0](00_nhap_mon_ce118.html) | Mô hình FSM xem [Chương 1](chuong_01.html#3-3-mo-hinh-fsm-moore-va-mealy) | Datapath/Controller xem [Chương 2](chuong_02.html#3-5-datapath-va-controller-vi-du-one-s-counter).

---

## 0. Hiểu từ con số 0 *(cho người mới)*

- **Biểu đồ `ASM`** chỉ là **lưu đồ code** dành cho mạch phần cứng (với đúng 3 hình: chữ nhật, thoi, bo tròn).
- **`Left-Edge` (chia sẻ thanh ghi)** chỉ là **bài toán xếp lịch mượn phòng học**: biến nào không "sống" trùng giờ nhau thì nhét chung vào 1 thanh ghi để tiết kiệm mạch!

![Hiểu 3 hình của biểu đồ ASM và thuật toán Left-Edge](../hinh/beginner_c03_asm_left_edge.png)

---

## 1. Mục tiêu chương
- Mô hình hóa hệ thống bằng **FSMD** (Finite State Machine with Datapath) và biểu diễn bằng **bảng state-action** cũng như **biểu đồ ASM** (đúng 2 quy tắc ASM). (P1 p7–p21)
- Thực hiện tối ưu phần cứng theo bài toán **xấp xỉ căn bậc hai (SRA)**:
  - **Chia sẻ thanh ghi (Register sharing):** thuật toán **Left-edge** và **Graph-partitioning** trên **Compatibility Graph**. (P2 p8–p17)
  - **Chia sẻ khối chức năng (Functional-unit sharing)** và **chia sẻ bus (Bus sharing)**. (P2 p18–p36)
- Phân biệt và áp dụng **Chaining**, **Multicycling** và 3 mức **Pipelining** (Unit, Control, Datapath). (P3 p3–p15)
- Thực hiện **lập lịch (Scheduling)** đồ thị luồng dữ liệu: **ASAP**, **ALAP**, **List scheduling**, **Resource-Constrained (RC)** và **Time-Constrained (TC)**. (P3 p16–p24)

---

## 2. Kiến thức trọng tâm (★ Dễ thi)

| Chủ đề | Mức độ | Căn cứ từ slide |
| :--- | :---: | :--- |
| **★ Biểu đồ ASM (3 ký hiệu, 2 quy tắc) & State-action table** | Rất cao | P1 p12–p21; so sánh State-based (Moore) vs Input-based (Mealy) |
| **★ Thuật toán Left-edge (Lifetime biến & số thanh ghi tối thiểu)** | Rất cao | P2 p8–p11; bài toán kinh điển SRA |
| **★ Compatibility Graph & Graph-partitioning (Register/FU/Bus)** | Rất cao | P2 p13–p34; chú ý ý nghĩa cạnh nét đứt vs nét liền và trọng số `s/d` |
| **Chaining vs Multicycling vs Pipelining** | Cao | P3 p3–p15 |
| **★ Scheduling: ASAP, ALAP, Mobility, RC & TC** | Rất cao | P3 p16–p24; tính độ linh động `mobility = ALAP − ASAP` |

---

## 3. Cơ chế và phương pháp

### 3.1. Mô hình FSMD và biểu đồ ASM (P1 p7–p21)
- **FSMD (P1 p7–p8):** mở rộng FSM bằng tập biến datapath `V = V1 × … × Vq`, tách `I = I_C × I_D`, `O = O_C × O_D` và bổ sung tập tín hiệu trạng thái `STAT` (quan hệ/biểu thức trên biến, vd `Data ≠ 0`):
  - `f_C : S × I_C × STAT → S` (hàm chuyển trạng thái điều khiển)
  - `f_D : S × V × I_D → V` (hàm cập nhật biến datapath)
  - `h_C : S × I_C × STAT → O_C` và `h_D : S × V × I_D → O_D`
- **Biểu đồ ASM (Algorithmic State Machine, P1 p12–p14):** biểu diễn đồ họa tương đương bảng *state-action*, gồm 3 ký hiệu: **State Box** (hình chữ nhật — 1 chu kỳ clock), **Decision Box** (hình thoi — kiểm tra điều kiện), **Conditional Output Box** (hình chữ nhật bo tròn — ngõ ra Mealy).
- **2 quy tắc bắt buộc của biểu đồ ASM (P1 p14):**
  1. **Quy tắc 1:** Biểu đồ phải xác định *duy nhất một* trạng thái kế tiếp cho mỗi trạng thái và tổ hợp điều kiện.
  2. **Quy tắc 2:** Mọi nhánh đi ra từ mạng lưới các hộp điều kiện (decision boxes) đều phải dẫn tới một trạng thái hợp lệ (không được treo hoặc không xác định).
- **State-based (Moore, P1 p16–p18) vs Input-based (Mealy, P1 p19–p21):** trên cùng bài toán One's-counter, bản *Input-based* gộp các phép gán vào nhánh điều kiện nên giảm số trạng thái (`6 → 4` trạng thái, chỉ cần **2 FF** thay vì **3 FF**).

![3 ký hiệu ASM và biểu đồ ASM bài toán SRA](../hinh/c03_asm_sra.png)

*Cách đọc hình:* Bên trái là 3 ký hiệu ASM chuẩn. Bên phải là biểu đồ ASM cho thuật toán xấp xỉ căn bậc hai (SRA, P2 p3): `√(a² + b²) ≈ max(0.875x + 0.5y, x)` với `x = max(|a|, |b|)` và `y = min(|a|, |b|)`; trong đó `0.875x = x − (x >> 3)` và `0.5y = y >> 1`.

---

### 3.2. Tối ưu phần cứng: Chia sẻ Register, Functional Unit và Bus (P2 p8–p36)

#### A. Định nghĩa Lifetime của biến (P2 p8)
> **Lifetime** của một biến là tập các trạng thái biến đó còn *sống*: tính từ **trạng thái ngay sau** trạng thái biến được ghi (*write state*) cho tới **trạng thái cuối cùng** biến được đọc (*read state*), bao gồm tất cả các trạng thái ở giữa.

#### B. Quy trình thuật toán Left-Edge (P2 p9–p11)
1. **Bước 1:** Lập bảng sử dụng biến (*variable usage table*) ghi dấu `×` vào các trạng thái mà mỗi biến đang sống.
2. **Bước 2:** Sắp xếp danh sách biến tăng dần theo **trạng thái bắt đầu sống** (*left edge*). Nếu 2 biến có cùng trạng thái bắt đầu: (1) ưu tiên biến có **lifetime dài hơn**; (2) nếu vẫn bằng nhau thì chọn ngẫu nhiên.
3. **Bước 3:** Tạo thanh ghi mới `R_k`; duyệt danh sách từ trên xuống, gán mọi biến **không trùng lifetime** với các biến đã nằm trong `R_k`, đồng thời xóa biến đã gán khỏi danh sách.
4. **Bước 4:** Lặp lại Bước 3 cho đến khi hết biến. Số thanh ghi tối thiểu luôn ≥ số biến sống đồng thời lớn nhất.

![Thuật toán Left-Edge cho bài toán SRA](../hinh/c03_left_edge_sra.png)

*Cách đọc hình:* Đỉnh số biến sống đồng thời là **3** (ở `s4` và `s5`). Sau khi sắp xếp ưu tiên (`t4` dài 2 trạng thái đứng trước `t3` dài 1 trạng thái), Left-edge gom 11 biến vào đúng **3 thanh ghi**: `R1 = {a, t1, x, t7}`, `R2 = {b, t2, y, t4, t6}`, `R3 = {t3, t5}`.

#### C. Compatibility Graph & Graph-Partitioning (P2 p13–p36)
Dùng chung ý tưởng đồ thị gồm **cạnh không tương thích** (nét đứt — xung đột thời gian) và **cạnh ưu tiên** (nét liền — tiết kiệm kết nối/MUX, có thể kèm trọng số `s/d` với `s` = số nguồn chung, `d` = số đích chung):

| Loại chia sẻ | Đỉnh là gì? | Cạnh không tương thích (nét đứt) | Cạnh ưu tiên (nét liền) |
| :--- | :--- | :--- | :--- |
| **Register sharing** (p13–p17) | Biến | 2 biến trùng lifetime | 2 biến cùng nguồn/đích của cùng FU (`s/d`) |
| **Functional-unit sharing** (p18–p28) | Phép toán | 2 phép toán chạy đồng thời trong 1 state | 2 phép toán giống cấu tạo hoặc chung nguồn/đích (`s/d`) |
| **Bus sharing** (p29–p34) | Kết nối | 2 kết nối khác nguồn dùng cùng lúc | 2 kết nối chung nguồn hoặc chung đích |
| **Register merging** (p35–p36) | Thanh ghi | 2 thanh ghi bị truy cập đồng thời | Gom vào cùng Register-file để giảm cổng/bus |

![Compatibility Graph & Graph-Partitioning cho bài toán SRA](../hinh/c03_compat_graph_sra.png)

*Cách đọc hình:* Các biến nối nét đứt đỏ (trùng lifetime) **không được** xếp chung thanh ghi. Kết quả gộp theo Graph-partitioning (P2 p16–p17) cũng dùng **3 thanh ghi**: `R1 = {a, t1, x, t7}`, `R2 = {b, t2, y, t3, t5, t6}`, `R3 = {t4}` nhưng giảm số đầu vào bộ chọn (MUX) so với Left-edge.

---

### 3.3. Chaining, Multicycling và Pipelining (P3 p3–p15)
- **Chaining (p3–p4):** thực hiện *nối tiếp 2 hoặc nhiều phép toán* trong **1 chu kỳ clock** (1 state). Giúp giảm số state và tăng hiệu năng (thường áp dụng trên đường *không tới hạn* để không làm tăng chu kỳ clock).
- **Multicycling (p3, p5–p6):** cho phép *1 phép toán phức tạp/chậm* chạy trải qua **2 hoặc nhiều chu kỳ clock**. Giúp giảm kích thước/chi phí FU và giữ chu kỳ clock ngắn.
- **Pipelining (p7–p15):** chia tài nguyên thành các tầng chạy đồng thời cho các bộ dữ liệu khác nhau (nguyên lý dây chuyền). Gồm 3 mức:
  - **(a) Unit pipelining (p8, p10):** ống dẫn bên trong từng khối tính toán (vd AU).
  - **(b) Control pipelining (p14–p15):** thêm *status register* và *control register* giữa Controller và Datapath.
  - **(c) Datapath pipelining (p11–p13):** chia toàn bộ đường dữ liệu thành nhiều tầng hoạt động song song.

---

### 3.4. Lập lịch (Scheduling) đồ thị luồng dữ liệu (P3 p16–p24)
Chuyển lưu đồ (flowchart — chỉ có thứ tự phụ thuộc) thành đặc tả RT (gán phép toán vào từng state/chu kỳ). Gồm 2 bài toán:
- **Resource-Constrained (RC):** cho trước *số tài nguyên*, tối thiểu hóa *thời gian (số state)*.
- **Time-Constrained (TC):** cho trước *thời gian (số state)*, tối thiểu hóa *số tài nguyên*.

#### Các bước thuật toán List Scheduling / RC (P3 p19–p20)
1. Chạy **ASAP** (As Soon As Possible): gán mỗi phép toán vào state *sớm nhất* có thể.
2. Chạy **ALAP** (As Late As Possible): gán ngược từ `Out` về đầu, tìm state *trễ nhất* không làm tăng tổng số chu kỳ.
3. Tính độ linh động: **`mobility(op) = ALAP(op) − ASAP(op)`** (`mobility = 0` là phép toán nằm trên *đường tới hạn*).
4. Tạo **Ready list** gồm các phép toán đã sẵn sàng (mọi phép toán tiên quyết đã xong); sắp xếp **tăng dần theo mobility** (ưu tiên phép toán ít linh động nhất).
5. Lập lịch phép toán từ Ready list vào state hiện tại nếu còn đủ tài nguyên; xóa khỏi Ready list, thêm phép toán mới sẵn sàng, tăng chỉ số state `s` và lặp đến khi hết.

![So sánh lịch biểu ASAP, ALAP và RC cho bài toán SRA](../hinh/c03_scheduling_sra.png)

*Cách đọc hình:* Với bài toán SRA, cả ASAP và ALAP đều hoàn tất trong **7 chu kỳ**; chỉ có `min` và `>>1` mang **`mobility = 1`** (tô vàng). Khi giới hạn tài nguyên còn `1 AU + 1 Shifter`, lịch biểu RC (c) tăng lên **8 chu kỳ** (+1 chu kỳ để đổi lấy phần cứng nhỏ hơn).

- **Time-Constrained (TC) Scheduling (P3 p21–p24):** giữ nguyên hạn chót (vd 7 hoặc 8 chu kỳ), sử dụng **biểu đồ phân bố xác suất** (*probability distribution graph*) để chọn vị trí đặt phép toán sao cho đỉnh số lượng tài nguyên ở mỗi chu kỳ là thấp nhất.

---

## 4. Ví dụ giải từng bước

### Kiểm tra kết quả xấp xỉ SRA (P2 p3)
Với `a = 3, b = 4` (giá trị thật `√(3² + 4²) = 5`):
1. `s1`: `t1 = |3| = 3`, `t2 = |4| = 4`.
2. `s2`: `x = max(3, 4) = 4`, `y = min(3, 4) = 3`.
3. `s3`: `t3 = x >> 3 = 4 × 0.125 = 0.5` (nếu số nguyên thì `4 >> 3 = 0`), `t4 = y >> 1 = 1.5`.
4. `s4`: `t5 = x − t3 = 3.5`.
5. `s5`: `t6 = t4 + t5 = 5.0`.
6. `s6`: `t7 = max(5.0, 4) = 5.0` → sát với giá trị chính xác `5.0`!

---

## 5. Lỗi hay nhầm
1. **Tính sai lifetime của biến:** quên rằng biến bắt đầu sống ở trạng thái *ngay sau* khi được ghi (*write state + 1*), không phải ngay trong *write state*.
2. **Sắp xếp Left-edge sai khi trùng trạng thái bắt đầu:** phải ưu tiên biến có **lifetime dài hơn** trước (vd `t4` dài 2 state đứng trước `t3` dài 1 state).
3. **Nhầm Chaining và Multicycling:** *Chaining* = nhiều phép toán trong **1** chu kỳ; *Multicycling* = **1** phép toán trong nhiều chu kỳ.
4. **Nhầm RC và TC:** *Resource-Constrained* cố định **tài nguyên** (tối thiểu chu kỳ); *Time-Constrained* cố định **thời gian/chu kỳ** (tối thiểu tài nguyên).
5. **Vi phạm Quy tắc ASM 2:** để nhánh `0` hoặc `1` của hộp điều kiện không nối về state Box hợp lệ.

---

## 6. Tóm tắt công thức
- Công thức SRA: `√(a² + b²) ≈ max(0.875x + 0.5y, x)`, với `x = max(|a|, |b|)`, `y = min(|a|, |b|)`. (P2 p3)
- `0.875x = x − (x >> 3)`; `0.5y = y >> 1`. (P2 p3)
- Độ linh động scheduling: `mobility(op) = ALAP(op) − ASAP(op)`. (P3 p20)
- Cận dưới số thanh ghi khi chia sẻ: `R_min = max_s (số biến đang sống tại state s)`. (P2 p10)

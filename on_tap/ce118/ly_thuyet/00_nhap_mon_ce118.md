# Nhập môn CE118 từ con số 0 *(Dành cho người mới hoàn toàn)*

> **Nếu bạn mở slide CE118 và thấy toàn chữ lạ (`Latch`, `FF`, `FSM`, `Moore`, `Mealy`, `ASM`, `Left-edge`, `Pipeline`, `t_su`, `Q+`, `X`, `0/1`) thì đọc trang này trước (~5 phút).** Mọi thứ được giải thích bằng **đồ vật đời thường + hình minh họa trực quan**, không giả định bạn đã biết gì trước đó!

---

## 1. Bức tranh toàn cảnh: Môn CE118 thực chất dạy cái gì?

Tưởng tượng bạn đang **tự chế một bộ não máy tính mini từ các viên gạch điện tử (`0` và `1`)**:

| Chương | Câu hỏi đời thường mà chương đó giải quyết | Đọc tiếp |
| :---: | :--- | :---: |
| **Chương 1** | Làm sao để mạch **"nhớ" được trạng thái** và **"tự chuyển bước"** (như đèn giao thông, nút bấm)? | [Chương 1](chuong_01.html) |
| **Chương 2** | Làm sao ghép nhiều ô nhớ lại thành **thanh ghi, RAM, chồng đĩa (Stack), hàng đợi (FIFO)**? | [Chương 2](chuong_02.html) |
| **Chương 3** | Có 1 bài toán tính toán → làm sao **xếp lịch chạy & dùng chung phần cứng** cho đỡ tốn tiền? | [Chương 3](chuong_03.html) |
| **Chương 4** | Ráp mọi thứ lại thành **1 con CPU thật** hiểu lệnh (`Load`, `Add`, `Branch`) và chạy thật nhanh! | [Chương 4](chuong_04.html) |

---

## 2. Hiểu `Latch`, `Flip-Flop`, `t_su`, `t_h` trong 10 giây *(Chương 1)*

Mạch **tổ hợp** *(như cổng AND, OR)* không biết nhớ — đầu vào đổi là đầu ra đổi liền.
Mạch **tuần tự** có thêm **bộ nhớ (`1` bit `0` hoặc `1`)** — chính là **Latch** và **Flip-Flop**!

![Hiểu Latch vs Flip-Flop và t_su, t_h bằng ví dụ chụp ảnh](../hinh/beginner_c01_latch_vs_ff.png)

- **Latch** giống **cửa sổ mở suốt lúc `CLK = 1`**: bên ngoài rung lắc nhiễu kiểu gì thì bên trong đổi theo kiểu đó → dễ lưu sai.
- **Flip-Flop (FF)** giống **máy ảnh chụp đúng 1 khoảnh khắc** (lúc `CLK` nhảy `0 → 1`):
  - **`t_su` (*setup*):** phải **đứng yên trước** lúc bấm máy.
  - **`t_h` (*hold*):** phải **giữ nguyên tư thế sau** lúc bấm máy.
  - Nhờ đó bức ảnh (`bit 0/1`) không bao giờ bị nhòe!

---

## 3. Hiểu `FSM`, `Moore`, `Mealy` và cách đọc MỌI kiểu viết *(Chương 1 — quan trọng nhất!)*

**FSM** (*Finite State Machine — Máy trạng thái hữu hạn*) đơn giản là:
- Một hệ thống chỉ ở **1 trong vài trạng thái cố định** (ví dụ cái đèn chỉ có `TẮT` hoặc `BẬT`, đèn giao thông chỉ có `ĐỎ`, `XANH`, `VÀNG`).
- Mỗi khi có **đầu vào** (bấm nút, hết giờ), nó **chuyển sang trạng thái khác** và **bật/tắt ngõ ra**.

### Giải mã 4 cách viết FSM bạn sẽ gặp trong slide & đề thi:

![Cách đọc mọi kiểu viết FSM: Moore, Mealy, bảng trạng thái và ký hiệu viết tắt](../hinh/beginner_c01_fsm_notations.png)

*Mẹo nhớ siêu ngắn:*
- **Thấy ngõ ra ghi TRONG vòng tròn** (`S0 / Y=0`) → **Moore** (*"Đứng ở phòng nào bật đèn phòng đó"* — ổn định hơn, nhưng đổi trễ 1 nhịp `CLK`).
- **Thấy ngõ ra ghi TRÊN mũi tên** (`1 / 0`, `Cnt=1 / Y=1`) → **Mealy** (*"Đứng ở phòng đó VÀ bấm gì thì ra đó"* — nhanh hơn, ít trạng thái hơn, nhưng dễ dính nhiễu đầu vào).
- **Nhãn dạng `A / B` trên mũi tên hoặc trong bảng trạng thái** luôn đọc theo đúng thứ tự: **`[Đầu vào] / [Ngõ ra]`**!

---

## 4. Hiểu 4 loại bộ nhớ đời thường *(Chương 2)*

![Hiểu Register, RAM, Stack, FIFO bằng đồ vật đời thường](../hinh/beginner_c02_memory_stack_fifo.png)

- **Register (Thanh ghi):** 1 cái hộp cất đúng 1 con số.
- **RAM:** dãy tủ có đánh số phòng (**địa chỉ**). Muốn **rộng bit hơn** → ghép ngang; muốn **nhiều ô hơn** → ghép dọc + dùng **Decoder** chọn tủ.
- **Stack (LIFO):** chồng đĩa ăn cơm — cái đặt **sau cùng** lấy ra **trước tiên** (chỉ 1 con trỏ `Top`).
- **FIFO Queue:** xếp hàng mua nước — ai vào **trước** ra **trước** (2 con trỏ `Front` & `Back`).

---

## 5. Hiểu `ASM` và thuật toán `Left-Edge` *(Chương 3)*

![Hiểu biểu đồ ASM và thuật toán Left-Edge bằng ví dụ xếp lịch phòng học](../hinh/beginner_c03_asm_left_edge.png)

- **Biểu đồ ASM** thực chất là **lưu đồ code** dành cho phần cứng, chỉ có 3 hình: hình chữ nhật *(1 nhịp đồng hồ)*, hình thoi *(câu hỏi Đúng/Sai)*, hình bo tròn *(việc làm kèm ngay trên nhánh đó — kiểu Mealy)*.
- **Thuật toán Left-Edge** giống **xếp lịch mượn phòng học**: 2 biến nào **không sống cùng giờ** thì dùng **chung 1 thanh ghi**, đỡ tốn phần cứng!

---

## 6. Hiểu `Pipeline` và `6 chế độ định địa chỉ` *(Chương 4)*

![Hiểu Pipeline 4 tầng và 6 chế độ định địa chỉ](../hinh/beginner_c04_pipeline_addressing.png)

- **Pipeline** giống **dây chuyền 4 công đoạn**: lệnh 1 vừa xong bước lấy lệnh (`IF`) là lệnh 2 nhảy vào lấy lệnh ngay — nên `n` lệnh chỉ tốn **`n + 3` nhịp** thay vì **`4n` nhịp**!
- **6 chế độ định địa chỉ** đơn giản là **6 cách chỉ chỗ cất con số** (đưa thẳng số `5`, đưa số phòng, đưa số phòng có tờ giấy chỉ sang phòng khác, bước tiến/lùi từ vị trí hiện tại, hay đọc ô thứ `i` trong mảng).

---

## 7. Lộ trình học nhanh cho người mất gốc
1. Đọc kỹ trang này + phóng to 5 hình trên để thuộc **ký hiệu & hình ảnh**.
2. Vào lần lượt [Chương 1](chuong_01.html) → [Chương 2](chuong_02.html) → [Chương 3](chuong_03.html) → [Chương 4](chuong_04.html) (phần bài tập khó đều đã có giải từng bước).
3. Xem **[★ 05. Bài tập tổng hợp từ A → Z (giải chi tiết từng dòng cho cả 4 chương)](05_bai_tap_tong_hop_tu_a_den_z.html)** để tự tay làm lại từ đầu đến cuối.
4. Làm trắc nghiệm từng chương để kiểm tra hiểu bài:
   - [Trắc nghiệm Chương 1 (30 câu)](../trac_nghiem/chuong_01.html)
   - [Trắc nghiệm Chương 2 (30 câu)](../trac_nghiem/chuong_02.html)
   - [Trắc nghiệm Chương 3 (30 câu)](../trac_nghiem/chuong_03.html)
   - [Trắc nghiệm Chương 4 (30 câu)](../trac_nghiem/chuong_04.html)

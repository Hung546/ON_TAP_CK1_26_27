# Chương 4: Thủ tục (Procedures) & Stack Frame IA32 (32-bit)

**Nguồn:** `Tuan06-machine-procedure.pdf` (55 trang — ThS. Đỗ Thị Thu Hiền, `hiendtt@uit.edu.vn`).
**Cú pháp slide:** **AT&T syntax**, **IA32 (32-bit)**. (Phần đối chiếu chi tiết sang x86-64 nằm ở **Chương 5** để tránh lặp.)

## 1. Mục tiêu chương
- Hiểu 3 nhiệm vụ của cơ chế gọi hàm mức máy: **chuyển luồng**, **truyền dữ liệu**, **quản lý bộ nhớ cục bộ** (`Tuan06`, tr. 3–4).
- Thành thạo thao tác **Stack IA32** (`pushl`, `popl`, `%esp`) và cơ chế **`call` / `ret`** với `%eip` (`Tuan06`, tr. 6–15).
- Dựng và đọc chính xác **Stack Frame IA32** (`Set Up / Prologue`, `Body`, `Finish / Epilogue`, lệnh `leave`) (`Tuan06`, tr. 17–36).
- Xác định vị trí **tham số** (`%ebp + 8, +12, …`), **địa chỉ trả về** (`%ebp + 4`), **`Saved %ebp`** (`%ebp`) và **biến cục bộ** (`%ebp - 4, -8, …`) (`Tuan06`, tr. 38–47, 52–53).
- Phân biệt quy ước lưu thanh ghi **Caller-saved** (`%eax, %edx, %ecx`) và **Callee-saved** (`%ebx, %esi, %edi`) (`Tuan06`, tr. 49–51).

---

## 2. Kiến thức trọng tâm ★ (dễ thi)
Căn cứ `DeCuong` (`G2.1`, `G3.1`, Buổi 7 & ôn tập giữa kỳ) và bài tập `Tuan06`:
1. ★ **Cơ chế `call` / `ret`:** `call` đẩy **return address (4B)** vào stack và nhảy; `ret` pop 4B từ đỉnh stack vào `%eip` (`Tuan06`, tr. 13–15).
2. ★ **Địa chỉ tham số & biến cục bộ theo `%ebp`:** tham số thứ $n$ ở `%ebp + 4*(n+1)`; biến cục bộ ở `%ebp - 4, -8, …` (`Tuan06`, tr. 38, 52–53).
3. ★ **Trace giá trị `%esp`, `%ebp` và vẽ stack frame** qua từng bước setup/finish (`Tuan06`, tr. 9, 34–35, 42–45).
4. ★ **Lệnh `leave`** tương đương `movl %ebp, %esp` rồi `popl %ebp` (`Tuan06`, tr. 36).
5. ★ **Caller-saved vs Callee-saved** trên IA32 (`Tuan06`, tr. 50–51).

---

## 3. Cơ chế & phương pháp

### 3.1. Stack IA32 & thao tác `pushl` / `popl` (`Tuan06`, tr. 6–9)
- Stack hoạt động theo nguyên tắc **LIFO** (Last In, First Out) và phát triển **từ địa chỉ cao xuống địa chỉ thấp**.
- **`%esp`** (Stack Pointer) luôn trỏ vào **đỉnh stack** (địa chỉ thấp nhất hiện đang sử dụng).
- **`pushl Src`:** `%esp = %esp - 4`; rồi ghi `Src` vào `Mem[%esp]`.
- **`popl Dest`:** đọc `Dest = Mem[%esp]`; rồi `%esp = %esp + 4`.
- *(Xem sơ đồ bộ nhớ tổng thể Text/Data/BSS/Heap/Stack ở Chương 2, mục 3.6.)*

### 3.2. Chuyển luồng `call` / `ret` (`Tuan06`, tr. 12–15)
| Lệnh | Tác động tương đương | Ghi chú |
|---|---|---|
| `call label` | `pushl %eip_next` ; `jmp label` | `return address` = địa chỉ lệnh **ngay sau** lệnh `call` (vd `0x8048553`) |
| `ret` | `popl %eip` | Nhảy về địa chỉ vừa lấy khỏi đỉnh stack |

- Với chuỗi gọi hàm lồng nhau hoặc đệ quy (`yoo → who → amI → amI → …`, `Tuan06`, tr. 18–26), mỗi lần gọi tạo thêm **một stack frame** mới phía dưới (địa chỉ thấp hơn); khi return, các frame được thu hồi đúng theo thứ tự ngược lại.

### 3.3. Cấu trúc Stack Frame IA32 (Prologue → Body → Epilogue) (`Tuan06`, tr. 34–38)
![Stack Frame IA32 minh họa gọi func(5, 6)](../hinh/ch04_ia32_stack_frame.png)
*Cách đọc hình:* Địa chỉ tăng dần từ dưới lên trên. Trước `call`, caller (`main`) đẩy tham số ngược thứ tự (`y=6` rồi `x=5`). Lệnh `call func` đẩy Return Address (4B) vào `%ebp+4`. Sau `pushl %ebp; movl %esp, %ebp`, `%ebp` trở thành mốc cố định: tham số ở offset **dương** (`+8`, `+12`…), biến cục bộ ở offset **âm** (`-4`, `-8`…).

- **Set Up (Prologue):**
  ```asm
  pushl %ebp         # Lưu %ebp của caller (giảm %esp đi 4)
  movl  %esp, %ebp   # Đặt %ebp mới trỏ vào Old %ebp
  pushl %ebx         # (tùy chọn) lưu các thanh ghi callee-saved nếu hàm dùng
  subl  $N, %esp     # Cấp phát N byte cho biến cục bộ / tham số gọi hàm con
  ```
- **Truy xuất chuẩn:**
  - Tham số 1: `8(%ebp)`; tham số 2: `12(%ebp)`; tham số thứ $n$: **`4*(n+1)(%ebp)`**.
  - Giá trị trả về (số nguyên / con trỏ): thanh ghi **`%eax`**.
- **Finish (Epilogue):**
  - Cách 1 (khi có lưu callee-saved như `swap`): `addl $N, %esp` → `popl %ebx` → `popl %ebp` → `ret`.
  - Cách 2 (dùng `leave`): `leave` ($\equiv$ `movl %ebp, %esp; popl %ebp`) → `ret`.
- **Dọn tham số:** theo quy ước cdecl (`Tuan06`, tr. 39), sau `call func`, **caller** dọn stack bằng `addl $8, %esp`.

### 3.4. Quy ước lưu thanh ghi IA32 (`Tuan06`, tr. 49–51)
| Phân loại | Thanh ghi IA32 | Trách nhiệm |
|---|---|---|
| **Caller-saved** | `%eax`, `%edx`, `%ecx` | Callee được quyền ghi đè tự do; nếu caller còn cần giá trị cũ sau `call` thì **caller phải tự lưu** trước khi gọi (`%eax` đồng thời giữ giá trị trả về) |
| **Callee-saved** | `%ebx`, `%esi`, `%edi` | Nếu callee muốn dùng thì **callee phải `push` lưu trước và `pop` khôi phục** trước khi `ret` |
| **Special (Callee)** | `%esp`, `%ebp` | Callee phải khôi phục về đúng giá trị ban đầu khi thoát hàm |

---

## 4. Ví dụ giải từng bước

### Ví dụ 1: `swap(&course1, &course2)` (`Tuan06`, tr. 40–45)
```c
void swap(int *xp, int *yp) {
    int t0 = *xp; int t1 = *yp; *xp = t1; *yp = t0;
}
```
Giả sử khi vào `swap`: `%esp = 0x104`, `%ebp = 0x11C`, `Mem[0x104] = RtnAddr`, `Mem[0x108] = &course1`, `Mem[0x10C] = &course2`.
```asm
swap:
  pushl %ebp            # %esp = 0x100; Mem[0x100] = 0x11C (Old %ebp)
  movl  %esp, %ebp      # %ebp = 0x100
  pushl %ebx            # %esp = 0xFC;  Mem[0xFC] = Old %ebx (callee-saved!)
  movl  8(%ebp), %edx   # %edx = Mem[0x108] = xp
  movl  12(%ebp), %ecx  # %ecx = Mem[0x10C] = yp
  movl  (%edx), %ebx    # %ebx = *xp (t0)
  movl  (%ecx), %eax    # %eax = *yp (t1)
  movl  %eax, (%edx)    # *xp = t1
  movl  %ebx, (%ecx)    # *yp = t0
  popl  %ebx            # khôi phục %ebx; %esp = 0x100
  popl  %ebp            # khôi phục %ebp = 0x11C; %esp = 0x104
  ret                   # pop RtnAddr vào %eip; %esp = 0x108
```
*Lưu ý đối chiếu:* Ví dụ `swap` trên slide dùng `-m32`. Máy hiện tại không có `gcc -m32` multilib; phiên bản 64-bit `swap_l` đã kiểm chứng thực tế bằng `gcc -O1` tại **Chương 5, mục 4.1**.

### Ví dụ 2: Bài tập gọi hàm 1 (`Tuan06`, tr. 55)
```asm
main: ... subl $16,%esp
  movl $1, -4(%ebp)     # local1 = 1
  movl $2, -8(%ebp)     # local2 = 2
  movl $0, -12(%ebp)    # local3 = 0
  pushl -4(%ebp)        # đẩy tham số 2 = 1 (đẩy ngược!)
  pushl -8(%ebp)        # đẩy tham số 1 = 2
  call function         # push Return Addr; nhảy tới function
  addl $8, %esp         # dọn 2 tham số (8 byte)
  movl %eax, -12(%ebp)  # local3 = giá trị trả về
```
Trong `function`:
- `8(%ebp)` là tham số 1 (`x = 2`); `12(%ebp)` là tham số 2 (`y = 1`).
- `-4(%ebp)` là `a = 10`; tính `%edx = a + x = 10 + 2 = 12`; `%eax = y * %edx = 1 * 12 = 12`.
- Kết quả `function(x, y) = (x + 10) * y`, với `(2, 1)` trả về **`12`**.

### Ví dụ 3: `func(5, 6)` (`Tuan06`, tr. 4, 39, 53)
- `main` đẩy `$6` rồi `$5`, gọi `func`.
- `func` tính `sum = x + y = 11`, đặt vào `%eax`, `leave`, `ret`.
- Kết quả chạy thực tế `func_add(5, 6)` bằng `gcc`: **`11`**.

---

## 5. Lỗi hay nhầm
- **Nhầm thứ tự tham số khi đẩy stack:** `pushl $6; pushl $5` nghĩa là tham số **thứ 1 là `5`** (`8(%ebp)`), tham số **thứ 2 là `6`** (`12(%ebp)`), **không** phải ngược lại.
- **Nhầm vị trí tham số 1 là `%ebp + 4`:** `%ebp + 4` là **Return Address**! Tham số 1 luôn bắt đầu từ **`%ebp + 8`**.
- **Nhầm `pop` thứ tự:** trong epilogue, phải `popl %ebx` **trước** `popl %ebp` (đúng ngược thứ tự với `pushl %ebp; pushl %ebx` ở prologue).
- **Quên `push/pop` thanh ghi callee-saved (`%ebx, %esi, %edi`):** làm hỏng biến của caller sau khi `ret`.

---

## 6. Tóm tắt công thức / lệnh
- `pushl Src`: `esp -= 4; [esp] = Src` | `popl Dest`: `Dest = [esp]; esp += 4`.
- `call label`: `pushl next_eip; jmp label` | `ret`: `popl eip`.
- `leave`: `movl %ebp, %esp; popl %ebp`.
- Offset so với `%ebp` (IA32):
  - Tham số $n$: `%ebp + 4*(n + 1)` (`n = 1 → +8`, `n = 2 → +12`).
  - Return address: `%ebp + 4` | Old `%ebp`: `%ebp` | Biến cục bộ: `%ebp - 4, -8, …`.
- Caller-saved: `%eax, %edx, %ecx` | Callee-saved: `%ebx, %esi, %edi` | Return value: `%eax`.

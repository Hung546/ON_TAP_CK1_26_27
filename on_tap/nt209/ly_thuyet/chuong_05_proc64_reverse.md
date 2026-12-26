# Chương 5: Thủ tục x86-64, Đệ quy & Dịch ngược (Reverse Engineering)

**Nguồn:** `Tuan07-8-9-procedure64-reverse.pdf` (57 trang — ThS. Đỗ Thị Thu Hiền, `hiendtt@uit.edu.vn`).
**Cú pháp slide:** **AT&T syntax** — phần x86-64 procedure & `pcount_r` 64-bit dùng **x86-64**; phần `pcount_r` 32-bit và Bài tập 1–3 (`fgets`/`printf`/`scanf`) dùng **IA32**.

## 1. Mục tiêu chương
- So sánh rõ cơ chế gọi hàm **x86-64 (System V AMD64)** với **IA32** (thanh ghi truyền tham số, bỏ `%rbp`, cấp phát stack một lần) (`Tuan07-8-9`, tr. 5–13, 25–26).
- Đọc hiểu các ví dụ x86-64 tiêu biểu: `swap_l`, `incr`, `swap_a` (mảng cục bộ dưới `%rsp`), `call_incr`, `swap_ele_su` (callee-saved `%rbx`, `%rbp` + biến toàn cục `sum(%rip)`) (`Tuan07-8-9`, tr. 14–24).
- Phân tích hàm **đệ quy `pcount_r`** trên cả IA32 và x86-64 (`Tuan07-8-9`, tr. 28–40).
- Giải bài tập dựng stack frame gọi hàm thư viện IA32 (`fgets`, `printf`, `scanf`) (`Tuan07-8-9`, tr. 42–46).
- Nắm quy trình và công cụ **dịch ngược (Reverse Engineering)**: `objdump`, `GDB`, `IDA Pro` (`Tuan07-8-9`, tr. 48–54; liên hệ thêm `3-GHN`, tr. 41, 45).

---

## 2. Kiến thức trọng tâm ★ (dễ thi)
Căn cứ `DeCuong` (`G3.1`, `G3.2`, Buổi 8 & Lab 3–4 Bomb Lab) và bài tập `Tuan07-8-9`:
1. ★ **Thứ tự 6 thanh ghi truyền tham số System V AMD64:** `%rdi, %rsi, %rdx, %rcx, %r8, %r9` (tham số $\ge 7$ qua stack); trả về `%rax` (`Tuan07-8-9`, tr. 8–10).
2. ★ **Phân biệt Caller-saved vs Callee-saved x86-64:** callee-saved là `%rbx, %rbp, %r12–%r15` (+ `%rsp` đặc biệt) (`Tuan07-8-9`, tr. 10–12).
3. ★ **Cấp phát & truy xuất stack theo `%rsp`** không cần `%rbp`, và **red zone** (vd `swap_a` ghi `-16(%rsp)`, `-24(%rsp)` không cần `subq`) (`Tuan07-8-9`, tr. 16–24).
4. ★ **Đệ quy `pcount_r`:** vì sao phải lưu giá trị `x` (hoặc `x & 1`) vào thanh ghi callee-saved `%ebx`/`%rbx` trước lệnh `call pcount_r` (`Tuan07-8-9`, tr. 28–40).
5. ★ **Vẽ stack frame khi gọi `fgets` / `scanf`** (Bài tập 1–3, `Tuan07-8-9`, tr. 42–46).
6. ★ **So sánh công cụ dịch ngược:** `objdump` (tĩnh, AT&T) vs `GDB` (động, AT&T) vs `IDA Pro` (tĩnh + động, Intel, GUI/decompiler) (`Tuan07-8-9`, tr. 50–52).

---

## 3. Cơ chế & phương pháp

### 3.1. So sánh gọi hàm IA32 vs x86-64 (System V AMD64) (`Tuan07-8-9`, tr. 5–13, 25–26)
![Stack x86-64 call_incr và bảng so sánh IA32 vs x86-64](../hinh/ch05_x86_64_stack_and_call.png)
*Cách đọc hình:* Phần A theo dõi stack của `call_incr()` qua 3 mốc: vào hàm (`%rsp` trỏ return address), sau `subq $16, %rsp` + gán `v1 = 15213` tại `8(%rsp)`, và sau khi `incr(&v1, 3000)` sửa `v1` thành `18213` và trả về `15213` trong `%rax`. Phần B tóm tắt 8 khác biệt cốt lõi giữa IA32 và x86-64.

- **Điểm giống:** đều dùng stack và `call`/`ret` để lưu/lấy **return address** (nhưng trên IA32 là **4 byte**, x86-64 là **8 byte**).
- **Truyền tham số x86-64:** 6 tham số đầu qua `%rdi, %rsi, %rdx, %rcx, %r8, %r9`. Nếu $>6$ tham số, tham số 7 trở đi đẩy qua stack.
- **Tối ưu stack frame x86-64:**
  - Hàm lá (leaf function) đơn giản có thể **không cần stack frame** (vd `swap_l`, `incr`).
  - Cấp phát **cả frame một lần** bằng `subq $N, %rsp` ở đầu hàm, thu hồi bằng `addq $N, %rsp` ở cuối hàm.
  - Bỏ qua frame pointer `%rbp` khi không cần (mọi truy xuất dùng offset dương theo `%rsp`).
  - **`swap_a` (`Tuan07-8-9`, tr. 16):** minh họa vùng nhớ nhỏ ngay dưới `%rsp` (**red zone** — theo System V AMD64 là 128 byte không bị signal handler ghi đè ở leaf function) dùng lưu mảng cục bộ `loc[0]`, `loc[1]` tại `-24(%rsp)`, `-16(%rsp)` mà không cần `subq`.
- **Đối chiếu nhanh Microsoft x64 ABI (Windows):** xem **Chương 2, mục 3.6** (`3-GHN`, tr. 34, 40) — dùng `RCX, RDX, R8, R9` + bắt buộc **32-byte shadow space**.

### 3.2. Truy cập biến toàn cục trên x86-64 (`Tuan07-8-9`, tr. 22–23)
Trong `swap_ele_su`: `addq %rax, sum(%rip)` dùng chế độ **RIP-relative addressing** để tham chiếu biến toàn cục `sum` (hỗ trợ PIE / mã độc lập vị trí).

### 3.3. Dịch ngược (Reverse Engineering) (`Tuan07-8-9`, tr. 48–52; `3-GHN`, tr. 41, 45)
- **Khái niệm:** chuyển từ file thực thi (machine code / binary) về hợp ngữ để đọc hiểu logic khi không có mã nguồn.
- **So sánh 3 công cụ chính trong slide:**

| Công cụ | Loại phân tích | Giao diện | Cú pháp mặc định | Điểm mạnh / Hạn chế |
|---|---|---|---|---|
| **`objdump`** | Tĩnh (static) | CLI (Linux) | AT&T (`-M intel` để đổi) | Nhẹ, nhanh; chỉ liệt kê asm, không có phân tích nâng cao |
| **`GDB`** | Động (dynamic) | CLI (Linux) | AT&T | Phải chạy chương trình; xem trực tiếp thanh ghi, bộ nhớ, stack, breakpoint |
| **`IDA Pro`** | Tĩnh + Động | GUI (Windows/...) | Intel | Nhiều cửa sổ phân tích control flow, cross-ref, có thể sinh mã giả C |

- **Chiến lược đọc Assembly 6 bước** (`3-GHN`, tr. 45): (1) Xác định kiến trúc & định dạng file → (2) Tìm entry point / ranh giới hàm → (3) Tìm strings, imports, references → (4) Nhận diện calling convention → (5) Đọc basic blocks & control flow → (6) Theo dõi data flow qua thanh ghi/bộ nhớ (tập trung trả lời: *"hàm này nhận gì, làm gì, trả gì?"*).

---

## 4. Ví dụ giải từng bước & đối chiếu `gcc`/`objdump`

### Ví dụ 1: `swap_l`, `incr` & `call_incr` (`Tuan07-8-9`, tr. 14–21)
```asm
# Kết quả objdump -d thực tế (gcc 15.2.0 -O1, x86-64):
<swap_l>:
  11d4: endbr64
  11d8: mov  (%rdi),%rax     # t0 = *xp
  11db: mov  (%rsi),%rdx     # t1 = *yp
  11de: mov  %rdx,(%rdi)     # *xp = t1
  11e1: mov  %rax,(%rsi)     # *yp = t0
  11e4: ret                  # không cần stack frame!

<incr>:
  11e5: endbr64
  11e9: mov  (%rdi),%rax     # x = *p (lưu luôn làm return value!)
  11ec: add  %rax,%rsi       # y = val + x
  11ef: mov  %rsi,(%rdi)     # *p = y
  11f2: ret

<call_incr>:
  11f3: endbr64
  11f7: mov  $0x8292,%eax    # 0x8292 = 33426!
  11fc: ret
```
*Ghi chú khác biệt quan trọng với slide:*
- Với **`gcc -O1`**, trình biên dịch tự **inline `incr`** và gập hằng (**constant folding**) toàn bộ `call_incr()` thành đúng 1 lệnh `mov $0x8292, %eax` (`15213 + 18213 = 33426`).
- Với **`gcc -Og`**, `call_incr()` vẫn cấp phát stack (`sub $0x18, %rsp`), nhưng Ubuntu GCC bật mặc định **Stack Canary** (`mov %fs:0x28, %rax` lưu ở `0x8(%rsp)` và kiểm tra `__stack_chk_fail@plt` trước `ret`). Slide dùng bản compiler cũ không bật canary nên chỉ `subq $16, %rsp`.

### Ví dụ 2: Đệ quy `pcount_r(unsigned long x)` (`Tuan07-8-9`, tr. 34–40)
```c
long pcount_r(unsigned long x) {
    if (x == 0) return 0;
    else return (x & 1) + pcount_r(x >> 1);
}
```
```asm
# gcc 15.2.0 -O1 (x86-64):
<pcount_r>:
  11fd: endbr64
  1201: push %rbx            # lưu callee-saved %rbx cũ lên stack
  1202: mov  %rdi,%rbx       # sao chép x vào %rbx (an toàn qua lời gọi đệ quy)
  1205: test %rdi,%rdi       # kiểm tra x == 0?
  1208: jne  120f            # nếu x != 0 thì đi đệ quy
  120a: mov  %rbx,%rax       # base case: %rax = 0 (vì %rbx == %rdi == 0)
  120d: pop  %rbx            # khôi phục %rbx
  120e: ret
  120f: shr  $1,%rdi         # tham số đệ quy: x >> 1
  1212: call 11fd <pcount_r> # %rax = pcount_r(x >> 1)
  1217: and  $0x1,%ebx       # lấy bit thấp (x & 1) từ %rbx đã được bảo toàn
  121a: add  %rax,%rbx       # %rbx = (x & 1) + pcount_r(x >> 1)
  121d: jmp  120a            # chuyển vào %rax, pop %rbx, ret
```
- **Tại sao không giữ `x` trong `%rdi`?** Vì `%rdi` là **caller-saved**, lời gọi đệ quy `call pcount_r` sẽ ghi đè `%rdi` bằng `x >> 1`!
- Kết quả chạy với `x = 0xB5` (`10110101₂`): **`5`**.
- *(Ghi chú nhỏ về slide tr. 34)*: slide có lệnh `rep; ret` cuối hàm (mẹo tối ưu branch predictor trên CPU AMD cũ); `gcc 15.2.0` không còn chèn `rep;` nữa mà chỉ dùng `ret`.

### Ví dụ 3: Bài tập 3 (`Tuan07-8-9`, tr. 44–46) — `scanf("%x %x", &y, &x)` (IA32)
Ban đầu khi vào `proc`: `%esp = 0x800040`, `%ebp = 0x800060`.
1. `pushl %ebp` → `%esp = 0x80003C`, `Mem[0x80003C] = 0x800060`.
2. `movl %esp, %ebp` → **`%ebp = 0x80003C`**.
3. `subl $40, %esp` → **`%esp = 0x80003C - 0x28 = 0x800014`**.
4. Truyền 3 tham số cho `scanf` (qua `mov` vào `(%esp)`):
   - `(%esp)` = `.LC0` (chuỗi định dạng `"%x %x"` — tham số 1).
   - `4(%esp)` = `%ebp - 8 = 0x800034` (`&y` — tham số 2).
   - `8(%esp)` = `%ebp - 4 = 0x800038` (`&x` — tham số 3).
5. `call scanf` đẩy Return Address (4B) vào `0x800010` (`%esp` giảm còn `0x800010`).

---

## 5. Lỗi hay nhầm
- **Nhầm thứ tự 6 thanh ghi tham số Linux x86-64:** hay đổi `%rsi`/`%rdi` hoặc nhầm sang thứ tự Windows (`RCX, RDX, R8, R9`). Mẹo nhớ Linux: **DI–SI–D–C–8–9** (`%rdi, %rsi, %rdx, %rcx, %r8, %r9`).
- **Tưởng x86-64 luôn có `pushq %rbp; movq %rsp, %rbp`:** sai — GCC thường bỏ `%rbp` và truy xuất stack trực tiếp qua `%rsp`.
- **Quên tính `call` làm giảm `%rsp` / `%esp`:** trong Bài tập 2 (`Tuan07-8-9`, tr. 43), sau `call fgets`, `%esp` giảm thêm 4 byte từ `0x8000EC` xuống `0x8000E8` để chứa Return Address.
- **Nhầm cú pháp mặc định của `objdump`/`GDB` vs `IDA Pro`:** `objdump` và `GDB` mặc định **AT&T**, còn `IDA Pro` mặc định **Intel**.

---

## 6. Tóm tắt công thức / lệnh
- System V AMD64 args: **`%rdi`, `%rsi`, `%rdx`, `%rcx`, `%r8`, `%r9`** → arg 7+ trên stack; return: **`%rax`**.
- Caller-saved (x64): `%rax, %rdi, %rsi, %rdx, %rcx, %r8, %r9, %r10, %r11`.
- Callee-saved (x64): **`%rbx, %rbp, %r12, %r13, %r14, %r15`** (+ `%rsp` đặc biệt).
- Red zone (System V AMD64): **128 byte** dưới `%rsp` (không bị ghi đè trong leaf function).
- Biến toàn cục PIC: `symbol(%rip)`.

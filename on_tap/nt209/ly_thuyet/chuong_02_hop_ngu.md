# Chương 2: Giới thiệu Hợp ngữ x86-64 (Assembly)

**Nguồn:** `3- GioiThieuHopNgu.pdf` (46 trang — Thái Hùng Văn, `vanth@uit.edu.vn`). Có bổ sung bảng tổ hợp `movl` & chế độ đánh địa chỉ `D(Rb,Ri,S)` từ `Tuan05-machine-exercise.pdf` (tr. 6–12) để tránh lặp lại ở Chương 3.

## 1. Mục tiêu chương
- Hiểu vai trò của hợp ngữ trong chuỗi biên dịch (`C/C++ → Assembly → Machine code → CPU`) và dịch ngược (`Binary → Disassembler → Assembly`) (`3-GHN`, tr. 3–8).
- Phân biệt rõ 3 trụ cột độc lập: **Syntax** (cú pháp), **ISA** (kiến trúc tập lệnh) và **OS/ABI** (`3-GHN`, tr. 9–11).
- Chuyển đổi qua lại giữa **Intel syntax** (IDA Pro, Ghidra, NASM) và **AT&T syntax** (GCC, GDB, `objdump`) (`3-GHN`, tr. 12, 17, 27).
- Nắm tập thanh ghi x86-64, quy tắc phân rã (`RAX/EAX/AX/AH/AL`) và **zero-extension** (`3-GHN`, tr. 13–16).
- Đọc hiểu các lệnh cơ bản: `MOV`, `LEA`, `PUSH`/`POP`, `ADD`/`SUB`/`INC`/`DEC`, `AND`/`OR`/`XOR`/`SHL`/`SHR`/`SAR`, `CMP`/`TEST`, `Jcc`, `CALL`/`RET`, `SYSCALL` (`3-GHN`, tr. 18–28).
- Nắm bố cục bộ nhớ tiến trình (**Text/Data/BSS/Heap/Stack/Kernel**), **Calling Convention** (`System V AMD64` vs `Microsoft x64`) và **System Call** (`Ring 3 → Ring 0`) (`3-GHN`, tr. 29–46).

---

## 2. Kiến thức trọng tâm ★ (dễ thi)
Căn cứ từ `DeCuong` (`G2.1`, `G3.1`) và slide `3-GHN` / `Tuan05`:
1. ★ **Intel vs AT&T syntax:** đảo ngược thứ tự toán hạng (`dest, src` vs `src, dest`), tiền tố `%` và `$`, hậu tố kích thước `b/w/l/q`, truy cập bộ nhớ `[base+index*scale+disp]` vs `disp(base,index,scale)` (`3-GHN`, tr. 12, 17).
2. ★ **Phân biệt `MOV` vs `LEA`:** `MOV` đọc bộ nhớ (dereference), `LEA` chỉ tính địa chỉ hiệu dụng và **không sửa cờ `RFLAGS`** (`3-GHN`, tr. 19; `Tuan05`, tr. 10).
3. ★ **Chế độ đánh địa chỉ `D(Rb,Ri,S)`** = `Mem[Reg[Rb] + S*Reg[Ri] + D]` với `S ∈ {1, 2, 4, 8}` (`Tuan05`, tr. 9, 17).
4. ★ **Zero-extension khi ghi vào thanh ghi 32-bit** (vd `mov eax, 0` hay `xor eax, eax` tự xóa 32 bit cao của `RAX`) (`3-GHN`, tr. 16, 22).
5. ★ **Quy tắc cấm memory-to-memory** trong 1 lệnh `mov` (`3-GHN`, tr. 18; `Tuan05`, tr. 8).
6. ★ **System V AMD64 vs Windows x64:** thứ tự thanh ghi truyền tham số và shadow space (`3-GHN`, tr. 33–34, 40).

---

## 3. Cơ chế & phương pháp

### 3.1. Chuỗi biên dịch & 3 trụ cột Assembly (`3-GHN`, tr. 5–11)
- **Compiler** (`gcc -S`) → file `.s` (Assembly); **Assembler** (`as`/`nasm`) → file `.o` (Machine code); **Linker** (`ld`) → file thực thi (ELF trên Linux, PE trên Windows). CPU **chỉ thực thi machine code**.
- **3 trụ cột độc lập:**
  1. **Syntax:** Intel/NASM/MASM vs AT&T/GAS.
  2. **ISA / Architecture:** IA-32 (`x86-32`), `x86-64` (`AMD64`), `ARM64`, `RISC-V`.
  3. **OS / ABI:** Linux System V AMD64 vs Microsoft x64 (khác quy ước truyền tham số, syscall numbers và shadow space dù cùng ISA `x86-64`).

### 3.2. Bảng đối chiếu Intel Syntax vs AT&T Syntax (`3-GHN`, tr. 12, 17, 27)
| Tiêu chí | Intel Syntax (IDA, Ghidra, NASM) | AT&T Syntax (GCC, GDB, `objdump`) |
|---|---|---|
| Thứ tự toán hạng | `dest, src` (`mov eax, ebx`) | `src, dest` (`movl %ebx, %eax`) |
| Thanh ghi | Không tiền tố (`rax`, `ebx`) | Tiền tố `%` (`%rax`, `%ebx`) |
| Hằng số (Immediate) | Không tiền tố (`10`, `0x10`) | Tiền tố `$` (`$10`, `$0x10`) |
| Truy cập bộ nhớ | `[base + index*scale + disp]` | `disp(base, index, scale)` |
| Kích thước dữ liệu | `byte`, `word`, `dword`, `qword ptr` | Hậu tố: `b` (1B), `w` (2B), `l` (4B), `q` (8B) |

### 3.3. Tập thanh ghi x86-64 & Zero-Extension (`3-GHN`, tr. 13–16)
![Phân rã thanh ghi RAX và 16 thanh ghi x86-64](../hinh/ch02_registers_hierarchy.png)
*Cách đọc hình:* Phần trên cho thấy các thanh ghi con chồng lấp nhau (`AL` là byte 0, `AH` là byte 1, `AX` là 2 byte thấp, `EAX` là 4 byte thấp). Ghi vào `EAX` tự động xóa sạch 32 bit cao của `RAX` (zero-extension), còn ghi vào `AX`/`AH`/`AL` **không** xóa các bit cao hơn. Phần dưới tóm tắt 16 thanh ghi đa dụng theo System V AMD64 ABI.

Ngoài GPR còn có:
- **Con trỏ lệnh:** `RIP` / `EIP` (trỏ tới lệnh kế tiếp — mục tiêu của control-flow hijacking).
- **Thanh ghi cờ:** `RFLAGS` / `EFLAGS` (các cờ quan trọng `ZF`, `SF`, `CF`, `OF` — chi tiết ở Chương 3, mục 3.1).

### 3.4. Chế độ đánh địa chỉ & tổ hợp toán hạng (`Tuan05`, tr. 6–9; `3-GHN`, tr. 18)
- **3 loại toán hạng:** Immediate (`$0x400`), Register (`%eax`), Memory (`0x100`, `(%eax)`).
- **Dạng tổng quát AT&T:** `D(Rb, Ri, S)` $\leftrightarrow$ `Mem[Reg[Rb] + S * Reg[Ri] + D]`:
  - `D`: displacement (hằng số 1/2/4 byte).
  - `Rb`: base register (bất kỳ GPR nào).
  - `Ri`: index register (bất kỳ GPR nào, **trừ `%rsp`/`%esp`**).
  - `S`: scale factor $\in \{1, 2, 4, 8\}$ (khớp kích thước phần tử `char/short/int/long`).
- **Quy tắc vàng bộ nhớ:** `mov` **không** cho phép cả `src` và `dest` đều là bộ nhớ. Muốn chép `mem1 ← mem2` phải qua thanh ghi trung gian.
- **Kích thước phải khớp hậu tố** trong AT&T (vd `movl %eax, %bl` là **lỗi** vì `%eax` 4B còn `%bl` 1B).

### 3.5. Nhóm lệnh cốt lõi (`3-GHN`, tr. 18–26; `Tuan05`, tr. 10–12)
| Nhóm | Lệnh (AT&T) | Ý nghĩa / Lưu ý |
|---|---|---|
| Dữ liệu | `movq src, dst` | Chép dữ liệu; có truy cập RAM nếu toán hạng là bộ nhớ |
| Địa chỉ | `leaq src, dst` | Tính địa chỉ hiệu dụng, **không** đọc RAM, **không** đổi cờ `RFLAGS`; hay dùng tính `a + k*b + d` |
| Stack | `pushq src` / `popq dst` | `push`: `RSP -= 8; [RSP] = src`. `pop`: `dst = [RSP]; RSP += 8` (IA32: ±4 byte) |
| Số học 2 toán hạng | `add`, `sub`, `imul` | `dst = dst op src` (cẩn thận `subl %ebx, %eax` là `eax = eax - ebx`!) |
| Số học 1 toán hạng | `inc`, `dec`, `neg`, `not` | `inc`/`dec` **không** sửa cờ `CF` |
| Bitwise & dịch | `and`, `or`, `xor`, `shl`/`sal`, `shr`, `sar` | `shr`: dịch phải luận lý (chèn `0`); `sar`: dịch phải số học (giữ bit dấu). **`xor eax, eax`** ngắn hơn (2B vs 5B) và không chứa byte `0x00` |
| So sánh | `cmp` / `test` | `cmp s2, s1` tính `s1 - s2`; `test s2, s1` tính `s1 & s2` (chi tiết xem Chương 3) |
| Điều khiển | `jmp`, `jX`, `call`, `ret` | `call`: push `RIP` kế tiếp & nhảy; `ret`: pop vào `RIP` (chi tiết xem Chương 4) |

### 3.6. Bố cục bộ nhớ tiến trình & System Call (`3-GHN`, tr. 30–40)
- **Thứ tự từ địa chỉ thấp → cao:** `Text/Code [R-X]` → `Data [RW-]` → `BSS [RW-]` → `Heap [RW-]` (mọc lên) … `Stack [RW-]` (mọc xuống) → `Kernel Space [Ring 0]`.
- **DEP/NX bit:** ngăn vùng có quyền ghi (`W`) đồng thời có quyền thực thi (`X`) để chống chạy shellcode trên Stack/Heap.
- **Buffer Overflow (`3-GHN`, tr. 32):** ghi tràn mảng cục bộ `buf` đè lên `Saved RBP` và `Return Address`; khi `ret` chạy, CPU nạp địa chỉ bị đè vào `RIP` → chiếm quyền điều khiển.
- **System Call (`3-GHN`, tr. 36–40):** khác **function call** (chỉ trong User Space), `syscall` chuyển đặc quyền từ **Ring 3 → Ring 0**.
  - **Linux x86-64 (`syscall`):** `RAX` = số hiệu (`write = 1`, `execve = 59`, `exit = 60`), tham số: `RDI, RSI, RDX, ...`.
  - **Linux x86-32 (`int 0x80`):** `EAX` = số hiệu (`write = 4`, `exit = 1`), tham số: `EBX, ECX, EDX`.
  - **Calling Convention x86-64:** xem bảng so sánh chi tiết Linux System V AMD64 vs Windows x64 (`3-GHN`, tr. 34, 40) và đối chiếu IA32 vs x86-64 ở **Chương 5, mục 3.1**.

---

## 4. Ví dụ giải từng bước

### Ví dụ 1: Đọc chế độ đánh địa chỉ (`Tuan05`, tr. 17, Bài tập 1)
Cho `%eax = 0x100`, `%ecx = 0x1`, `%edx = 0x3`. Bộ nhớ: `[0x100]=0xFF`, `[0x104]=0xAB`, `[0x108]=0x13`, `[0x10C]=0x11`.

| Lệnh `movl X, %ebx` | Địa chỉ hiệu dụng | Giá trị nạp vào `%ebx` |
|---|---|---|
| `%eax` | (thanh ghi) | `0x100` |
| `$0x108` | (hằng số) | `0x108` |
| `0x104` | `0x104` | `0xAB` |
| `(%eax)` | `0x100` | `0xFF` |
| `9(%eax, %edx)` | `0x100 + 0x3 + 9 = 0x10C` | `0x11` |

### Ví dụ 2: Vòng lặp tính tổng `10 + 9 + … + 1` (`3-GHN`, tr. 28)
```asm
; AT&T syntax (x86-64)
xorl %eax, %eax      ; %eax = 0 (biến sum), xóa 32 bit cao của %rax
movl $10, %ecx       ; %ecx = 10 (biến đếm i)
loop_start:
  addl %ecx, %eax    ; %eax += %ecx
  decl %ecx          ; %ecx -= 1 (cập nhật cờ ZF)
  jnz loop_start     ; nếu %ecx != 0 (ZF == 0) thì lặp tiếp
```
- Vòng 1: `eax = 0+10 = 10`, `ecx = 9` (`ZF=0`) → lặp.
- …
- Vòng 10: `eax = 54+1 = 55`, `ecx = 0` (`ZF=1`) → thoát. Kết quả: **`%eax = 55`**.

### Ví dụ 3: So sánh biên dịch `mul12(int x)` (`Tuan05`, tr. 10) với `gcc -O1` (15.2.0)
```asm
# Slide (IA32):
leal (%eax,%eax,2), %eax   # t = x + 2*x = 3*x
sall $2, %eax              # t <<= 2 = 12*x

# gcc -O1 trên Linux x86-64 (objdump -d):
11b2: f3 0f 1e fa    endbr64                  # Intel CET landing pad (GCC 15)
11b6: 8d 04 7f       lea    (%rdi,%rdi,2),%eax # tham số x ở %rdi (System V x64)
11b9: c1 e0 02       shl    $0x2,%eax          # eax = 12*x; tự zero-extend lên %rax
11bc: c3             ret                       # trả về 84 với x=7
```
*Ghi chú khác biệt:* `gcc 15.2.0` sinh thêm `endbr64` (bảo vệ nhánh gián tiếp), `objdump` bỏ hậu tố `l`, và trên x86-64 tham số `x` nằm ở `%rdi` thay vì `%eax`.

---

## 5. Lỗi hay nhầm
- **Ngược thứ tự phép trừ/so sánh AT&T vs Intel:** `subl %ebx, %eax` tính `%eax - %ebx`, ngược với Intel `sub eax, ebx`.
- **Quên dấu `$` trước hằng số trong AT&T:** `movl 0x104, %ebx` là đọc **giá trị tại địa chỉ** `0x104`, không phải gán hằng số `0x104`.
- **Nhầm `lea` có đọc RAM:** `leaq 8(%rbx), %rax` chỉ tính `%rbx + 8`, ngay cả khi `%rbx = 0` cũng **không** gây segfault.
- **Lệnh `mov` trong slide `Tuan05` tr. 7:** trong 5 lệnh `movl %eax,%ebx`, `movb $123,%bl`, `movl %eax,%bl`, `movb $3,(%ecx)`, `mov (%eax),%bl` thì **`movl %eax, %bl` KHÔNG hợp lệ** do lệch kích thước (4B vs 1B); 4 lệnh còn lại hợp lệ.
- **Lỗi `sall %ecx, %eax` (`Tuan05`, tr. 27 Bonus):** trên x86, số bit dịch động bắt buộc nằm ở thanh ghi **8-bit `%cl`** (byte thấp của `%ecx`), nên đúng phải là **`sall %cl, %eax`** và **`sarl %cl, %eax`**. Hàm C tương ứng: `return (x >> n) & 1;` (trích bit thứ `n` của `x`).

---

## 6. Tóm tắt công thức / lệnh
- Địa chỉ bộ nhớ AT&T: `D(Rb, Ri, S)` = `Rb + S*Ri + D` (`S ∈ {1,2,4,8}`, `Ri ≠ %rsp/%esp`).
- Intel ↔ AT&T: `op dst, src` ↔ `op{b,w,l,q} src, dst`.
- Linux x86-64 Syscall: `RAX = ID` (`write=1`, `execve=59`, `exit=60`), args: `RDI, RSI, RDX`.
- Linux x86-32 Syscall: `EAX = ID` (`write=4`, `exit=1`), args: `EBX, ECX, EDX`, lệnh `int 0x80`.

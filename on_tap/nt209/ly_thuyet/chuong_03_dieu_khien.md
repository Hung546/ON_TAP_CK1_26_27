# Chương 3: Điều khiển luồng mức máy (Control Flow)

**Nguồn:** `Tuan04-machine-control.pdf` (53 trang — ThS. Đỗ Thị Thu Hiền, `hiendtt@uit.edu.vn`) + lọc các bài tập mới từ `Tuan05-machine-exercise.pdf` (30 trang).
**Cú pháp slide:** **AT&T syntax**, chủ yếu **IA32** (32-bit); riêng phần `SetX` và `CMOV` (`Tuan04`, tr. 46–50) dùng **x86-64**.

## 1. Mục tiêu chương
- Giải thích cơ chế 4 **condition codes** (`CF`, `ZF`, `SF`, `OF`) khi được gán ngầm (số học) hoặc tường minh (`cmp`, `test`) (`Tuan04`, tr. 5–10).
- Đọc và viết cặp lệnh `cmpl`/`testl` + nhảy có điều kiện `jX` cho cả số **có dấu** (`jg/jge/jl/jle`) và **không dấu** (`ja/jb`) (`Tuan04`, tr. 13–15).
- Chuyển đổi qua lại giữa C và hợp ngữ cho `if/else`, `if` lồng nhau, `do-while`, `while` (2 kiểu biên dịch `-Og` và `-O1`), `for` (`Tuan04`, tr. 16–42).
- Hiểu địa chỉ nhảy tương đối (**PC-relative**), lệnh **`setX`** và chuyển dữ liệu có điều kiện **`cmovX`** cùng các trường hợp không nên dùng `cmovX` (`Tuan04`, tr. 43–50).
- Giải thành thạo các bài tập đọc hợp ngữ trong `Tuan05` (Bài tập 2, 7, Assignment 2, Assignment 3, Bonus).

---

## 2. Kiến thức trọng tâm ★ (dễ thi)
Căn cứ `DeCuong` (`G2.1`, `G3.1`) và lượng bài tập chiếm tỷ trọng lớn ở `Tuan04`–`Tuan05`:
1. ★ **Thứ tự toán hạng của `cmpl src2, src1`:** kiểm tra `src1` so với `src2` (tính ngầm `src1 - src2`) (`Tuan04`, tr. 9, 14).
2. ★ **Phân biệt nhảy có dấu vs không dấu:** `jg/jge/jl/jle` (dùng `SF`, `OF`, `ZF`) vs `ja/jb` (dùng `CF`, `ZF`) (`Tuan04`, tr. 13).
3. ★ **Dịch ngược `if/else` và `if (a && b)` / `if (a || b)`** (short-circuit) sang/từ mã goto (`Tuan04`, tr. 19–25).
4. ★ **Hai cách biên dịch `while`:** *jump-to-middle* (`-Og`) vs *guarded-do* (`-O1`) (`Tuan04`, tr. 31–35).
5. ★ **Đọc bảng trace thanh ghi/ô nhớ** (Assignment 3, `Tuan05`, tr. 25) và **tìm lỗi hợp ngữ** (Bài tập 7 & Bonus, `Tuan05`, tr. 23, 27).

> [!NOTE]
> **Phạm vi slide về `switch`:** Đề cương (`DeCuong`, tr. 4) có nhắc cấu trúc `switch`, nhưng **cả `Tuan04` lẫn `Tuan05` đều không có slide về `switch` / jump table**. Dưới đây có ghi chú ngắn gọn `[Bổ sung]` để tham khảo, còn trọng tâm thi bám theo slide.

---

## 3. Cơ chế & phương pháp

### 3.1. Condition Codes (`CF`, `ZF`, `SF`, `OF`) (`Tuan04`, tr. 7–10)
Là 4 bit trạng thái trong `%eflags` / `%rflags`:
- **`CF` (Carry Flag):** phát sinh bit nhớ/mượn ở MSB — dùng cho **tràn số không dấu**.
- **`ZF` (Zero Flag):** `1` nếu kết quả phép toán bằng `0`.
- **`SF` (Sign Flag):** `1` nếu kết quả âm (bit dấu = `1`).
- **`OF` (Overflow Flag):** `1` nếu **tràn số bù 2 (có dấu)**. Với `add` ($t = a + b$): `(a>0 && b>0 && t<0) || (a<0 && b<0 && t>=0)`.

Cách gán:
- **Gán ngầm:** hầu hết lệnh số học/logic (`add`, `sub`, `and`, `xor`, `shl`...). **Ngoại lệ:** `leal`/`leaq` **không** cập nhật condition codes!
- **Gán tường minh (không lưu kết quả):**
  - `cmpl b, a` $\leftrightarrow$ tính ngầm `a - b`.
  - `testl b, a` $\leftrightarrow$ tính ngầm `a & b`. Thường dùng `testl %eax, %eax` để kiểm tra `%eax == 0` / `< 0` / `> 0`.

### 3.2. Lệnh nhảy có điều kiện `jX` (`Tuan04`, tr. 13–15)
| Lệnh | Điều kiện cờ | Ý nghĩa sau `cmpl src2, src1` |
|---|---|---|
| `jmp` | `1` | Nhảy không điều kiện |
| `je` / `jz` | `ZF` | `src1 == src2` (hoặc `== 0` sau `test`) |
| `jne` / `jnz` | `~ZF` | `src1 != src2` |
| `js` / `jns` | `SF` / `~SF` | Âm / không âm |
| `jg` / `jnle` | `~(SF ^ OF) & ~ZF` | `src1 > src2` (có dấu) |
| `jge` / `jnl` | `~(SF ^ OF)` | `src1 >= src2` (có dấu) |
| `jl` / `jnge` | `SF ^ OF` | `src1 < src2` (có dấu) |
| `jle` / `jng` | `(SF ^ OF) \| ZF` | `src1 <= src2` (có dấu) |
| `ja` | `~CF & ~ZF` | `src1 > src2` (không dấu) |
| `jb` | `CF` | `src1 < src2` (không dấu) |

**Mã hóa địa chỉ nhảy (`Tuan04`, tr. 43–44):** thường dùng **PC-relative** = `địa chỉ đích - địa chỉ lệnh ngay sau lệnh jmp`. (Hỗ trợ code độc lập vị trí).

### 3.3. Mẫu chuyển mã `if/else` và vòng lặp (`Tuan04`, tr. 19–39)
![Lưu đồ if/else, while jump-to-middle và while guarded-do](../hinh/ch03_control_flow.png)
*Cách đọc hình:* Hợp ngữ **không** có cấu trúc `if` hay `loop`. Mọi nhánh và vòng lặp đều quy về `cmp/test` + nhảy có điều kiện (`jX`). Đặc biệt, `while` được biên dịch theo **jump-to-middle** (`-Og`) để nhảy xuống kiểm tra điều kiện trước, hoặc **guarded-do** (`-O1`) để chặn sớm trường hợp lặp 0 lần.

- **`if (cond) then; else else_s;`:**
  - Nếu `!cond` thì `jX False`; chạy `then`; `jmp Done`; `False: else_s; Done:`.
- **`do Body; while (Test);`:**
  - `loop: Body; if (Test) goto loop;` (chạy ít nhất 1 lần).
- **`while (Test) Body;`:**
  - **Dạng 1 (`-Og`, Jump-to-middle):** `goto test; loop: Body; test: if (Test) goto loop; done:`.
  - **Dạng 2 (`-O1`, Guarded-do):** `if (!Test) goto done; loop: Body; if (Test) goto loop; done:`.
- **`for (Init; Test; Update) Body;`:**
  - Đổi về `Init; while (Test) { Body; Update; }` rồi áp dụng một trong 2 dạng trên.

### 3.4. `setX` và `cmovX` (`Tuan04`, tr. 45–50)
- **`setX dest`:** gán **1 byte thấp** (vd `%al`) thành `1` hoặc `0` theo cờ; **không đổi 7 byte còn lại**. Luôn đi kèm `movzbl %al, %eax` để xóa phần còn lại của `%rax` (`Tuan04`, tr. 47).
- **`cmovX src, dst`:** `if (X) dst ← src` mà **không rẽ nhánh**, tránh làm gãy pipeline CPU.
  - **3 trường hợp xấu (bad cases) không nên dùng `cmovX` (`Tuan04`, tr. 50):**
    1. Biểu thức tốn kém (`Hard1(x)` và `Hard2(x)` đều bị tính!).
    2. Biểu thức rủi ro (`p ? *p : 0` — nếu tính cả hai sẽ dereference con trỏ `NULL`!).
    3. Biểu thức có tác dụng phụ (`x > 0 ? x *= 7 : x += 3`).

### 3.5. `[Bổ sung]` Cấu trúc `switch` (CS:APP3e §3.6.8)
`[Bổ sung]` Khi có nhiều nhánh `case` dày đặc (vd 4+ nhánh gần liên tiếp), trình biên dịch tạo **jump table** (bảng địa chỉ trong `.rodata`) rồi nhảy gián tiếp `jmp *JT(,%rdi,8)` thay vì chuỗi `cmp/je` tuyến tính. Nếu các giá trị `case` thưa, trình biên dịch có thể dùng cây nhị phân `cmp`.

---

## 4. Ví dụ giải từng bước & đối chiếu `gcc`/`objdump`

### Ví dụ 1: `pcount_while` (`Tuan04`, tr. 33–35) — Đối chiếu `-Og` vs `-O1`
```c
int pcount_while(unsigned int x) {
    int result = 0;
    while (x) { result += x & 0x1; x >>= 1; }
    return result;
}
```
Kết quả `objdump -d` thực tế trên máy (`gcc 15.2.0`, x86-64):
```asm
# gcc -Og (Jump-to-middle — khớp Tuan04 tr. 32!):
401192: mov  $0x0,%eax      # result = 0
401197: jmp  4011a9         # goto test (nhảy vào giữa!)
4011a0: mov  %edi,%edx      # loop: t = x
4011a2: and  $0x1,%edx      #       t = x & 1
4011a5: add  %edx,%eax      #       result += t
4011a7: shr  $1,%edi        #       x >>= 1
4011a9: test %edi,%edi      # test: kiểm tra x == 0?
4011ab: jne  4011a0         #       if (x != 0) goto loop
4011ad: ret

# gcc -O1 (Guarded-do — khớp Tuan04 tr. 34!):
1192: test %edi,%edi        # if (!x) goto done (chặn trường hợp x == 0)
1194: je   11ac
1196: mov  $0x0,%eax        # result = 0
11a0: mov  %edi,%edx        # loop: ... (như trên)
11a9: jne  11a0             # if (x != 0) goto loop
11ab: ret
11ac: mov  $0x0,%eax        # done: return 0
11b1: ret
```
Chạy với `x = 0xB5` (`10110101₂`): có **5 bit `1`** → trả về `5` (khớp `pcount_do` và `pcount_while`).

### Ví dụ 2: `absdiff_c` (`Tuan04`, tr. 49) với `gcc -O1`
```asm
1154: mov   %rdi,%rdx       # rdx = x
1157: sub   %rsi,%rdx       # rdx = x - y
115a: mov   %rsi,%rax       # rax = y
115d: sub   %rdi,%rax       # rax = y - x (giả định mặc định x <= y)
1160: cmp   %rsi,%rdi       # tính x - y
1163: cmovg %rdx,%rax       # nếu x > y thì rax = x - y (không rẽ nhánh!)
1167: ret                   # absdiff_c(3, 10) = 7
```
*So với slide `Tuan04` tr. 49:* slide đặt mặc định `x - y` rồi dùng `cmovle %rdx, %rax`; `gcc 15.2.0` đảo vai trò hai thanh ghi nên dùng `cmovg %rdx, %rax`. Logic hoàn toàn tương đương.

### Ví dụ 3: Giải bảng trace Assignment 3 (`Tuan05`, tr. 25)
Ban đầu: `%ebp = 0x100`, `%eax = 0x2`.

| # | Lệnh | Thanh ghi đổi | Giá trị | Ô nhớ đổi | Giá trị ô nhớ | Giải thích |
|---|---|---|---|---|---|---|
| 1 | `movl $2, -16(%ebp)` | - | - | `0xF0` | `2` | `0x100 - 16 = 0xF0` |
| 2 | `movl $3, -12(%ebp)` | - | - | `0xF4` | `3` | `0x100 - 12 = 0xF4` |
| 3 | `movl $0x1, -4(%ebp)` | - | - | `0xFC` | `1` | `0x100 - 4 = 0xFC` |
| 4 | `movl -4(%ebp), %eax` | `%eax` | `1` | - | - | Đọc `Mem[0xFC] = 1` |
| 5 | `subl $1, %eax` | `%eax` | `0` | - | - | `1 - 1 = 0` |
| 6 | `movl -16(%ebp,%eax,4), %eax` | `%eax` | `2` | - | - | `0x100 + 0*4 - 16 = 0xF0`, đọc `Mem[0xF0] = 2` |
| 7 | `sall $3, %eax` | `%eax` | `16` (`0x10`) | - | - | `2 << 3 = 16` |
| 8 | `movl %eax, -8(%ebp)` | - | - | `0xF8` | `16` (`0x10`) | Ghi `16` vào `0x100 - 8 = 0xF8` |

### Ví dụ 4: Lọc bài tập mới từ `Tuan05`
- **Bài tập 2 (`fun2`, `Tuan05`, tr. 18):** `x=8(%ebp), y=12(%ebp), z=16(%ebp)`. `leal (%edx,%edx,4),%edx` → `5*z`; `addl %edx,%edx` → `10*z`; `xorl %edx,%eax` → **`(x + y) ^ (10 * z)`**. Đã kiểm chứng `gcc -O1`: `fun2(3, 5, 2) = 8 ^ 20 = 28`.
- **Assignment 2 (`Tuan05`, tr. 26):** `result = -4(%ebp)`, `i = -8(%ebp)`, `x = 8(%ebp)`, `max = 12(%ebp)`. Mã C tương ứng:
  ```c
  int result = 0;
  for (int i = x; i < max; i += 2)
      result += (i & 1);
  return result;
  ```

---

## 5. Lỗi hay nhầm
- **Đọc ngược `cmpl $19, -4(%ebp); jg .L3`:** điều kiện **nhảy thoát** là `i > 19`, nên điều kiện **tiếp tục lặp** là `i <= 19` (hoặc `i < 20`).
- **Dùng `jg`/`jl` cho số `unsigned`:** số không dấu `0xFFFFFFFF > 0` (`ja` đúng), nhưng nếu hiểu có dấu là `-1 < 0` (`jg` sai!).
- **Lỗi trong Bài tập 7 (`Tuan05`, tr. 23, `func5`):**
  1. Dòng 2: `movl (%eax), %al` sai kích thước (sửa thành `movb (%eax), %al` hoặc `movsbl`/`movzbl` vì cần cộng 32-bit, nhớ xóa `%eax` trước!).
  2. Dòng 3: `subl $0x48, %eax` nhầm thập phân/hex! `'0'` là **`0x30`** (`48₁₀`), không phải `0x48`.
  3. Dòng 4: `%eax` đã bị ghi đè thành `str[0] - '0'`, không còn là con trỏ `str` nữa; lại ghi vào `%bh` (byte cao) thay vì `%bl`! Cần giữ con trỏ `str` ở thanh ghi khác (vd `%edx`).
  4. Dòng 5: `subl $'0, %ebx` sai cú pháp ký tự AT&T (dùng `$0x30` hoặc `$48`).

---

## 6. Tóm tắt công thức / lệnh
- `cmp b, a`: tính `a - b` (không lưu); `test b, a`: tính `a & b` (không lưu).
- `leal`/`leaq`: **không** thay đổi `CF`, `ZF`, `SF`, `OF`.
- Có dấu: `jg/jge/jl/jle` (`SF, OF, ZF`); Không dấu: `ja/jb` (`CF, ZF`).
- `setX %al` luôn theo sau bởi `movzbl %al, %eax` để xóa 7 byte cao của `%rax`.
- `while`: `-Og` → jump-to-middle; `-O1` → guarded-do.

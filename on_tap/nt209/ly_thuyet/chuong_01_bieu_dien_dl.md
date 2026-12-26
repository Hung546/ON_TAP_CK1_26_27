# Chương 1: Biểu diễn dữ liệu trong máy tính

**Nguồn:** `C2 - Bieu dien DL.pdf` (23 trang — Thái Hùng Văn, `vanth@uit.edu.vn`).

## 1. Mục tiêu chương
- Chuyển đổi thành thạo giữa các hệ cơ số **nhị phân (Binary)**, **bát phân (Octal)**, **thập phân (Decimal)** và **thập lục phân (Hexadecimal)**; cộng/trừ trên hệ 2 và hệ 16 (`C2`, tr. 1–5).
- Nắm đơn vị **bit, byte, word, DWord, QWord**, mô hình dữ liệu (`LP64` / `LLP64`) và thứ tự byte **Little-endian / Big-endian** (`C2`, tr. 5–7).
- Biểu diễn và giải mã **số nguyên không dấu** và **số nguyên có dấu** theo 4 cách: **quá K (excess-K / bias)**, **dấu–lượng (sign-magnitude)**, **bù 1 (ones' complement)**, **bù 2 (two's complement)** (`C2`, tr. 7–13).
- Biểu diễn và tính giá trị **số thực dấu chấm động (floating-point)** chuẩn **IEEE 754** (`FP32`, `FP64`), phân biệt 3 trường hợp giá trị (chuẩn hóa, phi chuẩn hóa, đặc biệt) và hiểu tính chất mất kết hợp/phân phối (`C2`, tr. 13–16).
- Nhận biết các định dạng độ chính xác thấp dùng trong **NPU / AI Hardware** (`FP16`, `BF16`, `FP8`, `MXFP4`, `INT8`, `INT4`) (`C2`, tr. 16–18).
- Hiểu mã hóa ký tự **ASCII**, **Extended ASCII** và **Unicode** (`UTF-8`, `UTF-16`, `UTF-32`) (`C2`, tr. 18–21).

---

## 2. Kiến thức trọng tâm ★ (dễ thi)
Căn cứ từ đề cương (`DeCuong`, CĐR `G1.2`, Buổi 2 & Lab 1 Data Lab) và phần bài tập tổng hợp (`C2`, tr. 22–23):
1. ★ **Little-endian / Big-endian** khi đọc dãy byte ở bộ nhớ thành số 16/32-bit (`C2`, tr. 6–7, 22–23).
2. ★ **Chuyển đổi qua lại số nguyên 8/16/32-bit** giữa thập phân, hex và nhị phân ở các dạng **không dấu, quá K, dấu–lượng, bù 1, bù 2** (`C2`, tr. 8–13).
3. ★ **IEEE 754 FP32 (32-bit):** giải mã chuỗi hex → số thực và mã hóa số thực → 4 byte Little-endian (`C2`, tr. 14–16, 22–23).
4. ★ **Mã ASCII** (`'0' = 0x30`, `'A' = 0x41`, `'a' = 0x61`) và mẹo đổi HOA ↔ thường bằng bit thứ 5 (`0x20`) (`C2`, tr. 18–19).
5. ★ **UTF-8:** xác định độ dài byte từ mã điểm Unicode và mã hóa 2 byte (`C2`, tr. 20).

---

## 3. Cơ chế & phương pháp

### 3.1. Hệ đếm & chuyển đổi cơ số (`C2`, tr. 1–5)
Giá trị của số $a_{n-1}\dots a_1 a_0 . a_{-1}\dots a_{-m}$ trong cơ số $b$:
$$V = \sum_{k=-m}^{n-1} a_k \cdot b^k$$

| Hệ đếm | Cơ số $b$ | Tập chữ số | Ứng dụng chính |
|---|---|---|---|
| Thập phân (Decimal) | 10 | `0–9` | Đời sống |
| Nhị phân (Binary) | 2 | `0, 1` (bit) | Mạch điện tử 2 trạng thái |
| Bát phân (Octal) | 8 | `0–7` | Nén 3 bit → 1 chữ số |
| Thập lục phân (Hex) | 16 | `0–9, A–F` | Nén 4 bit (1 nibble) → 1 chữ số |

- **Đổi nguyên thập phân → cơ số $b$:** chia liên tiếp cho $b$, đọc số dư từ dưới lên ($a_0$ là dư đầu tiên).
- **Đổi phần phân thập phân → cơ số $b$:** nhân liên tiếp với $b$, lấy phần nguyên từ trên xuống ($a_{-1}$ là phần nguyên đầu tiên).
- **Đổi nhị phân ↔ hex:** nhóm đúng **4 bit từ phải sang trái**, không cần nhân chia. Ví dụ: `101111000011100001₂` → `0010 1111 0000 1110 0001₂` = `0x2F0E1`.

### 3.2. Bit, Byte, Word & Endianness (`C2`, tr. 5–7)
- **Bit:** đơn vị nhỏ nhất (`0` hoặc `1`), đánh số từ phải sang trái (`bit 0` là LSB).
- **Byte:** 8 bit; trong mảng byte, chỉ số tăng dần từ trái sang phải gọi là **offset** (`0, 1, 2, …`).
- **Word (kiến trúc vs phần mềm):**
  - Theo phần cứng: độ rộng thanh ghi/ALU/địa chỉ (`32-bit = 4B`, `64-bit = 8B`).
  - Theo mô hình dữ liệu C/ABI:
    - **Windows 64-bit (`LLP64`):** `int = 4B`, `long = 4B`, `pointer = 8B`.
    - **Linux/macOS 64-bit (`LP64`):** `int = 4B`, `long = 8B`, `pointer = 8B`.
    - **32-bit:** `int = 4B`, `pointer = 4B`.
  - Quy ước x86 kinh điển (`C2`, tr. 7): **Word = 2B (16-bit)**, **DWord = 4B (32-bit)**, **QWord = 8B (64-bit)**.
- **Endianness:**
  - **Little-endian (x86/x86-64):** byte thấp (LSB) nằm ở địa chỉ nhỏ hơn.
  - **Big-endian:** byte cao (MSB) nằm ở địa chỉ nhỏ hơn.

![Thứ tự byte Little-endian vs Big-endian và bố cục bit IEEE 754 FP32](../hinh/ch01_endianness_ieee754.png)
*Cách đọc hình:* Phần A cho thấy cùng giá trị 32-bit `0xC0DE00DE` nhưng xếp ngược thứ tự byte giữa Little-endian (`DE 00 DE C0`) và Big-endian (`C0 DE 00 DE`). Phần B minh họa cách tách 32 bit của `0x419C0000` thành `S` (1 bit), `E_raw` (8 bit) và `F` (23 bit).

### 3.3. Biểu diễn số nguyên không dấu & 4 dạng có dấu (`C2`, tr. 7–11)
Với $n$ bit:

| Dạng biểu diễn | Cách biểu diễn số âm / giá trị $x$ | Miền giá trị ($n$ bit) | Số biểu diễn số 0 |
|---|---|---|---|
| **Không dấu (Unsigned)** | Nhị phân thường, đệm `0` bên trái | $0 \dots 2^n - 1$ | 1 (`00…0`) |
| **Quá K (Excess-K / Bias)** | Lưu $x + K$ dưới dạng không dấu | $-K \dots 2^n - K - 1$ | 1 (mẫu bit của $K$) |
| **Dấu–lượng (Sign-Magnitude)** | Bit cao nhất = `1`, $n-1$ bit còn lại = $|x|$ | $-(2^{n-1}-1) \dots +(2^{n-1}-1)$ | 2 (`+0` và `-0`) |
| **Bù 1 (Ones' complement)** | Đảo tất cả các bit của $|x|$ | $-(2^{n-1}-1) \dots +(2^{n-1}-1)$ | 2 (`00…0` và `11…1`) |
| **Bù 2 (Two's complement)** | Lấy bù 1 của $|x|$ rồi cộng `1` | $-2^{n-1} \dots +(2^{n-1}-1)$ | 1 (`00…0`) |

- **Vì sao máy tính dùng bù 2?** Duy nhất một số `0`, và phép cộng/trừ số dương hay âm dùng chung một mạch cộng (bỏ bit nhớ dư vượt quá $n$ bit).
- **Mẹo đổi nhanh số hex sang bù 1/bù 2 (16-bit):** lấy `0xFFFF - val` để đảo bit (bù 1), cộng thêm `1` để được trị tuyệt đối của bù 2 (`C2`, tr. 12–13).

### 3.4. Số thực dấu chấm động IEEE 754 (`C2`, tr. 13–16)
Cấu trúc chung:
$$R = (-1)^S \times M \times 2^E$$

| Chuẩn | Tổng bit | Dấu ($S$) | Số mũ ($E_{\text{raw}}$) | Bias ($K$) | Phần phân ($F$) |
|---|---|---|---|---|---|
| **FP32 (Single)** | 32 | bit 31 (1 bit) | bit 30–23 (8 bit) | 127 | bit 22–0 (23 bit) |
| **FP64 (Double)** | 64 | bit 63 (1 bit) | bit 62–52 (11 bit) | 1023 | bit 51–0 (52 bit) |

**3 trường hợp theo $E_{\text{raw}}$** (`C2`, tr. 15–16):
1. **Chuẩn hóa (Normalized):** $0 < E_{\text{raw}} < E_{\max}$ ($255$ với FP32, $2047$ với FP64):
   $$E = E_{\text{raw}} - \text{Bias}, \qquad M = 1.F \text{ (bit 1 ngầm định)}$$
2. **Phi chuẩn hóa (Denormalized / Subnormal):** $E_{\text{raw}} = 0$:
   $$E = 1 - \text{Bias} \text{ (FP32: } -126\text{)}, \qquad M = 0.F \text{ (không có bit 1 ngầm định)}$$
   Dùng cho `+0`/`-0` (khi $F=0$) và cơ chế **gradual underflow** gần 0.
3. **Đặc biệt (Special):** $E_{\text{raw}} = E_{\max}$:
   - $F = 0 \Rightarrow +\infty$ ($S=0$) hoặc $-\infty$ ($S=1$).
   - $F \neq 0 \Rightarrow \text{NaN}$ (Not a Number: `0/0`, `∞ - ∞`, $\sqrt{-1}$).

**Tính chất đại số & làm tròn (`C2`, tr. 16):**
- Phép cộng/nhân số thực **không có tính kết hợp**: $(a+b)+c \neq a+(b+c)$. Ví dụ FP32: `(1e20 + -1e20) + 3.14 = 3.14`, nhưng `1e20 + (-1e20 + 3.14)` có thể ra `0`.
- Phép nhân **không phân phối** qua phép cộng: $a(b+c) \neq ab + ac$.

### 3.5. Định dạng số trong NPU & phần cứng AI (`C2`, tr. 16–18)
Nhằm giảm băng thông bộ nhớ VRAM và điện năng cho phép nhân–tích lũy ma trận (MAC):

| Kiểu | Bit | Cấu trúc `(S - E - F)` | Đặc điểm & ứng dụng chính |
|---|---|---|---|
| **FP64** | 64 | `1 - 11 - 52` | Mô phỏng khoa học, HPC |
| **FP32** | 32 | `1 - 8 - 23` | Đồ họa 3D, tính toán kỹ thuật chung |
| **FP16** | 16 | `1 - 5 - 10` | Tiết kiệm 50% so với FP32; dải mũ hẹp (`~6e-5` đến `65504`), dễ overflow/underflow |
| **BF16** | 16 | `1 - 8 - 7` | Giữ nguyên **8 bit mũ như FP32** → chống tràn số, chuẩn huấn luyện LLM (TPU, Tensor Cores) |
| **FP8 (E4M3)** | 8 | `1 - 4 - 3` | Chính xác hơn; dùng cho **forward pass** & weights |
| **FP8 (E5M2)** | 8 | `1 - 5 - 2` | Dải mũ rộng hơn; dùng cho **backward pass** & gradients |
| **INT8** | 8 | 8-bit nguyên | Lượng hóa (**quantization**) cho Edge AI / di động |
| **INT4 / MXFP4** | 4 | 4-bit nguyên / block scale | Nén cực hạn chạy LLM inference trên thiết bị (on-device NPU) |

### 3.6. Biểu diễn ký tự: ASCII & Unicode (`C2`, tr. 18–21)
- **ASCII (7-bit chuẩn, lưu trong 1 byte, bit 7 = `0`):** 128 ký tự (`0x00–0x7F`).
  - Điều khiển: `0x00–0x1F`, `0x7F` (`\n = 0x0A`, `\r = 0x0D`, `\t = 0x09`, `\0 = 0x00`).
  - Chữ số `'0'–'9'`: `0x30–0x39` (48–57).
  - Chữ hoa `'A'–'Z'`: `0x41–0x5A` (65–90).
  - Chữ thường `'a'–'z'`: `0x61–0x7A` (97–122).
  - **Đổi HOA ↔ thường:** khác nhau đúng **bit 5** (`0x20 = 32`):
    - Hoa → thường: `c | 0x20` (hoặc `+ 32`).
    - Thường → hoa: `c & ~0x20` (hoặc `- 32`).
- **Unicode (Code Point):** gán mã tĩnh `U+0000` đến `U+10FFFF` (>1.1 triệu ký tự).

| Chuẩn mã hóa | Kích thước/ký tự | Tương thích ASCII | Phụ thuộc Endianness | Ứng dụng phổ biến |
|---|---|---|---|---|
| **ASCII** | 1 byte cố định | Chính nó | Không | Giao tiếp gốc, phần cứng cũ |
| **UTF-8** | 1–4 byte (biến thiên) | **Có (100%)** | Không | Web (HTML/JSON), Linux, macOS |
| **UTF-16** | 2 hoặc 4 byte (Surrogate pair) | Không | **Có** (LE/BE + BOM) | Windows API, Java, JS, C# |
| **UTF-32** | 4 byte cố định | Không | **Có** (LE/BE) | Buffer chuỗi nội bộ |

**Mẫu bit UTF-8** (`C2`, tr. 20) — có tính **tự đồng bộ (self-synchronizing)** vì byte đầu mang số bit `1` liên tiếp chỉ tổng độ dài, các continuation byte luôn bắt đầu bằng `10xxxxxx`:
- `U+0000 – U+007F` (1B): `0xxxxxxx`
- `U+0080 – U+07FF` (2B): `110xxxxx 10xxxxxx`
- `U+0800 – U+FFFF` (3B): `1110xxxx 10xxxxxx 10xxxxxx`
- `U+10000 – U+10FFFF` (4B): `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx`

---

## 4. Ví dụ giải từng bước

### Ví dụ 1: Giải mã dãy 4 byte Little-endian `DE, 00, DE, C0` (`C2`, tr. 22–23, bài 7.1)
1. **Đảo byte** (Little-endian: byte ở offset cao nhất là MSB): `0xC0DE00DE`
   - Nhị phân: `11000000 11011110 00000000 11011110₂`
2. **Không dấu:** `0xC0DE00DE` = `3,235,774,686₁₀`.
3. **Có dấu bù 2:** bit 31 = `1` (âm).
   - Bù 1 = `0xC0DE00DE - 1 = 0xC0DE00DD`.
   - Đảo bit = `0xFFFFFFFF - 0xC0DE00DD = 0x3F21FF22 = 1,059,192,610`.
   - Vậy giá trị = **`-1,059,192,610`**.
4. **IEEE 754 FP32:**
   - $S = 1$ (âm).
   - $E_{\text{raw}} = \texttt{10000001}_2 = 129 \Rightarrow E = 129 - 127 = 2$.
   - $F = \texttt{1011110 00000000 11011110}_2 \Rightarrow M = 1.10111100000000011011110_2$.
   - $R = -1.10111100000000011011110_2 \times 2^2 = -110.11110000000001101111_2 \approx \mathbf{-6.937606}$.

### Ví dụ 2: Mã hóa UTF-8 cho ký tự `'Ư'` (`U+01AF`) (`C2`, tr. 20)
1. `0x01AF = 001 1010 1111₂` (11 bit), thuộc khoảng `U+0080 – U+07FF` → dùng mẫu **2 byte**: `110xxxxx 10xxxxxx`.
2. Điền 5 bit cao (`00110`) vào byte 1: `11000110₂ = 0xC6`.
3. Điền 6 bit thấp (`101111`) vào byte 2: `10101111₂ = 0xAF`.
4. Kết quả lưu trong bộ nhớ: **`C6 AF`**.

---

## 5. Lỗi hay nhầm & lưu ý đối chiếu slide
- **Quên đảo byte khi đọc Little-endian:** hay đọc thẳng `DE 00 DE C0` thành `0xDE00DEC0` thay vì `0xC0DE00DE`.
- **Nhầm `E = 1 - Bias` cho số chuẩn hóa:** công thức `1 - Bias` chỉ áp dụng khi `E_raw = 0` (subnormal), còn khi `0 < E_raw < E_max` dùng `E_raw - Bias`.
- **Nhầm bit dấu bù 2:** số `1000` (4-bit bù 2) là `-8`, không phải `-0`.
- **Ghi chú lỗi in ấn trong slide gốc `C2 - Bieu dien DL.pdf`:**
  - **Trang 7 (mục 2.4 Double Word):** slide ghi kết quả Little-endian là `0x11C07EA` (thiếu số `0` sau `0x`), đúng phải là `0x011C07EA` (gồm 4 byte tại offset 5–8: `EA, 07, 1C, 01`).
  - **Trang 11 (Ví dụ 3, dấu–lượng của `-100d`):** slide ghi đúng `100d = 64h`, nhưng dòng dưới lại chép nhầm thành `80000096h` (dãy byte `96, 00, 00, 80`) — thực chất `96` là nhầm decimal/hex (`0x64 = 100`, `0x96 = 150`). Đáp án đúng phải là **`0x80000064`** (dãy byte Little-endian: `64, 00, 00, 80`).
  - **Trang 10 (bảng so sánh 3-bit, cột Quá K với `K=2`):** slide ghi `000b → 0`, `001b → 1`, `010b → 0`, `011b → +1`... không nhất quán với phần chữ tr. 8 (tr. 8 đúng: `000b → -2`, `001b → -1`, `010b → 0`, `011b → +1`, `100b → +2`, `101b → +3`, `110b → +4`, `111b → +5`).

---

## 6. Tóm tắt công thức nhanh
- Không dấu $n$-bit: $0 \dots 2^n - 1$.
- Bù 2 $n$-bit: $-2^{n-1} \dots 2^{n-1} - 1$; với mẫu bit $b_{n-1}\dots b_0$: $-b_{n-1} 2^{n-1} + \sum_{k=0}^{n-2} b_k 2^k$.
- Quá $K$: $\text{giá trị} = \text{unsigned} - K$.
- IEEE 754: **Normalized** $(-1)^S (1.F)_2 2^{E_{\text{raw}}-\text{Bias}}$; **Subnormal** $(-1)^S (0.F)_2 2^{1-\text{Bias}}$; **Bias** = `127` (FP32) / `1023` (FP64) / `15` (FP16) / `127` (BF16).
- ASCII: `'0' = 0x30`, `'A' = 0x41`, `'a' = 0x61`, đổi hoa/thường bằng bit `0x20`.

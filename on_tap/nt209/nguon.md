# Nguồn tài liệu & Nhật ký kiểm chứng — NT209 (Lập trình hệ thống)

## 1. Phạm vi & thông tin đề cương
- **Môn học:** NT209 — Lập trình hệ thống (*Computer System Programming*), 3 tín chỉ (2 LT + 1 TH), Khoa Mạng máy tính và Truyền thông (UIT, ĐHQG-HCM).
- **Giảng viên biên soạn đề cương:** TS. Phạm Văn Hậu (`haupv@uit.edu.vn`, 14/10/2022).
- **Đánh giá:** Giữa kỳ 30% (`A1`), Thực hành 20% (`A2` — Data Lab, Hợp ngữ cơ bản, Reverse Engineering, Bomb Lab, Bufferbomb Lab), Cuối kỳ 50% (`A3`).
- **Giáo trình chính theo đề cương:** Bryant & O'Hallaron (2015), *Computer Systems: A Programmer's Perspective* (3rd ed.); Eagle (2008), *The IDA Pro Book*; Eilam (2011), *Reversing*.
- **Lưu ý quy tắc `PLAN.md`:** **CHỈ** sử dụng 7 file PDF có sẵn trong `/home/hung/UIT/CK1/NT209/` (không dùng nguồn web). **KHÔNG** tạo đề thi luyện tập cho NT209.

## 2. Danh sách nguồn gốc & cú pháp hợp ngữ theo từng slide

| File PDF gốc | Số trang | Tác giả / Email | Cú pháp hợp ngữ & Kiến trúc | Ánh xạ chương |
|---|---|---|---|---|
| `DeCuong.NT209-LapTrinhHeThong-LanDTH.pdf` | 8 | TS. Phạm Văn Hậu | — (đề cương môn học) | Tổng quan (`nguon.md`) |
| `C2 - Bieu dien DL.pdf` | 23 | Thái Hùng Văn (`vanth@uit.edu.vn`) | — (hệ số, bù 2, IEEE 754, NPU, ASCII/UTF) | **Chương 1** |
| `3- GioiThieuHopNgu.pdf` | 46 | Thái Hùng Văn (`vanth@uit.edu.vn`) | **Intel & AT&T song song**, **x86-64** (có nhắc x86-32 `int 0x80`) | **Chương 2** |
| `Tuan04-machine-control.pdf` | 53 | ThS. Đỗ Thị Thu Hiền (`hiendtt@uit.edu.vn`) | **AT&T**, chủ yếu **IA32** (phần `setX`/`cmovX` dùng **x86-64**) | **Chương 3** |
| `Tuan05-machine-exercise.pdf` | 30 | ThS. Đỗ Thị Thu Hiền (`hiendtt@uit.edu.vn`) | **AT&T**, **IA32** (bổ sung addressing mode & bài tập mới) | **Chương 2** (tr. 6–12, 17) & **Chương 3** (bài tập) |
| `Tuan06-machine-procedure.pdf` | 55 | ThS. Đỗ Thị Thu Hiền (`hiendtt@uit.edu.vn`) | **AT&T**, **IA32** (giới thiệu ngắn `%rsp` x86-64) | **Chương 4** |
| `Tuan07-8-9-procedure64-reverse.pdf` | 57 | ThS. Đỗ Thị Thu Hiền (`hiendtt@uit.edu.vn`) | **AT&T**, **x86-64** (`pcount_r` có cả IA32 & x86-64; BT 1–3 là IA32) | **Chương 5** |

**Tổng cộng:** 7 file PDF, **272 trang**. Không có file gốc nào bị sửa, xóa hay đổi tên.

## 3. Thống kê sản phẩm đã tạo

| Chương | File lý thuyết | Số dòng | Hình vẽ (`hinh/`) | Trắc nghiệm JSON / HTML | Số câu | Mức độ (`NB / HAD / VD`) |
|---|---|---|---|---|---|---|
| Ch. 1 | `ly_thuyet/chuong_01_bieu_dien_dl.md` | 176 | `ch01_endianness_ieee754.png` | `chuong_01.json` / `.html` | 35 | 14 / 14 / 7 |
| Ch. 2 | `ly_thuyet/chuong_02_hop_ngu.md` | 141 | `ch02_registers_hierarchy.png` | `chuong_02.json` / `.html` | 35 | 14 / 14 / 7 |
| Ch. 3 | `ly_thuyet/chuong_03_dieu_khien.md` | 175 | `ch03_control_flow.png` | `chuong_03.json` / `.html` | 35 | 14 / 14 / 7 |
| Ch. 4 | `ly_thuyet/chuong_04_thu_tuc_stack.md` | 135 | `ch04_ia32_stack_frame.png` | `chuong_04.json` / `.html` | 35 | 14 / 14 / 7 |
| Ch. 5 | `ly_thuyet/chuong_05_proc64_reverse.md` | 141 | `ch05_x86_64_stack_and_call.png` | `chuong_05.json` / `.html` | 35 | 14 / 14 / 7 |
| **Tổng** | **5 file Markdown** | **768** | **5 ảnh PNG** (script: `hinh/script/make_diagrams.py`) | **5 JSON + 5 HTML** | **175** | **40% / 40% / 20%** |

## 4. Kết quả kiểm chứng

### 4.1. Kiểm chứng `validate_json.py`
Đã cập nhật `on_tap/scripts/validate_json.py` và `on_tap/scripts/build_html.py` để hỗ trợ mã môn `"nt209"` (bỏ mục đề luyện thi cho `nt209` trong `index.html`). Kết quả chạy trên cả 5 file JSON:
- `chuong_01.json`: **✔ PASS** | `questions=35` | `ans={0: 9, 1: 9, 2: 9, 3: 8}` | `levels={'nhan_biet': 14, 'hieu_ap_dung': 14, 'van_dung': 7}`
- `chuong_02.json`: **✔ PASS** | `questions=35` | `ans={0: 9, 1: 9, 2: 9, 3: 8}` | `levels={'nhan_biet': 14, 'hieu_ap_dung': 14, 'van_dung': 7}`
- `chuong_03.json`: **✔ PASS** | `questions=35` | `ans={0: 9, 1: 9, 2: 9, 3: 8}` | `levels={'nhan_biet': 14, 'hieu_ap_dung': 14, 'van_dung': 7}`
- `chuong_04.json`: **✔ PASS** | `questions=35` | `ans={0: 9, 1: 9, 2: 9, 3: 8}` | `levels={'nhan_biet': 14, 'hieu_ap_dung': 14, 'van_dung': 7}`
- `chuong_05.json`: **✔ PASS** | `questions=35` | `ans={0: 9, 1: 9, 2: 9, 3: 8}` | `levels={'nhan_biet': 14, 'hieu_ap_dung': 14, 'van_dung': 7}`
- Không có cảnh báo `longest-option bias` hay tham chiếu chữ cái `A/B/C/D` trong `explanation`.

### 4.2. Kiểm chứng `gcc 15.2.0` & `objdump` (x86-64 Linux)
Đã biên dịch và chạy thực tế bộ ví dụ C (`absdiff_c`, `pcount_do`, `pcount_while`, `mul12`, `fun2`, `func_add`, `swap_l`, `incr`, `call_incr`, `pcount_r`) với `-O1` và `-Og`:
- Kết quả chạy: `absdiff(3,10)=7`, `pcount_do(0xB5)=5`, `pcount_while(0xB5)=5`, `mul12(7)=84`, `fun2(3,5,2)=28`, `func_add(5,6)=11`, `swap_l(15213,18243) -> (18243,15213)`, `call_incr()=33426`, `pcount_r(0xB5)=5`.
- Khác biệt chính so với slide cũ (CS:APP2e / GCC đời trước):
  1. `gcc 15.2.0` chèn **`endbr64`** (Intel CET) đầu mỗi hàm.
  2. `objdump` mặc định lược bỏ hậu tố kích thước (`mov`, `sub`, `add`).
  3. `pcount_while` khớp hoàn toàn slide: `-Og` sinh **jump-to-middle**, `-O1` sinh **guarded-do**.
  4. `call_incr()` với `-O1` được **inline & gập hằng** thành `mov $0x8292, %eax` (`33426`); với `-Og` Ubuntu GCC tự bật **Stack Canary** (`%fs:0x28`, `__stack_chk_fail@plt`).
  5. `pcount_r` không còn tiền tố `rep; ret` như slide cũ.
  6. `absdiff_c` dùng `cmovg` thay vì `cmovle` (chỉ đảo vai trò hai thanh ghi `%rax`/`%rdx`).

### 4.3. Kiểm chứng toán học bằng Python
Toàn bộ câu hỏi tính toán trong `chuong_01.json`..`chuong_05.json` (`verified_by_script: true`) đã được kiểm tra bằng Python (`struct.unpack`/`pack`, phép toán bit, mô phỏng bảng trace Assignment 3, vòng lặp `do-while`/`for`, offset stack frame).

## 5. Lưu ý, phần thiếu tài liệu & lỗi in ấn phát hiện trong slide gốc
1. **Thiếu slide `switch` / jump table:** Đề cương (`DeCuong`, tr. 4) có nhắc cấu trúc `switch`, nhưng không có trong `Tuan04`/`Tuan05`. Chương 3 đã ghi chú rõ và bổ sung tóm tắt ngắn gắn nhãn `[Bổ sung]`.
2. **Thiếu slide các chương cuối đề cương:** Đề cương có các buổi về *Mảng/Struct/Union (Ch. 3.4)*, *Buffer Overflow chuyên sâu (Ch. 3.5)*, *Linking/ELF (Ch. 4)*, *Cache/Memory hierarchy (Ch. 5)* nhưng thư mục `/home/hung/UIT/CK1/NT209/` hiện chỉ có 7 PDF (đến hết Tuần 7–9).
3. **Giới hạn môi trường `gcc -m32`:** Máy thiếu gói multilib 32-bit (`bits/libc-header-start.h: No such file or directory`), nên các ví dụ IA32 được kiểm chứng logic/tay và đối chiếu qua bản x86-64 tương ứng.
4. **Lỗi in ấn trong slide gốc `C2 - Bieu dien DL.pdf`** (đã ghi rõ trong Chương 1, mục 5, không tự ý sửa ngầm):
   - Tr. 7 (`DWord` Little-endian): in thiếu số `0` (`0x11C07EA` thay vì `0x011C07EA`).
   - Tr. 10 (bảng 3-bit cột *Quá K=2*): mâu thuẫn với phần lý thuyết đúng ở tr. 8.
   - Tr. 11 (Ví dụ 3 dấu–lượng của `-100d`): ghi đúng `100d = 64h` nhưng đáp án lại ghi nhầm `80000096h` thay vì `0x80000064`.
5. **Lỗi cố ý trong bài tập `Tuan05`:** Bài tập 7 (`func5`, tr. 23) sai `$0x48` thay vì `$0x30`, `movl (%eax), %al`, ghi đè `%eax`; Bài tập bonus (tr. 27) dùng `sall/sarl %ecx` thay vì `%cl`. Cả hai đã được giải thích chi tiết trong Chương 2 & Chương 3.

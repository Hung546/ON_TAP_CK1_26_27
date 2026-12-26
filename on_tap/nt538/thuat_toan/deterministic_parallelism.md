# Deterministic Parallelism — Knuth Shuffle (Priority Write) & List Contraction

## 1. Ý tưởng thuật toán

**Bài toán:** Thực hiện song song các thuật toán lặp tuần tự có phụ thuộc dữ liệu ngẫu nhiên (điển hình là **Knuth Shuffle / Random Permutation** — hoán vị ngẫu nhiên mảng `A` gồm $n$ phần tử dựa trên mảng số ngẫu nhiên `H` với $H[i] \in [1..i]$) sao cho kết quả và thứ tự phụ thuộc của mọi phép toán **nhất quán hoàn toàn với bản tuần tự** (*deterministic parallelism*). **Đầu vào:** `(A, H, n)`. **Đầu ra:** mảng `A` đã hoán vị giống hệt khi chạy tuần tự. **Mô hình tính toán:** Shared-memory với phép ghi có độ ưu tiên nguyên tử (*atomic priority write*: `max`).

- **[Ý1] Khái niệm Deterministic Parallelism:** Khác với thuật toán *race-free* (cấm mọi xung đột đọc/ghi), thuật toán *deterministic parallel* **có thể có race** (nhiều luồng cùng cập nhật một vị trí nhớ qua phép toán nguyên tử), nhưng đảm bảo mọi lần chạy đều cho **cùng đầu ra và cùng trạng thái trung gian** như bản tuần tự — rất dễ debug.
- **[Ý2] Vì sao Knuth Shuffle tuần tự khó song song trực tiếp:** Bản tuần tự duyệt ngược `i = n` về `1` và gọi `swap(A[H[i]], A[i])`. Hai phép hoán đổi `(i, H[i])` và `(j, H[j])` **không thể** chạy đồng thời nếu chúng chia sẻ chung một chỉ số (ví dụ `H[i] == H[j]` hoặc `H[i] == j`), vì thứ tự sẽ làm sai lệch kết quả so với chạy tuần tự từ lớn đến nhỏ.
- **[Ý3] Giải quyết xung đột bằng Priority Write (`max`):** Ở mỗi vòng lặp, với tất cả các phép swap chưa thực hiện `(i, H[i])`:
  1. Mỗi swap `i` ghi song song chỉ số ưu tiên `i` của mình vào cả hai đầu `R[i]` và `R[H[i]]` bằng phép ghi lấy cực đại (**priority update** `max`).
  2. Vì bản tuần tự thực hiện `i` **lớn hơn trước**, chỉ những swap có `R[i] == i` **và** `R[H[i]] == i` (tức là không có swap lớn hơn nào chạm vào `i` hay `H[i]`) mới được phép chạy song song ở vòng này.
  3. Gom (*pack*) các swap chưa hoàn tất và lặp lại vòng tiếp theo.
- **[Ý4] Mở rộng sang List Contraction (`L5.pptx` s44–46):** Cùng triết lý xử lý theo vòng song song, `L5.pptx` liệt kê *List contraction*, *Tree contraction*, *Comparison sort*, *Convex hull*... Trong List Contraction (cũng được tóm tắt là *random mate* ở `L5.pptx` s3), mỗi vòng chọn ngẫu nhiên một tập nút độc lập (kỳ vọng khoảng $1/4$ số nút mỗi vòng) để co ngắn danh sách liên kết, giải đệ quy trên danh sách nhỏ hơn rồi mở rộng lại để khôi phục thứ hạng. *(Lưu ý: `L5.pptx` chỉ nêu ý tưởng và hình minh họa các vòng Round 1–4 ở s44–46, không cung cấp mã giả chi tiết cho List Contraction.)*

## 2. Mã giả và giải thích

*Nguồn: `L5.pptx` (s21, s24–46).*

**Bản tuần tự Knuth Shuffle (`L5.pptx` s24):**

```text
1. KNUTHSHUFFLE(A, H)
2.   for i <- n down to 1 do
3.     swap(A[H[i]], A[i])
```

**Bản song song Deterministic Knuth Shuffle (`L5.pptx` s38–40):**

```text
4.  while swaps unfinished do
5.    parafor each swap (i, H[i]) do            // [SONG SONG - Priority Write]
6.      R[i]    <- max(R[i], i)                 // (atomic priority update)
7.      R[H[i]] <- max(R[H[i]], i)              // (atomic priority update)
8.    parafor each swap (i, H[i]) do            // [SONG SONG - Execute Winners]
9.      if (R[i] == i and R[H[i]] == i)
10.       swap(A[H[i]], A[i])
11.   pack the unfinished swaps                 // [SONG SONG - Filter/Pack]
```

*(Trước mỗi vòng mới cần đặt lại mảng `R` về `0` cho các chỉ số còn tham gia.)*

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| dòng 2–3 | [Ý2] | Bản tuần tự: ưu tiên tuyệt đối chỉ số `i` lớn chạy trước `i` nhỏ. |
| dòng 4 | [Ý3] | Lặp theo các vòng cho tới khi mọi phép hoán đổi đều hoàn tất. |
| dòng 5–7 | [Ý1], [Ý3] | **Chạy song song (có write race kiểm soát bằng atomic `max`):** mỗi swap đăng ký độ ưu tiên `i` tại 2 ô `R[i]` và `R[H[i]]`. |
| dòng 8–10 | [Ý3] | **Chạy song song (race-free):** chỉ swap thắng tuyệt đối ở cả hai đầu mới thực hiện `swap(A[H[i]], A[i])`. |
| dòng 11 | [Ý3] | **Chạy song song:** dùng `parallel_filter` gom các swap chưa chạy sang vòng kế tiếp. |

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


*Theo `L5.pptx` (s42):*

- **Số vòng lặp (`while`):** Do `H[i]` được chọn ngẫu nhiên đều trong `[1..i]`, phân tích xác suất chứng minh được số vòng hoàn tất là:
  $$T_{\text{rounds}} = \Theta(\log n) \quad \text{với xác suất cao (w.h.p.)}$$
  *(Slide `L5.pptx` s42 chỉ nêu kết quả $\Theta(\log n)$ mà không in đầy đủ chứng minh.)*
- **Chi phí mỗi vòng:**
  - `parafor` ghi `R`: work tỷ lệ với số swap còn lại $k_r$, depth $O(1)$ (hoặc $O(\log n)$ nếu tính cơ chế giải quyết xung đột).
  - `parafor` thực thi swap thắng: work $O(k_r)$, depth $O(1)$.
  - `pack` các swap chưa xong: work $O(k_r)$, depth $O(\log k_r)$.
- **Tổng Work và Span (theo `L5.pptx` s42):**
  - Vì số swap còn lại giảm mạnh qua từng vòng:
    $$W(n) = O(n) \quad \text{(w.h.p.)}$$
    $$D(n) / \text{Span} = O(\log n) \quad \text{(w.h.p.)}$$
  - **Parallelism:** $\dfrac{W(n)}{D(n)} = \Theta\!\left(\dfrac{n}{\log n}\right)$.
- **So với bản tuần tự:** Giữ nguyên tổng work $O(n)$ (**work-efficient**) và giảm mạnh thời gian chạy (theo số liệu thực nghiệm trên slide `L5.pptx` s43: vượt bản tuần tự từ 4 lõi, nhanh hơn 8.5× trên 40 lõi).
- *(Với **List Contraction** theo `L5.pptx` s3: mỗi vòng loại bỏ kỳ vọng $1/4$ số nút $\Rightarrow n_{r+1} \approx \frac{3}{4}n_r \Rightarrow$ số vòng $O(\log_{4/3} n) = O(\log n)$, tổng work $O(n)$ kỳ vọng.)*

## 4. Ví dụ

Dữ liệu đúng theo slide `L5.pptx` s24–40 ($n = 8$):
- `A = [a, b, c, d, e, f, g, h]` (chỉ số 1..8)
- `H = [1, 1, 2, 4, 2, 3, 4, 2]` (tức là các cặp swap `(i, H[i])`: `(1,1), (2,1), (3,2), (4,4), (5,2), (6,3), (7,4), (8,2)`).

**Chạy tay Vòng 1:**
1. **Dòng 5–7 — Priority write `max` ([Ý3]):**
   - `R[1] = max(1, 2) = 2` (từ `i=1, 2`)
   - `R[2] = max(2, 3, 5, 8) = 8` (từ `i=2, 3, 5, 8`)
   - `R[3] = max(3, 6) = 6` (từ `i=3, 6`)
   - `R[4] = max(4, 7) = 7` (từ `i=4, 7`)
   - `R[5] = 5`, `R[6] = 6`, `R[7] = 7`, `R[8] = 8`
   → **`R = [2, 8, 6, 7, 5, 6, 7, 8]`** (khớp hoàn toàn slide `L5.pptx` s39!).
2. **Dòng 8–10 — Kiểm tra swap thắng (`R[i] == i` và `R[H[i]] == i`) ([Ý3]):**
   - `i = 8`: `H[8]=2`, `R[8]=8` và `R[2]=8` → **THẮNG**, `swap(A[2], A[8])` (`b ↔ h`).
   - `i = 7`: `H[7]=4`, `R[7]=7` và `R[4]=7` → **THẮNG**, `swap(A[4], A[7])` (`d ↔ g`).
   - `i = 6`: `H[6]=3`, `R[6]=6` và `R[3]=6` → **THẮNG**, `swap(A[3], A[6])` (`c ↔ f`).
   - Các swap còn lại bị chặn: `i=5` (`R[2]=8≠5`), `i=4` (`R[4]=7≠4`), `i=3` (`R[3]=6≠3`), `i=2` (`R[2]=8≠2`), `i=1` (`R[1]=2≠1`).
   - Mảng `A` sau Vòng 1: **`[a, h, f, g, e, c, d, b]`**.
   *(Ghi chú trung thực: Hình minh họa trên slide `L5.pptx` s40 hiển thị `a h g f e d c b` — bị lệch nhẹ so với kết quả chính xác của 3 phép swap `(8,2), (7,4), (6,3)`. Script kiểm chứng Python xác nhận các vòng tiếp theo chạy `[4, 5]`, `[3]`, `[2]`, `[1]` cho ra kết quả cuối **`[f, a, e, g, h, c, d, b]`**, khớp **chính xác** với bản tuần tự ở slide `L5.pptx` s30!)*

![Deterministic Parallel Knuth Shuffle vòng 1 dùng Priority Write](../hinh/deterministic_knuth_shuffle.png)

*Cách đọc hình: hàng `R` ghi chỉ số ưu tiên lớn nhất cạnh tranh vào mỗi ô; 3 cặp mũi tên cùng màu `(8,2), (7,4), (6,3)` thắng cả hai đầu nên được phép hoán đổi song song ngay trong vòng 1.*

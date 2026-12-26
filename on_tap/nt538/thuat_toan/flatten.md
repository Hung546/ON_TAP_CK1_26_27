# Parallel Flatten (Trải phẳng mảng 2D không đều)

## 1. Ý tưởng thuật toán

**Bài toán:** Cho mảng gồm $n$ mảng con `A[0], A[1], ..., A[n-1]` có độ dài tùy ý $|A[i]|$ khác nhau, ghép nối toàn bộ các phần tử vào một mảng 1 chiều duy nhất `B` mà vẫn bảo toàn thứ tự. **Đầu vào:** `(A, n)`. **Đầu ra:** mảng 1D `B` có tổng độ dài $m = \sum_{i=0}^{n-1} |A[i]|$. **Mô hình tính toán:** Work–Depth / Fork–Join (N-ary `parallel_for`).

- **[Ý1] Vấn đề khi song song hóa:** Không thể ghi song song `A[i]` vào `B` nếu chưa biết trước mảng con `A[i]` bắt đầu tại chỉ số nào trong `B` (vì độ dài các mảng con trước đó khác nhau).
- **[Ý2] Dùng `scan_exclusive` để tính trước vị trí đích (`offset`):**
  1. Tính song song mảng độ dài `S[i] = |A[i]|`.
  2. Chạy `offset = scan_exclusive(S, n)` để biết chính xác vị trí bắt đầu trong `B` của từng mảng con `A[i]` (`offset[i]` = tổng độ dài các mảng con đứng trước `i`).
- **[Ý3] Ghi song song không xung đột (race-free):** Khi đã có `offset[i]`, mọi phần tử `A[i][j]` ghi thẳng vào vị trí duy nhất `B[offset[i] + j]`. Do các khoảng `[offset[i], offset[i] + S[i])` hoàn toàn tách rời, hai vòng `parallel_for` lồng nhau đều chạy song song hoàn toàn mà không có race.
- **[Ý4] So với bản tuần tự:** Tuần tự duyệt lần lượt từng phần tử và tăng con trỏ ghi: $W = \Theta(n + m), D = \Theta(n + m)$. Bản song song giữ nguyên work $W = \Theta(n + m)$ (**work-efficient**) và giảm depth xuống $D = \Theta(\log n)$.

## 2. Mã giả và giải thích

*Nguồn: `L3.pptx` (s23).*

```text
1. Flatten(A, n) {
2.   parallel_for (i = 0 to n - 1)             // [SONG SONG]
3.     S[i] = |A[i]|;
4.   offset = scan_exclusive(S, n);            // [SONG SONG - Prefix Sum]
5.   parallel_for (i = 0 to n - 1) {           // [SONG SONG]
6.     off = offset[i];
7.     parallel_for (j = 0 to S[i] - 1)        // [SONG SONG]
8.       B[off + j] = A[i][j];
9.   }
10.  return B;
11. }
```

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| dòng 2–3 | [Ý2] | **Chạy song song:** đọc độ dài từng mảng con `A[i]` ghi vào `S[i]`. |
| dòng 4 | [Ý1], [Ý2] | **Chạy song song:** gọi `scan_exclusive(S, n)` tạo mảng vị trí bắt đầu `offset`. |
| dòng 5–9 | [Ý3] | **Chạy song song 2 mức:** mọi phần tử `A[i][j]` sao chép độc lập vào `B[offset[i] + j]`. |

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


Đặt $n$ là số mảng con và $m = \sum_{i=0}^{n-1} |A[i]|$ là tổng số phần tử:

- **Dòng 2–3 (`parallel_for` tính `S`):** $W_1 = \Theta(n)$, $D_1 = \Theta(1)$ (N-ary fork).
- **Dòng 4 (`scan_exclusive`):** $W_2 = \Theta(n)$, $D_2 = \Theta(\log n)$ (theo phân tích `prefix_sum.md`).
- **Dòng 5–9 (sao chép song song $m$ phần tử):** $W_3 = \Theta(n + m)$, $D_3 = \Theta(1)$ (N-ary fork).
- **Tổng hợp (tuần tự giữa 3 bước):**
  $$W(n, m) = W_1 + W_2 + W_3 = \Theta(n + m)$$
  $$D(n, m) = D_1 + D_2 + D_3 = \Theta(1) + \Theta(\log n) + \Theta(1) = \Theta(\log n)$$
- **Parallelism:** $\dfrac{W}{D} = \Theta\!\left(\dfrac{n + m}{\log n}\right)$.
- **So với tuần tự:** **Work-efficient** ($\Theta(n + m)$), depth giảm từ $\Theta(n + m)$ xuống $\Theta(\log n)$.

## 4. Ví dụ

Dữ liệu đúng theo slide `L3.pptx` s23 ($n = 5$ mảng con, $m = 17$ phần tử):
- `A[0] = [a0, a1, a2]`
- `A[1] = [b0, b1, b2, b3, b4]`
- `A[2] = [c0, c1]`
- `A[3] = [d0, d1, d2]`
- `A[4] = [e0, e1, e2, e3]`

Chạy tay từng bước:
1. **Dòng 2–3 ([Ý2]):** Tính song song độ dài từng mảng con → `S = [3, 5, 2, 3, 4]`.
2. **Dòng 4 ([Ý2]):** Chạy `scan_exclusive(S, 5)` → `offset = [0, 3, 8, 10, 13]`.
   (Kiểm tra: `offset[0]=0`, `offset[1]=3`, `offset[2]=3+5=8`, `offset[3]=8+2=10`, `offset[4]=10+3=13`, tổng $m = 13 + 4 = 17$.)
3. **Dòng 5–9 ([Ý3]):** Sao chép song song mọi phần tử vào `B[offset[i] + j]`:
   - Ví dụ `b2 = A[1][2]` → ghi vào `B[offset[1] + 2] = B[3 + 2] = B[5]`.
   - Ví dụ `e1 = A[4][1]` → ghi vào `B[offset[4] + 1] = B[13 + 1] = B[14]`.
4. **Kết quả (dòng 10):** `B = [a0, a1, a2, b0, b1, b2, b3, b4, c0, c1, d0, d1, d2, e0, e1, e2, e3]`.

![Minh họa thuật toán Flatten song song dùng scan_exclusive](../hinh/flatten.png)

*Cách đọc hình: mảng con cùng màu ở hàng trên ánh xạ đúng về đoạn liên tiếp cùng màu trong mảng phẳng `B` ở hàng dưới nhờ `offset` tính bởi `scan_exclusive`.*

# Parallel Reduce (Thu gọn song song)

## 1. Ý tưởng thuật toán

**Bài toán:** Cho mảng `A` gồm $n$ phần tử và một phép toán hai ngôi có tính kết hợp (ví dụ phép cộng `+`), tính tổng (hoặc giá trị thu gọn) toàn bộ phần tử trong `A`. **Đầu vào:** `(A, n)`. **Đầu ra:** một giá trị vô hướng $\sum_{i=0}^{n-1} A[i]$. **Mô hình tính toán:** Work–Depth (DAG) và Fork–Join (N-ary `parallel_for` hoặc binary fork `In parallel`).

- **[Ý1] Khai thác tính kết hợp để bỏ phụ thuộc tuần tự:** Bản tuần tự cộng dồn `A[0] + A[1] + ... + A[n-1]` tạo chuỗi phụ thuộc dài $n-1$ (không song song hóa được). Nhờ tính kết hợp `(a+b)+(c+d) = a+b+c+d`, ta có thể gom cặp độc lập để tạo thành cây nhị phân cân bằng có độ cao $\lceil \log_2 n \rceil$.
- **[Ý2] Cách 1 — Giảm kích thước bài toán theo tầng (`parallel_for`):** Ở mỗi vòng, chia mảng `A` thành $n/2$ cặp phần tử liền kề không giao nhau `(A[2i], A[2i+1])`, cộng song song tất cả các cặp vào mảng trung gian `B` có kích thước $n/2$, sau đó gọi đệ quy `reduce(B, n/2)` cho đến khi $n = 1$. Nếu $n$ lẻ thì đệm thêm 1 phần tử (tương đương cộng `0`).
- **[Ý3] Cách 2 — Chia để trị nhị phân (`Divide-and-Conquer`):** Chia mảng `A` thành hai nửa trái (`A[0..n/2-1]`) và phải (`A[n/2..n-1]`), gọi đệ quy song song trên hai nửa để nhận `L` và `R`, rồi kết hợp bằng một phép cộng `L + R`.
- **[Ý4] Không ghi đè dữ liệu gây race:** Mỗi cặp ghi vào một ô riêng biệt `B[i]` (Cách 1) hoặc hai nhánh đệ quy làm việc trên hai đoạn mảng tách rời rồi trả giá trị cục bộ `L, R` (Cách 2), nên hoàn toàn **race-free** (tránh được lỗi *determinacy race* khi nhiều luồng cùng ghi biến `sum`).
- **[Ý5] So với bản tuần tự:** Bản tuần tự có $W(n) = \Theta(n), D(n) = \Theta(n)$. Cả hai bản song song giữ nguyên tổng số phép toán $W(n) = \Theta(n)$ (**work-efficient**) nhưng giảm chiều sâu từ tuyến tính xuống $D(n) = \Theta(\log n)$, cho độ song song lớn và mở rộng tốt theo số lõi $p$ theo cận $T_p \le W/p + D$.

## 2. Mã giả và giải thích

*Nguồn: `Lecture1.pptx` (s15, s20), `L2.pptx` (s8, s38, s40), `L5.pptx` (s13–14).*

**Cách 1 — Giảm kích thước bài toán (mã giả theo slide `L2.pptx` s8):**

```text
1. reduce(A, n) {
2.   if (n == 1) return A[0];
3.   if (n is odd) n = n + 1;
4.   parallel_for i = 0 to n/2 - 1     // [SONG SONG]
5.     B[i] = A[2i] + A[2i+1];
6.   return reduce(B, n/2);
7. }
```

*(Ghi chú: Slide gốc `Lecture1.pptx` s20 và `L2.pptx` s8 viết `parallel_for i=1 to n/2` với `B[i]=A[2i]+A[2i+1]`, dễ lệch chỉ số khi kết hợp với `A[0]` ở dòng 2. Mã giả trên đã chuẩn hóa chỉ số 0-based để khớp hoàn toàn với `return A[0]`.)*

**Cách 2 — Chia để trị nhị phân (mã giả theo slide `L2.pptx` s8):**

```text
1. reduce(A, n) {
2.   if (n == 1) return A[0];
3.   In parallel:                        // [SONG SONG - Fork]
4.     L = reduce(A, n/2);
5.     R = reduce(A + n/2, n - n/2);
6.   return L + R;                       // [Join]
7. }
```

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| Cách 1, dòng 2 | [Ý2] | Điều kiện dừng: còn 1 phần tử thì trả về `A[0]`. |
| Cách 1, dòng 3 | [Ý2] | Nếu $n$ lẻ thì nới $n \leftarrow n+1$ (thực tế coi phần tử đệm là `0`). |
| Cách 1, dòng 4–5 | [Ý1], [Ý2], [Ý4] | **Chạy song song:** $n/2$ phép cộng cặp độc lập, mỗi luồng ghi vào 1 ô `B[i]` riêng biệt. |
| Cách 1, dòng 6 | [Ý2] | Gọi đệ quy trên mảng `B` có kích thước giảm một nửa. |
| Cách 2, dòng 2 | [Ý3] | Điều kiện dừng: mảng 1 phần tử trả về `A[0]`. |
| Cách 2, dòng 3–5 | [Ý1], [Ý3], [Ý4] | **Chạy song song (Fork):** hai nhánh đệ quy trái/phải xử lý hai vùng nhớ tách rời. |
| Cách 2, dòng 6 | [Ý3] | **Join:** chờ cả `L` và `R` hoàn tất rồi cộng kết quả `L + R`. |

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


Với cả hai cách (giả sử $n$ là lũy thừa của 2 để biểu diễn gọn):

- **Work $W(n)$:**
  - Cách 1: $W(n) = W(n/2) + \Theta(n)$, với $W(1) = \Theta(1)$.
    Áp dụng **Master Theorem** với $a = 1, b = 2 \Rightarrow \log_b a = 0$, $f(n) = \Theta(n) = \Omega(n^{0+\epsilon})$ ($\epsilon = 1$) và điều kiện chính quy $1 \cdot (n/2) \le c \cdot n$ ($c = 1/2 < 1$) $\Rightarrow$ **Trường hợp 3:**
    $$W(n) = \Theta(n)$$
    (Cụ thể số phép cộng: $n/2 + n/4 + \dots + 1 = n - 1$.)
  - Cách 2: $W(n) = 2W(n/2) + \Theta(1)$, với $W(1) = \Theta(1)$.
    Áp dụng **Master Theorem** với $a = 2, b = 2 \Rightarrow \log_b a = 1$, $f(n) = \Theta(1) = O(n^{1-\epsilon})$ ($\epsilon = 1$) $\Rightarrow$ **Trường hợp 1:**
    $$W(n) = \Theta(n)$$

- **Depth / Span $D(n)$:**
  - Cách 1 (với `parallel_for` N-ary fork có depth $O(1)$):
    $$D(n) = D(n/2) + \Theta(1) \Rightarrow a=1, b=2, \log_b a=0, f(n)=\Theta(1)=\Theta(n^0\log^0 n)$$
    Theo **Trường hợp 2** ($k=0$): $D(n) = \Theta(\log n)$.
    *(Nếu tính trong mô hình **binary forking**, vòng `parallel_for` kích thước $n/2$ tốn $\Theta(\log n)$ depth nên $D(n) = D(n/2) + \Theta(\log n) = \Theta(\log^2 n)$.)*
  - Cách 2 (cả N-ary lẫn binary forking):
    $$D(n) = \max(D(n/2), D(n/2)) + \Theta(1) = D(n/2) + \Theta(1) \Rightarrow D(n) = \Theta(\log n)$$

- **Parallelism ($W/D$) và so sánh tuần tự:**
  - $\text{Parallelism} = \dfrac{W(n)}{D(n)} = \Theta\!\left(\dfrac{n}{\log n}\right)$.
  - So với tuần tự ($W = \Theta(n), D = \Theta(n)$): **giữ nguyên Work** (work-efficient), giảm Depth từ tuyến tính xuống lôgarit.

## 4. Ví dụ

Cho mảng `A = [1, 3, 2, 6, 5, 4, 8, 7]` ($n = 8$, ví dụ từ `Lecture1.pptx` s20, s26). Chạy tay theo Cách 1:

1. **Khởi tạo ($n=8$):** Gọi `reduce(A, 8)` (dòng 1). $n \ne 1$ (dòng 2), $n$ chẵn (dòng 3).
2. **Round 1 (dòng 4–5, [Ý2], [Ý4]):** 4 phép cộng chạy song song tạo `B` ($n/2 = 4$):
   - `B[0] = A[0] + A[1] = 1 + 3 = 4`
   - `B[1] = A[2] + A[3] = 2 + 6 = 8`
   - `B[2] = A[4] + A[5] = 5 + 4 = 9`
   - `B[3] = A[6] + A[7] = 8 + 7 = 15`
   Gọi đệ quy `reduce([4, 8, 9, 15], 4)` (dòng 6).
3. **Round 2 (dòng 4–5, [Ý2]):** 2 phép cộng chạy song song tạo `B'` ($n = 2$):
   - `B'[0] = 4 + 8 = 12`
   - `B'[1] = 9 + 15 = 24`
   Gọi đệ quy `reduce([12, 24], 2)` (dòng 6).
4. **Round 3 (dòng 4–5, [Ý2]):** 1 phép cộng tạo `B''` ($n = 1$):
   - `B''[0] = 12 + 24 = 36`
   Gọi đệ quy `reduce([36], 1)` (dòng 6) → dòng 2 trả về **36**.
5. **Tổng kết:** Work $W(8) = 4 + 2 + 1 = 7 = n - 1$, Depth $D(8) = 3 = \log_2 8$.

![Cây nhị phân song song Parallel Reduce trên mảng 8 phần tử](../hinh/parallel_reduce.png)

*Cách đọc hình: đi từ đáy (mảng đầu vào `A`) lên đỉnh qua 3 tầng Round 1–3; mỗi vòng tròn `+` là một phép cộng độc lập trong cùng một tầng và có thể thực thi đồng thời.*

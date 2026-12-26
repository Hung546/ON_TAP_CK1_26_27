# Parallel Fibonacci (Dãy Fibonacci bằng Fork–Join)

## 1. Ý tưởng thuật toán

**Bài toán:** Tính số Fibonacci thứ $n$ với định nghĩa $F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)$. **Đầu vào:** số nguyên không âm $n$. **Đầu ra:** giá trị $F(n)$. **Mô hình tính toán:** Fork–Join (binary forking) / Work–Depth.

- **[Ý1] Khai thác song song từ hai lời gọi đệ quy:** Hai bài toán con `F(n-1)` và `F(n-2)` hoàn toàn độc lập về dữ liệu, không chia sẻ vùng nhớ ghi, nên có thể chạy song song (`In parallel` / `cilk_spawn`) rồi cộng kết quả khi cả hai hoàn thành.
- **[Ý2] Minh họa hạn chế của song song hóa ngây thơ:** Thuật toán cho depth tuyến tính $\Theta(n)$ (rất nhỏ so với work mũ), tạo độ song song cực lớn. Tuy nhiên, nó tính đi tính lại cùng một bài toán con (`F(n-2)`, `F(n-3)`...) dẫn đến tổng số phép toán tăng theo hàm mũ $\Theta(\phi^n)$ với $\phi = \frac{1+\sqrt{5}}{2} \approx 1.618$.
- **[Ý3] Không work-efficient:** Bản tuần tự tối ưu (vòng lặp/quy hoạch động) chỉ tốn $W = \Theta(n)$. Do đó, Parallel Fibonacci ngây thơ chỉ là ví dụ kinh điển minh họa khái niệm Work–Depth và DAG Fork–Join chứ không nên dùng trực tiếp trong thực tế nếu không dùng nhân ma trận song song $O(\log n)$ hoặc quy hoạch động.

## 2. Mã giả và giải thích

*Nguồn: `L2.pptx` (s35).*

```text
1. int F(int n) {
2.   if (n <= 1) return n;
3.   else {
4.     In parallel:                  // [SONG SONG - Fork]
5.       int A = F(n - 1);
6.       int B = F(n - 2);
7.     return A + B;                 // [Join]
8.   }
9. }
```

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| dòng 2 | [Ý1] | Điều kiện dừng: trả về `0` khi $n=0$, `1` khi $n=1$. |
| dòng 4–6 | [Ý1], [Ý2] | **Chạy song song (Fork):** sinh hai tác vụ độc lập `F(n-1)` và `F(n-2)` (không có race). |
| dòng 7 | [Ý1] | **Join:** đợi cả `A` và `B` xong rồi trả về `A + B`. |

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


- **Work $W(n)$:**
  $$W(n) = W(n-1) + W(n-2) + \Theta(1), \quad W(0) = W(1) = \Theta(1)$$
  Giải phương trình đặc trưng $r^2 - r - 1 = 0$ thu được nghiệm dương $\phi = \dfrac{1+\sqrt{5}}{2} \approx 1.618$. Do số lời gọi chính xác là $C(n) = 2F(n+1) - 1$, ta có:
  $$W(n) = \Theta(\phi^n) \approx \Theta(1.618^n)$$
  *(Không thể dùng Master Theorem vì kích thước bài toán giảm theo phép trừ $n-1, n-2$ thay vì chia tỉ lệ $n/b$.)*

- **Depth / Span $D(n)$:**
  $$D(n) = \max\big(D(n-1),\, D(n-2)\big) + \Theta(1) = D(n-1) + \Theta(1)$$
  Giải truy hồi tuyến tính với $D(0) = D(1) = \Theta(1)$:
  $$D(n) = \Theta(n)$$

- **Parallelism ($W/D$) và so sánh tuần tự:**
  - $\text{Parallelism} = \dfrac{W(n)}{D(n)} = \Theta\!\left(\dfrac{\phi^n}{n}\right)$ (độ song song rất cao nhưng do **work phình to** chứ không phải do thuật toán tốt).
  - So với bản tuần tự quy hoạch động ($W = \Theta(n), D = \Theta(n)$): **không work-efficient** ($\phi^n \gg n$).

## 4. Ví dụ

Chạy tay tính **`F(5)`**:

1. Gọi `F(5)` (dòng 1) → fork song song `F(4)` và `F(3)` (dòng 4–6, [Ý1]).
2. **Đường găng (Critical path, quyết định Depth):** `F(5) → F(4) → F(3) → F(2) → F(1)` (độ dài 4 bước cộng/gọi).
3. **Các bài toán con bị tính lặp ([Ý2]):**
   - `F(3)` được gọi **2 lần** (một ở nhánh trái của `F(4)`, một ở nhánh phải của `F(5)`).
   - `F(2)` được gọi **3 lần**.
   - Tổng số lời gọi đệ quy là $C(5) = 2 \cdot F(6) - 1 = 2 \cdot 8 - 1 = 15$ lời gọi.
4. **Kết hợp ngược từ lá lên (dòng 7, [Ý1]):** `F(2) = 1`, `F(3) = 1+1 = 2`, `F(4) = 2+1 = 3`, cuối cùng `F(5) = 3 + 2 = 5`.

![Cây gọi đệ quy Fork-Join cho F(5)](../hinh/parallel_fibonacci.png)

*Cách đọc hình: các nút màu vàng nằm trên đường găng dài nhất (xác định Depth); các nút màu đỏ là bài toán con bị tính lặp nhiều lần (nguyên nhân khiến Work tăng theo hàm mũ $\Theta(\phi^n)$).*

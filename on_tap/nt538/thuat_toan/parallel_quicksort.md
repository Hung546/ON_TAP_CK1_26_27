# Parallel Quicksort (Sắp xếp nhanh song song dùng Filter Partition)

## 1. Ý tưởng thuật toán

**Bài toán:** Cho mảng `A` gồm $n$ phần tử, sắp xếp `A` theo thứ tự tăng dần. **Đầu vào:** `(A, n)`. **Đầu ra:** mảng đã sắp xếp. **Mô hình tính toán:** Work–Depth / Fork–Join (dựa trên `filter/partition` song song).

- **[Ý1] Khung chia để trị giữ nguyên như bản tuần tự:** Chọn một phần tử chốt (*pivot* `p`), phân hoạch (*partition*) mảng `A` thành hai phần: `L` (gồm các phần tử `< p`) và `R` (gồm các phần tử `> p`, tách riêng phần `= p`). Sau đó gọi đệ quy **song song** trên `L` và `R`.
- **[Ý2] Song song hóa bước `partition` bằng `filter`:** Bản tuần tự dùng hai con trỏ `i, j` chạy ngược chiều và hoán đổi `swap` tuần tự ($\Theta(n)$ depth). Bản song song thay thế hoàn toàn bằng thuật toán **Parallel Filter / Partition** (dựa trên `scan`, xem `parallel_filter.md`), cho phép tách cả hai phía `< p` và `> p` chỉ với **1 lần `scan`**, đạt Work $\Theta(n)$ và Depth $\Theta(\log n)$.
- **[Ý3] Khác biệt với bản tuần tự về bộ nhớ:** Quicksort tuần tự là *in-place* nên nhanh nhờ cache locality. Bản song song dùng `filter` cần mảng phụ `B` để ghi song song không race (không *in-place*), đổi lại đạt độ song song rất cao $\Theta(n / \log n)$.
- **[Ý4] Vai trò của pivot:** Nếu chọn pivot tốt (cân bằng hoặc chọn ngẫu nhiên), độ sâu cây đệ quy là $O(\log n)$ kỳ vọng (hoặc w.h.p.), cho tổng Work $O(n \log n)$ và Depth $O(\log^2 n)$ kỳ vọng. Nếu chọn pivot xấu nhất (như luôn lấy phần tử đầu trên mảng đã sắp), Depth thoái hóa về $O(n \log n)$ và Work về $O(n^2)$.

## 2. Mã giả và giải thích

*Nguồn: `L4.pptx` (s11–12, s16, s19–21), `L5.pptx` (s2).*

*(Slide `L4.pptx` trình bày ý tưởng khung đệ quy ở s16 và mã giả `filter` ở s19; dưới đây ghép thành hàm `ParallelQuicksort` hoàn chỉnh theo đúng quy ước `filter` của slide.)*

```text
1. ParallelQuicksort(A, n) {
2.   if (n <= 1) return A;
3.   Chọn pivot p từ A;
4.   parallel_for (i = 1 to n)                  // [SONG SONG - tạo cờ]
5.     flag[i] = (A[i] < p) ? 1 : 0;
6.   scan1 = scan(flag);                        // [SONG SONG - Prefix Sum]
7.   m = scan1[n];                              // số phần tử < p
8.   parallel_for (i = 1 to n) {                // [SONG SONG - Partition 1 scan]
9.     if (flag[i] == 1) B[scan1[i]] = A[i];
10.    else              B[m + (i - scan1[i])] = A[i];
11.  }
12.  In parallel:                               // [SONG SONG - Fork]
13.    ParallelQuicksort(B[1..m], m);           // đệ quy nửa trái (< p)
14.    ParallelQuicksort(B[m+2..n], n - m - 1); // đệ quy nửa phải (> p)
15.  return B;                                  // [Join]
16. }
```

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| dòng 2–3 | [Ý1], [Ý4] | Base case; chọn pivot `p` quyết định độ cân bằng cây đệ quy. |
| dòng 4–5 | [Ý2] | **Chạy song song:** gắn cờ `1` nếu `A[i] < p`, ngược lại `0`. |
| dòng 6–7 | [Ý2] | **Chạy song song:** 1 lần `scan(flag)` cho biết cả vị trí nhóm trái và tổng `m`. |
| dòng 8–11 | [Ý2], [Ý3] | **Chạy song song:** ghi đồng thời nhóm `< p` và `≥ p` vào mảng `B` (race-free). |
| dòng 12–15 | [Ý1] | **Chạy song song (Fork–Join):** sắp xếp đồng thời hai đoạn con trái/phải độc lập. |

*(Ghi chú: Trong mã giả dòng 14 giả sử `p` được đặt đúng tại `B[m+1]` như khi lọc riêng `=` pivot; nếu có nhiều phần tử trùng `p` thì cần tách 3 nhóm `< p`, `= p`, `> p`.)*

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


Trong trường hợp **phân hoạch cân bằng** (hoặc **kỳ vọng** khi chọn pivot ngẫu nhiên, khớp `L5.pptx` s2):

- **Chi phí mỗi tầng `partition` (`filter`):**
  $$W_{\text{part}}(n) = \Theta(n), \qquad D_{\text{part}}(n) = \Theta(\log n)$$
- **Work $W(n)$:**
  $$W(n) = 2W(n/2) + \Theta(n)$$
  Áp dụng **Master Theorem**: $a = 2, b = 2 \Rightarrow \log_2 2 = 1$, $f(n) = \Theta(n) = \Theta(n^1 \log^0 n)$ ($k = 0$) $\Rightarrow$ **Trường hợp 2:**
  $$W(n) = \Theta(n \log n)$$
- **Depth / Span $D(n)$:**
  $$D(n) = \max\big(D(n/2), D(n/2)\big) + \Theta(\log n) = D(n/2) + \Theta(\log n)$$
  Áp dụng **Master Theorem**: $a = 1, b = 2 \Rightarrow \log_2 1 = 0$, $f(n) = \Theta(\log n) = \Theta(n^0 \log^1 n)$ ($k = 1$) $\Rightarrow$ **Trường hợp 2:**
  $$D(n) = \Theta(\log^{k+1} n) = \Theta(\log^2 n)$$
- **Parallelism ($W/D$):** $\dfrac{W(n)}{D(n)} = \Theta\!\left(\dfrac{n}{\log n}\right)$.
- **So với bản tuần tự:** **Work-efficient** ($O(n \log n)$ kỳ vọng), giảm depth từ $O(n \log n)$ xuống $O(\log^2 n)$ kỳ vọng (hoặc w.h.p. khi chọn pivot ngẫu nhiên).

## 4. Ví dụ

Sắp xếp mảng `A = [6, 2, 9, 4, 1, 3, 5, 8, 7, 0]` (dữ liệu từ `L4.pptx` s19–21, minh họa chọn pivot phần tử đầu trừ nhánh phải chọn `8` để cân bằng dễ nhìn):

1. **Tầng 0 (`n=10`, pivot `p = 6`, dòng 4–11, [Ý2]):**
   - `flag = [0, 1, 0, 1, 1, 1, 1, 0, 0, 1]`
   - `scan1 = [0, 1, 1, 2, 3, 4, 5, 5, 5, 6]`, `m = 6`
   - Tách thành: trái `[2, 4, 1, 3, 5, 0]`, pivot `[6]`, phải `[9, 8, 7]`.
2. **Tầng 1 (dòng 12–14, chạy SONG SONG, [Ý1]):**
   - Nhánh trái `[2, 4, 1, 3, 5, 0]` với `p = 2` → `[1, 0]`, `[2]`, `[4, 3, 5]`.
   - Nhánh phải `[9, 8, 7]` với `p = 8` → `[7]`, `[8]`, `[9]` (tất cả đều chạm base case `n=1`).
3. **Tầng 2 (song song):**
   - `[1, 0]` với `p = 1` → `[0]`, `[1]`.
   - `[4, 3, 5]` với `p = 4` → `[3]`, `[4]`, `[5]`.
4. **Kết quả cuối cùng:** **`[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`**.

![Cây đệ quy Parallel Quicksort dùng Filter Partition](../hinh/parallel_quicksort.png)

*Cách đọc hình: mỗi nút là một lời gọi `ParallelQuicksort` trên đoạn con độc lập; các nút cùng tầng chạy song song hoàn toàn.*

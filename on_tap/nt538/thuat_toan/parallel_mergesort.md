# Parallel Mergesort & Parallel Merge (Sắp xếp trộn song song)

## 1. Ý tưởng thuật toán

**Bài toán:** Cho hai mảng **đã sắp xếp** `A'` (độ dài $n_1$) và `B'` (độ dài $n_2$), trộn (*merge*) chúng thành một mảng đã sắp xếp `C` độ dài $n_1 + n_2$. Từ đó xây dựng **Parallel Mergesort** để sắp xếp mảng `A` độ dài $n$. **Đầu vào:** `(A, n)` (hoặc `(A', n1, B', n2)` cho `Merge`). **Đầu ra:** mảng đã sắp xếp `C`. **Mô hình tính toán:** Work–Depth / Fork–Join.

- **[Ý1] Nút thắt ở bản tuần tự:** Trong Mergesort tuần tự, hai lời gọi đệ quy nửa trái và nửa phải có thể chạy song song ngay lập tức, nhưng hàm `merge` tuần tự quét hai con trỏ `p1, p2` tốn depth $\Theta(n)$, khiến tổng depth vẫn bị kẹt ở $\Theta(n)$.
- **[Ý2] Ý tưởng cốt lõi của Parallel Merge — dùng Binary Search chia đôi:**
  1. Chọn phần tử giữa `A'[m]` với `m = n1 / 2`.
  2. Dùng `binary_search(B', A'[m])` tìm vị trí `m2` (số phần tử trong `B'` nhỏ hơn `A'[m]`).
  3. Đặt thẳng `A'[m]` vào đúng vị trí cuối cùng của nó trong `C` (`C[m + m2]`, 0-indexed).
  4. Chia việc thành **2 bài toán con độc lập chạy song song**: trộn nửa trái `A'[0..m-1]` với `B'[0..m2-1]`, và trộn nửa phải `A'[m+1..n1-1]` với `B'[m2..n2-1]`.
- **[Ý3] Parallel Mergesort:** Chia đều mảng `A` thành hai nửa, gọi đệ quy **song song** sắp xếp mỗi nửa, rồi ghép lại bằng `Parallel Merge`.
- **[Ý4] So với bản tuần tự & Quicksort:** Giữ nguyên work $W = \Theta(n \log n)$ (**work-efficient**) và đạt depth đa lôgarit $O(\log^3 n)$ (theo `L4.pptx` s31) hoặc $O(\log^2 n)$ khi cải tiến `Parallel Merge` xuống $O(\log n)$ depth (nhắc ở `L4.pptx` s31 & `L5.pptx` s2). Đặc biệt, Mergesort có cận **trường hợp xấu nhất** bảo đảm $O(n \log n)$ work, trong khi Quicksort chỉ đạt kỳ vọng.

## 2. Mã giả và giải thích

*Nguồn: `L4.pptx` (s8–9, s24–31), `L5.pptx` (s2).*

**Mã giả `Merge` song song (đúng theo slide `L4.pptx` s27):**

```text
1. // merge array A' of length n1 and array B' of length n2 into array C.
2. Merge(A', n1, B', n2, C) {
3.   if (A' is empty or B' is empty) base_case;
4.   m = n1 / 2;
5.   m2 = binary_search(B', A'[m]);
6.   C[m + m2 + 1] = A'[m];                           // (0-indexed là C[m + m2])
7.   In parallel:                                     // [SONG SONG - Fork]
8.     Merge(A', m, B', m2, C);                       // nửa trái
9.     Merge(A' + m + 1, n1 - m - 1, B' + m2 + 1, n2 - m2 - 1, C + m + m2);
10.  return C;                                        // [Join]
11. }
```

*(Ghi chú trung thực về chỉ số trên slide `L4.pptx` s27: Slide viết trộn lẫn quy ước 0-based/1-based ở dòng 6 `C[m+m2+1]` và dòng 9 `B'+m2+1, n2-m2-1, C+m+m2`. Khi cài đặt chuẩn 0-indexed với `m2` = số phần tử `< A'[m]` trong `B'`, dòng 6 là `C[m+m2] = A'[m]` và dòng 9 là `Merge(A'+m+1, n1-m-1, B'+m2, n2-m2, C+m+m2+1)`.)*

**Khung `ParallelMergesort` (theo `L4.pptx` s8, s24):**

```text
12. ParallelMergesort(B, A, n) {
13.   if (n == 1) { B[0] = A[0]; return; }
14.   int C[n];
15.   In parallel:                                    // [SONG SONG - Fork]
16.     ParallelMergesort(C, A, n/2);
17.     ParallelMergesort(C + n/2, A + n/2, n - n/2);
18.   Merge(C, n/2, C + n/2, n - n/2, B);             // [SONG SONG - Parallel Merge]
19. }
```

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| dòng 3 | [Ý2] | Base case: một trong hai mảng rỗng thì chép song song mảng còn lại vào `C`. |
| dòng 4–6 | [Ý2] | Tìm phần tử giữa `A'[m]`, `binary_search` trong `B'` lấy `m2`, đặt thẳng vào `C`. |
| dòng 7–9 | [Ý2] | **Chạy song song:** trộn 2 cặp đoạn con hoàn toàn tách rời (race-free). |
| dòng 15–17 | [Ý3] | **Chạy song song:** sắp xếp đệ quy đồng thời hai nửa của mảng `A`. |
| dòng 18 | [Ý1], [Ý3] | Gọi `Parallel Merge` thay cho `merge` tuần tự. |

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


- **Parallel Merge ($n = n_1 + n_2$, theo `L4.pptx` s29–31):**
  - **Depth:** Giả sử hoán đổi để `n1 >= n2` (đảm bảo bài toán con lớn nhất có kích thước $\le 3n/4$). Mỗi mức thực hiện 1 phép `binary_search` tốn $O(\log n)$:
    $$D_{\text{merge}}(n) = D_{\text{merge}}(3n/4) + O(\log n)$$
    Áp dụng **Master Theorem** với $a = 1, b = 4/3 \Rightarrow \log_b a = 0$, $f(n) = \log n = \Theta(n^0 \log^1 n)$ ($k = 1$) $\Rightarrow$ **Trường hợp 2:**
    $$D_{\text{merge}}(n) = O(\log^2 n)$$
    *(Lưu ý khác biệt giữa hai slide: `L4.pptx` s31 ghi rõ **Depth $O(\log^2 n)$** và có thể giảm xuống $O(\log n)$ làm bài tập về nhà; trong khi `L5.pptx` s2 tóm tắt kết quả cải tiến **Depth $O(\log n)$**.)*
  - **Work (theo `L4.pptx` s29–30, dùng tính lõm của hàm $\log$):**
    - Tầng 1: 1 phép tìm kiếm nhị phân $\le \log n$.
    - Tầng 2: 2 phép tìm kiếm $\log n_1 + \log n_2 \le 2 \log\!\left(\frac{n_1+n_2}{2}\right) = 2 \log(n/2)$.
    - Tầng $i$: $2^{i-1}$ phép tìm kiếm $\le 2^{i-1} \log(n / 2^{i-1})$.
    - Vì tổng chi phí bị chi phối bởi lá (*leaf-dominated*), ta có:
      $$W_{\text{merge}}(n) = \Theta(n)$$
    *(Lưu ý: Khi cài đặt thực tế, luôn dừng đệ quy ở ngưỡng lá hoặc dùng bất đẳng thức $W(n) = W(\alpha n) + W((1-\alpha)n) + O(\log n) = O(n)$.)*

- **Parallel Mergesort (`L4.pptx` s31):**
  - **Work:**
    $$W(n) = 2W(n/2) + \Theta(n) \Rightarrow \text{Master Theorem Case 2 } (k=0) \Rightarrow W(n) = \Theta(n \log n)$$
  - **Depth:**
    - Theo `L4.pptx` s31 ($D_{\text{merge}} = O(\log^2 n)$):
      $$D(n) = D(n/2) + O(\log^2 n) \Rightarrow \text{Case 2 } (k=2) \Rightarrow D(n) = O(\log^3 n)$$
    - Nếu dùng `Parallel Merge` cải tiến ($D_{\text{merge}} = O(\log n)$, như `L5.pptx` s2):
      $$D(n) = D(n/2) + O(\log n) \Rightarrow D(n) = O(\log^2 n)$$
  - **Parallelism:** $\Theta\!\left(\dfrac{n}{\log^2 n}\right)$ (bản cơ bản) hoặc $\Theta\!\left(\dfrac{n}{\log n}\right)$ (bản cải tiến).

## 4. Ví dụ

Dữ liệu trộn đúng theo slide `L4.pptx` s26–28: `A' = [2, 3, 4, 6, 9]` ($n_1 = 5$) và `B' = [0, 1, 5, 7, 8]` ($n_2 = 5$).

1. **Dòng 4 ([Ý2]):** Tính trung điểm `m = ⌊5 / 2⌋ = 2` → phần tử chốt `A'[2] = 4`.
2. **Dòng 5 ([Ý2]):** `binary_search(B', 4)` trả về `m2 = 2` (vì có đúng 2 phần tử `0, 1` trong `B'` nhỏ hơn `4`).
3. **Dòng 6 ([Ý2], 0-indexed):** Đặt thẳng `C[2 + 2] = C[4] = 4`.
4. **Dòng 7–9 — Gọi đệ quy SONG SONG ([Ý2]):**
   - Bài toán con 1: `Merge([2, 3], [0, 1])` → ghi vào `C[0..3] = [0, 1, 2, 3]`.
   - Bài toán con 2: `Merge([6, 9], [5, 7, 8])` → ghi vào `C[5..9] = [5, 6, 7, 8, 9]`.
5. **Kết quả (dòng 10):** **`C = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`**.

![Minh họa Parallel Merge bằng Binary Search](../hinh/parallel_mergesort.png)

*Cách đọc hình: phần tử giữa `4` (vàng) tìm vị trí trong `B'` bằng binary search rồi ghi thẳng vào `C[4]`, chia bài toán thành hai cặp mảng xanh và tím hoàn toàn độc lập chạy song song.*

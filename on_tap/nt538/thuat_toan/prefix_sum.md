# Prefix Sum / Scan (Tổng tiền tố song song)

## 1. Ý tưởng thuật toán

**Bài toán:** Cho mảng `A` gồm $n$ phần tử và phép toán hai ngôi kết hợp `+`, tính mảng tổng tiền tố `B` (bản *inclusive scan*) sao cho $B[i] = \sum_{j=0}^{i} A[j]$ với mọi $0 \le i < n$. *(Bản *exclusive scan* dịch phải 1 vị trí với `B[0] = 0`.)* **Đầu vào:** `(A, n)`. **Đầu ra:** mảng `B` kích thước $n$. **Mô hình tính toán:** Work–Depth / Fork–Join.

- **[Ý1] Khối xây dựng nền tảng:** Prefix sum là công cụ trung tâm trong thiết kế giải thuật song song (dùng trong `flatten`, `filter/pack`, `quicksort`...), vì giúp tính song song vị trí đích của các phần tử mà không cần biến đếm chung gây race.
- **[Ý2] Cách 1 — Chia để trị hai pha (`scan_r` dùng cây `reduce`):**
  - *Pha 1 (Up-sweep / `reduce`):* Lưu toàn bộ tổng cây con của mảng `A` vào một cây nhị phân `reduce` (tổng của nửa trái là `leftSum`).
  - *Pha 2 (Down-sweep / `scan_r`):* Duyệt từ gốc xuống lá truyền tham số `offset` = tổng tất cả phần tử nằm **bên trái** đoạn `[s, t)`. Gọi đệ quy **song song** cho con trái với `offset` giữ nguyên, và con phải với `offset + leftSum`. Tại lá (`s == t - 1`), gán `B[s] = offset + A[s]`.
- **[Ý3] Cách 2 — Giảm kích thước bài toán (`PrefixSum` co–giãn):**
  - *Co (Contract):* Cộng song song từng cặp phần tử liền kề `B[i] = In[2i] + In[2i+1]` để tạo mảng kích thước $n/2$.
  - *Đệ quy:* Tính prefix sum `C` của mảng `B` ($n/2$ phần tử). Lúc này `C[k]` đã bằng tổng tiền tố tại chỉ số **lẻ** `2k + 1` của mảng gốc (theo 0-indexed).
  - *Giãn (Expand):* Khôi phục song song mảng `Out` từ `C`: `Out[0] = In[0]`; tại chỉ số lẻ `i`, chép thẳng `C[i/2]`; tại chỉ số chẵn `i ≥ 2`, lấy `C[i/2 - 1] + In[i]`.
- **[Ý4] So với bản tuần tự:** Tuần tự tốn $W = \Theta(n), D = \Theta(n)$ vì `B[i] = B[i-1] + A[i]` phụ thuộc nối tiếp. Cả hai thuật toán song song đều đạt $W = \Theta(n)$ (**work-efficient**) và $D = \Theta(\log n)$.

## 2. Mã giả và giải thích

*Nguồn: `L2.pptx` (s9–10, s12–14, s25–26).*

**Cách 1 — Chia để trị `scan` / `scan_r` (mã giả theo slide `L2.pptx` s9, s25):**

```text
1. Function scan(A, B) {
2.   Call reduce(A, n) and save the reduce tree;
3.   scan_r(A, B, 0, n, 0);
4. }
5.
6. Function scan_r(A, B, s, t, offset) {
7.   if (s == t - 1) then {
8.     B[s] = offset + A[s];
9.     return;
10.  }
11.  mid = (s + t) / 2;
12.  In Parallel:                                    // [SONG SONG - Fork]
13.    scan_r(A, B, s, mid, offset);
14.    scan_r(A, B, mid, t, offset + leftSum);
15. }                                                // [Join]
```

**Cách 2 — Giảm kích thước bài toán `PrefixSum` (mã giả theo slide `L2.pptx` s26, 0-indexed):**

```text
1. Function PrefixSum(In, n, Out) {
2.   if (n == 1) { Out[0] = In[0]; return; }
3.   para_for (i = 0 to n/2 - 1)                     // [SONG SONG - Fork]
4.     B[i] = In[2i] + In[2i+1];                     // [Join]
5.   PrefixSum(B, n/2, C);
6.   Out[0] = In[0];
7.   para_for (i = 1 to n - 1) {                     // [SONG SONG - Fork]
8.     if (i % 2) Out[i] = C[i/2];                   // lẻ: chép từ C
9.     else       Out[i] = C[i/2 - 1] + In[i];       // chẵn: cộng thêm In[i]
10.  }                                               // [Join]
11. }
```

*(Ghi chú: Slide `L2.pptx` s13 viết đảo điều kiện lẻ/chẵn so với 0-indexed và s26 có lỗi đánh máy nhỏ `n[2i]` thay vì `In[2i]`. Bản s26 đã đúng logic 0-indexed sau khi sửa typo `n[2i]` → `In[2i]`.)*

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| Cách 1, dòng 2 | [Ý2] | Pha 1: dựng cây `reduce` lưu tổng các đoạn con (cung cấp `leftSum`). |
| Cách 1, dòng 3 & 6–10 | [Ý2] | Pha 2: truyền `offset` ban đầu = 0; tới lá thì `B[s] = offset + A[s]`. |
| Cách 1, dòng 12–14 | [Ý2] | **Chạy song song:** con trái giữ `offset`, con phải nhận `offset + leftSum`. |
| Cách 2, dòng 2 | [Ý3] | Trường hợp cơ sở: $n = 1$ gán `Out[0] = In[0]`. |
| Cách 2, dòng 3–4 | [Ý3] | **Chạy song song:** gom cặp giảm kích thước từ $n$ xuống $n/2$. |
| Cách 2, dòng 5 | [Ý3] | Đệ quy giải prefix sum trên mảng `B` kích thước $n/2$. |
| Cách 2, dòng 6–10 | [Ý3] | **Chạy song song:** giãn kết quả `C` ra `Out` (mỗi `i` ghi vào 1 ô độc lập). |

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


- **Cách 1 (Chia để trị `scan`):**
  - Pha 1 (`reduce`): $W_1(n) = \Theta(n)$, $D_1(n) = \Theta(\log n)$.
  - Pha 2 (`scan_r`):
    - Work: $W_2(n) = 2W_2(n/2) + \Theta(1) \Rightarrow a=2, b=2, \log_b a = 1, f(n)=\Theta(1)$ (Master Theorem Case 1) $\Rightarrow W_2(n) = \Theta(n)$.
    - Depth: $D_2(n) = D_2(n/2) + \Theta(1) \Rightarrow a=1, b=2, \log_b a = 0, f(n)=\Theta(1)$ (Master Theorem Case 2, $k=0$) $\Rightarrow D_2(n) = \Theta(\log n)$.
  - Tổng: $W(n) = W_1(n) + W_2(n) = \Theta(n)$, $D(n) = D_1(n) + D_2(n) = \Theta(\log n)$.

- **Cách 2 (Giảm kích thước `PrefixSum`):**
  - Work: $W(n) = W(n/2) + \Theta(n)$ (vòng co $n/2$ phép cộng + vòng giãn $n/2$ phép cộng).
    Master Theorem: $a=1, b=2, \log_b a = 0, f(n)=\Theta(n)$ (Case 3, điều kiện chính quy $n/2 \le cn$ với $c=1/2$) $\Rightarrow W(n) = \Theta(n)$.
  - Depth: $D(n) = D(n/2) + \Theta(1)$ (trong mô hình N-ary forking, mỗi `para_for` có depth $\Theta(1)$).
    Master Theorem Case 2 ($k=0$) $\Rightarrow D(n) = \Theta(\log n)$.
    *(Trong mô hình **binary forking**, mỗi `para_for` có depth $\Theta(\log n) \Rightarrow D(n) = D(n/2) + \Theta(\log n) = \Theta(\log^2 n)$.)*

- **Parallelism & so sánh tuần tự:**
  - $\text{Parallelism} = \dfrac{W(n)}{D(n)} = \Theta\!\left(\dfrac{n}{\log n}\right)$ (N-ary fork).
  - Đạt **work-efficient** như bản tuần tự ($\Theta(n)$), nhưng rút ngắn depth từ $\Theta(n)$ xuống $\Theta(\log n)$.

## 4. Ví dụ

Cho mảng `A = [1, 2, 3, 4, 5, 6, 7, 8]` ($n = 8$, ví dụ từ `L2.pptx` s9–10, s12–13).

### Minh họa Cách 1 (`scan_r`)
1. **Pha 1 (dòng 2, [Ý2]):** Dựng cây `reduce`: mức lá `[1,2,3,4,5,6,7,8]`, mức cặp `[3,7,11,15]`, mức giữa `[10,26]`, gốc `36`.
2. **Pha 2 (dòng 6–14, [Ý2]):**
   - Gốc `[0,8)` nhận `offset = 0` → fork `[0,4)` với `off = 0` và `[4,8)` với `off = 0 + 10 = 10`.
   - Hai nút giữa fork song song xuống 4 cặp với `off = [0, 3, 10, 21]`.
   - Bốn cặp fork song song xuống 8 lá với `off = [0, 1, 3, 6, 10, 15, 21, 28]`.
   - Tại mỗi lá (dòng 8): `B[s] = off + A[s]` → **`B = [1, 3, 6, 10, 15, 21, 28, 36]`**.

![Prefix Sum bằng chia để trị scan_r trên mảng 8 phần tử](../hinh/prefix_sum_dc.png)

*Cách đọc hình: mũi tên xanh truyền `offset` giữ nguyên sang con trái; mũi tên đỏ cộng thêm `leftSum` sang con phải; đáy cùng là kết quả `B[s] = off + A[s]`.*

### Minh họa Cách 2 (`PrefixSum` co–giãn)
1. **Pha co (dòng 3–4, [Ý3]):** `In = [1,2,3,4,5,6,7,8]` → `B = [3, 7, 11, 15]` → `B' = [10, 26]` → `B'' = [36]`.
2. **Trường hợp cơ sở (dòng 2, [Ý3]):** `C'' = [36]`.
3. **Pha giãn (dòng 6–10, [Ý3]):**
   - `C' = [10, 10+26] = [10, 36]`.
   - `C = [3, 10, 10+11, 36] = [3, 10, 21, 36]`.
   - `Out`: `Out[0]=1`, `Out[1]=C[0]=3`, `Out[2]=C[0]+In[2]=6`, `Out[3]=C[1]=10`, `Out[4]=C[1]+In[4]=15`, `Out[5]=C[2]=21`, `Out[6]=C[2]+In[6]=28`, `Out[7]=C[3]=36`.
   - Kết quả: **`Out = [1, 3, 6, 10, 15, 21, 28, 36]`**.

![Prefix Sum bằng phương pháp co-giãn trên mảng 8 phần tử](../hinh/prefix_sum_shrink.png)

*Cách đọc hình: nửa trái co mảng theo từng cặp xuống kích thước 1; nửa phải giãn ngược lại từ kết quả bài toán con `C` ra `Out`.*

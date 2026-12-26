# Parallel Filtering / Packing (Lọc và gom mảng song song)

## 1. Ý tưởng thuật toán

**Bài toán:** Cho mảng `A` gồm $n$ phần tử và một mảng cờ nhị phân `flag` (`flag[i] = 1` nếu phần tử `A[i]` thỏa điều kiện giữ lại, `0` nếu loại bỏ), hãy gom (*pack*) tất cả các phần tử có `flag[i] = 1` sang một mảng kết quả `B` giữ nguyên thứ tự tương đối. **Đầu vào:** `(A, flag, n)`. **Đầu ra:** mảng `B` chứa các phần tử thỏa điều kiện (và nếu dùng để *partition* Quicksort thì gom cả hai nhóm `< pivot` và `≥ pivot`). **Mô hình tính toán:** Work–Depth / Fork–Join (N-ary `parallel_for`).

- **[Ý1] Dùng `scan` (Prefix Sum) tìm chỉ số đích duy nhất:** Khi chạy song song, các luồng không biết có bao nhiêu phần tử trước `i` được chọn. Tính `ps = scan(flag)` cho biết chính xác số lượng số `1` trong đoạn `1..i`.
- **[Ý2] Điều kiện ghi vào mảng đích `B`:** Phần tử `A[i]` được giữ lại **khi và chỉ khi** `ps[i] != ps[i-1]` (tức là `flag[i] == 1`). Vị trí đích duy nhất của nó trong `B` chính là `ps[i]` (1-indexed), nên mọi luồng ghi song song vào các ô hoàn toàn tách rời (race-free).
- **[Ý3] Tối ưu partition Quicksort chỉ cần MỘT lần `scan`:** Để tách cả hai nhóm `flag=1` (`< pivot`) và `flag=0` (`≥ pivot`), không cần chạy 2 lần `filter`. Vì `scan1[i]` là tổng tiền tố của các số `1` và `scan2[i]` là tổng tiền tố của các số `0`, luôn có **`scan1[i] + scan2[i] = i`**, suy ra **`scan2[i] = i - scan1[i]`** (`L4.pptx` s21).
- **[Ý4] So với bản tuần tự:** Tuần tự duyệt từ đầu đến cuối với biến đếm `pos++`: $W = \Theta(n), D = \Theta(n)$. Bản song song giữ nguyên work $W = \Theta(n)$ (**work-efficient**) và giảm depth xuống $D = \Theta(\log n)$.

## 2. Mã giả và giải thích

*Nguồn: `L3.pptx` (s36–37), `L4.pptx` (s18–21).*

**Mã giả `filter` (đúng theo slide `L4.pptx` s19, chỉ số 1-based với `ps[0] = 0`):**

```text
1. filter(A, flag, n) {
2.   ps = scan(flag);                    // [SONG SONG - Prefix Sum]
3.   parallel_for (i = 1 to n) {         // [SONG SONG]
4.     if (ps[i] != ps[i-1])             // tương đương flag[i] == 1
5.       B[ps[i]] = A[i];
6.   }
7.   return B;
8. }
```

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| dòng 2 | [Ý1] | **Chạy song song:** tính tổng tiền tố inclusive `ps = scan(flag)` (quy ước `ps[0] = 0`). |
| dòng 3 | [Ý2] | **Chạy song song:** duyệt đồng thời mọi vị trí `i = 1..n`. |
| dòng 4–5 | [Ý2] | Nếu `ps[i] != ps[i-1]` thì ghi `A[i]` vào `B[ps[i]]` (mỗi phần tử một ô đích riêng, race-free). |

*(Khi dùng làm **Parallel Partition** với pivot `p` theo `L4.pptx` s21: phần tử có `flag[i] == 1` ghi vào `B[scan1[i]]`; phần tử có `flag[i] == 0` ghi vào `B[m + scan2[i]]` với `m = scan1[n]` là số phần tử `< p` và `scan2[i] = i - scan1[i]`.)*

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


- **Dòng 2 (`scan(flag)`):** $W_1(n) = \Theta(n)$, $D_1(n) = \Theta(\log n)$ (xem `prefix_sum.md`).
- **Dòng 3–6 (`parallel_for` kiểm tra & ghi):** $W_2(n) = \Theta(n)$, $D_2(n) = \Theta(1)$ (N-ary fork).
- **Tổng hợp:**
  $$W(n) = W_1(n) + W_2(n) = \Theta(n)$$
  $$D(n) = D_1(n) + D_2(n) = \Theta(\log n) + \Theta(1) = \Theta(\log n)$$
- **Parallelism:** $\dfrac{W(n)}{D(n)} = \Theta\!\left(\dfrac{n}{\log n}\right)$.
- **So với tuần tự:** **Work-efficient** ($\Theta(n)$), giảm depth từ $\Theta(n)$ xuống $\Theta(\log n)$.

## 4. Ví dụ

Dữ liệu đúng theo slide `L4.pptx` s19–21: `A = [6, 2, 9, 4, 1, 3, 5, 8, 7, 0]` ($n = 10$), điều kiện lọc `A[i] < 6` (dùng 6 làm pivot):

1. **Tạo mảng cờ `flag` ([Ý1]):** `flag = [0, 1, 0, 1, 1, 1, 1, 0, 0, 1]` (6 số `1`, 4 số `0`).
2. **Dòng 2 — `scan1 = scan(flag)` ([Ý1]):** `scan1 = [0, 1, 1, 2, 3, 4, 5, 5, 5, 6]`. Tổng số phần tử `< 6` là `m = scan1[10] = 6`.
3. **Tính `scan2` không cần chạy `scan` thứ hai ([Ý3]):** `scan2[i] = i - scan1[i]` → `scan2 = [1, 1, 2, 2, 2, 2, 2, 3, 4, 4]`.
4. **Dòng 3–6 — Ghi song song vào `B` ([Ý2]):**
   - Các phần tử có `flag[i] = 1` ghi vào `B[scan1[i]]`: `[2, 4, 1, 3, 5, 0]` (vị trí `1..6`).
   - Các phần tử có `flag[i] = 0` ghi vào `B[6 + scan2[i]]`: `[6, 9, 8, 7]` (vị trí `7..10`).
5. **Kết quả:** `B = [2, 4, 1, 3, 5, 0 | 6, 9, 8, 7]`.

![Minh họa Parallel Filter / Partition trên mảng 10 phần tử](../hinh/parallel_filter.png)

*Cách đọc hình: ô xanh lá (`flag=1`, `< 6`) được gom về đầu mảng `B` theo chỉ số `scan1`; ô đỏ nhạt (`flag=0`, `≥ 6`) được gom về cuối mảng `B` theo chỉ số `scan2 = i - scan1[i]`.*

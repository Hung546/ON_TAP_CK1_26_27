# Constructing a Tableau / Edit Distance DP (Quy hoạch động bảng song song)

## 1. Ý tưởng thuật toán

**Bài toán:** Cho hai chuỗi `A` (độ dài $n$) và `B` (độ dài $m$), tính khoảng cách chỉnh sửa (*edit distance*, chỉ dùng phép chèn `insert` và xóa `delete`) giữa `A` và `B` bằng bảng quy hoạch động `S[i][j]` (hoặc `M[i,j]`). **Đầu vào:** hai chuỗi `(A, B)`. **Đầu ra:** bảng `S` kích thước $(m+1) \times (n+1)$ và đáp án `S[m][n]`. **Mô hình tính toán:** Work–Depth / Fork–Join (chia để trị trên lưới 2D).

- **[Ý1] Quan hệ phụ thuộc trong bảng DP:** Để tính ô `S[i][j]`, ta chỉ cần 3 ô lân cận đã hoàn thành trước: ô trên `S[i-1][j]`, ô trái `S[i][j-1]`, và ô chéo trên-trái `S[i-1][j-1]`. Vì vậy bảng có thể điền theo bất kỳ thứ tự nào miễn là ô trên và ô trái đã tính xong.
- **[Ý2] Chia để trị 4 nhánh (4-way D&C, lưới $2 \times 2$):** Chia bảng $n \times n$ thành 4 khối con kích thước $(n/2) \times (n/2)$ và giải đệ quy qua **3 đợt chéo (wavefront)**:
  - Đợt 1: giải khối trên-trái `T11`.
  - Đợt 2 (**song song**): giải đồng thời khối trên-phải `T12` và dưới-trái `T21` (vì cả hai chỉ phụ thuộc `T11`).
  - Đợt 3: giải khối dưới-phải `T22` (phụ thuộc cả `T12` và `T21`).
- **[Ý3] Chia để trị 9 nhánh (9-way D&C, lưới $3 \times 3$):** Chia bảng thành 9 khối con $(n/3) \times (n/3)$ và giải qua **5 đợt chéo**: đợt 1 (1 khối), đợt 2 (2 khối song song), đợt 3 (3 khối song song), đợt 4 (2 khối song song), đợt 5 (1 khối).
- **[Ý4] Đánh đổi song song và bộ nhớ đệm (cache locality):** Chia càng mịn ($k \times k$ càng lớn) thì số đợt trên đường chéo $2k - 1$ tăng chậm hơn $k$, nên Depth giảm và Parallelism tăng. Tuy nhiên, slide `L3.pptx` s34 & `L4.pptx` s4 nhấn mạnh chia càng mịn thì tính cục bộ cache (*cache locality*) càng kém hơn.
- **[Ý5] So với bản tuần tự:** Cả 4-way và 9-way đều giữ nguyên tổng work $W(n) = \Theta(n^2)$ (**work-efficient**) như bản tuần tự, nhưng giảm Depth từ $\Theta(n^2)$ xuống $\Theta(n^{1.59})$ (4-way) và $\Theta(n^{1.47})$ (9-way).

## 2. Mã giả và giải thích

*Nguồn: `L3.pptx` (s25–34), `L4.pptx` (s4).*

**Mã giả tuần tự tính bảng Edit Distance (đúng theo slide `L3.pptx` s27, thêm chú thích biến):**

```text
1. for i = 1 to n
2.   M[i, 1] = i;
3. for j = 1 to m
4.   M[1, j] = j;
5. for i = 2 to n
6.   for j = 2 to m
7.     if (A[i] == B[j])
8.       M[i, j] = M[i-1, j-1];
9.     else
10.      M[i, j] = 1 + min(M[i-1, j], M[i, j-1]);
```

**Khung chia để trị 4-way Tableau (mô tả theo sơ đồ `L3.pptx` s29–31; slide không in mã giả đầy đủ):**

```text
11. Tableau4Way(r0, c0, size) {
12.   if (size == 1) { tính ô M[r0, c0] theo dòng 7–10; return; }
13.   h = size / 2;
14.   Tableau4Way(r0, c0, h);                    // Đợt 1: khối trên-trái
15.   In parallel:                               // [SONG SONG - Đợt 2]
16.     Tableau4Way(r0, c0 + h, h);              // khối trên-phải
17.     Tableau4Way(r0 + h, c0, h);              // khối dưới-trái
18.   Tableau4Way(r0 + h, c0 + h, h);            // Đợt 3: khối dưới-phải
19. }
```

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| dòng 1–4 | [Ý1] | Khởi tạo biên bảng (chuỗi rỗng với tiền tố). |
| dòng 5–10 | [Ý1] | Công thức chuyển trạng thái DP: khớp giữ chéo; không khớp lấy `1 + min(trên, trái)`. |
| dòng 12–14 | [Ý2] | Base case 1 ô; đợt 1 phải chạy trước để cấp biên cho đợt 2. |
| dòng 15–17 | [Ý2] | **Chạy song song:** 2 khối chéo đợt 2 độc lập nhau. |
| dòng 18 | [Ý2] | Đợt 3 chạy sau khi đợt 2 Join hoàn tất. |

*(Ghi chú: Slide gốc `L3.pptx` s27 dùng chỉ số 1-based có biên `M[i,1]=i, M[1,j]=j`; bảng ví dụ s26 dùng biên 0-based `M[i,0]=i, M[0,j]=j`.)*

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


Giả sử bảng vuông kích thước $n \times n$:

- **4-way Divide-and-Conquer (`L3.pptx` s29, s31):**
  - **Work:** 4 bài toán con cỡ $n/2$ + chi phí chia/gộp $\Theta(1)$:
    $$W(n) = 4W(n/2) + \Theta(1)$$
    Master Theorem: $a = 4, b = 2 \Rightarrow \log_2 4 = 2$, $f(n) = \Theta(1) = O(n^{2-\epsilon})$ ($\epsilon=2$) $\Rightarrow$ **Case 1:** $W(n) = \Theta(n^2)$.
  - **Depth:** 3 đợt chéo tuần tự, mỗi đợt sâu $D(n/2)$:
    $$D(n) = 3D(n/2) + \Theta(1)$$
    Master Theorem: $a = 3, b = 2 \Rightarrow \log_2 3 \approx 1.585 \Rightarrow$ **Case 1:** $D(n) = \Theta(n^{\log_2 3}) \approx \Theta(n^{1.59})$.
  - **Parallelism:** $\dfrac{W(n)}{D(n)} = \Omega(n^{2 - 1.585}) \approx \Omega(n^{0.41})$.

- **9-way Divide-and-Conquer (`L3.pptx` s32, s34):**
  - **Work:** 9 bài toán con cỡ $n/3$:
    $$W(n) = 9W(n/3) + \Theta(1) \Rightarrow a=9, b=3, \log_3 9 = 2 \Rightarrow W(n) = \Theta(n^2)$$
  - **Depth:** 5 đợt chéo tuần tự:
    $$D(n) = 5D(n/3) + \Theta(1) \Rightarrow a=5, b=3, \log_3 5 \approx 1.465 \Rightarrow D(n) = \Theta(n^{\log_3 5}) \approx \Theta(n^{1.47})$$
  - **Parallelism:** $\dfrac{W(n)}{D(n)} = \Omega(n^{2 - 1.465}) \approx \Omega(n^{0.53})$ (tăng khoảng $\Theta(n^{0.12})$ so với 4-way, đúng như slide s34).

- **So với bản tuần tự:** Giữ nguyên $W = \Theta(n^2)$ (**work-efficient**), cải thiện Depth đáng kể so với $\Theta(n^2)$ (nhưng chưa đạt polylog depth như *wavefront* trực tiếp trên đường chéo với depth $\Theta(n)$).

## 4. Ví dụ

Dữ liệu đúng theo slide `L3.pptx` s26: chuỗi `A = "atcacac"` ($n = 7$) và `B = "tcat"` ($m = 4$).

1. **Khởi tạo biên (dòng 1–4, [Ý1]):**
   - Hàng 0 (`ε`): `[0, 1, 2, 3, 4, 5, 6, 7]`
   - Cột 0 (`ε`): `[0, 1, 2, 3, 4]`
2. **Điền bảng theo công thức (dòng 7–10, [Ý1]):**
   - Hàng `t` (`B[1]='t'`): khớp tại `A[2]='t'` → `M[1,2] = M[0,1] = 1`; các ô khác lấy `1 + min(trên, trái)` → `[1, 2, 1, 2, 3, 4, 5, 6]`.
   - Hàng `c` (`B[2]='c'`): khớp tại `A[3], A[5], A[7]` → `[2, 3, 2, 1, 2, 3, 4, 5]`.
   - Hàng `a` (`B[3]='a'`): khớp tại `A[1], A[4], A[6]` → `[3, 2, 3, 2, 1, 2, 3, 4]`.
   - Hàng `t` (`B[4]='t'`): khớp tại `A[2]` → `[4, 3, 2, 3, 2, 3, 4, 5]`.
3. **Kết quả:** Khoảng cách chỉnh sửa `M[4,7] = 5`. (Trên lưới chia để trị 4-way [Ý2], 2 góc trên-phải và dưới-trái có thể chạy song song ngay khi khối trên-trái hoàn thành.)

![Bảng DP Edit Distance và sơ đồ wavefront 4-way / 9-way](../hinh/tableau_edit_distance.png)

*Cách đọc hình: bên trái là bảng kết quả khớp hoàn toàn với slide `L3.pptx` s26 (ô vàng là ký tự trùng khớp lấy từ ô chéo trên-trái); bên phải minh họa thứ tự đợt chéo song song trong 4-way và 9-way D&C.*

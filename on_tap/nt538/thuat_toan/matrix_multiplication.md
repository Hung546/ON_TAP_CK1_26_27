# Parallel Matrix Multiplication (Nhân ma trận song song)

## 1. Ý tưởng thuật toán

**Bài toán:** Cho hai ma trận vuông `X` và `Y` kích thước $N \times N$, tính ma trận tích `Z = X · Y` kích thước $N \times N$ với $Z[i][j] = \sum_{k=1}^{N} X[i][k] \cdot Y[k][j]$. **Đầu vào:** `(X, Y, N)`. **Đầu ra:** ma trận `Z`. **Mô hình tính toán:** Work–Depth / Fork–Join (N-ary `par_for` và chia để trị).

- **[Ý1] Song song hóa 2 vòng lặp ngoài (`i, j`):** Mỗi phần tử `Z[i][j]` được tính hoàn toàn độc lập với nhau và không ghi chồng vùng nhớ. Chạy `par_for` trên `i` và `j`, giữ `for` tuần tự trên `k`.
- **[Ý2] Song song hóa cả 3 vòng lặp (`i, j, k`) bằng `parallel_reduce`:** Với mỗi ô `(i, j)`, $N$ tích `temp[k] = X[i][k] * Y[k][j]` tính độc lập song song, sau đó gộp lại bằng `parallel_reduce(temp, N)` để tránh *write race* khi cùng cộng dồn vào `Z[i][j]`.
- **[Ý3] Chia để trị khối 8 nhánh (8-way Divide-and-Conquer):** Chia mỗi ma trận `X, Y, Z` thành 4 khối con kích thước $(N/2) \times (N/2)$. Có 8 phép nhân ma trận con hoàn toàn độc lập nên gọi đệ quy **song song** cả 8 nhánh, sau đó cộng cặp các khối kết quả (`Z11 = X11Y11 + X12Y21`, ...) theo kiểu song song (hoặc *binary-fold* nếu tổng quát hóa lên nhiều khối).
- **[Ý4] So với bản tuần tự:** Cả 3 cách song song đều giữ nguyên tổng công việc $W(N) = \Theta(N^3)$ (**work-efficient** so với thuật toán nhân cơ bản), đồng thời giảm depth từ $\Theta(N^3)$ xuống $\Theta(N)$ (Cách 1), $\Theta(\log N)$ (Cách 2), và $\Theta(\log^2 N)$ theo phân tích trong slide `L3.pptx` s18 (Cách 3).

## 2. Mã giả và giải thích

*Nguồn: `L3.pptx` (s6–8, s18).*

**Phiên bản lặp song song 2 mức và 3 mức (mã giả theo slide `L3.pptx` s7):**

```text
// --- Cách 1: 2 par_for + 1 for ---
1. par_for i = 1 to N do                      // [SONG SONG]
2.   par_for j = 1 to N do                    // [SONG SONG]
3.     for k = 1 to N do                      // [TUẦN TỰ]
4.       Z[i][j] += X[i][k] * Y[k][j]

// --- Cách 2: 3 par_for + parallel_reduce ---
5. par_for i = 1 to N do                      // [SONG SONG]
6.   par_for j = 1 to N do                    // [SONG SONG]
7.     par_for k = 1 to N do                  // [SONG SONG]
8.       temp[k] = X[i][k] * Y[k][j];
9.     Z[i][j] = parallel_reduce(temp, N);    // [SONG SONG - Work O(N), Depth O(log N)]
```

**Phiên bản chia để trị 8 nhánh (công thức theo slide `L3.pptx` s8):**

```text
10. MatMul(X, Y, N) {
11.   if (N == 1) return X[0][0] * Y[0][0];
12.   Chia X, Y thành 4 khối con kích thước N/2 x N/2;
13.   In parallel:                            // [SONG SONG - 8 nhánh đệ quy]
14.     P1 = MatMul(X11, Y11, N/2);   P2 = MatMul(X12, Y21, N/2);
15.     P3 = MatMul(X11, Y12, N/2);   P4 = MatMul(X12, Y22, N/2);
16.     P5 = MatMul(X21, Y11, N/2);   P6 = MatMul(X22, Y21, N/2);
17.     P7 = MatMul(X21, Y12, N/2);   P8 = MatMul(X22, Y22, N/2);
18.   Z11 = P1 + P2;  Z12 = P3 + P4;          // [Cộng ma trận song song]
19.   Z21 = P5 + P6;  Z22 = P7 + P8;
20.   return Z;
21. }
```

*(Ghi chú trung thực: Trên slide `L3.pptx` s8 có lỗi đánh máy ở dòng `Z22 := X21Y12 + X22Y21`; công thức đúng phải là `Z22 = X21Y12 + X22Y22` như dòng 17 ở trên.)*

| Khối dòng | Ý tưởng tương ứng | Vai trò & tính song song |
| :--- | :---: | :--- |
| dòng 1–4 | [Ý1] | **Dòng 1–2 song song** tính $N^2$ ô `Z[i][j]` độc lập; dòng 3–4 tích lũy tuần tự theo `k`. |
| dòng 5–9 | [Ý2] | **Tất cả 3 vòng lặp song song**; `parallel_reduce` gom `temp` tránh write race. |
| dòng 11–12 | [Ý3] | Base case $N=1$; ngược lại tách khối $(N/2)\times(N/2)$. |
| dòng 13–17 | [Ý3] | **Chạy song song:** 8 lời gọi đệ quy nhân ma trận con. |
| dòng 18–19 | [Ý3] | Cộng 4 cặp ma trận con song song để ghép thành `Z`. |

## 3. Tính độ phức tạp theo công thức

> **Giải thích ký hiệu:** `n`: kích thước dữ liệu đầu vào · `W(n)` (**Work**): tổng số phép toán thực thi (bằng thời gian khi chạy tuần tự 1 bộ xử lý) · `D(n)` / `S(n)` (**Depth / Span**): độ dài đường phụ thuộc dài nhất (thời gian khi có vô hạn bộ xử lý) · `p`: số bộ xử lý (lõi) · `T_p = O(W/p + D)`: cận thời gian chạy trên `p` lõi · **Parallelism** `= W/D`.


- **Cách 1 (2 `par_for` + 1 `for`):** $W(N) = \Theta(N^3)$, $D(N) = \Theta(N)$, Parallelism $= \Theta(N^2)$.
- **Cách 2 (3 `par_for` + `parallel_reduce`):** $W(N) = \Theta(N^3)$, $D(N) = \Theta(\log N)$ (nhờ `parallel_reduce`), Parallelism $= \Theta(N^3 / \log N)$.
- **Cách 3 (8-way Divide-and-Conquer — đúng theo slide `L3.pptx` s18):**
  - **Work:**
    $$W(N) = 8W(N/2) + O(N^2)$$
    Áp dụng **Master Theorem**: $a = 8, b = 2 \Rightarrow \log_b a = \log_2 8 = 3$. So sánh $f(N) = N^2 = O(N^{3-\epsilon})$ với $\epsilon = 1 \Rightarrow$ **Trường hợp 1:**
    $$W(N) = \Theta(N^3)$$
  - **Depth (theo slide `L3.pptx` s18):**
    $$D(N) = D(N/2) + O(\log N)$$
    Áp dụng **Master Theorem**: $a = 1, b = 2 \Rightarrow \log_b a = 0$. Ta có $f(N) = \log N = \Theta(N^0 \log^1 N)$ ($k = 1$) $\Rightarrow$ **Trường hợp 2:**
    $$D(N) = \Theta(\log^{k+1} N) = \Theta(\log^2 N)$$
    *(Lưu ý: với N-ary fork cộng từng phần tử mất $O(1)$ depth thì $D(N) = D(N/2) + O(1) = \Theta(\log N)$; slide `L3.pptx` s18 dùng binary-forking/cộng song song mức $\log N$ nên ra $\Theta(\log^2 N)$. Phần câu hỏi cuối `L3.pptx` s38 cũng nhắc tới mô hình `binary-fold` cho bước kết hợp.)*
  - **Parallelism:** $\dfrac{W(N)}{D(N)} = \Theta\!\left(\dfrac{N^3}{\log^2 N}\right)$ (theo cận của slide s18).

## 4. Ví dụ

Cho hai ma trận $2 \times 2$:
$$X = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}, \quad Y = \begin{pmatrix} 5 & 6 \\ 7 & 8 \end{pmatrix}$$

Chạy tay theo **Cách 3 (dòng 10–20)**:
1. **Chia khối (dòng 12, [Ý3]):** $X_{11}=1, X_{12}=2, X_{21}=3, X_{22}=4$; $Y_{11}=5, Y_{12}=6, Y_{21}=7, Y_{22}=8$ (mỗi khối cỡ $1 \times 1$, chạm base case dòng 11).
2. **8 phép nhân song song (dòng 13–17, [Ý3]):**
   - `P1 = 1·5 = 5`, `P2 = 2·7 = 14`
   - `P3 = 1·6 = 6`, `P4 = 2·8 = 16`
   - `P5 = 3·5 = 15`, `P6 = 4·7 = 28`
   - `P7 = 3·6 = 18`, `P8 = 4·8 = 32`
3. **Cộng ghép kết quả (dòng 18–19, [Ý3]):**
   - `Z11 = 5 + 14 = 19`, `Z12 = 6 + 16 = 22`
   - `Z21 = 15 + 28 = 43`, `Z22 = 18 + 32 = 50`
   → $Z = \begin{pmatrix} 19 & 22 \\ 43 & 50 \end{pmatrix}$ (khớp hoàn toàn với phép nhân tuần tự).

![Phân rã khối 8 nhánh và so sánh độ phức tạp nhân ma trận song song](../hinh/matrix_multiplication.png)

*Cách đọc hình: bên trái minh họa 4 khối kết quả `Z11..Z22` được tính từ 8 tích ma trận con chạy song song; bên phải so sánh Work/Depth giữa 4 phiên bản.*

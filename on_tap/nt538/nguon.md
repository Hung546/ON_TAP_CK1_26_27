# Nguồn Tài Liệu — NT538 (Giải thuật xử lý song song và phân bố)

## 1. Tài liệu gốc (trong `/home/hung/UIT/CK1/Giải thuật xử lí song song/`)

Không sửa, xóa hoặc đổi tên bất kỳ file gốc nào.

| File | Số slide / trang | Nội dung ánh xạ sang tài liệu thuật toán |
| :--- | :---: | :--- |
| `Lecture1.pptx` | 30 slide | Mô hình Work–Depth, scheduler, `parallel_reduce` (s15, s20, s22–26) |
| `L2.pptx` | 44 slide | `parallel_reduce` (s8, s38, s40), `prefix_sum` (s5–14, s25–26), mô hình PRAM / Fork–Join / Atomic (s16–33), `parallel_fibonacci` (s35) |
| `L3.pptx` | 38 slide | `matrix_multiplication` (s6–8, s18), Master Theorem (s11–19), `flatten` (s21–23), `tableau_edit_distance` (s24–34), `parallel_filter` (s35–37) |
| `L4.pptx` | 34 slide | `tableau_edit_distance` nhận xét cache (s4), `parallel_filter` & partition 1 scan (s18–21), `parallel_quicksort` (s11–21), `parallel_mergesort` & parallel merge (s8–9, s23–31) |
| `L5.pptx` | 51 slide | Tóm tắt sorting (s2–3), determinacy races & atomic (s8–19), `deterministic_parallelism` — Knuth Shuffle (s21–43) & List Contraction (s3, s44–46) |
| `Slide-masterTheorem-1.pdf` | 12 trang | Phụ lục CMPS 6610/4610: phát biểu 3 trường hợp Master Theorem và các ví dụ (merge sort, binary search, v.v.) |

## 2. Ghi chú trung thực về điểm thiếu / khác biệt trong slide gốc

1. **`parallel_reduce.md` (`Lecture1.pptx` s20, `L2.pptx` s8):** Slide gốc viết `parallel_for i=1 to n/2` với `B[i]=A[2i]+A[2i+1]` trong khi điều kiện dừng là `return A[0]`. Tài liệu đã chuẩn hóa chỉ số 0-based `i=0 to n/2-1` và ghi chú rõ.
2. **`prefix_sum.md` (`L2.pptx` s13 vs s26):** Slide s13 đảo điều kiện `i%2` so với quy ước 0-indexed; slide s26 có lỗi đánh máy `n[2i]` thay vì `In[2i]`. Tài liệu giữ bản chuẩn 0-indexed theo s26 và đã ghi chú.
3. **`matrix_multiplication.md` (`L3.pptx` s8, s18):** Slide s8 ghi nhầm `Z22 := X21Y12 + X22Y21` (đúng phải là `X21Y12 + X22Y22`). Slide s18 phân tích `D(N) = O(log N) + D(N/2) = Θ(log² N)`; nếu dùng N-ary fork cộng từng ô mất $O(1)$ depth thì `D(N) = Θ(log N)`.
4. **`tableau_edit_distance.md` (`L3.pptx` s26–27, s29–34):** Slide không in mã giả đầy đủ cho 4-way/9-way D&C mà trình bày bằng sơ đồ và ảnh công thức (`s29_image70.png`, `s31_image100.png`, `s32_image160.png`, `s34_image300.png`). Bản s26 dùng biên 0-based còn s27 viết 1-based.
5. **`parallel_mergesort.md` (`L4.pptx` s27, s31 vs `L5.pptx` s2):**
   - Slide `L4.pptx` s27 trộn quy ước 0-based/1-based ở dòng `C[m+m2+1] = A'[m]` và lời gọi đệ quy thứ hai.
   - Slide `L4.pptx` s31 ghi Parallel Merge có Depth `O(log² n)` và Mergesort có Depth `O(log³ n)` (cải tiến xuống `O(log n)` / `O(log² n)` là bài tập về nhà); slide `L5.pptx` s2 tóm tắt thẳng bản cải tiến `O(log n)` / `O(log² n)`.
6. **`deterministic_parallelism.md` (`L5.pptx` s38–42, s44–46):**
   - Ở Vòng 1 ví dụ Knuth Shuffle, slide s39 cho `R = [2, 8, 6, 7, 5, 6, 7, 8]` đúng; tuy nhiên slide s40 hiển thị mảng sau vòng 1 là `ahgfedcb`, lệch so với kết quả chính xác của 3 phép swap `(8,2), (7,4), (6,3)` là **`ahfgecdb`**. Khi chạy hết các vòng `[6,7,8] → [4,5] → [3] → [2] → [1]`, kết quả cuối cùng là **`faeghcdb`**, khớp hoàn toàn với bản tuần tự ở slide s30.
   - `L5.pptx` chỉ nêu ý tưởng, hình vòng lặp và độ phức tạp `Θ(log n)` vòng cho *Knuth Shuffle* và *List Contraction* mà không in chứng minh chi tiết hay mã giả của *List Contraction*.

## 3. Tài liệu sinh tự động & kiểm chứng

- Hình vẽ: `/home/hung/UIT/CK1/on_tap/nt538/hinh/*.png` (11 ảnh PNG)
- Script vẽ hình: `/home/hung/UIT/CK1/on_tap/nt538/hinh/script/generate_figures.py`
- Script kiểm chứng toàn bộ ví dụ và công thức: `/home/hung/UIT/CK1/on_tap/nt538/hinh/script/verify_algorithms.py` (đã chạy và xác nhận `PASS` 10/10)

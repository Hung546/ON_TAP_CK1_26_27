# Nhóm 3: Thời gian thực và Pipeline *(Chuyên đề 7–9)*

> **Nguồn duy nhất:** `CE224_On_tap.docx` (V5, Chuyên đề 7–9) và phạm vi câu hỏi `CE224_De_A.docx` (câu 17–24) & `CE224_De_B.docx` (câu 18–25).

---

## Chuyên đề 7. Lịch tác vụ, đáp ứng và hạn (`CE224_On_tap.docx`, tr. 14–15)

### 7.1. Ý tưởng cốt lõi *(cho người mới)* ★
- **Trên 1 lõi**, CPU giống như **1 người đầu bếp duy nhất** — hai tác vụ *không* thể chạy cùng lúc, tác vụ ưu tiên cao hơn đến thì được **chen ngang** (ngắt / chiếm quyền).
- **Thời gian đáp ứng $R$** gồm **cả thời gian chạy lẫn thời gian phải đứng chờ** do bị tác vụ ưu tiên cao hơn giành CPU.
- **Tải CPU $U$** là **tỷ lệ % thời gian bận trung bình** của CPU (ví dụ cứ `10 ms` lặp lại 1 lần và mỗi lần nấu mất `4 ms`, thì việc đó chiếm `4/10 = 40%` thời gian của đầu bếp).
- **Lưu ý bẫy:** Tổng tải CPU $U < 100\%$ *(trung bình còn rảnh)* **không** tự đảm bảo mọi tác vụ đều kịp hạn chót! Nếu một tác vụ ưu tiên cao chen đúng lúc gấp thì tác vụ kia vẫn có thể **trễ hạn** → phải vẽ lịch kiểm tra trực tiếp.

### 7.2. Công thức
$$R = t_{\text{finish}} - t_{\text{release}} \qquad \text{deadline}_{\text{abs}} = t_{\text{release}} + D$$
$$\text{Mức trễ hạn (khi } R > D\text{)} = R - D$$
$$U = \sum_i \frac{C_i}{T_i} = \frac{C_A}{T_A} + \frac{C_B}{T_B} + \dots \quad \text{(tải CPU định kỳ)}$$
$$\text{Jitter} = \max_i |t_{\text{actual},i} - t_{\text{ideal},i}|$$

- **Trong đó:**
  - $t_{\text{release}}$ *(ms hoặc s)*: thời điểm tác vụ được **phát hành** (bắt đầu đủ điều kiện xin chạy).
  - $t_{\text{finish}}$ *(ms hoặc s)*: thời điểm tác vụ **hoàn tất** toàn bộ công việc.
  - $R$ *(ms hoặc s)*: **thời gian đáp ứng** (gồm *cả* thời gian tự chạy *lẫn* thời gian chờ do bị tác vụ ưu tiên cao chiếm CPU).
  - $D$ *(ms hoặc s)*: **hạn chót tương đối** (*relative deadline* — khoảng tối đa cho phép kể từ lúc phát hành).
  - $\text{deadline}_{\text{abs}}$ *(ms hoặc s)*: **hạn chót tuyệt đối** trên trục thời gian (đạt hạn nếu $t_{\text{finish}} \le \text{deadline}_{\text{abs}}$, tức $R \le D$).
  - $C_i$ *(ms — ví dụ $C_A, C_B$)*: thời gian **cần CPU để chạy xong 1 lần** của tác vụ thứ $i$.
  - $T_i$ *(ms — ví dụ $T_A, T_B$)*: **chu kỳ lặp lại** của tác vụ thứ $i$ (cứ mỗi $T_i$ ms lại phát sinh 1 lần chạy mới).
  - $C_i / T_i$: **phần CPU riêng của tác vụ $i$** (mỗi chu kỳ dài $T_i$ mà phải chạy mất $C_i$).
  - $U$: tổng **tải CPU** (*CPU utilization*, dạng thập phân hoặc `%`, ví dụ `0,65 = 65%`).
  - $t_{\text{actual},i}, t_{\text{ideal},i}$ *(ms)*: mốc thời gian bắt đầu **thực tế** và **lý tưởng** ở lần thứ $i$.
  - $\text{Jitter}$ *(ms)*: **độ lệch thời gian** lớn nhất so với lịch lý tưởng.

### 7.3. Ví dụ giải theo bước
- **Đề bài:** Tác vụ A phát hành lúc `0 ms`, cần `4 ms` CPU, hạn chót $D_A = 6\text{ ms}$. Tác vụ B có ưu tiên cao hơn, đến lúc `2 ms` và cần `3 ms` CPU.
  **Yêu cầu:** Tính thời gian đáp ứng $R_A$, xem A có trễ hạn không, và tính tổng tải CPU $U$ nếu chu kỳ $T_A = 10\text{ ms}$, $T_B = 12\text{ ms}$.
- **Hiểu yêu cầu đề:**
  - *Thời gian đáp ứng $R_A$*: tổng thời gian từ lúc A xin chạy đến lúc A xong hẳn (**tính cả** đoạn đứng chờ B).
  - *Trễ hạn không?*: lấy $R_A$ so với hạn cho phép $D_A = 6\text{ ms}$ (vượt quá là trễ).
  - *Tổng tải CPU $U$*: xem tính trung bình cả A và B **chiếm hết bao nhiêu % thời gian của CPU**.

![Biểu đồ Gantt minh họa riêng cho đề 7.3](../hinh/docx_cd07_lich_tac_vu.png)

*Cách đọc hình:* Hình vẽ **riêng cho đề 7.3**. Từ `2 ms` đến `5 ms`, B (đỏ) chen ngang chiếm CPU khiến A (xanh) bị cắt làm 2 mảnh và xong ở mốc `7 ms` — vượt qua vạch hạn `6 ms`!

- **Bước 1 — Tóm tắt số liệu từ đề bài:**
  - Tác vụ **A**: phát hành $t_{\text{release},A} = 0\text{ ms}$, cần chạy $C_A = \mathbf{4\text{ ms}}$, hạn chót $D_A = 6\text{ ms}$, chu kỳ lặp $T_A = \mathbf{10\text{ ms}}$.
  - Tác vụ **B** *(ưu tiên cao hơn A)*: phát hành $t_{\text{release},B} = 2\text{ ms}$, cần chạy $C_B = \mathbf{3\text{ ms}}$, chu kỳ lặp $T_B = \mathbf{12\text{ ms}}$.
- **Bước 2 — Lần theo diễn biến chạy trên CPU:**
  1. Từ `0 ms → 2 ms`: chỉ có A nên **A chạy được `2 ms`** (lúc đầu cần `4 ms`, nên **còn thiếu `4 - 2 = 2 ms`**).
  2. Từ `2 ms → 5 ms`: B đến và ưu tiên cao hơn → **B chiếm CPU chạy trọn `3 ms`** (`2 + 3 = 5 ms`). Trong `3 ms` này, **A phải đứng chờ**.
  3. Từ `5 ms → 7 ms`: B xong, trả CPU lại cho A → **A chạy nốt `2 ms` còn thiếu** (`5 + 2 = 7 ms`) → hoàn tất ở $t_{\text{finish},A} = \mathbf{7\text{ ms}}$.
- **Bước 3 — Tính thời gian đáp ứng & kiểm tra trễ hạn:**
  - Thời gian đáp ứng: $R_A = t_{\text{finish},A} - t_{\text{release},A} = 7 - 0 = \mathbf{7\text{ ms}}$ *(chính là `4 ms` chạy + `3 ms` chờ B)*.
  - Kiểm tra hạn: vì $R_A = 7\text{ ms} > D_A = 6\text{ ms}$ → **A bị trễ hạn** $7 - 6 = \mathbf{1\text{ ms}}$.
- **Bước 4 — Tính tổng tải CPU $U$ (từ đâu ra `4/10` và `3/12`?):**
  - Áp dụng công thức: $U = \dfrac{C_A}{T_A} + \dfrac{C_B}{T_B}$
  - **Tác vụ A:** cứ mỗi chu kỳ $T_A = 10\text{ ms}$, A cần CPU $C_A = 4\text{ ms}$ → chiếm $\dfrac{C_A}{T_A} = \dfrac{\mathbf{4}}{\mathbf{10}} = 0{,}4 = \mathbf{40\%}$ CPU.
  - **Tác vụ B:** cứ mỗi chu kỳ $T_B = 12\text{ ms}$, B cần CPU $C_B = 3\text{ ms}$ → chiếm $\dfrac{C_B}{T_B} = \dfrac{\mathbf{3}}{\mathbf{12}} = 0{,}25 = \mathbf{25\%}$ CPU.
  - **Cộng lại:** $U = \dfrac{4}{10} + \dfrac{3}{12} = 0{,}4 + 0{,}25 = 0{,}65 = \mathbf{65\%}$
  - **Ý nghĩa:** dù tính trung bình CPU vẫn rảnh `35%` ($U = 65\% < 100\%$), tại khoảnh khắc `0–7 ms` vì B chen ngang đúng lúc A chưa xong nên A **vẫn trễ hạn `1 ms`**.

### 7.4. Tự luyện & đáp số
- **Đề:** Giữ nguyên A; đổi B đến lúc `3 ms` và chỉ cần `2 ms` CPU. A xong lúc nào, đạt hạn `6 ms` không?
- **Hiểu yêu cầu đề:**
  - *A xong lúc nào ($R_A$)*: đếm tổng thời gian từ lúc A bắt đầu xin chạy (`0 ms`) cho đến khi A làm xong hoàn toàn (cộng cả đoạn A bị B nhảy vào chen ngang).
- **Đáp số:** A chạy `0–3 ms` (còn `1 ms`) → B chạy `3–5 ms` → A chạy `5–6 ms`. $R_A = \mathbf{6\text{ ms}}$ → **đúng hạn** (`0 ms` dư).

### 7.5. Bảng điểm hay thi *(từ Đề A & Đề B)* ★

| Chủ đề | Ý chốt / ví dụ trong đề | Tham chiếu |
| :--- | :--- | :---: |
| **Cận trên nhánh rẽ** | Phần chung `3 ms` + đúng 1 nhánh (`4` hoặc `7 ms`) → cận trên $= 3 + \max(4,7) = \mathbf{10\text{ ms}}$ | Đề A câu 17 |
| **Jitter** | Bắt đầu `0, 11, 19, 30` so với lý tưởng `0, 10, 20, 30` → lệch `0, 1, 1, 0` → max = **`1 ms`** | Đề A câu 21 |
| **Đáp ứng bị ngắt** | Cần `6 ms`, bị ngắt `3 ms` *(nếu chạy ngay khi phát hành)*, hạn `8 ms` → $R = 9\text{ ms}$ → **trễ `1 ms`** | Đề A câu 22 |
| **Phần trăm CPU** | Hàm chạy `40` lần/s, mỗi lần `3 ms` → $40 \times 3 = 120\text{ ms/s} = \mathbf{12\%}$ | Đề B câu 18 |
| **Semaphore đếm** | `3` tác vụ dùng chung `2` bộ đệm giống nhau → **Semaphore đếm khởi tạo `2`** | Đề A câu 23 |
| **Tránh deadlock 2 khóa** | Mọi tác vụ lấy khóa theo **cùng thứ tự toàn cục** (luôn `K1` trước `K2`) | Đề B câu 19 |
| **Chờ sự kiện (ready ≠ running)** | Giới hạn chờ `30 ms`; sự kiện đến lúc `12 ms` nhưng tác vụ vẫn có thể chạy trễ hơn vì **tác vụ ưu tiên cao hơn đang giữ CPU** | Đề B câu 20 |
| **Đánh thức theo mốc cố định** | Mốc cách nhau `25 ms`, bắt đầu đúng mốc và chạy `7 ms` *(nếu không bị gián đoạn)* → còn chờ $25 - 7 = \mathbf{18\text{ ms}}$ | Đề B câu 23 |

---

## Chuyên đề 8. Ngắt (ISR), tác vụ và dữ liệu chia sẻ (`CE224_On_tap.docx`, tr. 16–17)

### 8.1. Ý tưởng cốt lõi *(cho người mới)* ★
- **Ngắt (ISR) phải thoát nhanh:** tưởng tượng **ISR như tiếng chuông cửa reo** — chỉ mở cửa nhận nhanh mảnh giấy ghi chú rồi đóng lại ngay, còn việc nặng (đọc kỹ, phân tích gói, in log) giao lại cho **tác vụ nền (`task`)** làm (Đề A câu 20).
- **Cờ đơn vs Hàng đợi (Queue):**
  - *Cờ đơn* giống **1 cái đèn báo sáng** — chỉ biết *"có ít nhất 1 sự kiện đã xảy ra"*, không đếm được có mấy lần hay lưu giờ xảy ra.
  - *Hàng đợi* giống **1 cái khay xếp phiếu theo thứ tự** — giữ được **từng sự kiện, dữ liệu kèm theo (`payload`), số lượng và đúng thứ tự đến**.
- **Tại sao `dem = dem + 1` lại dễ bị sai (Race condition)?**
  - Trong máy tính, câu lệnh `dem = dem + 1` **KHÔNG làm xong trong 1 nhịp**, mà bị tách thành **3 bước nhỏ**:
    1. **Đọc** giá trị `dem` từ bộ nhớ RAM.
    2. **Sửa** (tự cộng thêm `1` trong thanh ghi CPU).
    3. **Ghi** kết quả mới trả lại vào RAM.
  - Nếu 2 tác vụ cùng xen ngang giữa 3 bước này, chúng sẽ **ghi đè mất công của nhau** → gọi là **race condition** (*điều kiện tranh chấp*).
- **Từ khóa hay bẫy:** **`volatile` KHÔNG khóa 3 bước trên lại!** Nó chỉ ép CPU đọc từ RAM thật (tránh dùng giá trị cũ trong thanh ghi), chứ **không** biến `dem = dem + 1` thành **nguyên tử** (*atomic*). Muốn an toàn phải dùng **mutex** *(chìa khóa phòng)* hoặc **thao tác nguyên tử** (Đề B câu 22: bảo vệ cả cặp tọa độ `x, y`).

![ISR đưa sự kiện vào hàng đợi để tác vụ xử lý](../hinh/docx_cd08_isr_queue.png)

*Cách đọc hình:* ISR nằm ở đầu chuỗi (chạy rất ngắn), đẩy từng sự kiện vào hàng đợi, tác vụ nền lấy ra lần lượt theo đúng thứ tự FIFO để xử lý.

### 8.2. Ví dụ giải theo bước
- **Đề bài:** Biến chung `dem` đang bằng `5`. Hai tác vụ đều thực hiện tăng `dem = dem + 1` mà **không** khóa bảo vệ (cùng đọc `5` trước khi ghi).
  **Yêu cầu:** Cho biết giá trị cuối cùng của `dem`, giải thích vì sao bị sai và cách khắc phục để ra đúng `7`.
- **Hiểu yêu cầu đề:**
  - *Giá trị cuối cùng của `dem`*: con số còn lại trong RAM sau khi **cả 2 tác vụ** đều chạy xong `dem = dem + 1`.
  - *Vì sao bị sai*: đúng ra `5` tăng 2 lần phải thành `7`, nhưng do không có khóa nên 1 lần tăng bị ghi đè mất.
  - *Cách khắc phục*: làm sao để tác vụ này **làm xong trọn 3 bước Đọc → Cộng → Ghi** rồi tác vụ kia mới được vào.
- **Bước 1 — Theo dõi từng nhịp khi KHÔNG có khóa *(ra kết quả sai)*:**

| Nhịp | Tác vụ 1 làm gì | Tác vụ 2 làm gì | `dem` trong RAM |
| :---: | :--- | :--- | :---: |
| 0 | *(chưa chạy)* | *(chưa chạy)* | **`5`** |
| 1 | **Đọc** `dem` → nhớ số `5` | — | `5` |
| 2 | *(bị tạm dừng)* | **Đọc** `dem` → cũng nhớ số `5` | `5` |
| 3 | *(đang chờ)* | **Cộng 1** (`5+1=6`) → **Ghi** `6` | **`6`** |
| 4 | **Cộng 1** (`5+1=6`) → **Ghi** `6` *(đè lên!)* | *(đã xong)* | **`6`** ❌ |

  - **Kết quả lỗi:** cả hai đều lấy mốc **`5`** để cộng `1`, nên đều ghi **`6`**. Đáng lẽ phải là **`7`**, nhưng bị **mất 1 lần tăng**!
- **Bước 2 — Cách sửa để ra đúng `7` *(dùng Mutex hoặc thao tác nguyên tử)*:**
  1. **Tác vụ 1 lấy khóa (`lock`)** → đọc `5` → cộng thành `6` → ghi `dem = 6` → **mở khóa (`unlock`)**.
  2. Lúc này **Tác vụ 2 mới được lấy khóa** → đọc **`6`** *(số mới nhất!)* → cộng thành `7` → ghi `dem = 7` → **mở khóa**.
  3. **Kết quả đúng:** **`7`** *(không mất lần tăng nào)*.
- **Bài tương tự *(Đề A câu 19 — giải nhanh)*:** Ban đầu `dem = 12`, hai tác vụ cùng đọc `12` rồi lần lượt cộng `1` và ghi `13` → kết quả cuối cùng trong RAM chỉ là **`13`** (mất 1 lần tăng; nếu có khóa thì phải ra **`14`**).

### 8.3. Tự luyện & đáp số
- **Đề:** Ba sự kiện đến trước khi tác vụ kịp chạy.
  **Yêu cầu:** So sánh **cờ đơn** và **hàng đợi 3 chỗ trống** khi chương trình cần lưu **dấu thời gian** của từng sự kiện.
- **Hiểu yêu cầu đề:**
  - *Dấu thời gian (timestamp)*: thời điểm chính xác lúc mỗi sự kiện xảy ra (ví dụ sự kiện 1 lúc `10 ms`, sự kiện 2 lúc `14 ms`, sự kiện 3 lúc `21 ms`).
- **Đáp số:**
  - **Cờ đơn:** chỉ bật từ `0 → 1` ở sự kiện đầu, nên **không phân biệt được `1` hay `3` sự kiện** và **mất sạch dấu thời gian**.
  - **Hàng đợi 3 chỗ:** lưu đủ cả **`3` sự kiện** kèm dấu thời gian của từng cái theo **đúng thứ tự đến (FIFO)**.

---

## Chuyên đề 9. Độ trễ và thông lượng — Pipeline (`CE224_On_tap.docx`, tr. 18–19)

### 9.1. Ý tưởng cốt lõi ★
- **Độ trễ (*latency*):** thời gian 1 mẫu đi từ đầu vào đến đầu ra.
- **Thông lượng (*throughput*):** tốc độ hoàn tất mẫu ở trạng thái ổn định.
- Khi các tầng chạy trên **tài nguyên riêng có bộ đệm**, mẫu đầu tốn *tổng* các tầng, còn các kết quả tiếp theo ra cách nhau bởi **tầng chậm nhất** (*bottleneck*). Trên 1 lõi *không* được giả định chồng lấp nếu dùng chung tài nguyên!

![Sơ đồ pipeline 3 tầng và nhịp đầu ra](../hinh/docx_cd09_pipeline.png)

*Cách đọc hình:* Thời gian ra mẫu đầu là tổng độ dài 3 tầng; khoảng cách giữa 2 mẫu liên tiếp sau đó bằng tầng dài nhất.

### 9.2. Công thức
$$\text{latency}_{\text{first}} = \sum_i t_{\text{stage},i}$$
$$\text{throughput\_interval} \approx \max_i (t_{\text{stage},i})$$
$$\text{time}(K\text{ mẫu}) = \text{latency}_{\text{first}} + (K - 1) \times \text{throughput\_interval}$$
$$\text{time}_{\text{song song}} = t_{\text{tuần tự}} + \frac{t_{\text{song song}}}{p} \quad \text{(hoặc } \max(t_1, t_2) + t_{\text{ghép}}\text{)}$$

- **Trong đó:**
  - $t_{\text{stage},i}$ *(ms hoặc µs)*: thời gian xử lý của **tầng thứ $i$** trong pipeline.
  - $\text{latency}_{\text{first}}$ *(ms hoặc µs)*: **độ trễ của mẫu đầu tiên** đi từ đầu vào đến đầu ra.
  - $\text{throughput\_interval}$ *(ms/mẫu)*: khoảng cách thời gian giữa **2 kết quả liên tiếp** khi pipeline đã đầy (bị giới hạn bởi tầng chậm nhất).
  - $K$: tổng số mẫu cần hoàn tất.
  - $t_{\text{tuần tự}}$ *(ms)*: phần công việc **không** thể chia song song (luôn phải chạy lần lượt).
  - $t_{\text{song song}}$ *(ms)*: phần công việc chia đều được cho $p$ lõi xử lý ($p$: số lõi).
  - $t_1, t_2$ *(ms)*: thời gian của 2 nhánh độc lập chạy đồng thời; $t_{\text{ghép}}$ *(ms)*: thời gian gộp kết quả sau cùng.

### 9.3. Hiểu trực quan & giải chi tiết 1 bài gốc (`CE224_On_tap.docx` tr. 19)

- **Hiểu "Pipeline" trong 5 giây:** Hãy tưởng tượng **dây chuyền rửa xe 3 công đoạn** chạy song song trên 3 khoang riêng. **Chiếc xe đầu tiên** phải đi qua cả 3 khoang nên tốn **tổng** thời gian. Nhưng khi cả 3 khoang đều đầy, **khoang chậm nhất** quyết định cứ bao lâu lại có 1 chiếc xe rời dây chuyền!
- **Đề bài:** Một pipeline gồm 3 tầng chạy trên 3 tài nguyên riêng (có bộ đệm giữa các tầng) lần lượt tốn **`2 ms`**, **`6 ms`**, và **`4 ms`**. Cần xử lý liên tiếp **`5` mẫu** (`M1`..`M5`).
  **Yêu cầu:** Tính thời gian hoàn tất mẫu đầu tiên, khoảng cách giữa 2 mẫu liên tiếp khi dây chuyền đã đầy, và thời điểm hoàn tất mẫu thứ `5` (so với chạy tuần tự).

![Dây chuyền 3 tầng minh họa đúng số đề 9.3](../hinh/intuition_pipeline_conveyor.png)

*Cách đọc hình:* Hình vẽ **riêng cho đề 9.3** (`2 – 6 – 4 ms`, `5` mẫu).

- **Giải chậm từng bước:**
  1. **Mẫu 1 (`M1`):** `0→2` (Tầng 1), `2→8` (Tầng 2), `8→12` (Tầng 3) → **xong lúc `12 ms`**.
  2. **Nhịp đầu ra ổn định:** vì Tầng 2 mất `6 ms` lâu nhất, các mẫu rời Tầng 3 cách nhau đúng **`6 ms`**.
  3. **5 mẫu hoàn tất lúc:** `12, 18, 24, 30, 36 ms` *(tiết kiệm hẳn `24 ms` so với tuần tự `5 × 12 = 60 ms`)*.

### 9.4. Tự luyện tương tự *(giải nhanh)*
- **Đề (dựa theo bài gốc):** Tầng 2 giảm từ `6 ms` xuống `3 ms` (`2, 3, 4 ms`). Tầng nào nghẽn mới? Mẫu thứ `5` xong lúc nào?
- **Hiểu yêu cầu đề:**
  - *Tầng nghẽn mới*: tầng tốn **nhiều thời gian nhất** — nó quyết định nhịp nhả sản phẩm của cả dây chuyền.
  - *Mẫu thứ `5` xong lúc nào*: thời điểm chiếc mẫu thứ `5` bước ra khỏi tầng cuối cùng (`mẫu đầu + 4 × nhịp ra`).
- **Giải nhanh:**
  - Tầng 3 (**`4 ms`**) nghẽn mới
  - Mẫu 1 xong lúc `2 + 3 + 4 = 9 ms`
  - Mẫu 5 xong lúc $9 + 4 \times 4 = \mathbf{25\text{ ms}}$

### 9.5. Hai câu đa lõi trong Đề A & Đề B
- **Đề A câu 24:** Hai lõi chạy 2 phần độc lập `8 ms` và `5 ms`, sau đó ghép `2 ms` → $\max(8,5) + 2 = \mathbf{10\text{ ms}}$.
- **Đề B câu 24:** `30 ms` tuần tự + `60 ms` chia đều `3` lõi → $30 + 60/3 = \mathbf{50\text{ ms}}$.

---

## Tóm tắt công thức Nhóm 3

| Đại lượng | Công thức | Lưu ý |
| :--- | :--- | :--- |
| Thời gian đáp ứng | $R = t_{\text{finish}} - t_{\text{release}}$ | Gồm cả chạy + chờ bị chiếm CPU |
| Tải CPU định kỳ | $U = \sum (C_i / T_i)$ | $U < 100\%$ vẫn có thể trễ deadline |
| Jitter | $\max \lvert t_{\text{actual}} - t_{\text{ideal}} \rvert$ | So từng mốc với lịch lý tưởng |
| Thời gian hoàn tất $K$ mẫu pipeline | $\sum t_i + (K-1)\max(t_i)$ | Cần tài nguyên riêng + bộ đệm |
| Song song $p$ lõi | $t_{\text{seq}} + t_{\text{par}}/p$ | Bỏ qua chi phí đồng bộ nếu đề ghi vậy |

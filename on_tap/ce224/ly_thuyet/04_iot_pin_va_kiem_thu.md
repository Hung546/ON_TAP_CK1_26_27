# Nhóm 4: IoT, Pin và Kiểm thử *(Chuyên đề 10–12)*

> **Nguồn duy nhất:** `CE224_On_tap.docx` (V5, Chuyên đề 10–12) và phạm vi câu hỏi `CE224_De_A.docx` (câu 25–30) & `CE224_De_B.docx` (câu 26–30).

---

## Chuyên đề 10. Bộ đệm khi mạng gián đoạn `[MỞ RỘNG]` (`CE224_On_tap.docx`, tr. 20–21)

### 10.1. Ý tưởng cốt lõi ★
- Khi **mất mạng**: gói mới tiếp tục sinh, không gửi đi được → tồn đọng (*backlog*) tăng lên.
- Khi **có mạng lại**: dữ liệu cũ được gửi đi **trong khi gói mới vẫn tiếp tục sinh** → tốc độ giảm tồn ròng là `send_rate - arrival_rate`.
- Nếu `send_rate ≤ arrival_rate`, backlog **không bao giờ tự vơi**!

![Đồ thị backlog khi mất mạng và khi kết nối lại](../hinh/docx_cd10_buffer.png)

*Cách đọc hình:* Đoạn tăng dốc ứng với lúc mất mạng (tốc độ $+r_{\text{in}}$); đoạn giảm dốc ứng với lúc kết nối lại (tốc độ ròng $r_{\text{send}} - r_{\text{in}}$).

### 10.2. Công thức
$$\text{backlog}_{\text{final}} = \text{backlog}_{\text{initial}} + \text{arrivals} - \text{sent}$$
$$t_{\text{drain}} = \frac{\text{backlog}}{\text{send\_rate} - \text{arrival\_rate}} \qquad (\text{cần } \text{send\_rate} > \text{arrival\_rate})$$

- **Trong đó:**
  - $\text{backlog}_{\text{initial}}$ *(gói hoặc byte)*: lượng dữ liệu **đã tồn sẵn** trong bộ đệm từ trước.
  - $\text{arrivals}$ *(gói hoặc byte)*: lượng dữ liệu **mới sinh thêm** trong suốt khoảng mất mạng ($\text{arrivals} = \text{arrival\_rate} \times t_{\text{mất mạng}}$).
  - $\text{sent}$ *(gói hoặc byte)*: lượng dữ liệu đã gửi thành công (bằng `0` khi mất mạng).
  - $\text{backlog}_{\text{final}}$ *(gói hoặc byte)*: tổng tồn đọng còn lại trong bộ đệm.
  - $\text{send\_rate}$ *(gói/s hoặc byte/s)*: tốc độ gửi đi khi mạng kết nối lại.
  - $\text{arrival\_rate}$ *(gói/s hoặc byte/s)*: tốc độ sinh dữ liệu mới (phải cùng đơn vị với $\text{send\_rate}$ và $\text{backlog}$).
  - $t_{\text{drain}}$ *(s)*: thời gian cần để **xả cạn** toàn bộ lượng tồn đọng $\text{backlog}$ (chỉ tồn tại khi $\text{send\_rate} > \text{arrival\_rate}$).

### 10.3. Ví dụ giải theo bước
- **Đề bài:** Một nút IoT sinh đều `3` gói/s (mỗi gói `20 byte`), trong bộ đệm đã có sẵn `60` gói thì bị **mất mạng `60 s`**. Khi có mạng lại, nút gửi được `9` gói/s.
  **Yêu cầu:** Tính số gói và số byte tồn đọng lúc vừa có mạng lại, và thời gian cần thiết để xả hết tồn đọng (`t_drain`).
- **Tồn sau mất mạng:** $60 + 3 \times 60 = \mathbf{240\text{ gói}}$ ($\times 20 = \mathbf{4800\text{ byte}}$).
- **Tốc độ dọn ròng:** $9 - 3 = 6\text{ gói/s}$ → **$t_{\text{drain}} = 240 / 6 = \mathbf{40\text{ s}}$**.

### 10.4. Tự luyện & đáp số
- **Đề:** Có `240` gói tồn (`20 byte/gói`), muốn dọn hết trong `30 s` trong khi vẫn sinh `3` gói/s. Tính tốc độ gửi tối thiểu (`gói/s` và `byte/s`).
- **Hiểu yêu cầu đề:**
  - *Tốc độ gửi tối thiểu*: mỗi giây phải đẩy đi **ít nhất bao nhiêu gói** để vừa tiêu thụ hết gói mới đẻ ra (`3 gói/s`), vừa dọn sạch đống `240` gói cũ trong đúng `30 s`.
- **Đáp số:** Tốc độ dọn ròng $= 240 / 30 = 8\text{ gói/s}$ → tốc độ gửi tối thiểu $= 8 + 3 = \mathbf{11\text{ gói/s}} = \mathbf{220\text{ byte/s}}$ hữu ích.

### 10.5. Dạng câu IoT trong Đề A & Đề B ★
- **Đề A câu 25:** Mất mạng `90 s`, sinh `2` bản ghi/s → cần tối thiểu $90 \times 2 = \mathbf{180}$ chỗ trống.
- **Đề A câu 26:** Gói MQTT gửi lại sau khi mất xác nhận → tránh ghi trùng ở máy chủ bằng **mã thiết bị + số thứ tự (`sequence`) duy nhất**.
- **Đề B câu 26:** Cảm biến chỉ có giao tiếp nối tiếp cục bộ → chuyển bản tin lên mạng IP nhờ **Gateway** có 2 giao diện tương ứng.
- **Đề B câu 27:** Nhận các số thứ tự `70, 71, 74, 75` (liên tiếp, không quay vòng) → thiếu `72, 73` (**`2` bản tin**).
- **Đề B câu 28:** `3` nút, mỗi nút gửi `80 byte` mỗi `200 ms` (`5` gói/s) → tổng tốc độ $= 3 \times 5 \times 80 = \mathbf{1200\text{ byte/s}}$.

---

## Chuyên đề 11. Dòng trung bình, pin và chu kỳ hoạt động `[MỞ RỘNG]` (`CE224_On_tap.docx`, tr. 22–23)

### 11.1. Ý tưởng cốt lõi ★
- **Dòng đỉnh** quyết định nguồn có cấp đủ tức thời hay không.
- **Dòng trung bình** dùng để ước lượng thời gian pin lý tưởng (cộng điện lượng $I_i t_i$ từng chế độ rồi chia tổng thời gian $\sum t_i$).
- Khi làm thật cần nhớ hiệu suất chuyển đổi và dung lượng dùng được làm thời gian pin thật thấp hơn giá trị lý tưởng.

![Chu kỳ dòng tiêu thụ đo — gửi — ngủ](../hinh/docx_cd11_pin.png)

*Cách đọc hình:* Diện tích dưới đường dòng điện trong một chu kỳ chính là điện lượng tiêu thụ ($\text{mA}\cdot\text{s}$).

### 11.2. Công thức
$$I_{\text{avg}} = \frac{\sum (I_i \, t_i)}{\sum t_i}$$
$$t_{\text{ideal}}(\text{giờ}) = \frac{\text{capacity (mAh)}}{I_{\text{avg}} \text{ (mA)}}$$

- **Trong đó:**
  - $I_i$ *(mA)*: **dòng điện tiêu thụ** của thiết bị ở chế độ thứ $i$ (vd. đo, gửi, ngủ).
  - $t_i$ *(s hoặc ms)*: **thời gian** thiết bị ở trong chế độ thứ $i$ trong 1 chu kỳ (mọi $t_i$ phải cùng đơn vị).
  - $I_i \, t_i$ *(mA·s)*: **điện lượng** tiêu thụ ở chế độ $i$.
  - $\sum t_i$ *(s)*: tổng độ dài của 1 chu kỳ hoạt động.
  - $I_{\text{avg}}$ *(mA)*: **dòng tiêu thụ trung bình** cả chu kỳ.
  - $\text{capacity}$ *(mAh)*: **dung lượng pin** (miliampe–giờ).
  - $t_{\text{ideal}}$ *(giờ)*: **thời gian chạy pin lý tưởng** (thực tế thường thấp hơn do hao phí mạch nguồn và giới hạn xả pin).

### 11.3. Ví dụ giải theo bước
- **Đề bài:** Trong mỗi chu kỳ `10 s`, thiết bị đo `12 mA` trong `1 s`, gửi `36 mA` trong `1 s`, và ngủ `0,5 mA` trong `8 s`. Dùng pin lý tưởng `1040 mAh`.
  **Yêu cầu:** Tính điện lượng mỗi chu kỳ, dòng trung bình $I_{\text{avg}}$, tuổi thọ pin lý tưởng, và so sánh xem giảm nửa dòng ngủ hay giảm nửa dòng gửi tiết kiệm điện hơn.
- **Điện lượng:** $12\times 1 + 36\times 1 + 0{,}5\times 8 = 12 + 36 + 4 = \mathbf{52\text{ mA}\cdot\text{s}}$.
- **Dòng trung bình:** $I_{\text{avg}} = 52 / 10 = \mathbf{5{,}2\text{ mA}}$ → thời gian pin $= 1040 / 5{,}2 = \mathbf{200\text{ giờ}}$.
- **So sánh tối ưu:** giảm nửa dòng ngủ tiết kiệm `2 mA·s/chu kỳ`; giảm nửa dòng gửi tiết kiệm **`18 mA·s/chu kỳ`** (hiệu quả hơn nhiều khi giữ nguyên thời gian!).

### 11.4. Tự luyện & đáp số
- **Đề:** Giữ `1 s` đo và `1 s` gửi, tăng ngủ lên `18 s` (chu kỳ `20 s`). Tính $I_{\text{avg}}$ và số bản tin/phút.
- **Hiểu yêu cầu đề:**
  - *$I_{\text{avg}}$*: mức dòng điện tương đương nếu thiết bị rút đều suốt cả chu kỳ `20 s` (cộng `mA·s` từng chế độ rồi chia `20 s`).
  - *Số bản tin/phút*: trong `60 s` thiết bị kịp thức dậy và gửi đi được bao nhiêu lần.
- **Đáp số:**
  - Điện lượng $= 12 + 36 + 0{,}5\times 18 = 57\text{ mA}\cdot\text{s}$
  - $I_{\text{avg}} = 57 / 20 = \mathbf{2{,}85\text{ mA}}$
  - Số bản tin $= 60 / 20 = \mathbf{3\text{ bản tin/phút}}$

### 11.5. Dạng câu trong Đề A & Đề B
- **Đề A câu 28:** `20 mA` (`1 s`) + `2 mA` (`9 s`) → $(20 + 18)/10 = \mathbf{3{,}8\text{ mA}}$.
- **Đề B câu 1:** Pin lý tưởng `240 mAh`, chạy `48 h` → $I_{\text{avg,max}} = 240 / 48 = \mathbf{5\text{ mA}}$.

---

## Chuyên đề 12. Thiết kế để có thể kiểm thử (`CE224_On_tap.docx`, tr. 24–25)

### 12.1. Ý tưởng cốt lõi ★
- Biến các từ mơ hồ (*"nhanh", "ổn định", "ít hao pin", "dễ dùng"*) thành **đại lượng đo được**, có nêu **tải, khoảng quan sát và ngưỡng chấp nhận** (Đề B câu 30).
- Với lấy mẫu định kỳ, để tìm **cận trễ xấu nhất**: đặt sự kiện **sát ngay sau lần lấy mẫu vừa xong** → phải chờ gần `1` chu kỳ tới mẫu đầu, cộng thêm `(N_samples - 1)` chu kỳ xác nhận nếu cần nhiều mẫu liên tiếp (tài liệu gộp thành `T_sample × N_samples` cho trường hợp xác nhận `N` mẫu liên tiếp!).

![Phân tích cận trễ lớn nhất khi lấy mẫu định kỳ](../hinh/docx_cd12_kiem_thu.png)

*Cách đọc hình:* Sự kiện đến ngay sau mốc `t = 0` chịu trễ lớn nhất qua đủ $N_{\text{samples}}$ chu kỳ đọc + thời gian xử lý + thời gian đầu ra.

### 12.2. Công thức
$$R_{\max} \approx T_{\text{sample}} \times N_{\text{samples}} + T_{\text{process}} + T_{\text{output}}$$
$$\text{Đạt hạn nếu } R_{\max} \le D$$

- **Trong đó:**
  - $T_{\text{sample}}$ *(ms)*: **chu kỳ lấy mẫu / đọc chân** định kỳ của hệ thống.
  - $N_{\text{samples}}$ *(mẫu)*: **số mẫu liên tiếp** cần đọc để phát hiện & xác nhận sự kiện (vd. cần 2 mẫu cùng mức $\Rightarrow N_{\text{samples}} = 2$).
  - $T_{\text{process}}$ *(ms)*: thời gian **xử lý** trong MCU sau khi đã xác nhận sự kiện.
  - $T_{\text{output}}$ *(ms)*: thời gian **đáp ứng đầu ra** (bật đèn, đóng rơ-le, truyền xong bản tin UART...).
  - $R_{\max}$ *(ms)*: **cận trên độ trễ xấu nhất** (khi sự kiện xảy ra sát ngay sau lần đọc vừa xong).
  - $D$ *(ms)*: **hạn chót (*deadline*)** yêu cầu của hệ thống.

### 12.3. Ví dụ giải theo bước
- **Đề bài:** MCU đọc chân cảm biến mỗi `20 ms`, cần `2` mẫu liên tiếp cùng mức để xác nhận, xử lý mất `4 ms`, bật đèn mất `3 ms`. Hạn chót của hệ thống là $D = 50\text{ ms}$.
  **Yêu cầu:** Tính cận trên độ trễ xấu nhất $R_{\max}$ và kết luận hệ thống có đạt hạn không.
- **Lời giải:** $R_{\max} = 20 \times 2 + 4 + 3 = \mathbf{47\text{ ms}} \le 50\text{ ms}$ (**đạt**, còn dư `3 ms`).

### 12.4. Tự luyện & đáp số
- **Đề:** Tăng chu kỳ đọc lên `25 ms`, xử lý + đầu ra = `7 ms`. Cận trên? Chu kỳ nguyên lớn nhất để đạt hạn `50 ms`?
- **Hiểu yêu cầu đề:**
  - *Cận trên ($R_{\max}$)*: thời gian phản hồi **lâu nhất có thể** khi sự kiện đến đúng ngay sau lần đọc vừa xong.
  - *Chu kỳ nguyên lớn nhất*: được phép đọc **chậm nhất mỗi bao nhiêu ms** (làm tròn xuống số nguyên) để vẫn kịp hạn `50 ms`.
- **Đáp số:** $R_{\max} = 2 \times 25 + 7 = \mathbf{57\text{ ms}}$ (không đạt). Giải $2T + 7 \le 50 \Rightarrow T \le 21{,}5\text{ ms}$ → chu kỳ nguyên lớn nhất là **`21 ms`**.

### 12.5. Các ý kiểm thử & độ tin cậy trong Đề A & Đề B ★
- **Watchdog (Đề A câu 27):** làm mới (*kick*) watchdog trong **ngắt định kỳ** trong khi luồng chính bị treo → **watchdog có thể bỏ sót lỗi treo**!
- **So sánh 2 bản firmware (Đề A câu 29):** muốn cô lập ảnh hưởng của thay đổi mã → **phát lại cùng chuỗi đầu vào trên cùng bo mạch**.
- **Thời gian thực cứng (Đề A câu 30):** giảm trung bình nhưng **vẫn có lần vượt hạn cứng** → **CHƯA ĐẠT**.
- **Đo overhead ghi log (Đề B câu 21):** so sánh **cùng tải** khi **bật và tắt** ghi log.
- **Thử mất điện khi lưu cấu hình (Đề B câu 29):** tiêu chí đúng là **khởi động lại với bản cũ hoặc bản mới hợp lệ** (không chấp nhận bản lai/nửa vời).

---

## Tóm tắt công thức Nhóm 4

| Đại lượng | Công thức | Lưu ý |
| :--- | :--- | :--- |
| Tồn đọng sau mất mạng | $\text{backlog}_0 + r_{\text{in}}\cdot t_{\text{off}}$ | Cộng thêm gói có sẵn trước đó |
| Thời gian xả tồn đọng | $\text{backlog} / (r_{\text{send}} - r_{\text{in}})$ | Chỉ hội tụ khi $r_{\text{send}} > r_{\text{in}}$ |
| Dòng trung bình | $I_{\text{avg}} = \sum(I_i t_i)/\sum t_i$ | Cộng `mA·s` rồi chia tổng `s` |
| Thời gian pin lý tưởng | $t = C(\text{mAh}) / I_{\text{avg}}(\text{mA})$ | Kết quả ra đơn vị giờ (`h`) |
| Cận trên trễ lấy mẫu | $T_{\text{sample}} N_{\text{samples}} + T_{\text{proc}} + T_{\text{out}}$ | Kiểm chứng $R_{\max} \le D$ |

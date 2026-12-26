# Chương 4: Phân tích mạch khuếch đại dùng BJT (tín hiệu nhỏ AC)

> **Nguồn slide:** `Buồi 04. Chương 04 - Transistor tt.pdf` (15 trang; tên chương trong slide: *Chương 4 — Phân tích các mạch khuếch đại*), kết hợp mô hình tương đương AC đã trình bày ở `Buồi 03. Chương 03 - Transistor.pdf` tr. 75, 81–97.  
> **Đối chiếu đề thi:** Có câu hỏi về ảnh hưởng của tụ bypass $C_E$ trong mạch CE và thay đổi $R_E$ trong mạch CC ở `Buổi 07 -TestGK.pdf` (câu 14, 15).

## 1. Mục tiêu chương
- Chuyển đổi từ mạch khuếch đại BJT thực tế sang mạch tương đương tín hiệu nhỏ AC (mô hình $r_e$).
- Tính các thông số tín hiệu nhỏ: độ lợi điện áp $A_v$, độ lợi dòng điện $A_i$, độ lợi công suất $A_p$, trở kháng vào $Z_i$ ($R_{in}$) và trở kháng ra $Z_o$ ($R_{out}$) cho mạch **CE** và **CC**.
- Đánh giá vai trò của tụ liên lạc ($C_1, C_2$) và tụ thoát cực phát ($C_E$).

## 2. Kiến thức trọng tâm

### 2.1. Quy tắc vẽ mạch tương đương xoay chiều (AC) (`Buồi 03` tr. 81–87)
Để phân tích tín hiệu nhỏ AC quanh điểm tĩnh $Q$ (đã tính theo Chương 3):
1. **Nối tắt** tất cả nguồn áp một chiều ($V_{CC} \to \text{GND}$).
2. **Nối tắt** các tụ liên lạc ($C_1, C_2$) và tụ bypass ($C_E$) ở dải tần giữa.
3. Thay BJT bằng **mô hình tương đương $r_e$** (điện trở động mối nối B–E):
   $$r_e = \frac{26\,\text{mV}}{I_{E(\text{DC})}} \approx \frac{26\,\text{mV}}{I_{C(\text{DC})}} \quad (\Omega)$$
   *(Tương đương với mô hình thông số $h$: $h_{ie} = \beta r_e$, $h_{fe} = \beta$, $h_{ib} = r_e$, $h_{fb} = -\alpha \approx -1$ — `Buồi 03` tr. 87.)*
4. Các thông số cần xác định:
   $$A_v = \frac{v_o}{v_i}, \qquad A_i = \frac{i_o}{i_i} = -A_v \frac{Z_i}{R_C}, \qquad A_p = |A_v \cdot A_i|, \qquad Z_i = \frac{v_i}{i_i}, \qquad Z_o = \left.\frac{v_o}{i_o}\right|_{v_i = 0}$$

### 2.2. ★ Mạch khuếch đại CE (Common Emitter) (`Buồi 03` tr. 88–96; `Buồi 04` tr. 4–9)

![Mạch tương đương AC mô hình re của mạch khuếch đại CE](../hinh/ch04_bjt_ce_ac.png)
*Hình 4.1: Mạch tương đương xoay chiều (mô hình $r_e$) của tầng khuếch đại CE. Với mạch phân cực cầu chia áp, thay $R_B$ bằng $R_1 \parallel R_2$. Nếu có tụ bypass $C_E$ mắc song song $R_E$ thì nhánh $R_E$ bị nối tắt xuống mass.*

| Thông số | **Không có tụ $C_E$** (còn $R_E$ trên AC) | **Có tụ bypass $C_E$** (ngắn mạch $R_E$ trên AC) |
| :--- | :---: | :---: |
| Trở kháng vào nhìn vào cực B ($Z_b$) | $\beta(r_e + R_E) \approx \beta R_E$ | $\beta r_e$ |
| Trở kháng vào toàn mạch ($Z_i$) | $R_B \parallel Z_b$ (hoặc $R_1 \parallel R_2 \parallel Z_b$) | $R_B \parallel \beta r_e$ |
| Độ lợi áp ($A_v$) | $-\dfrac{R_C}{r_e + R_E} \approx -\dfrac{R_C}{R_E}$ | $-\dfrac{R_C}{r_e}$ **(rất lớn!)** |
| Trở kháng ra ($Z_o$) | $R_C$ | $R_C$ |
| Độ lợi dòng ($A_i$) | $-A_v \dfrac{Z_i}{R_C}$ | $-A_v \dfrac{Z_i}{R_C}$ |

- **★ Đặc trưng (dễ hỏi trắc nghiệm):** Dấu âm ($-$) trong $A_v$ biểu thị ngõ ra **ngược pha $180^\circ$** với ngõ vào. Nếu **bỏ tụ $C_E$**, điện trở $R_E$ xuất hiện ở mẫu số của $A_v$ nên **$|A_v|$ giảm mạnh** nhưng $Z_i$ tăng và mạch ổn định hơn (`TestGK` câu 14).
- **Tóm tắt slide (`Buồi 04` tr. 9):** Mạch CE có **độ lợi áp cao** và **độ lợi dòng cao**.

### 2.3. Mạch khuếch đại CC (Common Collector / Emitter Follower) (`Buồi 04` tr. 10–12)
Tín hiệu vào ở cực Base, lấy ra ở cực Emitter (không có $R_C$ trên đường tín hiệu AC, cực Collector nối mass AC):
- **Độ lợi áp:** $A_v = \dfrac{R_E}{r_e + R_E} \approx 1$ (cùng pha, không đảo). *(Nếu tăng $R_E$ lên nhiều lần, $A_v$ tăng nhẹ tiến gần 1 — `TestGK` câu 15.)*
- **Trở kháng vào:** $Z_i = R_B \parallel \beta(r_e + R_E)$ **(rất lớn)**.
- **Trở kháng ra:** $Z_o \approx R_E \parallel r_e$ **(rất nhỏ)**.
- **Tóm tắt slide (`Buồi 04` tr. 12):** Độ lợi áp $\approx 1$, trở kháng vào lớn, độ lợi dòng cao → chuyên dùng làm **mạch đệm phối hợp trở kháng (buffer)**.

### 2.4. Bảng so sánh nhanh CE – CC – CB
| Tiêu chí | CE (phát chung) | CC (thu chung) | CB (nền chung) |
| :--- | :---: | :---: | :---: |
| Độ lợi áp $A_v$ | Lớn (đảo pha) | $\approx 1$ (cùng pha) | Lớn (cùng pha) |
| Độ lợi dòng $A_i$ | Lớn | Lớn | $\approx 1$ |
| Trở kháng vào $Z_i$ | Trung bình | **Rất lớn** | Nhỏ |
| Trở kháng ra $Z_o$ | Trung bình ($\approx R_C$) | **Rất nhỏ** | Lớn |

## 3. Ví dụ giải từng bước

### Ví dụ 4.1 — Phân tích AC mạch khuếch đại CE (tiếp nối Chương 3, Hình 3.2)
Từ kết quả phân tích DC ở Chương 3 (Ví dụ 3.2, Thevenin): $R_{TH} = R_1 \parallel R_2 = 3.59\,\text{k}\Omega$, $I_C = 4.804\,\text{mA}$, $\beta = 100$, $R_C = 1.0\,\text{k}\Omega$, $R_E = 560\,\Omega$.
- **Bước 1 (Tính $r_e$):**
  $$r_e = \frac{26\,\text{mV}}{I_C} = \frac{26}{4.804} \approx 5.41\,\Omega$$
- **Bước 2 (Trường hợp KHÔNG có tụ bypass $C_E$):**
  $$A_v = -\frac{R_C}{r_e + R_E} = -\frac{1000}{5.41 + 560} \approx -1.77$$
  $$Z_b = \beta(r_e + R_E) = 100 \times 565.41 = 56.54\,\text{k}\Omega$$
  $$Z_i = R_{TH} \parallel Z_b = 3.59\,\text{k}\Omega \parallel 56.54\,\text{k}\Omega \approx 3.37\,\text{k}\Omega, \qquad Z_o = R_C = 1.0\,\text{k}\Omega$$
- **Bước 3 (Trường hợp CÓ tụ bypass $C_E$):**
  $$A_v = -\frac{R_C}{r_e} = -\frac{1000}{5.41} \approx -184.8$$
  $$Z_b = \beta r_e = 100 \times 5.41 = 541\,\Omega \implies Z_i = 3.59\,\text{k}\Omega \parallel 541\,\Omega \approx 470.3\,\Omega$$

*(Nhận xét: Gắn thêm $C_E$ làm độ lợi áp $|A_v|$ tăng hơn 100 lần nhưng kéo trở kháng vào $Z_i$ giảm mạnh.)*

## 4. Lỗi hay nhầm
- **Dùng $I_C$ tính bằng A trong công thức $r_e = \dfrac{26\,\text{mV}}{I_C}$:** Nhớ đơn vị: $26\,\text{mV}$ chia cho **mA** ra trực tiếp **$\Omega$**.
- **Nhầm $R_C$ song song $R_L$:** Khi có tải ngoài $R_L$ ghép qua tụ $C_2$, phải thay $R_C$ trong công thức $A_v$ bằng $r_c = R_C \parallel R_L$.
- **Quên tính lại $Z_i = R_1 \parallel R_2 \parallel Z_b$:** Chỉ ghi $Z_b$ mà bỏ qua hai điện trở phân cực $R_1, R_2$.

## 5. Tóm tắt công thức

| Nội dung | Công thức | Đơn vị |
| :--- | :--- | :--- |
| Điện trở động emitter | $r_e = \dfrac{26\,\text{mV}}{I_{E(\text{DC})}} \approx \dfrac{26\,\text{mV}}{I_{C(\text{DC})}}$ | $\Omega$ |
| CE (có $C_E$) | $A_v = -\dfrac{R_C}{r_e}$, $Z_i = R_B \parallel \beta r_e$, $Z_o = R_C$ | —, $\Omega$, $\Omega$ |
| CE (không $C_E$) | $A_v = -\dfrac{R_C}{r_e + R_E}$, $Z_i = R_B \parallel \beta(r_e + R_E)$, $Z_o = R_C$ | —, $\Omega$, $\Omega$ |
| CC | $A_v \approx \dfrac{R_E}{r_e + R_E} \approx 1$, $Z_i = R_B \parallel \beta(r_e + R_E)$ | —, $\Omega$ |
| Độ lợi dòng / công suất | $A_i = -A_v \dfrac{Z_i}{R_C}$, $A_p = |A_v \cdot A_i|$ | — |

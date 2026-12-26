# Chương 1: Đại cương và các linh kiện điện tử cơ bản

> **Nguồn slide:** `Buổi 01. Chương 01 - Đại cương và các linh kiện điện tử cơ bản.pdf` (38 trang; tên chương trong slide: *Chương 1 — Các thiết bị và mạch điện tử*).  
> **Giáo trình chính (tr. 2):** Thomas L. Floyd, *Electronic Devices*, 9th ed., Pearson (2007); TS. Lê Mạnh (2014).  
> **Ghi chú đối chiếu:** Đề thi cuối kỳ trong thư mục (`đề thi CK -HKII-2024-2025-hoàn chỉnh.docx`, thực tế là đề **HKI 2024–2025**, 75 phút, không tài liệu) không hỏi lý thuyết hành chính chương 1, nhưng **các định luật Ohm, Kirchhoff, chia áp và Thevenin** là công cụ bắt buộc cho mọi bài tự luận Chương 2–7.

## 1. Mục tiêu chương
- Phân biệt tín hiệu tương tự (analog signal) và vai trò của điện tử tương tự trong hệ thống điện tử.
- Nắm vững các đại lượng điện cơ bản (điện tích, dòng điện, điện thế, công suất) và ký hiệu, đơn vị của ba linh kiện thụ động ($R$, $C$, $L$).
- Vận dụng định luật Ohm, định luật Kirchhoff 1 & 2 (KCL, KVL), quy tắc chia áp/chia dòng và định lý Thevenin để phân tích mạch một chiều (DC) và xoay chiều (AC).

## 2. Kiến thức trọng tâm

### 2.1. Tổng quan hệ thống điện tử tương tự (tr. 5–11)
- **Tín hiệu tương tự (Analog signal):** biến thiên liên tục theo thời gian, có thể lan truyền trong không khí (ví dụ: nhiệt độ, sóng âm thanh) *(tr. 5)*.
- **Cảm biến / Đầu dò (Transducer / Sensor):** chuyển tín hiệu tự nhiên (ánh sáng, âm thanh, nhiệt độ, pH) sang tín hiệu điện tử yếu và dễ nhiễu *(tr. 6–7)*.
- **Sơ đồ khối điển hình của hệ thống điện tử *(tr. 9–10)*:**
  `Thông tin không điện → Cảm biến (Input Transducer) → Giao tiếp / Khuếch đại → Bộ lọc / Xử lý (Filter / Processor) → Giao tiếp (DAC) → Hiển thị / Cơ cấu chấp hành (Display / Actuator)`.
- **Mạch khuếch đại thuật toán (Op-Amp):** khối trung tâm dùng để khuếch đại và lọc tín hiệu (học kỹ ở Chương 6 và Chương 7).

### 2.2. Các đại lượng điện cơ bản (tr. 28–31)

| Đại lượng | Ký hiệu | Công thức | Đơn vị | Ý nghĩa | Slide |
| :--- | :---: | :---: | :---: | :--- | :---: |
| Điện tích (Electric charge) | $Q$ | $Q = I \cdot t$ | Coulomb (C) | Lượng điện tích dịch chuyển trong thời gian $t$ | tr. 28 |
| Dòng điện trung bình (Current) | $I, I_{tb}$ | $I_{tb} = \dfrac{\Delta Q}{\Delta t}$ | Ampère (A) | Chiều quy ước **ngược** chiều dịch chuyển electron | tr. 29 |
| Điện thế / Hiệu điện thế (Voltage) | $V, U_{AB}$ | $U_{AB} = V_A - V_B$ | Volt (V) | Độ chênh lệch điện thế giữa hai điểm $A, B$ | tr. 30 |
| Công suất (Power) | $P, P_{AB}$ | $P_{AB} = U_{AB} \cdot I$ | Watt (W) | Năng lượng tiêu thụ/phát ra trong 1 giây | tr. 31 |

### 2.3. Ba linh kiện thụ động (Passive components) (tr. 32–34)

| Linh kiện | Ký hiệu | Đơn vị | Ứng xử ở DC (xác lập) | Ứng xử ở AC (tần số $f$) |
| :--- | :---: | :---: | :--- | :--- |
| Điện trở (Resistor) | $R$ | Ohm ($\Omega$) | Cản trở dòng: $U = I R$ | Không phụ thuộc tần số, $U$ cùng pha $I$ |
| Tụ điện (Capacitor) | $C$ | Farad (F) | **Hở mạch** ($X_C \to \infty$) | Dung kháng $X_C = \dfrac{1}{2\pi f C}$, $I$ sớm pha $U$ $90^\circ$ |
| Cuộn cảm (Inductor) | $L$ | Henry (H) | **Nối tắt** ($X_L \to 0$) | Cảm kháng $X_L = 2\pi f L$, $U$ sớm pha $I$ $90^\circ$ |

> Lưu ý: Chương 1 slide không viết công thức $X_C, X_L$ trực tiếp nhưng được dùng xuyên suốt ở mạch lọc và ghép tầng AC (Chương 3, 4, 7).

### 2.4. ★ Công cụ phân tích mạch DC/AC (tr. 33–37)
> **★ Dễ thi (công cụ nền):** Dùng trực tiếp trong bài tự luận phân cực BJT bằng cầu phân áp (Buổi 03 tr. 73 và đề CK HKI 2024–2025 Bài 2) và mạch ổn áp Zener (Bài 1).

1. **Định luật Ohm:** $U = I \cdot R$ (với $U$ tính bằng V, $I$ bằng A, $R$ bằng $\Omega$).
2. **Định luật Kirchhoff 1 (KCL — dòng tại nút):** Tổng dòng đi vào nút bằng tổng dòng đi ra nút: $\sum I_{\text{vào}} = \sum I_{\text{ra}}$.
3. **Định luật Kirchhoff 2 (KVL — áp theo vòng kín):** Tổng đại số độ rơi áp quanh một vòng kín bằng 0: $\sum U_{\text{nguồn}} = \sum I R$.
4. **Quy tắc chia áp (Voltage divider):** Với hai điện trở $R_1, R_2$ mắc nối tiếp dưới nguồn $U$:
   $$U_{R2} = \frac{R_2}{R_1 + R_2}\, U$$
5. **Quy tắc chia dòng (Current divider):** Với hai điện trở $R_1, R_2$ mắc song song có dòng tổng $I$:
   $$I_1 = \frac{R_2}{R_1 + R_2}\, I, \qquad I_2 = \frac{R_1}{R_1 + R_2}\, I$$
6. **Định lý Thevenin:** Mọi mạch tuyến tính nhìn từ hai cực $A, B$ có thể thay bằng một nguồn áp $V_{TH}$ mắc nối tiếp với một điện trở $R_{TH}$:
   - $V_{TH} = U_{AB(\text{hở mạch})}$.
   - $R_{TH}$ = điện trở tương đương nhìn từ $A, B$ sau khi **nối tắt nguồn áp độc lập** và **hở mạch nguồn dòng độc lập**.

![Mạch cầu chia áp minh họa định lý Thevenin](../hinh/ch01_thevenin_demo.png)
*Hình 1.1: Mạch cầu chia áp hai điện trở $R_1 = 2\,\Omega$, $R_2 = 4\,\Omega$ cấp bởi nguồn $U = 12\,\text{V}$ để tìm mạch tương đương Thevenin tại hai cực $A, B$.*

## 3. Ví dụ giải từng bước

### Ví dụ 1.1 — Điện tích và công suất *(tr. 28, tr. 31)*
1. Dòng điện $I = 8\,\text{A}$ chạy trong $t = 3\,\text{phút} = 180\,\text{s}$:
   $$Q = I \cdot t = 8 \times 180 = 1440\,\text{C}$$
2. Đoạn mạch $AB$ có $U_{AB} = 5\,\text{V}$, $I_{AB} = 10\,\text{mA} = 0.01\,\text{A}$:
   $$P_{AB} = U_{AB} \cdot I_{AB} = 5 \times 0.01 = 0.05\,\text{W}$$

### Ví dụ 1.2 — Tìm mạch tương đương Thevenin (minh họa Hình 1.1)
Cho $U = 12\,\text{V}$, $R_1 = 2\,\Omega$, $R_2 = 4\,\Omega$.
- **Bước 1 (Tìm $V_{TH}$):** Khi để hở $A, B$, không có dòng ra ngoài nên áp trên $A, B$ bằng áp trên $R_2$:
  $$V_{TH} = \frac{R_2}{R_1 + R_2}\, U = \frac{4}{2 + 4} \times 12 = 8\,\text{V}$$
- **Bước 2 (Tìm $R_{TH}$):** Nối tắt nguồn áp $U = 12\,\text{V}$ xuống mass. Nhìn từ $A, B$, hai điện trở $R_1$ và $R_2$ mắc song song:
  $$R_{TH} = R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2} = \frac{2 \times 4}{2 + 4} = \frac{4}{3} \approx 1.333\,\Omega$$

*(Các bài tập tổng hợp RLC/AC ở slide tr. 35–37 có thể giải bằng cùng quy trình trên.)*

## 4. Lỗi hay nhầm
- **Quên đổi đơn vị:** phút → giây khi tính $Q$; $\text{mA} \to \text{A}$ và $\text{k}\Omega \to \Omega$ khi tính $P, U, I$. (Nhớ nhanh: $\text{V} / \text{k}\Omega = \text{mA}$, $\text{V} \cdot \text{mA} = \text{mW}$.)
- **Nhầm chiều dòng điện và chiều electron:** Chiều dòng quy ước đi từ cực $+$ sang cực $-$ bên ngoài nguồn, **ngược** chiều dịch chuyển electron.
- **Sai khi tìm $R_{TH}$:** Quên nối tắt nguồn áp độc lập (lại để hở nguồn áp).

## 5. Tóm tắt công thức

| Nội dung | Công thức | Đơn vị |
| :--- | :--- | :--- |
| Điện tích | $Q = I \cdot t$ | C |
| Công suất | $P = U \cdot I = I^2 R = U^2 / R$ | W |
| Định luật Ohm | $U = I \cdot R$ | V |
| Chia áp | $U_{R2} = U \cdot \dfrac{R_2}{R_1 + R_2}$ | V |
| Song song 2 điện trở | $R_1 \parallel R_2 = \dfrac{R_1 R_2}{R_1 + R_2}$ | $\Omega$ |

# Chương 3: Transistor lưỡng cực (BJT)

> **Nguồn slide:** `Buồi 03. Chương 03 - Transistor.pdf` (98 trang; tên chương trong slide: *Chương 3 — Transistor*).  
> **Lưu ý:** Slide tr. 80–97 đã giới thiệu mô hình AC ($r_e$, thông số $h$) và mạch khuếch đại CE; Chương 4 (`chuong_04.md`) sẽ đi sâu phân tích mạch khuếch đại CE/CC và không lặp lại định nghĩa nền ở đây.  
> **Đối chiếu đề thi:** Có mặt trực tiếp trong **Đề CK HKI 2024–2025** (trắc nghiệm CE đảo pha, vị trí điểm $Q$ tối ưu, đường tải DC, $I_{C(sat)}$; **Tự luận Bài 2 — tính $V_B$, điểm tĩnh $Q$ và vẽ đường tải DC**) và `Buổi 07 -TestGK.pdf` (câu 11–15).

## 1. Mục tiêu chương
- Hiểu cấu tạo, nguyên lý dẫn điện của BJT (NPN/PNP) và ba cấu hình mắc (CE, CB, CC).
- Xác định chính xác vùng làm việc (Ngưng / Tuyến tính / Bão hòa) theo $V_{BE}$, $V_{CE}$ và phân cực mối nối.
- Phân tích tín hiệu lớn (DC): tính điểm tĩnh $Q(V_{CEQ}, I_{CQ})$ cho 4 kiểu phân cực, viết phương trình và vẽ đường tải DC.

## 2. Kiến thức trọng tâm

### 2.1. Cấu tạo và nguyên lý hoạt động (tr. 8–16)
- **Cấu tạo *(tr. 8)*:** Gồm 3 lớp bán dẫn (NPN hoặc PNP) tạo 2 tiếp giáp P–N là $J_E$ (Base–Emitter) và $J_C$ (Base–Collector), với 3 chân: **Emitter (E)** pha tạp rất đậm ($N^+$), **Base (B)** rất mỏng và pha tạp rất nhẹ ($P^-$), **Collector (C)**. Tên "lưỡng cực" (Bipolar) vì dòng điện gồm cả **electron và lỗ trống**.
- **Nguyên lý hoạt động (NPN trong vùng tuyến tính) *(tr. 11–13)*:**
  1. $J_E$ phân cực thuận ($V_{BE} \approx 0.7\,\text{V}$ với Si) → electron từ E phun sang B.
  2. Vì B rất mỏng và ít lỗ trống, chỉ một phần rất nhỏ tái hợp tạo dòng $I_B$.
  3. Phần lớn electron đi tới $J_C$ (đang phân cực nghịch) và bị cực dương C hút qua tạo dòng $I_C \gg I_B$.
- **Quan hệ dòng và hệ số khuếch đại *(tr. 13, 15, 20)*:**
  $$I_E = I_B + I_C \approx I_C, \qquad \beta_{DC} = \frac{I_C}{I_B} \in [20, 200], \qquad \alpha_{DC} = \frac{I_C}{I_E} \in [0.95, 0.99]$$
  $$\beta = \frac{\alpha}{1 - \alpha}, \qquad \alpha = \frac{\beta}{\beta + 1}$$
  *(Lưu ý ký hiệu slide tr. 20 bị thiếu dấu chia trong câu chữ `β = α(1-α)` — công thức đúng theo chính biến đổi đại số ngay phía trên trên cùng trang là $\beta = \dfrac{\alpha}{1 - \alpha}$.)*

### 2.2. Ba dạng mắc cơ bản (tr. 17–26)

| Dạng mắc | Cực chung | Ngõ vào | Ngõ ra | Đặc điểm chính |
| :--- | :---: | :---: | :---: | :--- |
| **CE (EC)** — Cực phát chung | E | B–E | C–E | Khuếch đại áp & dòng cao; ngõ ra **ngược pha ($180^\circ$)** ngõ vào |
| **CB (BC)** — Cực nền chung | B | E–B | C–B | Trở kháng vào nhỏ, độ lợi dòng $\approx 1$ |
| **CC** — Cực thu chung (Emitter follower) | C | B–C | E–C | Độ lợi áp $\approx 1$, trở kháng vào lớn, độ lợi dòng cao |

### 2.3. ★ Ba vùng hoạt động của BJT NPN (tr. 36–39, 57)

| Vùng làm việc | Mối nối B–E | Mối nối B–C | Điều kiện áp (Si) | Dòng điện | Ứng dụng |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Ngưng (Cut-off)** | Nghịch | Nghịch | $V_{BE} < 0.7\,\text{V}$ | $I_B = I_C = I_E \approx 0$ | Công tắc MỞ |
| **Tuyến tính / Tác động (Active / Linear)** | Thuận | Nghịch | $V_{BE} \approx 0.7\,\text{V}$, $V_{CE} > V_{CE(sat)}$ | $I_C = \beta_{DC} I_B$ | Khuếch đại |
| **Bão hòa (Saturation)** | Thuận | Thuận | $V_{BE} \approx 0.7\,\text{V}$, $V_{CE} \le V_{CE(sat)} \approx 0.2\,\text{V}$ | $I_C$ đạt $I_{C(sat)}$, **không** còn phụ thuộc $I_B$ | Công tắc ĐÓNG |

*(Chú ý câu hỏi `TestGK` câu 13: Khi BJT chỉ làm việc ở 2 chế độ Cut-off và Saturation, nó hoạt động như **công tắc (switch)** — xem thêm tr. 76–79.)*

### 2.4. ★ Đường tải DC (DC Load Line) và điểm tĩnh Q (tr. 27–30, 41–53)
> **★ Cực kỳ dễ thi:** Xuất hiện trong cả phần Trắc nghiệm lẫn **Bài 2 Tự luận** Đề CK HKI 2024–2025.

Với mạch EC (không có $R_E$):
$$V_{CC} = I_C R_C + V_{CE} \implies I_C = -\frac{1}{R_C}\, V_{CE} + \frac{V_{CC}}{R_C}$$
Hai điểm đầu mút để vẽ đường tải DC trên đặc tuyến ra $I_C$–$V_{CE}$:
- **Điểm ngưng $M$:** $I_C = 0 \implies V_{CE} = V_{CC}$.
- **Điểm bão hòa $N$:** $V_{CE} = 0 \implies I_{C(sat)} = \dfrac{V_{CC}}{R_C}$ (nếu có $R_E$ thì $I_{C(sat)} = \dfrac{V_{CC}}{R_C + R_E}$).
- **Điểm tĩnh $Q(V_{CEQ}, I_{CQ})$ tối ưu cho khuếch đại tuyến tính:** đặt gần **giữa đường tải DC** ($V_{CEQ} \approx \dfrac{V_{CC}}{2}$) để tín hiệu AC dao động đối xứng, không bị méo xén (clipping) ở vùng bão hòa hay ngưng *(tr. 49–53)*.

![Đặc tuyến ra BJT mắc CE, đường tải DC và điểm tĩnh Q](../hinh/ch03_bjt_loadline.png)
*Hình 3.1: Họ đặc tuyến ra $I_C$–$V_{CE}$ theo $I_B$, đường tải DC nối điểm bão hòa $N$ và điểm ngưng $M$, và điểm tĩnh $Q$ tối ưu ở giữa đường tải.*

### 2.5. ★ Các kiểu phân cực BJT (DC Biasing) (tr. 58–74)
Phương pháp chung 3 bước *(tr. 58)*: **(1)** Dùng vòng ngõ vào (B–E) tìm $I_B$ hoặc $I_E$ → **(2)** Suy ra $I_C = \beta I_B$ → **(3)** Dùng vòng ngõ ra (C–E) tìm $V_{CE}, V_B, V_C, V_E$.

| Kiểu phân cực | Công thức dòng ngõ vào | Phương trình vòng C–E | $I_{C(sat)}$ | Slide |
| :--- | :--- | :--- | :---: | :---: |
| **Cố định (Fixed-bias)** | $I_B = \dfrac{V_{CC} - V_{BE}}{R_B}$ | $V_{CE} = V_{CC} - I_C R_C$ | $\dfrac{V_{CC}}{R_C}$ | tr. 59–62 |
| **Ổn định cực phát (Emitter-bias)** | $I_B = \dfrac{V_{CC} - V_{BE}}{R_B + (\beta + 1)R_E}$ | $V_{CE} = V_{CC} - I_C(R_C + R_E)$ | $\dfrac{V_{CC}}{R_C + R_E}$ | tr. 63–65 |
| **★ Cầu chia áp (Voltage-divider)** — lý tưởng | $V_B = V_{CC}\dfrac{R_2}{R_1+R_2}$, $I_E = \dfrac{V_B - V_{BE}}{R_E}$ | $V_{CE} = V_{CC} - I_E(R_C + R_E)$ | $\dfrac{V_{CC}}{R_C + R_E}$ | tr. 66–68, 71–74 |
| **★ Cầu chia áp** — chính xác (Thevenin) | $V_{TH} = V_{CC}\dfrac{R_2}{R_1+R_2}$, $R_{TH} = R_1 \parallel R_2$, $I_B = \dfrac{V_{TH} - V_{BE}}{R_{TH} + (\beta + 1)R_E}$ | $V_{CE} = V_{CC} - I_C R_C - I_E R_E$ | $\dfrac{V_{CC}}{R_C + R_E}$ | tr. 67, 73 |
| **Hồi tiếp áp Collector (Collector-feedback)** | $I_B = \dfrac{V_{CC} - V_{BE}}{R_B + \beta(R_C + R_E)}$ | $V_{CE} = V_{CC} - I_C(R_C + R_E)$ | $\dfrac{V_{CC}}{R_C + R_E}$ | tr. 69–70 |

*(Kiểu cầu chia áp là mạch ổn định nhiệt tốt nhất và được dùng phổ biến nhất trong thực tế — tr. 71.)*

![Mạch phân cực BJT bằng cầu chia áp](../hinh/ch03_bjt_voltage_divider.png)
*Hình 3.2: Mạch phân cực cầu chia áp dùng trong ví dụ slide tr. 72–73 ($V_{CC} = 10\,\text{V}$, $R_1 = 10\,\text{k}\Omega$, $R_2 = 5.6\,\text{k}\Omega$, $R_C = 1.0\,\text{k}\Omega$, $R_E = 560\,\Omega$, $\beta_{DC} = 100$).*

## 3. Ví dụ giải từng bước

### Ví dụ 3.1 — Mạch phân cực cố định hai nguồn *(tr. 32)*
Cho $V_{BB} = 6\,\text{V}$, $V_{CC} = 9\,\text{V}$, $R_B = 22\,\text{k}\Omega$, $R_C = 220\,\Omega$, $V_{BE} = 0.7\,\text{V}$, $\beta_{DC} = 90$.
- $I_B = \dfrac{6 - 0.7}{22\,\text{k}\Omega} = 0.241\,\text{mA}$ *(slide làm tròn $0.24\,\text{mA}$)*
- $I_C = \beta_{DC} I_B = 90 \times 0.2409 = 21.68\,\text{mA}$ *(slide ghi $21.6\,\text{mA}$ do dùng $0.24$)*
- $I_E = I_B + I_C = 21.92\,\text{mA}$ *(slide ghi $21.84\,\text{mA}$)*
- $V_{CE} = 9 - 21.68\,\text{mA} \times 220\,\Omega = 4.23\,\text{V}$ *(slide ghi $4.25\,\text{V}$)*
- $V_{CB} = V_{CE} - V_{BE} = 4.23 - 0.7 = 3.53\,\text{V}$ *(slide ghi $3.55\,\text{V}$)*

### Ví dụ 3.2 — Phân cực cầu chia áp: Lý tưởng vs Thevenin *(tr. 72–73, Hình 3.2)*
1. **Cách gần đúng (cầu phân áp cứng, bỏ qua $I_B$, tr. 72):**
   - $V_B = 10 \times \dfrac{5.6}{10 + 5.6} = 3.59\,\text{V}$
   - $V_E = V_B - 0.7 = 2.89\,\text{V} \implies I_C \approx I_E = \dfrac{2.89}{560} = 5.16\,\text{mA}$
   - $V_{CE} = 10 - 5.16\,\text{mA} \times (1000 + 560)\,\Omega = 1.95\,\text{V}$
2. **Cách chính xác (Thevenin, tr. 73):**
   - $V_{TH} = 3.59\,\text{V}$; $R_{TH} = 10\,\text{k}\Omega \parallel 5.6\,\text{k}\Omega = 3.59\,\text{k}\Omega$
   > **Ghi chú lỗi đơn vị trên slide tr. 73:** Slide ghi `ĐS: 3.59 V, 3.59 Ohm, 4.85 mA, 2.43 V`. Giá trị đúng phải là **`3.59 kΩ`** (lỗi đánh máy thiếu tiền tố `k`), vì $10\,\text{k}\Omega \parallel 5.6\,\text{k}\Omega = 3.5897\,\text{k}\Omega$. Tính lại chính xác không làm tròn trung gian:
   - $I_B = \dfrac{3.5897 - 0.7}{3589.7 + 101 \times 560} = 48.04\,\mu\text{A}$
   - $I_C = 100 I_B = 4.80\,\text{mA}$; $I_E = 101 I_B = 4.85\,\text{mA}$
   - $V_{CE} = 10 - I_C R_C - I_E R_E = 2.48\,\text{V}$ *(slide xấp xỉ $I_C \approx I_E \approx 4.85\,\text{mA}$ nên ra $2.43\,\text{V}$)*.

## 4. Lỗi hay nhầm
- **Chưa kiểm tra bão hòa:** Khi tính $I_C = \beta I_B$ ra lớn hơn $I_{C(sat)}$, thực tế BJT đã bão hòa → $I_C = I_{C(sat)}$ và $V_{CE} \approx 0.2\,\text{V}$ (không được để $V_{CE} < 0$).
- **Nhầm $\beta I_B$ với $I_E$:** Luôn nhớ $I_E = (\beta + 1) I_B$ trong phương trình vòng B–E khi có $R_E$.
- **Quên $R_E$ trong phương trình đường tải DC** khi mạch có điện trở cực phát.

## 5. Tóm tắt công thức

| Nội dung | Công thức |
| :--- | :--- |
| Quan hệ dòng | $I_E = I_B + I_C$, $I_C = \beta I_B$, $I_C = \alpha I_E$, $\beta = \dfrac{\alpha}{1 - \alpha}$ |
| Đường tải DC | $I_C = -\dfrac{V_{CE}}{R_C + R_E} + \dfrac{V_{CC}}{R_C + R_E}$ (bỏ $R_E$ nếu không có) |
| Thevenin cầu chia áp | $V_{TH} = V_{CC}\dfrac{R_2}{R_1+R_2}$, $R_{TH} = R_1 \parallel R_2$ |
| Dòng nền chính xác | $I_B = \dfrac{V_{TH} - V_{BE}}{R_{TH} + (\beta + 1)R_E}$ |

# Chương 6 (Phần 2): Ứng dụng Op-Amp, mạch đa hài và dao động

> **Nguồn slide:**  
> - `Buổi 10. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` (17 trang; số chương **trong slide**: **Chương 8** ⚠).  
> - `Buổi 11. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` (21 trang; số chương **trong slide**: **Chương 9** ⚠).  
> - `Buổi 12 - Ôn tập chương 6.pdf` (14 trang; ôn tập so sánh, cộng/trừ, tích/vi phân).  
> **Đối chiếu đề thi:** Đề CK HKI 2024–2025 hỏi trực tiếp **nguyên lý mạch đa hài 2 transistor $Q_1, Q_2$** (Câu 1 & Câu 9: $Q_1$ off thì $Q_2$ dẫn bão hòa và ngược lại). Phần Op-Amp cơ bản xem [chuong_06_opamp_cb.md](chuong_06_opamp_cb.md).

## 1. Mục tiêu chương
- Phân tích mạch so sánh (Zero/Non-zero detector), mạch **Schmitt Trigger** tạo trễ (UTP, LTP) và mạch chặn áp ngõ ra dùng Zener.
- Thiết kế và tính ngõ ra mạch cộng đảo, mạch cộng có trọng số (ứng dụng DAC), mạch tích phân và mạch vi phân.
- Hiểu nguyên lý mạch đa hài (lưỡng ổn, phi ổn, đơn ổn), điều kiện dao động Barkhausen, mạch dao động **cầu Wien** (sóng sin) và **tích thoát** (sóng vuông – tam giác).

## 2. Kiến thức trọng tâm

### 2.1. ★ Mạch so sánh và Schmitt Trigger (`Buổi 10` tr. 4–11; `Buổi 12` tr. 3–7)
- **Mạch so sánh vòng hở (Comparator) *(tr. 4–5)*:** Không có hồi tiếp nên ngõ ra chỉ có 2 mức bão hòa $\pm V_{MAX}$:
  - $V^+ > V^- \implies V_{out} = +V_{MAX}$; $\quad V^+ < V^- \implies V_{out} = -V_{MAX}$.
  - *Zero-level detector:* $V_{ref} = 0$. *Non-zero detector:* so sánh với một ngưỡng $V_{ref} \ne 0$.
- **Mạch tạo trễ (Schmitt Trigger — hồi tiếp dương) *(tr. 6–8)*:** Để chống nhiễu làm ngõ ra đảo trạng thái liên tục quanh ngưỡng, dùng cầu chia áp $R_1, R_2$ hồi tiếp từ $V_{out}$ về chân `+` tạo **2 ngưỡng kích**:
  $$B = \frac{R_1}{R_1 + R_2}, \qquad \text{UTP} = +B\, V_{MAX}, \qquad \text{LTP} = -B\, V_{MAX}$$
  - (Với Schmitt Trigger **đảo**, tín hiệu vào chân `-`, hồi tiếp vào chân `+`.)
  - Độ rộng trễ (hysteresis): $V_H = \text{UTP} - \text{LTP}$.
- **Mạch chặn ngõ ra bằng Diode Zener *(tr. 9–10)*:** Đặt 1 hoặc 2 diode Zener mắc ngược chiều nhau trong nhánh hồi tiếp để kẹp ngõ ra ở mức mong muốn (ví dụ $+V_Z$ và $-0.7\,\text{V}$ nếu dùng 1 Zener; $\pm(V_Z + 0.7\,\text{V})$ nếu dùng 2 Zener ngược chiều).

![Đặc tuyến trễ Schmitt Trigger và dạng sóng mạch dao động tích thoát](../hinh/ch06_schmitt_wien.png)
*Hình 6.2: (Trái) Đặc tuyến trễ của mạch Schmitt Trigger đảo với UTP = +3 V, LTP = −3 V, ngõ ra bão hòa $\pm 12\,\text{V}$. (Phải) Dạng sóng xung vuông ($V_{out1}$) và tam giác ($V_{out2}$) của mạch dao động tích thoát.*

### 2.2. Mạch cộng (Summing Amplifier) & ứng dụng DAC (`Buổi 10` tr. 12–14; `Buổi 12` tr. 8–12)
- Với mạch cộng đảo $n$ ngõ vào qua $R_1, R_2, \dots, R_n$, điện trở hồi tiếp $R_f$:
  $$V_{out} = -\left(\frac{R_f}{R_1} V_1 + \frac{R_f}{R_2} V_2 + \dots + \frac{R_f}{R_n} V_n\right)$$
- Khi $R_1 = R_2 = \dots = R_n = R_f$: $V_{out} = -(V_1 + V_2 + \dots + V_n)$.
- **DAC nhị phân có trọng số (4-bit) *(tr. 13–14)*:** Các điện trở ngõ vào tỉ lệ $R, 2R, 4R, 8R$ để tạo trọng số $1, \frac{1}{2}, \frac{1}{4}, \frac{1}{8}$.

### 2.3. Mạch tích phân và vi phân (`Buổi 10` tr. 15–16; `Buổi 12` tr. 13)

| Mạch | Vị trí $R$ và $C$ | Phương trình ngõ ra | Tỉ số thay đổi / Ghi chú |
| :--- | :--- | :--- | :--- |
| **Tích phân (Integrator)** | $R$ ở ngõ vào `-`, $C$ ở nhánh hồi tiếp | $V_{out}(t) = -\dfrac{1}{RC}\displaystyle\int V_{in}(t)\,dt$ | Khi $V_{in}$ hằng (xung vuông): độ dốc $\dfrac{\Delta V_{out}}{\Delta t} = -\dfrac{V_{in}}{RC}$ (tạo sóng tam giác) |
| **Vi phân (Differentiator)** | $C$ ở ngõ vào `-`, $R$ ở nhánh hồi tiếp | $V_{out}(t) = -RC\,\dfrac{dV_{in}(t)}{dt}$ | Sóng tam giác vào → sóng vuông ra |

### 2.4. ★ Mạch đa hài dùng hai Transistor BJT (`Buổi 11` tr. 3–7)
> **★ Dễ thi:** Có mặt 2 lần trong Đề CK HKI 2024–2025 (Câu 1 & Câu 9).

- **Nguyên tắc chung *(tr. 3)*:** Ngõ ra là xung vuông chỉ có 2 trạng thái: **$Q_1$ ngưng (off) thì $Q_2$ dẫn bão hòa (saturation) và ngược lại**.
- **Ba loại mạch đa hài:**
  1. **Lưỡng ổn / ổn định (Bistable):** có 2 trạng thái bền ($Q_1$ off / $Q_2$ sat và ngược lại); chỉ đổi trạng thái khi có xung kích ngoài *(tr. 4)*.
  2. **Phi ổn / không ổn định (Astable):** **không** có trạng thái bền; hai transistor tự động luân phiên đóng/cắt nhờ quá trình nạp/xả tụ $C_1, C_2$ → tự phát xung vuông liên tục *(tr. 5–7)*.
  3. **Đơn ổn (Monostable):** có 1 trạng thái bền và 1 trạng thái tạm bền.

### 2.5. Mạch dao động (Oscillator) (`Buổi 11` tr. 8–19)
- Không cần tín hiệu vào, tự tạo dao động tuần hoàn từ nguồn cấp DC và nhiễu khởi động.
- **Điều kiện dao động hồi tiếp (Barkhausen) *(tr. 10, 12)*:**
  1. Độ lệch pha vòng kín bằng **$0^\circ$** (hay bội của $360^\circ$).
  2. Độ lợi vòng kín $|A_v B| = 1$ để duy trì ổn định (khi mới khởi động cần $|A_v B| > 1$).
- **Mạch dao động cầu Wien (Wien-Bridge) *(tr. 13–17)*:** phát sóng **sin** tần số thấp (< 1 MHz).
  - Mạch hồi tiếp Lead–Lag RC có độ suy hao $B = \dfrac{1}{3}$ và lệch pha $0^\circ$ tại tần số cộng hưởng:
    $$f_r = \frac{1}{2\pi R C}$$
  - Op-Amp không đảo cần độ lợi **$A_v = 1 + \dfrac{R_3}{R_4} = 3 \implies R_3 = 2 R_4$** để $A_v B = 1$. Dùng diode Zener ở mạch hồi tiếp để tự khởi động ($A_v > 3$ khi nhỏ) và ổn định biên độ *(tr. 17)*.
- **Mạch dao động tích thoát (Relaxation Oscillator) *(tr. 18–19, 21)*:** ghép nối tiếp **Schmitt Trigger** và **mạch tích phân** để tạo đồng thời **xung vuông** và **xung tam giác** (Hình 6.2 phải).

## 3. Ví dụ giải từng bước

### Ví dụ 6.4 — Schmitt Trigger (Hình 6.2 trái)
Cho mạch Schmitt Trigger đảo có $R_1 = 10\,\text{k}\Omega$, $R_2 = 30\,\text{k}\Omega$, ngõ ra bão hòa $\pm V_{MAX} = \pm 12\,\text{V}$:
$$B = \frac{10}{10 + 30} = 0.25 \implies \text{UTP} = +0.25 \times 12 = +3\,\text{V}, \quad \text{LTP} = -3\,\text{V}$$

### Ví dụ 6.5 — Thiết kế mạch cộng có trọng số (`Buổi 12` tr. 12)
Thiết kế mạch cộng đảo đạt $|V_{out}| = 0.1 V_1 + 0.2 V_2 + 0.3 V_3 + 0.4 V_4$ với $R_f = 10\,\text{k}\Omega$:
$$R_k = \frac{R_f}{w_k} \implies R_1 = \frac{10}{0.1} = 100\,\text{k}\Omega, \quad R_2 = 50\,\text{k}\Omega, \quad R_3 \approx 33.33\,\text{k}\Omega, \quad R_4 = 25\,\text{k}\Omega$$

### Ví dụ 6.6 — Tần số dao động cầu Wien & độ dốc tích phân
1. **Cầu Wien** với $R = 10\,\text{k}\Omega$, $C = 10\,\text{nF}$:
   $$f_r = \frac{1}{2\pi (10^4)(10^{-8})} \approx 1591.55\,\text{Hz}$$
2. **Tích phân** (`Buổi 12` tr. 13) với $V_{in} = 2\,\text{V}$, $R = 10\,\text{k}\Omega$, $C = 10\,\text{nF}$:
   $$\frac{\Delta V_{out}}{\Delta t} = -\frac{V_{in}}{RC} = -\frac{2}{10^4 \times 10^{-8}} = -20{,}000\,\text{V/s} = -20\,\text{V/ms}$$

## 4. Lỗi hay nhầm
- **Nhầm hồi tiếp âm và dương:** Op-Amp khuếch đại tuyến tính dùng **hồi tiếp âm**; Schmitt Trigger và mạch dao động cầu Wien cần **hồi tiếp dương** để chuyển trạng thái hoặc duy trì dao động.
- **Nhầm vai trò $Q_1, Q_2$ trong mạch đa hài:** Không bao giờ cả hai cùng dẫn tuyến tính; luôn **một con tắt (off), một con bão hòa (sat)**.
- **Quên dấu trừ** trong mạch cộng đảo, tích phân và vi phân.

## 5. Tóm tắt công thức

| Nội dung | Công thức |
| :--- | :--- |
| Schmitt Trigger đảo | $B = \dfrac{R_1}{R_1 + R_2}$, $\text{UTP} = +B V_{MAX}$, $\text{LTP} = -B V_{MAX}$ |
| Mạch cộng đảo | $V_{out} = -\sum \dfrac{R_f}{R_k} V_k$ |
| Tích phân / Vi phân | $V_{out} = -\dfrac{1}{RC}\int V_{in}\,dt$ / $V_{out} = -RC\dfrac{dV_{in}}{dt}$ |
| Cầu Wien | $f_r = \dfrac{1}{2\pi RC}$, điều kiện duy trì $A_v = 3$ |

**Giải thích ký hiệu:**
- $B = R_1 / (R_1 + R_2)$: hệ số hồi tiếp dương · $\pm V_{MAX}$ *(V)*: điện áp bão hòa ngõ ra Op-Amp.
- $\text{UTP}, \text{LTP}$ *(V)*: ngưỡng chuyển mạch trên (*Upper Trigger Point*) và dưới (*Lower Trigger Point*).
- $R_f$ *(Ω)*: điện trở hồi tiếp · $R_k, V_k$: điện trở *(Ω)* và điện áp *(V)* của nhánh vào thứ $k$.
- $R$ *(Ω)*, $C$ *(F)*: điện trở và tụ điện quyết định hằng số thời gian $\tau = RC$ *(s)*.
- $f_r$ *(Hz)*: tần số cộng hưởng / dao động của cầu Wien · $A_v$: độ lợi áp tối thiểu của tầng khuếch đại để duy trì dao động.

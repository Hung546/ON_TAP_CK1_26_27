# Chương 6 (Phần 1): Op-Amp cơ bản và hồi tiếp âm

> **Nguồn slide:**  
> - `Buổi 08. Chương 6 - Mạch khuếch đại thuật toán Opamp.pdf` (33 trang; số chương **trong slide**: **Chương 6**).  
> - `Buổi 09. Chương 6 - Mạch khuếch đại thuật toán Opamp (tt).pdf` (23 trang; số chương **trong slide**: **Chương 7** ⚠ — khác số chương trên tên file buổi học!).  
> **Đối chiếu đề thi:** Các khái niệm $A_{ol}$, bão hòa $\pm V_{MAX}$, công thức $A_{cl}$ của mạch đảo / không đảo / theo áp là nền tảng trực tiếp cho Chương 6 phần 2 (ứng dụng) và Chương 7 (mạch lọc tích cực).

## 1. Mục tiêu chương
- Nắm cấu tạo 5 chân, đặc tính Op-Amp lý tưởng so với thực tế và 2 chế độ hoạt động (vi sai / đồng pha).
- Hiểu ý nghĩa các thông số cơ bản: $A_{ol}$, CMRR, $V_{O(p-p)}$, $V_{OS}$, $I_{BIAS}$, $I_{OS}$, $Z_{in}$, $Z_{out}$, slew-rate.
- Phân tích và chứng minh công thức độ lợi vòng kín $A_{cl}$, trở kháng vào/ra của 3 mạch hồi tiếp âm cơ bản (Không đảo, Đảo, Theo điện áp).

## 2. Kiến thức trọng tâm

### 2.1. Cấu tạo, lý tưởng vs thực tế (`Buổi 08` tr. 3–7)
- **Op-Amp (Operational Amplifier):** mạch tích hợp khuếch đại độ chênh lệch điện áp giữa hai ngõ vào: $V_{out} = A_{ol}(V^+ - V^-)$.
- **5 chân cơ bản *(tr. 3)*:** ngõ vào đảo (`-`, Inverting), ngõ vào không đảo (`+`, Non-inverting), ngõ ra (`Output`), hai chân nguồn cấp ($+V_{CC}$ và $-V_{CC}$).

| Đặc tính *(tr. 4–5)* | Op-Amp **lý tưởng** | Op-Amp **thực tế** |
| :--- | :---: | :---: |
| Độ lợi áp vòng hở ($A_{ol}$) | $\infty$ | Rất lớn ($10^5$–$2\times 10^5$) |
| Trở kháng vào ($Z_{in}$) | $\infty$ ($I^+ = I^- = 0$) | Rất lớn |
| Trở kháng ra ($Z_{out}$) | $0$ | Rất nhỏ |
| Băng thông (Bandwidth) | $\infty$ | Hữu hạn |
| Điện áp bù ($V_{OS}$), dòng phân cực ($I_{BIAS}$) | $0$ | Khác $0$, có nhiễu |

### 2.2. Hai chế độ hoạt động (`Buổi 08` tr. 21–24)
- **Chế độ vi sai (Differential mode):**
  - *Single-ended:* tín hiệu đưa vào 1 ngõ, ngõ kia nối mass (vào `-` thì đảo pha, vào `+` thì cùng pha).
  - *Double-ended:* hai tín hiệu ngược pha đưa vào hai ngõ vào.
- **Chế độ đồng pha (Common mode):** hai tín hiệu cùng pha, cùng tần số, cùng biên độ đưa vào cả hai ngõ → **bị triệt tiêu** ở ngõ ra (nhờ vậy khử tốt nhiễu đồng pha).

### 2.3. Các thông số cơ bản của Op-Amp (`Buổi 08` tr. 25–32)
- **Hệ số triệt tín hiệu đồng pha (CMRR) *(tr. 26)*:**
  $$\text{CMRR} = \frac{A_{ol}}{A_{cm}}, \qquad \text{CMRR(dB)} = 20 \log_{10}\left(\frac{A_{ol}}{A_{cm}}\right)$$
  Với $A_{ol}$ là độ lợi vòng hở (~200,000), $A_{cm}$ là độ lợi đồng pha (< 1).
- **Độ lợi vòng hở ($A_{ol}$) *(tr. 27)*:** hệ số khuếch đại khi không có hồi tiếp ngoài; quá lớn nên chỉ cần $V_d$ cỡ mV là ngõ ra đã **bão hòa** ở $\pm V_{MAX}$.
- **Ngưỡng áp ra tối đa ($V_{O(p-p)}$) *(tr. 28)*:** thực tế luôn **nhỏ hơn** $\pm V_{CC}$ và phụ thuộc điện trở tải (ví dụ KA741 cấp $\pm 15\,\text{V}$ nhưng ngõ ra tối đa $\pm 13\,\text{V}$ với tải $2\,\text{k}\Omega$, $\pm 14\,\text{V}$ với tải $10\,\text{k}\Omega$).
- **Điện áp bù ($V_{OS}$), dòng phân cực ($I_{BIAS}$), dòng bù ($I_{OS}$) *(tr. 29–30)*:** gây sai lệch DC ở ngõ ra trong Op-Amp thực tế (có thể giảm bằng điện trở bù $R_C = R_i \parallel R_f$ ở ngõ còn lại — `Buổi 09` tr. 13–15).
- **Độ dốc điện áp (Slew-rate, SR) *(tr. 32)*:** tốc độ biến thiên tối đa của ngõ ra, giới hạn khả năng hoạt động ở tần số cao.

### 2.4. ★ Hồi tiếp âm và 3 mạch khuếch đại cơ bản (`Buổi 09` tr. 3–12)
> **Vì sao cần hồi tiếp âm? *(tr. 3–4)*:** Vì $A_{ol} \approx 10^5$ quá lớn làm Op-Amp dễ bão hòa. Đưa một phần tín hiệu ngõ ra quay về ngõ vào đảo (`-`, lệch pha $180^\circ$) giúp Op-Amp làm việc **tuyến tính**, đặt được độ lợi vòng kín $A_{cl}$ theo ý muốn và mở rộng băng thông.

Hai quy tắc vàng khi phân tích Op-Amp lý tưởng có hồi tiếp âm (**ngắn mạch ảo**):
$$V^+ \approx V^- \qquad \text{và} \qquad I^+ = I^- = 0$$

![Ba mạch khuếch đại Op-Amp hồi tiếp âm cơ bản](../hinh/ch06_opamp_basic.png)
*Hình 6.1: Ba cấu hình hồi tiếp âm chuẩn: (Trái) Khuếch đại không đảo. (Giữa) Khuếch đại đảo. (Phải) Mạch theo điện áp (bộ đệm).*

| Cấu hình | Độ lợi vòng kín $A_{cl}$ | Hệ số hồi tiếp $B$ | Trở kháng vào $Z_{in}$ | Trở kháng ra $Z_{out}$ | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Không đảo (Non-inverting)** | $1 + \dfrac{R_f}{R_i}$ | $\dfrac{R_i}{R_i + R_f}$ | $(1 + A_{ol} B) Z_{in(\text{op})} \to \infty$ | $\dfrac{Z_{out(\text{op})}}{1 + A_{ol} B} \to 0$ | Cùng pha |
| **Đảo (Inverting)** | $-\dfrac{R_f}{R_i}$ | $\dfrac{R_i}{R_i + R_f}$ | $\approx R_i$ | $\dfrac{Z_{out(\text{op})}}{1 + A_{ol} B} \to 0$ | Ngược pha $180^\circ$ |
| **Theo điện áp (Voltage follower)** | $1$ | $1$ | $\to \infty$ | $\to 0$ | Phối hợp trở kháng ($R_f=0, R_i=\infty$) |

*(Lưu ý trên slide `Buổi 09` tr. 8 viết nhầm chữ "đặc biệt của mạch khuếch đại đảo" — thực tế Voltage Follower là trường hợp đặc biệt của mạch **không đảo** với $R_f = 0, R_i = \infty$.)*

### 2.5. Tích độ lợi – băng thông (Gain-Bandwidth Product) (`Buổi 09` tr. 16–19)
- Khi tăng độ lợi vòng kín $A_{cl}$, băng thông hoạt động giảm sao cho tích $A_{cl} \cdot BW = \text{hằng số}$ (GBW).

## 3. Ví dụ giải từng bước

### Ví dụ 6.1 — Tính CMRR theo dB (`Buổi 08` tr. 26)
Cho $A_{ol} = 200{,}000$ và $A_{cm} = 0.5$:
$$\text{CMRR(dB)} = 20 \log_{10}\left(\frac{200{,}000}{0.5}\right) = 20 \log_{10}(400{,}000) \approx 112.04\,\text{dB}$$

### Ví dụ 6.2 — Tính độ lợi vòng kín của mạch không đảo và đảo (`Buổi 09` tr. 6–10)
1. **Không đảo** với $R_i = 10\,\text{k}\Omega$, $R_f = 90\,\text{k}\Omega$:
   $$A_{cl} = 1 + \frac{R_f}{R_i} = 1 + \frac{90}{10} = 10$$
2. **Đảo** với $R_i = 10\,\text{k}\Omega$, $R_f = 47\,\text{k}\Omega$:
   $$A_{cl} = -\frac{R_f}{R_i} = -\frac{47}{10} = -4.7$$

### Ví dụ 6.3 — Chứng minh $A_{cl(I)} = -\dfrac{R_f}{R_i}$ (`Buổi 09` tr. 10, 22)
Vì $V^+ = 0$ nên theo ngắn mạch ảo $V^- \approx 0$ (đất ảo). Dòng vào Op-Amp bằng 0 nên KCL tại nút `-`:
$$\frac{V_{in} - 0}{R_i} + \frac{V_{out} - 0}{R_f} = 0 \implies \frac{V_{out}}{V_{in}} = -\frac{R_f}{R_i}$$

## 4. Lỗi hay nhầm
- **Áp dụng ngắn mạch ảo ($V^+ = V^-$) khi Op-Amp hở mạch hoặc hồi tiếp dương:** Quy tắc $V^+ \approx V^-$ **chỉ đúng** khi Op-Amp có **hồi tiếp âm** và chưa bị bão hòa.
- **Nhầm trở kháng vào mạch đảo là $\infty$:** Vì cực `-` là đất ảo nên $Z_{in(\text{I})} \approx R_i$ (chỉ có mạch không đảo mới có $Z_{in} \to \infty$).
- **Quên kiểm tra bão hòa ngõ ra:** Nếu $A_{cl} \cdot V_{in}$ vượt $\pm V_{MAX}$ thì ngõ ra bị xén ở $\pm V_{MAX}$.

## 5. Tóm tắt công thức

| Nội dung | Công thức |
| :--- | :--- |
| CMRR (dB) | $20 \log_{10}(A_{ol}/A_{cm})$ |
| Độ lợi không đảo | $A_{cl(NI)} = 1 + \dfrac{R_f}{R_i}$ |
| Độ lợi đảo | $A_{cl(I)} = -\dfrac{R_f}{R_i}$, $Z_{in(I)} \approx R_i$ |
| Mạch theo áp | $A_{cl} = 1$, $V_{out} = V_{in}$ |
| Trở kháng hồi tiếp âm | $Z_{in(NI)} = (1+A_{ol}B)Z_{in}$, $Z_{out} = \dfrac{Z_{out(\text{op})}}{1+A_{ol}B}$ |

**Giải thích ký hiệu:**
- $A_{ol}$: độ lợi vòng hở (chưa hồi tiếp) · $A_{cm}$: độ lợi đồng pha · `CMRR`: hệ số nén tín hiệu đồng pha (`dB`).
- $A_{cl(NI)}, A_{cl(I)}$: độ lợi vòng kín mạch không đảo / đảo.
- $R_f$ *(Ω)*: điện trở hồi tiếp từ ngõ ra về cực `-` · $R_i$ *(Ω)*: điện trở ngõ vào.
- $B = R_i / (R_i + R_f)$: hệ số hồi tiếp âm · $Z_{in}, Z_{out(\text{op})}$ *(Ω)*: trở kháng vào/ra hở mạch của Op-Amp.
- $V_{in}, V_{out}$ *(V)*: điện áp vào/ra · $\pm V_{MAX}$ *(V)*: mức điện áp bão hòa ngõ ra.

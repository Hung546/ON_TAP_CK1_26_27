# Chương 7: Mạch lọc thụ động và mạch lọc tích cực

> **Nguồn slide:**  
> - `Buổi 13. Chương 7 - Mạch lọc.pdf` (13 trang; số chương **trong slide**: **Chương 9** ⚠ — trùng số chương với `Buổi 11`).  
> - `Buổi 14. Chương 7 - Mạch lọc tt (lọc tích cực).pdf` (23 trang; số chương **trong slide**: **Chương 11** ⚠).  
> **Đối chiếu đề thi:** Có mặt dày đặc trong **Đề CK HKI 2024–2025**: tăng độ dốc roll-off (Câu 2 & 10), quan hệ $f_c$ và $BW$ của mạch lọc thông thấp (Câu 6), nhận diện mạch lọc tích cực thông cao/thông thấp bậc 1 & bậc 2 cùng độ dốc $-20 / -40\,\text{dB/dec}$ (Câu 7 & 8).

## 1. Mục tiêu chương
- Phân loại 4 kiểu mạch lọc cơ bản (hạ thông, thượng thông, thông dải, triệt thông) và đọc đáp ứng tần số Bode.
- Tính tần số cắt $f_c$, băng thông $BW$, độ chọn lọc $Q$ và độ dốc roll-off.
- Thiết kế và phân tích mạch lọc tích cực bậc 1, bậc 2 **Sallen-Key** (Butterworth), mạch đa bậc nối tiếp và mạch lọc **đa hồi tiếp (MFB)** thông dải.

## 2. Kiến thức trọng tâm

### 2.1. Khái niệm, phân loại & tần số cắt (`Buổi 13` tr. 3–4; `Buổi 14` tr. 6)
- **Mạch lọc (Filter):** cho dải tần mong muốn đi qua với suy hao thấp nhất và chặn/làm yếu dải tần không mong muốn.
- **4 loại chính:**
  - **Hạ thông / thông thấp (Low-Pass, LPF):** cho $f < f_c$ đi qua. Với LPF, $BW = f_c$ → **nếu $f_c$ tăng thì $BW$ tăng** *(Đề CK Câu 6)*.
  - **Thượng thông / thông cao (High-Pass, HPF):** cho $f > f_c$ đi qua.
  - **Thông dải (Band-Pass, BPF):** cho dải $f_{c1} < f < f_{c2}$ đi qua.
  - **Triệt thông / chắn dải (Band-Stop / Notch):** chặn dải quanh $f_0$.
- **★ Tần số cắt $f_c$ *(tr. 6)*:** tần số tại đó độ lợi giảm **$-3\,\text{dB}$** so với băng thông (tức biên độ giảm còn $\dfrac{1}{\sqrt{2}} \approx 0.707$ lần cực đại).
- **★ Độ dốc suy hao (Roll-off) *(tr. 6, Đề CK Câu 2, 7, 8, 10)*:** tốc độ giảm $A_v(\text{dB})$ sau tần số cắt:
  - Bậc 1: **$-20\,\text{dB/decade}$**; Bậc 2: **$-40\,\text{dB/dec}$**; Bậc $n$: **$-20n\,\text{dB/dec}$**.
  - **Cách tăng độ dốc roll-off:** **tăng bậc của mạch lọc** và **mắc nhiều mạch lọc nối tiếp (cascade)** với nhau (không phải mắc song song!).

### 2.2. Mạch lọc thụ động RC (`Buổi 13` tr. 5–12)

![Mạch lọc thụ động RC hạ thông và thượng thông](../hinh/ch07_passive_rc.png)
*Hình 7.1: Hai cấu hình lọc thụ động RC cơ bản. Đổi vị trí giữa $R$ và $C$ chuyển mạch từ hạ thông sang thượng thông; cả hai đều có tần số cắt $f_c = \dfrac{1}{2\pi R C}$ và độ dốc $\pm 20\,\text{dB/dec}$.*

- Tần số cắt chung: $f_c = \dfrac{1}{2\pi R C}$ (Hz, với $R$ tính bằng $\Omega$, $C$ bằng F).
- Mạch lọc thụ động bị suy hao và chịu ảnh hưởng của trở kháng nguồn/tải.

### 2.3. ★ Mạch lọc tích cực (Active Filters) (`Buổi 14` tr. 3–17)
- **Ưu điểm so với lọc thụ động *(tr. 3)*:** bù suy hao nhờ độ lợi của Op-Amp, $Z_{in}$ lớn nên không chịu ảnh hưởng trở kháng nguồn, $Z_{out}$ nhỏ nên không chịu ảnh hưởng tải, dễ điều chỉnh tần số lọc.
- **Ba dạng đáp ứng tần số phổ biến *(tr. 4)*:**
  - **Butterworth:** biên độ phẳng tối đa trong băng thông (dùng nhiều nhất trong bài tập slide).
  - **Chebyshev:** độ dốc roll-off lớn nhất nhưng có gợn sóng trong băng thông.
  - **Bessel:** độ dốc roll-off nhỏ nhất nhưng đáp ứng pha tuyến tính.
- **Mạch lọc tích cực bậc 1 (LPF & HPF) *(tr. 8, 14)*:** ghép 1 khâu RC vào ngõ `+` của Op-Amp không đảo.
  $$f_c = \frac{1}{2\pi R C}, \qquad A_{cl} = 1 + \frac{R_1}{R_2}, \qquad \text{Roll-off} = -20\,\text{dB/dec}$$
- **Mạch lọc tích cực bậc 2 Sallen-Key *(tr. 9–11, 15–16)*:** hai cặp RC ($R_A, C_A, R_B, C_B$) với tụ $C_A$ (hoặc điện trở $R_A$ ở HPF) hồi tiếp về ngõ ra Op-Amp.
  $$f_c = \frac{1}{2\pi \sqrt{R_A R_B C_A C_B}}, \qquad \text{Roll-off} = -40\,\text{dB/dec}$$
  *(Khi chọn $R_A = R_B = R$ và $C_A = C_B = C$ thì $f_c = \dfrac{1}{2\pi RC}$.)*
- **★ Bảng thiết kế Butterworth (trích từ `Buổi 14` tr. 7):**

| Bậc | Roll-off (dB/dec) | Tầng 1 (Poles / DF / $R_1/R_2$) | Tầng 2 (Poles / DF / $R_3/R_4$) | Tầng 3 (Poles / DF / $R_5/R_6$) |
| :-: | :-: | :---: | :---: | :---: |
| 1 | $-20$ | 1 / Optional / — | — | — |
| **2** | **$-40$** | **2 / 1.414 / 0.586** | — | — |
| 3 | $-60$ | 2 / 1.00 / 1 | 1 / 1.00 / 1 | — |
| **4** | **$-80$** | **2 / 1.848 / 0.152** | **2 / 0.765 / 1.235** | — |
| 5 | $-100$ | 2 / 1.00 / 1 | 2 / 1.618 / 0.382 | 1 / 0.618 / 1.382 |
| 6 | $-120$ | 2 / 1.932 / 0.068 | 2 / 1.414 / 0.586 | 2 / 0.518 / 1.482 |

*(Lưu ý: DF = Damping Factor = $3 - A_{cl} = 2 - \dfrac{R_1}{R_2}$ với mạch Sallen-Key có $R_A=R_B, C_A=C_B$.)*

![Đáp ứng tần số Bode Butterworth và thông dải](../hinh/ch07_bode_filters.png)
*Hình 7.2: (Trái) Đáp ứng Bode mạch lọc thông thấp Butterworth tại $f_c = 1\,\text{kHz}$ (−3 dB) với các bậc 1, 2 và 4. (Phải) Đáp ứng thông dải minh họa băng thông $BW = f_{c2} - f_{c1}$ và độ chọn lọc $Q = f_0 / BW$.*

### 2.4. Mạch lọc thông dải (Band-Pass) & triệt thông (`Buổi 14` tr. 18–22)
- **Thông dải ghép nối tiếp HPF + LPF *(tr. 18–19)*:**
  $$BW = f_{c2} - f_{c1}, \qquad Q = \frac{f_0}{BW}, \qquad f_0 = \sqrt{f_{c1} f_{c2}}$$
- **Thông dải đa hồi tiếp (Multiple-Feedback, MFB) *(tr. 20–21)*:**
  - Dùng hai đường hồi tiếp ($C_1$ tạo LPF, $R_2$ tạo HPF); đặt $C_1 = C_2 = C$:
    $$f_0 = \frac{1}{2\pi C}\sqrt{\frac{R_1 + R_3}{R_1 R_2 R_3}}, \qquad Q = \pi f_0 C R_2, \qquad A_0 = \frac{R_2}{2 R_1}$$
  - (Độ lợi đảo pha ở ngõ ra Op-Amp; độ lớn $|A_0| = R_2 / (2 R_1)$.)

## 3. Ví dụ giải từng bước

### Ví dụ 7.1 — Sallen-Key LPF Butterworth bậc 2 (`Buổi 14` tr. 11)
Cho $R_A = R_B = 1.0\,\text{k}\Omega$, $C_A = C_B = 0.022\,\mu\text{F}$, $R_2 = 1.0\,\text{k}\Omega$.
- **Tần số cắt:**
  $$f_c = \frac{1}{2\pi (10^3)(0.022 \times 10^{-6})} \approx 7.23\,\text{kHz}$$
- **Điện trở $R_1$ để đạt đáp ứng Butterworth bậc 2:** tra bảng thấy $R_1/R_2 = 0.586$:
  $$R_1 = 0.586 \times 1000\,\Omega = 586\,\Omega$$

### Ví dụ 7.2 — Mạch lọc thông thấp Butterworth bậc 4 nối tiếp (`Buổi 14` tr. 13)
Cho 2 tầng Sallen-Key nối tiếp với $R_A = R_B = R_2 = R_4 = 1.8\,\text{k}\Omega$, các tụ bằng nhau $C$, cần $f_c = 2.68\,\text{kHz}$:
- **Giá trị tụ $C$:**
  $$C = \frac{1}{2\pi R f_c} = \frac{1}{2\pi (1800)(2680)} \approx 33.0\,\text{nF}$$
- **Tra bảng Butterworth bậc 4:**
  - Tầng 1: $R_1 / R_2 = 0.152 \implies R_1 = 0.152 \times 1800 \approx 274\,\Omega$.
  - Tầng 2: $R_3 / R_4 = 1.235 \implies R_3 = 1.235 \times 1800 \approx 2.22\,\text{k}\Omega$.

## 4. Lỗi hay nhầm
- **Chọn "mắc song song" để tăng độ dốc roll-off:** Phải mắc **nối tiếp (cascade)** các tầng lọc.
- **Nhầm LPF và HPF trên sơ đồ Sallen-Key:** LPF có **điện trở** nối tiếp trên đường tín hiệu ($R_A, R_B$) và tụ nối mass/hồi tiếp; HPF **đổi chỗ** (tụ $C_A, C_B$ nối tiếp trên đường tín hiệu).
- **Nhầm công thức độ lợi $A_{cl}$ trên slide/đề:** Mạch không đảo luôn là $1 + R_1/R_2$ (không phải $R_1/R_2 - 1$).

## 5. Tóm tắt công thức

| Nội dung | Công thức | Đơn vị |
| :--- | :--- | :--- |
| Tần số cắt RC / bậc 1 | $f_c = \dfrac{1}{2\pi RC}$ | Hz |
| Tần số cắt Sallen-Key | $f_c = \dfrac{1}{2\pi\sqrt{R_A R_B C_A C_B}}$ | Hz |
| Độ dốc roll-off bậc $n$ | $-20n$ | dB/dec |
| Băng thông & độ chọn lọc | $BW = f_{c2} - f_{c1}$, $Q = \dfrac{f_0}{BW}$ | Hz, — |
| Thông dải MFB ($C_1=C_2=C$) | $f_0 = \dfrac{1}{2\pi C}\sqrt{\dfrac{R_1+R_3}{R_1 R_2 R_3}}$, $Q = \pi f_0 C R_2$, $A_0 = \dfrac{R_2}{2R_1}$ | Hz, —, — |

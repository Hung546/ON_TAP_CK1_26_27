# Chương 2: Linh kiện bán dẫn 1 — Diode

> **Nguồn slide:** `Buồi 02. Chương 02 - Diode.pdf` (50 trang; tên chương trong slide: *Chương 2 — Linh kiện bán dẫn 1*).  
> **Lưu ý tên file:** File gốc viết `Buồi 02` (giữ nguyên không sửa).  
> **Đối chiếu đề thi:** Có mặt trực tiếp trong **Đề CK HKI 2024–2025** (trắc nghiệm vùng nghèo, $R_D$ thuận/nghịch, mạch chỉnh lưu; **Tự luận Bài 1 — ổn áp Diode Zener**) và `Buổi 07 -TestGK.pdf` (câu 1–10).

## 1. Mục tiêu chương
- Giải thích cơ chế dẫn điện của bán dẫn Si/Ge, pha tạp loại P/N và sự hình thành vùng nghèo tại chuyển tiếp P–N.
- Phân tích đặc tuyến V–I và áp dụng 3 mô hình tuyến tính hóa Diode (lý tưởng, thực, hoàn chỉnh).
- Tính toán mạch chỉnh lưu bán chu kỳ, toàn chu kỳ (cầu / biến áp điểm giữa), mạch lọc nguồn tụ $C$ và mạch ổn áp Diode Zener.

## 2. Kiến thức trọng tâm

### 2.1. Vật liệu bán dẫn và chuyển tiếp P–N (tr. 2–9)
- **Vì sao dùng Silicon (Si) phổ biến hơn Germanium (Ge) *(tr. 3–4)*:** Si có 4 electron lớp hóa trị (vỏ thứ 3), gần hạt nhân hơn Ge (vỏ thứ 4) nên lực hút mạnh hơn → **Si hoạt động ổn định nhiệt hơn Ge** (hay hỏi trong `TestGK` câu 1, 2, 21).
- **Hai loại dòng điện trong bán dẫn *(tr. 6)*:**
  - **Dòng electron (Electron current):** ở vùng dẫn điện (conduction band), chạy từ cực âm sang cực dương.
  - **Dòng lỗ trống (Hole current):** chỉ xảy ra ở vỏ hóa trị (valence shell) do electron lân cận lấp vào chỗ trống.
- **Pha tạp (Doping) *(tr. 7–8)*:** Vật liệu pha tạp vẫn **trung hòa về điện**.
  - **Bán dẫn loại N:** pha nguyên tố nhóm V → dư electron tự do (hạt tải đa số là electron).
  - **Bán dẫn loại P:** pha nguyên tố nhóm III → dư lỗ trống (hạt tải đa số là lỗ trống).
- **★ Vùng nghèo / vùng hiếm (Depletion region) *(tr. 9–10)*:** Hình thành tại mặt tiếp giáp P–N khi electron từ N khuếch tán sang P tái hợp với lỗ trống. **Đặc trưng: không có hạt tải điện tự do** (xuất hiện trực tiếp trong Đề CK HKI 2024–2025, Câu 3).

### 2.2. Diode tiếp giáp P–N: cấu tạo, nguyên lý, đặc tuyến & 3 mô hình (tr. 10–25)
- **Cấu tạo & ký hiệu *(tr. 10)*:** Anode (A) nối bán dẫn P, Cathode (K) nối bán dẫn N.
- **Nguyên lý hoạt động *(tr. 11–14)*:**
  - **Phân cực thuận (Forward bias):** $V_A > V_K$ (dương nối P, âm nối N). Vùng nghèo thu hẹp. Khi $V_F \ge V_\gamma$ ($0.7\,\text{V}$ với Si, $0.3\,\text{V}$ với Ge), dòng $I_F$ tăng nhanh; cần điện trở hạn dòng để tránh cháy diode.
  - **Phân cực nghịch (Reverse bias):** $V_A < V_K$ (dương nối N, âm nối P). Vùng nghèo mở rộng → dòng rò rất nhỏ (xem như $I \approx 0$). Khi điện áp nghịch vượt ngưỡng **đánh thủng (breakdown / avalanche effect)**, dòng tăng vọt gây hỏng nếu không hạn dòng.

![Đặc tuyến V–I của Diode và so sánh 3 mô hình tuyến tính hóa](../hinh/ch02_diode_vi.png)
*Hình 2.1: (Trái) Đặc tuyến V–I thực tế của Diode Si với ngưỡng dẫn thuận $V_F \approx 0.7\,\text{V}$ và vùng đánh thủng Zener tại $-V_Z$. (Phải) Ba mô hình tuyến tính hóa dùng để giải mạch nhanh.*

| Mô hình *(tr. 19–25)* | Mạch tương đương khi thuận | Điện áp ngưỡng $V_\gamma$ | Điện trở thuận $r'_d$ | Điện trở nghịch $r'_R$ |
| :--- | :--- | :---: | :---: | :---: |
| **Lý tưởng (Ideal)** | Công tắc đóng | $0\,\text{V}$ | $0\,\Omega$ | $\infty$ |
| **Thực (Practical)** ★ | Nguồn áp $0.7\,\text{V}$ | $0.7\,\text{V}$ (Si) | $0\,\Omega$ | $\infty$ |
| **Hoàn chỉnh (Complete)** | Nguồn áp $0.7\,\text{V}$ nối tiếp $r'_d$ | $0.7\,\text{V}$ (Si) | Rất nhỏ (vài $\Omega$) | Rất lớn (cỡ $\text{M}\Omega$) |

> **★ Tham khảo đề thi:** Đề CK HKI 2024–2025 hỏi giá trị điện trở diode $R_D$ ở trạng thái thuận (nhỏ, cỡ vài trăm $\Omega$) và trạng thái nghịch (rất lớn, cỡ $\text{M}\Omega$, tùy đồ thị đề cho).

### 2.3. ★ Mạch chỉnh lưu và lọc nguồn DC (tr. 27–43)
- **Biến áp (Transformer) *(tr. 28)*:** Hạ áp và cách ly vật lý nguồn lưới AC để an toàn:
  $$V_{sec} = \frac{N_{sec}}{N_{pri}}\, V_{pri}$$
- **So sánh chỉnh lưu bán chu kỳ và toàn chu kỳ *(tr. 29–36)*:**

| Thông số | Bán chu kỳ (Half-wave) | Toàn chu kỳ điểm giữa (Center-tap) | Toàn chu kỳ cầu (Bridge) |
| :--- | :---: | :---: | :---: |
| Số diode | 1 | 2 | 4 (mỗi nửa chu kỳ dẫn 2 diode) |
| Điện áp đỉnh ngõ ra $V_{p(out)}$ | $V_{p(in)} - 0.7\,\text{V}$ | $\dfrac{V_{p(sec)}}{2} - 0.7\,\text{V}$ | $V_{p(sec)} - 1.4\,\text{V}$ |
| Giá trị trung bình $V_{AVG}$ | $\dfrac{V_{p(out)}}{\pi}$ | $\dfrac{2 V_{p(out)}}{\pi}$ | $\dfrac{2 V_{p(out)}}{\pi}$ |
| Tần số ngõ ra $f_{out}$ | $f_{in}$ | $2 f_{in}$ | $2 f_{in}$ |
| Điện thế nghịch cực đại (PIV) | $V_{p(in)}$ | $2 V_{p(out)} + 0.7\,\text{V}$ | $V_{p(out)} + 0.7\,\text{V}$ |

> **Chọn diode theo PIV *(tr. 35)*:** Điện áp đánh thủng ngược của diode nên lớn hơn PIV tối thiểu **20%**.  
> **Sai số do áp ngưỡng *(tr. 34)*:** $\text{Err} = \dfrac{V_{in} - V_{out}}{V_{in}} \times 100\%$ (bỏ qua được khi $V_{in}$ lớn).

![Dạng sóng chỉnh lưu bán chu kỳ, cầu toàn chu kỳ và sau lọc tụ C](../hinh/ch02_chinh_luu_song.png)
*Hình 2.2: Minh họa với nguồn sin $V_p = 12\,\text{V}$, $f = 50\,\text{Hz}$, diode Si ($V_\gamma = 0.7\,\text{V}$): chỉnh lưu cầu giữ cả hai nửa chu kỳ nên tần số gợn tăng gấp đôi và điện áp DC sau lọc tụ cao hơn hẳn.*

- **Mạch lọc nguồn tụ điện $C$ song song tải $R_L$ *(tr. 37–41)*:** Tụ nạp đến đỉnh khi diode dẫn và xả qua $R_L$ khi diode khóa.
  $$V_{r(pp)} \approx \left(\frac{1}{f R_L C}\right) V_{p(rect)}, \qquad V_{DC} \approx \left(1 - \frac{1}{2 f R_L C}\right) V_{p(rect)}, \qquad r = \frac{V_{r(pp)}}{V_{DC}}$$
  Trong đó $f$ là **tần số sau chỉnh lưu** ($f_{out} = f_{in}$ với bán chu kỳ; $f_{out} = 2 f_{in}$ với toàn chu kỳ), $R_L$ ($\Omega$), $C$ (F). Hệ số nhấp nhô $r$ càng nhỏ thì điện áp DC càng phẳng.
- **Dòng tăng vọt (Surge current) *(tr. 42–43)*:** Khi mới cấp điện, tụ $C$ chưa tích áp (coi như nối tắt) nên dòng khởi động rất lớn; đặt cầu chì (fuse) nối tiếp phía trước để bảo vệ.

### 2.4. ★ Diode Zener và mạch ổn áp (tr. 44–49)
> **★ Cực kỳ dễ thi:** Là **Bài 1 Tự luận** của Đề CK HKI 2024–2025.

- **Cấu tạo & nguyên lý *(tr. 44–46)*:** Diode Zener được pha tạp đặc biệt để **hoạt động bình thường ở vùng đánh thủng phân cực nghịch**. Trong miền dòng $I_{ZK} \le I_Z \le I_{ZM}$, điện áp giữa hai đầu Zener gần như không đổi bằng $V_Z$ (hay $U_Z$).
- **Mạch tương đương khi đánh thủng:** Nguồn áp $V_Z$ nối tiếp điện trở động $Z_Z$ (trong bài tập cơ bản thường bỏ qua $Z_Z$).

![Mạch ổn áp Diode Zener có tải RL](../hinh/ch02_zener_reg.png)
*Hình 2.3: Mạch ổn áp song song dùng Diode Zener mắc ngược. Áp dụng KCL tại nút trên: $I_{RS} = I_Z + I_L$.*

- **Quy trình phân tích mạch ổn áp Zener (khi $V_i, R_S, R_L, V_Z, I_{Z\min}, I_{Z\max}$ đã biết):**
  1. **Kiểm tra điều kiện ổn áp (bước quyết định!):** Tháo tạm Zener ra, tính áp chia áp $V_{RL}' = V_i \dfrac{R_L}{R_S + R_L}$.
     - Nếu $V_{RL}' < V_Z$: Zener **chưa đánh thủng (tắt)** → $V_o = V_{RL}'$, $I_Z = 0$.
     - Nếu $V_{RL}' \ge V_Z$: Zener **ổn áp** → $V_o = V_Z$.
  2. **Tính các dòng điện:**
     $$I_{RS} = \frac{V_i - V_Z}{R_S}, \qquad I_L = \frac{V_Z}{R_L}, \qquad I_Z = I_{RS} - I_L$$
  3. **Kiểm tra trạng thái an toàn:** Zener ổn áp tốt khi $I_{Z\min} \le I_Z \le I_{Z\max}$.
  4. **Tìm dải biến thiên của $R_L$ để mạch luôn ổn áp** *(dạng Bài 1b Đề CK)*:
     - $R_{L\min}$ ứng với $I_{Z\min} \Rightarrow I_{L\max} = I_{RS} - I_{Z\min} \Rightarrow R_{L\min} = \dfrac{V_Z}{I_{L\max}}$.
     - $R_{L\max}$ ứng với $I_{Z\max} \Rightarrow I_{L\min} = I_{RS} - I_{Z\max}$ (nếu $I_{RS} \le I_{Z\max}$ thì hở tải $R_{L\max} = \infty$ vẫn an toàn!).

## 3. Ví dụ giải từng bước

### Ví dụ 2.1 — Chỉnh lưu bán chu kỳ và cầu toàn chu kỳ
Cho nguồn sin $V_{p(in)} = 12\,\text{V}$, $f_{in} = 50\,\text{Hz}$, dùng diode Si ($V_\gamma = 0.7\,\text{V}$):
- **Bán chu kỳ:** $V_{p(out)} = 12 - 0.7 = 11.3\,\text{V}$; $V_{AVG} = \dfrac{11.3}{\pi} \approx 3.60\,\text{V}$; $f_{out} = 50\,\text{Hz}$.
- **Cầu toàn chu kỳ:** $V_{p(out)} = 12 - 2(0.7) = 10.6\,\text{V}$; $V_{AVG} = \dfrac{2 \times 10.6}{\pi} \approx 6.75\,\text{V}$; $f_{out} = 100\,\text{Hz}$.

### Ví dụ 2.2 — Mạch ổn áp Diode Zener *(theo `Buồi 02` tr. 49)*
> **Lưu ý đề gốc:** Trên hình slide tr. 49 không ghi trị số nguồn $V_i$; dưới đây minh họa cách giải với **$V_i = 30\,\text{V}$** (giữ nguyên các thông số còn lại trên slide: $V_Z = 20\,\text{V}$, $I_{Z\min} = 5\,\text{mA}$, $I_{Z\max} = 200\,\text{mA}$, $R_S = 100\,\Omega$, $R_L = 400\,\Omega$).

- **a. Kiểm tra ổn áp & điện áp ngõ ra:**
  $$V_{RL}' = 30 \times \frac{400}{100 + 400} = 24\,\text{V} > V_Z = 20\,\text{V} \implies \text{Zener dẫn ổn áp} \implies V_o = V_{RL} = 20\,\text{V}$$
- **b. Tính $I_{RS}, I_L, I_Z$:**
  $$I_{RS} = \frac{30 - 20}{100} = 0.1\,\text{A} = 100\,\text{mA}, \qquad I_L = \frac{20}{400} = 0.05\,\text{A} = 50\,\text{mA}$$
  $$I_Z = I_{RS} - I_L = 100 - 50 = 50\,\text{mA}$$
  Vì $5\,\text{mA} \le 50\,\text{mA} \le 200\,\text{mA}$ nên diode hoạt động **ổn định tốt**.
- **c. Khi hở tải ($R_L = \infty$):** $I_L = 0 \implies I_Z = I_{RS} = 100\,\text{mA} \le I_{Z\max} = 200\,\text{mA}$ → diode **vẫn hoạt động tốt**.
- **d. Công suất tiêu tán trên $R_S$:**
  $$P_{RS} = I_{RS}^2 R_S = (0.1)^2 \times 100 = 1.0\,\text{W}$$
  (Thực tế nên chọn điện trở có công suất định mức lớn hơn, ví dụ $\ge 2\,\text{W}$, để đảm bảo độ bền nhiệt.)

## 4. Lỗi hay nhầm
- **Quên nhân đôi tần số sau chỉnh lưu toàn chu kỳ** khi tính độ gợn áp $V_{r(pp)}$ và $V_{DC}$.
- **Bỏ qua 2 diode dẫn đồng thời** trong mạch chỉnh lưu cầu → phải trừ **$1.4\,\text{V}$**, không phải $0.7\,\text{V}$.
- **Giả định Zener luôn ổn áp** mà không kiểm tra $V_{RL}' \ge V_Z$ (hoặc $I_Z \ge I_{Z\min}$).
- **Nhầm cực Zener:** trong mạch ổn áp, Zener phải mắc **ngược** (Cathode hướng về nguồn dương).

## 5. Tóm tắt công thức

| Nội dung | Công thức | Ghi chú |
| :--- | :--- | :--- |
| Biến áp | $V_{sec} = \dfrac{N_{sec}}{N_{pri}} V_{pri}$ | Hạ/tăng áp AC |
| Chỉnh lưu bán chu kỳ | $V_{p(out)} = V_{p(in)} - 0.7$, $V_{AVG} = \dfrac{V_{p(out)}}{\pi}$ | $f_{out} = f_{in}$ |
| Chỉnh lưu cầu | $V_{p(out)} = V_{p(sec)} - 1.4$, $V_{AVG} = \dfrac{2V_{p(out)}}{\pi}$ | $f_{out} = 2f_{in}$ |
| Gợn áp & hệ số nhấp nhô | $V_{r(pp)} \approx \dfrac{V_{p(rect)}}{f R_L C}$, $V_{DC} \approx \left(1 - \dfrac{1}{2fR_LC}\right)V_{p(rect)}$, $r = \dfrac{V_{r(pp)}}{V_{DC}}$ | $f = f_{out}$ |
| Ổn áp Zener | $I_{RS} = \dfrac{V_i - V_Z}{R_S}$, $I_L = \dfrac{V_Z}{R_L}$, $I_Z = I_{RS} - I_L$ | Cần $I_{Z\min} \le I_Z \le I_{Z\max}$ |

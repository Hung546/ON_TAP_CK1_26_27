# Chương 5: Transistor hiệu ứng trường (FET — JFET & MOSFET)

> **Nguồn slide:**  
> - `Buổi 05. Chương 05 - Transistor hiệu ứng trường (FET).pdf` (43 trang; tên chương trong slide: *Chương 5 — Transistor Hiệu ứng trường FET*).  
> - `Buổi 06. Chương 05 - Transistor hiệu ứng trường (FET) (tt).pdf` (7 trang; 7 bài tập JFET / D-MOSFET).  
> **Đối chiếu đề thi:** Có mặt dày đặc trong **Đề CK HKI 2024–2025** (khác biệt JFET vs MOSFET, E-MOSFET kênh n, quan hệ $V_P$ và $V_{GS(\text{off})}$, đọc đặc tuyến truyền đạt JFET tính $I_D, U_{GS}, I_{DSS}$) và `Buổi 07 -TestGK.pdf` (câu 16–20).

## 1. Mục tiêu chương
- Hiểu cấu tạo, ký hiệu và nguyên lý điều khiển bằng điện trường của **JFET**, **D-MOSFET** (kênh liên tục) và **E-MOSFET** (kênh gián đoạn).
- So sánh rõ FET với BJT và JFET với MOSFET.
- Vận dụng phương trình Shockley, tính độ hỗ dẫn $g_m$, phân cực tự động / cầu chia áp và độ lợi áp $A_v$.

## 2. Kiến thức trọng tâm

### 2.1. Tổng quan & so sánh FET vs BJT (`Buổi 05` tr. 2–7)
- Ba cực của FET: **Gate (G — cổng)**, **Drain (D — máng)**, **Source (S — nguồn)**. Kênh dẫn nối giữa **D và S** (`TestGK` câu 16).
- FET là linh kiện **điều khiển bằng điện áp** ($V_{GS}$ điều khiển $I_D$), dòng cực cổng $I_G \approx 0 \implies I_D = I_S$.
- **Ưu điểm so với BJT *(tr. 7)*:** Trở kháng vào rất cao, ít tiếng ồn, ổn định nhiệt tốt, tần số làm việc cao.
- **Nhược điểm so với BJT *(tr. 7)*:** Hệ số khuếch đại thấp hơn nhiều so với BJT.

### 2.2. JFET (Junction Field-Effect Transistor) (`Buổi 05` tr. 4–31)
- **Cấu tạo *(tr. 4–6)*:** Kênh dẫn bằng bán dẫn loại n (hoặc p) nối D–S; cực G nối với hai vùng bán dẫn p (hoặc n) tạo **hai tiếp giáp P–N đối xứng**. Ở trạng thái bình thường ($V_{GS} = 0$), kênh dẫn **mở sẵn** (công tắc đóng).
- **Nguyên lý hoạt động *(tr. 8–12)*:**
  - Phân cực **nghịch** mối nối G–S ($V_{GS} < 0$ với kênh n) → vùng nghèo mở rộng vào kênh → **thu hẹp kênh dẫn** → giảm dòng $I_D$.
  - Khi $V_{GS} = V_{GS(\text{off})}$ (điện áp ngắt): kênh đóng hoàn toàn bởi vùng nghèo, $I_D = 0$ *(cut-off)*.
  - Khi $V_{DS} \ge |V_P|$ (với $V_{GS}=0$): xảy ra **thắt kênh (pinch-off)**, dòng $I_D$ bão hòa không đổi bằng $I_{DSS}$.
  - **★ Quan hệ $V_P$ và $V_{GS(\text{off})}$ *(tr. 20–21, Đề CK Câu 12)*:**
    $$V_{GS(\text{off})} = -V_P \iff |V_P| = |V_{GS(\text{off})}|$$
    Ví dụ: nếu datasheet ghi $V_{GS(\text{off})} = -4\,\text{V}$ thì $V_P = +4\,\text{V}$.

- **★ Phương trình Shockley và độ hỗ dẫn $g_m$ *(tr. 21)*:**
  $$I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_{GS(\text{off})}}\right)^2, \qquad I_G \approx 0, \quad I_D = I_S$$
  $$g_{m0} = \frac{2 I_{DSS}}{|V_{GS(\text{off})}|}, \qquad g_m = g_{m0}\left(1 - \frac{V_{GS}}{V_{GS(\text{off})}}\right) \quad (\text{S hoặc mS})$$
  - Độ lợi điện áp mạch khuếch đại CS đơn giản (không tụ bypass/chưa xét $r_d$): $A_v = -g_m R_D$ (hoặc tổng quát $-g_m Z_o$).

![Đặc tuyến truyền đạt của JFET, D-MOSFET và E-MOSFET kênh n](../hinh/ch05_fet_curves.png)
*Hình 5.1: So sánh đặc tuyến truyền đạt $I_D$–$V_{GS}$ của 3 loại FET kênh n: (Trái) JFET chỉ làm việc khi $V_{GS} \le 0$. (Giữa) D-MOSFET làm việc cả ở chế độ suy giảm ($V_{GS} < 0$) và tăng cường ($V_{GS} > 0$). (Phải) E-MOSFET chỉ dẫn khi $V_{GS} > V_{GS(\text{th})}$.*

- **Các kiểu phân cực JFET *(tr. 23–31)*:**

| Kiểu phân cực | Công thức $V_{GS}$ | Phương trình ngõ ra | Ghi chú |
| :--- | :--- | :--- | :--- |
| **Cố định (Fixed-bias)** | $V_{GS} = V_{GG} < 0$ | $V_{DS} = V_{DD} - I_D R_D$ | Dùng nguồn âm $V_{GG}$ |
| **Tự phân cực (Self-bias)** ★ | $V_{GS} = -I_D R_S$ | $V_{DS} = V_{DD} - I_D(R_D + R_S)$ | $R_G$ nối mass, $V_G = 0$, $V_S = I_D R_S$ |
| **Cầu chia áp (Voltage-divider)** | $V_G = V_{DD}\dfrac{R_2}{R_1+R_2}$, $V_{GS} = V_G - I_D R_S$ | $V_{DS} = V_{DD} - I_D(R_D + R_S)$ | Ổn định hơn tự phân cực; cần $V_{GS} < 0$ |

### 2.3. ★ MOSFET: D-MOSFET và E-MOSFET (`Buổi 05` tr. 32–40)
- **Điểm khác biệt cốt lõi giữa JFET và MOSFET *(tr. 32, Đề CK Câu 5, TestGK câu 20)*:**
  - **JFET** dựa trên **chuyển tiếp P–N** (không có lớp cách điện ở cực Gate).
  - **MOSFET** dựa trên **cấu trúc MOS** — cực Gate được **cách ly bởi lớp oxit $\text{SiO}_2$**, nên không có mối nối P–N ở cực cổng và trở kháng vào cực lớn.
- **Hai loại MOSFET:**

| Loại MOSFET | Tên tiếng Anh | Chế độ làm việc (kênh n) | Phương trình $I_D$ | Phân cực đặc trưng |
| :--- | :--- | :--- | :--- | :--- |
| **D-MOSFET** (kênh liên tục) | Depletion-type | $V_{GS} < 0$ (suy giảm) **và** $V_{GS} > 0$ (tăng cường) | Shockley: $I_D = I_{DSS}\left(1 - \dfrac{V_{GS}}{V_{GS(\text{off})}}\right)^2$ | **Zero-bias:** nối Gate xuống GND ($V_{GS} = 0 \implies I_D = I_{DSS}$) *(tr. 35)* |
| **E-MOSFET** (kênh gián đoạn) | Enhancement-type | **Chỉ** khi $V_{GS} > V_{GS(\text{th})}$ | $I_D = K\left(V_{GS} - V_{GS(\text{th})}\right)^2$, với $K = \dfrac{I_{D(\text{on})}}{(V_{GS(\text{on})} - V_{GS(\text{th})})^2}$ | Cầu chia áp hoặc **Drain-feedback** ($V_{GS} = V_{DS}$) *(tr. 38–40)* |

> **Chú ý lỗi đánh máy trên slide tr. 36:** Dòng đầu ghi *"Cấu tạo của D-MOSFET bao gồm 3 phần..."* nhưng tiêu đề và nội dung đang nói về **E-MOSFET** (kênh gián đoạn, chỉ có chế độ *Enhancement Mode*).

## 3. Ví dụ giải từng bước

### Ví dụ 5.1 — JFET (`Buổi 06` Bài 1)
Cho JFET kênh n có $I_{DSS} = 1.65\,\text{mA}$, $V_{Po} = 2\,\text{V}$ ($\implies V_{GS(\text{off})} = -2\,\text{V}$). Điều kiện $V_{GS} + V_{Po} = 0.63$.
- **a. $V_{GS}$:** $V_{GS} = 0.63 - 2.0 = -1.37\,\text{V}$.
- **b. $I_D$:** $I_D = 1.65\left(1 - \dfrac{-1.37}{-2.0}\right)^2 = 1.65 \times (0.315)^2 \approx 0.164\,\text{mA}$.
- **c. $g_m$:**
  $$g_{m0} = \frac{2 \times 1.65\,\text{mA}}{2\,\text{V}} = 1.65\,\text{mS} \implies g_m = 1.65 \times \left(1 - \frac{-1.37}{-2.0}\right) \approx 0.520\,\text{mS}$$

### Ví dụ 5.2 — Phân cực cố định & độ lợi áp JFET (`Buổi 06` Bài 3)
Cho $I_{DSS} = 10\,\text{mA}$, $I_{GS} = 0$, $V_{GS(\text{off})} = -4\,\text{V}$, $V_{GG} = -1\,\text{V}$, $V_{DD} = 15\,\text{V}$, $R_D = 1.5\,\text{k}\Omega$, $R_G = 1\,\text{M}\Omega$.
- **a. Điểm tĩnh $Q$:**
  - $V_{GSQ} = V_{GG} = -1\,\text{V}$.
  - $I_{DQ} = 10\left(1 - \dfrac{-1}{-4}\right)^2 = 10 \times (0.75)^2 = 5.625\,\text{mA}$.
  - $V_{DSQ} = V_{DD} - I_{DQ} R_D = 15 - 5.625\,\text{mA} \times 1.5\,\text{k}\Omega = 6.56\,\text{V}$.
- **b. Độ hỗ dẫn $g_m$ và độ lợi áp $A_v$:**
  $$g_m = \frac{2 \times 10}{4}\left(1 - \frac{-1}{-4}\right) = 5 \times 0.75 = 3.75\,\text{mS}$$
  $$A_v = -g_m R_D = -(3.75\,\text{mS})(1.5\,\text{k}\Omega) = -5.625$$

### Ví dụ 5.3 — Tìm hằng số $K$ của E-MOSFET (`Buổi 05` tr. 39)
Biết $I_{D(\text{on})} = 200\,\text{mA}$ tại $V_{GS} = 4\,\text{V}$ và $V_{GS(\text{th})} = 2\,\text{V}$:
$$K = \frac{I_{D(\text{on})}}{(V_{GS} - V_{GS(\text{th})})^2} = \frac{200}{(4 - 2)^2} = 50\,\text{mA/V}^2$$

## 4. Lỗi hay nhầm
- **Nhầm dấu $V_P$ và $V_{GS(\text{off})}$:** Với JFET kênh n, $V_{GS(\text{off})} < 0$ còn $V_P > 0$.
- **Dùng sai dấu trong ngoặc phương trình Shockley:** $V_{GS}$ và $V_{GS(\text{off})}$ đều âm → tỉ số $\dfrac{V_{GS}}{V_{GS(\text{off})}}$ **dương** → $\left(1 - \dfrac{V_{GS}}{V_{GS(\text{off})}}\right)$ nhỏ hơn 1.
- **Nhầm phương trình D-MOSFET và E-MOSFET:** E-MOSFET **không** có $I_{DSS}$ và **không** dùng Shockley; nó dùng $I_D = K(V_{GS} - V_{GS(\text{th})})^2$.

## 5. Tóm tắt công thức

| Nội dung | Công thức | Đơn vị |
| :--- | :--- | :--- |
| Shockley (JFET, D-MOSFET) | $I_D = I_{DSS}\left(1 - \dfrac{V_{GS}}{V_{GS(\text{off})}}\right)^2$ | mA |
| Độ hỗ dẫn | $g_{m0} = \dfrac{2I_{DSS}}{|V_{GS(\text{off})}|}$, $g_m = g_{m0}\left(1 - \dfrac{V_{GS}}{V_{GS(\text{off})}}\right)$ | mS |
| E-MOSFET | $I_D = K\left(V_{GS} - V_{GS(\text{th})}\right)^2$ | mA |
| Tự phân cực JFET | $V_{GS} = -I_D R_S$, $V_{DS} = V_{DD} - I_D(R_D + R_S)$ | V |
| Độ lợi áp CS đơn giản | $A_v = -g_m R_D$ (khi không tải, bỏ qua $r_d$) | — |

# CE224 – Chương 9 (Tuần 9): Phương pháp thiết kế và thiết kế dựa trên mô hình

> **Nguồn chính:** `CE224 - Tuan 9.pptx` (37 slide)  
> **Board thực hành:** STM32F407VET6 "Black board" (ARM Cortex-M4F, 168 MHz) *(s1)*  
> **Tài liệu tham khảo trong slide:** Đoàn Duy & Lê Hoài Nghĩa (UIT 2020); E. Lee & S. Seshia (*Introduction to Embedded Systems*, 2nd ed.); ST RM0090 Reference Manual *(s37)*

---

## 1. Mục tiêu chương *(s2)*

Sau chương này, cần làm được:
- So sánh 5 mô hình **design flow** (quy trình thiết kế): *waterfall*, *spiral*, *successive refinement*, *V-model*, và *agile/scrum*.
- Phân biệt hai giai đoạn **front-end** và **back-end** trong **hardware/software co-design** (thiết kế phần cứng – phần mềm đồng thời) và ý nghĩa của **design flow phân cấp**.
- Phân biệt **yêu cầu** (*requirements*) và **đặc tả** (*specification*), lập bảng yêu cầu **chức năng** (*functional*) và **phi chức năng** (*non-functional*) có mã truy vết (*traceability*).
- Trình bày 4 trụ cột đảm bảo chất lượng (*quality assurance*) và 3 loại sơ đồ mô tả kiến trúc hệ thống.
- Mô hình hoá hệ liên tục bằng **mô hình tác nhân** (*actor model*) và **điều khiển phản hồi** (*feedback control*), hệ rời rạc bằng **máy trạng thái hữu hạn** (*Finite State Machine – FSM*), hệ lai bằng **mô hình phương thức** (*modal model*).
- Chuyển một FSM 5 phần tử sang mã C **không chặn** (*non-blocking*) trên STM32F407 (đèn giao thông và chống dội nút K0).

---

## 2. Kiến thức trọng tâm *(đánh dấu `★` phần dễ thi)*

### 2.1. Các mô hình Design Flow *(s3–s8)*

**Design flow** là một chuỗi các bước thực hiện liên tiếp nhau trong một thiết kế; một số bước do công cụ thực hiện (trình biên dịch, CAD, bộ sinh mã), số khác làm thủ công, nhằm biến yêu cầu mơ hồ thành sản phẩm chạy được, kiểm chứng và bảo trì được *(s4)*.

- `★` **Mô hình thác nước (*Waterfall*):** Giả định hệ thống chỉ xây dựng **MỘT lần**, mỗi bước hoàn tất mới sang bước sau *(s5)*:
  1. Phân tích yêu cầu (*Requirement analysis*) — sai ở đây → sai toàn bộ.
  2. Kiến trúc / thiết kế hệ thống (*Architecture & system design*) — sơ đồ khối, kết nối, chọn linh kiện.
  3. Hiện thực (*Implementation / coding*) — mạch, PCB, firmware, unit test.
  4. Kiểm tra (*Verification / testing*) — tích hợp, hệ thống, đối chiếu đặc tả.
  5. Triển khai & bảo trì (*Deployment & maintenance*) — lắp đặt, sửa lỗi, cập nhật OTA.
- `★` **Mô hình xoắn ốc (*Spiral*):** Giả định có **NHIỀU phiên bản**; mỗi vòng đi đủ 3 pha (*requirements → construction → testing*). Vòng sau mở rộng hơn vòng trước; ưu điểm lớn nhất là **phát hiện rủi ro sớm** với chi phí sửa thấp *(s6)*.
- `★` **Mô hình sàng lọc liên tiếp (*Successive refinement*):** Bản đầu là **nguyên mẫu thô** (*rough prototype*), các bản sau tinh chỉnh dần (có thể chỉ hoàn thiện một phần đang có vấn đề). Phù hợp khi yêu cầu chưa rõ *(s7)*.
- `★` **V-model:** Nhánh trái đi xuống (*yêu cầu hệ thống → kiến trúc → thiết kế module → viết mã*), nhánh phải đi lên (*unit test → integration test → system test → nghiệm thu*). Mỗi mức trái ánh xạ 1–1 sang mức phải (**traceability**). Bắt buộc trong chuẩn an toàn **ISO 26262** (ô tô) và **IEC 62304** (thiết bị y tế) *(s7)*.
- **Agile / Scrum:** Giao hàng theo sprint 2–4 tuần, thích ứng nhanh cho phần mềm nhúng trên phần cứng có sẵn *(s8)*.

| Mô hình | Ưu điểm | Nhược điểm | Phù hợp khi |
|---|---|---|---|
| **Waterfall** | Đơn giản, dễ quản lý, tài liệu rõ | Không quay lui; lỗi yêu cầu phát hiện rất muộn | Yêu cầu rõ, ổn định, hệ nhỏ |
| **Spiral** | Giảm rủi ro sớm, phản hồi mỗi vòng | Tốn thời gian, cần quản lý rủi ro giỏi | Dự án lớn, nhiều bất định |
| **Successive refinement** | Có sản phẩm chạy được rất sớm | Dễ tích tụ nợ kỹ thuật nếu không refactor | Nghiên cứu, đồ án, sản phẩm mới |
| **V-model** | Truy vết yêu cầu ↔ kiểm thử, hợp chuẩn an toàn | Nặng tài liệu, chậm thích ứng thay đổi | Ô tô, y tế, hàng không |
| **Agile / Scrum** | Thích ứng nhanh, sprint 2–4 tuần | Khó áp dụng cho phần cứng chu kỳ chế tạo dài | Phần mềm nhúng trên HW sẵn có |

> *Căn cứ `★`:* Mục tiêu bài học *(s2)*, tổng kết *(s35)* và bài tập thảo luận số 5 *(s36)* đều yêu cầu so sánh các mô hình. Thực tế thường lai ghép: **HW theo V-model, SW theo Agile**, đồng bộ ở các mốc tích hợp *(s8)*.

### 2.2. Hardware/Software Co-design & Design Flow Phân cấp *(s9–s12)*

- `★` **Hai giai đoạn HW/SW co-design *(s10)*:**
  - **Front-end:** Xem xét đặc tả kỹ thuật và kiến trúc; cân nhắc **đồng thời** khía cạnh phần cứng và phần mềm, phân hoạch chức năng.
  - **Back-end:** Hiện thực thiết kế (nhánh HW và nhánh SW chạy **song song**), tích hợp và kiểm tra toàn bộ hệ thống.
  - **Rủi ro lớn nhất:** Giao diện HW–SW không khớp → phải chốt sớm bằng tài liệu **ICD** (*Interface Control Document*).
- **Tiêu chí phân hoạch HW vs SW *(s11)*:**
  - Phần cứng: nhanh, song song, tiết kiệm điện cho cùng tác vụ, nhưng đắt và khó sửa (ví dụ trên STM32F407: sinh PWM bằng timer phần cứng, tính CRC bằng khối CRC).
  - Phần mềm: linh hoạt, dễ cập nhật, rẻ khi sản lượng lớn, nhưng chậm hơn và khó bảo đảm *timing*.
  - Tiêu chí quyết định: hiệu năng, công suất, chi phí đơn vị, thời gian phát triển, khả năng nâng cấp.
- **Design flow phân cấp (*Hierarchical design flow*) *(s12)*:** Mỗi mức có design flow riêng (*đặc tả → kiến trúc → hiện thực → kiểm thử*). Đầu ra của mức trên là yêu cầu (đầu vào) của mức dưới; kết quả kiểm thử mức dưới quay lại phục vụ tích hợp mức trên.

### 2.3. Thiết kế theo đặc tả & Đảm bảo chất lượng *(s13–s17)*

- `★` **Requirements vs Specification *(s14)*:**
  - **Yêu cầu (*requirements*):** Ngôn ngữ của khách hàng — hệ thống **PHẢI LÀM GÌ**.
  - **Đặc tả (*specification*):** Mô tả kỹ thuật, đo được và kiểm chứng được — **LÀM NHƯ THẾ NÀO, TỚI MỨC NÀO**.
  - **Yêu cầu chức năng (*functional*):** Chức năng, đầu vào/đầu ra, hành vi trong từng tình huống.
  - **Yêu cầu phi chức năng (*non-functional*):** Thời gian đáp ứng, độ tin cậy, công suất, kích thước, giá thành, an toàn, bảo mật.
  - Một yêu cầu tốt phải: **cụ thể, đo được, khả thi, kiểm thử được, không mâu thuẫn**.
    - Xấu: *"hệ thống phải nhanh"*.
    - Tốt: *"thời gian từ khi quét thẻ tới khi mở khoá ≤ 500 ms trong 99 % số lần"*.
- **Ba loại sơ đồ kiến trúc bắt buộc *(s16)*:**
  1. **Sơ đồ khối chức năng:** hệ thống gồm những gì (cảm biến, xử lý, nguồn, giao tiếp, hiển thị).
  2. **Sơ đồ kết nối:** nối với nhau thế nào (I²C, SPI, UART, GPIO, chân MCU, mức điện áp, nguồn cấp).
  3. **Sơ đồ vận hành:** hệ thống chạy ra sao (lưu đồ hoặc FSM).
- `★` **Bốn trụ cột đảm bảo chất lượng *(s17)*:**
  1. **Rà soát (*review*):** Lỗi phát hiện sớm rẻ hơn **10–100 lần**.
  2. **Kiểm thử (*testing*):** Unit, integration, system; hộp đen / hộp trắng; độ bao phủ mã (*code coverage*).
  3. **Chuẩn công nghiệp:** **ISO 26262** (ô tô, ASIL A–D), **IEC 61508** (công nghiệp, SIL 1–4), **MISRA C** (quy tắc viết C an toàn cho nhúng).
  4. **Quản lý cấu hình:** Git (nhánh/tag), quản lý phiên bản schematic/BOM, ma trận truy vết *yêu cầu ↔ mã ↔ ca kiểm thử*, build tái lập được.

### 2.4. Hệ thống liên tục & Điều khiển phản hồi *(s25–s27)*

- **Mô hình tác nhân (*actor model*) *(s25)*:** Mô tả quan hệ vào–ra $S : X \to Y$ với $X = Y = \mathbb{R}^{\mathbb{R}}$. Ví dụ: điện trở $v(t) = R \cdot i(t)$, bộ cộng $y(t) = x_1(t) + x_2(t)$, bộ trừ $y(t) = x_1(t) - x_2(t)$. Nối tiếp $S_1 \to S_2$ thoả $\forall t,\; y_1(t) = x_2(t)$.
- `★` **6 thuộc tính của hệ thống liên tục *(s26)*:**

| Thuộc tính | Ý nghĩa trực quan | Định nghĩa hình thức |
|---|---|---|
| **Nhân quả (*causal*)** | Đầu ra chỉ phụ thuộc hiện tại và quá khứ | $x_1|_{t \le \tau} = x_2|_{t \le \tau} \Rightarrow S(x_1)|_{t \le \tau} = S(x_2)|_{t \le \tau}$ |
| **Nhân quả chặt chẽ** | Đầu ra tại $t$ không phụ thuộc đầu vào tại chính $t$ | $x_1|_{t < \tau} = x_2|_{t < \tau} \Rightarrow S(x_1)|_{t \le \tau} = S(x_2)|_{t \le \tau}$ |
| **Không nhớ (*memoryless*)** | Chỉ là một hàm điểm | $\exists f:\; (S(x))(t) = f(x(t))\; \forall t$ |
| **Tuyến tính (*linear*)** | Thoả nguyên lý chồng chất | $S(ax_1 + bx_2) = aS(x_1) + bS(x_2)$ |
| **Bất biến thời gian** | Trễ đầu vào bao nhiêu, đầu ra trễ bấy nhiêu | $S(D_\tau(x)) = D_\tau(S(x))$ với $D_\tau(x)(t) = x(t-\tau)$ |
| **Ổn định BIBO** | Đầu vào bị chặn thì đầu ra bị chặn | $|w(t)| \le A \Rightarrow \exists B:\; |v(t)| \le B$ |

  - **LTI** = tuyến tính + bất biến thời gian (nền tảng lý thuyết điều khiển).
- `★` **Điều khiển có phản hồi (*feedback control*) *(s27)*:**
  - Lỗi $e = \text{giá trị mong muốn} - \text{giá trị thực tế}$.
  - Bộ điều khiển dùng $e$ sinh tín hiệu hiệu chỉnh để giảm lỗi **tương lai**.
  - Vì tín hiệu hiệu chỉnh chỉ tác động tương lai, **mỗi vòng phản hồi phải có ít nhất một tác nhân nhân quả chặt chẽ**.

### 2.5. Máy trạng thái hữu hạn (FSM) — 5 phần tử *(s28–s31)*

- `★` **Định nghĩa 5 phần tử *(s28)*:**
  $$\text{FSM} = (\text{States},\; \text{Inputs},\; \text{Outputs},\; \text{update},\; \text{initialState})$$
  - $\text{States}$: tập hữu hạn trạng thái; $\text{initialState}$: trạng thái ban đầu.
  - $\text{Inputs}, \text{Outputs}$: tập giá trị cổng vào/ra.
  - $\text{update} : \text{States} \times \text{Inputs} \to \text{States} \times \text{Outputs}$.
  - Phương trình vận hành: $(s(n+1), y(n)) = \text{update}(s(n), x(n))$.
  - Nhãn cung chuyển: `guard / action`.
  - **Tín hiệu thuần tuý (*pure signal*):** chỉ có 2 giá trị *present / absent*.
  - **Phản ứng chập chờn (*stuttering*):** mọi đầu vào và đầu ra đều vắng mặt, máy giữ nguyên trạng thái.
- `★` **Mealy vs Moore *(s28)*:**
  - **Mealy:** đầu ra phụ thuộc trạng thái **và** đầu vào (ghi trên cung) — giáo trình dùng dạng này.
  - **Moore:** đầu ra chỉ phụ thuộc trạng thái (ghi trong bong bóng) — an toàn hơn khi hiện thực phần cứng.
  - Hai dạng chuyển đổi tương đương được cho nhau.
- **Hệ lai & Tổ hợp FSM *(s31)*:**
  - **Hệ lai (*hybrid system* / *modal model*):** gắn mỗi trạng thái FSM với một tinh chỉnh (*refinement*) liên tục (ví dụ: bộ điều nhiệt có đầu ra liên tục $h=1$ hoặc $h=0$).
  - **Đồng thời đồng bộ (*synchronous*):** $\text{States}_C = \text{States}_A \times \text{States}_B$.
  - **Đồng thời bất đồng bộ (*asynchronous*):** mỗi phản ứng chỉ 1 máy chạy (ngữ nghĩa đan xen) — có thể bỏ lỡ sự kiện.
  - **Xếp tầng (*cascade*):** đầu ra máy A là đầu vào máy B; A chạy trước, B sau.
  - **Phân cấp (*HFSM / Statecharts*, Harel 1987):** trạng thái chứa FSM con, có *preemptive*, *reset*, *history*.

---

## 3. Cơ chế / Phương pháp áp dụng Waterfall: Hệ thống quản lý vào ra *(s18–s22)*

Áp dụng 5 bước waterfall cho hệ thống quản lý người ra vào toà nhà:
1. **Phân tích yêu cầu *(s15, s19)*:** Lập bảng yêu cầu có mã truy vết `R1..R7`:

| Mã | Yêu cầu | Loại | Tiêu chí nghiệm thu |
|---|---|---|---|
| R1 | Đếm chính xác số người vào/ra | Chức năng | Sai số ≤ 1 người / 100 lượt |
| R2 | Nhận diện vân tay mở cửa | Chức năng | FAR ≤ 0,01 %, FRR ≤ 2 % |
| R3 | Ghi nhật ký ra vào vào CSDL | Chức năng | Đủ ID, thời gian, hướng, kết quả |
| R4 | Thời gian từ đặt tay tới mở khoá | Phi chức năng | ≤ 500 ms trong 99 % số lần |
| R5 | Hoạt động khi mất điện lưới | Phi chức năng | Pin dự phòng ≥ 4 giờ |
| R6 | Kích thước và nguồn đầu cuối | Phi chức năng | ≤ 120 × 80 × 25 mm, nguồn 5 V / 1 A |
| R7 | Bảo mật dữ liệu sinh trắc học | Phi chức năng | Lưu dạng template mã hoá AES-128 |

2. **Thiết kế hệ thống *(s20)*:** Khối chức năng (vân tay, camera, nguồn, bộ nhớ, MCU) → sơ đồ kết nối (UART/SPI/I²C/GPIO) → CSDL (bảng người dùng, quyền, nhật ký) → sơ đồ vận hành & chọn linh kiện.
3. **Hiện thực *(s21)*:** Chọn C (firmware) và Python/SQL (server); bare-metal hoặc FreeRTOS; viết driver và tích hợp; quản lý bằng Git + tag.
4. **Kiểm tra *(s21)*:** Kịch bản 1 người, 2 người cùng lúc, đi ngược chiều, mất mạng, mất điện; công cụ *logic analyzer*, đồng hồ đo dòng, script tải; đối chiếu `R1..R7`.
5. **Triển khai & bảo trì *(s22)*:** Khảo sát lắp đặt, BOM, chạy song song đối chứng, bảo trì và cập nhật **OTA** (phải thiết kế *bootloader* ngay từ đầu). Chi phí bảo trì chiếm **60–80 %** vòng đời phần mềm; vòng đời nhúng công nghiệp thường **5–20 năm**.

---

## 4. Ví dụ giải từng bước

### Ví dụ 1: Tính điện trở hạn dòng LED *(s25)*
Nguồn $3\text{ V}$, LED sụt áp $2\text{ V}$, dòng tối đa $18\text{ mA}$:
$$R = \frac{V_{\text{nguồn}} - V_{\text{LED}}}{I_{\max}} = \frac{3 - 2}{0.018} \approx 55.6\;\Omega \rightarrow \text{chọn } 56\;\Omega$$

### Ví dụ 2: FSM Bộ điều nhiệt có độ trễ (*Hysteresis*, Ví dụ 8.2) *(s29–s30)*
- `States = {cooling, heating}`, `initialState = cooling`.
- `Inputs = {temp}` (số thực liên tục), `Outputs = {heatOn, heatOff}` (tín hiệu thuần tuý).
- Ngưỡng dưới **18 °C**, ngưỡng trên **22 °C** → khoảng trễ 4 °C bảo vệ máy nén, giảm hao mòn cơ khí.

![FSM Bộ điều nhiệt có độ trễ (hysteresis)](../hinh/c09_fsm_thermostat.png)

| Trạng thái hiện tại | Guard | Trạng thái kế tiếp | Action |
|---|---|---|---|
| `cooling` | `temp <= 18` | `heating` | `heatOn` |
| `cooling` | `temp > 18` | `cooling` | *(không có)* |
| `heating` | `temp >= 22` | `cooling` | `heatOff` |
| `heating` | `temp < 22` | `heating` | *(không có)* |

### Ví dụ 3: FSM Đèn giao thông & Chống dội nút K0 trên STM32F407 *(s32–s33)*

![FSM đèn giao thông và FSM chống dội nút K0](../hinh/c09_fsm_traffic_debounce.png)

- **Đèn giao thông (`tl_step`, s32):**
  - Ánh xạ: `States` → `enum { S_RED, S_GREEN, S_YELLOW }`; `initialState` → `st = S_RED`; thời gian giữ `DUR[3] = { 8000, 6000, 2000 }` ms.
  - Guard: `if (now - t0 < DUR[st]) return;` → **không dùng `HAL_Delay`**, trả về ngay (*non-blocking*).
  - Action: ghi GPIO ra LED `D2 = PA6`, `D3 = PA7`.
- **Chống dội nút K0 (`k0_task`, s33):**
  - Nút K0 nối `PE4`, *active-low* (cần *pull-up* nội). Tiếp điểm cơ khí dội **5–20 ms**.
  - Gọi mỗi **1 ms** từ ngắt SysTick/timer:
    - `IDLE`: nếu `raw == 0`, lưu `tmark = now` và sang `DEBOUNCE`.
    - `DEBOUNCE`: nếu `raw != 0` → nhiễu, quay về `IDLE`; nếu `now - tmark >= 20 ms` → sang `PRESSED` và gọi `on_key_press()` **đúng một lần**.
    - `PRESSED`: chờ `raw != 0` (nhả phím) để quay về `IDLE`.

---

## 5. Lỗi hay nhầm

1. **Nhầm *requirement* với *specification*:** *"Hệ thống phải nhanh"* là yêu cầu mơ hồ, không phải đặc tả đo được *(s14)*.
2. **Quên điều kiện nhân quả chặt chẽ trong vòng phản hồi:** Vòng lặp không có tác nhân nhân quả chặt chẽ có thể tạo vòng đại số không xác định *(s27)*.
3. **Nhầm Mealy và Moore:** Mealy ghi đầu ra trên cung (phụ thuộc trạng thái + đầu vào); Moore ghi trong trạng thái (chỉ phụ thuộc trạng thái) *(s28)*.
4. **Dùng `HAL_Delay()` trong hiện thực FSM:** Gây chặn CPU, làm hỏng tính đáp ứng thời gian thực của các tác vụ khác *(s32–s33)*.
5. **Bỏ *hysteresis* trong bộ điều khiển ngưỡng:** Đặt cả hai ngưỡng bằng 20 °C khiến thiết bị bật/tắt liên tục quanh 20 °C do nhiễu cảm biến, gây hao mòn cơ khí *(s29, s36)*.
6. **Quên thiết kế *bootloader* từ đầu cho OTA:** Không thể bổ sung OTA sau khi đã triển khai nếu kiến trúc bộ nhớ ban đầu chưa có bootloader *(s22)*.

---

## 6. Tóm tắt công thức & Quy tắc nhớ nhanh

- **Ohm (ví dụ LED):** $R = (V_s - V_{\text{LED}}) / I$ *(s25)*
- **LTI:** $\text{Linear} + \text{Time-Invariant}$ *(s26)*
- **Sai số phản hồi:** $e = r - y$ *(s27)*
- **FSM 5 phần tử:** $\text{FSM} = (\text{States}, \text{Inputs}, \text{Outputs}, \text{update}, \text{initialState})$ *(s28)*
- **Phương trình FSM:** $(s(n+1), y(n)) = \text{update}(s(n), x(n))$ *(s28)*
- **Số trạng thái tối đa của tổ hợp đồng bộ:** $|\text{States}_C| = |\text{States}_A| \times |\text{States}_B|$ *(s31, s36)*
- **Công cụ thiết kế dựa trên mô hình *(s34)*:** Matlab/Simulink + Stateflow (Embedded Coder), UML State Machine Diagram (Enterprise Architect, PlantUML, Yakindu/itemis CREATE), Ptolemy II (UC Berkeley), hoặc draw.io / Mermaid / Excel cho đồ án CE224.

# Thông Báo Thay Đổi CE224 *(Dành Cho Bạn Đã Lỡ Học Bản Cũ)*

> **Tóm tắt 1 câu:** Sau khi giảng viên gửi **4 file `.docx`** (`CE224_On_tap.docx`, `CE224_De_tham_khao_A_B.docx`, `CE224_De_A.docx`, `CE224_De_B.docx`) và dặn **đề thi chỉ ra đúng trong 4 file này**, toàn bộ phần ôn **CE224** đã được cập nhật lại — **4 môn còn lại (`NT538`, `CE118`, `CE124`, `NT209`) KHÔNG thay đổi gì**.

## 1. Hình thức thi thay đổi ra sao?

| Tiêu chí | Bản cũ *(theo slide Tuần 0)* | Bản mới *(theo 4 file `.docx` của thầy)* |
| :--- | :--- | :--- |
| **Thời gian** | Theo slide cũ | **75 phút** |
| **Tài liệu** | Được dùng tài liệu giấy | **KHÔNG dùng tài liệu**, *được dùng máy tính cầm tay* |
| **Cấu trúc điểm** | 12 TN (6 đ) + 2 TL (4 đ) | **30 TN (7,5 đ, 0,25 đ/câu) + 1 TL (2,5 đ)** |
| **Dạng tự luận** | Thiết kế tổng quát | Đúng 1 khuôn: **a) Sơ đồ khối (1,0 đ) · b) Tính toán (1,0 đ) · c) Kiểm thử biên / chọn chu kỳ (0,5 đ)** |

---

## 2. Đối chiếu đầy đủ **tất cả 9 chương** bản slide cũ → bản mới

| Chương cũ | Phần **VẪN DÙNG ĐƯỢC** (giữ lại) | Phần **ĐÃ BỎ** (không còn trong 4 file `.docx` — bỏ qua!) |
| :--- | :--- | :--- |
| **Chương 1 cũ** *(Tổng quan, ADC/PWM, STM32)* | Sơ đồ khối `cảm biến → ADC → MCU → PWM/driver → tải`, dải áp, lượng tử hóa ADC (`q`, `code`), duty cycle PWM | Chi tiết board **STM32F407VET6**, cấu trúc đề thi cũ `12+2`, các mục hành chính slide |
| **Chương 2 cũ** *(Tổ chức HTN, IC, ROM/RAM)* | Flash *(không mất điện)* vs SRAM *(mất điện)*, khái niệm cơ bản I/O & PWM | Phân loại IC (`SSI/MSI/LSI/VLSI/ULSI`), đóng gói (`SIP/DIP/QFN`), chi tiết `PROM/EPROM/EEPROM`, Opto-isolator, Heisenbug, JTAG/SWD, Fault Injection, `Module/Component/Allocation` |
| **Chương 3 cũ** *(CPU, Cortex-M4, Pipeline, Cache)* | **Cache ánh xạ trực tiếp** (`block = ⌊addr/B⌋`, `line = block mod N`, `AMAT`), cục bộ thời gian/không gian, ý tưởng cơ bản **Pipeline** (`latency` vs `throughput`) | Tập thanh ghi `R0–R15`, `xPSR`, `PRIMASK/BASEPRI/CONTROL`, Thumb-2, Hardwired/Microprogrammed, hazard/forwarding/branch prediction chi tiết, ILP, **ART Accelerator**, NVIC/EXTI, tách bit `Tag/Index/Offset` |
| **Chương 4 cũ** *(Bus, Bộ nhớ, GPIO, UART, PWM)* | **UART 8N1 (`10 bit/byte`)**, đọc bit **GPIO**, **DMA double buffer**, chống dội nút nhấn, timer/PWM cơ bản | Bus **AHB/APB**, Memory Map chi tiết STM32, Linker script, thanh ghi `ODR`/`BSRR`, định luật Ohm hạn dòng LED |
| **Chương 5 cũ** *(DFG/CDFG, Thumb, MPU, WCET)* | Tư duy tìm **cận trên nhánh rẽ** (`phần chung + max nhánh`) | **DFG/CDFG**, biên dịch C → ARM Thumb, mô hình bộ nhớ C, **MPU**, **WCET / DWT**, bảng nguồn |
| **Chương 6 cũ** *(RTOS, FreeRTOS, RM/EDF)* | **Lịch tác vụ cơ bản** (thời gian đáp ứng `R`, deadline, tải CPU `U`, jitter), **semaphore đếm**, **thứ tự khóa tránh deadlock**, **ISR thoát nhanh**, **hàng đợi vs cờ đơn**, **race condition & `volatile`** | Cấu trúc **TCB**, API **FreeRTOS** (`xTaskCreate`, `xQueueSend`...), định thời **RM / EDF** (cận Liu–Layland $n(2^{1/n}-1)$), Priority Inversion chi tiết |
| **Chương 7 cũ** *(Đa vi xử lý)* | Ý tưởng **song song đa lõi** đơn giản (`t_tuần tự + t_song song / p`, hoặc `max(nhánh1, nhánh2) + ghép`) | **Định luật Amdahl**, kiến trúc **UMA/NUMA/Crossbar/Omega**, Spinlock, giao thức **MESI**, thuật toán lập lịch **Hu & Richard** |
| **Chương 8 cũ** *(Mạng & giao tiếp nhúng)* | **UART 8N1**, **SPI** (`8 clock/B`, full-duplex, `CS`, `CPOL/CPHA`), **I2C** (`9 clock/B`, `ACK/NACK`, `mux`), **half-duplex / full-duplex**, phân xử bus độc quyền, **CRC**, **framing/thoát ký tự**, **Gateway** (nối tiếp → IP) | Mô hình **OSI** 7 tầng, **CAN bus** (bit stuffing/arbitration), **Ethernet**, chi tiết giao thức không dây (BLE/Zigbee/LoRa...) |
| **Chương 9 cũ** *(Design flow & FSM)* | **FSM** (trạng thái, cung chuyển, hành động, sự kiện không hợp lệ, ưu tiên sự kiện, chống dội, FSM vòng), **yêu cầu đo được**, kiểm thử biên | Quy trình **Design flow** chi tiết, **HW/SW co-design**, QA framework hình thức, bài toán đèn giao thông / điều nhiệt dài |

---

## 3. Những phần **MỚI** nổi bật so với bộ slide cũ *(cần học bù ngay)*

1. **Chuyên đề 3 *(mở rộng)*:** **Timer & phép trừ modulo qua tràn** `(count2 - count1) mod M` + **polling bỏ sót xung ngắn** → [Xem mục 3](ly_thuyet/01_tin_hieu_va_phan_cung.html#chuyen-de-3-timer-chu-ky-duty-va-tran-mo-rong)
2. **Chuyên đề 5–6:** **SPI** (`8 clock/B`, `CS`, `CPOL/CPHA`), **I2C** (`9 clock/B`, `ACK/NACK`, `mux`), **CRC**, **framing/thoát ký tự**, **cache–DMA invalidate**, **FSM**, **FIFO**, **ring buffer** → [Xem Nhóm 2](ly_thuyet/02_giao_tiep_va_fsm.html)
3. **Chuyên đề 7–9:** **Lịch tác vụ (`R`, deadline, `U < 100%` vẫn trễ, jitter)**, **semaphore đếm**, **thứ tự khóa tránh deadlock**, **ISR thoát nhanh**, **hàng đợi vs cờ đơn**, **race condition & `volatile`**, **pipeline (`Σ` vs `max`)** → [Xem Nhóm 3](ly_thuyet/03_thoi_gian_thuc_va_pipeline.html)
4. **Chuyên đề 10 *(mở rộng)*:** **Bộ đệm khi mất mạng** (`backlog`, `t_drain`), **Gateway**, **MQTT chống trùng**, dò mất gói → [Xem mục 10](ly_thuyet/04_iot_pin_va_kiem_thu.html#chuyen-de-10-bo-dem-khi-mang-gian-doan-mo-rong)
5. **Chuyên đề 11 *(mở rộng)*:** **Dòng trung bình & tuổi thọ pin** (`mA·s`, `I_avg`, `mAh / I_avg`) → [Xem mục 11](ly_thuyet/04_iot_pin_va_kiem_thu.html#chuyen-de-11-dong-trung-binh-pin-va-chu-ky-hoat-dong-mo-rong)
6. **Chuyên đề 12:** **Kiểm thử & cận trễ `R_max ≤ D`**, **watchdog không kick trong ISR**, cô lập biến khi test/đo log, phục hồi mất điện, yêu cầu đo được → [Xem mục 12](ly_thuyet/04_iot_pin_va_kiem_thu.html#chuyen-de-12-thiet-ke-de-co-the-kiem-thu)
7. **Khuôn Tự luận 2,5 đ & cách vẽ sơ đồ khối** (Đề A gốc, Đề B gốc, Bài tích hợp băng tải) → [Xem hướng dẫn vẽ & mẫu](ly_thuyet/05_bai_tich_hop_va_tu_luan_mau.html#0-huong-dan-ve-so-do-khoi-tu-luan)

---

## 4. Lộ trình học lại nhanh nhất cho bạn đã học bản slide cũ (Chương 1–9)
1. Mở **[Slide tóm tắt nhanh (15 slide thuần lý thuyết + hình)](tom_tat_nhanh.html)** lướt 1 vòng (~3–5 phút).
2. Đọc kỹ **Nhóm 2, Nhóm 3, Nhóm 4** và **mục 0 (Hướng dẫn vẽ sơ đồ khối)**.
3. Làm thẳng **[★ Đề A gốc](de_thi/de_a_goc.html)** và **[★ Đề B gốc](de_thi/de_b_goc.html)** — bấm **Nộp bài** rồi bấm các nút **`📖 Ôn lại`** ở những câu sai để nhảy trúng mục cần vá!
4. *(Nếu vẫn muốn xem lại tài liệu slide cũ thì toàn bộ còn nguyên ở `ce224/_luu_tru_slide_cu/`.)*

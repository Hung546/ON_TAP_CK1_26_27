#!/usr/bin/env python3
"""Generate a pure-theory, diagram-paired, zero-contextless-numbers slide player for CE224."""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path("/home/hung/UIT/CK1/on_tap/ce224/tom_tat_nhanh.html")

# Pure theory slides: 1 core topic = 1 crisp diagram + 1 formula with legend + 3 short concept points + 1 trap
DECKS = [
    {
        "id": "nhom1",
        "label": "Phần 1 · Tín hiệu & Phần cứng",
        "slides": [
            {
                "kicker": "Chuyên đề 1 · Từ yêu cầu đến sơ đồ khối",
                "title": "Chọn đúng khối theo loại tín hiệu",
                "img": "hinh/docx_cd01_so_do_khoi.png",
                "formula": "Đầu vào  →  Điều hòa / ADC  →  MCU  →  PWM / Driver  →  Tải",
                "mnemonic": "Analog → ADC  ·  Mức 0/1 → GPIO  ·  Xung → Timer/Counter  ·  Bản tin → UART/SPI/I2C",
                "points": [
                    ("key", "Mục đích", "Trả lời 3 câu hỏi: <b>đo gì</b> → <b>quyết định gì</b> → <b>tác động ra sao</b>"),
                    ("rule", "Bảo vệ áp", "Dải điện áp cảm biến phải nằm <b>gọn trong dải ADC</b> của MCU"),
                    ("rule", "Tải công suất", "Tải áp/dòng cao phải <b>tách nguồn qua driver</b>, không nối thẳng chân MCU")
                ],
                "trap": "Dữ liệu cần giữ khi mất điện (cấu hình, mã ID) → lưu vào <b>Flash</b>, không lưu SRAM/Cache."
            },
            {
                "kicker": "Chuyên đề 2 · ADC & Dung lượng lưu",
                "title": "Đổi điện áp liên tục thành mã số",
                "img": "hinh/docx_cd02_adc.png",
                "formula": "q = Vref / 2ᴺ    ·    code = ⌊Vin / q⌋    ·    Dung lượng = số mẫu × byte/mẫu",
                "mnemonic": "q: bước lượng tử (V/mức) · Vref: áp tham chiếu · Vin: áp vào · N: số bit ADC (mã 0 → 2ᴺ−1)",
                "points": [
                    ("key", "Bản chất", "ADC chia dải điện áp <b>0 → Vref</b> thành <b>2ᴺ</b> mức đều nhau"),
                    ("rule", "Quy ước mã", "Làm đúng đề: <b>cắt phần nguyên</b> ⌊Vin/q⌋ khác với làm tròn gần nhất"),
                    ("rule", "Lưu trữ", "Cấp bộ nhớ theo <b>kích thước ô chứa</b> (mẫu 12-bit nằm ô 16-bit tính là <b>2 byte</b>)")
                ],
                "trap": "Muốn tính tổng dung lượng phải biết <b>tốc độ ghi (byte/s)</b> và <b>thời gian ghi (giây)</b>."
            },
            {
                "kicker": "Chuyên đề 3 · Timer, Chu kỳ & Tràn [MỞ RỘNG]",
                "title": "Đo chu kỳ, độ rộng xung & đếm vòng",
                "img": "hinh/docx_cd03_timer.png",
                "formula": "T = số nhịp × Ttick    ·    f = 1 / T    ·    D = Thigh / T    ·    nhịp = (sau − trước) mod M",
                "mnemonic": "T: chu kỳ · f: tần số · D: duty cycle · Thigh: tg mức cao · Ttick: tg 1 nhịp · M = 2ᴺ (số trạng thái)",
                "points": [
                    ("key", "Đo chu kỳ T", "Lấy khoảng cách giữa <b>hai cạnh lên liên tiếp</b>"),
                    ("key", "Đo độ rộng", "Lấy khoảng cách từ <b>cạnh lên đến cạnh xuống kế tiếp</b> (Thigh)"),
                    ("rule", "Chống sót xung", "Xung ngắn hơn chu kỳ đọc GPIO → bắt buộc dùng <b>bộ đếm/chụp cạnh phần cứng</b>")
                ],
                "trap": "Phép trừ modulo khi tràn chỉ đúng nếu khoảng đo <b>nhỏ hơn 1 vòng đếm đầy đủ</b>."
            },
            {
                "kicker": "Chuyên đề 4 · Cache ánh xạ trực tiếp",
                "title": "Khối bộ nhớ đi vào dòng cache nào?",
                "img": "hinh/docx_cd04_cache.png",
                "formula": "số khối = ⌊địa chỉ / B⌋    ·    dòng cache = số khối mod N    ·    AMAT = hit + miss_rate × penalty",
                "mnemonic": "B: kích thước 1 khối (byte) · N: số dòng cache · hit: tg trúng · penalty: tg phạt thêm khi trượt",
                "points": [
                    ("key", "2 tính cục bộ", "Dùng lại cùng địa chỉ = <b>thời gian</b>  ·  Đọc phần tử liền kề = <b>không gian</b>"),
                    ("rule", "Tránh nhầm", "<b>Dòng cache</b> là chỗ chứa; <b>khối bộ nhớ</b> là dữ liệu nạp vào chỗ chứa đó"),
                    ("rule", "Xung đột", "Hai khối khác nhau cùng <b>số khối mod N</b> sẽ thay thế lẫn nhau tại dòng đó")
                ],
                "trap": "Khi lần theo chuỗi truy cập, luôn ghi rõ <b>khối đang có trong dòng</b> trước khi kết luận HIT/MISS."
            }
        ]
    },
    {
        "id": "nhom2",
        "label": "Phần 2 · Giao tiếp & FSM",
        "slides": [
            {
                "kicker": "Chuyên đề 5 · Giao tiếp & Thời gian truyền",
                "title": "Phân biệt khung truyền UART · SPI · I2C",
                "img": "hinh/docx_cd05_giao_tiep.png",
                "formula": "t_truyền = tổng số bit trên dây / tốc độ (bit/s)    ·    Tỷ lệ hữu ích = payload / (payload + header)",
                "mnemonic": "UART 8N1 = 10 bit/byte   ·   SPI = 8 clock/byte   ·   I2C = 9 clock/byte",
                "points": [
                    ("key", "UART 8N1", "1 start + 8 data + 1 stop = <b>10 bit/byte</b> (không đồng bộ)"),
                    ("key", "SPI", "Song công toàn phần: truyền 2 chiều cùng lúc → <b>không nhân đôi clock</b> · mỗi slave cần <b>CS riêng</b> · chỉnh cạnh bằng <b>CPOL/CPHA</b>"),
                    ("key", "I2C", "Mỗi byte có thêm <b>bit ACK/NACK</b> ở xung thứ 9 · trùng địa chỉ cố định thì tách bằng <b>I2C mux</b>")
                ],
                "trap": "Đọc kỹ đơn vị tốc độ đề cho là <b>bit/s</b> hay <b>byte/s</b> trước khi nhân 10 bit/byte!"
            },
            {
                "kicker": "Chuyên đề 5 (tt) · An toàn khung & DMA",
                "title": "Khung tin, CRC & bộ đệm đôi DMA",
                "img": "hinh/docx_cd05_giao_tiep.png",
                "formula": "DMA ghi vùng A  ||  CPU đọc vùng B   →   Đổi vai khi hoàn tất",
                "mnemonic": "Bán song công = 2 chiều luân phiên  ·  Toàn song công = 2 chiều đồng thời",
                "points": [
                    ("rule", "Tách khung", "Nghe giữa luồng byte → dùng <b>dấu đầu khung có thoát ký tự</b> (escape)"),
                    ("key", "Kiểm tra CRC", "Phát hiện khung sai toàn vẹn — <b>không</b> mã hóa và <b>không</b> tự sửa/chỉ bit lỗi"),
                    ("rule", "DMA + Cache", "DMA vừa ghi xong vào RAM → <b>vô hiệu hóa (invalidate)</b> dòng cache cũ trước khi CPU đọc")
                ],
                "trap": "Không để CPU đọc/xóa đúng vùng nhớ mà DMA đang ghi dở — phải tách 2 vùng đệm đổi vai."
            },
            {
                "kicker": "Chuyên đề 6 · Máy trạng thái (FSM) & Bộ đệm",
                "title": "Hệ thống cần ghi nhớ lịch sử",
                "img": "hinh/docx_cd06_fsm.png",
                "formula": "trạng thái kế = δ(trạng thái hiện tại, sự kiện)    ·    chỉ số vòng = (hiện tại + bước) mod M",
                "mnemonic": "δ: quy tắc chuyển trạng thái · M: số ô/trạng thái trong vòng · k: số bước/xung tiến thêm",
                "points": [
                    ("key", "Cấu tạo FSM", "Phải rõ: <b>trạng thái đầu</b> · <b>cung chuyển</b> · <b>hành động</b> · <b>quy ước sự kiện lạ</b>"),
                    ("rule", "Chống dội nút", "Lọc dội (chờ ổn định giữa <i>thời gian dội</i> và <i>thời gian giữ</i>) rồi mới phát 1 sự kiện"),
                    ("key", "Hàng đợi FIFO", "Vào trước ra trước (giữ đúng thứ tự) · <b>Ring buffer</b> quay vòng theo phép <b>mod M</b>")
                ],
                "trap": "Khi 2 sự kiện đến đồng thời, xử lý theo <b>quy tắc ưu tiên</b> đã nêu; sự kiện không có cung → giữ nguyên."
            }
        ]
    },
    {
        "id": "nhom3",
        "label": "Phần 3 · Thời gian thực & Pipeline",
        "slides": [
            {
                "kicker": "Chuyên đề 7 · Lịch tác vụ, Đáp ứng & Hạn",
                "title": "Đáp ứng gồm cả CHẠY lẫn CHỜ",
                "img": "hinh/docx_cd07_lich_tac_vu.png",
                "formula": "R = kết thúc − phát hành    ·    deadline_abs = phát hành + D    ·    U = Σ(Ci / Ti)",
                "mnemonic": "R: tg đáp ứng · Ci: tg chạy · Ti: chu kỳ · D: hạn tương đối · U: tải CPU · Jitter: độ lệch max",
                "points": [
                    ("key", "Quan trọng", "Trên <b>1 lõi</b>, ngắt chỉ đổi thứ tự dùng CPU — tác vụ ưu tiên cao chiếm CPU làm tác vụ thấp chờ"),
                    ("rule", "Kiểm tra hạn", "<b>Tải CPU U &lt; 100% KHÔNG đảm bảo đúng hạn</b> — phải vẽ trục thời gian kiểm tra"),
                    ("rule", "Đồng bộ khóa", "Quản lý <i>k</i> bộ đệm rảnh → <b>Semaphore đếm = k</b> · Tránh deadlock → mọi task lấy khóa <b>cùng thứ tự</b>")
                ],
                "trap": "<b>Thời gian thực cứng:</b> chỉ cần <b>1 lần vượt hạn</b> là không đạt, dù thời gian trung bình nhỏ."
            },
            {
                "kicker": "Chuyên đề 8 · Ngắt (ISR) & Dữ liệu chia sẻ",
                "title": "ISR thoát nhanh — Bảo vệ dữ liệu chung",
                "img": "hinh/docx_cd08_isr_queue.png",
                "formula": "cập nhật dùng chung (đọc → sửa → ghi)  =  PHẢI dùng Mutex hoặc thao tác nguyên tử",
                "mnemonic": "Cờ đơn: chỉ biết CÓ ≥ 1 sự kiện  ·  Hàng đợi (Queue): giữ ĐỦ số lượng, thứ tự & dấu thời gian",
                "points": [
                    ("key", "Nguyên tắc ISR", "Chỉ xác nhận ngắt, lưu tối thiểu rồi <b>báo cho task</b> xử lý nặng (không phân tích gói/in log)"),
                    ("warn", "Race condition", "Hai tác vụ cùng đọc trước khi ghi sẽ <b>ghi đè và làm mất 1 lần cập nhật</b>"),
                    ("rule", "Cặp dữ liệu", "Cần đọc/ghi nhất quán nhiều biến (vd <i>x, y</i>) → bảo vệ <b>cùng một khóa</b>")
                ],
                "trap": "Từ khóa <b>volatile KHÔNG</b> làm chuỗi đọc–sửa–ghi trở nên nguyên tử!"
            },
            {
                "kicker": "Chuyên đề 9 · Độ trễ & Thông lượng (Pipeline)",
                "title": "Tách riêng độ trễ mẫu đầu và nhịp ra",
                "img": "hinh/docx_cd09_pipeline.png",
                "formula": "độ trễ mẫu đầu = Σ(từng tầng)    ·    nhịp đầu ra ≈ max(từng tầng)",
                "mnemonic": "K mẫu hoàn tất = độ trễ mẫu đầu + (K − 1) × nhịp đầu ra",
                "points": [
                    ("key", "Độ trễ (Latency)", "Thời gian <b>1 mẫu</b> đi xuyên từ tầng đầu tiên đến tầng cuối cùng"),
                    ("key", "Thông lượng", "Khi đường ống đã đầy, <b>tầng chậm nhất</b> quyết định khoảng cách giữa 2 kết quả"),
                    ("rule", "Đa lõi", "Phần tuần tự giữ nguyên; phần độc lập chia cho các lõi (chờ phần lâu nhất trước khi ghép)")
                ],
                "trap": "Trên <b>1 lõi dùng chung tài nguyên</b>, không được giả định các tầng chồng lấp song song."
            }
        ]
    },
    {
        "id": "nhom4",
        "label": "Phần 4 · IoT, Pin & Kiểm thử",
        "slides": [
            {
                "kicker": "Chuyên đề 10 · Bộ đệm khi mất mạng [MỞ RỘNG]",
                "title": "Tồn đọng khi mất — Xả ròng khi có lại",
                "img": "hinh/docx_cd10_buffer.png",
                "formula": "tồn cuối = tồn đầu + sinh mới − đã gửi    ·    t_xả = tồn / (tốc độ gửi − tốc độ sinh)",
                "mnemonic": "Khi mạng có lại, dữ liệu MỚI vẫn tiếp tục sinh → phải trừ tốc độ sinh ra!",
                "points": [
                    ("key", "Điều kiện vơi", "Tốc độ gửi thành công phải <b>lớn hơn tốc độ sinh</b> thì bộ đệm mới tự cạn"),
                    ("rule", "Kết nối IP", "Cảm biến nối tiếp cục bộ gửi lên mạng IP thông qua <b>Gateway</b>"),
                    ("rule", "Chống trùng/mất", "Chống ghi trùng khi gửi lại bằng <b>ID + số thứ tự</b> · dò mất gói bằng khe hở số thứ tự")
                ],
                "trap": "Nếu <b>tốc độ gửi ≤ tốc độ sinh</b> thì backlog không bao giờ tự vơi!"
            },
            {
                "kicker": "Chuyên đề 11 · Dòng trung bình & Pin [MỞ RỘNG]",
                "title": "Cộng điện lượng theo thời gian từng chế độ",
                "img": "hinh/docx_cd11_pin.png",
                "formula": "Iavg = Σ(Ii × ti) / Σti    ·    tuổi thọ pin lý tưởng (giờ) = dung lượng (mAh) / Iavg (mA)",
                "mnemonic": "Ii: dòng ở chế độ i (mA) · ti: tg ở chế độ i (s) · Iavg: dòng trung bình (mA) · mAh: dung lượng pin",
                "points": [
                    ("key", "Cách tính đúng", "Lấy <b>dòng × thời gian</b> của từng trạng thái (đo, gửi, ngủ) cộng lại rồi chia tổng chu kỳ"),
                    ("rule", "Ưu tiên tối ưu", "Tác động vào chế độ chiếm <b>điện lượng lớn nhất</b> (thường là lúc phát/gửi) hiệu quả hơn"),
                    ("warn", "Thực tế vs lý tưởng", "Pin thật còn bị giảm do hiệu suất chuyển đổi nguồn và dung lượng dùng được")
                ],
                "trap": "Không lấy trung bình cộng đều các mức dòng — bắt buộc phải nhân trọng số thời gian."
            },
            {
                "kicker": "Chuyên đề 12 · Thiết kế để kiểm thử",
                "title": "Yêu cầu đo được & Cận trễ xấu nhất",
                "img": "hinh/docx_cd12_kiem_thu.png",
                "formula": "R_max ≈ T_sample × N_mẫu + T_xử_lý + T_đầu_ra   ≤   D",
                "mnemonic": "R_max: trễ xấu nhất · T_sample: chu kỳ đọc · N_mẫu: số mẫu xác nhận · D: hạn chót yêu cầu",
                "points": [
                    ("key", "Thử cận trễ", "Đặt sự kiện đến <b>ngay sát sau lần đọc vừa xong</b> để lộ thời gian chờ xấu nhất"),
                    ("rule", "Cô lập biến", "So sánh 2 bản firmware hoặc đo overhead log → <b>giữ nguyên bo mạch, tải và đầu vào</b>"),
                    ("warn", "Độ tin cậy", "Mất điện giữa chừng khi lưu cấu hình → phải khởi động lại với <b>bản cũ hoặc mới hợp lệ</b>")
                ],
                "trap": "Không làm mới (kick) <b>watchdog bên trong ISR định kỳ</b> vì luồng chính treo vẫn có thể bị bỏ sót!"
            }
        ]
    },
    {
        "id": "tuluan",
        "label": "Phần 5 · Vẽ sơ đồ tự luận",
        "slides": [
            {
                "kicker": "Tự luận mẫu A · 2,5 điểm (Sơ đồ 1,0 đ)",
                "title": "Mẫu 1: Bộ đệm FIFO khi bộ nhớ bận",
                "img": "hinh/docx_de_a_fifo.png",
                "formula": "Cảm biến  →  (SPI / ADC)  →  MCU  →  FIFO (trong RAM)  →  Bộ ghi  →  Thẻ nhớ / Flash",
                "mnemonic": "Ý a) Sơ đồ khối 1,0 đ   ·   Ý b) Tính toán 1,0 đ   ·   Ý c) 2 ca thử sát biên 0,5 đ",
                "points": [
                    ("key", "Vị trí FIFO", "Phải vẽ <b>FIFO nằm trong RAM</b>, đứng <b>sau MCU</b> và <b>trước bộ ghi/thẻ nhớ</b>"),
                    ("rule", "Chú thích ngắn", "Ghi rõ: khi thẻ bận MCU vẫn nhận mẫu vào FIFO; khi rảnh bộ ghi rút từ FIFO ra thẻ"),
                    ("rule", "2 ca thử biên", "Luôn thử 2 mốc: <b>đúng sức chứa (N)</b> chưa mất mẫu, và <b>vượt 1 mẫu (N+1)</b> xử lý tràn")
                ],
                "trap": "Quên ghi chữ <b>\"trong RAM\"</b> hoặc thiếu tên giao tiếp (SPI/ADC) rất dễ bị trừ 0,25 đ."
            },
            {
                "kicker": "Tự luận mẫu B · 2,5 điểm (Sơ đồ 1,0 đ)",
                "title": "Mẫu 2: Đếm xung phần cứng & gửi định kỳ",
                "img": "hinh/docx_de_b_counter_uart.png",
                "formula": "Đầu dò xung  →  Counter phần cứng (trong MCU)  →  UART 8N1  →  Bảng hiển thị",
                "mnemonic": "Timer điều khiển thời điểm chụp từ BÊN CẠNH — KHÔNG đặt nối tiếp trên đường xung!",
                "points": [
                    ("key", "Đặt Timer đúng", "Vẽ khối <b>Timer (chu kỳ T)</b> từ dưới trỏ lên MCU để kích hoạt đọc/xóa nguyên tử"),
                    ("rule", "Điều kiện đạt", "Phải kiểm <b>2 bất đẳng thức</b>: <i>chờ + truyền ≤ deadline</i> VÀ <i>chu kỳ T ≥ thời gian truyền</i>"),
                    ("rule", "Khi vẽ bài thi", "Vẽ ô chữ nhật + mũi tên 1 chiều + ghi rõ <b>tên giao tiếp</b> & <b>nơi đặt khối</b>")
                ],
                "trap": "Đặt <b>Timer nối tiếp</b> trên đường xung đầu dò vào MCU là lỗi mất điểm nặng nhất ở dạng này!"
            }
        ]
    }
]

HTML = r"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CE224 — Slide Tóm Tắt Lý Thuyết Trọng Tâm</title>
  <script>
    (function(){
      var t = localStorage.getItem('ck1_theme') || 'dark';
      document.documentElement.setAttribute('data-theme', t);
    })();
  </script>
  <style>
    :root {
      --bg: #f6f8fb; --card: #ffffff; --surface: #f1f5f9;
      --text: #0f172a; --muted: #475569; --border: #cbd5e1;
      --primary: #2563eb; --primary-soft: #eff6ff;
      --formula-bg: #eff6ff; --formula-fg: #1e3a8a;
      --mem-bg: #ecfdf5; --mem-fg: #065f46; --mem-bd: #10b981;
      --trap-bg: #fef3c7; --trap-fg: #92400e; --trap-bd: #f59e0b;
      --tag-key-bg: #dbeafe; --tag-key-fg: #1d4ed8;
      --tag-rule-bg: #ede9fe; --tag-rule-fg: #6d28d9;
      --tag-warn-bg: #fee2e2; --tag-warn-fg: #b91c1c;
      --shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
    }
    html[data-theme="dark"] {
      --bg: #0b1220; --card: #162033; --surface: #1e293b;
      --text: #f1f5f9; --muted: #94a3b8; --border: #334155;
      --primary: #60a5fa; --primary-soft: rgba(59,130,246,0.16);
      --formula-bg: rgba(37,99,235,0.2); --formula-fg: #dbeafe;
      --mem-bg: rgba(16,185,129,0.14); --mem-fg: #a7f3d0; --mem-bd: #10b981;
      --trap-bg: rgba(245,158,11,0.14); --trap-fg: #fde68a; --trap-bd: #f59e0b;
      --tag-key-bg: rgba(59,130,246,0.22); --tag-key-fg: #93c5fd;
      --tag-rule-bg: rgba(168,85,247,0.22); --tag-rule-fg: #d8b4fe;
      --tag-warn-bg: rgba(239,68,68,0.22); --tag-warn-fg: #fca5a5;
      --shadow: 0 12px 36px rgba(0, 0, 0, 0.45);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: system-ui, "Noto Sans", "Segoe UI", Roboto, "DejaVu Sans", "Liberation Sans", Arial, sans-serif;
      background: var(--bg); color: var(--text); min-height: 100vh;
      display: flex; flex-direction: column;
    }
    .topbar {
      display: flex; justify-content: space-between; align-items: center; gap: 12px;
      padding: 12px 20px; border-bottom: 1px solid var(--border); background: var(--card); flex-wrap: wrap;
    }
    .topbar a { color: var(--primary); text-decoration: none; font-weight: 600; font-size: 0.92rem; }
    button, select {
      border: 1px solid var(--border); background: var(--surface); color: var(--text);
      padding: 7px 13px; border-radius: 10px; cursor: pointer; font-size: 0.85rem; font-weight: 600;
      font-family: inherit;
    }
    button:hover { border-color: var(--primary); color: var(--primary); }
    button.primary { background: var(--primary); color: #0b1220; border-color: var(--primary); }
    html:not([data-theme="dark"]) button.primary { color: #fff; }
    .wrap { max-width: 1020px; width: 100%; margin: 18px auto 36px; padding: 0 16px; flex: 1; display: flex; flex-direction: column; gap: 14px; }
    .tabs { display: flex; gap: 8px; flex-wrap: wrap; }
    .tab {
      border: 1px solid var(--border); background: var(--card); color: var(--muted);
      padding: 8px 14px; border-radius: 10px; font-size: 0.84rem; font-weight: 600; cursor: pointer;
    }
    .tab.active { background: var(--primary-soft); color: var(--primary); border-color: var(--primary); }
    .stage {
      background: var(--card); border: 1px solid var(--border); border-radius: 18px;
      padding: 26px 30px; box-shadow: var(--shadow); min-height: 460px;
      display: flex; flex-direction: column; justify-content: space-between; position: relative; overflow: hidden;
    }
    .timeline { position: absolute; top: 0; left: 0; right: 0; height: 4px; background: var(--surface); }
    .timeline-fill { height: 100%; width: 0%; background: var(--primary); transition: width 0.1s linear; }
    .slide-anim { animation: slideIn 0.28s ease; }
    @keyframes slideIn {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }
    .kicker { font-size: 0.8rem; font-weight: 700; color: var(--primary); letter-spacing: 0.03em; text-transform: uppercase; margin-bottom: 6px; }
    .slide-title { font-size: 1.65rem; font-weight: 800; margin: 0 0 14px; line-height: 1.25; }
    .formula-box {
      background: var(--formula-bg); color: var(--formula-fg); border: 1px solid var(--primary);
      border-radius: 12px; padding: 13px 18px;
      font-family: system-ui, "Noto Sans", "Segoe UI", Roboto, "DejaVu Sans", "Liberation Sans", Arial, sans-serif;
      font-size: 1.05rem; font-weight: 700; text-align: center; margin-bottom: 9px;
      overflow-x: auto;
    }
    .mem-box {
      background: var(--mem-bg); color: var(--mem-fg); border: 1px dashed var(--mem-bd);
      border-radius: 10px; padding: 7px 14px; font-size: 0.89rem; font-weight: 600;
      text-align: center; margin-bottom: 18px;
    }
    .slide-body { display: grid; grid-template-columns: 1.08fr 1.02fr; gap: 18px; align-items: center; }
    .points { list-style: none; padding: 0; margin: 0; display: grid; gap: 11px; font-size: 0.99rem; line-height: 1.5; }
    .points li {
      padding: 11px 14px; border-radius: 11px; background: var(--surface);
      display: flex; align-items: flex-start; gap: 10px;
      opacity: 0; transform: translateX(-8px); animation: popIn 0.28s ease forwards;
      border: 1px solid var(--border);
    }
    @keyframes popIn { to { opacity: 1; transform: translateX(0); } }
    .pt-tag {
      flex-shrink: 0; font-size: 0.72rem; font-weight: 800; padding: 3px 8px;
      border-radius: 7px; text-transform: uppercase; letter-spacing: 0.02em; margin-top: 2px;
      white-space: nowrap;
    }
    .pt-tag.key { background: var(--tag-key-bg); color: var(--tag-key-fg); }
    .pt-tag.rule { background: var(--tag-rule-bg); color: var(--tag-rule-fg); }
    .pt-tag.warn { background: var(--tag-warn-bg); color: var(--tag-warn-fg); }
    .pt-text { flex: 1; }
    .img-wrap { display: flex; flex-direction: column; align-items: center; gap: 6px; }
    .slide-img {
      width: 100%; max-height: 260px; object-fit: contain;
      background: #f8fafc; border-radius: 12px; padding: 10px; border: 1px solid var(--border);
      cursor: zoom-in; transition: box-shadow 0.15s, transform 0.15s;
    }
    .slide-img:hover { box-shadow: 0 6px 20px rgba(59, 130, 246, 0.35); transform: scale(1.015); }
    html[data-theme="dark"] .slide-img { filter: brightness(0.92); }
    .img-hint { font-size: 0.76rem; color: var(--muted); }
    .trap-box {
      margin-top: 18px; padding: 11px 15px; border-radius: 10px;
      background: var(--trap-bg); color: var(--trap-fg); border-left: 4px solid var(--trap-bd);
      font-size: 0.94rem;
    }
    .player-bar {
      display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap;
      background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 12px 16px;
    }
    .ctrl-group { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
    .dots { display: flex; gap: 6px; align-items: center; }
    .dot { width: 10px; height: 10px; border-radius: 999px; background: var(--border); cursor: pointer; border: none; padding: 0; }
    .dot.active { width: 26px; background: var(--primary); }
    .counter { font-size: 0.86rem; color: var(--muted); font-weight: 700; min-width: 58px; text-align: center; }
    .hint { font-size: 0.8rem; color: var(--muted); text-align: center; }
    .lightbox {
      display: none; position: fixed; inset: 0; z-index: 9999;
      background: rgba(2, 6, 23, 0.9); backdrop-filter: blur(4px);
      align-items: center; justify-content: center; padding: 20px; cursor: zoom-out;
    }
    .lightbox.open { display: flex; }
    .lightbox img {
      max-width: 95vw; max-height: 90vh; background: #f8fafc;
      padding: 12px; border-radius: 12px; box-shadow: 0 20px 60px rgba(0,0,0,0.6); cursor: default;
    }
    .lightbox-close {
      position: fixed; top: 16px; right: 20px; background: rgba(30,41,59,0.92); color: #f8fafc;
      border: 1px solid #475569; width: 40px; height: 40px; border-radius: 10px;
      font-size: 1.25rem; cursor: pointer; display: flex; align-items: center; justify-content: center;
    }
    .lightbox-close:hover { border-color: #60a5fa; color: #60a5fa; }
    @media (max-width: 820px) {
      .slide-body { grid-template-columns: 1fr; }
      .stage { padding: 20px 18px; }
      .slide-title { font-size: 1.32rem; }
    }
  </style>
</head>
<body>
  <nav class="topbar">
    <a href="../index.html">← Trang tổng hợp môn học</a>
    <button id="themeToggle" type="button">☀ Sáng</button>
  </nav>

  <div class="wrap">
    <div class="tabs" id="tabs"></div>

    <div class="stage">
      <div class="timeline"><div class="timeline-fill" id="timelineFill"></div></div>
      <div id="slideRoot" class="slide-anim"></div>
    </div>

    <div class="player-bar">
      <div class="ctrl-group">
        <button id="btnPrev" type="button">⏮ Trước</button>
        <button id="btnPlay" type="button" class="primary">▶ Tự chạy</button>
        <button id="btnNext" type="button">Tiếp ⏭</button>
        <span class="counter" id="counter">1 / 4</span>
      </div>
      <div class="dots" id="dots"></div>
      <div class="ctrl-group">
        <select id="speedSel" title="Thời gian mỗi slide">
          <option value="12000">Chậm (12s)</option>
          <option value="8000" selected>Vừa (8s)</option>
          <option value="5000">Nhanh (5s)</option>
        </select>
      </div>
    </div>

    <div class="hint">Phím tắt: <b>Space</b> (Tự chạy / Dừng) · <b>← / →</b> (Chuyển slide) · <b>Bấm vào hình</b> để phóng to · <b>Esc</b> đóng hình.</div>
  </div>

  <div id="lightbox" class="lightbox" role="dialog" aria-modal="true">
    <button id="lightboxClose" class="lightbox-close" type="button" title="Đóng (Esc)">✕</button>
    <img id="lightboxImg" src="" alt="" />
  </div>

  <script>
    const DECKS = __DECKS_JSON__;
    let deckIdx = 0;
    let slideIdx = 0;
    let playing = false;
    let tickTimer = null;
    let elapsed = 0;
    let duration = 8000;

    const tabsEl = document.getElementById('tabs');
    const slideRoot = document.getElementById('slideRoot');
    const dotsEl = document.getElementById('dots');
    const counterEl = document.getElementById('counter');
    const timelineFill = document.getElementById('timelineFill');
    const btnPlay = document.getElementById('btnPlay');
    const speedSel = document.getElementById('speedSel');
    const lightbox = document.getElementById('lightbox');
    const lightboxImg = document.getElementById('lightboxImg');
    const lightboxClose = document.getElementById('lightboxClose');

    function openLightbox(src, alt) {
      lightboxImg.src = src;
      lightboxImg.alt = alt || '';
      lightbox.classList.add('open');
      if (playing) { playing = false; syncPlay(); }
    }
    function closeLightbox() { lightbox.classList.remove('open'); }
    lightboxClose.addEventListener('click', closeLightbox);
    lightbox.addEventListener('click', (e) => { if (e.target === lightbox) closeLightbox(); });

    function renderTabs() {
      tabsEl.innerHTML = DECKS.map((d, i) =>
        `<button class="tab ${i === deckIdx ? 'active' : ''}" data-i="${i}">${d.label}</button>`
      ).join('');
      tabsEl.querySelectorAll('.tab').forEach(btn => {
        btn.addEventListener('click', () => {
          deckIdx = Number(btn.dataset.i);
          slideIdx = 0;
          elapsed = 0;
          render();
        });
      });
    }

    function render() {
      const deck = DECKS[deckIdx];
      const s = deck.slides[slideIdx];
      renderTabs();

      const pointsHtml = s.points.map(([tagType, tagLabel, html], idx) =>
        `<li style="animation-delay:${idx * 0.1}s"><span class="pt-tag ${tagType}">${tagLabel}</span><span class="pt-text">${html}</span></li>`
      ).join('');

      slideRoot.classList.remove('slide-anim');
      void slideRoot.offsetWidth;
      slideRoot.classList.add('slide-anim');

      slideRoot.innerHTML = `
        <div class="kicker">${s.kicker}</div>
        <h1 class="slide-title">${s.title}</h1>
        <div class="formula-box">${s.formula}</div>
        <div class="mem-box">💡 <b>Ý nghĩa ký hiệu / mẹo nhớ:</b> ${s.mnemonic}</div>
        <div class="slide-body">
          <ul class="points">${pointsHtml}</ul>
          <div class="img-wrap">
            <img class="slide-img" id="activeSlideImg" src="${s.img}" alt="${s.title}" title="Bấm để phóng to" />
            <span class="img-hint">🔍 Bấm vào hình để xem to hơn</span>
          </div>
        </div>
        <div class="trap-box">⚠ <b>Bẫy hay gặp:</b> ${s.trap}</div>
      `;

      const activeImg = document.getElementById('activeSlideImg');
      if (activeImg) activeImg.addEventListener('click', () => openLightbox(activeImg.src, activeImg.alt));

      counterEl.textContent = `${slideIdx + 1} / ${deck.slides.length}`;
      dotsEl.innerHTML = deck.slides.map((_, i) =>
        `<button class="dot ${i === slideIdx ? 'active' : ''}" data-i="${i}" title="Slide ${i + 1}"></button>`
      ).join('');
      dotsEl.querySelectorAll('.dot').forEach(d => {
        d.addEventListener('click', () => {
          slideIdx = Number(d.dataset.i);
          elapsed = 0;
          render();
        });
      });
      timelineFill.style.width = `${(elapsed / duration) * 100}%`;
    }

    function goNext() {
      const deck = DECKS[deckIdx];
      if (slideIdx < deck.slides.length - 1) slideIdx++;
      else if (deckIdx < DECKS.length - 1) { deckIdx++; slideIdx = 0; }
      else { playing = false; syncPlay(); elapsed = duration; timelineFill.style.width = '100%'; return; }
      elapsed = 0;
      render();
    }

    function goPrev() {
      if (slideIdx > 0) slideIdx--;
      else if (deckIdx > 0) { deckIdx--; slideIdx = DECKS[deckIdx].slides.length - 1; }
      elapsed = 0;
      render();
    }

    function syncPlay() {
      btnPlay.textContent = playing ? '⏸ Tạm dừng' : '▶ Tự chạy';
      clearInterval(tickTimer);
      if (playing) {
        tickTimer = setInterval(() => {
          elapsed += 100;
          timelineFill.style.width = `${Math.min(100, (elapsed / duration) * 100)}%`;
          if (elapsed >= duration) goNext();
        }, 100);
      }
    }

    document.getElementById('btnNext').addEventListener('click', goNext);
    document.getElementById('btnPrev').addEventListener('click', goPrev);
    btnPlay.addEventListener('click', () => {
      if (elapsed >= duration) elapsed = 0;
      playing = !playing;
      syncPlay();
    });
    speedSel.addEventListener('change', () => {
      duration = Number(speedSel.value);
      elapsed = 0;
      timelineFill.style.width = '0%';
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') { closeLightbox(); return; }
      if (lightbox.classList.contains('open')) return;
      if (e.code === 'Space') { e.preventDefault(); playing = !playing; syncPlay(); }
      else if (e.code === 'ArrowRight') goNext();
      else if (e.code === 'ArrowLeft') goPrev();
    });

    (function(){
      var btn = document.getElementById('themeToggle');
      function sync(){ btn.textContent = document.documentElement.getAttribute('data-theme') === 'dark' ? '☀ Sáng' : '🌙 Tối'; }
      sync();
      btn.addEventListener('click', function(){
        var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', next);
        localStorage.setItem('ck1_theme', next);
        sync();
      });
    })();

    render();
  </script>
</body>
</html>
"""

OUT.write_text(HTML.replace("__DECKS_JSON__", json.dumps(DECKS, ensure_ascii=False)), encoding="utf-8")
total_slides = sum(len(d["slides"]) for d in DECKS)
print(f"✔ Built pure-theory CE224 player: {OUT} ({len(DECKS)} decks, {total_slides} slides, ALL with diagrams!)")

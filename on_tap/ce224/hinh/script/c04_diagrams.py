"""Generate diagrams and verify numerical examples for CE224 Chapter 4 (Week 4)."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np


OUT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "figure.facecolor": "white",
    "axes.facecolor": "#F8FAFC",
})


def plot_uart_pwm() -> None:
    """Create c04_uart_pwm.png with UART 8N1 frame and PWM duty cycles."""
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(11.5, 8.2), gridspec_kw={"height_ratios": [1.05, 1.38]}
    )
    fig.subplots_adjust(hspace=0.48, top=0.84, bottom=0.08, left=0.09, right=0.97)
    fig.suptitle(
        "Minh họa Khung truyền UART (8N1) và Điều chế độ rộng xung (PWM)",
        fontsize=14,
        fontweight="bold",
        color="#0F172A",
        y=0.96,
    )

    # --- Subplot 1: UART 8N1 for ASCII 'A' = 0x41 = 0b01000001 (LSB first) ---
    # Sequence: Idle(1), Idle(1), Start(0), D0..D7, Stop(1), Idle(1)
    char_val = ord("A")  # 0x41
    data_bits = [(char_val >> i) & 1 for i in range(8)]  # [1, 0, 0, 0, 0, 0, 1, 0]
    bits = [1, 1, 0] + data_bits + [1, 1]
    labels = ["Idle", "Idle", "Start\n(0)"] + [
        f"D{i}\n({b})" for i, b in enumerate(data_bits)
    ] + ["Stop\n(1)", "Idle"]
    colors = ["#CBD5E1", "#CBD5E1", "#FCA5A5"] + ["#93C5FD"] * 8 + ["#86EFAC", "#CBD5E1"]

    t_edges = np.arange(len(bits) + 1, dtype=float)
    # Draw shaded bit cells
    for i, (b, lbl, col) in enumerate(zip(bits, labels, colors)):
        ax1.axvspan(i, i + 1, color=col, alpha=0.28, zorder=0)
        ax1.axvline(i, color="#94A3B8", linestyle=":", linewidth=0.8, zorder=1)
        ax1.text(
            i + 0.5,
            1.28 if i not in (0, 1, 12) else 1.23,
            lbl,
            ha="center",
            va="bottom",
            fontsize=8.2,
            fontweight="bold" if i in (2, 11) else "normal",
            color="#1E293B",
        )
    ax1.axvline(len(bits), color="#94A3B8", linestyle=":", linewidth=0.8, zorder=1)

    # Step waveform
    x_wave = [0.0]
    y_wave = [float(bits[0])]
    for i, b in enumerate(bits):
        x_wave.extend([i + 1.0])
        y_wave.extend([float(b)])
        if i + 1 < len(bits) and bits[i + 1] != b:
            x_wave.extend([i + 1.0])
            y_wave.extend([float(bits[i + 1])])

    ax1.plot(x_wave, y_wave, color="#1D4ED8", linewidth=2.6, zorder=3)

    # Mark 1 bit duration (T_bit = 1 / baud)
    ax1.annotate(
        "",
        xy=(2, -0.22),
        xytext=(3, -0.22),
        arrowprops=dict(arrowstyle="<->", color="#DC2626", lw=1.6),
    )
    ax1.text(
        2.5,
        -0.30,
        r"$T_{\mathrm{bit}} = \frac{1}{\mathrm{baud}} \approx 8{,}68\ \mu\mathrm{s}$ (115200)",
        ha="center",
        va="top",
        fontsize=8.5,
        color="#B91C1C",
        fontweight="bold",
    )

    # Mark total 10-bit frame
    ax1.annotate(
        "",
        xy=(2, -0.52),
        xytext=(12, -0.52),
        arrowprops=dict(arrowstyle="<->", color="#0F766E", lw=1.6),
    )
    ax1.text(
        7.0,
        -0.59,
        r"1 khung 8N1 = 10 bit (1 Start + 8 Data LSB→MSB + 1 Stop) = $86{,}81\ \mu\mathrm{s}$",
        ha="center",
        va="top",
        fontsize=8.7,
        color="#0F766E",
        fontweight="bold",
    )

    ax1.set_title(
        "1. Khung truyền UART 8N1 – Ký tự 'A' (0x41 = 0b01000001, truyền LSB trước)",
        pad=14,
        loc="left",
        color="#0F172A",
    )
    ax1.set_xlim(0, len(bits))
    ax1.set_ylim(-0.78, 1.56)
    ax1.set_yticks([0, 1])
    ax1.set_yticklabels(["0 (LOW)\n0 V", "1 (HIGH)\n3,3 V"], fontsize=9)
    ax1.set_xticks([])
    for spine in ("top", "right", "bottom"):
        ax1.spines[spine].set_visible(False)

    # --- Subplot 2: PWM at 25%, 50%, 75% duty cycle (3 periods, T = 1 ms -> 1 kHz) ---
    t = np.linspace(0, 3.0, 3000, endpoint=False)
    duties = [
        (0.25, "#2563EB", 2.8, "Duty = 25%\nCCR=250\n$V_{\\mathrm{tb}} = 0{,}825\\,\\mathrm{V}$"),
        (0.50, "#059669", 1.4, "Duty = 50%\nCCR=500\n$V_{\\mathrm{tb}} = 1{,}650\\,\\mathrm{V}$"),
        (0.75, "#D97706", 0.0, "Duty = 75%\nCCR=750\n$V_{\\mathrm{tb}} = 2{,}475\\,\\mathrm{V}$"),
    ]
    amp = 0.85

    for period in range(4):
        ax2.axvline(period, color="#94A3B8", linestyle="--", linewidth=0.9, zorder=0)

    for d, col, y0, lbl in duties:
        wave = np.where((t % 1.0) < d, 1.0, 0.0)
        ax2.fill_between(t, y0, y0 + wave * amp, color=col, alpha=0.14, step="post")
        ax2.plot(t, y0 + wave * amp, color=col, linewidth=2.2, label=lbl)
        # Average voltage line
        v_avg = y0 + d * amp
        ax2.axhline(v_avg, color=col, linestyle=":", linewidth=1.3, alpha=0.9)
        ax2.text(
            -0.05,
            y0 + amp * 0.45,
            lbl,
            ha="right",
            va="center",
            fontsize=8.6,
            fontweight="bold",
            color=col,
        )
        # Annotate t_high in the first period
        ax2.annotate(
            "",
            xy=(0, y0 + amp + 0.12),
            xytext=(d, y0 + amp + 0.12),
            arrowprops=dict(arrowstyle="<->", color=col, lw=1.4),
        )
        ax2.text(
            d / 2,
            y0 + amp + 0.16,
            f"$t_{{\\mathrm{{cao}}}} = {d:.2f}T$",
            ha="center",
            va="bottom",
            fontsize=8.0,
            color=col,
        )

    # Mark period T on bottom
    ax2.annotate(
        "",
        xy=(1.0, -0.20),
        xytext=(2.0, -0.20),
        arrowprops=dict(arrowstyle="<->", color="#334155", lw=1.6),
    )
    ax2.text(
        1.5,
        -0.31,
        r"Chu kỳ $T = 1/f_{\mathrm{PWM}} = 1\,\mathrm{ms}$ (TIM3: $84\,\mathrm{MHz}$, PSC=83, ARR=999 $\Rightarrow f=1\,\mathrm{kHz}$)",
        ha="center",
        va="top",
        fontsize=8.8,
        color="#1E293B",
        fontweight="bold",
    )

    ax2.set_title(
        "2. Dạng sóng PWM ở tần số cố định 1 kHz (VDD = 3,3 V; đường chấm = điện áp trung bình)",
        pad=14,
        loc="left",
        color="#0F172A",
    )
    ax2.set_xlim(-0.02, 3.02)
    ax2.set_ylim(-0.56, 4.05)
    ax2.set_yticks([])
    ax2.set_xticks([0, 1, 2, 3])
    ax2.set_xticklabels(["0", "T (1 ms)", "2T (2 ms)", "3T (3 ms)"], fontsize=9)
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    out_path = OUT_DIR / "c04_uart_pwm.png"
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_path}")


def draw_box(ax, x, y, w, h, text, facecolor, edgecolor="#334155", fontsize=8.4, textcolor="#0F172A", bold=False, lw=1.2):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        color=textcolor,
        fontweight="bold" if bold else "normal",
    )


def plot_memory_map() -> None:
    """Create c04_memory_map.png showing STM32F407 4GB Memory Map, Flash/SRAM layout, and Hierarchy."""
    fig, ax = plt.subplots(figsize=(13.0, 7.8))
    ax.set_xlim(0, 13.0)
    ax.set_ylim(0, 8.2)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(
        6.5,
        7.85,
        "STM32F407VET6: Bản đồ bộ nhớ 4 GB (Memory Map), Bố trí Section và Phân cấp bộ nhớ",
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color="#0F172A",
    )

    # --- Column 1: 4 GB Memory Map (x=1.55 to 4.45) ---
    ax.text(3.0, 7.35, "A. Không gian địa chỉ 4 GB", ha="center", va="center", fontsize=11, fontweight="bold", color="#1E3A8A")
    ax.text(3.0, 7.08, "(Địa chỉ vật lý = địa chỉ luận lý, không MMU)", ha="center", va="center", fontsize=8.1, color="#475569")

    # (y_bottom, height, addr_low, label, color)
    regions = [
        (0.55, 0.72, "0x0000 0000", "Code / Alias (Vùng A)\nBOOT0–BOOT1 chọn Flash/Sys/SRAM", "#DBEAFE", "#1D4ED8"),
        (1.32, 0.72, "0x0800 0000", "Flash NOR nội – 512 KB\n.isr_vector, .text, .rodata, .data gốc", "#BFDBFE", "#1E40AF"),
        (2.09, 0.62, "0x1000 0000", "CCM RAM – 64 KB (Scratchpad)\nChỉ D-bus CPU, 0 WS, không DMA", "#E0E7FF", "#4338CA"),
        (2.76, 0.56, "0x1FFF 0000", "System Memory (Bootloader ROM)\nST nạp qua USART1 / USB DFU", "#F1F5F9", "#475569"),
        (3.37, 0.74, "0x2000 0000", "SRAM nội (Vùng B) – 128 KB\n112 KB + 16 KB (Bit-band: 0x2200 0000)", "#DCFCE7", "#15803D"),
        (4.16, 0.80, "0x4000 0000", "Peripheral (Vùng C – MMIO)\nAPB1 0x4000·APB2 0x4001·AHB1 0x4002\n(Bit-band alias: 0x4200 0000)", "#FEF3C7", "#B45309"),
        (5.01, 0.68, "0x6000 0000", "FSMC (Vùng D – Bộ nhớ ngoài)\nSRAM/NOR/LCD TFT 16-bit song song", "#FFEDD5", "#C2410C"),
        (5.74, 0.76, "0xE000 0000", "Private Peripheral Bus (Core)\nSysTick (0xE000E010), NVIC, SCB, DWT", "#FCE7F3", "#BE185D"),
    ]
    x_map = 1.60
    w_map = 3.25
    for y, h, addr, lbl, fc, ec in regions:
        draw_box(ax, x_map, y, w_map, h, lbl, facecolor=fc, edgecolor=ec, fontsize=8.0, bold=False, lw=1.35)
        ax.text(x_map - 0.12, y + 0.08, addr, ha="right", va="bottom", fontsize=7.6, color="#334155", family="monospace", fontweight="bold")
    ax.text(x_map - 0.12, 6.50, "0xFFFF FFFF", ha="right", va="bottom", fontsize=7.6, color="#334155", family="monospace", fontweight="bold")

    # --- Column 2: Linker Script Layout (Flash & SRAM detail) ---
    ax.text(7.0, 7.35, "B. Bố trí chương trình (Linker Script)", ha="center", va="center", fontsize=11, fontweight="bold", color="#1E3A8A")
    ax.text(7.0, 7.08, "(Reset_Handler chép .data và xóa .bss)", ha="center", va="center", fontsize=8.1, color="#475569")

    # Flash zoom box
    ax.text(7.0, 6.60, "Flash NOR (0x0800 0000, 512 KB)", ha="center", va="center", fontsize=9.2, fontweight="bold", color="#1E40AF")
    flash_secs = [
        (5.88, 0.50, ".isr_vector  [0]: MSP, [1]: Reset_Handler", "#93C5FD"),
        (5.32, 0.50, ".text  (mã lệnh máy, chạy XIP)", "#BFDBFE"),
        (4.82, 0.44, ".rodata  (hằng số const, chuỗi ký tự)", "#DBEAFE"),
        (4.28, 0.48, ".data (bản gốc – AT> FLASH, _sidata)", "#FDE68A"),
    ]
    for y, h, txt, col in flash_secs:
        draw_box(ax, 5.45, y, 3.10, h, txt, facecolor=col, edgecolor="#1E40AF", fontsize=8.0, lw=1.1)

    # SRAM zoom box
    ax.text(7.0, 3.68, "SRAM (0x2000 0000, 128 KB)", ha="center", va="center", fontsize=9.2, fontweight="bold", color="#15803D")
    sram_secs = [
        (2.88, 0.54, ".data  (bản làm việc, _sdata→_edata)", "#FDE68A"),
        (2.30, 0.52, ".bss  (toàn cục = 0, _sbss→_ebss)", "#BBF7D0"),
        (1.66, 0.58, "Heap  ↑  (malloc/free, mọc lên)", "#DCFCE7"),
        (1.16, 0.44, "Vùng trống (không gian an toàn)", "#F8FAFC"),
        (0.55, 0.55, "Stack  ↓  (biến cục bộ, mọc xuống)\n_estack = 0x2002 0000", "#A7F3D0"),
    ]
    for y, h, txt, col in sram_secs:
        draw_box(ax, 5.45, y, 3.10, h, txt, facecolor=col, edgecolor="#15803D", fontsize=8.0, lw=1.1)

    # Arrows connecting Column 1 -> Column 2
    ax.annotate("", xy=(5.42, 5.40), xytext=(4.88, 1.70), arrowprops=dict(arrowstyle="->", color="#1E40AF", lw=1.3, connectionstyle="arc3,rad=0.05", ls="--"))
    ax.annotate("", xy=(5.42, 2.55), xytext=(4.88, 3.74), arrowprops=dict(arrowstyle="->", color="#15803D", lw=1.3, connectionstyle="arc3,rad=0.04", ls="--"))

    # Copy arrow .data Flash -> .data SRAM
    ax.annotate(
        "",
        xy=(8.58, 3.15),
        xytext=(8.58, 4.52),
        arrowprops=dict(arrowstyle="->", color="#B45309", lw=1.8, connectionstyle="arc3,rad=-0.28"),
    )
    ax.text(8.86, 3.84, "Startup\nchép\n.data", ha="left", va="center", fontsize=7.5, color="#B45309", fontweight="bold")

    # --- Column 3: Memory Hierarchy Pyramid (x=9.55 to 12.90) ---
    ax.text(11.25, 7.35, "C. Phân cấp bộ nhớ nhúng", ha="center", va="center", fontsize=11, fontweight="bold", color="#1E3A8A")
    ax.text(11.25, 7.08, "(Tăng tốc độ ↑  |  Tăng dung lượng ↓)", ha="center", va="center", fontsize=8.1, color="#475569")

    levels = [
        ("Thanh ghi CPU (R0–R15)\nNhanh nhất (~1 cycle)", 1.90, "#FCA5A5", "#B91C1C"),
        ("CCM RAM 64 KB / ART Cache\n0 wait-state, dự đoán được", 2.25, "#FDBA74", "#C2410C"),
        ("SRAM nội 128 KB (112+16)\nKhả biến, không cần refresh", 2.55, "#FDE047", "#A16207"),
        ("Flash NOR nội 512 KB\nBất biến, XIP, 5 WS @168MHz", 2.82, "#86EFAC", "#15803D"),
        ("SPI NOR Flash 2 MB (W25Q16)\nFont, ảnh, log (qua SPI1)", 3.05, "#93C5FD", "#1D4ED8"),
        ("Thẻ micro-SD (GB, NAND)\nLưu trữ khối 512B (SDIO/FatFs)", 3.25, "#CBD5E1", "#334155"),
    ]
    y_top = 6.22
    step_h = 0.78
    gap = 0.14
    cx = 11.25
    for idx, (text, width, fc, ec) in enumerate(levels):
        yb = y_top - idx * (step_h + gap)
        draw_box(ax, cx - width / 2, yb, width, step_h, text, facecolor=fc, edgecolor=ec, fontsize=7.8, lw=1.25)

    # Bottom caption
    ax.text(
        11.25,
        0.72,
        "Lưu ý: Trên Cortex-M4, CCM = Scratchpad\n(phần mềm chủ động quản lý → WCET rõ ràng),\nưu tiên hơn Cache trong hệ thời gian thực.",
        ha="center",
        va="center",
        fontsize=7.7,
        color="#334155",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#F1F5F9", edgecolor="#94A3B8"),
    )

    out_path = OUT_DIR / "c04_memory_map.png"
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_path}")


def verify_examples() -> None:
    """Print Python verification for all Chapter 4 worked calculations."""
    print("\n=== VERIFY CALCULATIONS ===")
    # 1. Clock tree
    hclk = 168e6
    apb1 = hclk / 4
    apb2 = hclk / 2
    tim_apb1 = apb1 * 2
    tim_apb2 = apb2 * 2
    print(f"AHB={hclk/1e6:.0f} MHz | APB1={apb1/1e6:.0f} MHz (TIM={tim_apb1/1e6:.0f} MHz) | APB2={apb2/1e6:.0f} MHz (TIM={tim_apb2/1e6:.0f} MHz)")

    # 2. Ohm's law LED current limit (Slide 25: LM3S8962 3V, LED 2V, Imax 18 mA, R=100)
    vdd, vf, i_max = 3.0, 2.0, 0.018
    vr = vdd - vf
    r_min = vr / i_max
    r_use = 100.0
    i_use = vr / r_use
    p_r = vr * i_use
    p_led = vf * i_use
    p_total = p_r + p_led
    battery_mah = 200.0
    hours = battery_mah / (i_use * 1000)
    print(f"LED 3V: V_R={vr:.1f}V, R_min={r_min:.2f} Ohm, R=100 Ohm -> I={i_use*1000:.1f} mA, P_R={p_r*1000:.1f} mW, P_LED={p_led*1000:.1f} mW, P_tot={p_total*1000:.1f} mW, battery={hours:.1f} h")

    # Also STM32F407 3.3V check with LED 2.0V, I=10 mA
    vr_33 = 3.3 - 2.0
    r_33_10ma = vr_33 / 0.010
    r_33_max25 = vr_33 / 0.025
    print(f"LED 3.3V (Vf=2.0V): V_R={vr_33:.1f}V, R_min(25mA)={r_33_max25:.1f} Ohm, R(10mA)={r_33_10ma:.1f} Ohm")

    # 3. UART 8N1 timing
    for baud in (9600, 115200):
        t_bit_us = 1e6 / baud
        t_frame_us = 10 * t_bit_us
        n_bytes = 23  # len("CE224 STM32F407 ready\r\n")
        msg = "CE224 STM32F407 ready\r\n"
        t_msg_ms = len(msg) * t_frame_us / 1000.0
        print(f"UART {baud} 8N1: T_bit={t_bit_us:.2f} us, T_frame(10b)={t_frame_us:.2f} us, msg({len(msg)}B)={t_msg_ms:.3f} ms, throughput={baud/10:.0f} B/s")

    # 4. PWM TIM3 (84 MHz): 1 kHz & 20 kHz (Slide 31 & Exercise 5 Slide 38)
    for psc, arr, ccr in [(83, 999, 250), (83, 999, 800), (0, 4199, 2100), (3, 1049, 525), (41, 99, 25)]:
        f_cnt = tim_apb1 / (psc + 1)
        f_pwm = f_cnt / (arr + 1)
        duty = ccr / (arr + 1) * 100
        levels = arr + 1
        print(f"PWM PSC={psc}, ARR={arr}, CCR={ccr} -> f_cnt={f_cnt/1e6:.2f} MHz, f_PWM={f_pwm:.1f} Hz, levels={levels}, duty={duty:.2f}%")

    # Servo 50 Hz (T = 20 ms)
    psc_s, arr_s = 83, 19999
    f_servo = tim_apb1 / ((psc_s + 1) * (arr_s + 1))
    print(f"Servo PSC={psc_s}, ARR={arr_s} -> f={f_servo:.1f} Hz, T={1000/f_servo:.1f} ms, CCR=1000..2000 -> 1..2 ms")


if __name__ == "__main__":
    plot_uart_pwm()
    plot_memory_map()
    verify_examples()

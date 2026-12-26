"""Generate Chapter 1 diagrams for CE224 (Embedded Systems Design)."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR.mkdir(parents=True, exist_ok=True)


def draw_box(ax, x, y, w, h, title, subtitle="", fc="#E3F2FD", ec="#1565C0",
             title_color="#0D47A1", sub_color="#37474F", lw=1.8, title_size=10.5,
             sub_size=8.2, rounding=0.18):
    """Draw a rounded box with centered title and optional subtitle."""
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.02,rounding_size={rounding}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color, zorder=4)
        ax.text(x + w / 2, y + h * 0.28, subtitle, ha="center", va="center",
                fontsize=sub_size, color=sub_color, zorder=4, linespacing=1.25)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color, zorder=4)


def draw_arrow(ax, x1, y1, x2, y2, color="#37474F", lw=1.8, style="-|>",
               label="", lx=None, ly=None, label_color="#263238", label_size=8.0,
               rad=0.0, ls="-"):
    """Draw an arrow with an optional label."""
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style, mutation_scale=14,
        linewidth=lw, color=color, linestyle=ls,
        connectionstyle=f"arc3,rad={rad}", zorder=2
    )
    ax.add_patch(arr)
    if label:
        tx = (x1 + x2) / 2 if lx is None else lx
        ty = (y1 + y2) / 2 if ly is None else ly
        ax.text(tx, ty, label, ha="center", va="center", fontsize=label_size,
                color=label_color, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.88),
                zorder=5)


def make_block_diagram():
    """Create basic embedded system block diagram showing analog/digital domains."""
    fig, ax = plt.subplots(figsize=(14.5, 6.8), dpi=180)
    ax.set_xlim(0, 15.0)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    # Title
    ax.text(7.5, 6.72, "SƠ ĐỒ KHỐI HỆ THỐNG NHÚNG CƠ BẢN & LUỒNG TÍN HIỆU",
            ha="center", va="center", fontsize=14, fontweight="bold", color="#0F172A")
    ax.text(7.5, 6.30, "Luồng: Môi trường vật lý → Cảm biến → ADC → Vi điều khiển (MCU) → DAC/PWM → Cách ly & Công suất → Cơ cấu chấp hành",
            ha="center", va="center", fontsize=9.0, color="#475569")

    # Domain background zones
    digital_zone = Rectangle(
        (4.15, 2.35), 5.65, 3.35, facecolor="#EFF6FF", edgecolor="#3B82F6",
        linewidth=1.5, linestyle="--", zorder=0
    )
    ax.add_patch(digital_zone)
    ax.text(6.975, 5.42, "VÙNG TÍN HIỆU SỐ (3,3 V / dòng thấp ~mA)",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color="#1D4ED8")

    analog_left = Rectangle(
        (0.25, 2.35), 3.65, 3.35, facecolor="#FEF3C7", edgecolor="#D97706",
        linewidth=1.5, linestyle="--", zorder=0
    )
    ax.add_patch(analog_left)
    ax.text(2.075, 5.42, "VÙNG TƯƠNG TỰ / VẬT LÝ",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color="#B45309")

    power_right = Rectangle(
        (10.05, 2.35), 4.70, 3.35, facecolor="#FEE2E2", edgecolor="#DC2626",
        linewidth=1.5, linestyle="--", zorder=0
    )
    ax.add_patch(power_right)
    ax.text(12.40, 5.42, "VÙNG CÔNG SUẤT / TẢI (dòng & áp lớn)",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color="#B91C1C")

    # Main row boxes (y=3.15, h=1.55)
    y0, bh = 3.15, 1.60

    draw_box(ax, 0.45, y0, 1.45, bh, "Môi trường\nvật lý", "Nhiệt, áp suất,\ntốc độ, ánh sáng",
             fc="#FFFBEB", ec="#D97706", title_color="#92400E")

    draw_box(ax, 2.25, y0, 1.45, bh, "Cảm biến\n(Sensor)", "NTC, DS18B20,\nIMU, nút nhấn",
             fc="#FDE68A", ec="#B45309", title_color="#78350F")

    # MCU outer container box
    mcu_box = FancyBboxPatch(
        (4.35, 2.65), 5.25, 2.45,
        boxstyle="round,pad=0.02,rounding_size=0.20",
        facecolor="#DBEAFE", edgecolor="#1E40AF", linewidth=2.0, zorder=2
    )
    ax.add_patch(mcu_box)
    ax.text(6.975, 4.86, "Thiết bị xử lý / Vi điều khiển (MCU - STM32F407)",
            ha="center", va="center", fontsize=9.6, fontweight="bold", color="#1E3A8A", zorder=4)

    # Sub-blocks inside MCU
    draw_box(ax, 4.55, 3.30, 1.15, 1.18, "ADC", "12-bit\n2,4 MSPS",
             fc="#FFFFFF", ec="#2563EB", title_color="#1D4ED8", title_size=9.8, sub_size=7.6)

    draw_box(ax, 6.02, 3.30, 1.75, 1.18, "CPU + Bộ nhớ", "Cortex-M4F\nFlash / SRAM\n(Bus AHB/APB)",
             fc="#BFDBFE", ec="#1E3A8A", title_color="#1E3A8A", title_size=9.5, sub_size=7.5)

    draw_box(ax, 8.10, 3.30, 1.30, 1.18, "DAC / PWM", "2×DAC 12-bit\nTimer PWM",
             fc="#FFFFFF", ec="#2563EB", title_color="#1D4ED8", title_size=9.3, sub_size=7.6)

    # Power & isolation + actuator
    draw_box(ax, 10.25, y0, 1.95, bh, "Cách ly &\nMạch công suất", "Opto PC817, Relay\nMOSFET, L298\nDiode dập (flyback)",
             fc="#FECACA", ec="#DC2626", title_color="#991B1B", title_size=9.6, sub_size=7.5)

    draw_box(ax, 12.60, y0, 1.95, bh, "Cơ cấu chấp hành\n(Actuator)", "Động cơ DC/Servo,\nLED công suất,\nmáy nén, van điện",
             fc="#FCA5A5", ec="#B91C1C", title_color="#7F1D1D", title_size=9.5, sub_size=7.5)

    # Forward arrows
    draw_arrow(ax, 1.90, 3.95, 2.25, 3.95, color="#B45309")
    draw_arrow(ax, 3.70, 3.95, 4.55, 3.95, color="#B45309", label="Analog\n(V / I)", lx=4.08, ly=4.42, label_color="#92400E", label_size=7.3)
    draw_arrow(ax, 5.70, 3.90, 6.02, 3.90, color="#1D4ED8")
    draw_arrow(ax, 7.77, 3.90, 8.10, 3.90, color="#1D4ED8")
    draw_arrow(ax, 9.40, 3.95, 10.25, 3.95, color="#DC2626", label="Số / PWM\n(3,3 V)", lx=9.88, ly=4.42, label_color="#991B1B", label_size=7.3)
    draw_arrow(ax, 12.20, 3.95, 12.60, 3.95, color="#B91C1C")

    # Note inside MCU bottom bar
    ax.text(6.975, 2.95, "Chân I/O số (GPIO), Ngắt (EXTI), Giao tiếp UART/SPI/I²C/CAN & Nguồn/Clock (RCC)",
            ha="center", va="center", fontsize=7.5, color="#1E3A8A", style="italic", zorder=4)

    # User input & debug side note
    draw_box(ax, 5.25, 1.40, 3.45, 0.72, "Giao diện người dùng & Debug", "Nút nhấn (K0/K1), LED báo, UART/SWD",
             fc="#E2E8F0", ec="#475569", title_color="#0F172A", title_size=8.8, sub_size=7.5)
    draw_arrow(ax, 6.975, 2.12, 6.975, 2.65, color="#475569", style="<|-|>")

    # Feedback loop from actuator back to environment / sensor
    ax.plot([13.575, 13.575], [3.15, 0.78], color="#059669", lw=2.2, zorder=2)
    ax.plot([13.575, 1.175], [0.78, 0.78], color="#059669", lw=2.2, zorder=2)
    draw_arrow(ax, 1.175, 0.78, 1.175, 3.15, color="#059669", lw=2.2)

    ax.text(7.375, 0.78, "VÒNG PHẢN HỒI (Feedback): Tác động lên môi trường → đo lại liên tục để điều khiển chính xác",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color="#065F46",
            bbox=dict(boxstyle="round,pad=0.30", fc="#D1FAE5", ec="#059669", lw=1.4), zorder=5)

    # Caption
    ax.text(7.5, 0.22, "Nguồn tham chiếu: CE224 Tuần 1 (s11, s13, s17–s20). Bảo vệ MCU bằng mạch cách ly quang (opto), nguồn riêng và diode dập dòng ngược (back-EMF).",
            ha="center", va="center", fontsize=7.8, color="#64748B", style="italic")

    out_path = OUT_DIR / "c01_so_do_khoi.png"
    fig.tight_layout(pad=0.3)
    fig.savefig(out_path, dpi=180, facecolor="white")
    plt.close(fig)
    print(f"Saved {out_path}")


def make_adc_quantization_diagram():
    """Create ADC quantization and quantization error illustration (3-bit example)."""
    Vref = 3.3
    n_bits = 3
    levels = 2 ** n_bits  # 8 levels
    lsb = Vref / levels   # 0.4125 V

    t = np.linspace(0, 1.0, 1000)
    # Smooth analog signal staying within [0.15, 3.15] V
    v_analog = 1.65 + 1.35 * np.sin(2 * np.pi * t - 0.35) + 0.12 * np.sin(4 * np.pi * t)
    v_analog = np.clip(v_analog, 0.05, Vref - 0.05)

    # Sampling points (16 samples)
    ts = np.linspace(0, 1.0, 21)
    vs = 1.65 + 1.35 * np.sin(2 * np.pi * ts - 0.35) + 0.12 * np.sin(4 * np.pi * ts)
    vs = np.clip(vs, 0.05, Vref - 0.05)

    # Ideal mid-tread rounding quantization clipped to [0, levels - 1]
    q_code = np.clip(np.floor(vs / lsb + 0.5), 0, levels - 1).astype(int)
    v_quant_s = q_code * lsb
    q_error_s = vs - v_quant_s

    # Continuous quantized curve for error plot
    q_code_cont = np.clip(np.floor(v_analog / lsb + 0.5), 0, levels - 1)
    v_quant_cont = q_code_cont * lsb
    err_cont = v_analog - v_quant_cont

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(12.2, 7.6), dpi=180,
        gridspec_kw={"height_ratios": [2.2, 1.15]}, sharex=True
    )
    fig.subplots_adjust(hspace=0.22)

    # --- Top subplot: Analog signal vs Quantized signal ---
    # Draw quantization level gridlines
    for k in range(levels):
        yk = k * lsb
        ax1.axhline(yk, color="#CBD5E1", lw=0.75, ls=":", zorder=1)
        ax1.text(1.015, yk, f"{k:03b} ({k})", va="center", ha="left",
                 fontsize=7.6, color="#475569", family="monospace")

    ax1.axhline(Vref, color="#94A3B8", lw=1.0, ls="--", zorder=1)
    ax1.text(1.015, Vref, f"Vref={Vref:.1f}V", va="center", ha="left",
             fontsize=7.4, color="#64748B", fontweight="bold")

    ax1.plot(t, v_analog, color="#2563EB", lw=2.2, label="Tín hiệu tương tự $V_{in}(t)$", zorder=3)
    ax1.step(ts, v_quant_s, where="post", color="#DC2626", lw=2.0,
             label="Tín hiệu đã lượng tử hóa $V_q$ (bậc thang)", zorder=4)
    ax1.scatter(ts, vs, color="#1D4ED8", s=34, zorder=5, label="Điểm lấy mẫu (Sampled)")
    ax1.scatter(ts, v_quant_s, color="#DC2626", s=26, marker="s", zorder=5)

    # Annotate 1 LSB step cleanly in open lower-left space
    ax1.annotate(
        "", xy=(0.03, 5 * lsb), xytext=(0.03, 4 * lsb),
        arrowprops=dict(arrowstyle="<->", color="#0F766E", lw=1.8)
    )
    ax1.text(0.042, 2.75, f"1 LSB = Vref / 2ⁿ\n= {Vref}/8 = {lsb:.4f} V",
             va="center", ha="left", fontsize=8.1, fontweight="bold", color="#0F766E",
             bbox=dict(boxstyle="round,pad=0.24", fc="#CCFBF1", ec="#0F766E", lw=1.0),
             zorder=6)
    ax1.annotate(
        "", xy=(0.03, 4.5 * lsb), xytext=(0.068, 2.53),
        arrowprops=dict(arrowstyle="->", color="#0F766E", lw=1.2)
    )

    # Annotate a prominent quantization error cleanly in open space below the curve
    idx_show = int(np.argmax(np.abs(q_error_s)))
    ax1.plot([ts[idx_show], ts[idx_show]], [v_quant_s[idx_show], vs[idx_show]],
             color="#EA580C", lw=2.6, zorder=6)
    tx_off = -0.14 if ts[idx_show] > 0.5 else 0.08
    ty_pos = max(0.35, min(vs[idx_show], v_quant_s[idx_show]) - 0.55)
    ax1.annotate(
        f"Sai số mẫu #{idx_show}\n{q_error_s[idx_show]:+.3f} V",
        xy=(ts[idx_show], (vs[idx_show] + v_quant_s[idx_show]) / 2),
        xytext=(ts[idx_show] + tx_off, ty_pos),
        fontsize=8.0, color="#7C2D12", fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.24", fc="#FFEDD5", ec="#EA580C", lw=1.0),
        arrowprops=dict(arrowstyle="->", color="#EA580C", lw=1.3),
        zorder=7
    )

    ax1.set_title("MINH HỌA LƯỢNG TỬ HÓA ADC & SAI SỐ LƯỢNG TỬ HÓA (Ví dụ n = 3 bit, 2³ = 8 mức, Vref = 3,3 V)",
                  fontsize=12.2, fontweight="bold", color="#0F172A", pad=12)
    ax1.set_ylabel("Điện áp (V)", fontsize=10.2, fontweight="bold", color="#1E293B")
    ax1.set_ylim(-0.18, Vref + 0.25)
    ax1.set_xlim(0.0, 1.0)
    ax1.legend(loc="upper right", fontsize=8.4, frameon=True, facecolor="white", edgecolor="#CBD5E1")
    ax1.grid(axis="x", color="#E2E8F0", lw=0.7)

    # Right side label for binary codes (clear of tick labels)
    ax1.text(1.105, Vref / 2, "Mã số ADC (3-bit)", rotation=90, va="center", ha="center",
             fontsize=8.3, color="#334155", fontweight="bold")

    # --- Bottom subplot: Quantization error ---
    ax2.fill_between(t, -lsb / 2, lsb / 2, color="#FEF3C7", alpha=0.55,
                     label="Vùng sai số lý thuyết ±½ LSB")
    ax2.axhline(lsb / 2, color="#D97706", lw=1.2, ls="--")
    ax2.axhline(-lsb / 2, color="#D97706", lw=1.2, ls="--")
    ax2.axhline(0, color="#64748B", lw=0.9)

    ax2.plot(t, err_cont, color="#7C3AED", lw=1.5, alpha=0.9, label="Sai số $e = V_{in} - V_q$")
    ax2.stem(ts, q_error_s, linefmt="#7C3AED", markerfmt="o", basefmt=" ")

    ax2.text(1.015, lsb / 2, f"+½ LSB\n(+{lsb/2:.3f} V)", va="center", ha="left",
             fontsize=7.3, color="#B45309", fontweight="bold")
    ax2.text(1.015, -lsb / 2, f"−½ LSB\n(−{lsb/2:.3f} V)", va="center", ha="left",
             fontsize=7.3, color="#B45309", fontweight="bold")

    ax2.set_xlabel("Thời gian chuẩn hóa (t / T)", fontsize=10.2, fontweight="bold", color="#1E293B")
    ax2.set_ylabel("Sai số e (V)", fontsize=10.2, fontweight="bold", color="#1E293B")
    ax2.set_ylim(-lsb * 0.78, lsb * 0.78)
    ax2.legend(loc="lower left", fontsize=8.3, frameon=True, facecolor="white", edgecolor="#CBD5E1")
    ax2.grid(color="#E2E8F0", lw=0.7)

    # Note comparing with STM32F407 12-bit
    fig.text(
        0.5, 0.015,
        "Ghi chú: Minh họa dùng 3-bit để dễ thấy các bậc lượng tử. Trên STM32F407 (12-bit, Vref = 3,3 V): 2¹² = 4096 mức, "
        "1 LSB ≈ 0,806 mV, sai số lượng tử tối đa ±½ LSB ≈ ±0,403 mV (CE224 Tuần 1, s17–s18).",
        ha="center", va="center", fontsize=8.1, color="#475569", style="italic"
    )

    out_path = OUT_DIR / "c01_adc_quantization.png"
    fig.subplots_adjust(left=0.08, right=0.84, top=0.92, bottom=0.11, hspace=0.22)
    fig.savefig(out_path, dpi=180, facecolor="white")
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    make_block_diagram()
    make_adc_quantization_diagram()

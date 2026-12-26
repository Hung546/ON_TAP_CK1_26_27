"""Generate ADC sampling and quantization illustration (CE224 Chapter 1)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "c01_adc_quantization.png",
)


def main():
    vref = 3.3
    n_bits = 3  # Use 3-bit (8 levels) so quantization steps are clearly visible
    levels = 2 ** n_bits
    lsb = vref / levels

    t_cont = np.linspace(0, 1.0, 1000)
    v_cont = 1.65 + 1.35 * np.sin(2 * np.pi * t_cont)

    # Sampled points
    t_samp = np.linspace(0, 1.0, 17)
    v_samp = 1.65 + 1.35 * np.sin(2 * np.pi * t_samp)
    code = np.clip(np.floor(v_samp / lsb), 0, levels - 1).astype(int)
    v_quant = code * lsb

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=200, gridspec_kw={"width_ratios": [1.55, 1]})

    # Left: continuous signal, sampled points, quantized stair-step
    ax1.plot(t_cont, v_cont, color="#2E86C1", lw=2.2, label="Tín hiệu tương tự $V_{in}(t)$")
    ax1.step(t_samp, v_quant, where="post", color="#CB4335", lw=2.0, linestyle="-", label="Tín hiệu sau lượng tử (3-bit)")
    ax1.scatter(t_samp, v_samp, color="#1B4F72", s=34, zorder=5, label="Điểm lấy mẫu ($t_k$)")

    for lv in range(levels):
        ax1.axhline(lv * lsb, color="#BDC3C7", lw=0.7, linestyle="--", zorder=1)

    ax1.annotate(
        f"1 LSB = Vref / 2³\n= 3,3 / 8 = {lsb:.3f} V",
        xy=(0.75, 4 * lsb), xytext=(0.56, 2.75),
        fontsize=8.5, fontweight="bold", color="#922B21",
        bbox=dict(boxstyle="round,pad=0.25", fc="#FDEDEC", ec="#CB4335", lw=1.0),
        arrowprops=dict(arrowstyle="->", color="#CB4335", lw=1.2),
    )

    ax1.set_title("Minh họa lấy mẫu & lượng tử hóa ADC (ví dụ 3-bit, 8 mức)", fontsize=11, fontweight="bold", color="#154360")
    ax1.set_xlabel("Thời gian chuẩn hóa (t / T)", fontsize=9.5)
    ax1.set_ylabel("Điện áp (V)", fontsize=9.5)
    ax1.set_ylim(-0.1, 3.45)
    ax1.set_xlim(0, 1.0)
    ax1.set_yticks([i * lsb for i in range(levels + 1)])
    ax1.set_yticklabels([f"{i*lsb:.2f}" for i in range(levels + 1)], fontsize=8)
    ax1.legend(loc="lower left", fontsize=8.3, framealpha=0.95)
    ax1.grid(axis="x", linestyle=":", alpha=0.5)

    # Right: Quantization error comparison text card / bars
    err_3bit = v_samp - (v_quant + 0.5 * lsb)
    ax2.stem(t_samp, err_3bit, linefmt="#8E44AD", markerfmt="o", basefmt="k-")
    ax2.axhline(0.5 * lsb, color="#CB4335", lw=1.2, linestyle="--", label=f"+½ LSB (+{0.5*lsb:.3f} V)")
    ax2.axhline(-0.5 * lsb, color="#CB4335", lw=1.2, linestyle="--", label=f"-½ LSB (-{0.5*lsb:.3f} V)")
    ax2.set_title("Sai số lượng tử (±½ LSB)", fontsize=11, fontweight="bold", color="#154360")
    ax2.set_xlabel("Thời gian chuẩn hóa (t / T)", fontsize=9.5)
    ax2.set_ylabel("Sai số (V)", fontsize=9.5)
    ax2.set_ylim(-0.35, 0.35)
    ax2.legend(loc="upper right", fontsize=8.0, framealpha=0.95)
    ax2.grid(True, linestyle=":", alpha=0.5)

    fig.text(
        0.5, -0.02,
        "So sánh với ADC 12-bit trên STM32F407 (Vref = 3,3 V): 2¹² = 4096 mức  →  1 LSB = 3,3 / 4096 ≈ 0,806 mV  |  Sai số tối đa ±0,403 mV",
        ha="center", va="center", fontsize=9.0, fontweight="bold", color="#1B4F72",
        bbox=dict(boxstyle="round,pad=0.3", fc="#EBF5FB", ec="#2874A6", lw=1.0),
    )

    plt.tight_layout()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    plt.savefig(OUT_PATH, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {OUT_PATH}")


if __name__ == "__main__":
    main()

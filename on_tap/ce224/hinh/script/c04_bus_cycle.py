"""Generate 4-phase CPU bus read/write cycle timing diagram for CE224 Chapter 4."""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Liberation Sans", "Arial"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PATH = "/home/cbg6682/Documents/Homework/CK1/on_tap/ce224/hinh/c04_bus_cycle.png"


def draw_waveform(ax, t, y, y_base, height=0.6, color="#1f77b4", lw=2.0):
    ax.step(t, y_base + np.array(y) * height, where="post", color=color, linewidth=lw)


def draw_bus_bar(ax, segments, y_base, height=0.6):
    for x0, x1, label, fc, ec in segments:
        rect = patches.FancyBboxPatch(
            (x0 + 0.04, y_base),
            max(x1 - x0 - 0.08, 0.01),
            height,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.5,
        )
        ax.add_patch(rect)
        ax.text(
            (x0 + x1) / 2,
            y_base + height / 2,
            label,
            ha="center",
            va="center",
            fontsize=8.5,
            fontweight="bold",
            color="#111827",
        )


def main():
    fig, ax = plt.subplots(figsize=(11.5, 6.2), dpi=160)
    fig.patch.set_facecolor("white")

    # Timeline: 5 cycles total (P1, P2, P3 with Wait State, P4)
    # 0-1: Pha 1 (Phat dia chi)
    # 1-2: Pha 2 (Khang dinh dieu khien)
    # 2-4: Pha 3 (Cho thiet bi - 1 WS)
    # 4-5: Pha 4 (Chot du lieu)
    t_edges = np.linspace(0, 5.5, 12)
    clk_t = np.arange(0, 5.5, 0.5)
    clk_y = [1 if i % 2 == 0 else 0 for i in range(len(clk_t))]

    # Shaded phases
    phase_info = [
        (0.0, 1.0, "Pha 1\nPhát địa chỉ", "#eff6ff"),
        (1.0, 2.0, "Pha 2\nĐiều khiển", "#fef3c7"),
        (2.0, 4.0, "Pha 3\nChờ đáp ứng (Wait State)", "#fee2e2"),
        (4.0, 5.0, "Pha 4\nChốt dữ liệu", "#dcfce7"),
    ]
    for x0, x1, title, bg in phase_info:
        ax.axvspan(x0, x1, color=bg, alpha=0.65, zorder=0)
        ax.axvline(x0, color="#9ca3af", linestyle="--", linewidth=0.9, zorder=1)
        ax.text(
            (x0 + x1) / 2,
            7.45,
            title,
            ha="center",
            va="bottom",
            fontsize=9.2,
            fontweight="bold",
            color="#1f2937",
        )
    ax.axvline(5.0, color="#9ca3af", linestyle="--", linewidth=0.9, zorder=1)

    # Signals from top to bottom
    draw_waveform(ax, clk_t, clk_y, 6.2, height=0.65, color="#111827")
    ax.text(-0.15, 6.52, "CLK", ha="right", va="center", fontsize=9.5, fontweight="bold")

    draw_bus_bar(
        ax,
        [(0.0, 5.0, "Địa chỉ hợp lệ (giữ ổn định suốt chu kỳ)", "#dbeafe", "#2563eb")],
        5.0,
        height=0.65,
    )
    ax.text(-0.15, 5.32, "Address\nBus", ha="right", va="center", fontsize=9.0, fontweight="bold")

    # CS# (active low)
    cs_t = [0.0, 0.25, 4.85, 5.5]
    cs_y = [1, 0, 1, 1]
    draw_waveform(ax, cs_t, cs_y, 4.0, height=0.55, color="#7c3aed")
    ax.text(-0.15, 4.28, "CS#", ha="right", va="center", fontsize=9.5, fontweight="bold", color="#7c3aed")

    # RD# (active low, read cycle)
    rd_t = [0.0, 1.0, 4.85, 5.5]
    rd_y = [1, 0, 1, 1]
    draw_waveform(ax, rd_t, rd_y, 3.0, height=0.55, color="#b45309")
    ax.text(-0.15, 3.28, "RD# (OE)\n[Đọc]", ha="right", va="center", fontsize=8.8, fontweight="bold", color="#b45309")

    # READY (low during wait state)
    ready_t = [0.0, 2.0, 3.9, 5.5]
    ready_y = [1, 0, 1, 1]
    draw_waveform(ax, ready_t, ready_y, 2.0, height=0.55, color="#dc2626")
    ax.text(-0.15, 2.28, "READY", ha="right", va="center", fontsize=9.5, fontweight="bold", color="#dc2626")
    ax.text(2.95, 2.7, "Wait-state (Flash 168 MHz cần 5 WS)", ha="center", va="bottom", fontsize=7.8, color="#991b1b")

    # Data bus (Read)
    draw_bus_bar(
        ax,
        [
            (0.0, 2.0, "High-Z", "#f3f4f6", "#9ca3af"),
            (2.0, 3.9, "Chưa hợp lệ", "#fee2e2", "#ef4444"),
            (3.9, 5.0, "Dữ liệu hợp lệ", "#bbf7d0", "#16a34a"),
        ],
        0.75,
        height=0.65,
    )
    ax.text(-0.15, 1.08, "Data Bus\n[Đọc]", ha="right", va="center", fontsize=9.0, fontweight="bold")

    # Latch arrow
    ax.annotate(
        "CPU chốt dữ liệu",
        xy=(4.5, 0.72),
        xytext=(4.5, 0.12),
        ha="center",
        va="center",
        fontsize=8.3,
        fontweight="bold",
        color="#15803d",
        arrowprops=dict(arrowstyle="->", color="#15803d", lw=1.4),
    )

    ax.set_xlim(-1.1, 5.55)
    ax.set_ylim(-0.1, 8.2)
    ax.axis("off")
    ax.set_title(
        "Giản đồ thời gian chu kỳ đọc bus 4 pha (có chèn Wait-State)",
        fontsize=13,
        fontweight="bold",
        pad=14,
        color="#111827",
    )

    plt.tight_layout()
    plt.savefig(OUT_PATH, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PATH}")


if __name__ == "__main__":
    main()

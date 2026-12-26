"""Generate block diagram of a basic embedded system (CE224 Chapter 1)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "c01_so_do_khoi_htn.png",
)


def draw_box(ax, x, y, w, h, title, subtitle="", facecolor="#EBF5FB", edgecolor="#1B4F72", lw=1.8, fontsize=11):
    """Draw a rounded rectangle block with centered title and optional subtitle."""
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.08,rounding_size=0.15",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=lw, zorder=3,
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color="#17202A", zorder=4)
        ax.text(x + w / 2, y + h * 0.30, subtitle, ha="center", va="center",
                fontsize=fontsize - 2.2, color="#2C3E50", zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color="#17202A", zorder=4)


def draw_arrow(ax, x1, y1, x2, y2, label="", color="#1B4F72", rad=0.0, lw=1.8, label_offset=(0, 0.25)):
    """Draw a directional arrow with an optional label."""
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>,head_length=7,head_width=4",
        connectionstyle=f"arc3,rad={rad}",
        color=color, linewidth=lw, zorder=2,
    )
    ax.add_patch(arr)
    if label:
        mx = (x1 + x2) / 2 + label_offset[0]
        my = (y1 + y2) / 2 + label_offset[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=8.8,
                color=color, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9), zorder=5)


def main():
    fig, ax = plt.subplots(figsize=(11.5, 5.4), dpi=200)
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 5.6)
    ax.axis("off")

    # Title
    ax.text(6.1, 5.2, "Sơ đồ khối hệ thống nhúng cơ bản (kèm vòng phản hồi)",
            ha="center", va="center", fontsize=14, fontweight="bold", color="#154360")
    ax.text(6.1, 4.82, "Nguồn tham khảo: CE224 – Tuần 1, Slide 11–13 & 20",
            ha="center", va="center", fontsize=9.5, color="#566573", style="italic")

    # Main processing container
    mcu_container = FancyBboxPatch(
        (4.15, 1.55), 3.6, 2.7,
        boxstyle="round,pad=0.1,rounding_size=0.18",
        facecolor="#F4ECF7", edgecolor="#6C3483", linewidth=1.8, linestyle="--", zorder=1,
    )
    ax.add_patch(mcu_container)
    ax.text(5.95, 4.02, "Thiết bị xử lý (MCU / SoC)", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color="#512E5F", zorder=4)

    # Internal blocks of MCU (Von Neumann / Harvard)
    draw_box(ax, 4.38, 2.95, 1.4, 0.72, "CPU", "Thực thi lệnh", "#D7BDE2", "#6C3483", 1.3, 9.5)
    draw_box(ax, 6.12, 2.95, 1.4, 0.72, "Bộ nhớ", "Flash / SRAM", "#D7BDE2", "#6C3483", 1.3, 9.5)
    draw_box(ax, 4.38, 1.80, 3.14, 0.65, "Ngoại vi & I/O", "ADC • DAC • PWM • Timer • UART", "#EBDEF0", "#6C3483", 1.3, 9.0)

    # Internal bus arrows
    draw_arrow(ax, 5.78, 3.31, 6.12, 3.31, color="#6C3483", lw=1.3)
    draw_arrow(ax, 6.12, 3.31, 5.78, 3.31, color="#6C3483", lw=1.3)
    draw_arrow(ax, 5.08, 2.95, 5.08, 2.45, color="#6C3483", lw=1.3)
    draw_arrow(ax, 6.82, 2.95, 6.82, 2.45, color="#6C3483", lw=1.3)
    ax.text(5.95, 2.70, "Bus (Địa chỉ / Dữ liệu / Điều khiển)", ha="center", va="center",
            fontsize=7.3, color="#512E5F", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.1", fc="#F4ECF7", ec="none"), zorder=5)

    # External blocks
    draw_box(ax, 0.35, 2.15, 1.55, 1.15, "Môi trường\n(Đầu vào)", "Nhiệt độ, ánh sáng,\nlực, chuyển động", "#FEF9E7", "#B7950B", 1.6, 9.5)
    draw_box(ax, 2.25, 2.15, 1.45, 1.15, "Cảm biến\n& ADC", "Tín hiệu tương tự\n→ số", "#D4EFDF", "#1E8449", 1.6, 9.8)
    draw_box(ax, 8.20, 2.15, 1.65, 1.15, "Mạch công suất\n& Cách ly", "MOSFET, Opto,\nRelay, Diode dập", "#FDEBD0", "#CA6F1E", 1.6, 9.2)
    draw_box(ax, 10.25, 2.15, 1.60, 1.15, "Cơ cấu\nchấp hành", "Động cơ, đèn,\nvan, còi, máy nén", "#FADBD8", "#943126", 1.6, 9.5)

    # Forward path arrows
    draw_arrow(ax, 1.90, 2.72, 2.25, 2.72, color="#1E8449")
    draw_arrow(ax, 3.70, 2.72, 4.15, 2.72, label="Vào", color="#1E8449", label_offset=(0, 0.25))
    draw_arrow(ax, 7.75, 2.72, 8.20, 2.72, label="Ra", color="#CA6F1E", label_offset=(0, 0.25))
    draw_arrow(ax, 9.85, 2.72, 10.25, 2.72, color="#943126")

    # Feedback loop (bottom)
    ax.plot([11.05, 11.05, 1.12, 1.12], [2.15, 0.72, 0.72, 2.02], color="#2874A6", lw=2.0, zorder=2)
    draw_arrow(ax, 1.12, 1.95, 1.12, 2.15, color="#2874A6", lw=2.0)
    ax.text(6.05, 0.96, "Vòng phản hồi (Feedback): đo lại trạng thái môi trường sau tác động để hiệu chỉnh liên tục",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color="#1B4F72",
            bbox=dict(boxstyle="round,pad=0.22", fc="#EBF5FB", ec="#2874A6", lw=1.0), zorder=5)

    # Signal domain bar
    ax.text(2.97, 1.72, "Vùng tương tự / số thấp", ha="center", va="center", fontsize=7.8, color="#1E8449", style="italic")
    ax.text(9.95, 1.72, "Vùng công suất / tải lớn", ha="center", va="center", fontsize=7.8, color="#943126", style="italic")

    plt.tight_layout()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    plt.savefig(OUT_PATH, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {OUT_PATH}")


if __name__ == "__main__":
    main()

"""Generate DFG/CDFG and toolchain/memory layout diagrams for CE224 Chapter 5."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Polygon

OUT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False


def draw_box(ax, x, y, w, h, text, fc="#E8F1FA", ec="#1F4E79", lw=1.5, fs=9.5, bold=False, tc="#111111"):
    """Draw a rounded rectangle with centered text."""
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor=fc, edgecolor=ec, linewidth=lw,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2, y + h / 2, text,
        ha="center", va="center", fontsize=fs,
        fontweight="bold" if bold else "normal", color=tc,
    )


def draw_arrow(ax, x1, y1, x2, y2, color="#333333", lw=1.5, ls="-", label=None, lx=None, ly=None, fs=8.5):
    """Draw an arrow between two points with an optional label."""
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="->", color=color, lw=lw, linestyle=ls, shrinkA=2, shrinkB=2),
    )
    if label:
        ax.text(
            lx if lx is not None else (x1 + x2) / 2,
            ly if ly is not None else (y1 + y2) / 2,
            label, fontsize=fs, color=color, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85),
        )


def plot_dfg_cdfg():
    """Plot DFG (single assignment) with critical path and a CDFG example."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.0), gridspec_kw={"width_ratios": [1.25, 1.0]})
    fig.suptitle("CE224 Chương 5 — Mô hình DFG (Single Assignment) và CDFG", fontsize=13, fontweight="bold", y=0.97)

    # Left: DFG
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("A. DFG sau khi đổi tên biến (s5–s6)\nCritical path: a → x1 → y → z (3 phép toán)", fontsize=10.5, fontweight="bold", pad=8)

    # Input nodes
    inputs = [("a", 3.2), ("b", 1.2), ("c", 5.2), ("d", 7.2), ("e", 9.0)]
    for name, ix in inputs:
        circ = plt.Circle((ix, 8.7), 0.38, facecolor="#F5F5F5", edgecolor="#555555", lw=1.4)
        ax1.add_patch(circ)
        ax1.text(ix, 8.7, name, ha="center", va="center", fontsize=10, fontweight="bold")

    # Operation nodes
    ops = [
        (2.0, 6.2, "+  (w)", "#E8F1FA", "#1F4E79", False),
        (4.3, 6.2, "−  (x1)", "#FDE8E8", "#B91C1C", True),
        (6.8, 6.2, "+  (x2)", "#E8F1FA", "#1F4E79", False),
        (5.5, 3.8, "+  (y)", "#FDE8E8", "#B91C1C", True),
        (6.8, 1.5, "+  (z)", "#FDE8E8", "#B91C1C", True),
    ]
    for ox, oy, label, fc, ec, is_crit in ops:
        circ = plt.Circle((ox, oy), 0.62, facecolor=fc, edgecolor=ec, lw=2.2 if is_crit else 1.5)
        ax1.add_patch(circ)
        ax1.text(ox, oy, label, ha="center", va="center", fontsize=9.2, fontweight="bold", color=ec)

    # Edges to w = a + b
    draw_arrow(ax1, 2.9, 8.38, 2.25, 6.75, color="#1F4E79", lw=1.3)
    draw_arrow(ax1, 1.45, 8.38, 1.85, 6.75, color="#1F4E79", lw=1.3)
    # Edges to x1 = a - c (critical from a)
    draw_arrow(ax1, 3.45, 8.38, 4.05, 6.78, color="#B91C1C", lw=2.2)
    draw_arrow(ax1, 4.95, 8.38, 4.55, 6.78, color="#555555", lw=1.3)
    # Edges to x2 = a + c
    draw_arrow(ax1, 3.55, 8.45, 6.35, 6.65, color="#1F4E79", lw=1.2, ls="--")
    draw_arrow(ax1, 5.5, 8.45, 6.55, 6.78, color="#1F4E79", lw=1.2, ls="--")
    # Edges to y = x1 + d
    draw_arrow(ax1, 4.65, 5.65, 5.2, 4.35, color="#B91C1C", lw=2.2, label="x1", lx=4.6, ly=5.0)
    draw_arrow(ax1, 7.1, 8.32, 5.85, 4.35, color="#555555", lw=1.3)
    # Edges to z = y + e
    draw_arrow(ax1, 5.85, 3.28, 6.45, 2.02, color="#B91C1C", lw=2.2, label="y", lx=5.85, ly=2.65)
    draw_arrow(ax1, 8.9, 8.32, 7.15, 2.02, color="#555555", lw=1.3)

    # Outputs annotation
    ax1.text(2.0, 5.15, "w\n(độc lập)", ha="center", va="center", fontsize=8.5, color="#1F4E79")
    ax1.text(7.85, 6.2, "x2 → x\n(sống cuối)", ha="left", va="center", fontsize=8.5, color="#1F4E79")
    ax1.text(6.8, 0.55, "z (output)", ha="center", va="center", fontsize=9, fontweight="bold", color="#B91C1C")
    ax1.legend(
        handles=[
            mpatches.Patch(facecolor="#FDE8E8", edgecolor="#B91C1C", lw=2, label="Đường găng (Critical Path)"),
            mpatches.Patch(facecolor="#E8F1FA", edgecolor="#1F4E79", lw=1.5, label="Độc lập — lấp khe pipeline"),
        ],
        loc="lower left", frameon=True, fontsize=8.5,
    )

    # Right: CDFG (loop + if)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis("off")
    ax2.set_title("B. CDFG: vòng for + điều kiện if (s7)\n(Tổng các phần tử dương của mảng)", fontsize=10.5, fontweight="bold", pad=8)

    draw_box(ax2, 3.0, 8.4, 4.0, 1.0, "Khởi tạo:\nsum = 0; i = 0;", fc="#E8F1FA", ec="#1F4E79", fs=9)
    # Diamond 1: i < n
    d1 = Polygon([(5.0, 7.8), (7.0, 6.8), (5.0, 5.8), (3.0, 6.8)], closed=True, facecolor="#FEF3C7", edgecolor="#B45309", lw=1.8)
    ax2.add_patch(d1)
    ax2.text(5.0, 6.8, "i < n ?", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#92400E")

    # Diamond 2: a[i] > 0
    d2 = Polygon([(5.0, 5.1), (7.1, 4.1), (5.0, 3.1), (2.9, 4.1)], closed=True, facecolor="#FEF3C7", edgecolor="#B45309", lw=1.8)
    ax2.add_patch(d2)
    ax2.text(5.0, 4.1, "a[i] > 0 ?", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#92400E")

    draw_box(ax2, 1.3, 1.5, 3.2, 0.95, "sum += a[i];", fc="#DCFCE7", ec="#166534", fs=9, bold=True)
    draw_box(ax2, 5.5, 1.5, 3.0, 0.95, "i++;", fc="#E8F1FA", ec="#1F4E79", fs=9)
    draw_box(ax2, 7.4, 6.3, 2.2, 1.0, "Trả về\nsum", fc="#F3E8FF", ec="#6B21A8", fs=9, bold=True)

    draw_arrow(ax2, 5.0, 8.4, 5.0, 7.85)
    draw_arrow(ax2, 5.0, 5.8, 5.0, 5.15, label="Đúng", lx=5.55, ly=5.48)
    draw_arrow(ax2, 7.0, 6.8, 7.4, 6.8, label="Sai", lx=7.2, ly=7.2)
    draw_arrow(ax2, 3.7, 3.65, 2.9, 2.5, label="Đúng", lx=2.8, ly=3.1)
    draw_arrow(ax2, 6.3, 3.65, 7.0, 2.5, label="Sai", lx=7.1, ly=3.1)
    draw_arrow(ax2, 4.5, 1.98, 5.5, 1.98)
    # Back-edge from i++ to i < n
    ax2.plot([7.0, 8.9, 8.9, 6.2], [1.5, 1.5, 5.45, 5.45], color="#1F4E79", lw=1.5)
    draw_arrow(ax2, 6.2, 5.45, 5.75, 6.2, color="#1F4E79", lw=1.5)
    ax2.text(9.05, 3.6, "cạnh\nquay\nngược", fontsize=8, color="#1F4E79", ha="left", va="center")

    fig.tight_layout(rect=[0, 0, 1, 0.93])
    out_path = OUT_DIR / "c05_dfg_example.png"
    fig.savefig(out_path, dpi=160)
    plt.close(fig)
    print(f"Saved {out_path}")


def plot_compile_and_memory():
    """Plot arm-none-eabi-gcc toolchain pipeline and C memory layout on STM32F407."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.2), gridspec_kw={"width_ratios": [1.1, 1.0]})
    fig.suptitle("CE224 Chương 5 — Quy trình biên dịch & Mô hình bộ nhớ C (STM32F407)", fontsize=13, fontweight="bold", y=0.97)

    # Left: Toolchain
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("A. Chuỗi tệp tin: .c → .i → .s → .o → .elf → .bin (s10–s11)", fontsize=10.5, fontweight="bold", pad=8)

    stages = [
        (8.3, "main.c  (Mã nguồn C)", "1. Tiền xử lý  (cpp / -E)\n#include, #define, bỏ comment", "#E8F1FA", "#1F4E79"),
        (6.6, "main.i  (Thuần C)", "2. Biên dịch  (cc1 / -S -O2)\nAST → tối ưu → hợp ngữ Thumb-2", "#E0F2FE", "#0369A1"),
        (4.9, "main.s  (Hợp ngữ ARM)", "3. Hợp dịch  (as / -c)\nMã máy + bảng ký hiệu + reloc", "#FEF3C7", "#B45309"),
        (3.2, "main.o  (ELF object)", "4. Liên kết  (ld + linker script)\nGộp .o, HAL, libc → cấp địa chỉ", "#DCFCE7", "#166534"),
        (1.5, "app.elf  (Có DWARF debug)", "objcopy -O binary\n(kèm app.map để soi bộ nhớ)", "#F3E8FF", "#6B21A8"),
    ]
    for y, title, desc, fc, ec in stages:
        draw_box(ax1, 0.5, y, 4.1, 1.15, title, fc=fc, ec=ec, fs=9.2, bold=True)
        draw_box(ax1, 5.1, y, 4.5, 1.15, desc, fc="#FFFFFF", ec="#9CA3AF", lw=1.0, fs=8.3)
        if y > 1.6:
            draw_arrow(ax1, 2.55, y, 2.55, y - 0.52, color=ec, lw=1.8)

    draw_box(ax1, 0.5, 0.15, 4.1, 0.85, "app.bin / app.hex (Nạp Flash)", fc="#FEE2E2", ec="#991B1B", fs=9.0, bold=True)
    draw_arrow(ax1, 2.55, 1.5, 2.55, 1.03, color="#6B21A8", lw=1.8)

    # Right: Memory Layout
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis("off")
    ax2.set_title("B. Bố cục bộ nhớ C trên STM32F407 (s15–s20)", fontsize=10.5, fontweight="bold", pad=8)

    # Flash block
    ax2.text(2.4, 9.5, "FLASH (512 KB)\n0x0800 0000", ha="center", va="center", fontsize=9.2, fontweight="bold", color="#1F4E79")
    draw_box(ax2, 0.5, 6.9, 3.8, 1.9, ".text\nMã máy (Thumb-2)\n& vector table", fc="#DBEAFE", ec="#1F4E79", fs=8.8)
    draw_box(ax2, 0.5, 4.9, 3.8, 1.75, ".rodata\nHằng số const,\nchuỗi ký tự (chỉ đọc)", fc="#E0E7FF", ec="#3730A3", fs=8.6)
    ax2.text(2.4, 4.2, "Ghi vào Flash → HardFault", ha="center", va="center", fontsize=8.0, color="#B91C1C", fontweight="bold")

    # SRAM block
    ax2.text(7.3, 9.5, "SRAM (128 KB)\n0x2000 0000", ha="center", va="center", fontsize=9.2, fontweight="bold", color="#166534")
    draw_box(ax2, 5.3, 7.6, 4.0, 1.25, "Stack (↓ giảm địa chỉ)\nKhung ngăn xếp, biến cục bộ,\n8 word ISR (_Min_Stack_Size=1KB)", fc="#FEE2E2", ec="#B91C1C", fs=8.0)
    draw_box(ax2, 5.3, 6.85, 4.0, 0.62, "Vùng cấm MPU (tùy chọn)", fc="#FEF3C7", ec="#D97706", lw=1.4, fs=7.8, bold=True)
    draw_box(ax2, 5.3, 5.5, 4.0, 1.2, "Heap (↑ tăng địa chỉ)\nmalloc() / free()\n(tránh dùng trong ISR)", fc="#FFEDD5", ec="#C2410C", fs=8.1)
    draw_box(ax2, 5.3, 3.9, 4.0, 1.35, ".bss\nBiến toàn cục / static = 0\n(reset về 0 khi khởi động)", fc="#DCFCE7", ec="#166534", fs=8.2)
    draw_box(ax2, 5.3, 2.3, 4.0, 1.35, ".data\nBiến toàn cục / static ≠ 0\n(copy từ Flash lúc boot)", fc="#BBF7D0", ec="#15803D", fs=8.2)
    draw_box(ax2, 5.3, 0.6, 4.0, 1.2, "CCM RAM (64 KB)\n0x1000 0000 — chỉ CPU\n(dữ liệu nóng, không DMA)", fc="#F3E8FF", ec="#6B21A8", fs=8.1)

    ax2.annotate("", xy=(9.6, 7.65), xytext=(9.6, 8.75), arrowprops=dict(arrowstyle="->", color="#B91C1C", lw=1.8))
    ax2.annotate("", xy=(9.6, 6.65), xytext=(9.6, 5.55), arrowprops=dict(arrowstyle="->", color="#C2410C", lw=1.8))

    fig.tight_layout(rect=[0, 0, 1, 0.93])
    out_path = OUT_DIR / "c05_compile_memory.png"
    fig.savefig(out_path, dpi=160)
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    plot_dfg_cdfg()
    plot_compile_and_memory()

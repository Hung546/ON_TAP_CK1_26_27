#!/usr/bin/env python3
"""Generate all figures for NT538 (Parallel Algorithms) algorithm notes."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

# Color palette (clean academic style)
C_BG = "#FFFFFF"
C_NODE = "#E3F2FD"
C_EDGE = "#1565C0"
C_ACTIVE = "#FFE082"
C_ACTIVE_E = "#F57F17"
C_DONE = "#C8E6C9"
C_DONE_E = "#2E7D32"
C_WARN = "#FFCDD2"
C_WARN_E = "#C62828"
C_PURPLE = "#E1BEE7"
C_PURPLE_E = "#6A1B9A"
C_GRAY = "#ECEFF1"
C_GRAY_E = "#546E7A"
C_TEXT = "#1A237E"
C_DARK = "#263238"


def draw_box(ax, x, y, w, h, text, fc=C_NODE, ec=C_EDGE, lw=1.5, fontsize=10,
             text_color=C_DARK, bold=False, subtext=None, subsize=7.5):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(box)
    weight = "bold" if bold else "normal"
    if subtext:
        ax.text(x + w / 2, y + h * 0.62, text, ha="center", va="center",
                fontsize=fontsize, fontweight=weight, color=text_color, zorder=4)
        ax.text(x + w / 2, y + h * 0.25, subtext, ha="center", va="center",
                fontsize=subsize, color="#455A64", zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=fontsize, fontweight=weight, color=text_color, zorder=4)


def draw_array_row(ax, x0, y0, vals, w=0.9, h=0.65, label=None, colors=None,
                   indices=None, ec=C_EDGE, fontsize=10.5, label_x_off=-0.25):
    if label:
        ax.text(x0 + label_x_off, y0 + h / 2, label, ha="right", va="center",
                fontsize=10, fontweight="bold", color=C_DARK)
    for i, v in enumerate(vals):
        fc = colors[i] if colors else C_NODE
        rect = patches.Rectangle((x0 + i * w, y0), w, h, facecolor=fc,
                                 edgecolor=ec, linewidth=1.3, zorder=3)
        ax.add_patch(rect)
        ax.text(x0 + i * w + w / 2, y0 + h / 2, str(v), ha="center",
                va="center", fontsize=fontsize, fontweight="bold", color=C_DARK, zorder=4)
        if indices is not None:
            ax.text(x0 + i * w + w / 2, y0 + h + 0.16, str(indices[i]),
                    ha="center", va="center", fontsize=8, color="#546E7A")


def arrow(ax, x1, y1, x2, y2, color="#37474F", lw=1.4, rad=0.0, style="-|>", zorder=2):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style, mutation_scale=12,
        color=color, linewidth=lw,
        connectionstyle=f"arc3,rad={rad}", zorder=zorder
    )
    ax.add_patch(arr)


def fig_parallel_reduce():
    fig, ax = plt.subplots(figsize=(10.5, 5.2), facecolor=C_BG)
    ax.set_xlim(-0.8, 9.6)
    ax.set_ylim(-0.3, 4.9)
    ax.axis("off")

    ax.text(4.4, 4.6, "Parallel Reduce: Cây nhị phân giảm dần trên A = [1, 3, 2, 6, 5, 4, 8, 7]",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=C_TEXT)

    # Levels (bottom to top: leaves at y=0.3, root at y=3.6)
    levels = [
        (0.3, [1, 3, 2, 6, 5, 4, 8, 7], [0.5 + i * 1.1 for i in range(8)], C_NODE, C_EDGE),
        (1.4, [4, 8, 9, 15], [1.05 + i * 2.2 for i in range(4)], C_ACTIVE, C_ACTIVE_E),
        (2.5, [12, 24], [2.15, 6.55], C_PURPLE, C_PURPLE_E),
        (3.6, [36], [4.35], C_DONE, C_DONE_E),
    ]

    for li, (y, vals, xs, fc, ec) in enumerate(levels):
        for x, v in zip(xs, vals):
            draw_box(ax, x - 0.38, y, 0.76, 0.56, str(v), fc=fc, ec=ec, bold=True, fontsize=11)
        if li < len(levels) - 1:
            ny, _, nxs, _, _ = levels[li + 1]
            for j, nx in enumerate(nxs):
                arrow(ax, xs[2 * j], y + 0.58, nx - 0.16, ny - 0.02, color="#455A64")
                arrow(ax, xs[2 * j + 1], y + 0.58, nx + 0.16, ny - 0.02, color="#455A64")
                ax.text(nx, (y + 0.58 + ny) / 2 - 0.04, "+", ha="center", va="center",
                        fontsize=10, fontweight="bold", color=C_WARN_E,
                        bbox=dict(boxstyle="circle,pad=0.1", fc="white", ec=C_WARN_E, lw=0.9), zorder=5)

    # Round labels on the left
    labels = [
        (0.58, "Đầu vào\n(n = 8)"),
        (1.68, "Round 1\n(4 phép +)"),
        (2.78, "Round 2\n(2 phép +)"),
        (3.88, "Round 3\n(1 phép +)"),
    ]
    for y, txt in labels:
        ax.text(-0.25, y, txt, ha="center", va="center", fontsize=8.8,
                color=C_DARK, fontweight="bold")

    ax.text(4.4, -0.08,
            "Work W(8) = 4 + 2 + 1 = 7 = n - 1 = Θ(n)   |   Depth D(8) = 3 = log₂(8) = Θ(log n)   |   Parallelism = W/D = Θ(n / log n)",
            ha="center", va="center", fontsize=9.2, color="#37474F",
            bbox=dict(boxstyle="round,pad=0.3", fc=C_GRAY, ec=C_GRAY_E, lw=1))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "parallel_reduce.png"), dpi=160)
    plt.close()


def fig_prefix_sum_dc():
    fig, ax = plt.subplots(figsize=(11, 6.2), facecolor=C_BG)
    ax.set_xlim(-1.0, 9.8)
    ax.set_ylim(-0.3, 6.1)
    ax.axis("off")

    ax.text(4.4, 5.82, "Prefix Sum (Chia để trị scan_r): A = [1, 2, 3, 4, 5, 6, 7, 8]",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=C_TEXT)

    # Phase 1: Reduce sums (node text = sum, subtext = offset)
    ax.text(4.4, 5.38, "Pha 1: reduce(A, n) tính tổng cây con  →  Pha 2: scan_r truyền offset từ gốc xuống lá (song song)",
            ha="center", va="center", fontsize=9.5, color="#455A64")

    levels = [
        (4.25, [("36", "off=0")], [4.35], C_DONE, C_DONE_E),
        (3.15, [("10", "off=0"), ("26", "off=10")], [2.15, 6.55], C_PURPLE, C_PURPLE_E),
        (2.05, [("3", "off=0"), ("7", "off=3"), ("11", "off=10"), ("15", "off=21")],
               [1.05, 3.25, 5.45, 7.65], C_ACTIVE, C_ACTIVE_E),
        (0.95, [("1", "off=0"), ("2", "off=1"), ("3", "off=3"), ("4", "off=6"),
                ("5", "off=10"), ("6", "off=15"), ("7", "off=21"), ("8", "off=28")],
               [0.5 + i * 1.1 for i in range(8)], C_NODE, C_EDGE),
    ]

    for li, (y, items, xs, fc, ec) in enumerate(levels):
        for x, (val, sub) in zip(xs, items):
            draw_box(ax, x - 0.44, y, 0.88, 0.68, f"sum={val}", subtext=sub,
                     fc=fc, ec=ec, bold=True, fontsize=9, subsize=7.8)
        if li < len(levels) - 1:
            ny, _, nxs, _, _ = levels[li + 1]
            for j, x in enumerate(xs):
                lx, rx = nxs[2 * j], nxs[2 * j + 1]
                arrow(ax, x - 0.16, y - 0.02, lx, ny + 0.70, color="#1565C0", lw=1.3)
                arrow(ax, x + 0.16, y - 0.02, rx, ny + 0.70, color="#C62828", lw=1.3)

    # Output row
    B = [1, 3, 6, 10, 15, 21, 28, 36]
    xs_leaf = [0.5 + i * 1.1 for i in range(8)]
    for i, (x, b) in enumerate(zip(xs_leaf, B)):
        arrow(ax, x, 0.93, x, 0.56, color=C_DONE_E, lw=1.3)
        draw_box(ax, x - 0.34, 0.02, 0.68, 0.50, str(b), fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=10.5)

    ax.text(-0.55, 0.27, "B[s] =\noff + A[s]", ha="center", va="center", fontsize=8.5, fontweight="bold", color=C_DONE_E)
    ax.text(-0.55, 4.59, "s=0, t=8", ha="center", va="center", fontsize=8.2, color="#455A64")
    ax.text(-0.55, 3.49, "nút giữa", ha="center", va="center", fontsize=8.2, color="#455A64")
    ax.text(-0.55, 2.39, "cặp 2", ha="center", va="center", fontsize=8.2, color="#455A64")
    ax.text(-0.55, 1.29, "lá A[s]", ha="center", va="center", fontsize=8.2, color="#455A64")

    # Legend for arrows
    ax.text(1.45, 4.95, "Mũi tên xanh: truyền offset giữ nguyên sang con trái", fontsize=8.4, color="#1565C0", ha="center")
    ax.text(7.25, 4.95, "Mũi tên đỏ: truyền offset + leftSum sang con phải", fontsize=8.4, color="#C62828", ha="center")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "prefix_sum_dc.png"), dpi=160)
    plt.close()


def fig_prefix_sum_shrink():
    fig, ax = plt.subplots(figsize=(10.5, 5.5), facecolor=C_BG)
    ax.set_xlim(-1.4, 9.8)
    ax.set_ylim(-0.4, 5.3)
    ax.axis("off")

    ax.text(4.2, 4.95, "Prefix Sum (Giảm kích thước bài toán): In = [1, 2, 3, 4, 5, 6, 7, 8]",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=C_TEXT)

    # Left side: contracting (In -> B -> B2 -> B3)
    draw_array_row(ax, 0.0, 3.8, [1, 2, 3, 4, 5, 6, 7, 8], w=0.62, h=0.52,
                   label="In (n=8):", indices=list(range(8)), colors=[C_NODE] * 8, fontsize=9.5)
    draw_array_row(ax, 0.31, 2.75, [3, 7, 11, 15], w=0.95, h=0.52,
                   label="B (n=4):", indices=list(range(4)), colors=[C_ACTIVE] * 4, ec=C_ACTIVE_E, fontsize=9.5)
    draw_array_row(ax, 0.78, 1.7, [10, 26], w=1.4, h=0.52,
                   label="B' (n=2):", indices=[0, 1], colors=[C_PURPLE] * 2, ec=C_PURPLE_E, fontsize=9.5)
    draw_array_row(ax, 1.48, 0.65, [36], w=1.4, h=0.52,
                   label="B'' (n=1):", indices=[0], colors=[C_DONE], ec=C_DONE_E, fontsize=10)

    ax.text(2.2, 0.15, "Pha thu nhỏ (dòng 3–4):\nB[i] = In[2i] + In[2i+1]",
            ha="center", va="center", fontsize=8.8, color=C_DARK,
            bbox=dict(boxstyle="round,pad=0.25", fc=C_GRAY, ec=C_GRAY_E))

    # Arrows contracting
    for i in range(4):
        arrow(ax, 0.31 + 2 * i * 0.62, 3.78, 0.31 + i * 0.95 + 0.47, 3.31, color="#546E7A", lw=1.1)
        arrow(ax, 0.31 + (2 * i + 1) * 0.62, 3.78, 0.31 + i * 0.95 + 0.47, 3.31, color="#546E7A", lw=1.1)
    for i in range(2):
        arrow(ax, 0.78 + 2 * i * 0.95, 2.73, 0.78 + i * 1.4 + 0.7, 2.26, color="#546E7A", lw=1.1)
        arrow(ax, 0.78 + (2 * i + 1) * 0.95, 2.73, 0.78 + i * 1.4 + 0.7, 2.26, color="#546E7A", lw=1.1)
    arrow(ax, 1.48, 1.68, 2.18, 1.21, color="#546E7A", lw=1.1)
    arrow(ax, 2.88, 1.68, 2.18, 1.21, color="#546E7A", lw=1.1)

    # Right side: expanding (C -> Out)
    draw_array_row(ax, 5.4, 3.8, [1, 3, 6, 10, 15, 21, 28, 36], w=0.52, h=0.52,
                   label="", indices=list(range(8)), colors=[C_DONE] * 8, ec=C_DONE_E, fontsize=9)
    ax.text(7.48, 4.58, "Out (n=8): Kết quả cuối", ha="center", va="center", fontsize=9.5, fontweight="bold", color=C_DONE_E)
    draw_array_row(ax, 5.65, 2.75, [3, 10, 21, 36], w=0.88, h=0.52,
                   label="", indices=list(range(4)), colors=[C_ACTIVE] * 4, ec=C_ACTIVE_E, fontsize=9.5)
    ax.text(7.4, 3.53, "C (n=4)", ha="center", va="center", fontsize=9, fontweight="bold", color=C_ACTIVE_E)
    draw_array_row(ax, 6.1, 1.7, [10, 36], w=1.25, h=0.52,
                   label="", indices=[0, 1], colors=[C_PURPLE] * 2, ec=C_PURPLE_E, fontsize=9.5)
    ax.text(7.35, 2.48, "C' (n=2)", ha="center", va="center", fontsize=9, fontweight="bold", color=C_PURPLE_E)
    draw_array_row(ax, 6.72, 0.65, [36], w=1.25, h=0.52,
                   label="", indices=[0], colors=[C_DONE], ec=C_DONE_E, fontsize=10)

    # Connecting arrow at base case
    arrow(ax, 2.92, 0.91, 6.68, 0.91, color=C_DONE_E, lw=2.0)
    ax.text(4.8, 1.15, "Base case n=1: Out[0] = In[0]", ha="center", va="center",
            fontsize=8.6, fontweight="bold", color=C_DONE_E)

    # Expanding arrows
    for i in range(4):
        cx = 5.65 + i * 0.88 + 0.44
        ox_odd = 5.4 + (2 * i + 1) * 0.52 + 0.26
        arrow(ax, cx, 3.3, ox_odd, 3.78, color=C_DONE_E, lw=1.1)
    for i in range(2):
        cx = 6.1 + i * 1.25 + 0.62
        ox = 5.65 + (2 * i + 1) * 0.88 + 0.44
        arrow(ax, cx, 2.25, ox, 2.73, color=C_ACTIVE_E, lw=1.1)
    arrow(ax, 7.35, 1.2, 7.97, 1.68, color=C_PURPLE_E, lw=1.1)

    ax.text(7.35, 0.15, "Pha mở rộng (0-indexed, dòng 6–9):\nOut[0]=In[0]; lẻ: C[i/2]; chẵn: C[i/2-1]+In[i]",
            ha="center", va="center", fontsize=8.4, color=C_DARK,
            bbox=dict(boxstyle="round,pad=0.25", fc=C_GRAY, ec=C_GRAY_E))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "prefix_sum_shrink.png"), dpi=160)
    plt.close()


def fig_parallel_fibonacci():
    fig, ax = plt.subplots(figsize=(10.8, 5.2), facecolor=C_BG)
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(-0.3, 5.4)
    ax.axis("off")

    ax.text(5.5, 5.1, "Parallel Fibonacci: Cây gọi đệ quy Fork–Join cho F(5) = 5",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=C_TEXT)

    nodes = {
        "5": (5.3, 4.15, "F(5)=5", C_DONE, C_DONE_E),
        "4": (2.9, 3.1, "F(4)=3", C_ACTIVE, C_ACTIVE_E),
        "3r": (7.9, 3.1, "F(3)=2", C_WARN, C_WARN_E),
        "3l": (1.5, 2.05, "F(3)=2", C_ACTIVE, C_ACTIVE_E),
        "2m": (4.3, 2.05, "F(2)=1", C_WARN, C_WARN_E),
        "2r": (7.0, 2.05, "F(2)=1", C_WARN, C_WARN_E),
        "1rr": (8.9, 2.05, "F(1)=1", C_NODE, C_EDGE),
        "2ll": (0.7, 1.0, "F(2)=1", C_ACTIVE, C_ACTIVE_E),
        "1lm": (2.3, 1.0, "F(1)=1", C_NODE, C_EDGE),
        "1ml": (3.7, 1.0, "F(1)=1", C_NODE, C_EDGE),
        "0mr": (4.9, 1.0, "F(0)=0", C_NODE, C_EDGE),
        "1rl": (6.4, 1.0, "F(1)=1", C_NODE, C_EDGE),
        "0rr": (7.6, 1.0, "F(0)=0", C_NODE, C_EDGE),
        "1lll": (0.15, 0.02, "F(1)=1", C_NODE, C_EDGE),
        "0llr": (1.25, 0.02, "F(0)=0", C_NODE, C_EDGE),
    }

    edges = [
        ("5", "4"), ("5", "3r"),
        ("4", "3l"), ("4", "2m"),
        ("3r", "2r"), ("3r", "1rr"),
        ("3l", "2ll"), ("3l", "1lm"),
        ("2m", "1ml"), ("2m", "0mr"),
        ("2r", "1rl"), ("2r", "0rr"),
        ("2ll", "1lll"), ("2ll", "0llr"),
    ]

    for u, v in edges:
        xu, yu, _, _, _ = nodes[u]
        xv, yv, _, _, _ = nodes[v]
        is_crit = u in ("5", "4", "3l", "2ll") and v in ("4", "3l", "2ll", "1lll")
        arrow(ax, xu + 0.45, yu, xv + 0.45, yv + 0.52,
              color=C_ACTIVE_E if is_crit else "#607D8B", lw=2.1 if is_crit else 1.2)

    for k, (x, y, txt, fc, ec) in nodes.items():
        draw_box(ax, x, y, 0.9, 0.5, txt, fc=fc, ec=ec, bold=True, fontsize=8.8)

    # Callout box on right
    ax.text(10.1, 3.6,
            "Nhận xét:\n• 15 lời gọi cho F(5)\n• F(3), F(2), F(1), F(0)\n  bị tính lặp (màu đỏ)\n• Đường găng (vàng):\n  F(5)→F(4)→F(3)→F(2)→F(1)\n  Depth = Θ(n)\n• Work = Θ(φⁿ), φ≈1.618\n• KHÔNG work-efficient!",
            ha="left", va="top", fontsize=8.2, color=C_DARK,
            bbox=dict(boxstyle="round,pad=0.35", fc=C_GRAY, ec=C_GRAY_E))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "parallel_fibonacci.png"), dpi=160)
    plt.close()


def fig_matrix_multiplication():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.6), facecolor=C_BG,
                                   gridspec_kw={"width_ratios": [1.35, 1]})
    # Left: 8-way block decomposition
    ax1.set_xlim(-0.2, 7.2)
    ax1.set_ylim(-0.3, 4.2)
    ax1.axis("off")
    ax1.text(3.5, 3.9, "Phân rã khối đệ quy 8 nhánh (N×N → 8 bài toán N/2×N/2)",
             ha="center", va="center", fontsize=11.5, fontweight="bold", color=C_TEXT)

    def draw_mat(x0, y0, labels, fc_base, ec_base, title):
        ax1.text(x0 + 0.9, y0 + 2.02, title, ha="center", va="center",
                 fontsize=10.5, fontweight="bold", color=C_DARK)
        for r in range(2):
            for c in range(2):
                rect = patches.Rectangle((x0 + c * 0.9, y0 + (1 - r) * 0.9), 0.9, 0.9,
                                         facecolor=fc_base[r][c], edgecolor=ec_base, lw=1.6)
                ax1.add_patch(rect)
                ax1.text(x0 + c * 0.9 + 0.45, y0 + (1 - r) * 0.9 + 0.45, labels[r][c],
                         ha="center", va="center", fontsize=9.8, fontweight="bold", color=C_DARK)

    draw_mat(0.0, 1.5, [["Z₁₁", "Z₁₂"], ["Z₂₁", "Z₂₂"]],
             [[C_DONE, C_DONE], [C_DONE, C_DONE]], C_DONE_E, "Z")
    ax1.text(2.15, 2.4, "=", fontsize=16, fontweight="bold", ha="center", va="center")
    draw_mat(2.5, 1.5, [["X₁₁", "X₁₂"], ["X₂₁", "X₂₂"]],
             [[C_NODE, C_ACTIVE], [C_NODE, C_ACTIVE]], C_EDGE, "X")
    ax1.text(4.65, 2.4, "×", fontsize=16, fontweight="bold", ha="center", va="center")
    draw_mat(5.0, 1.5, [["Y₁₁", "Y₁₂"], ["Y₂₁", "Y₂₂"]],
             [[C_PURPLE, C_PURPLE], [C_WARN, C_WARN]], C_PURPLE_E, "Y")

    formulas = (
        "8 phép nhân ma trận con N/2×N/2 chạy SONG SONG:\n"
        "  Z₁₁ = X₁₁·Y₁₁ + X₁₂·Y₂₁       Z₁₂ = X₁₁·Y₁₂ + X₁₂·Y₂₂\n"
        "  Z₂₁ = X₂₁·Y₁₁ + X₂₂·Y₂₁       Z₂₂ = X₂₁·Y₁₂ + X₂₂·Y₂₂\n"
        "(Lưu ý slide L3 s8 ghi nhầm Z₂₂ = X₂₁Y₁₂ + X₂₂Y₂₁; đúng là X₂₂Y₂₂)"
    )
    ax1.text(3.5, 0.55, formulas, ha="center", va="center", fontsize=8.4, color=C_DARK,
             bbox=dict(boxstyle="round,pad=0.35", fc=C_GRAY, ec=C_GRAY_E))

    # Right: Work vs Depth comparison table-like plot
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis("off")
    ax2.text(5.0, 5.75, "So sánh 4 phiên bản", ha="center", va="center",
             fontsize=11.5, fontweight="bold", color=C_TEXT)

    rows = [
        ("Phiên bản", "Work", "Depth", True),
        ("Tuần tự (3 for)", "Θ(N³)", "Θ(N³)", False),
        ("2 par_for + 1 for", "Θ(N³)", "Θ(N)", False),
        ("3 par_for + reduce", "Θ(N³)", "Θ(log N)", False),
        ("8-way D&C\n(cộng ma trận song song)", "Θ(N³)", "Θ(log N) / Θ(log² N)*", False),
    ]
    ys = [4.75, 3.85, 2.95, 2.05, 1.0]
    for (name, w, d, hdr), y in zip(rows, ys):
        fc = C_EDGE if hdr else C_NODE
        tc = "white" if hdr else C_DARK
        h = 0.72 if "\n" not in name else 0.92
        rect = patches.Rectangle((0.1, y - h / 2), 4.1, h, fc=fc, ec="#90A4AE", lw=1)
        ax2.add_patch(rect)
        rect = patches.Rectangle((4.2, y - h / 2), 2.1, h, fc=fc, ec="#90A4AE", lw=1)
        ax2.add_patch(rect)
        rect = patches.Rectangle((6.3, y - h / 2), 3.6, h, fc=fc, ec="#90A4AE", lw=1)
        ax2.add_patch(rect)
        ax2.text(2.15, y, name, ha="center", va="center", fontsize=8.3, color=tc, fontweight="bold" if hdr else "normal")
        ax2.text(5.25, y, w, ha="center", va="center", fontsize=8.8, color=tc, fontweight="bold" if hdr else "normal")
        ax2.text(8.1, y, d, ha="center", va="center", fontsize=8.2, color=tc, fontweight="bold" if hdr else "normal")

    ax2.text(5.0, 0.25, "*Slide L3 s18 phân tích D(N) = O(log N) + D(N/2) = Θ(log² N)",
             ha="center", va="center", fontsize=7.6, style="italic", color="#546E7A")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "matrix_multiplication.png"), dpi=160)
    plt.close()


def fig_flatten():
    fig, ax = plt.subplots(figsize=(11.2, 5.2), facecolor=C_BG)
    ax.set_xlim(-1.6, 10.6)
    ax.set_ylim(-0.3, 5.2)
    ax.axis("off")

    ax.text(4.5, 4.9, "Flatten song song (L3 s23): Gộp mảng 2D không đều bằng scan_exclusive",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=C_TEXT)

    sub_arrays = [
        ("A[0]", ["a0", "a1", "a2"], "#BBDEFB"),
        ("A[1]", ["b0", "b1", "b2", "b3", "b4"], "#FFE082"),
        ("A[2]", ["c0", "c1"], "#C8E6C9"),
        ("A[3]", ["d0", "d1", "d2"], "#E1BEE7"),
        ("A[4]", ["e0", "e1", "e2", "e3"], "#FFCDD2"),
    ]

    # Step 1: A[i]
    x = 0.2
    ax.text(-0.2, 3.85, "Bước 0\nA[i]:", ha="right", va="center", fontsize=9.5, fontweight="bold", color=C_DARK)
    for label, vals, col in sub_arrays:
        w = 0.44 * len(vals)
        draw_array_row(ax, x, 3.55, vals, w=0.44, h=0.48, colors=[col] * len(vals), fontsize=8)
        ax.text(x + w / 2, 4.18, f"{label} (len={len(vals)})", ha="center", va="center", fontsize=8, color="#37474F")
        x += w + 0.35

    # Step 2: S[i]
    draw_array_row(ax, 0.2, 2.55, [3, 5, 2, 3, 4], w=1.0, h=0.52,
                   label="S[i] = |A[i]|:", indices=[0, 1, 2, 3, 4],
                   colors=["#BBDEFB", "#FFE082", "#C8E6C9", "#E1BEE7", "#FFCDD2"], fontsize=10)
    ax.text(6.6, 2.81, "← dòng 2: parallel_for tính kích thước (Work O(n), Depth O(1))",
            ha="left", va="center", fontsize=8.4, color="#37474F")

    # Step 3: offset
    draw_array_row(ax, 0.2, 1.55, [0, 3, 8, 10, 13], w=1.0, h=0.52,
                   label="offset = scan_excl(S):", indices=[0, 1, 2, 3, 4],
                   colors=["#BBDEFB", "#FFE082", "#C8E6C9", "#E1BEE7", "#FFCDD2"], fontsize=10)
    ax.text(6.6, 1.81, "← dòng 3: scan_exclusive (Work O(n), Depth O(log n))",
            ha="left", va="center", fontsize=8.4, color="#37474F")

    # Step 4: B
    B = ["a0", "a1", "a2", "b0", "b1", "b2", "b3", "b4", "c0", "c1", "d0", "d1", "d2", "e0", "e1", "e2", "e3"]
    B_cols = (["#BBDEFB"] * 3 + ["#FFE082"] * 5 + ["#C8E6C9"] * 2 + ["#E1BEE7"] * 3 + ["#FFCDD2"] * 4)
    draw_array_row(ax, 0.2, 0.45, B, w=0.54, h=0.54, label="Mảng B (m=17):",
                   indices=list(range(17)), colors=B_cols, fontsize=8.2)
    ax.text(4.8, 0.05, "Ví dụ vị trí (dòng 4–7):  b2 = A[1][2] → B[offset[1] + 2] = B[3 + 2] = B[5]   |   e1 = A[4][1] → B[offset[4] + 1] = B[13 + 1] = B[14]",
            ha="center", va="center", fontsize=8.6, color=C_DARK,
            bbox=dict(boxstyle="round,pad=0.25", fc=C_GRAY, ec=C_GRAY_E))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "flatten.png"), dpi=160)
    plt.close()


def fig_tableau_edit_distance():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.9), facecolor=C_BG,
                                   gridspec_kw={"width_ratios": [1.25, 1.0]})

    # Left: Edit Distance DP table (exact L3 s26)
    A = "atcacac"
    B = "tcat"
    m, n = len(B), len(A)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if B[i - 1] == A[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1)

    ax1.set_xlim(-0.5, n + 1.5)
    ax1.set_ylim(-0.5, m + 1.8)
    ax1.axis("off")
    ax1.text((n + 1) / 2, m + 1.5, "Bảng DP Edit Distance (L3 s26): A='atcacac', B='tcat'",
             ha="center", va="center", fontsize=10.5, fontweight="bold", color=C_TEXT)

    for j, ch in enumerate(["ε"] + list(A)):
        ax1.text(j + 0.5, m + 0.85, ch, ha="center", va="center", fontsize=10, fontweight="bold", color=C_EDGE)
    for i, ch in enumerate(["ε"] + list(B)):
        ax1.text(-0.25, m - i + 0.25, ch, ha="center", va="center", fontsize=10, fontweight="bold", color=C_WARN_E)

    for i in range(m + 1):
        for j in range(n + 1):
            y = m - i
            fc = C_DONE if (i == m and j == n) else (C_NODE if (i == 0 or j == 0) else "#FFFFFF")
            if i > 0 and j > 0 and B[i - 1] == A[j - 1]:
                fc = C_ACTIVE
            rect = patches.Rectangle((j + 0.05, y - 0.15), 0.9, 0.8, facecolor=fc, edgecolor="#78909C", lw=1.1)
            ax1.add_patch(rect)
            ax1.text(j + 0.5, y + 0.25, str(dp[i][j]), ha="center", va="center",
                     fontsize=10, fontweight="bold" if (i == m and j == n) else "normal", color=C_DARK)

    ax1.text((n + 1) / 2, -0.35, "Ô vàng: A[j] == B[i] (giữ nguyên, đường chéo)   |   Đáp án S[4][7] = " + str(dp[m][n]),
             ha="center", va="center", fontsize=8.4, color=C_DARK)

    # Right: 4-way vs 9-way D&C wavefronts
    ax2.set_xlim(-0.2, 7.6)
    ax2.set_ylim(-0.6, 4.4)
    ax2.axis("off")
    ax2.text(3.7, 4.05, "Chia để trị theo đợt chéo (Wavefront)", ha="center", va="center",
             fontsize=10.5, fontweight="bold", color=C_TEXT)

    # 4-way (2x2)
    ax2.text(1.45, 3.48, "4-way D&C (3 đợt)\nD(n) = 3D(n/2) ≈ Θ(n^1.59)", ha="center", va="center", fontsize=8.5, color=C_DARK)
    colors4 = [[("#BBDEFB", "1"), ("#FFE082", "2")],
               [("#FFE082", "2"), ("#C8E6C9", "3")]]
    for r in range(2):
        for c in range(2):
            fc, lbl = colors4[r][c]
            rect = patches.Rectangle((0.3 + c * 1.15, 1.0 + (1 - r) * 1.0), 1.1, 0.95, fc=fc, ec=C_EDGE, lw=1.4)
            ax2.add_patch(rect)
            ax2.text(0.85 + c * 1.15, 1.48 + (1 - r) * 1.0, f"Đợt {lbl}", ha="center", va="center", fontsize=9.5, fontweight="bold")
    ax2.text(1.45, 0.55, "Parallelism = Ω(n^0.41)", ha="center", va="center", fontsize=8.4, color="#37474F")

    # 9-way (3x3)
    ax2.text(5.5, 3.48, "9-way D&C (5 đợt)\nD(n) = 5D(n/3) ≈ Θ(n^1.47)", ha="center", va="center", fontsize=8.5, color=C_DARK)
    wave_cols = ["#BBDEFB", "#FFE082", "#E1BEE7", "#FFCDD2", "#C8E6C9"]
    for r in range(3):
        for c in range(3):
            w = r + c
            rect = patches.Rectangle((3.9 + c * 1.05, 0.98 + (2 - r) * 0.68), 1.0, 0.64,
                                     fc=wave_cols[w], ec=C_EDGE, lw=1.2)
            ax2.add_patch(rect)
            ax2.text(4.4 + c * 1.05, 1.3 + (2 - r) * 0.68, f"Đợt {w+1}", ha="center", va="center", fontsize=8.6, fontweight="bold")
    ax2.text(5.5, 0.55, "Parallelism = Ω(n^0.53)", ha="center", va="center", fontsize=8.4, color="#37474F")

    ax2.text(3.7, -0.15, "Cả 2 đều có Work W(n) = Θ(n²) — chia càng mịn Depth càng nhỏ nhưng cache kém hơn",
             ha="center", va="center", fontsize=8.2, color="#455A64",
             bbox=dict(boxstyle="round,pad=0.25", fc=C_GRAY, ec=C_GRAY_E))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "tableau_edit_distance.png"), dpi=160)
    plt.close()


def fig_parallel_filter():
    fig, ax = plt.subplots(figsize=(10.8, 4.9), facecolor=C_BG)
    ax.set_xlim(-1.8, 9.6)
    ax.set_ylim(-0.3, 4.9)
    ax.axis("off")

    ax.text(3.9, 4.58, "Parallel Filter / Partition (L4 s19–21): A = [6, 2, 9, 4, 1, 3, 5, 8, 7, 0], pivot = 6",
            ha="center", va="center", fontsize=12, fontweight="bold", color=C_TEXT)

    A = [6, 2, 9, 4, 1, 3, 5, 8, 7, 0]
    flag = [0, 1, 0, 1, 1, 1, 1, 0, 0, 1]
    scan1 = [0, 1, 1, 2, 3, 4, 5, 5, 5, 6]
    scan2 = [1, 1, 2, 2, 2, 2, 2, 3, 4, 4]
    fcols = [C_DONE if f == 1 else C_WARN for f in flag]

    draw_array_row(ax, 0.2, 3.55, A, w=0.82, h=0.55, label="A (n=10):", indices=list(range(1, 11)), colors=fcols)
    draw_array_row(ax, 0.2, 2.7, flag, w=0.82, h=0.5, label="flag (A[i]<6):", colors=fcols)
    draw_array_row(ax, 0.2, 1.9, scan1, w=0.82, h=0.5, label="scan1 = scan(flag):", colors=[C_NODE] * 10)
    draw_array_row(ax, 0.2, 1.1, scan2, w=0.82, h=0.5, label="scan2[i] = i - scan1[i]:", colors=[C_PURPLE] * 10, ec=C_PURPLE_E)

    # Packed output
    packed = [2, 4, 1, 3, 5, 0, 6, 9, 8, 7]
    pcols = [C_DONE] * 6 + [C_WARN] * 4
    draw_array_row(ax, 0.2, 0.12, packed, w=0.82, h=0.55, label="B (kết quả pack):", colors=pcols)
    ax.axvline(0.2 + 6 * 0.82, ymin=0.05, ymax=0.22, color=C_DARK, lw=2.5, ls="--")
    ax.text(2.65, -0.15, "Phần < 6 (6 phần tử, flag=1)", ha="center", va="center", fontsize=8.5, fontweight="bold", color=C_DONE_E)
    ax.text(6.75, -0.15, "Phần ≥ 6 (4 phần tử, flag=0)", ha="center", va="center", fontsize=8.5, fontweight="bold", color=C_WARN_E)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "parallel_filter.png"), dpi=160)
    plt.close()


def fig_parallel_quicksort():
    fig, ax = plt.subplots(figsize=(11, 5.2), facecolor=C_BG)
    ax.set_xlim(-0.2, 11.2)
    ax.set_ylim(-0.3, 5.2)
    ax.axis("off")

    ax.text(5.5, 4.9, "Parallel Quicksort dùng Filter Partition trên [6, 2, 9, 4, 1, 3, 5, 8, 7, 0]",
            ha="center", va="center", fontsize=12, fontweight="bold", color=C_TEXT)

    # Level 0
    draw_box(ax, 3.3, 3.85, 4.4, 0.6, "[6, 2, 9, 4, 1, 3, 5, 8, 7, 0]  (pivot = 6)",
             fc=C_ACTIVE, ec=C_ACTIVE_E, bold=True, fontsize=9.5)

    # Level 1
    draw_box(ax, 0.8, 2.7, 3.4, 0.58, "[2, 4, 1, 3, 5, 0]  (pivot = 2)",
             fc=C_NODE, ec=C_EDGE, bold=True, fontsize=9)
    draw_box(ax, 5.1, 2.7, 0.7, 0.58, "[6]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9.5)
    draw_box(ax, 6.7, 2.7, 3.0, 0.58, "[9, 8, 7]  (pivot = 8)",
             fc=C_NODE, ec=C_EDGE, bold=True, fontsize=9)
    arrow(ax, 4.5, 3.83, 2.5, 3.3, color=C_EDGE)
    arrow(ax, 5.5, 3.83, 5.45, 3.3, color=C_DONE_E)
    arrow(ax, 6.5, 3.83, 8.2, 3.3, color=C_EDGE)

    # Level 2
    draw_box(ax, 0.2, 1.55, 1.5, 0.52, "[1, 0]  (p=1)", fc=C_PURPLE, ec=C_PURPLE_E, bold=True, fontsize=8.7)
    draw_box(ax, 1.9, 1.55, 0.6, 0.52, "[2]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    draw_box(ax, 2.7, 1.55, 2.0, 0.52, "[4, 3, 5]  (p=4)", fc=C_PURPLE, ec=C_PURPLE_E, bold=True, fontsize=8.7)
    draw_box(ax, 6.5, 1.55, 0.7, 0.52, "[7]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    draw_box(ax, 7.6, 1.55, 0.7, 0.52, "[8]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    draw_box(ax, 8.7, 1.55, 0.7, 0.52, "[9]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    arrow(ax, 1.9, 2.68, 0.95, 2.09, color=C_PURPLE_E)
    arrow(ax, 2.5, 2.68, 2.2, 2.09, color=C_DONE_E)
    arrow(ax, 3.2, 2.68, 3.7, 2.09, color=C_PURPLE_E)
    arrow(ax, 7.7, 2.68, 6.85, 2.09, color=C_DONE_E)
    arrow(ax, 8.2, 2.68, 7.95, 2.09, color=C_DONE_E)
    arrow(ax, 8.7, 2.68, 9.05, 2.09, color=C_DONE_E)

    # Level 3
    draw_box(ax, 0.2, 0.6, 0.65, 0.48, "[0]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    draw_box(ax, 1.0, 0.6, 0.65, 0.48, "[1]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    draw_box(ax, 2.6, 0.6, 0.65, 0.48, "[3]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    draw_box(ax, 3.38, 0.6, 0.65, 0.48, "[4]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    draw_box(ax, 4.16, 0.6, 0.65, 0.48, "[5]", fc=C_DONE, ec=C_DONE_E, bold=True, fontsize=9)
    arrow(ax, 0.7, 1.53, 0.52, 1.1, color=C_DONE_E)
    arrow(ax, 1.15, 1.53, 1.32, 1.1, color=C_DONE_E)
    arrow(ax, 3.2, 1.53, 2.92, 1.1, color=C_DONE_E)
    arrow(ax, 3.7, 1.53, 3.7, 1.1, color=C_DONE_E)
    arrow(ax, 4.2, 1.53, 4.48, 1.1, color=C_DONE_E)

    ax.text(5.5, 0.1, "Kết quả cuối: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]   |   Mỗi tầng: partition O(n) work, O(log n) depth   |   Tổng: W = O(n log n), D = O(log² n) kỳ vọng",
            ha="center", va="center", fontsize=8.8, color=C_DARK,
            bbox=dict(boxstyle="round,pad=0.28", fc=C_GRAY, ec=C_GRAY_E))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "parallel_quicksort.png"), dpi=160)
    plt.close()


def fig_parallel_mergesort():
    fig, ax = plt.subplots(figsize=(11, 5.0), facecolor=C_BG)
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-0.3, 4.8)
    ax.axis("off")

    ax.text(5.0, 4.5, "Parallel Merge (L4 s26–28): A' = [2, 3, 4, 6, 9] và B' = [0, 1, 5, 7, 8]",
            ha="center", va="center", fontsize=12, fontweight="bold", color=C_TEXT)

    # Top arrays
    draw_array_row(ax, 0.5, 3.45, [2, 3, 4, 6, 9], w=0.72, h=0.55, label="A' (n₁=5):",
                   indices=[0, 1, 2, 3, 4], colors=[C_NODE, C_NODE, C_ACTIVE, C_PURPLE, C_PURPLE])
    draw_array_row(ax, 5.9, 3.45, [0, 1, 5, 7, 8], w=0.72, h=0.55, label="B' (n₂=5):",
                   indices=[0, 1, 2, 3, 4], colors=[C_NODE, C_NODE, C_PURPLE, C_PURPLE, C_PURPLE])

    ax.text(2.3, 3.12, "m = ⌊5/2⌋ = 2  →  A'[2] = 4", ha="center", va="center", fontsize=8.4,
            fontweight="bold", color=C_ACTIVE_E,
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9), zorder=6)
    arrow(ax, 2.66, 3.43, 7.34, 3.43, color=C_WARN_E, lw=1.6, rad=0.22)
    ax.text(5.0, 2.74, "binary_search(B', 4) → m₂ = 2 phần tử < 4", ha="center", va="center",
            fontsize=8.4, fontweight="bold", color=C_WARN_E,
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9), zorder=6)

    # Two parallel subproblems
    draw_box(ax, 0.3, 1.48, 3.7, 0.9,
             "Bài toán con 1 (song song):\nMerge([2, 3], [0, 1]) → [0, 1, 2, 3]",
             fc=C_NODE, ec=C_EDGE, bold=True, fontsize=9.2)
    draw_box(ax, 4.5, 1.48, 1.15, 0.9,
             "Ghi trực tiếp:\nC[4] = 4",
             fc=C_ACTIVE, ec=C_ACTIVE_E, bold=True, fontsize=9.2)
    draw_box(ax, 6.1, 1.48, 3.9, 0.9,
             "Bài toán con 2 (song song):\nMerge([6, 9], [5, 7, 8]) → [5, 6, 7, 8, 9]",
             fc=C_PURPLE, ec=C_PURPLE_E, bold=True, fontsize=9.2)

    arrow(ax, 1.2, 3.42, 2.15, 2.4, color=C_EDGE)
    arrow(ax, 6.6, 3.42, 2.15, 2.4, color=C_EDGE)
    arrow(ax, 2.3, 3.42, 5.05, 2.4, color=C_ACTIVE_E)
    arrow(ax, 3.4, 3.42, 8.05, 2.4, color=C_PURPLE_E)
    arrow(ax, 8.4, 3.42, 8.05, 2.4, color=C_PURPLE_E)

    # Merged output C
    C = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    ccols = [C_NODE] * 4 + [C_ACTIVE] + [C_PURPLE] * 5
    draw_array_row(ax, 1.35, 0.32, C, w=0.72, h=0.55, label="Mảng C:", indices=list(range(10)), colors=ccols)

    ax.text(5.0, -0.08, "Parallel Merge: Work O(n), Depth O(log² n) [cải tiến O(log n)]   |   Parallel Mergesort: O(log n) tầng → W = O(n log n), D = O(log³ n) [cải tiến O(log² n)]",
            ha="center", va="center", fontsize=8.3, color=C_DARK,
            bbox=dict(boxstyle="round,pad=0.25", fc=C_GRAY, ec=C_GRAY_E))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "parallel_mergesort.png"), dpi=160)
    plt.close()


def fig_deterministic_knuth_shuffle():
    fig, ax = plt.subplots(figsize=(11, 5.4), facecolor=C_BG)
    ax.set_xlim(-1.4, 9.2)
    ax.set_ylim(-0.35, 5.25)
    ax.axis("off")

    ax.text(3.9, 4.95, "Deterministic Parallel Knuth Shuffle (L5 s38–40): Vòng 1 dùng Priority Write",
            ha="center", va="center", fontsize=12, fontweight="bold", color=C_TEXT)

    A0 = ["a", "b", "c", "d", "e", "f", "g", "h"]
    H = [1, 1, 2, 4, 2, 3, 4, 2]
    R = [2, 8, 6, 7, 5, 6, 7, 8]
    # Note: In round 1, swaps with R[i]==i and R[H[i]]==i:
    # i=8: H[8]=2, R[8]=8, R[2]=8 -> WIN! swap(A[8], A[2]) -> h <-> b
    # i=7: H[7]=4, R[7]=7, R[4]=7 -> WIN! swap(A[7], A[4]) -> g <-> d
    # i=6: H[6]=3, R[6]=6, R[3]=6 -> WIN! swap(A[6], A[3]) -> f <-> c
    # Others blocked!
    A1 = ["a", "h", "f", "g", "e", "c", "d", "b"]
    win_cols = [C_GRAY, C_DONE, C_ACTIVE, C_PURPLE, C_GRAY, C_ACTIVE, C_PURPLE, C_DONE]

    draw_array_row(ax, 0.4, 3.85, H, w=0.92, h=0.50, label="H[i] (random 1..i):",
                   indices=list(range(1, 9)), colors=[C_NODE] * 8)
    draw_array_row(ax, 0.4, 3.00, A0, w=0.92, h=0.52, label="A ban đầu:", colors=[C_NODE] * 8)
    draw_array_row(ax, 0.4, 1.50, R, w=0.92, h=0.52, label="R (max priority):", colors=win_cols)

    # Arcs showing winning swaps in round 1 (cleanly in the gap between A0 and R)
    for (i, j, col, rad) in [(8, 2, C_DONE_E, -0.22), (7, 4, C_PURPLE_E, -0.20), (6, 3, C_ACTIVE_E, -0.18)]:
        x1 = 0.4 + (i - 1) * 0.92 + 0.46
        x2 = 0.4 + (j - 1) * 0.92 + 0.46
        arrow(ax, x1, 2.98, x2, 2.98, color=col, lw=2.0, rad=rad, style="<|-|>", zorder=5)

    draw_array_row(ax, 0.4, 0.65, A1, w=0.92, h=0.52, label="A sau vòng 1:", colors=win_cols)

    ax.text(3.9, 0.08,
            "Thắng vòng 1 (R[i]=i và R[H[i]]=i): (8,2) b↔h  |  (7,4) d↔g  |  (6,3) c↔f   •   Bị chặn: i=5, 4, 3, 2, 1\n"
            "(Số vòng: Θ(log n) w.h.p.   •   Tổng Work: O(n), Span: O(log n) w.h.p. — ghi chú khác biệt nhẹ ở slide L5 s40)",
            ha="center", va="center", fontsize=8.3, color=C_DARK,
            bbox=dict(boxstyle="round,pad=0.3", fc=C_GRAY, ec=C_GRAY_E))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "deterministic_knuth_shuffle.png"), dpi=160)
    plt.close()


if __name__ == "__main__":
    funcs = [
        fig_parallel_reduce,
        fig_prefix_sum_dc,
        fig_prefix_sum_shrink,
        fig_parallel_fibonacci,
        fig_matrix_multiplication,
        fig_flatten,
        fig_tableau_edit_distance,
        fig_parallel_filter,
        fig_parallel_quicksort,
        fig_parallel_mergesort,
        fig_deterministic_knuth_shuffle,
    ]
    for fn in funcs:
        fn()
        print(f"Generated {fn.__name__.replace('fig_', '')}.png")
    print(f"Total: {len(funcs)} figures saved to {OUT_DIR}")

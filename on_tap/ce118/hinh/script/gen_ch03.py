#!/usr/bin/env python3
"""Generate figures for CE118 Chapter 3 (Register Transfer Specification & Design)."""
import pathlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import networkx as nx

OUT = pathlib.Path(__file__).resolve().parent.parent
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def fig9_asm_sra():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(11.2, 6.2), gridspec_kw={"width_ratios": [1.0, 1.35]})

    # Left: 3 basic ASM symbols (Ch.3 P1, p13)
    axL.set_xlim(0, 6)
    axL.set_ylim(0, 8)
    axL.axis("off")
    axL.set_title("3 ký hiệu cơ bản của biểu đồ ASM\n(Ch.3 P1, p13)", fontsize=10.8, fontweight="bold")

    # State box
    r1 = patches.Rectangle((1.2, 5.9), 3.6, 1.15, fc="#dbeafe", ec="#1d4ed8", lw=2)
    axL.add_patch(r1)
    axL.text(0.95, 6.95, "s0", ha="right", va="center", fontsize=9.5, fontweight="bold", color="#1e3a8a")
    axL.text(3.0, 6.47, "State Box\n(Lệnh RT / ngõ ra Moore)", ha="center", va="center", fontsize=8.8, fontweight="bold")
    axL.text(3.0, 5.5, "Mỗi State Box ứng đúng 1 chu kỳ clock", ha="center", fontsize=7.8, color="#475569")

    # Decision box
    d_pts = np.array([[3.0, 4.8], [4.5, 4.15], [3.0, 3.5], [1.5, 4.15]])
    axL.add_patch(patches.Polygon(d_pts, closed=True, fc="#fef3c7", ec="#b45309", lw=2))
    axL.text(3.0, 4.15, "Condition?\n(Decision Box)", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#92400e")
    axL.text(1.3, 4.35, "0", fontsize=8.5, fontweight="bold", color="#92400e")
    axL.text(4.7, 4.35, "1", fontsize=8.5, fontweight="bold", color="#92400e")
    axL.text(3.0, 3.12, "Kiểm tra tín hiệu điều khiển / trạng thái (STAT)", ha="center", fontsize=7.8, color="#475569")

    # Conditional output box
    r3 = FancyBboxPatch((1.2, 1.35), 3.6, 1.05, boxstyle="round,pad=0.05,rounding_size=0.45",
                        fc="#dcfce7", ec="#15803d", lw=2)
    axL.add_patch(r3)
    axL.text(3.0, 1.88, "Conditional Output Box\n(Ngõ ra Mealy)", ha="center", va="center", fontsize=8.6, fontweight="bold", color="#166534")
    axL.text(3.0, 0.9, "Thực thi chỉ khi đi qua nhánh điều kiện tương ứng", ha="center", fontsize=7.8, color="#475569")

    # Right: Full ASM chart for SRA (Ch.3 P2, p3)
    axR.set_xlim(0, 8)
    axR.set_ylim(-0.3, 8.7)
    axR.axis("off")
    axR.set_title("Biểu đồ ASM: Xấp xỉ căn bậc hai (SRA)\n$\\sqrt{a^2+b^2} \\approx \\max(0.875x + 0.5y,\\, x)$ (Ch.3 P2, p3)", fontsize=10.5, fontweight="bold")

    states = [
        (7.7, "s0", "a = In1\nb = In2"),
        (5.55, "s1", "t1 = |a|\nt2 = |b|"),
        (4.55, "s2", "x = max(t1, t2)\ny = min(t1, t2)"),
        (3.55, "s3", "t3 = x >> 3\nt4 = y >> 1"),
        (2.60, "s4", "t5 = x − t3"),
        (1.75, "s5", "t6 = t4 + t5"),
        (0.90, "s6", "t7 = max(t6, x)"),
        (0.05, "s7", "Done = 1;  Out = t7"),
    ]
    bw, bh = 3.5, 0.62
    cx = 4.0
    for y, sname, body in states:
        fc = "#dcfce7" if sname == "s7" else "#dbeafe"
        ec = "#15803d" if sname == "s7" else "#1d4ed8"
        axR.add_patch(patches.Rectangle((cx - bw / 2, y), bw, bh, fc=fc, ec=ec, lw=1.6))
        axR.text(cx - bw / 2 - 0.18, y + bh / 2, sname, ha="right", va="center", fontsize=9.2, fontweight="bold", color="#1e3a8a")
        axR.text(cx, y + bh / 2, body, ha="center", va="center", fontsize=8.0, fontweight="bold")

    # Decision box Start after s0
    dy = 6.95
    d_pts2 = np.array([[cx, dy + 0.42], [cx + 1.15, dy], [cx, dy - 0.42], [cx - 1.15, dy]])
    axR.add_patch(patches.Polygon(d_pts2, closed=True, fc="#fef3c7", ec="#b45309", lw=1.6))
    axR.text(cx, dy, "Start?", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#92400e")
    axR.annotate("", xy=(cx, dy + 0.42), xytext=(cx, 7.7), arrowprops=dict(arrowstyle="-|>", lw=1.4, color="#334155"))
    axR.annotate("", xy=(cx, 5.55 + bh), xytext=(cx, dy - 0.42), arrowprops=dict(arrowstyle="-|>", lw=1.4, color="#334155"))
    axR.text(cx + 0.16, 6.38, "1", fontsize=8.2, fontweight="bold", color="#15803d")
    # Loop Start=0 back to s0
    axR.plot([cx + 1.15, cx + 2.35, cx + 2.35, cx], [dy, dy, 8.48, 8.48], color="#b45309", lw=1.4)
    axR.annotate("", xy=(cx, 7.7 + bh), xytext=(cx, 8.48), arrowprops=dict(arrowstyle="-|>", lw=1.4, color="#b45309"))
    axR.text(cx + 1.35, dy + 0.15, "0", fontsize=8.2, fontweight="bold", color="#b45309")

    # Straight arrows between s1..s7
    for i in range(1, len(states) - 1):
        y_top = states[i][0]
        y_bot = states[i + 1][0] + bh
        axR.annotate("", xy=(cx, y_bot), xytext=(cx, y_top), arrowprops=dict(arrowstyle="-|>", lw=1.3, color="#334155"))

    # Loop s7 -> s0
    axR.plot([cx - bw / 2, 1.35, 1.35, cx], [0.05 + bh / 2, 0.05 + bh / 2, 8.48, 8.48], color="#334155", lw=1.3, linestyle="--")

    fig.tight_layout()
    fig.savefig(OUT / "c03_asm_sra.png", dpi=170)
    plt.close(fig)


def fig10_left_edge_sra():
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    # Sorted variable lifetimes for SRA (Ch.3 P2, p10-11)
    # Variable: (name, start_state, end_state, reg_assigned, color)
    vars_info = [
        ("a",  1, 1, "R1", "#2563eb"),
        ("b",  1, 1, "R2", "#16a34a"),
        ("t1", 2, 2, "R1", "#2563eb"),
        ("t2", 2, 2, "R2", "#16a34a"),
        ("x",  3, 6, "R1", "#2563eb"),
        ("y",  3, 3, "R2", "#16a34a"),
        ("t4", 4, 5, "R2", "#16a34a"),
        ("t3", 4, 4, "R3", "#d97706"),
        ("t5", 5, 5, "R3", "#d97706"),
        ("t6", 6, 6, "R2", "#16a34a"),
        ("t7", 7, 7, "R1", "#2563eb"),
    ]
    n = len(vars_info)
    for i, (name, s, e, reg, col) in enumerate(vars_info):
        y = n - 1 - i
        ax.barh(y, e - s + 0.84, left=s - 0.42, height=0.62, color=col, alpha=0.88, edgecolor="#1e293b", lw=1.0)
        ax.text((s + e) / 2, y, f"{reg}", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")

    ax.set_yticks(range(n))
    ax.set_yticklabels([v[0] for v in reversed(vars_info)], fontsize=10, fontweight="bold")
    ax.set_xticks(range(1, 8))
    ax.set_xticklabels([f"s{k}" for k in range(1, 8)], fontsize=10, fontweight="bold")
    ax.set_xlim(0.4, 7.6)
    ax.grid(axis="x", linestyle="--", alpha=0.5)
    ax.set_xlabel("Trạng thái sống (Lifetime) — cột s1..s7 (biến sống từ sau lúc ghi đến hết lúc đọc cuối)", fontsize=9.8)
    ax.set_ylabel("Biến (đã sắp xếp\ntheo Left-Edge)", fontsize=9.8, fontweight="bold")

    # Legend for registers
    leg = [
        patches.Patch(color="#2563eb", label="R1 = {a, t1, x, t7}"),
        patches.Patch(color="#16a34a", label="R2 = {b, t2, y, t4, t6}"),
        patches.Patch(color="#d97706", label="R3 = {t3, t5}"),
    ]
    ax.legend(handles=leg, loc="lower left", fontsize=9.2, framealpha=0.95)
    # Peak live count annotation
    ax.text(4.5, 10.62, "Tối đa 3 biến sống cùng lúc (ở s4, s5) → cần tối thiểu 3 thanh ghi",
            ha="center", va="bottom", fontsize=9.2, fontweight="bold", color="#991b1b",
            bbox=dict(boxstyle="round,pad=0.3", fc="#fee2e2", ec="#dc2626"))
    ax.set_ylim(-0.7, 11.2)
    ax.set_title("Thuật toán Left-Edge chia sẻ thanh ghi cho bài toán SRA (Ch.3 P2, p10–11)",
                 fontsize=12, fontweight="bold", pad=12)
    fig.tight_layout()
    fig.savefig(OUT / "c03_left_edge_sra.png", dpi=170)
    plt.close(fig)


def fig11_compat_graph_sra():
    fig, ax = plt.subplots(figsize=(9.2, 5.4))
    G = nx.Graph()
    nodes = ["a", "b", "t1", "t2", "x", "y", "t3", "t4", "t5", "t6", "t7"]
    G.add_nodes_from(nodes)

    # Non-overlapping incompatibility edges (dashed red) based on lifetimes in fig10
    lifetimes = {
        "a": (1, 1), "b": (1, 1), "t1": (2, 2), "t2": (2, 2),
        "x": (3, 6), "y": (3, 3), "t3": (4, 4), "t4": (4, 5),
        "t5": (5, 5), "t6": (6, 6), "t7": (7, 7),
    }
    incompat = []
    for i, u in enumerate(nodes):
        for v in nodes[i + 1:]:
            if max(lifetimes[u][0], lifetimes[v][0]) <= min(lifetimes[u][1], lifetimes[v][1]):
                incompat.append((u, v))

    # Final graph-partitioning groups from Ch.3 P2 p16-17:
    # R1 = {a, t1, x, t7}, R2 = {b, t2, y, t3, t5, t6}, R3 = {t4}
    color_map = {}
    for n in ["a", "t1", "x", "t7"]:
        color_map[n] = "#2563eb"
    for n in ["b", "t2", "y", "t3", "t5", "t6"]:
        color_map[n] = "#16a34a"
    color_map["t4"] = "#d97706"

    pos = {
        "a": (0.2, 2.2), "t1": (1.5, 2.6), "x": (3.0, 2.6), "t7": (4.5, 2.2),
        "b": (0.2, 0.9), "t2": (1.3, 0.5), "y": (2.3, 0.9), "t3": (3.3, 0.4),
        "t5": (4.3, 0.8), "t6": (5.0, 1.4), "t4": (3.0, 1.55),
    }

    # Priority edges (solid) inside merged groups
    prio_edges = [
        ("a", "t1"), ("t1", "x"), ("x", "t7"),
        ("b", "t2"), ("t2", "y"), ("y", "t3"), ("t3", "t5"), ("t5", "t6"),
    ]
    nx.draw_networkx_edges(G, pos, edgelist=incompat, style="dashed", edge_color="#dc2626", width=1.6, alpha=0.75, ax=ax)
    nx.draw_networkx_edges(G, pos, edgelist=prio_edges, style="solid", edge_color="#0f766e", width=2.4, ax=ax)
    nx.draw_networkx_nodes(G, pos, node_color=[color_map[n] for n in nodes], node_size=1100, edgecolors="#1e293b", linewidths=1.8, ax=ax)
    nx.draw_networkx_labels(G, pos, font_color="white", font_size=10, font_weight="bold", ax=ax)

    # Legend
    from matplotlib.lines import Line2D
    leg = [
        Line2D([0], [0], color="#dc2626", lw=1.8, linestyle="--", label="Cạnh không tương thích (trùng lifetime)"),
        Line2D([0], [0], color="#0f766e", lw=2.4, label="Cạnh ưu tiên (cùng nguồn/đích → giảm MUX)"),
        patches.Patch(color="#2563eb", label="R1 = {a, t1, x, t7}"),
        patches.Patch(color="#16a34a", label="R2 = {b, t2, y, t3, t5, t6}"),
        patches.Patch(color="#d97706", label="R3 = {t4}"),
    ]
    ax.legend(handles=leg, loc="lower center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=8.8)
    ax.set_title("Compatibility Graph & Graph-Partitioning cho bài toán SRA (Ch.3 P2, p13–17)",
                 fontsize=11.8, fontweight="bold", pad=10)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT / "c03_compat_graph_sra.png", dpi=170, bbox_inches="tight")
    plt.close(fig)


def fig12_scheduling_sra():
    """Compare ASAP, ALAP, and RC schedule for SRA (Ch.3 P3, p18 & p20)."""
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 5.6), sharey=True)

    # Node positions: (label, step, x)
    asap = [
        ("|a|", 1, 0.3), ("|b|", 1, 0.7),
        ("min", 2, 0.3), ("max", 2, 0.7),
        (">>1", 3, 0.3), (">>3", 3, 0.7),
        ("−",   4, 0.7),
        ("+",   5, 0.3),
        ("max", 6, 0.5),
        ("Out", 7, 0.5),
    ]
    alap = [
        ("|a|", 1, 0.3), ("|b|", 1, 0.7),
        ("max", 2, 0.7),
        ("min", 3, 0.3), (">>3", 3, 0.7),
        (">>1", 4, 0.3), ("−",   4, 0.7),
        ("+",   5, 0.3),
        ("max", 6, 0.5),
        ("Out", 7, 0.5),
    ]
    rc = [
        ("|a|", 1, 0.5),
        ("|b|", 2, 0.5),
        ("max", 3, 0.5),
        ("min", 4, 0.3), (">>3", 4, 0.7),
        (">>1", 5, 0.3), ("−",   5, 0.7),
        ("+",   6, 0.5),
        ("max", 7, 0.5),
        ("Out", 8, 0.5),
    ]
    # Note: min and >>1 have mobility 1 (can shift by 1 cycle without delaying Out)
    edges = [
        (0, 2), (0, 3), (1, 2), (1, 3),
        (2, 4), (3, 5), (3, 6), (5, 6),
        (4, 7), (6, 7), (7, 8), (3, 8), (8, 9),
    ]

    # Re-index edges per list by node name + occurrence
    def draw_sched(ax, nodes, title, color_bg, note):
        ax.set_xlim(0, 1)
        ax.set_ylim(9.45, 0.3)
        ax.set_xticks([])
        ax.set_yticks(range(1, 9))
        ax.set_yticklabels([f"s{k}" for k in range(1, 9)], fontsize=10, fontweight="bold")
        for k in range(1, 9):
            ax.axhline(k + 0.5, color="#94a3b8", linestyle="--", lw=0.9)
        ax.set_title(title, fontsize=10.6, fontweight="bold", pad=8)

        # Build dict key -> (x, y)
        coords = {}
        seen = {}
        for lbl, st, x in nodes:
            key = lbl if lbl not in seen else f"{lbl}2"
            seen[lbl] = True
            coords[key] = (x, st)

        deps = [
            ("|a|", "min"), ("|a|", "max"), ("|b|", "min"), ("|b|", "max"),
            ("min", ">>1"), ("max", ">>3"), ("max", "−"), (">>3", "−"),
            (">>1", "+"), ("−", "+"), ("+", "max2"), ("max", "max2"), ("max2", "Out"),
        ]
        for a, b in deps:
            if a in coords and b in coords:
                xa, ya = coords[a]
                xb, yb = coords[b]
                ax.plot([xa, xb], [ya, yb], color="#475569", lw=1.3, zorder=1)

        for key, (x, y) in coords.items():
            disp = "max" if key == "max2" else key
            fc = "#dcfce7" if disp == "Out" else (
                "#fef3c7" if disp in ("min", ">>1") else color_bg
            )
            ec = "#15803d" if disp == "Out" else (
                "#b45309" if disp in ("min", ">>1") else "#1d4ed8"
            )
            circ = patches.Ellipse((x, y), 0.25, 0.58, facecolor=fc, edgecolor=ec, lw=1.6, zorder=2)
            ax.add_patch(circ)
            ax.text(x, y, disp, ha="center", va="center", fontsize=8.8, fontweight="bold", zorder=3)

        ax.text(0.5, 9.02, note, ha="center", va="center", fontsize=8.0, color="#334155",
                bbox=dict(boxstyle="round,pad=0.25", fc="#f1f5f9", ec="#94a3b8"))

    draw_sched(axes[0], asap, "(a) ASAP Schedule\n(7 chu kỳ)", "#dbeafe", "Sớm nhất có thể")
    draw_sched(axes[1], alap, "(b) ALAP Schedule\n(7 chu kỳ)", "#e0e7ff", "Trễ nhất không tăng T\n(vàng: mobility = 1)")
    draw_sched(axes[2], rc, "(c) Resource-Constrained\n(8 chu kỳ, 1 AU + 1 Shifter)", "#dbeafe", "Tối thiểu phần cứng\n(đổi lấy +1 chu kỳ)")

    fig.suptitle("Lập lịch (Scheduling) đồ thị luồng dữ liệu SRA — ASAP, ALAP và RC (Ch.3 P3, p18 & p20)",
                 fontsize=12, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(OUT / "c03_scheduling_sra.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    fig9_asm_sra()
    fig10_left_edge_sra()
    fig11_compat_graph_sra()
    fig12_scheduling_sra()
    print("Generated 4 Chapter 3 figures.")

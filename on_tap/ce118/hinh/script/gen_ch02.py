#!/usr/bin/env python3
"""Generate figures for CE118 Chapter 2 (Storage Components)."""
import pathlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

OUT = pathlib.Path(__file__).resolve().parent.parent
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def fig5_ripple_counter_timing():
    fig, axes = plt.subplots(2, 1, figsize=(10.5, 5.8), gridspec_kw={"hspace": 0.42})

    def sim_ripple(period, t_pd, n_cycles):
        t_end = period * n_cycles
        t = np.linspace(0, t_end, 2000)
        # Falling-edge triggered ripple counter (A toggles on falling edge of CLK, B on A, C on B)
        clk = ((np.floor(t / (period / 2)) % 2) == 0).astype(float)
        # Build transition events
        def toggle_on_fall(src_t_edges, delay):
            out = []
            for e in src_t_edges:
                te = e + delay
                if te <= t_end:
                    out.append(te)
            return out

        clk_falls = [period * (k + 0.5) for k in range(n_cycles)]
        a_edges = toggle_on_fall(clk_falls, t_pd)
        a_falls = a_edges[1::2]
        b_edges = toggle_on_fall(a_falls, t_pd)
        b_falls = b_edges[1::2]
        c_edges = toggle_on_fall(b_falls, t_pd)

        def edges_to_wave(edges):
            y = np.zeros_like(t)
            val = 0
            for e in edges:
                val = 1 - val
                y[t >= e] = val
            return y

        return t, clk, edges_to_wave(a_edges), edges_to_wave(b_edges), edges_to_wave(c_edges)

    cases = [
        (axes[0], 1000, 50, 5, "Trường hợp đúng: T_clk = 1000 ns ≥ 3 × 50 = 150 ns (CBA = 000 → 001 → 010 → 011 → 100)"),
        (axes[1], 100, 50, 6, "Trường hợp lỗi: T_clk = 100 ns < 3 × 50 = 150 ns (trễ cộng dồn làm mất trạng thái CBA=100 đúng hạn)"),
    ]
    colors = ["#1d4ed8", "#0f766e", "#d97706", "#b91c1c"]
    names = ["CLK", "A (LSB)", "B", "C (MSB)"]
    offsets = [3.9, 2.6, 1.3, 0.0]

    for ax, T, tpd, nc, title in cases:
        t, clk, qa, qb, qc = sim_ripple(T, tpd, nc)
        for name, wave, off, col in zip(names, [clk, qa, qb, qc], offsets, colors):
            ax.plot(t, wave * 0.85 + off, color=col, lw=2.0, drawstyle="steps-post")
            ax.text(-T * 0.03, off + 0.42, name, ha="right", va="center", fontsize=9.2, fontweight="bold", color=col)
        ax.set_xlim(-T * 0.3, T * nc)
        ax.set_ylim(-0.3, 5.1)
        ax.set_yticks([])
        ax.set_xlabel("Thời gian (ns)", fontsize=9.5)
        ax.set_title(title, fontsize=10.2, fontweight="bold")
        ax.grid(axis="x", linestyle=":", alpha=0.45)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_visible(False)

    axes[1].axvspan(350, 500, color="#fecaca", alpha=0.45)
    axes[1].text(425, 4.92, "Vùng trễ\n3×tpd = 150ns", ha="center", va="top", fontsize=7.8, color="#991b1b", fontweight="bold")
    fig.suptitle("Ảnh hưởng trễ truyền lan t_pd = 50 ns trong Ripple Counter 3-bit (Ch.2 P1, p16–17)",
                 fontsize=12, fontweight="bold", y=0.98)
    fig.subplots_adjust(left=0.06, right=0.97, top=0.90, bottom=0.10)
    fig.savefig(OUT / "c02_ripple_counter_timing.png", dpi=170)
    plt.close(fig)


def fig6_ram_expansion():
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 5.0))

    # Left: 16K x 32 from four 16K x 8
    ax = axes[0]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.set_title("Mở rộng độ rộng bit: 16K × 32 từ 4 chip 16K × 8 (p24)", fontsize=10.8, fontweight="bold")
    for i in range(4):
        x = 1.0 + i * 2.15
        box = FancyBboxPatch((x, 2.2), 1.65, 2.6, boxstyle="round,pad=0.05", fc="#dbeafe", ec="#1d4ed8", lw=1.7)
        ax.add_patch(box)
        ax.text(x + 0.825, 3.7, f"RAM {i}\n16K × 8", ha="center", va="center", fontsize=9.2, fontweight="bold")
        ax.text(x + 0.825, 2.8, "CS  R/W", ha="center", va="center", fontsize=7.8, color="#334155")
        # Data out lines
        ax.annotate("", xy=(x + 0.825, 1.0), xytext=(x + 0.825, 2.2),
                    arrowprops=dict(arrowstyle="<->", lw=1.8, color="#0f766e"))
        hi, lo = 31 - i * 8, 24 - i * 8
        ax.text(x + 0.825, 0.72, f"D[{hi}:{lo}]", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#0f766e")
        # Address tap
        ax.plot([x + 0.825, x + 0.825], [4.8, 5.5], color="#334155", lw=1.5)
        ax.plot([x + 0.35, x + 0.35], [2.2, 1.75], color="#b45309", lw=1.3)
        ax.plot([x + 1.3, x + 1.3], [2.2, 1.45], color="#6b21a8", lw=1.3)
    ax.plot([1.825, 8.275], [5.5, 5.5], color="#334155", lw=2.3)
    ax.text(5.05, 5.85, "Bus địa chỉ chung A[13:0] (14 bit cho 16K)", ha="center", fontsize=9.2, fontweight="bold")
    ax.plot([0.5, 8.05], [1.75, 1.75], color="#b45309", lw=1.5)
    ax.text(0.45, 1.75, "CS", ha="right", va="center", fontsize=8.5, color="#b45309", fontweight="bold")
    ax.plot([0.5, 9.0], [1.45, 1.45], color="#6b21a8", lw=1.5)
    ax.text(0.45, 1.45, "R/W", ha="right", va="center", fontsize=8.5, color="#6b21a8", fontweight="bold")
    ax.text(5.0, 0.18, "Tổng bus dữ liệu: 4 × 8 = 32 bit | Dùng chung A[13:0], CS, R/W", ha="center", fontsize=8.6, color="#475569")

    # Right: 64K x 8 from four 16K x 8 + 2-to-4 decoder
    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.set_title("Mở rộng dung lượng: 64K × 8 từ 4 chip 16K × 8 (p25)", fontsize=10.8, fontweight="bold")
    dec = FancyBboxPatch((0.6, 2.3), 1.5, 2.4, boxstyle="round,pad=0.05", fc="#fef3c7", ec="#b45309", lw=1.7)
    ax.add_patch(dec)
    ax.text(1.35, 3.6, "Decoder\n2-to-4", ha="center", va="center", fontsize=8.8, fontweight="bold", color="#92400e")
    ax.annotate("", xy=(0.6, 3.5), xytext=(0.05, 3.5), arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#b45309"))
    ax.text(0.05, 3.9, "A[15:14]", ha="left", fontsize=8.0, fontweight="bold", color="#b45309")

    for i in range(4):
        x = 2.8 + i * 1.75
        box = FancyBboxPatch((x, 2.2), 1.35, 2.6, boxstyle="round,pad=0.05", fc="#dcfce7", ec="#15803d", lw=1.7)
        ax.add_patch(box)
        ax.text(x + 0.675, 3.7, f"RAM {i}\n16K × 8", ha="center", va="center", fontsize=8.3, fontweight="bold")
        ax.text(x + 0.675, 2.7, f"Bank {i}", ha="center", va="center", fontsize=7.5, color="#166534")
        # Decoder CS lines
        y_cs = 4.35 - i * 0.45
        ax.plot([2.15, x - 0.05], [y_cs, y_cs], color="#b45309", lw=1.3, linestyle="--" if i > 0 else "-")
        ax.text(2.45, y_cs + 0.12, f"CS{i}", fontsize=7.2, color="#92400e", ha="center")
        # Shared address and data
        ax.plot([x + 0.675, x + 0.675], [4.8, 5.5], color="#334155", lw=1.5)
        ax.plot([x + 0.675, x + 0.675], [2.2, 1.3], color="#0f766e", lw=1.5)
    ax.plot([3.475, 8.725], [5.5, 5.5], color="#334155", lw=2.3)
    ax.text(6.1, 5.85, "Bus địa chỉ thấp A[13:0] chung", ha="center", fontsize=9.2, fontweight="bold")
    ax.plot([3.475, 8.725], [1.3, 1.3], color="#0f766e", lw=2.3)
    ax.text(6.1, 0.92, "Bus dữ liệu chung D[7:0] (8 bit, tri-state)", ha="center", fontsize=8.8, fontweight="bold", color="#0f766e")
    ax.text(5.2, 0.18, "A[15:14] chọn 1 trong 4 bank (2 bit → 4 chip = 64K ô nhớ)", ha="center", fontsize=8.6, color="#475569")

    fig.tight_layout()
    fig.savefig(OUT / "c02_ram_expansion.png", dpi=170)
    plt.close(fig)


def fig7_stack_fifo_ram():
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.8))

    # Stack (LIFO)
    ax = axes[0]
    ax.set_xlim(0, 7)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    ax.set_title("Push-Down Stack (LIFO) trên RAM 1K (p28)", fontsize=11, fontweight="bold")
    vals = ["", "", "45 (đỉnh)", "23", "17", "12"]
    for i, v in enumerate(vals):
        y = 5.0 - i * 0.72
        fc = "#fef3c7" if i == 2 else ("#dbeafe" if v else "#f8fafc")
        rect = patches.Rectangle((2.2, y), 2.3, 0.68, fc=fc, ec="#334155", lw=1.3)
        ax.add_patch(rect)
        ax.text(3.35, y + 0.34, v, ha="center", va="center", fontsize=9.2, fontweight="bold")
        ax.text(1.95, y + 0.34, f"addr {5 - i}", ha="right", va="center", fontsize=8.2, color="#475569")
    # Top pointer (points to next free slot = 4)
    ax.annotate("Top = 4\n(ô trống kế tiếp)", xy=(4.55, 5.0 - 1 * 0.72 + 0.34), xytext=(5.3, 4.55),
                fontsize=8.5, fontweight="bold", color="#b45309",
                arrowprops=dict(arrowstyle="-|>", color="#b45309", lw=1.8))
    ax.text(3.5, 0.75, "Push: RAM[Top] ← Data;  Top ← Top + 1\nPop:  Top ← Top − 1;  Data ← RAM[Top]",
            ha="center", va="center", fontsize=8.8, bbox=dict(boxstyle="round,pad=0.35", fc="#f1f5f9", ec="#64748b"))
    ax.text(3.5, 0.15, "Empty khi Top = 0  |  Full khi Top = 1023", ha="center", fontsize=8.3, color="#64748b")

    # FIFO Queue
    ax = axes[1]
    ax.set_xlim(0, 7)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    ax.set_title("FIFO Queue trên RAM 1K (p31)", fontsize=11, fontweight="bold")
    qvals = ["", "45 (mới)", "31", "23 (đầu)", "", ""]
    for i, v in enumerate(qvals):
        y = 5.0 - i * 0.72
        fc = "#dcfce7" if i == 3 else ("#dbeafe" if v else "#f8fafc")
        rect = patches.Rectangle((2.2, y), 2.3, 0.68, fc=fc, ec="#334155", lw=1.3)
        ax.add_patch(rect)
        ax.text(3.35, y + 0.34, v, ha="center", va="center", fontsize=9.2, fontweight="bold")
        ax.text(1.95, y + 0.34, f"addr {5 - i}", ha="right", va="center", fontsize=8.2, color="#475569")
    ax.annotate("Back = 5\n(ghi tiếp)", xy=(4.55, 5.0 - 0 * 0.72 + 0.34), xytext=(5.3, 5.25),
                fontsize=8.5, fontweight="bold", color="#1d4ed8",
                arrowprops=dict(arrowstyle="-|>", color="#1d4ed8", lw=1.8))
    ax.annotate("Front = 2\n(đọc ra)", xy=(4.55, 5.0 - 3 * 0.72 + 0.34), xytext=(5.3, 3.05),
                fontsize=8.5, fontweight="bold", color="#15803d",
                arrowprops=dict(arrowstyle="-|>", color="#15803d", lw=1.8))
    ax.text(3.5, 0.75, "Write: RAM[Back] ← Data;  Back ← Back + 1\nRead:  Data ← RAM[Front];  Front ← Front + 1",
            ha="center", va="center", fontsize=8.8, bbox=dict(boxstyle="round,pad=0.35", fc="#f1f5f9", ec="#64748b"))
    ax.text(3.5, 0.15, "Empty/Full khi Front = Back (dùng thêm cờ/biến đếm)", ha="center", fontsize=8.3, color="#64748b")

    fig.tight_layout()
    fig.savefig(OUT / "c02_stack_fifo_ram.png", dpi=170)
    plt.close(fig)


def fig8_datapath_ones_counter():
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis("off")

    # Control Unit
    cu = FancyBboxPatch((0.6, 2.0), 2.7, 3.3, boxstyle="round,pad=0.1", fc="#fef3c7", ec="#b45309", lw=2)
    ax.add_patch(cu)
    ax.text(1.95, 4.45, "Controller\n(FSM)", ha="center", va="center", fontsize=11, fontweight="bold", color="#92400e")
    ax.text(1.95, 3.1, "Trạng thái Q2Q1Q0\n• IE, OE\n• WA, WE, RAA, REA\n• RAB, REB\n• S[2:0], Sh[2:0]",
            ha="center", va="center", fontsize=8.0, color="#78350f")

    # Start input
    ax.annotate("Start", xy=(0.6, 4.6), xytext=(0.05, 4.6), ha="left", fontsize=9, fontweight="bold",
                arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#334155"))

    # Datapath frame
    dp = FancyBboxPatch((4.2, 0.6), 7.2, 5.6, boxstyle="round,pad=0.12", fc="#f8fafc", ec="#1d4ed8", lw=2)
    ax.add_patch(dp)
    ax.text(7.8, 5.9, "Datapath với 3-port Register-file (Ch.2 P2, p4 & p11)", ha="center",
            fontsize=10.5, fontweight="bold", color="#1e3a8a")

    # Input Mux
    mux = FancyBboxPatch((4.65, 4.5), 1.3, 0.9, boxstyle="round,pad=0.05", fc="#dbeafe", ec="#1d4ed8", lw=1.5)
    ax.add_patch(mux)
    ax.text(5.3, 4.95, "MUX\n(IE)", ha="center", va="center", fontsize=8.5, fontweight="bold")
    ax.annotate("Data\n(Input)", xy=(4.65, 5.1), xytext=(4.0, 5.7), fontsize=8.3, fontweight="bold",
                arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#0f766e"))

    # 3-port RF
    rf = FancyBboxPatch((6.6, 3.4), 2.3, 2.0, boxstyle="round,pad=0.06", fc="#dcfce7", ec="#15803d", lw=1.8)
    ax.add_patch(rf)
    ax.text(7.75, 4.75, "Register File\n8 × n-bit", ha="center", va="center", fontsize=9.8, fontweight="bold", color="#166534")
    ax.text(7.75, 3.9, "1 Write (WA, WE)\n2 Read (RAA/REA, RAB/REB)", ha="center", va="center", fontsize=7.6, color="#14532d")

    # ALU
    alu = FancyBboxPatch((6.6, 1.9), 2.3, 0.95, boxstyle="round,pad=0.06", fc="#e0e7ff", ec="#4338ca", lw=1.8)
    ax.add_patch(alu)
    ax.text(7.75, 2.38, "ALU  (S[2:0])\n+, −, AND, pass...", ha="center", va="center", fontsize=8.8, fontweight="bold", color="#312e81")

    # Shifter
    sh = FancyBboxPatch((6.6, 0.85), 2.3, 0.72, boxstyle="round,pad=0.05", fc="#fce7f3", ec="#be185d", lw=1.7)
    ax.add_patch(sh)
    ax.text(7.75, 1.21, "Shifter (Sh[2:0])", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#9d174d")

    # Connections inside datapath
    ax.annotate("", xy=(6.6, 4.95), xytext=(5.95, 4.95), arrowprops=dict(arrowstyle="-|>", lw=1.7, color="#334155"))
    ax.annotate("", xy=(7.2, 2.85), xytext=(7.2, 3.4), arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#334155"))
    ax.annotate("", xy=(8.3, 2.85), xytext=(8.3, 3.4), arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#334155"))
    ax.annotate("", xy=(7.75, 1.57), xytext=(7.75, 1.9), arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#334155"))
    # Feedback from Shifter to MUX
    ax.plot([8.9, 10.1, 10.1, 5.3, 5.3], [1.21, 1.21, 5.55, 5.55, 5.4], color="#0f766e", lw=1.7)
    ax.annotate("", xy=(5.3, 5.4), xytext=(5.3, 5.55), arrowprops=dict(arrowstyle="-|>", lw=1.7, color="#0f766e"))
    ax.text(10.2, 3.4, "Kết quả\nquay về RF", fontsize=7.8, color="#0f766e", rotation=90, va="center")

    # Output buffer
    outb = FancyBboxPatch((9.8, 1.85), 1.25, 0.85, boxstyle="round,pad=0.05", fc="#fee2e2", ec="#b91c1c", lw=1.5)
    ax.add_patch(outb)
    ax.text(10.42, 2.27, "Out Reg\n(OE)", ha="center", va="center", fontsize=8.3, fontweight="bold", color="#991b1b")
    ax.annotate("", xy=(10.42, 1.85), xytext=(10.42, 1.21), arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#b91c1c"))
    ax.annotate("Ocount", xy=(11.9, 2.27), xytext=(11.05, 2.27), va="center", fontsize=8.8, fontweight="bold",
                color="#b91c1c", arrowprops=dict(arrowstyle="-|>", lw=1.7, color="#b91c1c"))

    # Control & Status arrows between CU and DP
    ax.annotate("", xy=(4.2, 4.05), xytext=(3.3, 4.05), arrowprops=dict(arrowstyle="-|>", lw=2.0, color="#b45309"))
    ax.text(3.75, 4.25, "Control\nwords", ha="center", fontsize=7.8, color="#b45309", fontweight="bold")
    ax.annotate("", xy=(3.3, 2.95), xytext=(4.2, 2.95), arrowprops=dict(arrowstyle="-|>", lw=2.0, color="#1d4ed8"))
    ax.text(3.75, 2.6, "Status\n(Data≠0)", ha="center", fontsize=7.8, color="#1d4ed8", fontweight="bold")

    fig.tight_layout()
    fig.savefig(OUT / "c02_datapath_ones_counter.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    fig5_ripple_counter_timing()
    fig6_ram_expansion()
    fig7_stack_fifo_ram()
    fig8_datapath_ones_counter()
    print("Generated 4 Chapter 2 figures.")

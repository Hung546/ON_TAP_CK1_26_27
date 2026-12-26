#!/usr/bin/env python3
"""Generate figures for CE118 Chapter 1 (Sequential Logic - advanced)."""
import pathlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = pathlib.Path(__file__).resolve().parent.parent
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def fig1_latch_ff_timing():
    fig, axes = plt.subplots(4, 1, figsize=(10.5, 6.2), sharex=True, gridspec_kw={"hspace": 0.45})
    t = np.linspace(0, 12, 1200)

    def sq(edges, init=0):
        y = np.full_like(t, init, dtype=float)
        val = init
        for e in edges:
            val = 1 - val
            y[t >= e] = val
        return y

    clk = sq([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 0)
    d = np.zeros_like(t)
    # D pulses including a glitch during CLK=1 (t=3.3..3.7) and a short pulse before rising edge at t=9
    for (a, b) in [(0.6, 2.4), (3.25, 3.65), (4.6, 5.5), (6.8, 7.6), (8.7, 9.4), (10.2, 11.4)]:
        d[(t >= a) & (t < b)] = 1

    # Gated D-Latch (transparent when CLK == 1)
    q_latch = np.zeros_like(t)
    last = 0.0
    for i in range(len(t)):
        if clk[i] >= 0.5:
            last = d[i]
        q_latch[i] = last

    # Positive Edge-Triggered D-FF (samples on rising edges 1,3,5,7,9,11)
    q_ff = np.zeros_like(t)
    last_ff = 0.0
    prev_clk = 0.0
    for i in range(len(t)):
        if prev_clk < 0.5 and clk[i] >= 0.5:
            last_ff = d[i]
        q_ff[i] = last_ff
        prev_clk = clk[i]

    series = [
        ("CLK", clk, "#1d4ed8"),
        ("D (Input)", d, "#0f766e"),
        ("Q (Gated D-Latch)\n(nhạy mức 1)", q_latch, "#d97706"),
        ("Q (Pos. Edge D-FF)\n(nhạy cạnh lên ↑)", q_ff, "#b91c1c"),
    ]
    for ax, (label, y, color) in zip(axes, series):
        ax.plot(t, y, color=color, linewidth=2.2, drawstyle="steps-post")
        ax.set_ylim(-0.2, 1.35)
        ax.set_yticks([0, 1])
        ax.set_ylabel(label, fontsize=9.5, fontweight="bold", rotation=0, labelpad=68, va="center")
        ax.grid(axis="x", linestyle=":", alpha=0.5)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        for re in [1, 3, 5, 7, 9, 11]:
            ax.axvline(re, color="#64748b", linestyle="--", linewidth=0.8, alpha=0.45)

    # Highlight glitch transparency in latch
    axes[2].axvspan(3.25, 3.65, color="#fef3c7", alpha=0.9)
    axes[2].annotate("Trong suốt theo D\n(khi CLK=1)", xy=(3.45, 1.05), xytext=(3.9, 1.13),
                     fontsize=8.2, color="#92400e", arrowprops=dict(arrowstyle="->", color="#b45309"))
    axes[3].annotate("Chỉ lấy mẫu\ntại cạnh lên ↑", xy=(3.0, 0.05), xytext=(3.55, 0.55),
                     fontsize=8.2, color="#991b1b", arrowprops=dict(arrowstyle="->", color="#b91c1c"))

    # Setup/Hold markers around rising edge t=9
    axes[1].axvspan(8.7, 9.0, color="#bbf7d0", alpha=0.6)
    axes[1].axvspan(9.0, 9.3, color="#fecaca", alpha=0.6)
    axes[1].text(8.85, 1.12, "$t_{su}$", ha="center", fontsize=8.5, color="#166534", fontweight="bold")
    axes[1].text(9.15, 1.12, "$t_h$", ha="center", fontsize=8.5, color="#991b1b", fontweight="bold")

    axes[-1].set_xlabel("Thời gian (đơn vị chuẩn hóa)", fontsize=10)
    axes[-1].set_xlim(0, 12)
    axes[-1].set_xticks(range(13))
    fig.suptitle("So sánh Gated D-Latch (nhạy mức) và Positive Edge-Triggered D-FF (nhạy cạnh lên)",
                 fontsize=12, fontweight="bold", y=0.98)
    fig.subplots_adjust(left=0.22, right=0.96, top=0.90, bottom=0.10)
    fig.savefig(OUT / "c01_latch_ff_timing.png", dpi=170)
    plt.close(fig)


def fig2_fsm_moore_mealy():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.8))

    def draw_fsm(ax, title, is_mealy=False):
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-1.45, 1.55)
        ax.axis("off")
        ax.set_title(title, fontsize=11.5, fontweight="bold", pad=8)

        pos = {"S0": (-0.75, 0.65), "S1": (0.75, 0.65), "S2": (0.75, -0.65), "S3": (-0.75, -0.65)}
        labels_moore = {"S0": "S0\n00 / Y=0", "S1": "S1\n01 / Y=0", "S2": "S2\n10 / Y=0", "S3": "S3\n11 / Y=1"}
        labels_mealy = {"S0": "S0\n(00)", "S1": "S1\n(01)", "S2": "S2\n(10)", "S3": "S3\n(11)"}
        lbls = labels_mealy if is_mealy else labels_moore

        for k, (x, y) in pos.items():
            fc = "#fef3c7" if (not is_mealy and k == "S3") else "#dbeafe"
            ec = "#b45309" if (not is_mealy and k == "S3") else "#1d4ed8"
            circ = patches.Circle((x, y), 0.31, facecolor=fc, edgecolor=ec, linewidth=2)
            ax.add_patch(circ)
            ax.text(x, y, lbls[k], ha="center", va="center", fontsize=8.8, fontweight="bold")

        transitions = [
            ("S0", "S1", "Cnt=1" if not is_mealy else "Cnt=1 / Y=0", (0, 0.22)),
            ("S1", "S2", "Cnt=1" if not is_mealy else "Cnt=1 / Y=0", (0.28, 0)),
            ("S2", "S3", "Cnt=1" if not is_mealy else "Cnt=1 / Y=0", (0, -0.22)),
            ("S3", "S0", "Cnt=1" if not is_mealy else "Cnt=1 / Y=1", (-0.30, 0)),
        ]
        for a, b, txt, off in transitions:
            pa, pb = np.array(pos[a]), np.array(pos[b])
            v = pb - pa
            u = v / np.linalg.norm(v)
            start = pa + u * 0.32
            end = pb - u * 0.32
            color = "#b91c1c" if (is_mealy and a == "S3") else "#334155"
            ax.annotate("", xy=end, xytext=start,
                        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.8, mutation_scale=13))
            mid = (start + end) / 2 + np.array(off)
            ax.text(mid[0], mid[1], txt, ha="center", va="center", fontsize=8.2,
                    color=color, fontweight="bold" if (is_mealy and a == "S3") else "normal",
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))

        # Self-loops for Cnt=0
        self_dirs = {"S0": (-0.35, 0.35), "S1": (0.35, 0.35), "S2": (0.35, -0.35), "S3": (-0.35, -0.35)}
        for k, (dx, dy) in self_dirs.items():
            x, y = pos[k]
            lbl = "0" if not is_mealy else "0/0"
            ax.text(x + dx * 1.45, y + dy * 1.25, f"Cnt={lbl}", fontsize=7.6, ha="center", va="center", color="#475569")
            arc = FancyArrowPatch((x + dx * 0.55, y + dy * 0.2), (x + dx * 0.2, y + dy * 0.55),
                                  connectionstyle="arc3,rad=1.1", arrowstyle="-|>", mutation_scale=10,
                                  color="#64748b", lw=1.2)
            ax.add_patch(arc)

        note = (r"$h: S \to O$  →  $Y = Q_0 Q_1$" if not is_mealy
                else r"$h: S \times I \to O$  →  $Y = Q_0 Q_1 \cdot \mathrm{Cnt}$")
        ax.text(0, -1.30, note, ha="center", va="center", fontsize=9.5,
                bbox=dict(boxstyle="round,pad=0.35", fc="#f1f5f9", ec="#94a3b8"))

    draw_fsm(axes[0], "FSM Moore (Bộ đếm Modulo-4, slide p28–29)", is_mealy=False)
    draw_fsm(axes[1], "FSM Mealy (Bộ đếm Modulo-4, slide p30–31)", is_mealy=True)
    fig.suptitle("So sánh đồ thị trạng thái FSM Moore và Mealy", fontsize=12.5, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(OUT / "c01_fsm_moore_mealy.png", dpi=170)
    plt.close(fig)


def fig3_implication_table():
    fig, ax = plt.subplots(figsize=(8.2, 5.2))
    ax.set_xlim(-0.8, 6.2)
    ax.set_ylim(-0.6, 5.7)
    ax.axis("off")

    cols = ["u0", "u1", "u2", "d0", "d1"]
    rows = ["u1", "u2", "d0", "d1", "d2"]
    # Lower triangular matrix content matching Chapter 1 slide p44
    cells = {
        (0, 0): ("X", "Khác Y ở CD=11", "#fee2e2"),
        (1, 0): ("X", "Khác Y ở CD=10,11", "#fee2e2"),
        (1, 1): ("X", "Khác Y ở CD=10", "#fee2e2"),
        (2, 0): ("≡", "Cùng Y\n(u0,d0)→✓", "#dcfce7"),
        (2, 1): ("X", "Khác Y ở CD=11", "#fee2e2"),
        (2, 2): ("X", "Khác Y ở CD=10,11", "#fee2e2"),
        (3, 0): ("X", "Khác Y ở CD=11", "#fee2e2"),
        (3, 1): ("u0, d2", "Phụ thuộc\n(u0,d2)→X", "#fef3c7"),
        (3, 2): ("X", "Khác Y ở CD=10", "#fee2e2"),
        (3, 3): ("X", "Khác Y ở CD=11", "#fee2e2"),
        (4, 0): ("X", "Khác Y ở CD=10,11", "#fee2e2"),
        (4, 1): ("X", "Khác Y ở CD=10", "#fee2e2"),
        (4, 2): ("≡", "Cùng Y\n(u2,d2)→✓", "#dcfce7"),
        (4, 3): ("X", "Khác Y ở CD=10,11", "#fee2e2"),
        (4, 4): ("X", "Khác Y ở CD=10", "#fee2e2"),
    }

    cw, ch = 1.0, 0.85
    for r, rname in enumerate(rows):
        y = (4 - r) * ch + 0.3
        ax.text(-0.25, y + ch / 2, rname, ha="right", va="center", fontsize=11, fontweight="bold", color="#1e3a8a")
        for c in range(r + 1):
            x = c * cw
            txt, sub, color = cells[(r, c)]
            rect = patches.Rectangle((x, y), cw, ch, facecolor=color, edgecolor="#334155", linewidth=1.4)
            ax.add_patch(rect)
            if txt == "X":
                ax.plot([x + 0.08, x + cw - 0.08], [y + 0.08, y + ch - 0.08], color="#dc2626", lw=1.6, alpha=0.65)
                ax.plot([x + 0.08, x + cw - 0.08], [y + ch - 0.08, y + 0.08], color="#dc2626", lw=1.6, alpha=0.65)
                ax.text(x + cw / 2, y + 0.14, sub, ha="center", va="bottom", fontsize=5.8, color="#7f1d1d")
            elif txt == "≡":
                ax.text(x + cw / 2, y + ch * 0.56, "Tương đương", ha="center", va="center",
                        fontsize=7.6, fontweight="bold", color="#166534")
                ax.text(x + cw / 2, y + 0.14, "(không loại)", ha="center", va="bottom", fontsize=6.5, color="#15803d")
            else:
                ax.text(x + cw / 2, y + ch * 0.56, f"⟨{txt}⟩", ha="center", va="center",
                        fontsize=9, fontweight="bold", color="#92400e")
                ax.text(x + cw / 2, y + 0.14, "⟨u0,d2⟩ bị X ⇒ loại", ha="center", va="bottom", fontsize=5.8, color="#92400e")

    for c, cname in enumerate(cols):
        ax.text(c * cw + cw / 2, 0.12, cname, ha="center", va="top", fontsize=11, fontweight="bold", color="#1e3a8a")

    # Summary box
    summary = (
        "Kết quả rút gọn:\n"
        "• Cặp còn lại: (u0, d0) và (u2, d2)\n"
        "• (u1, d1) phụ thuộc (u0, d2) đã bị X → loại\n"
        "• 4 lớp tương đương (6 → 4 trạng thái):\n"
        "   ⟨u0, d0⟩, ⟨u1⟩, ⟨d1⟩, ⟨u2, d2⟩"
    )
    ax.text(3.25, 3.65, summary, ha="left", va="center", fontsize=8.8,
            bbox=dict(boxstyle="round,pad=0.5", fc="#f8fafc", ec="#475569", lw=1.2))
    ax.set_title("Implication Table rút gọn FSM 6 trạng thái → 4 trạng thái (Ch.1, p44)",
                 fontsize=11.5, fontweight="bold", pad=10)
    fig.tight_layout()
    fig.savefig(OUT / "c01_implication_table.png", dpi=170)
    plt.close(fig)


def fig4_kmap_mod3():
    """Draw 4-variable K-maps for Encoding A of Modulo-3 up/down counter (Ch.1, p52)."""
    fig, axes = plt.subplots(1, 3, figsize=(12.0, 4.1))
    row_labels = ["00", "01", "11", "10"]  # Q1 Q0 Gray code
    col_labels = ["00", "01", "11", "10"]  # C D Gray code

    # Encoding A: S0=00, S1=01, S2=10, unused=11 (X)
    # Next state for CD=0X: hold; CD=10: up; CD=11: down
    # S0(00): 0X->00/0, 10->01/0, 11->10/1
    # S1(01): 0X->01/0, 10->10/0, 11->00/0
    # S2(10): 0X->10/0, 10->00/1, 11->01/0
    # 11: X everywhere
    q1_map = [
        ["0", "0", "1", "0"],
        ["0", "0", "0", "1"],
        ["X", "X", "X", "X"],
        ["1", "1", "0", "0"],
    ]
    q0_map = [
        ["0", "0", "0", "1"],
        ["1", "1", "0", "0"],
        ["X", "X", "X", "X"],
        ["0", "0", "1", "0"],
    ]
    y_map = [
        ["0", "0", "1", "0"],
        ["0", "0", "0", "0"],
        ["X", "X", "X", "X"],
        ["0", "0", "0", "1"],
    ]

    maps = [
        (axes[0], q1_map, r"$Q_1(\mathrm{next})$", r"$Q_1 C' + Q_0 C D' + Q_1' Q_0' C D$",
         [(3, 0, 2, 2, "#2563eb"), (1, 3, 2, 1, "#16a34a"), (0, 2, 1, 1, "#dc2626")]),
        (axes[1], q0_map, r"$Q_0(\mathrm{next})$", r"$Q_0 C' + Q_1 C D + Q_1' Q_0' C D'$",
         [(1, 0, 2, 2, "#2563eb"), (2, 2, 2, 1, "#16a34a"), (0, 3, 1, 1, "#dc2626")]),
        (axes[2], y_map, r"$Y$ (Output)", r"$Q_1 C D' + Q_1' Q_0' C D$",
         [(2, 3, 2, 1, "#2563eb"), (0, 2, 1, 1, "#dc2626")]),
    ]

    for ax, grid, title, expr, groups in maps:
        ax.set_xlim(0, 4)
        ax.set_ylim(0, 4)
        ax.set_aspect("equal")
        for r in range(4):
            for c in range(4):
                val = grid[r][c]
                y_pos = 3 - r
                fc = "#f1f5f9" if val == "X" else ("#dbeafe" if val == "1" else "white")
                rect = patches.Rectangle((c, y_pos), 1, 1, facecolor=fc, edgecolor="#64748b", lw=1.0)
                ax.add_patch(rect)
                color = "#94a3b8" if val == "X" else ("#1e3a8a" if val == "1" else "#334155")
                ax.text(c + 0.5, y_pos + 0.5, val, ha="center", va="center", fontsize=12, fontweight="bold", color=color)

        for (r0, c0, h, w, col) in groups:
            y0 = 4 - (r0 + h)
            box = FancyBboxPatch((c0 + 0.08, y0 + 0.08), w - 0.16, h - 0.16,
                                 boxstyle="round,pad=0.04,rounding_size=0.18",
                                 facecolor="none", edgecolor=col, lw=2.3)
            ax.add_patch(box)

        ax.set_xticks([0.5, 1.5, 2.5, 3.5])
        ax.set_xticklabels(col_labels, fontsize=9.5, fontweight="bold")
        ax.xaxis.tick_top()
        ax.set_yticks([3.5, 2.5, 1.5, 0.5])
        ax.set_yticklabels(row_labels, fontsize=9.5, fontweight="bold")
        ax.set_xlabel(r"$Q_1 Q_0$ \ $CD$" + "\n" + expr, fontsize=9.2, labelpad=8)
        ax.set_title(title, fontsize=11.5, fontweight="bold", pad=22)

    fig.suptitle("Bìa Karnaugh rút gọn bộ đếm Modulo-3 Up/Down — Encoding A (Ch.1, p52)",
                 fontsize=12.5, fontweight="bold", y=0.97)
    fig.subplots_adjust(left=0.06, right=0.97, top=0.77, bottom=0.14, wspace=0.25)
    fig.savefig(OUT / "c01_kmap_mod3.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    fig1_latch_ff_timing()
    fig2_fsm_moore_mealy()
    fig3_implication_table()
    fig4_kmap_mod3()
    print("Generated 4 Chapter 1 figures.")

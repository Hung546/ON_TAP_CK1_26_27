#!/usr/bin/env python3
"""Generate figures for CE118 Chapter 4 (Processor Design)."""
import pathlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

OUT = pathlib.Path(__file__).resolve().parent.parent
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def fig13_instruction_cycle():
    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.6)
    ax.axis("off")

    stages = [
        ("Stage 1\nIF", "Fetch Instruction\nIR ← Mem[PC]\nPC ← PC + 1", "#dbeafe", "#1d4ed8"),
        ("Stage 2\nID / RF", "Decode & Read RF\nA ← RF[Src1]\nB ← RF[Src2]", "#dcfce7", "#15803d"),
        ("Stage 3\nEX / EA", "Execute / Eff. Addr\nAR ← B + Offset\nDR ← A op B", "#fef3c7", "#b45309"),
        ("Stage 4\nWB / MEM", "Writeback / Memory\nRF[Dest] ← DR\nhoặc Mem[AR] ← DR", "#fce7f3", "#be185d"),
    ]
    for i, (st, desc, fc, ec) in enumerate(stages):
        x = 0.5 + i * 2.55
        box = FancyBboxPatch((x, 2.2), 2.0, 1.55, boxstyle="round,pad=0.06", fc=fc, ec=ec, lw=2)
        ax.add_patch(box)
        ax.text(x + 1.0, 3.38, st, ha="center", va="center", fontsize=10.2, fontweight="bold", color=ec)
        ax.text(x + 1.0, 2.65, desc, ha="center", va="center", fontsize=7.8, color="#1e293b")
        if i < 3:
            ax.annotate("", xy=(x + 2.52, 2.98), xytext=(x + 2.04, 2.98),
                        arrowprops=dict(arrowstyle="-|>", lw=2, color="#334155"))
            # Pipeline reg bar
            ax.add_patch(patches.Rectangle((x + 2.18, 2.1), 0.14, 1.75, fc="#475569", ec="#1e293b"))

    # Throughput comparison bar
    ax.text(5.5, 1.55, "Thực thi tuần tự (không pipeline):  4n chu kỳ cho n lệnh",
            ha="center", fontsize=9.8, fontweight="bold", color="#991b1b",
            bbox=dict(boxstyle="round,pad=0.35", fc="#fee2e2", ec="#dc2626"))
    ax.text(5.5, 0.85, "Thực thi 4-stage pipeline lý tưởng:  n + 3 chu kỳ cho n lệnh  (CPI tiến về 1)",
            ha="center", fontsize=9.8, fontweight="bold", color="#166534",
            bbox=dict(boxstyle="round,pad=0.35", fc="#dcfce7", ec="#16a34a"))
    ax.text(5.5, 0.25, "Thanh ghi pipeline (IR, A, B, AR, DR, Status) ngăn cách giữa 4 tầng (Ch.4, p29, p32–33)",
            ha="center", fontsize=8.4, color="#475569")

    ax.set_title("Pipeline 4 tầng của bộ xử lý RISC 32-bit (CE118 Ch.4)", fontsize=12.5, fontweight="bold", pad=6)
    fig.tight_layout()
    fig.savefig(OUT / "c04_instruction_cycle.png", dpi=170)
    plt.close(fig)


def fig14_risc_pipeline_forwarding():
    fig, axes = plt.subplots(2, 1, figsize=(11.2, 6.2), gridspec_kw={"hspace": 0.42})

    def draw_gantt(ax, title, rows, max_clk, highlights=None):
        n = len(rows)
        stages = ["IF", "ID", "EX", "WB"]
        scols = {"IF": "#bfdbfe", "ID": "#bbf7d0", "EX": "#fde68a", "WB": "#fbcfe8", "NOOP": "#f1f5f9"}
        for r, (instr, start, is_noop) in enumerate(rows):
            y = n - 1 - r
            if is_noop:
                rect = patches.Rectangle((start, y - 0.35), 1, 0.7, fc="#e2e8f0", ec="#64748b", lw=1, hatch="//")
                ax.add_patch(rect)
                ax.text(start + 0.5, y, "nop", ha="center", va="center", fontsize=7.5, color="#475569", fontweight="bold")
            else:
                for k, st in enumerate(stages):
                    rect = patches.Rectangle((start + k, y - 0.35), 1, 0.7, fc=scols[st], ec="#334155", lw=1)
                    ax.add_patch(rect)
                    ax.text(start + k + 0.5, y, st, ha="center", va="center", fontsize=7.8, fontweight="bold")
        if highlights:
            for (c0, y0, c1, y1, lbl) in highlights:
                ax.annotate("", xy=(c1 + 0.5, y1), xytext=(c0 + 0.5, y0),
                            arrowprops=dict(arrowstyle="-|>", color="#dc2626", lw=2.0, connectionstyle="arc3,rad=-0.2"))
                ax.text((c0 + c1) / 2 + 1.0, (y0 + y1) / 2 + 0.12, lbl, fontsize=7.4, color="#b91c1c", fontweight="bold",
                        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="#dc2626", alpha=0.9))
        ax.set_yticks(range(n))
        ax.set_yticklabels([r[0] for r in reversed(rows)], fontsize=8.3, fontweight="bold")
        ax.set_xticks(range(max_clk + 1))
        ax.set_xlim(0, max_clk)
        ax.set_ylim(-0.6, n - 0.4)
        ax.grid(axis="x", linestyle=":", alpha=0.5)
        ax.set_title(title, fontsize=10.3, fontweight="bold")
        ax.set_xlabel("Chu kỳ đồng hồ (Clock cycle)", fontsize=9.0)

    # Without forwarding: 11 instructions (5 No-op), finishes at cycle 13 (14 cycles: 0..13) — Ch.4 p34
    rows_nofwd = [
        ("100: Load a", 0, False),
        ("101: Load b", 1, False),
        ("102: Load c", 2, False),
        ("103: No-op",  3, True),
        ("104: Add sum", 4, False),
        ("105: No-op",  5, True),
        ("106: No-op",  6, True),
        ("107: Add total", 7, False),
        ("108: No-op",  8, True),
        ("109: No-op",  9, True),
        ("110: Store total", 10, False),
    ]
    draw_gantt(axes[0], "Không có Data-Forwarding: cần 5 No-op (45% số lệnh) → hoàn tất hết chu kỳ 13 (14 chu kỳ)", rows_nofwd, 14)

    # With data-forwarding: 6 instructions, finishes at cycle 8 (9 cycles: 0..8) — Ch.4 p35-36
    rows_fwd = [
        ("100: Load a", 0, False),
        ("101: Load b", 1, False),
        ("102: Load c", 2, False),
        ("103: Add sum", 3, False),
        ("104: Add total", 4, False),
        ("105: Store total", 5, False),
    ]
    hl = [
        (3, 4.0, 4, 2.0, "F1: b"),
        (5, 2.0, 5, 1.0, "F2: sum"),
        (6, 1.0, 7, 0.0, "F2: total"),
    ]
    draw_gantt(axes[1], "Có Data-Forwarding (F1: 1-stage, F2: 2-stage): 0 No-op → hoàn tất hết chu kỳ 8 (9 chu kỳ, nhanh hơn 1,56×)", rows_fwd, 14, hl)

    fig.suptitle("Pipeline RISC cho:  sum = a + b;  total = sum + c  (Ch.4, p34–36)",
                 fontsize=12.2, fontweight="bold", y=0.98)
    fig.subplots_adjust(left=0.14, right=0.97, top=0.90, bottom=0.09)
    fig.savefig(OUT / "c04_risc_pipeline_forwarding.png", dpi=170)
    plt.close(fig)


def fig15_risc_branch_prediction():
    fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.4))

    def draw_cmp(ax, title, bars, colors, labels):
        x = np.arange(len(bars))
        b = ax.bar(x, bars, color=colors, width=0.58, edgecolor="#1e293b", lw=1.2)
        for rect, val in zip(b, bars):
            ax.text(rect.get_x() + rect.get_width() / 2, val + 0.25, f"{val} chu kỳ",
                    ha="center", va="bottom", fontsize=9.8, fontweight="bold")
        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=9.2, fontweight="bold")
        ax.set_ylim(0, 12.5)
        ax.set_ylabel("Tổng số chu kỳ thực thi (0..k)", fontsize=9.5)
        ax.grid(axis="y", linestyle="--", alpha=0.45)
        ax.set_title(title, fontsize=10.5, fontweight="bold")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    draw_cmp(axes[0], "Không dự đoán nhánh (chèn No-op, p37)",
             [10, 10], ["#64748b", "#94a3b8"],
             ["Branch NOT taken\n(a < b)\n6 No-op", "Branch TAKEN\n(a ≥ b)\n3 No-op"])
    draw_cmp(axes[1], "Có dự đoán nhánh: luôn NOT taken (p38)",
             [8, 9], ["#16a34a", "#d97706"],
             ["Đoán ĐÚNG (NOT taken)\n(a < b)\nFlush sau Jump (1 lệnh)", "Đoán SAI (TAKEN)\n(a ≥ b)\nFlush sau Bgoeq (2 lệnh)"])

    fig.suptitle("Hiệu quả Branch Prediction trên đoạn lệnh if (a ≥ b) ... else ... (CE118 Ch.4, p37–38)",
                 fontsize=12, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(OUT / "c04_risc_branch_prediction.png", dpi=170)
    plt.close(fig)


def fig16_addressing_modes():
    fig, ax = plt.subplots(figsize=(11.2, 5.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    modes = [
        ("1. Implied", "Toán hạng ngầm định\n(ACC, Status)", "VD: Clear ACC, Reset flag", "#dbeafe", "#1d4ed8"),
        ("2. Immediate", "Hằng số nằm ngay\ntrong lệnh", "VD: Add R2, R3, #1\n(tăng vòng lặp, hệ số)", "#dcfce7", "#15803d"),
        ("3. Direct", "Lệnh chứa địa chỉ\nô nhớ của toán hạng", "EA = Addr\nToán hạng = Mem[Addr]", "#fef3c7", "#b45309"),
        ("4. Indirect", "Lệnh trỏ tới ô nhớ\nchứa địa chỉ thật", "EA = Mem[Addr]\nToán hạng = Mem[Mem[Addr]]", "#fee2e2", "#b91c1c"),
        ("5. Relative", "Địa chỉ = PC + Offset\n(hoặc Base + Offset)", "Dùng cho nhánh (branch),\ntra bảng (lookup)", "#e0e7ff", "#4338ca"),
        ("6. Indexed", "Địa chỉ = Base +\nRF[Index] (tự tăng)", "Dùng cho mảng (array),\nstack / queue", "#fce7f3", "#be185d"),
    ]
    for i, (title, desc, ex, fc, ec) in enumerate(modes):
        col = i % 3
        row = i // 3
        x = 0.4 + col * 3.85
        y = 3.2 - row * 2.65
        box = FancyBboxPatch((x, y), 3.45, 2.2, boxstyle="round,pad=0.08", fc=fc, ec=ec, lw=1.8)
        ax.add_patch(box)
        ax.text(x + 1.725, y + 1.82, title, ha="center", va="center", fontsize=10.5, fontweight="bold", color=ec)
        ax.text(x + 1.725, y + 1.15, desc, ha="center", va="center", fontsize=8.8, color="#1e293b")
        ax.text(x + 1.725, y + 0.42, ex, ha="center", va="center", fontsize=8.0, color="#334155",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=ec, alpha=0.85))

    ax.set_title("6 chế độ định địa chỉ (Addressing Modes) — CE118 Ch.4, p14–15",
                 fontsize=12.5, fontweight="bold", pad=8)
    fig.tight_layout()
    fig.savefig(OUT / "c04_addressing_modes.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    fig13_instruction_cycle()
    fig14_risc_pipeline_forwarding()
    fig15_risc_branch_prediction()
    fig16_addressing_modes()
    print("Generated 4 Chapter 4 figures.")

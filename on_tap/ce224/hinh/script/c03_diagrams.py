"""Generate clean educational diagrams for CE224 Chapter 3 (Week 3).

Outputs:
  - ../c03_pipeline_3stage.png
  - ../c03_cache_address_amat.png
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


OUT_DIR = Path(__file__).resolve().parent.parent
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

# Consistent color palette
C_FETCH = "#4C78A8"
C_DECODE = "#F58518"
C_EXEC = "#54A24B"
C_STALL = "#D9D9D9"
C_FLUSH = "#E45756"
C_TAG = "#4C78A8"
C_IDX = "#F58518"
C_OFF = "#54A24B"
C_TEXT = "#1F2937"
C_MUTED = "#6B7280"
C_BG_CARD = "#F8FAFC"


def _draw_stage_box(ax, x, y, w, h, label, color, hatch=None, text_color="white", edgecolor="#1F2937", lw=1.0, fontsize=10, text_bbox=None):
    rect = mpatches.FancyBboxPatch(
        (x + 0.06, y + 0.08),
        w - 0.12,
        h - 0.16,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        facecolor=color,
        edgecolor=edgecolor,
        linewidth=lw,
        hatch=hatch,
    )
    ax.add_patch(rect)
    ax.text(
        x + w / 2,
        y + h / 2,
        label,
        ha="center",
        va="center",
        fontsize=fontsize,
        fontweight="bold",
        color=text_color,
        bbox=text_bbox,
    )


def make_pipeline_diagram():
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(11.5, 6.8), gridspec_kw={"height_ratios": [1.0, 1.25]}
    )
    fig.patch.set_facecolor("white")

    fig.suptitle(
        "Pipeline 3 tầng (Fetch – Decode – Execute) của ARM Cortex-M4 & Hazard",
        fontsize=14,
        fontweight="bold",
        color=C_TEXT,
        y=0.97,
    )

    # ---------- Top subplot: Normal 3-stage pipeline ----------
    ax1.set_title(
        "A. Thực thi bình thường — 3 lệnh đồng thời trong lõi (tăng thông lượng, PC = địa chỉ lệnh hiện tại + 4)",
        fontsize=10.5,
        fontweight="bold",
        color=C_TEXT,
        loc="left",
        pad=22,
    )

    insts_a = ["I1: ADD r0,r1,r2", "I2: LDR r3,[r4]", "I3: MOV r5,#1", "I4: ORR r6,r5,r3", "I5: STR r6,[r4]"]
    n_cycles_a = 7
    ax1.set_xlim(0, n_cycles_a)
    ax1.set_ylim(0, len(insts_a))

    for row, name in enumerate(insts_a):
        y = len(insts_a) - 1 - row
        # Light horizontal row guide
        if row % 2 == 0:
            ax1.axhspan(y, y + 1, color="#F3F4F6", zorder=0)
        _draw_stage_box(ax1, row, y, 1, 1, "F", C_FETCH)
        _draw_stage_box(ax1, row + 1, y, 1, 1, "D", C_DECODE)
        _draw_stage_box(ax1, row + 2, y, 1, 1, "E", C_EXEC)

    # Vertical grid lines for cycles
    for c in range(n_cycles_a + 1):
        ax1.axvline(c, color="#CBD5E1", linewidth=0.8, linestyle="--", zorder=0)

    # Annotation box for steady-state 3 instructions at Cycle 3
    highlight = mpatches.Rectangle((2, 0), 1, len(insts_a), fill=False, edgecolor="#1D4ED8", linewidth=1.8, linestyle="-")
    ax1.add_patch(highlight)
    ax1.text(
        2.5,
        len(insts_a) + 0.08,
        "Chu kỳ 3: 3 lệnh song song",
        ha="center",
        va="bottom",
        fontsize=8.5,
        fontweight="bold",
        color="#1D4ED8",
    )

    ax1.set_yticks([len(insts_a) - 0.5 - i for i in range(len(insts_a))])
    ax1.set_yticklabels(insts_a, fontsize=9.5, color=C_TEXT)
    ax1.set_xticks([i + 0.5 for i in range(n_cycles_a)])
    ax1.set_xticklabels([f"C{i+1}" for i in range(n_cycles_a)], fontsize=9.5, color=C_TEXT)
    ax1.tick_params(length=0)
    for spine in ax1.spines.values():
        spine.set_visible(False)

    # ---------- Bottom subplot: Data Hazard & Control Hazard ----------
    ax2.set_title(
        "B. Trở ngại đường ống (Hazard) — Stall/Bubble khi phụ thuộc dữ liệu & Flush khi rẽ nhánh",
        fontsize=10.5,
        fontweight="bold",
        color=C_TEXT,
        loc="left",
        pad=10,
    )

    insts_b = [
        "I1: ADD r0,r1,r2",
        "I2: SUB r3,r0,r4  [RAW]",
        "I3: BEQ target  [lấy nhánh]",
        "I4: MOV r5,#0  [bị xả]",
        "I5: target: STR r3,[r6]",
    ]
    n_cycles_b = 9
    ax2.set_xlim(0, n_cycles_b)
    ax2.set_ylim(0, len(insts_b))

    for row in range(len(insts_b)):
        y = len(insts_b) - 1 - row
        if row % 2 == 0:
            ax2.axhspan(y, y + 1, color="#F3F4F6", zorder=0)

    # Row 0: I1 ADD
    y0 = 4
    _draw_stage_box(ax2, 0, y0, 1, 1, "F", C_FETCH)
    _draw_stage_box(ax2, 1, y0, 1, 1, "D", C_DECODE)
    _draw_stage_box(ax2, 2, y0, 1, 1, "E", C_EXEC)

    # Row 1: I2 SUB (1-cycle bubble/stall waiting for r0 if no forwarding)
    y1 = 3
    _draw_stage_box(ax2, 1, y1, 1, 1, "F", C_FETCH)
    _draw_stage_box(ax2, 2, y1, 1, 1, "D", C_DECODE)
    _draw_stage_box(
        ax2, 3, y1, 1, 1, "STALL", C_STALL, hatch="///", text_color=C_TEXT, fontsize=8.3,
        text_bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.88),
    )
    _draw_stage_box(ax2, 4, y1, 1, 1, "E", C_EXEC)

    # Arrow from I1.E -> I2.E (data dependency r0), routed cleanly above STALL
    ax2.annotate(
        "",
        xy=(4.35, y1 + 0.90),
        xytext=(2.90, y0 + 0.30),
        arrowprops=dict(arrowstyle="->", color="#B91C1C", lw=1.7, connectionstyle="arc3,rad=-0.12"),
    )
    ax2.text(3.60, y0 + 0.12, "r0", fontsize=8.5, fontweight="bold", color="#B91C1C", ha="center", va="bottom",
             bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="#B91C1C", lw=0.7))

    # Row 2: I3 BEQ target (taken -> executes at C5, resolves target)
    y2 = 2
    _draw_stage_box(ax2, 3, y2, 1, 1, "F", C_FETCH)
    _draw_stage_box(ax2, 4, y2, 1, 1, "D", C_DECODE)
    _draw_stage_box(ax2, 5, y2, 1, 1, "E", C_EXEC)

    # Row 3: I4 fetched sequentially after BEQ -> flushed
    y3 = 1
    _draw_stage_box(ax2, 4, y3, 1, 1, "F", C_FETCH)
    _draw_stage_box(
        ax2, 5, y3, 1, 1, "FLUSH", C_FLUSH, hatch="xxx", text_color="white", fontsize=8.2,
        text_bbox=dict(boxstyle="round,pad=0.18", facecolor=C_FLUSH, edgecolor="none", alpha=0.92),
    )

    # Row 4: I5 target instruction fetched after branch resolves
    y4 = 0
    _draw_stage_box(ax2, 6, y4, 1, 1, "F", C_FETCH)
    _draw_stage_box(ax2, 7, y4, 1, 1, "D", C_DECODE)
    _draw_stage_box(ax2, 8, y4, 1, 1, "E", C_EXEC)

    # Arrow from I3.E -> I5.F (branch redirects PC)
    ax2.annotate(
        "",
        xy=(6.12, y4 + 0.65),
        xytext=(5.88, y2 + 0.25),
        arrowprops=dict(arrowstyle="->", color="#7C3AED", lw=1.6, connectionstyle="arc3,rad=-0.15"),
    )

    for c in range(n_cycles_b + 1):
        ax2.axvline(c, color="#CBD5E1", linewidth=0.8, linestyle="--", zorder=0)

    ax2.set_yticks([len(insts_b) - 0.5 - i for i in range(len(insts_b))])
    ax2.set_yticklabels(insts_b, fontsize=9.2, color=C_TEXT)
    ax2.set_xticks([i + 0.5 for i in range(n_cycles_b)])
    ax2.set_xticklabels([f"C{i+1}" for i in range(n_cycles_b)], fontsize=9.5, color=C_TEXT)
    ax2.tick_params(length=0)
    for spine in ax2.spines.values():
        spine.set_visible(False)

    # Legend at bottom
    legend_handles = [
        mpatches.Patch(facecolor=C_FETCH, edgecolor=C_TEXT, label="F: Fetch (Nạp lệnh)"),
        mpatches.Patch(facecolor=C_DECODE, edgecolor=C_TEXT, label="D: Decode (Giải mã)"),
        mpatches.Patch(facecolor=C_EXEC, edgecolor=C_TEXT, label="E: Execute (Thực thi)"),
        mpatches.Patch(facecolor=C_STALL, edgecolor=C_TEXT, hatch="///", label="STALL / Bubble (Chèn NOP / Interlock)"),
        mpatches.Patch(facecolor=C_FLUSH, edgecolor=C_TEXT, hatch="xxx", label="FLUSH (Xả lệnh đoán sai)"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="lower center",
        ncol=3,
        frameon=True,
        facecolor=C_BG_CARD,
        edgecolor="#CBD5E1",
        fontsize=9,
        bbox_to_anchor=(0.5, 0.015),
    )

    plt.tight_layout(rect=[0, 0.085, 1, 0.935], h_pad=2.4)
    out_path = OUT_DIR / "c03_pipeline_3stage.png"
    fig.savefig(out_path, dpi=180, facecolor="white")
    plt.close(fig)
    return out_path


def make_cache_diagram():
    fig = plt.figure(figsize=(12.0, 7.2))
    fig.patch.set_facecolor("white")

    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.35], width_ratios=[1.0, 1.15], hspace=0.42, wspace=0.28)
    ax_addr = fig.add_subplot(gs[0, :])
    ax_bar = fig.add_subplot(gs[1, 0])
    ax_line = fig.add_subplot(gs[1, 1])

    fig.suptitle(
        "Tách trường địa chỉ Cache (32-bit) & Phân tích hiệu năng AMAT (Tuần 3, s25, s29–s30)",
        fontsize=13.5,
        fontweight="bold",
        color=C_TEXT,
        y=0.97,
    )

    # ---------- Top panel: Address splitting ----------
    ax_addr.set_xlim(0, 100)
    ax_addr.set_ylim(0, 10)
    ax_addr.axis("off")

    ax_addr.text(
        0,
        9.1,
        "A. Cấu trúc tách trường địa chỉ — Ví dụ: (m, S, E, B) = (32, 8, 1, 8) → s = 3, b = 3, t = 26, C = 64 byte",
        fontsize=10.8,
        fontweight="bold",
        color=C_TEXT,
        va="center",
    )

    # Draw proportional-ish readable boxes (visual width exaggerated for s and b so labels fit cleanly)
    bx_tag = (2, 4.1, 56, 2.8)
    bx_idx = (58, 4.1, 20, 2.8)
    bx_off = (78, 4.1, 20, 2.8)

    for (x, y, w, h), color, title, sub in [
        (bx_tag, C_TAG, "TAG (t = m − s − b = 26 bit)", "Bước 2: So sánh tag & kiểm tra valid bit"),
        (bx_idx, C_IDX, "SET INDEX (s = 3 bit)", "Bước 1: Chọn tập (0..7)"),
        (bx_off, C_OFF, "OFFSET (b = 3 bit)", "Bước 3: Chọn byte/từ"),
    ]:
        rect = mpatches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.05,rounding_size=0.35",
            facecolor=color, edgecolor=C_TEXT, linewidth=1.2,
        )
        ax_addr.add_patch(rect)
        ax_addr.text(x + w / 2, y + h * 0.62, title, ha="center", va="center", color="white", fontsize=10.5, fontweight="bold")
        ax_addr.text(x + w / 2, y + h * 0.28, sub, ha="center", va="center", color="#F8FAFC", fontsize=8.4)

    # Bit index labels above boxes
    ax_addr.text(3.2, 7.25, "bit 31", ha="left", va="bottom", fontsize=9, fontweight="bold", color=C_MUTED)
    ax_addr.text(56.8, 7.25, "bit 6", ha="right", va="bottom", fontsize=9, fontweight="bold", color=C_MUTED)
    ax_addr.text(59.2, 7.25, "bit 5", ha="left", va="bottom", fontsize=9, fontweight="bold", color=C_MUTED)
    ax_addr.text(76.8, 7.25, "bit 3", ha="right", va="bottom", fontsize=9, fontweight="bold", color=C_MUTED)
    ax_addr.text(79.2, 7.25, "bit 2", ha="left", va="bottom", fontsize=9, fontweight="bold", color=C_MUTED)
    ax_addr.text(96.8, 7.25, "bit 0", ha="right", va="bottom", fontsize=9, fontweight="bold", color=C_MUTED)

    # Callout boxes below
    note_y = 1.65
    ax_addr.annotate(
        "",
        xy=(68, 4.05), xytext=(68, note_y + 1.15),
        arrowprops=dict(arrowstyle="->", color=C_IDX, lw=1.6),
    )
    ax_addr.text(
        50,
        1.15,
        "Vì sao dùng bit GIỮA làm Set Index?  →  Các khối liên tiếp trong bộ nhớ rơi vào các tập khác nhau, giảm lỗi xung đột (conflict miss).\n"
        "Kiểm tra nhanh (Slide s35): Mảng int data[16] @ 0x00 (4 B/phần tử = 64 B) → 8 miss (cold) + 8 hit (cục bộ không gian) = 50% miss.",
        ha="center",
        va="center",
        fontsize=8.8,
        color=C_TEXT,
        bbox=dict(boxstyle="round,pad=0.45", facecolor=C_BG_CARD, edgecolor="#CBD5E1", lw=1.0),
    )

    # ---------- Bottom-left panel: Stacked bar chart from Slide s29 ----------
    configs = ["2 KB\n(miss 15%\nhit = 2)", "4 KB ★\n(miss 6,5%\nhit = 3)", "8 KB\n(miss 5,565%\nhit = 4)"]
    miss_rates = np.array([0.15, 0.065, 0.05565])
    hit_costs = np.array([2.0, 3.0, 4.0])
    miss_cost = 20.0

    hit_contrib = (1.0 - miss_rates) * hit_costs
    miss_contrib = miss_rates * miss_cost
    totals = hit_contrib + miss_contrib

    x_pos = np.arange(len(configs))
    width = 0.56

    b1 = ax_bar.bar(x_pos, hit_contrib, width, label="(1 − miss) × hit_cost", color="#4C78A8", edgecolor=C_TEXT, lw=0.8)
    b2 = ax_bar.bar(x_pos, miss_contrib, width, bottom=hit_contrib, label="miss × miss_cost (= 20)", color="#E45756", edgecolor=C_TEXT, lw=0.8)

    for i in range(len(configs)):
        ax_bar.text(x_pos[i], hit_contrib[i] / 2, f"{hit_contrib[i]:.3f}", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
        ax_bar.text(x_pos[i], hit_contrib[i] + miss_contrib[i] / 2, f"{miss_contrib[i]:.3f}", ha="center", va="center", color="white", fontsize=8.2, fontweight="bold")
        ax_bar.text(x_pos[i], totals[i] + 0.14, f"{totals[i]:.3f}" if i != 2 else "4.890*", ha="center", va="bottom", color=C_TEXT, fontsize=9.8, fontweight="bold")

    ax_bar.set_title("B. Thành phần AMAT theo kích thước (Slide s29)", fontsize=10.3, fontweight="bold", color=C_TEXT, loc="left", pad=8)
    ax_bar.set_ylabel("Chu kỳ trung bình (AMAT)", fontsize=9.5, color=C_TEXT)
    ax_bar.set_xticks(x_pos)
    ax_bar.set_xticklabels(configs, fontsize=8.8, color=C_TEXT)
    ax_bar.set_ylim(0, 6.9)
    ax_bar.grid(axis="y", linestyle="--", alpha=0.45)
    ax_bar.set_axisbelow(True)
    ax_bar.legend(loc="upper center", ncol=1, fontsize=8.3, frameon=True, facecolor="white", edgecolor="#CBD5E1")
    ax_bar.text(0.99, 0.03, "*Chính xác: 4,8904 chu kỳ", ha="right", va="bottom", fontsize=7.6, color=C_TEXT,
                transform=ax_bar.transAxes,
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#CBD5E1", alpha=0.9))
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)

    # ---------- Bottom-right panel: AMAT vs Hit Rate ----------
    hit_rates = np.linspace(0.70, 1.00, 121)
    for hc, col, ls, lbl in [
        (2.0, "#4C78A8", "-", "hit_cost = 2 (2 KB)"),
        (3.0, "#54A24B", "--", "hit_cost = 3 (4 KB)"),
        (4.0, "#F58518", "-.", "hit_cost = 4 (8 KB)"),
    ]:
        amat_curve = hit_rates * hc + (1.0 - hit_rates) * miss_cost
        ax_line.plot(hit_rates * 100, amat_curve, color=col, linestyle=ls, linewidth=2.0, label=lbl)

    # Mark the 3 slide s29 operating points
    pts = [
        (85.0, totals[0], "#4C78A8", "2 KB (4.700)", (-8, 12)),
        (93.5, totals[1], "#54A24B", "4 KB ★ (4.105)", (-30, -18)),
        (94.435, totals[2], "#F58518", "8 KB (4.890)", (-56, 12)),
    ]
    for hr, yv, col, txt, offset in pts:
        ax_line.scatter([hr], [yv], color=col, edgecolor=C_TEXT, s=68, zorder=5)
        ax_line.annotate(
            txt,
            xy=(hr, yv),
            xytext=offset,
            textcoords="offset points",
            fontsize=8.2,
            fontweight="bold",
            color=C_TEXT,
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor=col, lw=0.9),
            arrowprops=dict(arrowstyle="->", color=col, lw=1.0),
        )

    ax_line.set_title("C. AMAT theo Hit Rate (miss_cost = 20 chu kỳ)", fontsize=10.3, fontweight="bold", color=C_TEXT, loc="left", pad=8)
    ax_line.set_xlabel("Hit Rate (%)", fontsize=9.5, color=C_TEXT)
    ax_line.set_ylabel("AMAT (chu kỳ)", fontsize=9.5, color=C_TEXT)
    ax_line.set_xlim(70, 100)
    ax_line.set_ylim(1.5, 8.2)
    ax_line.grid(True, linestyle="--", alpha=0.45)
    ax_line.legend(loc="upper right", fontsize=8.3, frameon=True, facecolor="white", edgecolor="#CBD5E1")
    ax_line.spines["top"].set_visible(False)
    ax_line.spines["right"].set_visible(False)

    plt.subplots_adjust(left=0.07, right=0.97, top=0.90, bottom=0.13)
    out_path = OUT_DIR / "c03_cache_address_amat.png"
    fig.savefig(out_path, dpi=180, facecolor="white")
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    p1 = make_pipeline_diagram()
    p2 = make_cache_diagram()
    print(f"Generated:\n  - {p1}\n  - {p2}")

"""Generate diagram of Cortex-M4 3-stage pipeline and data/control hazards."""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams["font.family"] = "DejaVu Sans"

fig, axes = plt.subplots(3, 1, figsize=(11, 6.8), gridspec_kw={"height_ratios": [1.05, 1.2, 1.2]})
fig.suptitle("Pipeline 3 tầng Cortex-M4 & Trở ngại đường ống (Pipeline Hazards)", fontsize=14, fontweight="bold", y=0.98)

colors = {
    "F": "#4A90E2",
    "D": "#F5A623",
    "E": "#7ED321",
    "S": "#D0021B",
    "X": "#9B9B9B",
}

def draw_cell(ax, cycle, row, label, stage_key, text_color="white"):
    rect = patches.FancyBboxPatch(
        (cycle - 0.42, row - 0.34), 0.84, 0.68,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        linewidth=1.0, edgecolor="#222222", facecolor=colors[stage_key], alpha=0.92
    )
    ax.add_patch(rect)
    ax.text(cycle, row, label, ha="center", va="center", fontsize=9.5, fontweight="bold", color=text_color)

# Panel 1: Normal 3-stage pipeline
ax = axes[0]
ax.set_title("1. Thực thi bình thường (3 lệnh liên tiếp cùng tồn tại ở chu kỳ 3–4)", fontsize=11, fontweight="bold", loc="left", pad=6)
insts_1 = ["I1: MOV r1, #1", "I2: MOV r2, #2", "I3: MOV r3, #3", "I4: MOV r4, #4"]
for i, inst in enumerate(insts_1):
    y = len(insts_1) - 1 - i
    draw_cell(ax, i + 1, y, "F", "F")
    draw_cell(ax, i + 2, y, "D", "D")
    draw_cell(ax, i + 3, y, "E", "E")
ax.set_yticks(range(len(insts_1)))
ax.set_yticklabels(list(reversed(insts_1)), fontsize=9.5)
ax.set_xticks(range(1, 8))
ax.set_xticklabels([f"C{c}" for c in range(1, 8)], fontsize=9.5)
ax.set_xlim(0.4, 7.6)
ax.set_ylim(-0.6, len(insts_1) - 0.4)
ax.grid(axis="x", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Panel 2: Data hazard (stall/bubble vs forwarding)
ax = axes[1]
ax.set_title("2. Trở ngại dữ liệu (Data Hazard): SUB phụ thuộc kết quả r0 của ADD", fontsize=11, fontweight="bold", loc="left", pad=6)
insts_2 = ["A: ADD r0, r1, r2", "B: SUB r3, r0, r4 (stall)", "C: ORR r5, r6, r7"]
y_map = [2, 1, 0]
# A
draw_cell(ax, 1, y_map[0], "F", "F")
draw_cell(ax, 2, y_map[0], "D", "D")
draw_cell(ax, 3, y_map[0], "E (ghi r0)", "E")
# B with bubble
draw_cell(ax, 2, y_map[1], "F", "F")
draw_cell(ax, 3, y_map[1], "D (chờ)", "S")
draw_cell(ax, 4, y_map[1], "E", "E")
# C delayed
draw_cell(ax, 3, y_map[2], "F", "F")
draw_cell(ax, 4, y_map[2], "D", "D")
draw_cell(ax, 5, y_map[2], "E", "E")
# Forwarding arrow
ax.annotate(
    "Forwarding (giảm stall)",
    xy=(3.58, y_map[1] + 0.12), xytext=(3.42, y_map[0] - 0.12),
    arrowprops=dict(arrowstyle="->", color="#1A5276", lw=1.8, connectionstyle="arc3,rad=-0.25"),
    fontsize=8.5, color="#1A5276", fontweight="bold",
    ha="left", va="center"
)
ax.set_yticks(y_map)
ax.set_yticklabels(insts_2, fontsize=9.5)
ax.set_xticks(range(1, 8))
ax.set_xticklabels([f"C{c}" for c in range(1, 8)], fontsize=9.5)
ax.set_xlim(0.4, 7.6)
ax.set_ylim(-0.6, 2.6)
ax.grid(axis="x", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Panel 3: Control hazard (branch taken -> flush)
ax = axes[2]
ax.set_title("3. Trở ngại điều khiển (Control Hazard): rẽ nhánh làm xả (flush) lệnh đã nạp nhầm", fontsize=11, fontweight="bold", loc="left", pad=6)
insts_3 = ["BNE label (nhảy)", "I+1 (nạp nhầm)", "I+2 (nạp nhầm)", "label: Target"]
y_map3 = [3, 2, 1, 0]
draw_cell(ax, 1, y_map3[0], "F", "F")
draw_cell(ax, 2, y_map3[0], "D", "D")
draw_cell(ax, 3, y_map3[0], "E (đổi PC)", "E")
draw_cell(ax, 2, y_map3[1], "F", "F")
draw_cell(ax, 3, y_map3[1], "Flush", "X")
draw_cell(ax, 3, y_map3[2], "Flush", "X")
draw_cell(ax, 4, y_map3[3], "F", "F")
draw_cell(ax, 5, y_map3[3], "D", "D")
draw_cell(ax, 6, y_map3[3], "E", "E")
ax.set_yticks(y_map3)
ax.set_yticklabels(insts_3, fontsize=9.5)
ax.set_xticks(range(1, 8))
ax.set_xticklabels([f"C{c}" for c in range(1, 8)], fontsize=9.5)
ax.set_xlim(0.4, 7.6)
ax.set_ylim(-0.6, 3.6)
ax.grid(axis="x", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Legend
legend_handles = [
    patches.Patch(color=colors["F"], label="F: Fetch (Nạp lệnh)"),
    patches.Patch(color=colors["D"], label="D: Decode (Giải mã)"),
    patches.Patch(color=colors["E"], label="E: Execute (Thực thi)"),
    patches.Patch(color=colors["S"], label="Stall / Bubble (Chờ)"),
    patches.Patch(color=colors["X"], label="Flush (Xả pipeline)"),
]
fig.legend(handles=legend_handles, loc="lower center", ncol=5, frameon=True, fontsize=9, bbox_to_anchor=(0.5, 0.01))

plt.tight_layout(rect=[0, 0.06, 1, 0.94])
out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "c03_pipeline_hazard.png")
plt.savefig(out_path, dpi=180)
print(f"Saved: {out_path}")

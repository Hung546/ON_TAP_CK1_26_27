"""Generate Hu's level scheduling DAG and Gantt chart for CE224 Chapter 7."""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

fig = plt.figure(figsize=(10.5, 4.6), dpi=160)
gs = fig.add_gridspec(1, 2, width_ratios=[1.05, 1.35], wspace=0.22)

# Left panel: Precedence DAG with Hu levels
ax1 = fig.add_subplot(gs[0])
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 8)
ax1.axis("off")
ax1.set_title("Đồ thị ưu tiên & Mức Hu (eᵢ = 1)", fontsize=11.5, fontweight="bold", pad=8)

nodes = {
    "τ1": (5.0, 6.6, "L = 3", "#1971c2"),
    "τ2": (3.2, 4.2, "L = 2", "#0ca678"),
    "τ3": (6.8, 4.2, "L = 2", "#0ca678"),
    "τ4": (1.8, 1.8, "L = 1", "#f08c00"),
    "τ5": (4.4, 1.8, "L = 1", "#f08c00"),
    "τ6": (6.8, 1.8, "L = 1", "#f08c00"),
}

edges = [
    ("τ1", "τ2"),
    ("τ1", "τ3"),
    ("τ2", "τ4"),
    ("τ2", "τ5"),
    ("τ3", "τ6"),
]

for src, dst in edges:
    x1, y1, _, _ = nodes[src]
    x2, y2, _, _ = nodes[dst]
    ax1.annotate(
        "",
        xy=(x2, y2 + 0.52),
        xytext=(x1, y1 - 0.52),
        arrowprops=dict(arrowstyle="-|>", color="#495057", lw=1.6, shrinkA=0, shrinkB=0),
    )

for name, (x, y, lvl, color) in nodes.items():
    circ = mpatches.Circle((x, y), 0.55, facecolor=color, edgecolor="white", linewidth=1.8, zorder=4)
    ax1.add_patch(circ)
    ax1.text(x, y, name, color="white", ha="center", va="center", fontsize=11, fontweight="bold", zorder=5)
    ax1.text(x, y - 0.85, lvl, color="#212529", ha="center", va="center", fontsize=8.8, fontweight="bold")

# Right panel: Gantt charts for 2 CPUs vs 3 CPUs
ax2 = fig.add_subplot(gs[1])
ax2.set_xlim(0, 3.6)
ax2.set_ylim(-0.6, 5.8)
ax2.set_title("Giản đồ Gantt: 2 vi xử lý vs 3 vi xử lý", fontsize=11.5, fontweight="bold", pad=8)
ax2.set_xlabel("Thời gian (đơn vị)", fontsize=10)
ax2.set_xticks([0, 1, 2, 3])
ax2.grid(axis="x", linestyle=":", alpha=0.6)

# 2 processors: makespan = 3
bars_2p = [
    ("P1 (2 lõi)", 4.6, [(0, 1, "τ1", "#1971c2"), (1, 1, "τ2", "#0ca678"), (2, 1, "τ4", "#f08c00")]),
    ("P2 (2 lõi)", 3.6, [(1, 1, "τ3", "#0ca678"), (2, 1, "τ5", "#f08c00")]),
]
# Wait: τ6 also needs to run! On 2 processors with all e_i=1:
# t=0..1: τ1 on P1 (P2 idle)
# t=1..2: τ2 on P1, τ3 on P2
# t=2..3: τ4 on P1, τ5 on P2
# t=3..4: τ6 on P1 -> makespan = 4 on 2 processors!
bars_2p = [
    ("P1 (2 lõi)", 4.6, [(0, 1, "τ1", "#1971c2"), (1, 1, "τ2", "#0ca678"), (2, 1, "τ4", "#f08c00"), (3, 1, "τ6", "#f08c00")]),
    ("P2 (2 lõi)", 3.6, [(1, 1, "τ3", "#0ca678"), (2, 1, "τ5", "#f08c00")]),
]
bars_3p = [
    ("P1 (3 lõi)", 2.0, [(0, 1, "τ1", "#1971c2"), (1, 1, "τ2", "#0ca678"), (2, 1, "τ4", "#f08c00")]),
    ("P2 (3 lõi)", 1.0, [(1, 1, "τ3", "#0ca678"), (2, 1, "τ5", "#f08c00")]),
    ("P3 (3 lõi)", 0.0, [(2, 1, "τ6", "#f08c00")]),
]

ax2.set_xlim(0, 4.4)
ax2.set_xticks([0, 1, 2, 3, 4])

yticks = []
ylabels = []
for row in bars_2p + bars_3p:
    label, y, segs = row
    yticks.append(y)
    ylabels.append(label)
    for start, dur, tname, color in segs:
        rect = mpatches.FancyBboxPatch(
            (start + 0.03, y - 0.34),
            dur - 0.06,
            0.68,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            facecolor=color,
            edgecolor="white",
            linewidth=1.2,
        )
        ax2.add_patch(rect)
        ax2.text(start + dur / 2, y, tname, color="white", ha="center", va="center", fontsize=10, fontweight="bold")

ax2.axhline(2.8, color="#adb5bd", linestyle="--", linewidth=1.0)
ax2.text(4.05, 5.2, "Makespan = 4", fontsize=9, fontweight="bold", color="#c92a2a", ha="right")
ax2.text(3.05, 2.55, "Makespan = 3", fontsize=9, fontweight="bold", color="#2b8a3e", ha="right")

ax2.set_yticks(yticks)
ax2.set_yticklabels(ylabels, fontsize=9.5)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.tight_layout()
out_path = "/home/cbg6682/Documents/Homework/CK1/on_tap/ce224/hinh/c07_hu_scheduling.png"
fig.savefig(out_path, bbox_inches="tight")
print(f"Saved: {out_path}")

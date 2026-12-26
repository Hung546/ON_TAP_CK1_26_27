"""Generate AMAT comparison chart for 2 KB, 4 KB, and 8 KB caches (Slide 29)."""
import os
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

labels = ["2 KB Cache\n(miss = 15%, hit = 2 cyc)", "4 KB Cache\n(miss = 6.5%, hit = 3 cyc)", "8 KB Cache\n(miss = 5.565%, hit = 4 cyc)"]
miss_rates = np.array([0.15, 0.065, 0.05565])
hit_costs = np.array([2.0, 3.0, 4.0])
miss_cost = 20.0

hit_contrib = (1.0 - miss_rates) * hit_costs
miss_contrib = miss_rates * miss_cost
amat = hit_contrib + miss_contrib

x = np.arange(len(labels))
width = 0.52

fig, ax = plt.subplots(figsize=(9.2, 5.2))
p1 = ax.bar(x, hit_contrib, width, label="Đóng góp Hit: (1 − miss) × hit_cost", color="#2E86C1")
p2 = ax.bar(x, miss_contrib, width, bottom=hit_contrib, label="Đóng góp Miss: miss × miss_cost (20 chu kỳ)", color="#E74C3C")

for i, total in enumerate(amat):
    ax.text(x[i], total + 0.12, f"AMAT = {total:.3f}", ha="center", va="bottom", fontsize=10.5, fontweight="bold", color="#1C2833")
    ax.text(x[i], hit_contrib[i] / 2, f"{hit_contrib[i]:.3f}", ha="center", va="center", fontsize=9.2, color="white", fontweight="bold")
    ax.text(x[i], hit_contrib[i] + miss_contrib[i] / 2, f"{miss_contrib[i]:.3f}", ha="center", va="center", fontsize=9.2, color="white", fontweight="bold")

# Highlight optimal bar
ax.annotate(
    "Tối ưu nhất",
    xy=(1, amat[1] + 0.45), xytext=(1, amat[1] + 1.15),
    ha="center", fontsize=9.8, fontweight="bold", color="#1E8449",
    arrowprops=dict(arrowstyle="->", color="#1E8449", lw=1.6)
)

ax.set_ylabel("Chi phí truy cập trung bình (chu kỳ)", fontsize=11)
ax.set_title("So sánh AMAT theo kích thước Cache (miss_cost = 20 chu kỳ cố định)", fontsize=13, fontweight="bold", pad=12)
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=9.8)
ax.set_ylim(0, 6.2)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.legend(loc="upper left", fontsize=9.5)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "c03_amat_chart.png")
plt.savefig(out_path, dpi=180)
print(f"Saved: {out_path}")
print("AMAT values:", [round(v, 3) for v in amat])

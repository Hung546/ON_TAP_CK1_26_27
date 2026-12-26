"""Generate Amdahl's Law speedup chart for CE224 Chapter 7."""

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

N = np.array([1, 2, 4, 8, 12, 16, 24, 32, 48, 64])
N_smooth = np.linspace(1, 64, 400)

p_values = [
    (0.50, "#6c757d", "P = 50% (trần 2.0×)"),
    (0.75, "#2b8a3e", "P = 75% (trần 4.0×)"),
    (0.85, "#e67700", "P = 85% (trần 6.67×)"),
    (0.90, "#1971c2", "P = 90% (trần 10.0×)"),
    (0.95, "#c92a2a", "P = 95% (trần 20.0×)"),
]

fig, ax = plt.subplots(figsize=(9, 5.4), dpi=160)

for p, color, label in p_values:
    s_smooth = 1.0 / ((1.0 - p) + p / N_smooth)
    ax.plot(N_smooth, s_smooth, color=color, linewidth=2.2, label=label)
    ax.axhline(1.0 / (1.0 - p), color=color, linestyle="--", linewidth=0.9, alpha=0.45)

# Highlight key points from Slide 5
highlights = [
    (8, 0.50, "1.8×", (8.5, 1.05), "#6c757d"),
    (8, 0.90, "4.7×", (5.5, 5.4), "#1971c2"),
    (16, 0.90, "6.4×", (16.5, 5.6), "#1971c2"),
    (16, 0.95, "9.1×", (16.8, 9.7), "#c92a2a"),
]
for n_pt, p_pt, txt, text_xy, col in highlights:
    y_pt = 1.0 / ((1.0 - p_pt) + p_pt / n_pt)
    ax.scatter([n_pt], [y_pt], color=col, s=55, zorder=5, edgecolor="white", linewidth=0.8)
    ax.annotate(
        f"({n_pt}, {y_pt:.1f}×)",
        xy=(n_pt, y_pt),
        xytext=text_xy,
        fontsize=8.5,
        color=col,
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=col, lw=0.8),
    )

ax.set_title("Định luật Amdahl: Tăng tốc S(N) = 1 / [(1 − P) + P/N]", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("Số lõi xử lý (N)", fontsize=11)
ax.set_ylabel("Hệ số tăng tốc S(N)", fontsize=11)
ax.set_xlim(1, 64)
ax.set_ylim(0, 21.5)
ax.set_xticks([1, 4, 8, 16, 32, 48, 64])
ax.grid(True, linestyle=":", alpha=0.55)
ax.legend(loc="upper left", fontsize=9, frameon=True, facecolor="white", edgecolor="#dee2e6")

# Print numerical verification
print("Amdahl verification:")
for p in [0.50, 0.85, 0.90, 0.95]:
    vals = {n: round(1.0 / ((1.0 - p) + p / n), 2) for n in [2, 4, 8, 16, 64]}
    print(f"  P={p:.2f}: {vals}, limit={1.0/(1.0-p):.2f}")

# P required for S(16) = 10
p_req = (1.0 - 1.0 / 10.0) / (1.0 - 1.0 / 16.0)
print(f"  P required for S(16)=10: {p_req:.4f} ({p_req*100:.2f}%)")

fig.tight_layout()
out_path = "/home/cbg6682/Documents/Homework/CK1/on_tap/ce224/hinh/c07_amdahl_speedup.png"
fig.savefig(out_path, bbox_inches="tight")
print(f"Saved: {out_path}")

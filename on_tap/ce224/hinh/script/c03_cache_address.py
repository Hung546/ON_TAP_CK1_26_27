"""Generate diagram of cache address bit-field partitioning."""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams["font.family"] = "DejaVu Sans"

fig, ax = plt.subplots(figsize=(11, 4.8))
ax.set_xlim(0, 100)
ax.set_ylim(0, 48)
ax.axis("off")

ax.text(50, 44.5, "Cấu trúc tách trường địa chỉ Cache (m = t + s + b)", ha="center", va="center", fontsize=14, fontweight="bold")
ax.text(50, 40.8, "Ví dụ Slide 25: (m, S, E, B) = (32, 8, 1, 8) → t = 26 bit, s = 3 bit, b = 3 bit  |  C = S × E × B = 64 byte", ha="center", va="center", fontsize=10.5, color="#333333")

# Row 1: General address format (m bits)
def draw_field(x, w, y, h, title, sub, facecolor, border="#222222"):
    rect = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.2,rounding_size=0.6",
        facecolor=facecolor, edgecolor=border, linewidth=1.4
    )
    ax.add_patch(rect)
    ax.text(x + w / 2, y + h * 0.62, title, ha="center", va="center", fontsize=11.5, fontweight="bold", color="white")
    ax.text(x + w / 2, y + h * 0.28, sub, ha="center", va="center", fontsize=9.2, color="#F2F2F2")

# General row
draw_field(8, 48, 28.5, 8.5, "Tag (t bit)", "m − s − b bit (định danh khối)", "#2E86C1")
draw_field(56.6, 18, 28.5, 8.5, "Set Index (s bit)", "s = log₂(S) chọn tập", "#E67E22")
draw_field(75.2, 16.8, 28.5, 8.5, "Block Offset (b bit)", "b = log₂(B) chọn byte/từ", "#27AE60")

ax.text(8, 38.0, "Bit MSB (m−1)", fontsize=8.8, color="#555555", ha="left")
ax.text(92, 38.0, "Bit LSB (0)", fontsize=8.8, color="#555555", ha="right")

# Example row: (32, 8, 1, 8)
ax.text(8, 24.8, "Ví dụ Direct-mapped: m = 32, S = 8, E = 1, B = 8", fontsize=10, fontweight="bold", color="#222222")
draw_field(8, 56, 15.5, 7.5, "Tag: 26 bit", "bit [31 : 6]", "#1F618D")
draw_field(64.6, 13.4, 15.5, 7.5, "Index: 3 bit", "bit [5 : 3]", "#CA6F1E")
draw_field(78.6, 13.4, 15.5, 7.5, "Offset: 3 bit", "bit [2 : 0]", "#1E8449")

# 3 lookup steps below
steps = [
    (22, "Bước 1: Set Selection", "Dùng s bit giữa chọn\ntập (set) trong cache", "#E67E22"),
    (50, "Bước 2: Line Matching", "So sánh Tag & kiểm tra\nValid bit = 1 trong tập", "#2E86C1"),
    (78, "Bước 3: Word Selection", "Dùng b bit thấp lấy\nđúng byte/word trong block", "#27AE60"),
]
for cx, title, desc, color in steps:
    box = patches.FancyBboxPatch(
        (cx - 12.5, 3.0), 25, 8.5, boxstyle="round,pad=0.3,rounding_size=0.8",
        facecolor="#F8F9F9", edgecolor=color, linewidth=1.6
    )
    ax.add_patch(box)
    ax.text(cx, 8.8, title, ha="center", va="center", fontsize=9.8, fontweight="bold", color=color)
    ax.text(cx, 5.4, desc, ha="center", va="center", fontsize=8.8, color="#333333")

# Arrows from example fields to steps
ax.annotate("", xy=(22, 11.8), xytext=(71.3, 15.3), arrowprops=dict(arrowstyle="->", color="#CA6F1E", lw=1.4, linestyle="--"))
ax.annotate("", xy=(50, 11.8), xytext=(36.0, 15.3), arrowprops=dict(arrowstyle="->", color="#1F618D", lw=1.4, linestyle="--"))
ax.annotate("", xy=(78, 11.8), xytext=(85.3, 15.3), arrowprops=dict(arrowstyle="->", color="#1E8449", lw=1.4, linestyle="--"))

plt.tight_layout()
out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "c03_cache_address.png")
plt.savefig(out_path, dpi=180)
print(f"Saved: {out_path}")

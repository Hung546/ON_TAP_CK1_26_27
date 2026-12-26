"""Generate I2C frame format, timing waveform, and protocol time comparison for CE224 Chapter 8."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10.5, 7.2), dpi=180,
                                     gridspec_kw={"height_ratios": [1.0, 1.35, 1.2]})
fig.suptitle("Khung truyền I²C, giản đồ sóng START/STOP & so sánh thời gian truyền",
             fontsize=12.5, fontweight="bold", color="#1e293b", y=0.98)

# ── Panel 1: I2C Frame Structure ──
ax1.set_xlim(0, 16)
ax1.set_ylim(0, 1.6)
ax1.axis("off")
ax1.text(0, 1.35, "A. Cấu trúc khung truyền I²C (Ghi 1 byte dữ liệu, địa chỉ 7 bit)",
         fontsize=10, fontweight="bold", color="#0f172a")

fields = [
    (0.0, 1.0, "S\n(START)", "#fef08a", "#a16207"),
    (1.0, 3.2, "Địa chỉ Slave\n(7 bit: A6..A0)", "#dbeafe", "#1d4ed8"),
    (4.2, 1.0, "R/W\n(0=Ghi)", "#e0e7ff", "#4338ca"),
    (5.2, 1.0, "ACK\n(Slave)", "#dcfce7", "#15803d"),
    (6.2, 3.6, "Dữ liệu Byte 1\n(8 bit: D7..D0, MSB trước)", "#f3e8ff", "#7e22ce"),
    (9.8, 1.0, "ACK\n(Slave)", "#dcfce7", "#15803d"),
    (10.8, 3.2, "... Byte k ...\n(tuỳ chọn)", "#f1f5f9", "#64748b"),
    (14.0, 1.0, "ACK/\nNACK", "#fed7aa", "#c2410c"),
    (15.0, 1.0, "P\n(STOP)", "#fecaca", "#b91c1c"),
]

for x, w, label, fc, ec in fields:
    rect = Rectangle((x, 0.25), w - 0.05, 0.9, facecolor=fc, edgecolor=ec, linewidth=1.5)
    ax1.add_patch(rect)
    ax1.text(x + (w - 0.05) / 2, 0.7, label, ha="center", va="center",
             fontsize=7.6, fontweight="bold", color="#0f172a")

ax1.text(8.0, 0.05, "Tổng 1 byte dữ liệu + 1 bit ACK = 9 xung clock SCL (Master phát ACK/NACK sau byte cuối khi Đọc).",
         ha="center", va="center", fontsize=8, style="italic", color="#475569")

# ── Panel 2: I2C START, Bit Valid, STOP Waveform ──
ax2.set_title("B. Giản đồ sóng SCL / SDA: Điều kiện START, truyền bit hợp lệ và STOP",
              loc="left", fontsize=10, fontweight="bold", color="#0f172a", pad=6)

t = np.array([0, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 9, 10])
# Simple step waveforms
scl_t = [0, 1.5, 1.5, 2.5, 2.5, 3.5, 3.5, 4.5, 4.5, 5.5, 5.5, 6.5, 6.5, 7.5, 7.5, 8.5, 10]
scl_y = [1, 1,   0,   0,   1,   1,   0,   0,   1,   1,   0,   0,   1,   1,   0,   0,   1]
# Offset SCL up
scl_y = [y * 0.6 + 1.2 for y in scl_y]
# Make clean square pulses
def square(edges, vals):
    xs, ys = [], []
    for i in range(len(vals)):
        xs.extend([edges[i], edges[i + 1]])
        ys.extend([vals[i], vals[i]])
    return xs, ys

scl_edges = [0, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6, 6.4, 7.2, 8.0, 10.0]
scl_vals  = [1, 0,   1,   0,   1,   0,   1,   0,   1,   1]
sx, sy = square(scl_edges, scl_vals)
sy = [v * 0.6 + 1.25 for v in sy]

sda_edges = [0, 1.1, 2.0, 3.6, 5.2, 6.8, 8.9, 10.0]
sda_vals  = [1, 0,   1,   0,   1,   0,   1]
dx, dy = square(sda_edges, sda_vals)
dy = [v * 0.6 + 0.25 for v in dy]

ax2.plot(sx, sy, color="#2563eb", linewidth=2.2, label="SCL (Clock)")
ax2.plot(dx, dy, color="#16a34a", linewidth=2.2, label="SDA (Data)")

# Highlight START and STOP
ax2.axvspan(0.8, 1.4, color="#fef08a", alpha=0.55)
ax2.text(1.1, 2.0, "START\n(SDA↓, SCL=1)", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#854d0e")

ax2.axvspan(8.6, 9.2, color="#fecaca", alpha=0.55)
ax2.text(8.9, 2.0, "STOP\n(SDA↑, SCL=1)", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#991b1b")

ax2.axvspan(2.4, 3.2, color="#dbeafe", alpha=0.45)
ax2.text(2.8, 0.05, "Ổn định\n(đọc bit)", ha="center", va="bottom", fontsize=7.2, color="#1e40af")

ax2.set_xlim(0, 10)
ax2.set_ylim(-0.05, 2.35)
ax2.set_yticks([0.55, 1.55])
ax2.set_yticklabels(["SDA", "SCL"], fontsize=9, fontweight="bold")
ax2.set_xticks([])
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.legend(loc="lower right", fontsize=8, frameon=True)

# ── Panel 3: Transmission Time Comparison (1 byte = 8 bits) ──
ax3.set_title("C. So sánh thời gian truyền 1 byte dữ liệu (µs) giữa các chuẩn nối tiếp",
              loc="left", fontsize=10, fontweight="bold", color="#0f172a", pad=6)

protocols = [
    "UART 9600 (8N1, 10 bit)",
    "UART 115200 (8N1, 10 bit)",
    "I²C Standard 100 kHz (9 clk)",
    "I²C Fast 400 kHz (9 clk)",
    "SPI 5 MHz (8 clk)",
]
# Times in microseconds (verified by calculation)
times_us = [
    10 / 9600 * 1e6,     # 1041.7 us
    10 / 115200 * 1e6,   # 86.8 us
    9 / 100000 * 1e6,    # 90.0 us
    9 / 400000 * 1e6,    # 22.5 us
    8 / 5000000 * 1e6,   # 1.6 us
]
bar_colors = ["#94a3b8", "#3b82f6", "#f59e0b", "#10b981", "#7c3aed"]

y_pos = np.arange(len(protocols))
bars = ax3.barh(y_pos, times_us, color=bar_colors, edgecolor="#1e293b", height=0.6)
ax3.set_yticks(y_pos)
ax3.set_yticklabels(protocols, fontsize=8.8)
ax3.set_xscale("log")
ax3.set_xlabel("Thời gian truyền 1 byte (µs, thang logarit)", fontsize=9)
ax3.grid(axis="x", linestyle="--", alpha=0.5)
ax3.set_xlim(1, 3500)

for bar, val in zip(bars, times_us):
    ax3.text(val * 1.12, bar.get_y() + bar.get_height() / 2,
             f"{val:.1f} µs", va="center", ha="left", fontsize=8.3, fontweight="bold", color="#0f172a")

ax3.invert_yaxis()
ax3.spines["top"].set_visible(False)
ax3.spines["right"].set_visible(False)

plt.tight_layout(rect=[0, 0, 1, 0.96])
out_path = "/home/cbg6682/Documents/Homework/CK1/on_tap/ce224/hinh/c08_i2c_frame_timing.png"
plt.savefig(out_path, bbox_inches="tight", dpi=180)
print("Saved:", out_path)

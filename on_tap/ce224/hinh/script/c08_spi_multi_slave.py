"""Generate SPI 1-Master Multi-Slave wiring diagram for CE224 Chapter 8."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

fig, ax = plt.subplots(figsize=(10, 5.2), dpi=180)
ax.set_xlim(0, 10)
ax.set_ylim(0, 5.5)
ax.axis("off")

# Title
ax.text(5.0, 5.15, "Sơ đồ kết nối SPI: 1 Master – 3 Slave (3 + n dây)",
        ha="center", va="center", fontsize=13, fontweight="bold", color="#1e293b")
ax.text(5.0, 4.82, "STM32F407: SCK, MOSI, MISO dùng chung; mỗi Slave cần 1 chân CS/NSS riêng",
        ha="center", va="center", fontsize=9.5, color="#475569")

# Master box
master = FancyBboxPatch((0.5, 1.3), 2.1, 2.8, boxstyle="round,pad=0.1",
                        facecolor="#dbeafe", edgecolor="#1d4ed8", linewidth=2)
ax.add_patch(master)
ax.text(1.55, 3.8, "MASTER\n(STM32F407)", ha="center", va="center",
        fontsize=10.5, fontweight="bold", color="#1e3a8a")

m_pins = [("SCK", 3.2), ("MOSI", 2.75), ("MISO", 2.3), ("CS1", 1.85), ("CS2", 1.55), ("CS3", 1.25)]
# Adjust master bottom slightly
master.set_y(1.0)
master.set_height(3.15)
for name, y in m_pins:
    ax.text(2.45, y, name, ha="right", va="center", fontsize=8.5, fontweight="bold", color="#0f172a")
    ax.plot([2.6, 2.72], [y, y], color="#0f172a", linewidth=1.5)

# Slave boxes
slaves = [
    ("SLAVE 1\n(W25Q16 Flash)", 3.5, "#dcfce7", "#15803d", 1.85),
    ("SLAVE 2\n(NRF24L01)", 2.1, "#fef9c3", "#a16207", 1.55),
    ("SLAVE 3\n(LCD / ADC)", 0.7, "#fce7f3", "#be185d", 1.25),
]

bus_x = {"SCK": 3.4, "MOSI": 3.8, "MISO": 4.2}
colors = {"SCK": "#2563eb", "MOSI": "#16a34a", "MISO": "#dc2626", "CS": "#7c3aed"}

# Horizontal trunks from master to vertical buses
for name, y in [("SCK", 3.2), ("MOSI", 2.75), ("MISO", 2.3)]:
    bx = bus_x[name]
    ax.plot([2.72, bx], [y, y], color=colors[name], linewidth=2)
    ax.plot([bx, bx], [1.05, 4.05], color=colors[name], linewidth=2)
    ax.text(bx, 4.22, name, ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=colors[name])

# Draw slave boxes and taps
for title, sy, fc, ec, cs_y in slaves:
    box = FancyBboxPatch((6.3, sy), 2.8, 1.05, boxstyle="round,pad=0.08",
                         facecolor=fc, edgecolor=ec, linewidth=1.8)
    ax.add_patch(box)
    ax.text(8.1, sy + 0.52, title, ha="center", va="center",
            fontsize=9.5, fontweight="bold", color="#0f172a")

    pin_offsets = [("SCK", 0.85), ("MOSI", 0.62), ("MISO", 0.39), ("CS", 0.16)]
    for pname, off in pin_offsets:
        py = sy + off
        ax.text(6.42, py, pname, ha="left", va="center", fontsize=8, fontweight="bold", color="#334155")
        if pname in bus_x:
            bx = bus_x[pname]
            ax.plot([bx, 6.3], [py, py], color=colors[pname], linewidth=1.6)
            ax.scatter([bx], [py], color=colors[pname], s=22, zorder=5)
        else:
            # CS line from master
            cx = 4.65 + (1.85 - cs_y) * 1.1
            ax.plot([2.72, cx, cx, 6.3], [cs_y, cs_y, py, py],
                    color=colors["CS"], linewidth=1.5, linestyle="--")

# Legend note
ax.text(5.0, 0.25, "Lưu ý: Khi Master kéo CS_k = 0 (active-low), chỉ Slave k được phép lái đường MISO (tránh xung đột bus).",
        ha="center", va="center", fontsize=8.8, style="italic", color="#334155")

plt.tight_layout()
out_path = "/home/cbg6682/Documents/Homework/CK1/on_tap/ce224/hinh/c08_spi_multi_slave.png"
plt.savefig(out_path, bbox_inches="tight", dpi=180)
print("Saved:", out_path)

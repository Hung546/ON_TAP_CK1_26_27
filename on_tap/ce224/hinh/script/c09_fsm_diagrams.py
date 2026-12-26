"""Generate FSM diagrams for CE224 Chapter 9 (Week 9)."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch

OUT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR.mkdir(parents=True, exist_ok=True)


def draw_state(ax, center, radius, label, facecolor="#E8F1FA", edgecolor="#1E5A99", lw=2.2):
    circle = patches.Circle(center, radius, facecolor=facecolor, edgecolor=edgecolor, linewidth=lw, zorder=3)
    ax.add_patch(circle)
    ax.text(center[0], center[1], label, ha="center", va="center", fontsize=11, fontweight="bold", color="#12263A", zorder=4)


def draw_initial_arrow(ax, start, end):
    arrow = FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=15, lw=2.0, color="#12263A", zorder=2)
    ax.add_patch(arrow)
    ax.plot(start[0], start[1], "o", color="#12263A", markersize=6, zorder=4)


def draw_curved_arrow(ax, start, end, rad, label, label_pos, color="#2B4C7E"):
    arrow = FancyArrowPatch(
        start,
        end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>",
        mutation_scale=16,
        lw=1.8,
        color=color,
        zorder=2,
    )
    ax.add_patch(arrow)
    ax.text(
        label_pos[0],
        label_pos[1],
        label,
        ha="center",
        va="center",
        fontsize=9.5,
        color="#1B2A41",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#CBD5E1", alpha=0.95),
        zorder=5,
    )


def draw_self_loop(ax, center, radius, angle_dir, label, offset_y, color="#475569"):
    cx, cy = center
    if angle_dir == "left":
        start = (cx - radius * 0.72, cy + radius * 0.68)
        end = (cx - radius * 0.72, cy - radius * 0.68)
        rad = 0.85
        lx, ly = cx - radius - 0.95, cy + offset_y
    elif angle_dir == "right":
        start = (cx + radius * 0.72, cy - radius * 0.68)
        end = (cx + radius * 0.72, cy + radius * 0.68)
        rad = 0.85
        lx, ly = cx + radius + 0.95, cy + offset_y
    else:
        start = (cx - radius * 0.55, cy + radius * 0.83)
        end = (cx + radius * 0.55, cy + radius * 0.83)
        rad = -0.85
        lx, ly = cx, cy + radius + 0.75 + offset_y

    arrow = FancyArrowPatch(
        start,
        end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>",
        mutation_scale=14,
        lw=1.6,
        color=color,
        zorder=2,
    )
    ax.add_patch(arrow)
    ax.text(
        lx,
        ly,
        label,
        ha="center",
        va="center",
        fontsize=8.5,
        color="#334155",
        bbox=dict(boxstyle="round,pad=0.18", facecolor="#F8FAFC", edgecolor="#CBD5E1", alpha=0.95),
        zorder=5,
    )


def make_thermostat_fsm():
    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=180)
    ax.set_xlim(-3.2, 7.2)
    ax.set_ylim(-2.1, 2.3)
    ax.set_aspect("equal")
    ax.axis("off")

    r = 0.85
    c_cool = (0.0, 0.0)
    c_heat = (4.0, 0.0)

    draw_initial_arrow(ax, (-1.15, 1.15), (-0.58, 0.60))
    ax.text(-1.25, 1.32, "initialState", fontsize=8.5, color="#334155", ha="center")

    draw_state(ax, c_cool, r, "cooling", facecolor="#DBEAFE", edgecolor="#1D4ED8")
    draw_state(ax, c_heat, r, "heating", facecolor="#FEE2E2", edgecolor="#B91C1C")

    draw_curved_arrow(ax, (0.68, 0.52), (3.32, 0.52), -0.32, "temp <= 18 / heatOn", (2.0, 1.28), color="#B91C1C")
    draw_curved_arrow(ax, (3.32, -0.52), (0.68, -0.52), -0.32, "temp >= 22 / heatOff", (2.0, -1.28), color="#1D4ED8")

    draw_self_loop(ax, c_cool, r, "left", "temp > 18\n/ (khong co)", 0.0)
    draw_self_loop(ax, c_heat, r, "right", "temp < 22\n/ (khong co)", 0.0)

    ax.set_title("FSM Bo dieu nhiet co do tre (Hysteresis) - CE224 Tuan 9 (s29-s30)", fontsize=12, fontweight="bold", pad=12, color="#0F172A")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "c09_fsm_thermostat.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def make_traffic_and_debounce_fsm():
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.0), dpi=180)

    # Panel 1: Traffic light FSM
    ax = axes[0]
    ax.set_xlim(-2.6, 5.6)
    ax.set_ylim(-2.6, 3.3)
    ax.set_aspect("equal")
    ax.axis("off")

    r = 0.72
    s_red = (1.5, 2.0)
    s_green = (3.8, -0.8)
    s_yellow = (-0.8, -0.8)

    draw_initial_arrow(ax, (0.2, 2.75), (0.95, 2.38))
    ax.text(0.05, 2.95, "init", fontsize=8.5, color="#334155")

    draw_state(ax, s_red, r, "S_RED\n8000 ms", facecolor="#FEE2E2", edgecolor="#DC2626")
    draw_state(ax, s_green, r, "S_GREEN\n6000 ms", facecolor="#DCFCE7", edgecolor="#16A34A")
    draw_state(ax, s_yellow, r, "S_YELLOW\n2000 ms", facecolor="#FEF9C3", edgecolor="#CA8A04")

    draw_curved_arrow(ax, (2.05, 1.50), (3.40, -0.18), -0.18, "elapsed >= 8s", (3.25, 0.98), color="#15803D")
    draw_curved_arrow(ax, (3.08, -0.92), (-0.08, -0.92), 0.16, "elapsed >= 6s", (1.50, -1.62), color="#A16207")
    draw_curved_arrow(ax, (-0.38, -0.18), (0.95, 1.50), -0.18, "elapsed >= 2s", (-0.25, 0.98), color="#B91C1C")

    ax.set_title("FSM Den giao thong (STM32F407, s32)\nD2=PA6, D3=PA7 (non-blocking)", fontsize=11, fontweight="bold", color="#0F172A", pad=8)

    # Panel 2: Debounce FSM for K0
    ax = axes[1]
    ax.set_xlim(-2.2, 8.2)
    ax.set_ylim(-2.6, 3.3)
    ax.set_aspect("equal")
    ax.axis("off")

    r2 = 0.78
    s_idle = (0.0, 0.4)
    s_db = (3.0, 0.4)
    s_press = (6.0, 0.4)

    draw_initial_arrow(ax, (-1.2, 1.4), (-0.56, 0.96))
    ax.text(-1.25, 1.62, "init", fontsize=8.5, color="#334155", ha="center")

    draw_state(ax, s_idle, r2, "IDLE", facecolor="#E2E8F0", edgecolor="#334155")
    draw_state(ax, s_db, r2, "DEBOUNCE\n(20 ms)", facecolor="#FEF3C7", edgecolor="#D97706")
    draw_state(ax, s_press, r2, "PRESSED", facecolor="#DBEAFE", edgecolor="#2563EB")

    draw_curved_arrow(ax, (0.72, 0.70), (2.28, 0.70), -0.28, "raw == 0\n/ tmark = now", (1.50, 1.55), color="#B45309")
    draw_curved_arrow(ax, (2.28, 0.08), (0.72, 0.08), -0.28, "raw != 0 (nhieu)", (1.50, -0.78), color="#64748B")
    draw_curved_arrow(ax, (3.72, 0.70), (5.28, 0.70), -0.28, "now-tmark >= 20ms\n/ on_key_press()", (4.50, 1.62), color="#1D4ED8")
    draw_curved_arrow(ax, (5.58, -0.28), (0.42, -0.28), 0.34, "raw != 0 (nha phim)", (3.0, -1.85), color="#334155")

    draw_self_loop(ax, s_idle, r2, "top", "raw != 0", 0.0)
    draw_self_loop(ax, s_press, r2, "top", "raw == 0", 0.0)

    ax.set_title("FSM Chong doi nut K0 (PE4, active-low, s33)\nGoi moi 1 ms tu SysTick / timer", fontsize=11, fontweight="bold", color="#0F172A", pad=8)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "c09_fsm_traffic_debounce.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    make_thermostat_fsm()
    make_traffic_and_debounce_fsm()
    print("Generated c09_fsm_thermostat.png and c09_fsm_traffic_debounce.png")

"""Generate Task State FSM diagram for CE224 Chapter 6 (RTOS)."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def draw_box(ax, x, y, w, h, title, subtitle, facecolor, edgecolor="#1e293b", lw=1.8):
    box = mpatches.FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.04,rounding_size=0.14",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
        zorder=3,
    )
    ax.add_patch(box)
    ax.text(x, y + 0.12, title, ha="center", va="center", fontsize=11.5, fontweight="bold", color="#0f172a", zorder=4)
    ax.text(x, y - 0.22, subtitle, ha="center", va="center", fontsize=8.8, color="#334155", zorder=4)


def draw_arrow(ax, start, end, label="", rad=0.0, color="#334155", lx=0.0, ly=0.0, ls="-", fontsize=8.5):
    arrow = mpatches.FancyArrowPatch(
        start,
        end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=7,head_width=4.5",
        linewidth=1.5,
        linestyle=ls,
        color=color,
        zorder=2,
    )
    ax.add_patch(arrow)
    if label:
        mx = (start[0] + end[0]) / 2 + lx
        my = (start[1] + end[1]) / 2 + ly
        ax.text(
            mx,
            my,
            label,
            ha="center",
            va="center",
            fontsize=fontsize,
            color=color,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.88),
            zorder=5,
        )


def main():
    out_path = Path(__file__).resolve().parent.parent / "c06_task_fsm.png"
    fig, ax = plt.subplots(figsize=(11.5, 6.2), dpi=180)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.5)
    ax.axis("off")

    # Title
    ax.text(6.0, 6.12, "Mô hình chuyển trạng thái tác vụ (Task State FSM) — FreeRTOS / RTOS",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color="#0f172a")
    ax.text(6.0, 5.78, "CE224 Tuần 6 (Slide 20): Phân biệt chuyển đổi ép buộc (preempt) và tự nguyện (block)",
            ha="center", va="center", fontsize=9.5, color="#475569")

    # States
    draw_box(ax, 1.5, 3.6, 1.9, 1.1, "NEW", "Khởi tạo TCB & stack\nxTaskCreate()", "#e2e8f0", "#475569")
    draw_box(ax, 4.7, 3.6, 2.0, 1.1, "READY", "Đủ điều kiện chạy\n(Chờ CPU)", "#dbeafe", "#1d4ed8")
    draw_box(ax, 8.2, 3.6, 2.1, 1.1, "RUNNING", "Đang chiếm CPU\n(Đơn lõi: tối đa 1)", "#bbf7d0", "#15803d")
    draw_box(ax, 6.45, 1.4, 2.3, 1.1, "WAITING /\nBLOCKED", "Chờ delay, queue,\nsemaphore, mutex", "#fef3c7", "#b45309")
    draw_box(ax, 10.65, 1.4, 2.0, 1.1, "TERMINATE", "Kết thúc & thu hồi\nvTaskDelete()", "#fee2e2", "#b91c1c")
    draw_box(ax, 2.3, 1.4, 2.2, 1.1, "SUSPENDED", "Ra khỏi định thời\nvTaskSuspend()", "#ede9fe", "#6d28d9")

    # Core transitions
    draw_arrow(ax, (2.45, 3.6), (3.7, 3.6), "Nhận vào\nready list", lx=0.0, ly=0.38, color="#334155")
    draw_arrow(ax, (5.7, 3.82), (7.15, 3.82), "Scheduler chọn\n(ưu tiên cao nhất)", lx=0.0, ly=0.42, color="#15803d")
    draw_arrow(ax, (7.15, 3.38), (5.7, 3.38), "Ép buộc: bị trưng dụng\nhoặc hết tick (round-robin)", lx=0.0, ly=-0.46, color="#dc2626")

    # RUNNING -> WAITING (voluntary)
    draw_arrow(ax, (7.85, 3.05), (6.95, 1.95), "Tự nguyện:\nvTaskDelay / xQueueReceive", lx=0.92, ly=-0.02, color="#b45309")
    # WAITING -> READY
    draw_arrow(ax, (5.85, 1.95), (4.95, 3.05), "Hết trễ / Có sự kiện\n(timeout, GiveFromISR)", lx=-0.95, ly=-0.02, color="#1d4ed8")

    # RUNNING -> TERMINATE
    draw_arrow(ax, (8.9, 3.05), (10.35, 1.95), "vTaskDelete()", lx=0.65, ly=0.18, color="#b91c1c")

    # SUSPENDED transitions (FreeRTOS specific)
    draw_arrow(ax, (4.1, 3.05), (2.7, 1.95), "vTaskSuspend()", lx=-0.65, ly=0.18, color="#6d28d9", ls="--")
    draw_arrow(ax, (2.95, 1.95), (4.4, 3.05), "vTaskResume()", lx=0.58, ly=-0.22, color="#6d28d9", ls="--")
    draw_arrow(ax, (5.3, 1.4), (3.4, 1.4), "vTaskSuspend()", lx=0.0, ly=-0.30, color="#6d28d9", ls="--")

    # Legend note
    ax.text(
        6.0, 0.35,
        "Ghi chú: Nét đứt là trạng thái mở rộng SUSPENDED trong FreeRTOS. "
        "Tác vụ bị Suspend chỉ quay lại READY khi gọi vTaskResume().",
        ha="center", va="center", fontsize=8.8, color="#475569",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor="#cbd5e1"),
    )

    plt.tight_layout()
    fig.savefig(out_path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()

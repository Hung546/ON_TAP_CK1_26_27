"""Simulate and plot RM & EDF Gantt charts for CE224 Chapter 6 (Slides 32-33)."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def simulate_rm(tasks, horizon):
    """Preemptive Rate Monotonic simulation with unit time ticks.
    tasks: list of dicts {name, e, p, d, color}
    """
    # Fixed priority: shorter period -> higher priority
    ordered = sorted(tasks, key=lambda t: t["p"])
    jobs = []
    timeline = []
    misses = []
    preemptions = 0
    prev_job = None

    for t in range(horizon):
        for tk in ordered:
            if t % tk["p"] == 0:
                jobs.append({
                    "task": tk["name"],
                    "rem": tk["e"],
                    "release": t,
                    "deadline": t + tk["d"],
                    "prio": ordered.index(tk),
                })

        active = [j for j in jobs if j["rem"] > 0]
        if active:
            active.sort(key=lambda j: (j["prio"], j["release"]))
            cur = active[0]
            if prev_job is not None and prev_job is not cur and prev_job["rem"] > 0:
                preemptions += 1
            timeline.append(cur["task"])
            cur["rem"] -= 1
            prev_job = cur
        else:
            timeline.append("IDLE")
            prev_job = None

        # Check deadline misses at t + 1
        for j in jobs:
            if j["rem"] > 0 and j["deadline"] == t + 1:
                misses.append((j["task"], t + 1))

    return timeline, misses, preemptions


def simulate_edf(tasks, horizon):
    """Preemptive Earliest Deadline First simulation with unit time ticks."""
    jobs = []
    timeline = []
    misses = []
    preemptions = 0
    prev_job = None

    for t in range(horizon):
        for idx, tk in enumerate(tasks):
            if t % tk["p"] == 0:
                jobs.append({
                    "task": tk["name"],
                    "rem": tk["e"],
                    "release": t,
                    "deadline": t + tk["d"],
                    "order": idx,
                })

        active = [j for j in jobs if j["rem"] > 0]
        if active:
            active.sort(key=lambda j: (j["deadline"], j["order"], j["release"]))
            cur = active[0]
            if prev_job is not None and prev_job is not cur and prev_job["rem"] > 0:
                preemptions += 1
            timeline.append(cur["task"])
            cur["rem"] -= 1
            prev_job = cur
        else:
            timeline.append("IDLE")
            prev_job = None

        for j in jobs:
            if j["rem"] > 0 and j["deadline"] == t + 1:
                misses.append((j["task"], t + 1))

    return timeline, misses, preemptions


def draw_gantt_row(ax, timeline, task_colors, y_map, title, periods, horizon):
    for t, label in enumerate(timeline):
        if label == "IDLE":
            rect = mpatches.Rectangle((t, -0.32), 1, 0.25, facecolor="#f1f5f9", edgecolor="#cbd5e1", hatch="///", lw=0.7)
            ax.add_patch(rect)
            continue
        y = y_map[label]
        rect = mpatches.Rectangle((t, y - 0.3), 1, 0.6, facecolor=task_colors[label], edgecolor="#0f172a", lw=0.9)
        ax.add_patch(rect)
        ax.text(t + 0.5, y, label, ha="center", va="center", fontsize=8.5, fontweight="bold", color="white")

    # Release/deadline vertical markers
    for name, p in periods.items():
        y = y_map[name]
        for t in range(0, horizon + 1, p):
            ax.plot([t, t], [y - 0.42, y + 0.42], color="#475569", lw=1.0, ls="--", alpha=0.65)
            if t < horizon:
                ax.annotate("", xy=(t, y + 0.46), xytext=(t, y + 0.24),
                            arrowprops=dict(arrowstyle="-|>", color="#1e293b", lw=1.0))

    yticks = [y_map[k] for k in periods.keys()]
    ax.set_yticks(yticks)
    ax.set_yticklabels(list(periods.keys()), fontsize=10, fontweight="bold")
    ax.set_xticks(range(0, horizon + 1, 1 if horizon <= 10 else 2))
    ax.set_xlim(0, horizon)
    ax.set_ylim(-0.48, max(yticks) + 0.68)
    ax.grid(axis="x", linestyle=":", alpha=0.45, color="#94a3b8")
    ax.set_title(title, fontsize=11.5, fontweight="bold", color="#0f172a", pad=8)


def main():
    out_path = Path(__file__).resolve().parent.parent / "c06_gantt_rm_edf.png"

    # Example 1: RM (Slide 32)
    rm_tasks = [
        {"name": "τ1", "e": 1, "p": 2, "d": 2},
        {"name": "τ2", "e": 1, "p": 3, "d": 3},
    ]
    rm_u = sum(t["e"] / t["p"] for t in rm_tasks)
    rm_bound = 2 * (2 ** (1 / 2) - 1)
    rm_tl, rm_miss, rm_pre = simulate_rm(rm_tasks, 6)
    print(f"RM Ex1: U={rm_u:.4f}, Liu-Layland bound(n=2)={rm_bound:.4f}, misses={rm_miss}, preemptions={rm_pre}")
    print(f"RM Ex1 timeline [0..6): {rm_tl}")

    # Example 2: EDF (Slide 33)
    edf_tasks = [
        {"name": "τ1", "e": 1, "p": 4, "d": 4},
        {"name": "τ2", "e": 7, "p": 10, "d": 10},
    ]
    edf_u = sum(t["e"] / t["p"] for t in edf_tasks)
    edf_tl, edf_miss, edf_pre = simulate_edf(edf_tasks, 20)
    print(f"EDF Ex2: U={edf_u:.4f}, misses={edf_miss}, preemptions={edf_pre}")
    print(f"EDF Ex2 timeline [0..20): {edf_tl}")

    # Plot
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 6.2), dpi=180, gridspec_kw={"height_ratios": [1, 1.05]})
    colors = {"τ1": "#2563eb", "τ2": "#ea580c"}
    y_map = {"τ1": 1.2, "τ2": 0.35}

    draw_gantt_row(
        ax1,
        rm_tl,
        colors,
        y_map,
        f"Ví dụ RM (Slide 32): τ1(e=1, p=2), τ2(e=1, p=3) — μ = {rm_u:.3f} > 0.828 nhưng vẫn khả thi (LCM = 6, IDLE: [5,6))",
        {"τ1": 2, "τ2": 3},
        6,
    )

    draw_gantt_row(
        ax2,
        edf_tl,
        colors,
        y_map,
        f"Ví dụ EDF (Slide 33): τ1(e=1, p=4), τ2(e=7, p=10) — μ = {edf_u:.2f} ≤ 1.0 (LCM = 20, khả thi, 0 lần trễ hạn)",
        {"τ1": 4, "τ2": 10},
        20,
    )
    ax2.annotate(
        "t=8: τ2 (d=10) ưu tiên\nhơn τ1 (d=12)",
        xy=(8.5, 0.65),
        xytext=(10.5, 1.55),
        fontsize=8.2,
        color="#9a3412",
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#9a3412", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#fff7ed", edgecolor="#fdba74"),
    )
    ax2.set_xlabel("Thời gian t (đơn vị thời gian)", fontsize=10, color="#334155")

    fig.suptitle("Giản đồ định thời Gantt: Rate Monotonic (RM) & Earliest Deadline First (EDF)",
                 fontsize=13.5, fontweight="bold", color="#0f172a", y=0.99)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(out_path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()

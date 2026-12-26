"""Create 4 intuitive, everyday-analogy diagrams for CE224 core concepts."""
import os
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Arc

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.makedirs(OUT, exist_ok=True)
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

BLUE = '#1D4ED8'
BLUE_BG = '#DBEAFE'
GREEN = '#15803D'
GREEN_BG = '#DCFCE7'
ORANGE = '#C2410C'
ORANGE_BG = '#FFEDD5'
RED = '#B91C1C'
RED_BG = '#FEE2E2'
GRAY = '#475569'
DARK = '#0F172A'


def make_adc_stairs():
    fig, ax = plt.subplots(figsize=(9.6, 4.3), dpi=160)
    fig.patch.set_facecolor('white')
    ax.set_facecolor('#FAFBFD')

    # Zoomed staircase around codes 373..377 (q = 4 mV = 0.004 V)
    codes = [373, 374, 375, 376, 377]
    q = 4  # mV
    xs = [c * q for c in codes]
    ys = codes

    for i, c in enumerate(codes):
        x0, x1 = c * q, (c + 1) * q
        col = BLUE if c == 375 else '#64748B'
        lw = 3.2 if c == 375 else 2.2
        ax.plot([x0, x1], [c, c], color=col, lw=lw, zorder=3)
        if i < len(codes) - 1:
            ax.plot([x1, x1], [c, c + 1], color='#94A3B8', lw=1.2, ls='--', zorder=2)
        if c == 375:
            ax.fill_between([x0, x1], 372.5, c, color=BLUE_BG, alpha=0.55, zorder=1)
        ax.text((x0 + x1) / 2, c + 0.14, f'mã {c}', ha='center', va='bottom',
                fontsize=9, fontweight='bold' if c == 375 else 'normal', color=col)

    # Mark Vin = 1503 mV (1.503 V)
    vin = 1503
    ax.axvline(vin, color=RED, lw=1.8, ls=':', zorder=4)
    ax.plot(vin, 375, 'o', color=RED, markersize=9, zorder=5)
    ax.annotate('Vin = 1,503 V\n(1503 mV) → cắt phần\nnguyên rơi về MÃ 375',
                xy=(vin, 375), xytext=(1505.8, 373.2),
                fontsize=8.8, fontweight='bold', color=RED,
                bbox=dict(boxstyle='round,pad=0.35', fc=RED_BG, ec=RED, lw=1.2),
                arrowprops=dict(arrowstyle='->', color=RED, lw=1.6))

    # Show q = 4 mV bracket on step 374
    ax.annotate('', xy=(1496, 373.15), xytext=(1500, 373.15),
                arrowprops=dict(arrowstyle='<->', color=GREEN, lw=2.0))
    ax.text(1498, 372.78, 'q = 4 mV\n(độ rộng 1 bậc)', ha='center', va='center',
            fontsize=8.5, fontweight='bold', color=GREEN,
            bbox=dict(boxstyle='round,pad=0.22', fc=GREEN_BG, ec=GREEN, lw=1.0))

    ax.set_xlim(1491.5, 1512.5)
    ax.set_ylim(372.4, 377.9)
    ax.set_xticks([c * q for c in range(373, 379)])
    ax.set_xticklabels([f'{c*q/1000:.3f} V' for c in range(373, 379)], fontsize=8.5)
    ax.set_yticks(codes)
    ax.set_yticklabels([f'{c}' for c in codes], fontsize=8.5)
    ax.set_xlabel('Điện áp đầu vào Vin (phóng to quanh 1,500 V)', fontsize=10, fontweight='bold', color=DARK)
    ax.set_ylabel('Mã số ADC đầu ra', fontsize=10, fontweight='bold', color=DARK)
    ax.set_title('Hiểu trực quan "bước lượng tử q": Cầu thang điện áp (Vref = 4,096 V, 10-bit → q = 4 mV)',
                 fontsize=11.3, fontweight='bold', color=DARK, pad=12)
    ax.grid(axis='x', alpha=0.25)

    plt.tight_layout(pad=0.6)
    out = os.path.join(OUT, 'intuition_adc_stairs.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_timer_clock():
    fig, ax = plt.subplots(figsize=(8.6, 4.4), dpi=160)
    fig.patch.set_facecolor('white')
    ax.set_xlim(-2.1, 3.3)
    ax.set_ylim(-1.65, 1.75)
    ax.set_aspect('equal')
    ax.axis('off')

    R = 1.25
    circle = Circle((0, 0), R, fc='#FAFBFD', ec=DARK, lw=2.2, zorder=2)
    ax.add_patch(circle)

    # Tick marks every 16 states (0, 16, 32, ..., 240)
    def ang(val):
        return 90 - (val / 256) * 360

    for v in range(0, 256, 32):
        th = math.radians(ang(v))
        ax.plot([R*0.90*math.cos(th), R*math.cos(th)],
                [R*0.90*math.sin(th), R*math.sin(th)], color=GRAY, lw=1.6, zorder=3)
        lbl = '0 (tràn\n256→0)' if v == 0 else str(v)
        ax.text(R*1.19*math.cos(th), R*1.19*math.sin(th), lbl, ha='center', va='center',
                fontsize=8.2, fontweight='bold' if v == 0 else 'normal', color=RED if v == 0 else GRAY)

    # Key points: 230 (rising), 4 (falling), 74 (next rising)
    pts = [(230, BLUE, '230\n(cạnh lên)'), (4, GREEN, '4\n(cạnh xuống)'), (74, ORANGE, '74\n(cạnh lên kế)')]
    for val, col, lbl in pts:
        th = math.radians(ang(val))
        x, y = R * math.cos(th), R * math.sin(th)
        ax.plot(x, y, 'o', color=col, markersize=9.5, zorder=5)

    # Arc 230 -> 0 -> 4 (Thigh = 30 ticks)
    th_s, th_e = ang(4), ang(230)  # matplotlib Arc goes CCW
    # 230 is 126.5 deg, 0 is 90 deg, 4 is 84.3 deg -> Arc from 84.3 to 126.5
    arc_hi = Arc((0, 0), 2*0.72, 2*0.72, angle=0, theta1=ang(4), theta2=ang(230), color=GREEN, lw=4.5, zorder=4)
    ax.add_patch(arc_hi)
    # Arc 230 -> 0 -> 74 (T = 100 ticks)
    arc_T = Arc((0, 0), 2*0.48, 2*0.48, angle=0, theta1=ang(74), theta2=ang(230), color=ORANGE, lw=4.5, zorder=4)
    ax.add_patch(arc_T)

    # Legend / Explanation card on the right
    card = FancyBboxPatch((1.62, -1.25), 1.85, 2.55, boxstyle='round,pad=0.06,rounding_size=0.14',
                          fc='#FAFBFD', ec='#CBD5E0', lw=1.4, zorder=2)
    ax.add_patch(card)
    ax.set_xlim(-2.1, 3.6)
    ax.text(2.54, 1.02, 'Đồng hồ 8-bit\n(256 vạch: 0 → 255)', ha='center', va='center',
            fontsize=9.4, fontweight='bold', color=DARK)
    ax.text(1.74, 0.45, '● Bắt đầu: vạch 230\n   (cạnh lên)', fontsize=8.3, color=BLUE, fontweight='bold', va='center')
    ax.text(1.74, -0.08, '● Mức cao (xanh lá):\n   230 → 256 (26 nhịp)\n   + 0 → 4 (4 nhịp)\n   = 30 nhịp (× 2 µs = 60 µs)',
            fontsize=7.8, color=GREEN, fontweight='bold', va='center')
    ax.text(1.74, -0.78, '● Cả chu kỳ (cam):\n   230 → 256 (26 nhịp)\n   + 0 → 74 (74 nhịp)\n   = 100 nhịp (× 2 µs = 200 µs)',
            fontsize=7.8, color=ORANGE, fontweight='bold', va='center')

    ax.text(0, 0.0, 'Tràn:\nđến 255\nrồi về 0!', ha='center', va='center', fontsize=8.2, color=GRAY, fontweight='bold')
    ax.set_title('Hiểu trực quan phép "modulo khi tràn": Timer giống mặt đồng hồ tròn 256 vạch',
                 fontsize=11.0, fontweight='bold', color=DARK, pad=10)

    plt.tight_layout(pad=0.4)
    out = os.path.join(OUT, 'intuition_timer_clock.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_cache_lockers():
    fig, ax = plt.subplots(figsize=(9.4, 3.7), dpi=160)
    fig.patch.set_facecolor('white')
    ax.set_xlim(0, 9.4)
    ax.set_ylim(0, 3.7)
    ax.axis('off')

    ax.text(4.7, 3.36, 'Hiểu trực quan Cache ánh xạ trực tiếp: 4 "ngăn tủ" (dòng 0–3) và cách 1 khối đá khối cũ',
            ha='center', va='center', fontsize=10.8, fontweight='bold', color=DARK)

    steps = [
        ('Lượt 1: đọc addr 2\n(Khối 0 → Ngăn 0)', ['K0', '—', '—', '—'], 0, RED, 'MISS (nạp K0)'),
        ('Lượt 2: đọc addr 7\n(Khối 0 → Ngăn 0)', ['K0', '—', '—', '—'], 0, GREEN, 'HIT (có sẵn K0!)'),
        ('Lượt 3: đọc addr 18\n(Khối 1 → Ngăn 1)', ['K0', 'K1', '—', '—'], 1, RED, 'MISS (nạp K1)'),
        ('Lượt 4: đọc addr 66\n(Khối 4 → Ngăn 0)', ['K4', 'K1', '—', '—'], 0, ORANGE, 'MISS (đá K0 → K4!)'),
        ('Lượt 5: đọc addr 2\n(Khối 0 → Ngăn 0)', ['K0', 'K1', '—', '—'], 0, RED, 'MISS (K0 đã bị đá!)'),
    ]

    for si, (title, slots, active, col, badge) in enumerate(steps):
        x0 = 0.25 + si * 1.82
        p = FancyBboxPatch((x0, 0.3), 1.66, 2.72, boxstyle='round,pad=0.04,rounding_size=0.12',
                           fc='#FAFBFD', ec='#CBD5E0', lw=1.2)
        ax.add_patch(p)
        ax.text(x0 + 0.83, 2.74, title, ha='center', va='center', fontsize=7.6, fontweight='bold', color=DARK)
        for li, val in enumerate(slots):
            y = 2.0 - li * 0.44
            is_act = (li == active)
            fc = (GREEN_BG if col == GREEN else ORANGE_BG if col == ORANGE else RED_BG) if is_act else '#FFFFFF'
            ec = col if is_act else '#CBD5E0'
            b = FancyBboxPatch((x0 + 0.16, y), 1.34, 0.34, boxstyle='round,pad=0.02,rounding_size=0.06',
                               fc=fc, ec=ec, lw=1.7 if is_act else 1.0)
            ax.add_patch(b)
            ax.text(x0 + 0.42, y + 0.17, f'Ngăn {li}:', ha='center', va='center', fontsize=6.9, color=GRAY)
            ax.text(x0 + 1.08, y + 0.17, val, ha='center', va='center', fontsize=8.4,
                    fontweight='bold', color=col if is_act else GRAY)
        bd = FancyBboxPatch((x0 + 0.1, 0.38), 1.46, 0.27, boxstyle='round,pad=0.01,rounding_size=0.06',
                            fc=GREEN_BG if col == GREEN else ORANGE_BG if col == ORANGE else RED_BG, ec=col, lw=1.0)
        ax.add_patch(bd)
        ax.text(x0 + 0.83, 0.515, badge, ha='center', va='center', fontsize=6.9, fontweight='bold', color=col)

    plt.tight_layout(pad=0.35)
    out = os.path.join(OUT, 'intuition_cache_lockers.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_pipeline_conveyor():
    fig, ax = plt.subplots(figsize=(9.4, 3.8), dpi=160)
    fig.patch.set_facecolor('white')

    # Draw 5 samples flowing through 3 stages: S1=2ms, S2=6ms, S3=4ms
    stages = [
        (0, 'Tầng 1 (2 ms)', BLUE, BLUE_BG),
        (1, 'Tầng 2 (6 ms — NGHẼN!)', RED, RED_BG),
        (2, 'Tầng 3 (4 ms)', GREEN, GREEN_BG),
    ]
    dur = [2, 6, 4]
    y_pos = [2.2, 1.3, 0.4]

    # Compute start times for each sample (K=5)
    starts = [[0]*5 for _ in range(3)]
    for k in range(5):
        for s in range(3):
            prev_stage = starts[s-1][k] + dur[s-1] if s > 0 else 0
            prev_sample = starts[s][k-1] + dur[s] if k > 0 else 0
            starts[s][k] = max(prev_stage, prev_sample)

    for s, label, ec, fc in stages:
        for k in range(5):
            st = starts[s][k]
            d = dur[s]
            bar = FancyBboxPatch((st, y_pos[s]), d - 0.12, 0.62,
                                 boxstyle='round,pad=0.02,rounding_size=0.08',
                                 fc=fc, ec=ec, lw=1.6, zorder=3)
            ax.add_patch(bar)
            ax.text(st + (d - 0.12)/2, y_pos[s] + 0.31, f'M{k+1}', ha='center', va='center',
                    fontsize=8.8, fontweight='bold', color=ec, zorder=4)

    # Mark finish times along bottom
    finishes = [starts[2][k] + dur[2] for k in range(5)]
    for k, ft in enumerate(finishes):
        ax.plot([ft, ft], [0.08, 0.4], color=GREEN, lw=1.2, ls=':')
        ax.text(ft, 0.02, f'{ft}ms', ha='center', va='top', fontsize=7.6, fontweight='bold', color=GREEN)

    # Highlight steady interval = 6 ms between M1 and M2 (moved right/higher to avoid collision)
    ax.annotate('', xy=(12, 3.02), xytext=(18, 3.02), arrowprops=dict(arrowstyle='<->', color=RED, lw=2.0))
    ax.text(15.2, 3.16, 'Nhịp ra = 6 ms\n(tầng chậm nhất)', ha='center', va='bottom',
            fontsize=8.2, fontweight='bold', color=RED)

    ax.annotate('', xy=(0, 3.02), xytext=(12, 3.02), arrowprops=dict(arrowstyle='<->', color=BLUE, lw=2.0))
    ax.text(5.8, 3.16, 'Mẫu 1: 2+6+4\n= 12 ms', ha='center', va='bottom',
            fontsize=8.2, fontweight='bold', color=BLUE)
    ax.set_ylim(-0.35, 3.85)

    ax.set_yticks([y + 0.31 for y in y_pos])
    ax.set_yticklabels([s[1] for s in stages], fontsize=9.2, fontweight='bold', color=DARK)
    ax.set_xlim(-0.5, 37.5)
    ax.set_xlabel('Thời gian (ms) — 5 mẫu hoàn tất trong 36 ms (thay vì 5 × 12 = 60 ms tuần tự)', fontsize=9.5, fontweight='bold', color=DARK)
    ax.set_title('Hiểu trực quan Pipeline: Vì sao mẫu đầu = TỔNG, nhưng nhịp ra = TẦNG CHẬM NHẤT',
                 fontsize=11.0, fontweight='bold', color=DARK, pad=10)
    ax.grid(axis='x', alpha=0.22)
    for sp in ['top', 'right']:
        ax.spines[sp].set_visible(False)

    plt.tight_layout(pad=0.5)
    out = os.path.join(OUT, 'intuition_pipeline_conveyor.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


if __name__ == '__main__':
    make_adc_stairs()
    make_timer_clock()
    make_cache_lockers()
    make_pipeline_conveyor()

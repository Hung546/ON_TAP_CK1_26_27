"""Generate 4 ultra-clear, beginner-friendly diagrams for CE224 (no prior knowledge assumed)."""
import os
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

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


def make_debounce_gpio():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 3.9), dpi=160, gridspec_kw={'width_ratios': [1.15, 1.0]})
    fig.patch.set_facecolor('white')

    # Left: Button bounce + debounce wait
    t = np.array([0, 2, 2, 2.5, 2.5, 3.2, 3.2, 4.0, 4.0, 4.8, 4.8, 5.4, 5.4, 6.0, 6.0, 20, 20, 25])
    y = np.array([0, 0, 1, 1,   0,   0,   1,   1,   0,   0,   1,   1,   0,   0,   1,   1,  0,  0])
    ax1.step(t, y, where='post', color=BLUE, lw=2.3, zorder=3)
    ax1.axvspan(2, 6, color=RED_BG, alpha=0.8, zorder=1, label='Lúc bị rung / dội (~4 ms)')
    ax1.axvspan(6, 14, color=ORANGE_BG, alpha=0.65, zorder=1, label='Chờ ổn định (vd 8 ms)')
    ax1.plot(14, 1, 'o', color=GREEN, markersize=10, zorder=5)
    ax1.annotate('Đọc 1 lần duy nhất\n→ CHẮC CHẮN là đang bấm!',
                 xy=(14, 1), xytext=(9.2, 1.32),
                 fontsize=8.2, fontweight='bold', color=GREEN,
                 bbox=dict(boxstyle='round,pad=0.25', fc=GREEN_BG, ec=GREEN),
                 arrowprops=dict(arrowstyle='->', color=GREEN, lw=1.5))
    ax1.set_yticks([0, 1])
    ax1.set_yticklabels(['0 (Nhả)', '1 (Bấm)'], fontsize=8.5, fontweight='bold')
    ax1.set_ylim(-0.2, 1.65)
    ax1.set_xlim(0, 24)
    ax1.set_xlabel('Thời gian (ms)', fontsize=9, fontweight='bold', color=DARK)
    ax1.set_title('A. Chống dội nút nhấn (vì sao phải chờ?)', fontsize=10.5, fontweight='bold', color=DARK)
    ax1.legend(loc='lower right', fontsize=7.6, framealpha=0.95)
    ax1.grid(axis='x', alpha=0.25)
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)

    # Right: GPIO 8-bit LEDs = 10110010
    ax2.set_xlim(0, 8.6)
    ax2.set_ylim(0, 3.6)
    ax2.axis('off')
    ax2.set_title('B. Đọc bit GPIO: ví dụ 10110010 (đếm từ PHẢI = bit 0)', fontsize=10.3, fontweight='bold', color=DARK)

    bits = '10110010'
    for idx, ch in enumerate(bits):
        bit_num = 7 - idx
        x = 0.35 + idx * 1.0
        on = (ch == '1')
        box = FancyBboxPatch((x, 1.55), 0.82, 0.98, boxstyle='round,pad=0.02,rounding_size=0.12',
                             fc=GREEN_BG if on else '#F1F5F9',
                             ec=GREEN if on else '#94A3B8', lw=2.2 if on else 1.2)
        ax2.add_patch(box)
        ax2.text(x + 0.41, 2.04, ch, ha='center', va='center', fontsize=18, fontweight='bold',
                 color=GREEN if on else '#64748B')
        ax2.text(x + 0.41, 1.25, f'bit {bit_num}', ha='center', va='center', fontsize=8.3,
                 fontweight='bold' if on else 'normal', color=GREEN if on else GRAY)
        ax2.text(x + 0.41, 0.88, 'CAO' if on else 'thấp', ha='center', va='center', fontsize=7.3,
                 color=GREEN if on else '#94A3B8', fontweight='bold' if on else 'normal')

    ax2.annotate('← Luôn bắt đầu đếm từ PHẢI sang TRÁI', xy=(7.6, 2.82), xytext=(1.5, 2.82),
                 fontsize=8.6, fontweight='bold', color=BLUE, va='center',
                 arrowprops=dict(arrowstyle='<-', color=BLUE, lw=1.8))
    ax2.text(4.3, 0.36, 'Kết quả: các chân đang ở mức CAO (bit = 1) là  1, 4, 5, 7',
             ha='center', va='center', fontsize=9.0, fontweight='bold', color=GREEN,
             bbox=dict(boxstyle='round,pad=0.3', fc=GREEN_BG, ec=GREEN, lw=1.2))

    plt.tight_layout(pad=0.8)
    out = os.path.join(OUT, 'beginner_cd01_debounce_gpio.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_polling_miss():
    fig, ax = plt.subplots(figsize=(9.5, 3.2), dpi=160)
    fig.patch.set_facecolor('white')

    # Timeline in ms (0 to 3.2 ms), short pulse at 0.40..0.44 ms (exaggerated width visually for clarity, labeled 40 us)
    xs = [0, 0.40, 0.40, 0.62, 0.62, 3.1]
    ys = [0, 0,    1,    1,    0,    0]
    ax.step(xs, ys, where='post', color=RED, lw=2.6, zorder=3)
    ax.fill_between([0.40, 0.62], 0, 1, color=RED_BG, alpha=0.85, zorder=2)
    ax.text(0.51, 1.12, 'Xung cảm biến ngắn\n(chỉ dài 40 µs — vẽ phóng to)', ha='center', va='bottom',
            fontsize=8.5, fontweight='bold', color=RED)

    # Polling vertical arrows every 1 ms
    for mp in [0.0, 1.0, 2.0, 3.0]:
        ax.axvline(mp, color=BLUE, ls='--', lw=1.4, zorder=1)
        ax.plot(mp, 0, 'v', color=BLUE, markersize=10, zorder=5)
        ax.text(mp, -0.22, f'Đọc lần {int(mp)+1}\n(t={int(mp)} ms)\nthấy mức 0!', ha='center', va='top',
                fontsize=7.8, fontweight='bold', color=BLUE)

    ax.annotate('BỎ SÓT HOÀN TOÀN!\n(lần 1 & lần 2 đều thấy 0)',
                xy=(0.51, 0.5), xytext=(1.65, 0.72),
                fontsize=8.6, fontweight='bold', color=ORANGE,
                bbox=dict(boxstyle='round,pad=0.3', fc=ORANGE_BG, ec=ORANGE, lw=1.2),
                arrowprops=dict(arrowstyle='->', color=ORANGE, lw=1.6))

    ax.set_yticks([0, 1])
    ax.set_yticklabels(['0 (Thấp)', '1 (Cao)'], fontsize=8.5, fontweight='bold')
    ax.set_ylim(-0.55, 1.55)
    ax.set_xlim(-0.22, 3.25)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels(['0 ms', '1 ms', '2 ms', '3 ms'], fontsize=8.5)
    ax.set_title('Vì sao "đọc chân định kỳ (polling)" dễ BỎ SÓT xung ngắn? → Phải dùng bộ đếm phần cứng!',
                 fontsize=10.6, fontweight='bold', color=DARK, pad=10)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout(pad=0.6)
    out = os.path.join(OUT, 'beginner_cd01_polling_miss.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_adc_concept_pure():
    """Pure concept diagram with NO problem-specific numbers."""
    fig, ax = plt.subplots(figsize=(8.6, 3.1), dpi=160)
    fig.patch.set_facecolor('white')
    ax.set_facecolor('#FAFBFD')

    # Draw simple ruler of equal steps 0, 1, 2, 3, 4 ...
    for c in range(5):
        ax.plot([c, c + 1], [c, c], color=BLUE, lw=3.0, zorder=3)
        if c < 4:
            ax.plot([c + 1, c + 1], [c, c + 1], color='#94A3B8', ls='--', lw=1.2)
        ax.text(c + 0.5, c + 0.2, f'mã {c}', ha='center', va='bottom', fontsize=8.6, fontweight='bold', color=BLUE)

    # Generic q bracket
    ax.annotate('', xy=(1.0, 0.45), xytext=(2.0, 0.45), arrowprops=dict(arrowstyle='<->', color=GREEN, lw=2.0))
    ax.text(1.5, 0.12, '1 bậc = q', ha='center', va='center', fontsize=8.6, fontweight='bold', color=GREEN,
            bbox=dict(boxstyle='round,pad=0.2', fc=GREEN_BG, ec=GREEN))

    ax.text(3.78, 0.92, 'Dải 0 → Vref được chia\nthành 2ᴺ bậc bằng nhau.\nĐộ rộng 1 bậc = q = Vref / 2ᴺ.',
            ha='center', va='center', fontsize=8.4, fontweight='bold', color=DARK,
            bbox=dict(boxstyle='round,pad=0.35', fc='#FFFFFF', ec='#CBD5E0', lw=1.3))

    ax.set_xticks([0, 1, 2, 3, 4, 5])
    ax.set_xticklabels(['0', 'q', '2q', '3q', '4q', '… Vref'], fontsize=8.8, fontweight='bold')
    ax.set_yticks([0, 1, 2, 3, 4])
    ax.set_yticklabels(['0', '1', '2', '3', '4'], fontsize=8.5)
    ax.set_xlim(-0.2, 5.2)
    ax.set_ylim(-0.35, 4.9)
    ax.set_xlabel('Điện áp vào (giống thước kẻ chia vạch đều)', fontsize=9.2, fontweight='bold', color=DARK)
    ax.set_ylabel('Mã số ADC', fontsize=9.2, fontweight='bold', color=DARK)
    ax.set_title('Khái niệm tổng quát: ADC biến điện áp thành "bậc thang" đều nhau (chưa gắn số bài tập)',
                 fontsize=10.4, fontweight='bold', color=DARK, pad=10)
    ax.grid(axis='x', alpha=0.2)

    plt.tight_layout(pad=0.5)
    out = os.path.join(OUT, 'beginner_cd02_ruler_concept.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_timer_concept_pure():
    """Pure concept diagram with NO problem-specific numbers."""
    fig, ax = plt.subplots(figsize=(8.0, 3.2), dpi=160)
    fig.patch.set_facecolor('white')
    ax.set_xlim(-1.8, 3.85)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect('equal')
    ax.axis('off')

    R = 1.05
    ax.add_patch(Circle((0, 0), R, fc='#FAFBFD', ec=DARK, lw=2.2))
    labels = [(90, '0\n(quay vòng)', RED), (0, 'M/4', GRAY), (-90, 'M/2', GRAY), (180, '3M/4', GRAY)]
    for deg, lb, col in labels:
        th = math.radians(deg)
        ax.plot([R*0.88*math.cos(th), R*math.cos(th)], [R*0.88*math.sin(th), R*math.sin(th)], color=col, lw=2)
        ax.text(R*1.28*math.cos(th), R*1.28*math.sin(th), lb, ha='center', va='center',
                fontsize=8.4, fontweight='bold', color=col)
    ax.text(0, 0, 'Đếm vòng\n0 → M−1\nrồi về 0!', ha='center', va='center', fontsize=8.8, fontweight='bold', color=BLUE)

    card = FancyBboxPatch((1.62, -0.95), 2.08, 1.95, boxstyle='round,pad=0.06,rounding_size=0.14',
                          fc='#FAFBFD', ec='#CBD5E0', lw=1.3)
    ax.add_patch(card)
    ax.text(2.66, 0.72, 'Ý tưởng "tràn đồng hồ"', ha='center', va='center', fontsize=9.2, fontweight='bold', color=DARK)
    ax.text(2.66, 0.12, 'Giống kim đồng hồ 12 giờ:\nđi từ 11 giờ đến 2 giờ\nlà 3 tiếng (12 − 11 + 2).',
            ha='center', va='center', fontsize=8.0, color=BLUE, fontweight='bold')
    ax.text(2.66, -0.58, 'Timer có M vạch:\nsố nhịp = (sau − trước) mod M\n(đúng khi ≤ 1 lần tràn).',
            ha='center', va='center', fontsize=7.6, color=GREEN, fontweight='bold')

    ax.set_title('Khái niệm tổng quát: Timer giống mặt đồng hồ tròn quay vòng (chưa gắn số bài tập)',
                 fontsize=10.3, fontweight='bold', color=DARK, pad=8)

    plt.tight_layout(pad=0.4)
    out = os.path.join(OUT, 'beginner_cd03_timer_concept.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_sensor_timeout():
    """Clear timeline diagram for Đề B câu 5: detecting unplugged sensor within 25 ms from last valid sample."""
    fig, ax = plt.subplots(figsize=(10.4, 4.35), dpi=160)
    fig.patch.set_facecolor('white')
    ax.set_facecolor('#FAFBFD')

    # Shaded bands strictly above/around the axis
    ax.fill_between([0, 15],  -0.28, 0.92, color=BLUE_BG,  alpha=0.80, zorder=1)
    ax.fill_between([15, 25], -0.28, 0.92, color=GREEN_BG, alpha=0.88, zorder=1)
    ax.fill_between([25, 33], -0.28, 0.92, color=RED_BG,   alpha=0.80, zorder=1)

    # Main horizontal timeline axis at y = 0.0
    ax.annotate('', xy=(33.4, 0), xytext=(-0.8, 0),
                arrowprops=dict(arrowstyle='->', color=DARK, lw=2.3), zorder=3)

    # Region labels inside upper part of each band (completely unobstructed!)
    ax.text(7.5,  0.50, 'CÒN CÓ THỂ SỐNG\n(bình thường vẫn im tối đa 15 ms)',
            ha='center', va='center', fontsize=8.0, fontweight='bold', color=BLUE)
    ax.text(20.0, 0.50, 'VÙNG AN TOÀN\n(chọn ngưỡng ở đây)',
            ha='center', va='center', fontsize=8.0, fontweight='bold', color=GREEN)
    ax.text(29.0, 0.50, 'TRỄ HẠN!\n(quá 25 ms)',
            ha='center', va='center', fontsize=8.0, fontweight='bold', color=RED)

    # Key vertical markers
    markers = [
        (0,  DARK, 2.2, '-',  't = 0 ms\n(mẫu cuối)'),
        (15, BLUE, 2.0, '--', '15 ms\n(SÀN)'),
        (25, RED,  2.0, '--', '25 ms\n(TRẦN / hạn)'),
    ]
    for x, col, lw, ls, txt in markers:
        ax.plot([x, x], [-0.28, 1.00], color=col, lw=lw, ls=ls, zorder=2)
        ax.text(x, -0.36, txt, ha='center', va='top', fontsize=8.0, fontweight='bold', color=col)

    # Dot for last valid sample at t=0
    ax.plot(0, 0, 'o', color=DARK, markersize=10, zorder=5)

    # Overall span bracket from 0 to 25 ms (deadline from last sample)
    ax.annotate('', xy=(25, 1.08), xytext=(0, 1.08),
                arrowprops=dict(arrowstyle='<->', color=DARK, lw=1.6), zorder=4)
    ax.text(12.5, 1.16, 'Hạn chót: tối đa 25 ms kể từ mẫu cuối',
            ha='center', va='bottom', fontsize=8.4, fontweight='bold', color=DARK)

    # Candidate choices below the axis — staggered cleanly so ZERO lines cross text!
    choices = [
        (10,  8.5, -1.04, RED,   RED_BG,   '10 ms: BÁO NHẦM\n(cảm biến chưa kịp gửi tiếp)'),
        (20, 20.0, -1.52, GREEN, GREEN_BG, '20 ms: CHỌN ✓\n(không báo nhầm, kịp trước 25 ms)'),
        (30, 30.0, -1.04, RED,   RED_BG,   '30 ms: QUÁ HẠN\n(vượt mốc 25 ms kể từ mẫu cuối)'),
    ]
    for xdot, xbox, ybox, col, bg, txt in choices:
        ax.plot(xdot, 0, 'o', color=col, markersize=9.5, zorder=6)
        ax.annotate(txt, xy=(xdot, -0.04), xytext=(xbox, ybox),
                    ha='center', va='top', fontsize=7.9, fontweight='bold', color=col,
                    bbox=dict(boxstyle='round,pad=0.30', fc=bg, ec=col, lw=1.45),
                    arrowprops=dict(arrowstyle='->', color=col, lw=1.6), zorder=7)

    ax.set_xlim(-2.1, 34.4)
    ax.set_ylim(-2.12, 1.56)
    ax.axis('off')
    ax.set_title('Đề B câu 5: Chọn ngưỡng im lặng phát hiện rút / mất cảm biến (vạch từ t = 0: mẫu hợp lệ cuối cùng)',
                 fontsize=10.4, fontweight='bold', color=DARK, pad=10)

    plt.tight_layout(pad=0.45)
    out = os.path.join(OUT, 'beginner_cd01_sensor_timeout.png')
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


if __name__ == '__main__':
    make_debounce_gpio()
    make_polling_miss()
    make_adc_concept_pure()
    make_timer_concept_pure()
    make_sensor_timeout()

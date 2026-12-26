"""Generate clean diagrams for CE224 Chapter 2 (Tổ chức hệ thống nhúng)."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

BLUE = '#1E5AA8'
BLUE_BG = '#E8F1FC'
GREEN = '#1E7A46'
GREEN_BG = '#E8F7EE'
ORANGE = '#C76B00'
ORANGE_BG = '#FFF3E0'
RED = '#B83227'
RED_BG = '#FDECEA'
GRAY = '#4A5568'
GRAY_BG = '#F4F6F9'
DARK = '#1A202C'


def box(ax, x, y, w, h, text, fc=BLUE_BG, ec=BLUE, tc=DARK, fs=9.5, lw=1.6, bold=False, subtext=None):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle='round,pad=0.02,rounding_size=0.12',
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(p)
    if subtext:
        ax.text(x + w/2, y + h*0.62, text, ha='center', va='center',
                fontsize=fs, fontweight='bold' if bold else 'semibold', color=tc, zorder=4)
        ax.text(x + w/2, y + h*0.30, subtext, ha='center', va='center',
                fontsize=fs-1.5, color=GRAY, zorder=4)
    else:
        ax.text(x + w/2, y + h/2, text, ha='center', va='center',
                fontsize=fs, fontweight='bold' if bold else 'normal', color=tc, zorder=4)


def arrow(ax, x1, y1, x2, y2, color=DARK, lw=1.6, style='<->', label=None, ly_off=0.18, fs=8):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style, mutation_scale=13,
        linewidth=lw, color=color, zorder=2
    )
    ax.add_patch(arr)
    if label:
        ax.text((x1+x2)/2, (y1+y2)/2 + ly_off, label, ha='center', va='center',
                fontsize=fs, color=color, fontweight='semibold',
                bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none', alpha=0.88), zorder=5)


def make_von_neumann_harvard():
    fig, ax = plt.subplots(figsize=(11, 4.4), dpi=160)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.4)
    ax.axis('off')
    fig.patch.set_facecolor('white')

    ax.text(5.5, 4.05, 'So sánh kiến trúc Von Neumann và Harvard (Ch.2, tr.18–21)',
            ha='center', va='center', fontsize=12.5, fontweight='bold', color=DARK)

    # Left panel: Von Neumann
    panel_l = FancyBboxPatch((0.3, 0.35), 4.9, 3.35, boxstyle='round,pad=0.05,rounding_size=0.15',
                             fc='#FAFBFD', ec='#CBD5E0', lw=1.2, zorder=1)
    ax.add_patch(panel_l)
    ax.text(2.75, 3.42, 'A. Von Neumann (1 bus dùng chung)', ha='center', va='center',
            fontsize=10.5, fontweight='bold', color=RED)

    box(ax, 0.65, 1.45, 1.4, 1.1, 'CPU', fc=BLUE_BG, ec=BLUE, bold=True, fs=11,
        subtext='ALU + CU\nThanh ghi')
    box(ax, 3.25, 1.25, 1.65, 1.5, 'Bộ nhớ chung', fc=ORANGE_BG, ec=ORANGE, bold=True, fs=10,
        subtext='Lệnh (Code)\n+\nDữ liệu (Data)')
    arrow(ax, 2.08, 2.0, 3.22, 2.0, color=RED, lw=2.2, style='<->', label='Bus chung\n(Nút thắt cổ chai)', ly_off=0.42, fs=8)
    ax.text(2.75, 0.72, 'Không thể vừa nạp lệnh vừa đọc/ghi dữ liệu cùng chu kỳ\n(Giảm thông lượng khi CPU nhanh hơn bộ nhớ)',
            ha='center', va='center', fontsize=8.3, color=GRAY)

    # Right panel: Harvard
    panel_r = FancyBboxPatch((5.6, 0.35), 5.1, 3.35, boxstyle='round,pad=0.05,rounding_size=0.15',
                             fc='#FAFBFD', ec='#CBD5E0', lw=1.2, zorder=1)
    ax.add_patch(panel_r)
    ax.text(8.15, 3.42, 'B. Harvard (2 bus tách biệt)', ha='center', va='center',
            fontsize=10.5, fontweight='bold', color=GREEN)

    box(ax, 7.45, 1.35, 1.4, 1.25, 'CPU', fc=BLUE_BG, ec=BLUE, bold=True, fs=11,
        subtext='ALU + CU\nThanh ghi')
    box(ax, 5.8, 1.35, 1.05, 1.25, 'Bộ nhớ\nLệnh', fc=GREEN_BG, ec=GREEN, bold=True, fs=9.2,
        subtext='ROM/Flash')
    box(ax, 9.45, 1.35, 1.05, 1.25, 'Bộ nhớ\nDữ liệu', fc=ORANGE_BG, ec=ORANGE, bold=True, fs=9.2,
        subtext='RAM')
    arrow(ax, 6.88, 1.98, 7.42, 1.98, color=GREEN, lw=2.1, style='<->', label='Bus\nLệnh', ly_off=0.42, fs=7.8)
    arrow(ax, 8.88, 1.98, 9.42, 1.98, color=ORANGE, lw=2.1, style='<->', label='Bus\nDữ liệu', ly_off=0.42, fs=7.8)
    ax.text(8.15, 0.72, 'Nạp lệnh và truy xuất dữ liệu song song trong 1 chu kỳ\n(Tối ưu cho DSP và nhiều vi điều khiển)',
            ha='center', va='center', fontsize=8.3, color=GRAY)

    out = os.path.join(OUT_DIR, 'c02_von_neumann_harvard.png')
    plt.tight_layout(pad=0.3)
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_bus_opto():
    fig, ax = plt.subplots(figsize=(11, 4.3), dpi=160)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.3)
    ax.axis('off')
    fig.patch.set_facecolor('white')

    ax.text(5.5, 3.98, 'Hệ thống 3 trục Bus và Cô lập điện bằng Opto-isolator (Ch.2, tr.29–31, 46–47)',
            ha='center', va='center', fontsize=11.8, fontweight='bold', color=DARK)

    # Left: 3 Bus
    panel_l = FancyBboxPatch((0.25, 0.3), 5.1, 3.35, boxstyle='round,pad=0.05,rounding_size=0.15',
                             fc='#FAFBFD', ec='#CBD5E0', lw=1.2, zorder=1)
    ax.add_patch(panel_l)
    ax.text(2.8, 3.36, 'A. Cấu trúc 3 trục Bus (Hệ thống vi xử lý)', ha='center', va='center',
            fontsize=10, fontweight='bold', color=BLUE)

    box(ax, 0.55, 1.35, 1.15, 1.4, 'CPU', fc=BLUE_BG, ec=BLUE, bold=True, fs=10.5)
    box(ax, 2.35, 1.35, 0.9, 1.4, 'RAM', fc=GREEN_BG, ec=GREEN, bold=True, fs=9.5)
    box(ax, 3.4, 1.35, 0.85, 1.4, 'ROM', fc=ORANGE_BG, ec=ORANGE, bold=True, fs=9.5)
    box(ax, 4.4, 1.35, 0.75, 1.4, 'I/O', fc=GRAY_BG, ec=GRAY, bold=True, fs=9.5)

    # Bus lines below boxes with distinct offset taps
    y_buses = [(1.02, BLUE, -0.14),
               (0.76, GREEN, 0.0),
               (0.50, RED, 0.14)]
    for yb, col, dx in y_buses:
        ax.plot([1.12 + dx, 4.78 + dx], [yb, yb], color=col, lw=2.1, zorder=2)
        for bx in [1.12, 2.8, 3.82, 4.78]:
            ax.plot([bx + dx, bx + dx], [yb, 1.35], color=col, lw=1.35, zorder=2)
            ax.plot(bx + dx, yb, marker='o', markersize=3.2, color=col, zorder=3)
    ax.text(2.8, 3.03, 'Address Bus (xanh dương, 1 chiều) · Data (xanh lá, 2 chiều) · Control (đỏ)',
            ha='center', va='center', fontsize=7.6, color=GRAY)
    # Legend pills
    ax.text(0.45, 0.37, '● Address: 1 chiều (2^N ô nhớ)', fontsize=7.1, color=BLUE, va='center')
    ax.text(2.45, 0.37, '● Data: 2 chiều', fontsize=7.1, color=GREEN, va='center')
    ax.text(3.75, 0.37, '● Control: R/W/IRQ', fontsize=7.1, color=RED, va='center')

    # Right: Opto-isolator
    panel_r = FancyBboxPatch((5.65, 0.3), 5.1, 3.35, boxstyle='round,pad=0.05,rounding_size=0.15',
                             fc='#FAFBFD', ec='#CBD5E0', lw=1.2, zorder=1)
    ax.add_patch(panel_r)
    ax.text(8.2, 3.36, 'B. Cô lập điện bằng Opto-isolator', ha='center', va='center',
            fontsize=10, fontweight='bold', color=ORANGE)

    box(ax, 5.9, 1.45, 1.25, 1.2, 'MCU / GPIO', fc=BLUE_BG, ec=BLUE, bold=True, fs=9.2,
        subtext='Áp thấp, nhạy\n(3.3V / 5V)')
    box(ax, 7.55, 1.35, 1.3, 1.4, '', fc='#FFFBEB', ec=ORANGE, lw=1.8)
    ax.text(8.2, 2.52, 'Opto-isolator', ha='center', va='center', fontsize=8.2, fontweight='bold', color=ORANGE)
    box(ax, 7.68, 1.55, 0.42, 0.72, 'LED\nIR', fc='#FEE2E2', ec=RED, fs=7.2, bold=True)
    box(ax, 8.32, 1.55, 0.42, 0.72, 'Photo\nBJT', fc='#DCFCE7', ec=GREEN, fs=6.8, bold=True)
    arrow(ax, 8.10, 1.92, 8.32, 1.92, color=ORANGE, lw=1.5, style='->')
    ax.plot([8.21, 8.21], [1.35, 2.38], color=RED, ls='--', lw=1.1, zorder=4)
    ax.text(8.2, 1.07, 'Cách ly điện (truyền bằng ánh sáng)', ha='center', va='center',
            fontsize=7.6, color=RED, fontweight='semibold')

    box(ax, 9.25, 1.45, 1.25, 1.2, 'Tải công suất', fc=RED_BG, ec=RED, bold=True, fs=9.0,
        subtext='Động cơ / Rơ-le\n(Áp/dòng cao)')

    arrow(ax, 7.17, 1.95, 7.66, 1.95, color=BLUE, lw=1.7, style='->')
    arrow(ax, 8.76, 1.95, 9.23, 1.95, color=RED, lw=1.7, style='->')
    ax.text(8.2, 0.65, 'Chặn xung nhiễu điện và áp cao từ động cơ/rơ-le quay ngược làm reset/hỏng vi xử lý',
            ha='center', va='center', fontsize=7.6, color=GRAY)

    out = os.path.join(OUT_DIR, 'c02_bus_opto.png')
    plt.tight_layout(pad=0.3)
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


def make_debug_flow():
    fig, ax = plt.subplots(figsize=(10.5, 3.3), dpi=160)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 3.3)
    ax.axis('off')
    fig.patch.set_facecolor('white')

    ax.text(5.25, 2.95, 'Tiến trình Debug tiêu chuẩn 4 bước và Phân biệt Testing / Debugging (Ch.2, tr.52, 61)',
            ha='center', va='center', fontsize=11.3, fontweight='bold', color=DARK)

    steps = [
        (0.4, '1. Reproduce', 'Tái hiện lỗi ổn định\n(ghi lại điều kiện)', BLUE_BG, BLUE),
        (2.95, '2. Cách ly module', 'Khoanh vùng khối lỗi\n(chia để trị / log)', ORANGE_BG, ORANGE),
        (5.5, '3. So sánh & sửa', 'Đối chiếu kết quả\nvà vá mã nguồn', GREEN_BG, GREEN),
        (8.05, '4. Regression test', 'Kiểm thử hồi quy\n(tránh lỗi mới)', '#EDE9FE', '#6D28D9'),
    ]
    for x, title, sub, fc, ec in steps:
        box(ax, x, 1.35, 2.05, 1.15, title, fc=fc, ec=ec, bold=True, fs=10, subtext=sub)
    for x1, x2 in [(2.47, 2.93), (5.02, 5.48), (7.57, 8.03)]:
        arrow(ax, x1, 1.92, x2, 1.92, color=DARK, lw=2.0, style='->')

    # Bottom summary bar
    box(ax, 0.4, 0.32, 4.6, 0.68, 'Testing = Tìm lỗi (do vai trò kiểm thử độc lập)', fc=BLUE_BG, ec=BLUE, fs=8.8, bold=True)
    box(ax, 5.5, 0.32, 4.6, 0.68, 'Debugging = Sửa lỗi (tìm nguyên nhân gốc & vá)', fc=GREEN_BG, ec=GREEN, fs=8.8, bold=True)

    out = os.path.join(OUT_DIR, 'c02_debug_flow.png')
    plt.tight_layout(pad=0.3)
    plt.savefig(out, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'Saved {out}')


if __name__ == '__main__':
    make_von_neumann_harvard()
    make_bus_opto()
    make_debug_flow()

"""Generate 4 ultra-clear beginner visual diagrams for CE118 Chapter 2 (no prior knowledge assumed)."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.makedirs(OUT, exist_ok=True)
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

DARK = '#0F172A'
SLATE = '#475569'
BLUE = '#1D4ED8'
BLUE_BG = '#DBEAFE'
GREEN = '#15803D'
GREEN_BG = '#DCFCE7'
ORANGE = '#C2410C'
ORANGE_BG = '#FFEDD5'
RED = '#B91C1C'
RED_BG = '#FEE2E2'
PURPLE = '#6D28D9'
PURPLE_BG = '#EDE9FE'
GRAY_BG = '#F1F5F9'


def box(ax, x, y, w, h, fc, ec, lw=1.5, r=0.10):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0.03,rounding_size={r}',
                                facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2))


def arrow(ax, x1, y1, x2, y2, color=DARK, lw=1.6, rad=0.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 connectionstyle=f'arc3,rad={rad}',
                                 arrowstyle='-|>,head_length=6,head_width=3.8',
                                 color=color, linewidth=lw, zorder=3))


def make_srwpl_modes():
    """4 visual modes of Shift Register with Parallel Load (SRwPL) matching Ch.2 equations."""
    fig, axes = plt.subplots(2, 2, figsize=(12.6, 6.4), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Thanh ghi dịch đa năng SRwPL — 4 chế độ điều khiển S1 S0 (nhìn hình là thuộc ngay!)',
                 fontsize=12.6, fontweight='bold', color=DARK, y=0.97)

    # Panel 0: 00 Hold
    ax = axes[0, 0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis('off')
    box(ax, 0.1, 0.1, 9.8, 4.2, '#F8FAFC', BLUE, lw=1.7, r=0.18)
    ax.text(5.0, 3.82, 'S1 S0 = 00  →  GIỮ NGUYÊN (Hold)', ha='center', fontsize=10.0, fontweight='bold', color=BLUE)
    ax.text(5.0, 3.30, 'Mỗi ô giữ lại đúng bit của chính nó qua cạnh CLK kế tiếp', ha='center', fontsize=8.1, color=SLATE)
    for i, val in enumerate(['1', '0', '1', '0']):
        xx = 1.65 + i * 1.75
        box(ax, xx, 1.35, 1.25, 1.05, BLUE_BG, BLUE, lw=1.6, r=0.09)
        ax.text(xx + 0.625, 1.97, f'Q{i}', ha='center', va='center', fontsize=8.4, fontweight='bold', color=BLUE)
        ax.text(xx + 0.625, 1.60, val, ha='center', va='center', fontsize=10.2, fontweight='bold', color=DARK)
        arrow(ax, xx + 0.35, 1.30, xx + 0.90, 1.30, BLUE, lw=1.4, rad=0.9)
    ax.text(5.0, 0.48, 'Phương trình:  D_i = Q_i   (không đổi)', ha='center', fontsize=8.1, fontweight='bold', color=DARK)

    # Panel 1: 01 Parallel Load
    ax = axes[0, 1]
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis('off')
    box(ax, 0.1, 0.1, 9.8, 4.2, '#F8FAFC', GREEN, lw=1.7, r=0.18)
    ax.text(5.0, 3.82, 'S1 S0 = 01  →  NẠP SONG SONG (Parallel Load)', ha='center', fontsize=10.0, fontweight='bold', color=GREEN)
    ax.text(5.0, 3.30, 'Đưa đồng loạt 4 bit mới I0, I1, I2, I3 vào cả 4 ô cùng 1 nhịp', ha='center', fontsize=8.1, color=SLATE)
    for i, val in enumerate(['0', '1', '1', '1']):
        xx = 1.65 + i * 1.75
        ax.text(xx + 0.625, 2.86, f'I{i}={val}', ha='center', va='center', fontsize=8.3, fontweight='bold', color=GREEN)
        arrow(ax, xx + 0.625, 2.66, xx + 0.625, 2.15, GREEN, lw=1.8)
        box(ax, xx, 1.08, 1.25, 1.02, GREEN_BG, GREEN, lw=1.6, r=0.09)
        ax.text(xx + 0.625, 1.70, f'Q{i}', ha='center', va='center', fontsize=8.4, fontweight='bold', color=GREEN)
        ax.text(xx + 0.625, 1.33, val, ha='center', va='center', fontsize=10.2, fontweight='bold', color=DARK)
    ax.text(5.0, 0.48, 'Phương trình:  D_i = I_i   (nạp thẳng từ ngoài)', ha='center', fontsize=8.1, fontweight='bold', color=DARK)

    # Panel 2: 10 Shift Right (I_R -> Q0 -> Q1 -> Q2 -> Q3)
    ax = axes[1, 0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis('off')
    box(ax, 0.1, 0.1, 9.8, 4.2, '#F8FAFC', ORANGE, lw=1.7, r=0.18)
    ax.text(5.0, 3.82, 'S1 S0 = 10  →  DỊCH PHẢI (Shift Right  →)', ha='center', fontsize=10.0, fontweight='bold', color=ORANGE)
    ax.text(5.0, 3.30, 'Mọi bit bước sang ô bên PHẢI 1 bước; bit mới I_R chui vào đầu Q0', ha='center', fontsize=8.0, color=SLATE)
    ax.text(0.75, 1.85, 'I_R\n(mới)', ha='center', va='center', fontsize=8.3, fontweight='bold', color=RED)
    arrow(ax, 1.15, 1.85, 1.65, 1.85, RED, lw=2.0)
    for i in range(4):
        xx = 1.7 + i * 1.82
        box(ax, xx, 1.32, 1.25, 1.05, ORANGE_BG, ORANGE, lw=1.6, r=0.09)
        ax.text(xx + 0.625, 1.85, f'Q{i}', ha='center', va='center', fontsize=9.4, fontweight='bold', color=DARK)
        if i < 3:
            arrow(ax, xx + 1.28, 1.85, xx + 1.80, 1.85, ORANGE, lw=2.0)
    ax.text(9.28, 1.85, 'rơi\nra', ha='center', va='center', fontsize=7.6, color=SLATE)
    arrow(ax, 8.45, 1.85, 8.95, 1.85, SLATE, lw=1.5)
    ax.text(5.0, 0.48, 'D0 = I_R   |   D1 = Q0   |   D2 = Q1   |   D3 = Q2', ha='center', fontsize=8.1, fontweight='bold', color=DARK)

    # Panel 3: 11 Shift Left (Q0 <- Q1 <- Q2 <- Q3 <- I_L)
    ax = axes[1, 1]
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis('off')
    box(ax, 0.1, 0.1, 9.8, 4.2, '#F8FAFC', PURPLE, lw=1.7, r=0.18)
    ax.text(5.0, 3.82, 'S1 S0 = 11  →  DỊCH TRÁI (Shift Left  ←)', ha='center', fontsize=10.0, fontweight='bold', color=PURPLE)
    ax.text(5.0, 3.30, 'Mọi bit bước sang ô bên TRÁI 1 bước; bit mới I_L chui vào đầu Q3', ha='center', fontsize=8.0, color=SLATE)
    ax.text(0.68, 1.85, 'rơi\nra', ha='center', va='center', fontsize=7.6, color=SLATE)
    arrow(ax, 1.62, 1.85, 1.05, 1.85, SLATE, lw=1.5)
    for i in range(4):
        xx = 1.7 + i * 1.82
        box(ax, xx, 1.32, 1.25, 1.05, PURPLE_BG, PURPLE, lw=1.6, r=0.09)
        ax.text(xx + 0.625, 1.85, f'Q{i}', ha='center', va='center', fontsize=9.4, fontweight='bold', color=DARK)
        if i < 3:
            arrow(ax, xx + 1.80, 1.85, xx + 1.28, 1.85, PURPLE, lw=2.0)
    arrow(ax, 8.95, 1.85, 8.45, 1.85, RED, lw=2.0)
    ax.text(9.35, 1.85, 'I_L\n(mới)', ha='center', va='center', fontsize=8.3, fontweight='bold', color=RED)
    ax.text(5.0, 0.48, 'D0 = Q1   |   D1 = Q2   |   D2 = Q3   |   D3 = I_L', ha='center', fontsize=8.1, fontweight='bold', color=DARK)

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    out = os.path.join(OUT, 'beginner_c02_srwpl_modes.png')
    fig.savefig(out, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out)


def make_sync_vs_ripple_bcd():
    """Visual comparison of Synchronous vs Asynchronous (Ripple domino) counters + BCD ring 0..9."""
    fig = plt.figure(figsize=(13.2, 5.2), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Hiểu ngay Counter Đồng bộ vs Ripple ("quân domino") & Bộ đếm BCD (0 → 9 → 0)',
                 fontsize=12.6, fontweight='bold', color=DARK, y=0.97)

    # Panel 1: Synchronous (shared CLK)
    ax1 = fig.add_axes([0.025, 0.10, 0.31, 0.77])
    ax1.set_xlim(0, 10); ax1.set_ylim(0, 6.2); ax1.axis('off')
    box(ax1, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', BLUE, lw=1.7, r=0.18)
    ax1.text(5.0, 5.60, '1. Đồng bộ (Synchronous)', ha='center', fontsize=10.0, fontweight='bold', color=BLUE)
    ax1.text(5.0, 5.08, 'Cả 3 FF nghe CHUNG 1 còi CLK', ha='center', fontsize=8.2, color=SLATE)
    for i in range(3):
        xx = 1.0 + i * 2.85
        box(ax1, xx, 2.75, 2.25, 1.45, BLUE_BG, BLUE, lw=1.5, r=0.1)
        ax1.text(xx + 1.125, 3.48, f'FF{i}', ha='center', va='center', fontsize=9.6, fontweight='bold', color=DARK)
        ax1.plot([xx + 1.125, xx + 1.125], [1.75, 2.75], color=BLUE, lw=2.0)
        arrow(ax1, xx + 1.125, 2.35, xx + 1.125, 2.75, BLUE, lw=1.8)
    ax1.plot([0.8, 8.2], [1.75, 1.75], color=BLUE, lw=2.4)
    ax1.text(4.5, 1.38, 'CLK chung (bật 1 lần → đổi CÙNG lúc!)', ha='center', fontsize=8.0, fontweight='bold', color=BLUE)
    box(ax1, 0.5, 0.32, 9.0, 0.78, GREEN_BG, GREEN, lw=1.0, r=0.1)
    ax1.text(5.0, 0.71, '✔ Nhanh, chính xác\n✘ Tốn thêm cổng logic (Half-Adder)', ha='center', va='center', fontsize=7.6, color=DARK)

    # Panel 2: Ripple (domino)
    ax2 = fig.add_axes([0.348, 0.10, 0.31, 0.77])
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 6.2); ax2.axis('off')
    box(ax2, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', RED, lw=1.7, r=0.18)
    ax2.text(5.0, 5.60, '2. Bất đồng bộ (Ripple)', ha='center', fontsize=10.0, fontweight='bold', color=RED)
    ax2.text(5.0, 5.08, 'Domino: Q tầng trước kích CLK tầng sau!', ha='center', fontsize=8.2, color=SLATE)
    ax2.text(0.55, 3.48, 'CLK', ha='center', va='center', fontsize=8.2, fontweight='bold', color=RED)
    arrow(ax2, 0.95, 3.48, 1.5, 3.48, RED, lw=1.9)
    for i in range(3):
        xx = 1.55 + i * 2.85
        box(ax2, xx, 2.75, 2.05, 1.45, RED_BG, RED, lw=1.5, r=0.1)
        ax2.text(xx + 1.025, 3.65, f'FF{i}', ha='center', va='center', fontsize=9.6, fontweight='bold', color=DARK)
        ax2.text(xx + 1.025, 3.12, '+t_pd', ha='center', va='center', fontsize=7.8, fontweight='bold', color=RED)
        if i < 2:
            arrow(ax2, xx + 2.08, 3.48, xx + 2.82, 3.48, RED, lw=1.9)
            ax2.text(xx + 2.45, 3.85, f'Q{i}', ha='center', fontsize=7.5, fontweight='bold', color=RED)
    ax2.text(5.0, 1.85, 'Trễ cộng dồn qua N tầng:\nT_clk ≥ N × t_pd  |  F_max = 1 / (N × t_pd)', ha='center', fontsize=8.0, fontweight='bold', color=RED, linespacing=1.4)
    box(ax2, 0.5, 0.32, 9.0, 0.78, ORANGE_BG, ORANGE, lw=1.0, r=0.1)
    ax2.text(5.0, 0.71, '✔ Mạch đơn giản, ít cổng nhất\n✘ Chậm dần khi tăng số bit N!', ha='center', va='center', fontsize=7.6, color=DARK)

    # Panel 3: BCD ring 0 -> 9 -> 0
    ax3 = fig.add_axes([0.671, 0.10, 0.305, 0.77])
    ax3.set_xlim(0, 10); ax3.set_ylim(0, 6.2); ax3.axis('off')
    box(ax3, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', GREEN, lw=1.7, r=0.18)
    ax3.text(5.0, 5.60, '3. Bộ đếm BCD (chỉ 0 → 9)', ha='center', fontsize=10.0, fontweight='bold', color=GREEN)
    ax3.text(5.0, 5.08, 'Dùng 4 FF nhưng CẮT vòng tại số 9!', ha='center', fontsize=8.1, color=SLATE)
    import numpy as np
    cx, cy, rad = 5.0, 3.05, 1.52
    for k in range(10):
        ang = np.pi/2 - k * (2*np.pi/10)
        px, py = cx + rad * np.cos(ang), cy + rad * np.sin(ang)
        fc = ORANGE_BG if k in (0, 9) else GREEN_BG
        ec = ORANGE if k in (0, 9) else GREEN
        ax3.add_patch(Circle((px, py), 0.34, fc=fc, ec=ec, lw=1.4, zorder=3))
        ax3.text(px, py, str(k), ha='center', va='center', fontsize=8.8, fontweight='bold', color=DARK, zorder=4)
    ax3.text(cx, cy, 'Bỏ qua\n10 → 15', ha='center', va='center', fontsize=7.6, fontweight='bold', color=RED)
    box(ax3, 0.5, 0.32, 9.0, 0.85, '#ECFDF5', '#86EFAC', lw=1.0, r=0.1)
    ax3.text(5.0, 0.74, 'Đếm lên: ở 9 (1001) → nạp lại 0\nĐếm xuống: ở 0 (0000) → nạp lại 9', ha='center', va='center', fontsize=7.6, fontweight='bold', color=DARK, linespacing=1.35)

    out = os.path.join(OUT, 'beginner_c02_sync_vs_ripple_bcd.png')
    fig.savefig(out, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out)


def make_regfile_and_ram():
    """Visual explanation of 3-port Register-file vs SRAM/DRAM control signals."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.7), dpi=160, gridspec_kw={'width_ratios': [1.08, 1.0]})
    fig.patch.set_facecolor('white')
    fig.suptitle('Hiểu Register-file 3-port & chân điều khiển RAM (CS, RWS) trong 10 giây',
                 fontsize=12.4, fontweight='bold', color=DARK, y=0.97)

    # Left: 3-port Register-file
    ax1.set_xlim(0, 10); ax1.set_ylim(0, 6.2); ax1.axis('off')
    box(ax1, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', BLUE, lw=1.7, r=0.18)
    ax1.text(5.0, 5.65, 'A. Register-file 3-port (2 cửa ĐỌC + 1 cửa GHI)', ha='center', fontsize=9.8, fontweight='bold', color=BLUE)
    ax1.text(5.0, 5.15, 'Giống bảng trắng có 2 người đọc & 1 người ghi CÙNG lúc trong 1 nhịp CLK!', ha='center', fontsize=7.9, color=SLATE)

    # Center RF box
    box(ax1, 3.25, 1.65, 3.5, 2.95, BLUE_BG, BLUE, lw=2.0, r=0.14)
    ax1.text(5.0, 4.15, 'Register-file', ha='center', fontsize=9.4, fontweight='bold', color=BLUE)
    for r in range(4):
        yy = 3.45 - r * 0.48
        box(ax1, 3.7, yy, 2.6, 0.36, '#FFFFFF', '#93C5FD', lw=1.0, r=0.05)
        ax1.text(5.0, yy + 0.18, f'R{r}', ha='center', va='center', fontsize=8.0, fontweight='bold', color=DARK)

    # Write port (left)
    box(ax1, 0.45, 2.55, 1.9, 1.15, ORANGE_BG, ORANGE, lw=1.4, r=0.08)
    ax1.text(1.4, 3.12, '1 Write port\n(WA, WE, Data)', ha='center', va='center', fontsize=7.6, fontweight='bold', color=ORANGE)
    arrow(ax1, 2.38, 3.12, 3.22, 3.12, ORANGE, lw=2.0)

    # 2 Read ports (right)
    box(ax1, 7.65, 3.35, 1.9, 0.95, GREEN_BG, GREEN, lw=1.4, r=0.08)
    ax1.text(8.6, 3.82, 'Read port A\n(RAA, REA → a)', ha='center', va='center', fontsize=7.3, fontweight='bold', color=GREEN)
    arrow(ax1, 6.78, 3.82, 7.62, 3.82, GREEN, lw=2.0)

    box(ax1, 7.65, 2.0, 1.9, 0.95, PURPLE_BG, PURPLE, lw=1.4, r=0.08)
    ax1.text(8.6, 2.47, 'Read port B\n(RAB, REB → b)', ha='center', va='center', fontsize=7.3, fontweight='bold', color=PURPLE)
    arrow(ax1, 6.78, 2.47, 7.62, 2.47, PURPLE, lw=2.0)

    box(ax1, 0.45, 0.35, 9.1, 0.92, '#EFF6FF', '#93C5FD', lw=1.0, r=0.1)
    ax1.text(5.0, 0.81, 'Vì sao tiện? Tính được ngay phép  R2 = R0 + R1  chỉ trong 1 chu kỳ!\n(Đọc R0 ở cửa A, đọc R1 ở cửa B, đồng thời ghi kết quả vào R2 ở cửa Write)',
             ha='center', va='center', fontsize=7.55, fontweight='bold', color=DARK, linespacing=1.35)

    # Right: RAM chip signals + SRAM vs DRAM
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 6.2); ax2.axis('off')
    box(ax2, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', GREEN, lw=1.7, r=0.18)
    ax2.text(5.0, 5.65, 'B. 2 chân điều khiển RAM & SRAM vs DRAM', ha='center', fontsize=9.8, fontweight='bold', color=GREEN)

    box(ax2, 3.1, 2.85, 3.8, 2.1, GREEN_BG, GREEN, lw=2.0, r=0.12)
    ax2.text(5.0, 4.18, 'Chip RAM', ha='center', fontsize=10.2, fontweight='bold', color=GREEN)
    ax2.text(5.0, 3.48, 'Chứa 2^m ô nhớ\n× B bit / ô', ha='center', va='center', fontsize=8.0, color=DARK)

    arrow(ax2, 0.65, 4.35, 3.05, 4.35, DARK, lw=1.7)
    ax2.text(1.85, 4.62, 'Địa chỉ A[m-1:0]', ha='center', fontsize=7.6, fontweight='bold', color=DARK)
    arrow(ax2, 0.65, 3.65, 3.05, 3.65, ORANGE, lw=1.7)
    ax2.text(1.85, 3.90, 'CS (bật chip=1)', ha='center', fontsize=7.4, fontweight='bold', color=ORANGE)
    arrow(ax2, 0.65, 3.00, 3.05, 3.00, PURPLE, lw=1.7)
    ax2.text(1.85, 3.24, 'RWS: 0=Đọc, 1=Ghi', ha='center', fontsize=7.2, fontweight='bold', color=PURPLE)
    arrow(ax2, 6.95, 3.9, 9.3, 3.9, BLUE, lw=2.0)
    arrow(ax2, 9.3, 3.9, 6.95, 3.9, BLUE, lw=2.0)
    ax2.text(8.15, 4.25, 'Data D[B-1:0]\n(2 chiều)', ha='center', fontsize=7.4, fontweight='bold', color=BLUE)

    # SRAM vs DRAM cards
    box(ax2, 0.45, 0.45, 4.35, 1.85, BLUE_BG, BLUE, lw=1.3, r=0.1)
    ax2.text(2.625, 1.88, 'SRAM (Static RAM)', ha='center', fontsize=8.8, fontweight='bold', color=BLUE)
    ax2.text(2.625, 1.12, '• Còn điện là còn dữ liệu\n• KHÔNG cần làm tươi\n• Nhanh hơn (dùng làm Cache)',
             ha='center', va='center', fontsize=7.55, color=DARK, linespacing=1.42)

    box(ax2, 5.2, 0.45, 4.35, 1.85, ORANGE_BG, ORANGE, lw=1.3, r=0.1)
    ax2.text(7.375, 1.88, 'DRAM (Dynamic RAM)', ha='center', fontsize=8.8, fontweight='bold', color=ORANGE)
    ax2.text(7.375, 1.12, '• Phải làm tươi (refresh)\n  định kỳ kẻo mất bit!\n• Rẻ, gọn (dùng làm RAM máy)',
             ha='center', va='center', fontsize=7.55, color=DARK, linespacing=1.42)

    plt.tight_layout(rect=[0, 0, 1, 0.92])
    out = os.path.join(OUT, 'beginner_c02_ram_and_regfile.png')
    fig.savefig(out, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out)


def make_stack_fifo_steps():
    """4-frame storyboard showing how Top / Front / Back pointers actually move."""
    fig, axes = plt.subplots(2, 4, figsize=(13.0, 5.6), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Diễn hoạt từng bước con trỏ Stack (LIFO) vs FIFO Queue — nhìn 1 lần nhớ suốt đời!',
                 fontsize=12.6, fontweight='bold', color=DARK, y=0.97)

    stack_steps = [
        ('Bước 0: Rỗng', [], 0, 'Top = 0'),
        ('Bước 1: Push 10', ['10'], 1, 'Ghi ô 0 → Top = 1'),
        ('Bước 2: Push 20', ['10', '20'], 2, 'Ghi ô 1 → Top = 2'),
        ('Bước 3: Pop!', ['10'], 1, 'Giảm Top=1 → lấy 20!'),
    ]
    for col, (title, vals, top, note) in enumerate(stack_steps):
        ax = axes[0, col]
        ax.set_xlim(0, 4); ax.set_ylim(0, 4.4); ax.axis('off')
        box(ax, 0.08, 0.08, 3.84, 4.24, '#F8FAFC', ORANGE, lw=1.5, r=0.14)
        ax.text(2.0, 3.92, f'STACK · {title}', ha='center', fontsize=8.0, fontweight='bold', color=ORANGE)
        for slot in range(3):
            yy = 1.05 + slot * 0.80
            filled = slot < len(vals)
            fc = ORANGE_BG if filled else '#FFFFFF'
            box(ax, 1.05, yy, 1.9, 0.65, fc, ORANGE if filled else '#CBD5E1', lw=1.3, r=0.06)
            ax.text(0.85, yy + 0.325, f'[{slot}]', ha='right', va='center', fontsize=7.6, color=SLATE)
            if filled:
                ax.text(2.0, yy + 0.325, vals[slot], ha='center', va='center', fontsize=9.6, fontweight='bold', color=DARK)
            if slot == top:
                arrow(ax, 3.55, yy + 0.325, 3.00, yy + 0.325, RED, lw=1.8)
                ax.text(3.58, yy + 0.325, 'Top', ha='left', va='center', fontsize=6.9, fontweight='bold', color=RED)
        ax.text(2.0, 0.45, note, ha='center', va='center', fontsize=7.3, fontweight='bold', color=DARK)

    fifo_steps = [
        ('Bước 0: Rỗng', {}, 0, 0, 'Front=0, Back=0'),
        ('Bước 1: Ghi 10', {0: '10'}, 0, 1, 'Ghi ô 0 → Back=1'),
        ('Bước 2: Ghi 20', {0: '10', 1: '20'}, 0, 2, 'Ghi ô 1 → Back=2'),
        ('Bước 3: Đọc!', {1: '20'}, 1, 2, 'Lấy 10 → Front=1!'),
    ]
    for col, (title, vals, front, back, note) in enumerate(fifo_steps):
        ax = axes[1, col]
        ax.set_xlim(0, 4); ax.set_ylim(0, 4.4); ax.axis('off')
        box(ax, 0.08, 0.08, 3.84, 4.24, '#F8FAFC', PURPLE, lw=1.5, r=0.14)
        ax.text(2.0, 3.92, f'FIFO · {title}', ha='center', fontsize=8.0, fontweight='bold', color=PURPLE)
        for slot in range(3):
            xx = 0.55 + slot * 1.02
            filled = slot in vals
            fc = PURPLE_BG if filled else '#FFFFFF'
            box(ax, xx, 1.75, 0.90, 0.85, fc, PURPLE if filled else '#CBD5E1', lw=1.3, r=0.06)
            ax.text(xx + 0.45, 1.46, f'[{slot}]', ha='center', va='center', fontsize=7.5, color=SLATE)
            if filled:
                ax.text(xx + 0.45, 2.175, vals[slot], ha='center', va='center', fontsize=9.3, fontweight='bold', color=DARK)
            if slot == front:
                ax.text(xx + 0.45, 1.02, '↑\nFront', ha='center', va='center', fontsize=6.9, fontweight='bold', color=GREEN)
            if slot == back:
                ax.text(xx + 0.45, 3.05, 'Back\n↓', ha='center', va='center', fontsize=6.9, fontweight='bold', color=RED)
        ax.text(2.0, 0.45, note, ha='center', va='center', fontsize=7.3, fontweight='bold', color=DARK)

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    out = os.path.join(OUT, 'beginner_c02_stack_fifo_steps.png')
    fig.savefig(out, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out)


if __name__ == '__main__':
    make_srwpl_modes()
    make_sync_vs_ripple_bcd()
    make_regfile_and_ram()
    make_stack_fifo_steps()

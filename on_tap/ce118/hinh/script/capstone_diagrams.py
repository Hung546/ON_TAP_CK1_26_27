"""Generate 4 step-by-step capstone diagrams for CE118 (zero prior knowledge assumed)."""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, FancyArrowPatch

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


def box(ax, x, y, w, h, fc, ec, lw=1.5, r=0.12):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0.03,rounding_size={r}',
                       facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2)
    ax.add_patch(p)
    return p


def arrow(ax, x1, y1, x2, y2, color=DARK, lw=1.6, rad=0.0):
    a = FancyArrowPatch((x1, y1), (x2, y2),
                        connectionstyle=f'arc3,rad={rad}',
                        arrowstyle='-|>,head_length=6,head_width=3.8',
                        color=color, linewidth=lw, zorder=3)
    ax.add_patch(a)


def make_ch1_capstone():
    """Ch.1 Capstone: 4-state FSM -> Implication Table (merge S0, S3 -> 3 states) -> K-map -> D/JK."""
    fig = plt.figure(figsize=(13.2, 7.6), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Bài tổng hợp Chương 1: Tự thiết kế bộ đếm vòng 0 → 1 → 2 → 0 (Mealy, có En)',
                 fontsize=13.2, fontweight='bold', color=DARK, y=0.975)

    # Panel 1: 4 states -> merge S0 & S3 -> 3 states
    ax1 = fig.add_axes([0.03, 0.51, 0.455, 0.40])
    ax1.set_xlim(0, 10); ax1.set_ylim(0, 6.2); ax1.axis('off')
    box(ax1, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', BLUE, lw=1.7, r=0.18)
    ax1.text(0.45, 5.62, 'Bước 1–2: Từ 4 trạng thái (S0, S1, S2, S3) gộp còn 3!', fontsize=9.8, fontweight='bold', color=BLUE)
    ax1.text(0.45, 5.15, 'S0 và S3 hành xử Y HỆT nhau → gộp thành 1 vòng tròn S0 (mã 00)', fontsize=7.9, color=SLATE)

    pts = [(2.2, 2.55, 'S0\n(00)', BLUE_BG, BLUE),
           (5.2, 3.95, 'S1\n(01)', GREEN_BG, GREEN),
           (7.8, 2.55, 'S2\n(10)', ORANGE_BG, ORANGE)]
    for x, y, lbl, fc, ec in pts:
        ax1.add_patch(Circle((x, y), 0.78, fc=fc, ec=ec, lw=2.1, zorder=3))
        ax1.text(x, y, lbl, ha='center', va='center', fontsize=8.8, fontweight='bold', color=DARK, zorder=4)

    arrow(ax1, 2.85, 3.05, 4.45, 3.85, DARK, rad=-0.12)
    ax1.text(3.32, 3.85, 'En=1 / Y=0', fontsize=7.8, fontweight='bold', color=DARK, ha='center',
             bbox=dict(boxstyle='round,pad=0.15', fc='#E2E8F0', ec=SLATE, lw=0.8))
    arrow(ax1, 5.95, 3.85, 7.20, 3.08, DARK, rad=-0.12)
    ax1.text(6.95, 3.85, 'En=1 / Y=0', fontsize=7.8, fontweight='bold', color=DARK, ha='center',
             bbox=dict(boxstyle='round,pad=0.15', fc='#E2E8F0', ec=SLATE, lw=0.8))
    arrow(ax1, 7.05, 2.25, 2.95, 2.25, RED, lw=2.0, rad=0.18)
    ax1.text(5.0, 1.48, 'En=1 / Y=1  (tràn 2 → 0, phát xung báo!)', fontsize=8.0, fontweight='bold', color=RED, ha='center',
             bbox=dict(boxstyle='round,pad=0.18', fc=RED_BG, ec=RED, lw=0.9))

    # Small note for En=0
    box(ax1, 0.45, 0.30, 9.1, 0.74, '#EFF6FF', '#93C5FD', lw=1.0, r=0.1)
    ax1.text(5.0, 0.67, 'Khi En = 0 ở mọi trạng thái: đứng yên tại chỗ và xuất Y = 0  (nhãn: En=0 / Y=0)',
             ha='center', va='center', fontsize=7.25, fontweight='bold', color=DARK)

    # Panel 2: Implication Table (triangle)
    ax2 = fig.add_axes([0.515, 0.51, 0.455, 0.40])
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 6.2); ax2.axis('off')
    box(ax2, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', GREEN, lw=1.7, r=0.18)
    ax2.text(0.45, 5.62, 'Bước 2: Bảng Implication Table (tìm cặp giống hệt nhau)', fontsize=9.8, fontweight='bold', color=GREEN)
    ax2.text(0.45, 5.15, 'Loại cặp khác output (X đỏ); cặp còn sống xanh lá là ĐƯỢC GỘP!', fontsize=7.9, color=SLATE)

    # Lower triangle for rows S1, S2, S3 and cols S0, S1, S2
    row_lbls = ['S1', 'S2', 'S3']
    col_lbls = ['S0', 'S1', 'S2']
    x0, y0, cw, ch = 2.0, 3.65, 1.85, 0.92
    cells = [
        [('S0,S3', '≡?', 'X (lan)', ORANGE_BG, ORANGE)],
        [('X\nkhác Y', '', '', RED_BG, RED), ('X\nkhác Y', '', '', RED_BG, RED)],
        [('GỘP!\n(khớp hết)', '', '', GREEN_BG, GREEN), ('X\nkhác Y', '', '', RED_BG, RED), ('X\nkhác Y', '', '', RED_BG, RED)],
    ]
    for ri, rlbl in enumerate(row_lbls):
        ry = y0 - ri * ch
        ax2.text(x0 - 0.35, ry + ch/2, rlbl, ha='right', va='center', fontsize=9.0, fontweight='bold', color=DARK)
        for ci in range(ri + 1):
            cx = x0 + ci * cw
            txt, sub, _, fc, ec = cells[ri][ci]
            if ri == 0 and ci == 0:
                txt = 'cặp (S1,S2)\n→ X khác Y'
                fc, ec = RED_BG, RED
            box(ax2, cx + 0.05, ry + 0.05, cw - 0.1, ch - 0.1, fc, ec, lw=1.4, r=0.06)
            ax2.text(cx + cw/2, ry + ch/2, txt, ha='center', va='center', fontsize=7.6, fontweight='bold', color=DARK)
    for ci, clbl in enumerate(col_lbls):
        ax2.text(x0 + ci * cw + cw/2, y0 - 2 * ch - 0.32, clbl, ha='center', va='center', fontsize=9.0, fontweight='bold', color=DARK)

    # Explanation box on right side of triangle
    ax2.text(8.58, 3.35, 'Vòng 1:\nGạch X cặp\nkhác Y\n\nChỉ (S0, S3)\ncùng Y=(0,0)\nvà nhảy y hệt!',
             ha='center', va='center', fontsize=7.1, color=DARK,
             bbox=dict(boxstyle='round,pad=0.28', fc=GREEN_BG, ec=GREEN, lw=1.0))

    box(ax2, 0.45, 0.30, 9.1, 0.74, '#ECFDF5', '#86EFAC', lw=1.0, r=0.1)
    ax2.text(5.0, 0.67, 'Kết quả gộp: 4 trạng thái → 3 trạng thái {S0(=S0+S3), S1, S2} → cần 2 FF (Q1, Q0)!',
             ha='center', va='center', fontsize=7.2, fontweight='bold', color=DARK)

    # Panel 3: K-map for D1 and K1 (showing X at 11!)
    ax3 = fig.add_axes([0.03, 0.04, 0.455, 0.42])
    ax3.set_xlim(0, 10); ax3.set_ylim(0, 6.4); ax3.axis('off')
    box(ax3, 0.1, 0.1, 9.8, 6.2, '#F8FAFC', ORANGE, lw=1.7, r=0.18)
    ax3.text(0.45, 5.75, 'Bước 4–5: Bìa K-map cho D1 và D0 (nhớ hàng Gray: 00, 01, 11, 10)', fontsize=9.3, fontweight='bold', color=ORANGE)

    def draw_kmap(ax, ox, oy, title, vals, formula, highlight_cells):
        ax.text(ox + 1.9, oy + 3.85, title, ha='center', fontsize=8.8, fontweight='bold', color=DARK)
        ax.text(ox + 1.4, oy + 3.35, 'En=0', ha='center', fontsize=7.7, fontweight='bold', color=SLATE)
        ax.text(ox + 2.8, oy + 3.35, 'En=1', ha='center', fontsize=7.7, fontweight='bold', color=SLATE)
        rows = ['00', '01', '11', '10']
        for ri, rlbl in enumerate(rows):
            ry = oy + (3 - ri) * 0.75
            ax.text(ox + 0.55, ry + 0.37, rlbl, ha='right', va='center', fontsize=7.8, fontweight='bold', color=SLATE)
            for ci in range(2):
                cx = ox + 0.72 + ci * 1.4
                fc = highlight_cells.get((ri, ci), '#FFFFFF')
                if vals[ri][ci] == 'X':
                    fc = '#F1F5F9'
                box(ax, cx, ry + 0.03, 1.32, 0.68, fc, '#CBD5E1', lw=1.1, r=0.05)
                ax.text(cx + 0.66, ry + 0.37, vals[ri][ci], ha='center', va='center',
                        fontsize=9.2, fontweight='bold', color=SLATE if vals[ri][ci] == 'X' else DARK)
        ax.text(ox + 0.1, oy + 3.35, 'Q1Q0', ha='center', fontsize=6.8, color=SLATE)
        ax.text(ox + 1.9, oy - 0.36, formula, ha='center', fontsize=7.9, fontweight='bold', color=BLUE,
                bbox=dict(boxstyle='round,pad=0.18', fc=BLUE_BG, ec=BLUE, lw=0.9))

    draw_kmap(ax3, 0.55, 1.05, 'Bìa K-map của D1 (= Q1+)',
              [['0', '0'], ['0', '1'], ['X', 'X'], ['1', '0']],
              "D1 = Q1·En' + Q0·En",
              {(1, 1): GREEN_BG, (3, 0): ORANGE_BG})
    draw_kmap(ax3, 5.25, 1.05, 'Bìa K-map của D0 (= Q0+)',
              [['0', '1'], ['1', '0'], ['X', 'X'], ['0', '0']],
              "D0 = Q0·En' + Q1'·Q0'·En",
              {(0, 1): PURPLE_BG, (1, 0): ORANGE_BG})

    # Panel 4: D vs JK summary + Timing check
    ax4 = fig.add_axes([0.515, 0.04, 0.455, 0.42])
    ax4.set_xlim(0, 10); ax4.set_ylim(0, 6.4); ax4.axis('off')
    box(ax4, 0.1, 0.1, 9.8, 6.2, '#F8FAFC', PURPLE, lw=1.7, r=0.18)
    ax4.text(0.45, 5.75, 'Bước 5–6: So sánh D-FF vs JK-FF & kiểm tra tốc độ', fontsize=9.6, fontweight='bold', color=PURPLE)

    box(ax4, 0.45, 3.65, 9.1, 1.7, BLUE_BG, BLUE, lw=1.3, r=0.12)
    ax4.text(0.75, 4.95, 'Nếu chọn D-FF (dễ hiểu nhất, 1 dây/FF):', fontsize=8.5, fontweight='bold', color=BLUE)
    ax4.text(0.75, 4.35, "D1 = Q1·En' + Q0·En\nD0 = Q0·En' + Q1'·Q0'·En   |   Ngõ ra Mealy: Y = Q1·En",
             fontsize=8.1, color=DARK, linespacing=1.45, va='center')

    box(ax4, 0.45, 1.7, 9.1, 1.7, GREEN_BG, GREEN, lw=1.3, r=0.12)
    ax4.text(0.75, 3.0, 'Nếu chọn JK-FF (nhiều ô X → mạch SIÊU GỌN!):', fontsize=8.5, fontweight='bold', color=GREEN)
    ax4.text(0.75, 2.38, "J1 = Q0·En     |   K1 = En\nJ0 = Q1'·En    |   K0 = En     (tốn cực ít cổng logic!)",
             fontsize=8.1, color=DARK, linespacing=1.45, va='center')

    box(ax4, 0.45, 0.32, 9.1, 1.05, ORANGE_BG, ORANGE, lw=1.2, r=0.12)
    ax4.text(5.0, 0.84, 'Kiểm tra xung nhịp: T_clk phải ≥ t_FF + t_logic + t_su\n(nếu quá nhanh thì dữ liệu chưa kịp ổn định trước cạnh CLK → lưu sai!)',
             ha='center', va='center', fontsize=7.8, fontweight='bold', color=DARK, linespacing=1.35)

    out_path = os.path.join(OUT, 'capstone_c01_fsm_full_flow.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


def make_ch2_capstone():
    """Ch.2 Capstone: RAM 64Kx16 from 16Kx8 + Ripple counter + Stack vs FIFO."""
    fig = plt.figure(figsize=(13.2, 6.2), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Bài tổng hợp Chương 2: Ghép RAM 64K×16, đếm Ripple 4-bit và theo dõi Stack vs FIFO',
                 fontsize=12.8, fontweight='bold', color=DARK, y=0.975)

    # Panel 1: RAM expansion 64Kx16 from 8 chips 16Kx8
    ax1 = fig.add_axes([0.025, 0.08, 0.46, 0.80])
    ax1.set_xlim(0, 10); ax1.set_ylim(0, 7.6); ax1.axis('off')
    box(ax1, 0.1, 0.1, 9.8, 7.4, '#F8FAFC', BLUE, lw=1.7, r=0.18)
    ax1.text(5.0, 7.05, 'A. Ghép 8 chip 16K×8 → RAM 64K×16', ha='center', fontsize=10.2, fontweight='bold', color=BLUE)
    ax1.text(5.0, 6.55, 'Ngõ rộng: 16/8 = 2 chip/hàng  |  Chiều dài: 64K/16K = 4 hàng (bank)', ha='center', fontsize=8.0, color=SLATE)

    # Decoder
    box(ax1, 0.5, 2.5, 1.9, 2.6, ORANGE_BG, ORANGE, lw=1.6, r=0.12)
    ax1.text(1.45, 4.15, 'Decoder\n2-to-4', ha='center', va='center', fontsize=8.7, fontweight='bold', color=ORANGE)
    ax1.text(1.45, 3.05, 'Nhận\nA[15:14]', ha='center', va='center', fontsize=8.0, color=DARK)

    # 4 banks x 2 chips
    for b in range(4):
        yy = 5.05 - b * 1.15
        arrow(ax1, 2.4, 3.8 + (1.5 - b) * 0.35, 3.45, yy + 0.42, ORANGE, lw=1.3)
        ax1.text(2.85, yy + 0.68 if b != 2 else yy + 0.78, f'CS{b}', fontsize=7.1, fontweight='bold', color=ORANGE, ha='center')
        box(ax1, 3.5, yy, 2.6, 0.82, BLUE_BG, BLUE, lw=1.3, r=0.07)
        ax1.text(4.8, yy + 0.41, f'Bank {b}A: 16K×8\nD[7:0]', ha='center', va='center', fontsize=7.5, fontweight='bold', color=DARK)
        box(ax1, 6.55, yy, 2.6, 0.82, GREEN_BG, GREEN, lw=1.3, r=0.07)
        ax1.text(7.85, yy + 0.41, f'Bank {b}B: 16K×8\nD[15:8]', ha='center', va='center', fontsize=7.5, fontweight='bold', color=DARK)

    box(ax1, 0.45, 0.35, 9.1, 0.92, '#EFF6FF', '#93C5FD', lw=1.0, r=0.1)
    ax1.text(5.0, 0.81, 'Tổng 16 bit địa chỉ: A[13:0] nối CHUNG 8 chip, A[15:14] vào Decoder chọn bank.\n2 chip cùng hàng luôn bật CÙNG lúc để ghép 8 bit + 8 bit = 16 bit dữ liệu!',
             ha='center', va='center', fontsize=6.95, fontweight='bold', color=DARK, linespacing=1.35)

    # Panel 2: Ripple Counter timing
    ax2 = fig.add_axes([0.515, 0.51, 0.46, 0.37])
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 4.4); ax2.axis('off')
    box(ax2, 0.1, 0.1, 9.8, 4.2, '#F8FAFC', RED, lw=1.7, r=0.18)
    ax2.text(5.0, 3.85, 'B. Trễ cộng dồn Ripple Counter 4-bit (t_pd = 25 ns/FF)', ha='center', fontsize=9.8, fontweight='bold', color=RED)

    for i in range(4):
        xx = 0.65 + i * 2.25
        box(ax2, xx, 1.95, 1.65, 1.15, RED_BG, RED, lw=1.4, r=0.1)
        ax2.text(xx + 0.825, 2.52, f'FF{i}\n(+25 ns)', ha='center', va='center', fontsize=8.3, fontweight='bold', color=DARK)
        if i < 3:
            arrow(ax2, xx + 1.65, 2.52, xx + 2.25, 2.52, RED, lw=1.7)
    ax2.text(5.0, 1.4, 'Tín hiệu lan lần lượt qua 4 FF:  25 + 25 + 25 + 25 = 100 ns!', ha='center', fontsize=8.4, fontweight='bold', color=RED)
    box(ax2, 0.5, 0.32, 9.0, 0.72, ORANGE_BG, ORANGE, lw=1.0, r=0.1)
    ax2.text(5.0, 0.68, 'T_min = 4 × 25 = 100 ns   |   F_max = 1 / 100 ns = 10 MHz',
             ha='center', va='center', fontsize=7.8, fontweight='bold', color=DARK)

    # Panel 3: Stack vs FIFO trace
    ax3 = fig.add_axes([0.515, 0.08, 0.46, 0.39])
    ax3.set_xlim(0, 10); ax3.set_ylim(0, 4.6); ax3.axis('off')
    box(ax3, 0.1, 0.1, 9.8, 4.4, '#F8FAFC', PURPLE, lw=1.7, r=0.18)
    ax3.text(5.0, 4.05, 'C. Nạp 10 → 20 → 30 rồi lấy ra 1 lần (Stack vs FIFO)', ha='center', fontsize=9.8, fontweight='bold', color=PURPLE)

    # Stack
    ax3.text(2.5, 3.45, 'STACK (LIFO — 1 con trỏ Top)', ha='center', fontsize=8.5, fontweight='bold', color=ORANGE)
    for r, (v, fc) in enumerate([('10', ORANGE_BG), ('20', ORANGE_BG), ('30 ← lấy ra!', RED_BG)]):
        yy = 1.2 + r * 0.65
        box(ax3, 1.25, yy, 2.5, 0.55, fc, ORANGE, lw=1.2, r=0.06)
        ax3.text(2.5, yy + 0.275, v, ha='center', va='center', fontsize=8.0, fontweight='bold', color=DARK)
    ax3.text(2.5, 0.62, 'Top: 0→1→2→3, Pop → lấy 30 (Top=2)', ha='center', fontsize=7.6, color=DARK, fontweight='bold')

    # FIFO
    ax3.text(7.25, 3.45, 'FIFO (2 con trỏ Front & Back)', ha='center', fontsize=8.5, fontweight='bold', color=PURPLE)
    for c, (v, fc) in enumerate([('10\n(ra!)', GREEN_BG), ('20', PURPLE_BG), ('30', PURPLE_BG)]):
        xx = 5.3 + c * 1.32
        box(ax3, xx, 1.72, 1.18, 0.9, fc, PURPLE, lw=1.2, r=0.06)
        ax3.text(xx + 0.59, 2.17, v, ha='center', va='center', fontsize=8.0, fontweight='bold', color=DARK)
    ax3.text(5.89, 1.32, 'Front ↑', ha='center', fontsize=7.5, fontweight='bold', color=GREEN)
    ax3.text(8.53, 2.86, 'Back ↓', ha='center', fontsize=7.5, fontweight='bold', color=PURPLE)
    ax3.text(7.25, 0.62, 'Read → lấy 10 trước (Front tăng 0→1)', ha='center', fontsize=7.6, color=DARK, fontweight='bold')

    out_path = os.path.join(OUT, 'capstone_c02_system_ram_counter.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


def make_ch3_capstone():
    """Ch.3 Capstone: Lifetime/Left-Edge + ASAP/ALAP/RC schedule for 6-op example."""
    fig = plt.figure(figsize=(13.2, 6.2), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Bài tổng hợp Chương 3: Lifetime, Left-Edge & lập lịch ASAP / ALAP / RC (a=6, b=2, c=4, d=2 → out=11)',
                 fontsize=12.4, fontweight='bold', color=DARK, y=0.975)

    # Panel 1: Left-Edge variable lifetime chart (4 registers)
    ax1 = fig.add_axes([0.03, 0.10, 0.46, 0.78])
    ax1.set_xlim(0, 10); ax1.set_ylim(0, 7.2); ax1.axis('off')
    box(ax1, 0.1, 0.1, 9.8, 7.0, '#F8FAFC', BLUE, lw=1.7, r=0.18)
    ax1.text(5.0, 6.62, 'A. Xếp 9 biến vào ĐÚNG 4 thanh ghi (Left-Edge)', ha='center', fontsize=9.9, fontweight='bold', color=BLUE)
    ax1.text(5.0, 6.12, 'Biến không trùng nhịp thì dùng CHUNG phòng (ưu tiên biến sống LÂU trước)', ha='center', fontsize=7.7, color=SLATE)

    for s in range(1, 5):
        xx = 2.05 + (s - 1) * 1.8
        ax1.text(xx + 0.9, 5.5, f's{s}', ha='center', va='center', fontsize=8.8, fontweight='bold', color=DARK)
        ax1.plot([xx, xx], [1.15, 5.25], color='#CBD5E1', ls=':', lw=1.1)
    ax1.plot([2.05 + 4 * 1.8, 2.05 + 4 * 1.8], [1.15, 5.25], color='#CBD5E1', ls=':', lw=1.1)

    regs = [
        ('R1', [('a (s1–s3)', 1, 3, BLUE_BG, BLUE), ('t5 (s4)', 4, 4, '#BFDBFE', BLUE)]),
        ('R2', [('b (s1)', 1, 1, GREEN_BG, GREEN), ('t1 (s2)', 2, 2, '#BBF7D0', GREEN), ('t4 (s3–s4)*', 3, 4, '#86EFAC', GREEN)]),
        ('R3', [('c (s1)', 1, 1, ORANGE_BG, ORANGE), ('t2 (s2)', 2, 2, '#FED7AA', ORANGE), ('t3 (s3)', 3, 3, '#FDBA74', ORANGE)]),
        ('R4', [('d (s1)', 1, 1, PURPLE_BG, PURPLE)]),
    ]
    for ri, (rname, segs) in enumerate(regs):
        yy = 4.25 - ri * 0.98
        ax1.text(0.65, yy + 0.36, rname, ha='left', va='center', fontsize=9.2, fontweight='bold', color=DARK)
        for lbl, st, en, fc, ec in segs:
            xx = 2.05 + (st - 1) * 1.8 + 0.06
            ww = (en - st + 1) * 1.8 - 0.12
            box(ax1, xx, yy, ww, 0.72, fc, ec, lw=1.4, r=0.07)
            ax1.text(xx + ww/2, yy + 0.36, lbl, ha='center', va='center', fontsize=7.6, fontweight='bold', color=DARK)

    box(ax1, 0.42, 0.30, 9.16, 0.78, '#EFF6FF', '#93C5FD', lw=1.0, r=0.1)
    ax1.text(5.0, 0.69, '*Vì sao t4 xếp TRƯỚC t3 ở s3? Vì t4 sống 2 nhịp (s3–s4) > t3 sống 1 nhịp (s3)!\nSố thanh ghi tối thiểu = 4  (vì tại s1 có đúng 4 biến a, b, c, d cùng sống).',
             ha='center', va='center', fontsize=7.55, fontweight='bold', color=DARK, linespacing=1.35)

    # Panel 2: ASAP vs ALAP vs RC (1 AU + 1 Shifter)
    ax2 = fig.add_axes([0.515, 0.10, 0.46, 0.78])
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 7.2); ax2.axis('off')
    box(ax2, 0.1, 0.1, 9.8, 7.0, '#F8FAFC', GREEN, lw=1.7, r=0.18)
    ax2.text(5.0, 6.62, 'B. So sánh lịch ASAP / ALAP (4 nhịp) vs RC (5 nhịp)', ha='center', fontsize=9.8, fontweight='bold', color=GREEN)
    ax2.text(5.0, 6.12, 't4 = t2 >> 1 có mobility = ALAP − ASAP = 3 − 2 = 1 (được phép dời!)', ha='center', fontsize=7.8, color=ORANGE, fontweight='bold')

    def draw_sched(oy, title, rows_data, n_cols):
        ax2.text(0.45, oy + 1.48, title, ha='left', fontsize=8.5, fontweight='bold', color=DARK)
        cw = 8.9 / n_cols
        for c in range(n_cols):
            cx = 0.52 + c * cw
            box(ax2, cx + 0.04, oy + 0.92, cw - 0.08, 0.42, GRAY_BG, '#CBD5E1', lw=0.9, r=0.05)
            ax2.text(cx + cw/2, oy + 1.13, f's{c+1}', ha='center', va='center', fontsize=7.8, fontweight='bold', color=DARK)
            cell_txt = rows_data[c]
            fc = ORANGE_BG if 't4' in cell_txt else '#FFFFFF'
            box(ax2, cx + 0.04, oy, cw - 0.08, 0.86, fc, '#94A3B8', lw=1.0, r=0.06)
            ax2.text(cx + cw/2, oy + 0.43, cell_txt, ha='center', va='center', fontsize=6.9, fontweight='bold', color=DARK, linespacing=1.25)

    draw_sched(4.15, '1. ASAP (chạy SỚM nhất — cần 2 AU + 1 Shifter):',
               ['t1=a+b\nt2=c+d', 't3=t1-t2\nt4=t2>>1', 't5=t3+a', 'out=t5+t4'], 4)
    draw_sched(2.35, '2. ALAP (chạy TRỄ nhất — vẫn 4 nhịp):',
               ['t1=a+b\nt2=c+d', 't3=t1-t2', 't5=t3+a\nt4=t2>>1', 'out=t5+t4'], 4)
    draw_sched(0.50, '3. RC (giới hạn còn 1 AU + 1 Shifter → 5 nhịp, tiết kiệm 1 AU!):',
               ['t1=a+b\n(AU)', 't2=c+d\n(AU)', 't3=t1-t2\nt4=t2>>1', 't5=t3+a\n(AU)', 'out=t5+t4\n(AU)'], 5)

    out_path = os.path.join(OUT, 'capstone_c03_asm_left_edge_sched.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


def make_ch4_capstone():
    """Ch.4 Capstone: Trace RAW hazard without vs with Data-Forwarding (F1/F2)."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12.6, 5.8), dpi=160, gridspec_kw={'height_ratios': [1.05, 0.95]})
    fig.patch.set_facecolor('white')
    fig.suptitle('Bài tổng hợp Chương 4: Theo dõi lỗi phụ thuộc dữ liệu (sum = a+b; total = sum+c) trên RISC 4 tầng',
                 fontsize=12.2, fontweight='bold', color=DARK, y=0.975)

    stages = [('IF', BLUE_BG, BLUE), ('ID', GREEN_BG, GREEN), ('EX', ORANGE_BG, ORANGE), ('WB', PURPLE_BG, PURPLE)]

    # Top: WITHOUT forwarding (with 2 No-op stalls between ADD sum and ADD total)
    ax1.set_xlim(-0.2, 10.6); ax1.set_ylim(-0.5, 4.6); ax1.axis('off')
    ax1.text(0.0, 4.2, 'A. KHÔNG có Data-Forwarding → phải chèn 2 lệnh No-op chờ "sum" ghi xong vào WB!  (tổng 7 chu kỳ: t0..t6)',
             fontsize=9.4, fontweight='bold', color=RED)
    for t in range(9):
        ax1.text(2.4 + t * 0.85, 3.65, f't{t}', ha='center', fontsize=8.0, fontweight='bold', color=SLATE)

    prog_no = [
        ('ADD sum, a, b', 0, False),
        ('No-op (chờ)', 1, True),
        ('No-op (chờ)', 2, True),
        ('ADD total, sum, c', 3, False),
    ]
    for ri, (lbl, start, is_nop) in enumerate(prog_no):
        yy = 2.65 - ri * 0.82
        ax1.text(0.05, yy + 0.30, lbl, ha='left', va='center', fontsize=8.4,
                 fontweight='bold', color=RED if is_nop else DARK)
        if is_nop:
            box(ax1, 2.0 + start * 0.85, yy, 0.78, 0.56, RED_BG, RED, lw=1.2, r=0.06)
            ax1.text(2.39 + start * 0.85, yy + 0.28, 'NOP', ha='center', va='center', fontsize=7.6, fontweight='bold', color=RED)
        else:
            for si, (st, fc, ec) in enumerate(stages):
                xx = 2.0 + (start + si) * 0.85
                box(ax1, xx, yy, 0.78, 0.56, fc, ec, lw=1.3, r=0.06)
                ax1.text(xx + 0.39, yy + 0.28, st, ha='center', va='center', fontsize=8.0, fontweight='bold', color=ec)
    # Arrow from WB of ADD sum to ID/EX of ADD total
    arrow(ax1, 2.39 + 3 * 0.85, 2.65, 2.39 + 4 * 0.85, 2.65 - 3 * 0.82 + 0.56, RED, lw=1.6, rad=-0.2)

    # Bottom: WITH forwarding (0 No-op!)
    ax2.set_xlim(-0.2, 10.6); ax2.set_ylim(-0.5, 3.6); ax2.axis('off')
    ax2.text(0.0, 3.15, 'B. CÓ Data-Forwarding (F1 nối thẳng đầu ra EX → đầu vào EX) → 0 No-op!  (chỉ 5 chu kỳ: t0..t4)',
             fontsize=9.6, fontweight='bold', color=GREEN)
    for t in range(9):
        ax2.text(2.4 + t * 0.85, 2.6, f't{t}', ha='center', fontsize=8.0, fontweight='bold', color=SLATE)

    prog_fw = [
        ('ADD sum, a, b', 0),
        ('ADD total, sum, c', 1),
    ]
    for ri, (lbl, start) in enumerate(prog_fw):
        yy = 1.65 - ri * 0.92
        ax2.text(0.05, yy + 0.30, lbl, ha='left', va='center', fontsize=8.4, fontweight='bold', color=DARK)
        for si, (st, fc, ec) in enumerate(stages):
            xx = 2.0 + (start + si) * 0.85
            box(ax2, xx, yy, 0.78, 0.56, fc, ec, lw=1.3, r=0.06)
            ax2.text(xx + 0.39, yy + 0.28, st, ha='center', va='center', fontsize=8.0, fontweight='bold', color=ec)

    # Forwarding arrow from EX of L1 (t2) to EX of L2 (t3)
    arrow(ax2, 2.39 + 2 * 0.85, 1.65, 2.39 + 3 * 0.85, 1.65 - 0.92 + 0.56, GREEN, lw=2.3, rad=-0.2)
    ax2.text(6.48, 1.38, 'Đường bypass F1!\n(đưa "sum" thẳng\nkhỏi chờ WB)',
             fontsize=7.9, fontweight='bold', color=GREEN, va='center',
             bbox=dict(boxstyle='round,pad=0.25', fc=GREEN_BG, ec=GREEN, lw=1.1))

    ax2.text(5.2, -0.1, 'Kết luận: cùng 2 lệnh ADD, có Forwarding rút từ 7 chu kỳ (t0..t6) xuống 5 chu kỳ (t0..t4)!',
             ha='center', fontsize=8.4, fontweight='bold', color=BLUE,
             bbox=dict(boxstyle='round,pad=0.25', fc=BLUE_BG, ec=BLUE, lw=1.0))

    plt.tight_layout(rect=[0, 0, 1, 0.92])
    out_path = os.path.join(OUT, 'capstone_c04_pipeline_trace.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


if __name__ == '__main__':
    make_ch1_capstone()
    make_ch2_capstone()
    make_ch3_capstone()
    make_ch4_capstone()

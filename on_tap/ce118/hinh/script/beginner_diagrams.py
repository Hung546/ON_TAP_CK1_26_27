"""Generate 5 beginner-friendly, zero-jargon visual diagrams for CE118."""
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


def box(ax, x, y, w, h, fc, ec, lw=1.6, r=0.14):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0.04,rounding_size={r}',
                       facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2)
    ax.add_patch(p)
    return p


def arrow(ax, x1, y1, x2, y2, color=DARK, lw=1.7, rad=0.0, ls='-'):
    a = FancyArrowPatch((x1, y1), (x2, y2),
                        connectionstyle=f'arc3,rad={rad}',
                        arrowstyle='-|>,head_length=6.5,head_width=4',
                        color=color, linewidth=lw, linestyle=ls, zorder=3)
    ax.add_patch(a)
    return a


def make_fsm_notations():
    """Decode ALL common FSM notations side by side using 1 super simple example: Đèn bật/tắt bằng nút bấm."""
    fig = plt.figure(figsize=(13.2, 8.2), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Cách đọc MỌI kiểu viết FSM (cùng 1 ví dụ dễ hiểu: Bấm nút để BẬT / TẮT đèn)',
                 fontsize=13.5, fontweight='bold', color=DARK, y=0.975)

    # ── Panel 1 (Top-left): MOORE ─────────────────────────────────────────────
    ax1 = fig.add_axes([0.03, 0.51, 0.455, 0.40])
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.2)
    ax1.axis('off')
    box(ax1, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', BLUE, lw=1.8, r=0.2)
    ax1.text(0.45, 5.55, '1. Kiểu MOORE — Ngõ ra nằm TRONG vòng tròn',
             fontsize=10.2, fontweight='bold', color=BLUE)
    ax1.text(0.45, 5.05, 'Mẹo nhớ: "Đứng ở phòng nào thì bật đèn của phòng đó"  (h: S → O)',
             fontsize=8.2, color=SLATE)

    # States
    c0 = Circle((2.5, 2.7), 1.05, fc=BLUE_BG, ec=BLUE, lw=2.2, zorder=3)
    c1 = Circle((7.4, 2.7), 1.05, fc=ORANGE_BG, ec=ORANGE, lw=2.2, zorder=3)
    ax1.add_patch(c0); ax1.add_patch(c1)
    ax1.text(2.5, 3.03, 'TẮT (S0)', ha='center', va='center', fontsize=9.3, fontweight='bold', color=DARK, zorder=4)
    ax1.plot([1.65, 3.35], [2.72, 2.72], color=BLUE, lw=1.1, zorder=4)
    ax1.text(2.5, 2.32, 'Đèn = 0', ha='center', va='center', fontsize=8.8, color=BLUE, fontweight='bold', zorder=4)

    ax1.text(7.4, 3.03, 'BẬT (S1)', ha='center', va='center', fontsize=9.3, fontweight='bold', color=DARK, zorder=4)
    ax1.plot([6.55, 8.25], [2.72, 2.72], color=ORANGE, lw=1.1, zorder=4)
    ax1.text(7.4, 2.32, 'Đèn = 1', ha='center', va='center', fontsize=8.8, color=ORANGE, fontweight='bold', zorder=4)

    # Arrows between S0 and S1
    arrow(ax1, 3.55, 3.12, 6.35, 3.12, color=DARK, rad=-0.22)
    ax1.text(4.95, 3.92, 'Bấm = 1', ha='center', fontsize=8.6, fontweight='bold', color=GREEN,
             bbox=dict(boxstyle='round,pad=0.18', fc=GREEN_BG, ec=GREEN, lw=0.9))
    arrow(ax1, 6.35, 2.28, 3.55, 2.28, color=DARK, rad=-0.22)
    ax1.text(4.95, 1.48, 'Bấm = 1', ha='center', fontsize=8.6, fontweight='bold', color=GREEN,
             bbox=dict(boxstyle='round,pad=0.18', fc=GREEN_BG, ec=GREEN, lw=0.9))

    # Clean outside self-loops
    arrow(ax1, 1.75, 3.45, 1.75, 1.95, color=SLATE, lw=1.5, rad=0.85)
    ax1.text(0.82, 2.7, 'Bấm=0\n(ở yên)', ha='center', va='center', fontsize=7.5, color=SLATE)
    arrow(ax1, 8.15, 1.95, 8.15, 3.45, color=SLATE, lw=1.5, rad=0.85)
    ax1.text(9.08, 2.7, 'Bấm=0\n(ở yên)', ha='center', va='center', fontsize=7.5, color=SLATE)

    # Meaning strip
    box(ax1, 0.45, 0.3, 9.1, 0.72, '#EFF6FF', '#93C5FD', lw=1.0, r=0.1)
    ax1.text(5.0, 0.66, 'Cách đọc trong slide:   S0 (00) / Y=0   nghĩa là   Tên S0 (mã 00)  |  Ngõ ra Y=0',
             ha='center', va='center', fontsize=8.1, color=DARK, fontweight='bold')

    # ── Panel 2 (Top-right): MEALY ────────────────────────────────────────────
    ax2 = fig.add_axes([0.515, 0.51, 0.455, 0.40])
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis('off')
    box(ax2, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', RED, lw=1.8, r=0.2)
    ax2.text(0.45, 5.55, '2. Kiểu MEALY — Ngõ ra nằm TRÊN mũi tên',
             fontsize=10.2, fontweight='bold', color=RED)
    ax2.text(0.45, 5.05, 'Mẹo nhớ: "Đứng ở phòng đó VÀ bấm nút gì thì ra kết quả đó"  (h: S×I → O)',
             fontsize=8.2, color=SLATE)

    c0 = Circle((2.5, 2.7), 1.0, fc=PURPLE_BG, ec=PURPLE, lw=2.2, zorder=3)
    c1 = Circle((7.4, 2.7), 1.0, fc=PURPLE_BG, ec=PURPLE, lw=2.2, zorder=3)
    ax2.add_patch(c0); ax2.add_patch(c1)
    ax2.text(2.5, 2.83, 'TẮT (S0)', ha='center', va='center', fontsize=9.3, fontweight='bold', color=DARK, zorder=4)
    ax2.text(2.5, 2.38, 'mã (0)', ha='center', va='center', fontsize=8.0, color=PURPLE, zorder=4)
    ax2.text(7.4, 2.83, 'BẬT (S1)', ha='center', va='center', fontsize=9.3, fontweight='bold', color=DARK, zorder=4)
    ax2.text(7.4, 2.38, 'mã (1)', ha='center', va='center', fontsize=8.0, color=PURPLE, zorder=4)

    arrow(ax2, 3.5, 3.12, 6.4, 3.12, color=RED, lw=1.9, rad=-0.22)
    ax2.text(4.95, 3.92, 'Bấm=1 / Đèn=1', ha='center', fontsize=8.5, fontweight='bold', color=RED,
             bbox=dict(boxstyle='round,pad=0.18', fc=RED_BG, ec=RED, lw=0.9))
    arrow(ax2, 6.4, 2.28, 3.5, 2.28, color=DARK, lw=1.7, rad=-0.22)
    ax2.text(4.95, 1.48, 'Bấm=1 / Đèn=0', ha='center', fontsize=8.5, fontweight='bold', color=DARK,
             bbox=dict(boxstyle='round,pad=0.18', fc='#E2E8F0', ec=SLATE, lw=0.9))

    arrow(ax2, 1.75, 3.40, 1.75, 2.00, color=SLATE, lw=1.5, rad=0.85)
    ax2.text(0.84, 2.7, '0 / 0\n(giữ tắt)', ha='center', va='center', fontsize=7.6, color=SLATE)
    arrow(ax2, 8.15, 2.00, 8.15, 3.40, color=SLATE, lw=1.5, rad=0.85)
    ax2.text(9.06, 2.7, '0 / 1\n(giữ bật)', ha='center', va='center', fontsize=7.6, color=SLATE)

    box(ax2, 0.45, 0.3, 9.1, 0.72, '#FEF2F2', '#FCA5A5', lw=1.0, r=0.1)
    ax2.text(5.0, 0.66, 'Nhãn   1 / 0   trên mũi tên LUÔN đọc là:   [Đầu vào = 1]  /  [Ngõ ra = 0]',
             ha='center', va='center', fontsize=8.2, color=DARK, fontweight='bold')

    # ── Panel 3 (Bottom-left): STATE TABLE ────────────────────────────────────
    ax3 = fig.add_axes([0.03, 0.04, 0.455, 0.42])
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 6.4)
    ax3.axis('off')
    box(ax3, 0.1, 0.1, 9.8, 6.2, '#F8FAFC', GREEN, lw=1.8, r=0.2)
    ax3.text(0.45, 5.75, '3. Kiểu BẢNG trạng thái (viết gọn của hình tròn + mũi tên)',
             fontsize=10.1, fontweight='bold', color=GREEN)
    ax3.text(0.45, 5.25, 'Cùng 1 ý nghĩa! Hàng = đang ở đâu | Cột = đầu vào gì | Ô = tới đâu / ra gì',
             fontsize=7.9, color=SLATE)

    # Table grid
    headers = ['Đang ở\n(Hiện tại)', 'Nếu đầu vào = 0\n(Nhảy tới / Ra)', 'Nếu đầu vào = 1\n(Nhảy tới / Ra)']
    col_x = [0.55, 3.35, 6.55]
    col_w = [2.65, 3.05, 2.9]
    for i, h in enumerate(headers):
        box(ax3, col_x[i], 3.85, col_w[i], 0.95, GREEN_BG, GREEN, lw=1.2, r=0.06)
        ax3.text(col_x[i] + col_w[i]/2, 4.32, h, ha='center', va='center',
                 fontsize=8.2, fontweight='bold', color=DARK)

    rows = [
        ('S0 (Đang TẮT)', 'S0 / 0   (vẫn tắt)', 'S1 / 1   (bật đèn!)'),
        ('S1 (Đang BẬT)', 'S1 / 1   (vẫn bật)', 'S0 / 0   (tắt đèn!)'),
    ]
    for ri, r in enumerate(rows):
        ry = 2.65 - ri * 1.15
        for ci, val in enumerate(r):
            fc = '#FFFFFF' if ri == 0 else '#F1F5F9'
            if ri == 0 and ci == 2:
                fc = ORANGE_BG
            box(ax3, col_x[ci], ry, col_w[ci], 0.95, fc, '#CBD5E1', lw=1.0, r=0.06)
            ax3.text(col_x[ci] + col_w[ci]/2, ry + 0.47, val, ha='center', va='center',
                     fontsize=8.2, fontweight='bold' if ci == 0 else 'normal', color=DARK)

    box(ax3, 0.55, 0.35, 8.9, 0.92, '#ECFDF5', '#86EFAC', lw=1.0, r=0.1)
    ax3.text(5.0, 0.92, 'Khi thấy ô ghi   u1 / 0   dưới cột   CD = 10   nghĩa là:',
             ha='center', va='center', fontsize=8.0, color=DARK, fontweight='bold')
    ax3.text(5.0, 0.56, 'Nếu đầu vào C=1, D=0 → nhịp sau nhảy sang trạng thái u1 và xuất ngõ ra Y=0',
             ha='center', va='center', fontsize=7.9, color=GREEN, fontweight='bold')

    # ── Panel 4 (Bottom-right): SHORTHAND DECODER ─────────────────────────────
    ax4 = fig.add_axes([0.515, 0.04, 0.455, 0.42])
    ax4.set_xlim(0, 10)
    ax4.set_ylim(0, 6.4)
    ax4.axis('off')
    box(ax4, 0.1, 0.1, 9.8, 6.2, '#F8FAFC', PURPLE, lw=1.8, r=0.2)
    ax4.text(0.45, 5.75, '4. Từ điển "giải mã" các ký hiệu viết tắt trong slide',
             fontsize=10.1, fontweight='bold', color=PURPLE)

    items = [
        ('⟨S, I, O, f, h⟩', '5 phần tử của FSM: Trạng thái (S), Đầu vào (I),\nNgõ ra (O), luật nhảy (f) và luật xuất (h).'),
        ('Q  và  Q+ (Q_next)', 'Q là trạng thái HIỆN TẠI (đang lưu trong FF);\nQ+ là trạng thái KẾ TIẾP sau cạnh CLK.'),
        ("X  (don't care)", '"Bằng 0 hay 1 đều ĐƯỢC" — vd CD = 0X gồm\ncả 00 lẫn 01; trên K-map giúp gom nhóm to hơn.'),
        ("Dấu phẩy trên  C'", "Phủ định (NOT): C = 1 → C' = 0; C = 0 → C' = 1\n(cách viết gọn thay cho gạch ngang trên đầu)."),
        ('Q1Q0 = 01', 'Mã nhị phân của 1 trạng thái (cần 2 Flip-Flop\nQ1 và Q0 để ghi nhớ trạng thái đó).'),
        ('0 / 1  trên mũi tên', 'Luôn theo thứ tự:  [điều kiện đầu vào] / [ngõ ra]\n(thấy dạng này trên mũi tên là biết kiểu Mealy!).'),
    ]
    for i, (sym, desc) in enumerate(items):
        yy = 4.62 - i * 0.80
        box(ax4, 0.42, yy, 2.75, 0.64, PURPLE_BG, PURPLE, lw=1.0, r=0.08)
        ax4.text(1.795, yy + 0.32, sym, ha='center', va='center', fontsize=7.9, fontweight='bold', color=PURPLE)
        ax4.text(3.40, yy + 0.32, desc, ha='left', va='center', fontsize=7.55, color=DARK, linespacing=1.28)

    out_path = os.path.join(OUT, 'beginner_c01_fsm_notations.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


def make_latch_vs_ff():
    """Beginner analogy: Latch (open window) vs Flip-Flop (camera shutter) + t_su & t_h."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 5.2), dpi=160, gridspec_kw={'width_ratios': [1.02, 1.15]})
    fig.patch.set_facecolor('white')
    fig.suptitle('Hiểu Latch, Flip-Flop, t_su và t_h trong 10 giây (ví dụ đời thường)',
                 fontsize=12.5, fontweight='bold', color=DARK, y=0.98)

    # Left: Analogy boxes
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.6)
    ax1.axis('off')
    box(ax1, 0.1, 3.55, 9.8, 2.85, ORANGE_BG, ORANGE, lw=1.8, r=0.2)
    ax1.text(0.48, 5.88, 'LATCH = Cửa sổ MỞ SUỐT lúc CLK = 1', fontsize=9.8, fontweight='bold', color=ORANGE, va='center')
    ax1.text(0.48, 4.95, '• Khi CLK = 1: bên ngoài (D) thay đổi kiểu gì,\n  bên trong (Q) đổi Y CHANG theo ngay lập tức.', fontsize=8.4, color=DARK, va='center', linespacing=1.35)
    ax1.text(0.48, 3.98, '⚠ Rủi ro: nếu D bị nhiễu lúc CLK = 1 → lưu sai!', fontsize=8.3, fontweight='bold', color=RED, va='center')

    box(ax1, 0.1, 0.25, 9.8, 2.85, BLUE_BG, BLUE, lw=1.8, r=0.2)
    ax1.text(0.48, 2.58, 'FLIP-FLOP = Chụp ảnh đúng 1 khoảnh khắc (↑)', fontsize=9.8, fontweight='bold', color=BLUE, va='center')
    ax1.text(0.48, 1.65, '• Chỉ chép giá trị D đúng lúc CLK nhảy 0 → 1.\n• Lúc khác, D rung lắc kệ nó — Q KHÔNG đổi!', fontsize=8.4, color=DARK, va='center', linespacing=1.35)
    ax1.text(0.48, 0.68, '✔ An toàn: dùng rộng rãi trong mọi CPU!', fontsize=8.3, fontweight='bold', color=GREEN, va='center')

    # Right: t_su and t_h as camera photo pose
    t = np.linspace(0, 10, 500)
    clk = np.where(t >= 5.0, 1.0, 0.0)
    ax2.step(t, clk * 0.9 + 0.15, where='post', color=DARK, lw=2.3, label='CLK (bấm chụp ở t = 5)')
    ax2.axvspan(3.2, 5.0, color=GREEN_BG, alpha=0.9, label='t_su: đứng yên TRƯỚC khi chụp')
    ax2.axvspan(5.0, 6.4, color=RED_BG, alpha=0.9, label='t_h: giữ yên SAU khi chụp')
    ax2.axvline(5.0, color=BLUE, ls='--', lw=2.0)

    # Data line stable during [3.2, 6.4], changing outside
    tx = [0, 1.5, 2.2, 3.2, 6.4, 7.2, 8.2, 10]
    ty = [1.8, 2.5, 1.8, 2.5, 2.5, 1.8, 2.5, 2.5]
    ax2.plot(tx, ty, color=PURPLE, lw=2.5, label='Dữ liệu D ("người tạo dáng")')

    ax2.text(4.1, 2.82, 't_su\n(setup)', ha='center', va='bottom', fontsize=8.6, fontweight='bold', color=GREEN)
    ax2.text(5.7, 2.82, 't_h\n(hold)', ha='center', va='bottom', fontsize=8.6, fontweight='bold', color=RED)
    ax2.annotate('Khoảnh khắc\nbấm máy ↑', xy=(5.0, 1.05), xytext=(5.55, 0.45),
                 fontsize=8.2, fontweight='bold', color=BLUE,
                 arrowprops=dict(arrowstyle='->', color=BLUE, lw=1.5))

    ax2.set_ylim(-0.05, 3.85)
    ax2.set_xlim(0, 10)
    ax2.set_yticks([])
    ax2.set_xlabel('Thời gian →', fontsize=9.2, fontweight='bold', color=DARK)
    ax2.set_title('Vì sao cần t_su và t_h? (Tránh ảnh bị nhòe!)', fontsize=10.4, fontweight='bold', color=DARK)
    ax2.legend(loc='upper center', bbox_to_anchor=(0.5, -0.22), ncol=2, fontsize=7.8, framealpha=0.95)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.spines['left'].set_visible(False)

    plt.tight_layout(rect=[0, 0.09, 1, 0.92])
    out_path = os.path.join(OUT, 'beginner_c01_latch_vs_ff.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


def make_memory_stack_fifo():
    """Everyday analogies for Register, RAM, Stack (LIFO), FIFO Queue."""
    fig, axes = plt.subplots(1, 4, figsize=(13.2, 4.1), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Hiểu 4 loại bộ nhớ Chương 2 bằng đồ vật đời thường',
                 fontsize=12.8, fontweight='bold', color=DARK, y=0.97)

    specs = [
        ('1. Register\n(Thanh ghi)', BLUE, BLUE_BG, '1 chiếc hộp duy nhất',
         ['Chỉ cất 1 con số\n(vd 8 bit hoặc 32 bit)', 'Mở nắp ghi mới mỗi\nkhi có cạnh CLK']),
        ('2. RAM\n(Bộ nhớ có địa chỉ)', GREEN, GREEN_BG, 'Dãy tủ có số phòng',
         ['Muốn lấy tủ nào thì\ngửi "Địa chỉ" tủ đó', 'Mở rộng rộng = ghép\nngang | dài = Decoder']),
        ('3. Stack (LIFO)\n(Ngăn xếp)', ORANGE, ORANGE_BG, 'Chồng đĩa ăn cơm',
         ['Đĩa đặt SAU cùng\nsẽ được lấy RA trước', 'Chỉ cần 1 con trỏ\nTop (đỉnh chồng)']),
        ('4. FIFO Queue\n(Hàng đợi)', PURPLE, PURPLE_BG, 'Xếp hàng mua nước',
         ['Ai vào TRƯỚC sẽ\nđược phục vụ TRƯỚC', 'Cần 2 con trỏ:\nFront (ra) & Back (vào)']),
    ]

    for idx, (ax, (title, col, bg, analog, bullets)) in enumerate(zip(axes, specs)):
        ax.set_xlim(0, 4)
        ax.set_ylim(0, 5.2)
        ax.axis('off')
        box(ax, 0.1, 0.1, 3.8, 4.9, '#F8FAFC', col, lw=1.8, r=0.18)
        ax.text(2.0, 4.5, title, ha='center', va='center', fontsize=9.8, fontweight='bold', color=col)
        ax.text(2.0, 3.75, analog, ha='center', va='center', fontsize=8.1, color=DARK,
                bbox=dict(boxstyle='round,pad=0.22', fc=bg, ec=col, lw=1.0))

        # Mini icon
        if idx == 0:
            box(ax, 1.0, 2.15, 2.0, 0.95, bg, col, lw=1.6, r=0.1)
            ax.text(2.0, 2.62, '1 0 1 1', ha='center', va='center', fontsize=10.5, fontweight='bold', color=DARK)
        elif idx == 1:
            for r in range(3):
                yy = 2.85 - r * 0.45
                box(ax, 1.05, yy, 1.9, 0.36, bg, col, lw=1.0, r=0.04)
                ax.text(0.88, yy + 0.18, f'#{r}', ha='right', va='center', fontsize=7.6, fontweight='bold', color=SLATE)
                ax.text(2.0, yy + 0.18, f'data {r}', ha='center', va='center', fontsize=7.5, color=DARK)
        elif idx == 2:
            for r, lbl in enumerate(['1 (cũ)', '2', '3 (mới → ra!)']):
                yy = 1.95 + r * 0.43
                fc = '#FED7AA' if r == 2 else bg
                box(ax, 0.85, yy, 2.3, 0.35, fc, col, lw=1.1, r=0.05)
                ax.text(2.0, yy + 0.175, lbl, ha='center', va='center', fontsize=7.5, fontweight='bold' if r == 2 else 'normal', color=DARK)
        else:
            for c, lbl in enumerate(['A', 'B', 'C']):
                xx = 0.68 + c * 0.9
                box(ax, xx, 2.3, 0.78, 0.65, bg, col, lw=1.1, r=0.06)
                ax.text(xx + 0.39, 2.625, lbl, ha='center', va='center', fontsize=9.0, fontweight='bold', color=DARK)
            ax.text(1.07, 2.02, '← Ra (Front)', ha='center', fontsize=7.0, fontweight='bold', color=PURPLE)
            ax.text(2.90, 3.16, 'Vào (Back) ←', ha='center', fontsize=7.0, fontweight='bold', color=PURPLE)

        y_txt = 1.32
        for b in bullets:
            ax.text(2.0, y_txt, '• ' + b, ha='center', va='center', fontsize=7.5, color=DARK)
            y_txt -= 0.72

    plt.tight_layout(rect=[0, 0, 1, 0.91])
    out_path = os.path.join(OUT, 'beginner_c02_memory_stack_fifo.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


def make_asm_and_left_edge():
    """Beginner guide to 3 ASM shapes + classroom booking analogy for Left-Edge register sharing."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.5), dpi=160, gridspec_kw={'width_ratios': [1.0, 1.18]})
    fig.patch.set_facecolor('white')
    fig.suptitle('Hiểu biểu đồ ASM & thuật toán Left-Edge (Chương 3) trong 15 giây',
                 fontsize=12.5, fontweight='bold', color=DARK, y=0.98)

    # Left: 3 ASM shapes
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.2)
    ax1.axis('off')
    box(ax1, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', BLUE, lw=1.6, r=0.2)
    ax1.text(5.0, 5.65, 'A. 3 hình duy nhất của biểu đồ ASM (như lưu đồ code)',
             ha='center', fontsize=9.8, fontweight='bold', color=BLUE)

    # State box
    box(ax1, 0.55, 3.85, 2.5, 1.1, BLUE_BG, BLUE, lw=1.8, r=0.05)
    ax1.text(1.8, 4.4, 'x = x + 1', ha='center', va='center', fontsize=8.8, fontweight='bold', color=DARK)
    ax1.text(3.45, 4.4, '1. State Box (Hình chữ nhật)\n= 1 trạng thái (chạy trong đúng 1 nhịp CLK)',
             ha='left', va='center', fontsize=8.1, color=DARK)

    # Decision box
    diamond = Polygon([(1.8, 3.35), (3.05, 2.75), (1.8, 2.15), (0.55, 2.75)],
                      closed=True, fc=ORANGE_BG, ec=ORANGE, lw=1.8, zorder=3)
    ax1.add_patch(diamond)
    ax1.text(1.8, 2.75, 'a > 0 ?', ha='center', va='center', fontsize=8.5, fontweight='bold', color=DARK, zorder=4)
    ax1.text(3.45, 2.75, '2. Decision Box (Hình thoi)\n= Câu hỏi Đúng/Sai để chọn nhánh rẽ',
             ha='left', va='center', fontsize=8.1, color=DARK)

    # Conditional output box
    box(ax1, 0.55, 0.55, 2.5, 1.05, GREEN_BG, GREEN, lw=1.8, r=0.45)
    ax1.text(1.8, 1.07, 'Báo ĐÈN=1', ha='center', va='center', fontsize=8.4, fontweight='bold', color=DARK)
    ax1.text(3.45, 1.07, '3. Conditional Output (Hình bo tròn)\n= Hành động Mealy (chỉ làm khi rẽ vào nhánh này)',
             ha='left', va='center', fontsize=8.1, color=DARK)

    # Right: Left-edge as booking meeting rooms
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis('off')
    box(ax2, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', GREEN, lw=1.6, r=0.2)
    ax2.text(5.0, 5.65, 'B. Chia sẻ thanh ghi (Left-Edge) = "Xếp lịch mượn phòng học"',
             ha='center', fontsize=9.8, fontweight='bold', color=GREEN)
    ax2.text(5.0, 5.15, 'Mỗi biến cần 1 phòng (thanh ghi) suốt thời gian nó còn "sống". Không trùng giờ → dùng CHUNG!',
             ha='center', fontsize=7.8, color=SLATE)

    # Timeline header
    for s in range(1, 7):
        xx = 1.6 + (s - 1) * 1.25
        ax2.text(xx + 0.62, 4.58, f's{s}', ha='center', va='center', fontsize=8.5, fontweight='bold', color=DARK)
        ax2.plot([xx, xx], [1.15, 4.35], color='#CBD5E1', ls=':', lw=1.0)
    ax2.plot([1.6 + 6 * 1.25, 1.6 + 6 * 1.25], [1.15, 4.35], color='#CBD5E1', ls=':', lw=1.0)

    # Room 1
    ax2.text(0.45, 3.65, 'Thanh ghi\nR1', ha='left', va='center', fontsize=8.3, fontweight='bold', color=BLUE)
    box(ax2, 1.6 + 0.05, 3.3, 2 * 1.25 - 0.1, 0.72, BLUE_BG, BLUE, lw=1.4, r=0.08)
    ax2.text(1.6 + 1.25, 3.66, 'Biến a (s1–s2)', ha='center', va='center', fontsize=8.0, fontweight='bold', color=DARK)
    box(ax2, 1.6 + 2 * 1.25 + 0.05, 3.3, 2 * 1.25 - 0.1, 0.72, '#BFDBFE', BLUE, lw=1.4, r=0.08)
    ax2.text(1.6 + 3 * 1.25, 3.66, 'Biến c (s3–s4)', ha='center', va='center', fontsize=8.0, fontweight='bold', color=DARK)
    box(ax2, 1.6 + 4 * 1.25 + 0.05, 3.3, 2 * 1.25 - 0.1, 0.72, '#93C5FD', BLUE, lw=1.4, r=0.08)
    ax2.text(1.6 + 5 * 1.25, 3.66, 'Biến d (s5–s6)', ha='center', va='center', fontsize=8.0, fontweight='bold', color=DARK)

    # Room 2
    ax2.text(0.45, 2.35, 'Thanh ghi\nR2', ha='left', va='center', fontsize=8.3, fontweight='bold', color=ORANGE)
    box(ax2, 1.6 + 1 * 1.25 + 0.05, 2.0, 3 * 1.25 - 0.1, 0.72, ORANGE_BG, ORANGE, lw=1.4, r=0.08)
    ax2.text(1.6 + 2.5 * 1.25, 2.36, 'Biến b (s2–s4) — trùng với a, c!', ha='center', va='center', fontsize=7.9, fontweight='bold', color=DARK)

    box(ax2, 0.45, 0.35, 9.1, 0.9, GREEN_BG, GREEN, lw=1.1, r=0.1)
    ax2.text(5.0, 0.80, '4 biến (a, b, c, d) nhưng chỉ cần TỐI ĐA 2 thanh ghi R1, R2 vì tại mỗi nhịp\nnhiều nhất chỉ có 2 biến cùng sống!  (Tiết kiệm 50% phần cứng!)',
             ha='center', va='center', fontsize=7.9, fontweight='bold', color=DARK)

    plt.tight_layout(rect=[0, 0, 1, 0.92])
    out_path = os.path.join(OUT, 'beginner_c03_asm_left_edge.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


def make_pipeline_and_addressing():
    """Beginner guide to 4-stage RISC pipeline + 6 addressing modes."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 4.6), dpi=160, gridspec_kw={'width_ratios': [1.0, 1.15]})
    fig.patch.set_facecolor('white')
    fig.suptitle('Hiểu Pipeline 4 tầng & 6 chế độ định địa chỉ (Chương 4) cho người mới',
                 fontsize=12.5, fontweight='bold', color=DARK, y=0.98)

    # Left: 4-stage bakery/pipeline
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.2)
    ax1.axis('off')
    box(ax1, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', BLUE, lw=1.6, r=0.2)
    ax1.text(5.0, 5.65, 'A. Pipeline 4 tầng = "Dây chuyền làm 4 bước liên tiếp"',
             ha='center', fontsize=9.8, fontweight='bold', color=BLUE)
    ax1.text(5.0, 5.15, 'Lệnh 1 vào bếp trước; vừa xong bước 1 là Lệnh 2 vào ngay bước 1!',
             ha='center', fontsize=7.9, color=SLATE)

    stages = [('IF', 'Lấy lệnh', BLUE, BLUE_BG), ('ID', 'Giải mã', GREEN, GREEN_BG),
              ('EX', 'Tính toán', ORANGE, ORANGE_BG), ('WB', 'Ghi kết quả', PURPLE, PURPLE_BG)]
    for c in range(1, 7):
        ax1.text(1.75 + (c - 1) * 1.25, 4.55, f't{c}', ha='center', fontsize=8.3, fontweight='bold', color=SLATE)

    for r in range(3):
        yy = 3.6 - r * 0.92
        ax1.text(0.42, yy + 0.3, f'Lệnh {r+1}', ha='left', va='center', fontsize=8.3, fontweight='bold', color=DARK)
        for si, (code, _, col, bg) in enumerate(stages):
            xx = 1.25 + (r + si) * 1.25
            box(ax1, xx, yy, 1.08, 0.62, bg, col, lw=1.3, r=0.07)
            ax1.text(xx + 0.54, yy + 0.31, code, ha='center', va='center', fontsize=8.0, fontweight='bold', color=col)

    box(ax1, 0.45, 0.35, 9.1, 1.15, '#EFF6FF', '#93C5FD', lw=1.1, r=0.1)
    ax1.text(5.0, 1.10, '• Làm lần lượt (không pipeline): 3 lệnh × 4 bước = 12 nhịp  (n lệnh → 4n nhịp)',
             ha='center', fontsize=7.9, color=DARK)
    ax1.text(5.0, 0.65, '• Làm dây chuyền (pipeline): 3 lệnh chỉ mất 6 nhịp!  (n lệnh → n + 3 nhịp)',
             ha='center', fontsize=8.0, fontweight='bold', color=BLUE)

    # Right: 6 addressing modes as finding a number/room
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis('off')
    box(ax2, 0.1, 0.1, 9.8, 6.0, '#F8FAFC', PURPLE, lw=1.6, r=0.2)
    ax2.text(5.0, 5.65, 'B. 6 chế độ định địa chỉ = "6 cách chỉ chỗ cất dữ liệu"',
             ha='center', fontsize=9.8, fontweight='bold', color=PURPLE)

    modes = [
        ('Implied', 'Không cần ghi chỗ — máy tự hiểu sẵn (vd xóa ACC).'),
        ('Immediate', 'Đưa thẳng CON SỐ vào lệnh (vd: "cộng thêm 5").'),
        ('Direct', 'Đưa SỐ PHÒNG trực tiếp — vào đó lấy đồ (Mem[Addr]).'),
        ('Indirect', 'Đưa số phòng chứa "TỜ GIẤY" ghi số phòng thật! (2 lần đọc)'),
        ('Relative', 'Từ chỗ đang đứng (PC) bước tiến/lùi k ô (hay dùng rẽ nhánh).'),
        ('Indexed', 'Lấy từ đầu dãy (Base) + ô thứ i (Index) — dùng duyệt mảng!'),
    ]
    for i, (m, d) in enumerate(modes):
        yy = 4.60 - i * 0.78
        box(ax2, 0.42, yy, 2.05, 0.58, PURPLE_BG, PURPLE, lw=1.0, r=0.08)
        ax2.text(1.445, yy + 0.29, m, ha='center', va='center', fontsize=8.3, fontweight='bold', color=PURPLE)
        ax2.text(2.68, yy + 0.29, d, ha='left', va='center', fontsize=7.8, color=DARK)

    plt.tight_layout(rect=[0, 0, 1, 0.92])
    out_path = os.path.join(OUT, 'beginner_c04_pipeline_addressing.png')
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


if __name__ == '__main__':
    make_fsm_notations()
    make_latch_vs_ff()
    make_memory_stack_fifo()
    make_asm_and_left_edge()
    make_pipeline_and_addressing()

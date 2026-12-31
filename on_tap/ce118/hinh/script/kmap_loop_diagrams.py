"""Generate color-coded looped K-map diagrams (matching user's reference style with colored formula terms)."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.makedirs(OUT, exist_ok=True)
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

DARK = '#0F172A'
SLATE = '#64748B'
GREEN = '#16A34A'
RED = '#DC2626'
BLUE = '#2563EB'
PURPLE = '#7C3AED'
ORANGE = '#EA580C'
TEAL = '#0D9488'


def draw_colored_formula(ax, cx, y, lhs, terms, fontsize=8.8):
    """Draw `lhs = term1 + term2 + ...` using exact text-bbox positioning (zero collisions)."""
    parts = [(lhs + ' = ', DARK)]
    for i, (t, c) in enumerate(terms):
        if i > 0:
            parts.append((' + ', DARK))
        parts.append((t, c))
    # Use axes transform + renderer after temporary placement to center & space cleanly
    fig = ax.figure
    objs = []
    for txt, col in parts:
        objs.append(ax.text(0, y, txt, ha='left', va='center', fontsize=fontsize, fontweight='bold', color=col))
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    inv = ax.transData.inverted()
    widths = []
    for o in objs:
        bb = o.get_window_extent(renderer=renderer)
        p0 = inv.transform((bb.x0, bb.y0))
        p1 = inv.transform((bb.x1, bb.y0))
        widths.append(p1[0] - p0[0])
    total = sum(widths)
    x = cx - total / 2.0
    for o, w in zip(objs, widths):
        o.set_position((x, y))
        x += w


def draw_loop(ax, r0, c0, r1, c1, n_rows, color, inset=0.08, lw=2.5, wrap_top_bot=False, wrap_left_right=False):
    """Draw a rounded rectangle loop in grid coords (row 0 = top, col 0 = left)."""
    if wrap_top_bot:
        # Open-bottom bracket at top (row r0) + open-top bracket at bottom (row r1)
        x0, x1 = c0 + inset, c1 + 1 - inset
        # Top half (row r0 = top, y in [n_rows-1, n_rows])
        yt_top = n_rows - inset
        yt_bot = n_rows - 1 + inset
        ax.plot([x0, x0, x1, x1], [yt_top + 0.14, yt_bot, yt_bot, yt_top + 0.14],
                color=color, lw=lw, solid_capstyle='round', zorder=4)
        # Bottom half (row r1 = bottom, y in [0, 1])
        yb_bot = inset
        yb_top = 1 - inset
        ax.plot([x0, x0, x1, x1], [yb_bot - 0.14, yb_top, yb_top, yb_bot - 0.14],
                color=color, lw=lw, solid_capstyle='round', zorder=4)
        return
    if wrap_left_right:
        y0, y1 = n_rows - 1 - r1 + inset, n_rows - r0 - inset
        n_cols = 4
        ax.plot([-0.12, 1 - inset, 1 - inset, -0.12], [y0, y0, y1, y1],
                color=color, lw=lw, solid_capstyle='round', zorder=4)
        ax.plot([n_cols + 0.12, n_cols - 1 + inset, n_cols - 1 + inset, n_cols + 0.12], [y0, y0, y1, y1],
                color=color, lw=lw, solid_capstyle='round', zorder=4)
        return
    x = c0 + inset
    w = (c1 - c0 + 1) - 2 * inset
    y = (n_rows - 1 - r1) + inset
    h = (r1 - r0 + 1) - 2 * inset
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.0,rounding_size=0.14',
                                facecolor=color, alpha=0.08, edgecolor=color, linewidth=lw, zorder=3))
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.0,rounding_size=0.14',
                                facecolor='none', edgecolor=color, linewidth=lw, zorder=4))


def draw_kmap(ax, row_label, col_label, row_codes, col_codes, grid, lhs, terms, loops, formula_fs=8.5):
    nr, nc = len(row_codes), len(col_codes)
    ax.set_xlim(-1.05, nc + 0.35)
    ax.set_ylim(-0.3, nr + 1.35)
    ax.set_aspect('equal')
    ax.axis('off')

    # Formula header (color-matched!)
    draw_colored_formula(ax, nc / 2.0, nr + 0.92, lhs, terms, fontsize=formula_fs)

    # Grid lines
    for r in range(nr + 1):
        ax.plot([0, nc], [r, r], color='#334155', lw=1.2, zorder=1)
    for c in range(nc + 1):
        ax.plot([c, c], [0, nr], color='#334155', lw=1.2, zorder=1)

    # Diagonal corner label
    ax.plot([-0.82, 0], [nr + 0.56, nr], color='#334155', lw=1.0)
    ax.text(-0.10, nr + 0.44, col_label, ha='right', va='bottom', fontsize=6.6, fontweight='bold', color=DARK)
    ax.text(-0.78, nr + 0.05, row_label, ha='left', va='bottom', fontsize=6.6, fontweight='bold', color=DARK)

    # Codes
    for r, rc in enumerate(row_codes):
        ax.text(-0.14, nr - 0.5 - r, rc, ha='right', va='center', fontsize=8.0, fontweight='bold', color=BLUE)
    for c, cc in enumerate(col_codes):
        ax.text(c + 0.5, nr + 0.14, cc, ha='center', va='bottom', fontsize=8.0, fontweight='bold', color=BLUE)

    # Values
    for r in range(nr):
        for c in range(nc):
            v = str(grid[r][c])
            col = SLATE if v == 'X' else (DARK if v == '1' else '#94A3B8')
            wt = 'bold' if v == '1' else 'normal'
            ax.text(c + 0.5, nr - 0.5 - r, v, ha='center', va='center', fontsize=10.5, fontweight=wt, color=col, zorder=2)

    # Loops
    for lp in loops:
        r0, c0, r1, c1, color = lp[:5]
        extra = lp[5] if len(lp) > 5 else {}
        draw_loop(ax, r0, c0, r1, c1, nr, color, **extra)


def make_capstone_c01_all7():
    """All 7 K-maps for CE118 Capstone Problem 1 (D-FF row + JK-FF row)."""
    fig = plt.figure(figsize=(13.0, 6.8), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Bài tổng hợp Chương 1 — Đầy đủ 7 bìa K khoanh màu: so sánh D-FF (3 bìa) vs JK-FF (4 bìa)',
                 fontsize=12.4, fontweight='bold', color=DARK, y=0.97)

    # Top row: D1, D0, Y (centered 3 maps)
    rows = ['00', '01', '11', '10']
    cols = ['0', '1']

    ax_d1 = fig.add_axes([0.10, 0.52, 0.24, 0.39])
    draw_kmap(ax_d1, 'Q1Q0', 'En', rows, cols,
              [['0', '0'], ['0', '1'], ['X', 'X'], ['1', '0']],
              'D1', [('Q0En', GREEN), ("Q1En'", RED)],
              [(1, 1, 2, 1, GREEN, {'inset': 0.08}),
               (2, 0, 3, 0, RED, {'inset': 0.08})], formula_fs=8.8)

    ax_d0 = fig.add_axes([0.38, 0.52, 0.24, 0.39])
    draw_kmap(ax_d0, 'Q1Q0', 'En', rows, cols,
              [['0', '1'], ['1', '0'], ['X', 'X'], ['0', '0']],
              'D0', [("Q0En'", ORANGE), ("Q1'Q0'En", PURPLE)],
              [(1, 0, 2, 0, ORANGE, {'inset': 0.08}),
               (0, 1, 0, 1, PURPLE, {'inset': 0.11})], formula_fs=8.4)

    ax_y = fig.add_axes([0.66, 0.52, 0.24, 0.39])
    draw_kmap(ax_y, 'Q1Q0', 'En', rows, cols,
              [['0', '0'], ['0', '0'], ['X', 'X'], ['0', '1']],
              'Y', [('Q1En', TEAL)],
              [(2, 1, 3, 1, TEAL, {'inset': 0.08})], formula_fs=8.8)

    # Row labels
    fig.text(0.02, 0.72, 'Cách 1:\nD-FF\n(+ Y)', fontsize=9.2, fontweight='bold', color=BLUE, va='center')
    fig.text(0.02, 0.27, 'Cách 2:\nJK-FF\n(gọn hơn!)', fontsize=9.2, fontweight='bold', color=GREEN, va='center')

    # Bottom row: J1, K1, J0, K0
    ax_j1 = fig.add_axes([0.08, 0.06, 0.21, 0.39])
    draw_kmap(ax_j1, 'Q1Q0', 'En', rows, cols,
              [['0', '0'], ['0', '1'], ['X', 'X'], ['X', 'X']],
              'J1', [('Q0En', GREEN)],
              [(1, 1, 2, 1, GREEN, {'inset': 0.08})], formula_fs=8.8)

    ax_k1 = fig.add_axes([0.31, 0.06, 0.21, 0.39])
    draw_kmap(ax_k1, 'Q1Q0', 'En', rows, cols,
              [['X', 'X'], ['X', 'X'], ['X', 'X'], ['0', '1']],
              'K1', [('En', RED)],
              [(0, 1, 3, 1, RED, {'inset': 0.08})], formula_fs=8.8)

    ax_j0 = fig.add_axes([0.54, 0.06, 0.21, 0.39])
    draw_kmap(ax_j0, 'Q1Q0', 'En', rows, cols,
              [['0', '1'], ['X', 'X'], ['X', 'X'], ['0', '0']],
              'J0', [("Q1'En", PURPLE)],
              [(0, 1, 1, 1, PURPLE, {'inset': 0.08})], formula_fs=8.8)

    ax_k0 = fig.add_axes([0.77, 0.06, 0.21, 0.39])
    draw_kmap(ax_k0, 'Q1Q0', 'En', rows, cols,
              [['X', 'X'], ['0', '1'], ['X', 'X'], ['X', 'X']],
              'K0', [('En', ORANGE)],
              [(0, 1, 3, 1, ORANGE, {'inset': 0.08})], formula_fs=8.8)

    out = os.path.join(OUT, 'kmap_capstone_c01_all7.png')
    fig.savefig(out, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out)


def make_gajski_6_7():
    """Gajski 6.7: Characteristic equations of D, T, SR, JK using color-looped K-maps."""
    fig = plt.figure(figsize=(13.2, 4.3), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Gajski 6.7 — Bìa K suy ra phương trình đặc trưng Q+ của cả 4 loại Flip-Flop',
                 fontsize=12.2, fontweight='bold', color=DARK, y=0.97)

    # D-FF (2-var: Q x D)
    ax1 = fig.add_axes([0.03, 0.08, 0.18, 0.74])
    draw_kmap(ax1, 'Q', 'D', ['0', '1'], ['0', '1'],
              [['0', '1'], ['0', '1']],
              'Q+', [('D', BLUE)],
              [(0, 1, 1, 1, BLUE, {'inset': 0.08})], formula_fs=9.0)

    # T-FF (2-var: Q x T)
    ax2 = fig.add_axes([0.23, 0.08, 0.18, 0.74])
    draw_kmap(ax2, 'Q', 'T', ['0', '1'], ['0', '1'],
              [['0', '1'], ['1', '0']],
              'Q+', [("T'Q", GREEN), ("TQ'", RED)],
              [(1, 0, 1, 0, GREEN, {'inset': 0.11}),
               (0, 1, 0, 1, RED, {'inset': 0.11})], formula_fs=8.6)

    # SR-FF (3-var: Q x SR, Gray 00,01,11,10)
    ax3 = fig.add_axes([0.44, 0.08, 0.26, 0.74])
    draw_kmap(ax3, 'Q', 'SR', ['0', '1'], ['00', '01', '11', '10'],
              [['0', '0', 'X', '1'], ['1', '0', 'X', '1']],
              'Q+', [('S', ORANGE), ("R'Q", PURPLE)],
              [(0, 2, 1, 3, ORANGE, {'inset': 0.08}),
               (1, 0, 1, 3, PURPLE, {'inset': 0.14, 'wrap_left_right': True})], formula_fs=8.8)

    # JK-FF (3-var: Q x JK, Gray 00,01,11,10)
    ax4 = fig.add_axes([0.72, 0.08, 0.26, 0.74])
    draw_kmap(ax4, 'Q', 'JK', ['0', '1'], ['00', '01', '11', '10'],
              [['0', '0', '1', '1'], ['1', '0', '0', '1']],
              'Q+', [("JQ'", GREEN), ("K'Q", RED)],
              [(0, 2, 0, 3, GREEN, {'inset': 0.09}),
               (1, 0, 1, 3, RED, {'inset': 0.14, 'wrap_left_right': True})], formula_fs=8.8)

    out = os.path.join(OUT, 'kmap_gajski_6_7.png')
    fig.savefig(out, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out)


def make_gajski_6_19():
    """Gajski 6.19: At least three 1s recognizer (Gray encoding s0=00, s1=01, s2=11, s3=10)."""
    fig = plt.figure(figsize=(11.6, 5.1), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Gajski 6.19 ★ [ĐỀ CÔ GIAO] — Bìa K khoanh màu cho D1, D0, Y (mã Gray: s0=00, s1=01, s2=11, s3=10)',
                 fontsize=11.6, fontweight='bold', color=DARK, y=0.97)

    rows = ['00', '01', '11', '10']
    cols = ['0', '1']

    # D1 = Q1Q0' + Q1X' + Q0X
    ax1 = fig.add_axes([0.05, 0.08, 0.27, 0.78])
    draw_kmap(ax1, 'Q1Q0', 'X', rows, cols,
              [['0', '0'], ['0', '1'], ['1', '1'], ['1', '1']],
              'D1', [("Q1Q0'", BLUE), ("Q1X'", RED), ('Q0X', GREEN)],
              [(3, 0, 3, 1, BLUE, {'inset': 0.07}),
               (2, 0, 3, 0, RED, {'inset': 0.14}),
               (1, 1, 2, 1, GREEN, {'inset': 0.14})], formula_fs=8.2)

    # D0 = Q1'Q0 + Q1'X + Q0X'
    ax2 = fig.add_axes([0.37, 0.08, 0.27, 0.78])
    draw_kmap(ax2, 'Q1Q0', 'X', rows, cols,
              [['0', '1'], ['1', '1'], ['1', '0'], ['0', '0']],
              'D0', [("Q1'Q0", ORANGE), ("Q1'X", PURPLE), ("Q0X'", TEAL)],
              [(1, 0, 1, 1, ORANGE, {'inset': 0.07}),
               (0, 1, 1, 1, PURPLE, {'inset': 0.14}),
               (1, 0, 2, 0, TEAL, {'inset': 0.14})], formula_fs=8.2)

    # Y = Q1Q0'
    ax3 = fig.add_axes([0.69, 0.08, 0.27, 0.78])
    draw_kmap(ax3, 'Q1Q0', 'X', rows, cols,
              [['0', '0'], ['0', '0'], ['0', '0'], ['1', '1']],
              'Y', [("Q1Q0'", GREEN)],
              [(3, 0, 3, 1, GREEN, {'inset': 0.08})], formula_fs=8.8)

    out = os.path.join(OUT, 'kmap_gajski_6_19.png')
    fig.savefig(out, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out)


def make_gajski_7_12():
    """Gajski 7.12: 4x4 Gray K-maps for counter 1->5->9->11->13->15->1 (verified!)."""
    seq = [1, 5, 9, 11, 13, 15]
    nxt = {seq[i]: seq[(i + 1) % 6] for i in range(6)}
    rc = ['00', '01', '11', '10']
    cc = ['00', '01', '11', '10']

    def build_grid(bit_shift):
        g = []
        for rcode in rc:
            row = []
            for ccode in cc:
                val = int(rcode + ccode, 2)
                if val in nxt:
                    row.append(str((nxt[val] >> bit_shift) & 1))
                else:
                    row.append('X')
            g.append(row)
        return g

    # Verify our visual loops match Python equations 100%!
    for s in seq:
        q3, q2, q1, q0 = [(s >> i) & 1 for i in (3, 2, 1, 0)]
        n3, n2, n1, n0 = [(nxt[s] >> i) & 1 for i in (3, 2, 1, 0)]
        assert n3 == int((q2 and not q1) or (q3 and not q2))
        assert n2 == int((not q3 and not q2) or (q3 and not q2 and q1) or (q3 and q2 and not q1))
        assert n1 == int(q3 and not q1)
        assert n0 == 1

    fig = plt.figure(figsize=(13.2, 4.3), dpi=160)
    fig.patch.set_facecolor('white')
    fig.suptitle('Gajski 7.12 — Bìa K 4×4 khoanh màu cho bộ đếm 1 → 5 → 9 → 11 → 13 → 15 → 1 (D-FF)',
                 fontsize=12.0, fontweight='bold', color=DARK, y=0.97)

    # D3 = Q2Q1' + Q3Q2'  (row=Q3Q2, col=Q1Q0)
    ax1 = fig.add_axes([0.02, 0.06, 0.23, 0.78])
    draw_kmap(ax1, 'Q3Q2', 'Q1Q0', rc, cc, build_grid(3),
              'D3', [("Q2Q1'", GREEN), ("Q3Q2'", RED)],
              [(1, 0, 2, 1, GREEN, {'inset': 0.08}),
               (3, 0, 3, 3, RED, {'inset': 0.08})], formula_fs=8.4)

    # D2 = Q3'Q2' + Q3Q2'Q1 + Q3Q2Q1'
    ax2 = fig.add_axes([0.27, 0.06, 0.23, 0.78])
    draw_kmap(ax2, 'Q3Q2', 'Q1Q0', rc, cc, build_grid(2),
              'D2', [("Q3'Q2'", BLUE), ("Q3Q2'Q1", ORANGE), ("Q3Q2Q1'", PURPLE)],
              [(0, 0, 0, 3, BLUE, {'inset': 0.08}),
               (3, 2, 3, 3, ORANGE, {'inset': 0.08}),
               (2, 0, 2, 1, PURPLE, {'inset': 0.08})], formula_fs=7.2)

    # D1 = Q3Q1'
    ax3 = fig.add_axes([0.52, 0.06, 0.23, 0.78])
    draw_kmap(ax3, 'Q3Q2', 'Q1Q0', rc, cc, build_grid(1),
              'D1', [("Q3Q1'", TEAL)],
              [(2, 0, 3, 1, TEAL, {'inset': 0.08})], formula_fs=8.6)

    # D0 = 1
    ax4 = fig.add_axes([0.77, 0.06, 0.21, 0.78])
    draw_kmap(ax4, 'Q3Q2', 'Q1Q0', rc, cc, build_grid(0),
              'D0', [('1', GREEN)],
              [(0, 0, 3, 3, GREEN, {'inset': 0.07})], formula_fs=8.8)

    out = os.path.join(OUT, 'kmap_gajski_7_12.png')
    fig.savefig(out, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out)


if __name__ == '__main__':
    make_capstone_c01_all7()
    make_gajski_6_7()
    make_gajski_6_19()
    make_gajski_7_12()

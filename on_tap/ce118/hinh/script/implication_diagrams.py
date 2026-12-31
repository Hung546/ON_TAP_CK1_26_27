"""Generate clean, color-coded triangular Implication Table PNGs for Gajski 6.12 and 6.13."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.makedirs(OUT, exist_ok=True)
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

DARK = '#0F172A'
SLATE = '#475569'
RED = '#B91C1C'
RED_BG = '#FEE2E2'
RED_LINE = '#DC2626'
GREEN = '#15803D'
GREEN_BG = '#DCFCE7'
YELLOW_BG = '#FEF3C7'
YELLOW_EC = '#D97706'


def solve_implication(states, inputs, table):
    """Run exact Implication Table algorithm and return per-pair status & reason."""
    pairs = {}
    # Round 1: output mismatch
    for i in range(1, len(states)):
        for j in range(i):
            r, c = states[i], states[j]
            diff = [inp for inp in inputs if table[r][inp][1] != table[c][inp][1]]
            if diff:
                pairs[(r, c)] = {'round': 1, 'reason': 'Khác Y\n(' + ','.join(diff) + ')', 'implies': []}
            else:
                pairs[(r, c)] = {'round': 0, 'reason': '', 'implies': []}

    def canon(a, b):
        ia, ib = states.index(a), states.index(b)
        return (a, b) if ia > ib else (b, a)

    # Round 2: record implied pairs
    for (r, c), info in pairs.items():
        if info['round'] != 0:
            continue
        imps = []
        for inp in inputs:
            nr, _ = table[r][inp]
            nc, _ = table[c][inp]
            if nr == nc:
                continue
            cr, cc = canon(nr, nc)
            if (cr, cc) == (r, c):
                continue
            lbl = f'({cc},{cr})'
            if lbl not in [x[0] for x in imps]:
                imps.append((lbl, (cr, cc)))
        info['implies'] = imps

    # Round 3+: propagate X until convergence
    rnd = 2
    while True:
        changed = False
        to_kill = []
        for (r, c), info in pairs.items():
            if info['round'] != 0:
                continue
            bad = [lbl for lbl, key in info['implies'] if pairs[key]['round'] > 0]
            if bad:
                to_kill.append(((r, c), bad[0]))
        if not to_kill:
            break
        for key, bad_lbl in to_kill:
            pairs[key]['round'] = rnd
            pairs[key]['bad'] = bad_lbl
            changed = True
        rnd += 1
        if not changed:
            break
    return pairs


def draw_triangle(states, pairs, title, summary_lines, out_name, figsize=(10.8, 6.2), fs_cell=7.0, fs_lbl=10.0):
    n = len(states) - 1  # rows = states[1:], cols = states[:-1]
    fig, ax = plt.subplots(figsize=figsize, dpi=160)
    fig.patch.set_facecolor('white')
    ax.set_xlim(-0.85, n + 0.35)
    ax.set_ylim(-0.92, n * 0.86 + 0.72)
    ax.axis('off')
    ax.text((n - 0.5) / 2.0, n * 0.86 + 0.36, title, ha='center', va='center',
            fontsize=12.4, fontweight='bold', color=DARK)

    cw, ch = 1.0, 0.86
    for i in range(n):
        r_state = states[i + 1]
        yy = (n - 1 - i) * ch
        ax.text(-0.18, yy + ch / 2, r_state, ha='right', va='center',
                fontsize=fs_lbl, fontweight='bold', color='#1D4ED8')
        for j in range(i + 1):
            c_state = states[j]
            xx = j * cw
            info = pairs[(r_state, c_state)]
            if info['round'] == 1:
                ax.add_patch(Rectangle((xx, yy), cw, ch, fc=RED_BG, ec='#475569', lw=1.2, zorder=1))
                ax.plot([xx + 0.06, xx + cw - 0.06], [yy + 0.06, yy + ch - 0.06], color=RED_LINE, lw=1.3, zorder=2)
                ax.plot([xx + 0.06, xx + cw - 0.06], [yy + ch - 0.06, yy + 0.06], color=RED_LINE, lw=1.3, zorder=2)
                ax.text(xx + cw / 2, yy + ch * 0.24, info['reason'], ha='center', va='center',
                        fontsize=fs_cell * 0.78, color=RED, fontweight='bold', zorder=3, linespacing=1.1)
            elif info['round'] >= 2:
                imp_txt = '\n'.join(x[0] for x in info['implies'][:2])
                ax.add_patch(Rectangle((xx, yy), cw, ch, fc=YELLOW_BG, ec=YELLOW_EC, lw=1.5, zorder=1))
                ax.plot([xx + 0.08, xx + cw - 0.08], [yy + 0.08, yy + ch - 0.08], color='#B45309', lw=1.0, alpha=0.55, zorder=2)
                ax.plot([xx + 0.08, xx + cw - 0.08], [yy + ch - 0.08, yy + 0.08], color='#B45309', lw=1.0, alpha=0.55, zorder=2)
                ax.text(xx + cw / 2, yy + ch * 0.62, imp_txt, ha='center', va='center',
                        fontsize=fs_cell * 0.90, fontweight='bold', color=DARK, zorder=3, linespacing=1.15)
                ax.text(xx + cw / 2, yy + ch * 0.18, f"X ({info['bad']})", ha='center', va='center',
                        fontsize=fs_cell * 0.70, color='#92400E', fontweight='bold', zorder=3)
            else:
                imp_txt = '\n'.join(x[0] for x in info['implies'][:3])
                ax.add_patch(Rectangle((xx, yy), cw, ch, fc=GREEN_BG, ec=GREEN, lw=1.7, zorder=1))
                if imp_txt:
                    ax.text(xx + cw / 2, yy + ch * 0.62, imp_txt, ha='center', va='center',
                            fontsize=fs_cell * 0.88, fontweight='bold', color=DARK, zorder=3, linespacing=1.12)
                    ax.text(xx + cw / 2, yy + ch * 0.20, 'GIỮ ✔', ha='center', va='center',
                            fontsize=fs_cell * 0.82, fontweight='bold', color=GREEN, zorder=3)
                else:
                    ax.text(xx + cw / 2, yy + ch * 0.50, 'Tương đương\n(GIỮ ✔)', ha='center', va='center',
                            fontsize=fs_cell * 0.85, fontweight='bold', color=GREEN, zorder=3, linespacing=1.2)

    # Bottom column labels
    for j in range(n):
        ax.text(j * cw + cw / 2, -0.18, states[j], ha='center', va='top',
                fontsize=fs_lbl, fontweight='bold', color='#1D4ED8')

    # Summary legend card in upper-right empty space (completely clear of triangle!)
    box_x = max(n * 0.52, n - 2.90)
    box_y = n * ch * 0.62 if n == 5 else n * ch * 0.58
    box_w = n - box_x + 0.18
    box_h = n * ch * 0.40
    ax.add_patch(FancyBboxPatch((box_x, box_y), box_w, box_h,
                                boxstyle='round,pad=0.06,rounding_size=0.14',
                                fc='#F8FAFC', ec='#64748B', lw=1.4, zorder=4))
    ax.text(box_x + 0.14, box_y + box_h - 0.12, summary_lines[0],
            ha='left', va='top', fontsize=8.5, fontweight='bold', color=DARK, zorder=5)
    ax.text(box_x + 0.14, box_y + box_h - 0.42, '\n'.join(summary_lines[1:]),
            ha='left', va='top', fontsize=7.4, color=DARK, zorder=5, linespacing=1.42)

    # Bottom color legend (generous clearance below column labels!)
    leg_y = -0.78
    for lx, fc, ec, lbl in [
        (-0.2, RED_BG, RED_LINE, 'Đỏ: khác Y → LOẠI'),
        (n * 0.30, YELLOW_BG, YELLOW_EC, 'Vàng: kéo theo bị X → LOẠI'),
        (n * 0.73, GREEN_BG, GREEN, 'Xanh: Còn sống → GỘP!'),
    ]:
        ax.add_patch(Rectangle((lx, leg_y), 0.22, 0.19, fc=fc, ec=ec, lw=1.2))
        ax.text(lx + 0.29, leg_y + 0.095, lbl, ha='left', va='center', fontsize=7.5, fontweight='bold', color=SLATE)

    out_path = os.path.join(OUT, out_name)
    fig.savefig(out_path, bbox_inches='tight', pad_inches=0.14)
    plt.close(fig)
    print('Saved', out_path)


def make_6_13():
    states = ['s0', 's1', 's2', 's3', 's4', 's5']
    inputs = ['00', '01', '10']
    table = {
        's0': {'00': ('s4', 1), '01': ('s2', 0), '10': ('s1', 1)},
        's1': {'00': ('s2', 0), '01': ('s5', 1), '10': ('s4', 1)},
        's2': {'00': ('s1', 1), '01': ('s0', 0), '10': ('s3', 1)},
        's3': {'00': ('s2', 0), '01': ('s5', 1), '10': ('s4', 1)},
        's4': {'00': ('s0', 0), '01': ('s5', 1), '10': ('s1', 1)},
        's5': {'00': ('s2', 0), '01': ('s4', 1), '10': ('s2', 1)},
    }
    pairs = solve_implication(states, inputs, table)
    kept = [(c, r) for (r, c), info in pairs.items() if info['round'] == 0]
    print('6.13 kept:', kept)
    summary = [
        'Kết quả Gajski 6.13 (6 → 3):',
        '• Vòng 1: khác Y → gạch 8 ô đỏ',
        '• Vòng 2–3: s5 kéo theo cặp đã X',
        '  → gạch luôn 3 ô vàng dính s5!',
        '• 4 ô xanh còn sống:',
        '  (s0,s2) và (s1,s3), (s1,s4), (s3,s4)',
        '⇒ 3 nhóm: {s0,s2}, {s1,s3,s4}, {s5}',
    ]
    draw_triangle(states, pairs,
                  'Implication Table — Gajski 6.13 ★ [ĐỀ CÔ GIAO] (6 → 3 trạng thái)',
                  summary, 'implication_gajski_6_13.png', figsize=(10.6, 5.8), fs_cell=7.6, fs_lbl=10.5)


def make_6_12():
    states = ['s0', 's1', 's2', 's3', 's4', 's5', 's6', 's7']
    inputs = ['0', '1']
    table = {
        's0': {'0': ('s0', 1), '1': ('s4', 0)},
        's1': {'0': ('s0', 0), '1': ('s4', 0)},
        's2': {'0': ('s1', 0), '1': ('s5', 0)},
        's3': {'0': ('s1', 0), '1': ('s5', 0)},
        's4': {'0': ('s2', 0), '1': ('s6', 1)},
        's5': {'0': ('s2', 0), '1': ('s6', 1)},
        's6': {'0': ('s3', 0), '1': ('s7', 1)},
        's7': {'0': ('s3', 0), '1': ('s7', 1)},
    }
    pairs = solve_implication(states, inputs, table)
    kept = [(c, r) for (r, c), info in pairs.items() if info['round'] == 0]
    print('6.12 kept:', kept)
    summary = [
        'Kết quả Gajski 6.12 (8 → 4):',
        '• Vòng 1: khác Y → gạch 19 ô đỏ',
        '• Vòng 2–3: (s1,s2) & (s1,s3)',
        '  kéo theo (s0,s1) đã X → loại!',
        '• 7 ô xanh còn sống:',
        '  (s2,s3) + đủ 6 cặp của {s4..s7}',
        '⇒ 4 nhóm: {s0}, {s1}, {s2,s3}, {s4,s5,s6,s7}',
    ]
    draw_triangle(states, pairs,
                  'Implication Table — Gajski 6.12 (8 → 4 trạng thái)',
                  summary, 'implication_gajski_6_12.png', figsize=(11.8, 6.8), fs_cell=6.8, fs_lbl=10.0)


if __name__ == '__main__':
    make_6_13()
    make_6_12()

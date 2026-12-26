#!/usr/bin/env python3
"""Generate clean educational diagrams for NT209 (Lập trình hệ thống)."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

OUT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

# Color palette
BLUE = "#2563EB"
BLUE_LT = "#DBEAFE"
GREEN = "#16A34A"
GREEN_LT = "#DCFCE7"
AMBER = "#D97706"
AMBER_LT = "#FEF3C7"
RED = "#DC2626"
RED_LT = "#FEE2E2"
PURPLE = "#7C3AED"
PURPLE_LT = "#EDE9FE"
GRAY = "#475569"
GRAY_LT = "#F1F5F9"
DARK = "#0F172A"


def box(ax, x, y, w, h, text, fc="white", ec=DARK, lw=1.2, fs=9.5, fw="normal", color=DARK, radius=0.06, va="center", ha="center"):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.02,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw,
    )
    ax.add_patch(p)
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha=ha, va=va, fontsize=fs, fontweight=fw, color=color)
    return p


def arrow(ax, x1, y1, x2, y2, color=DARK, lw=1.4, label=None, lx=0, ly=0, fs=8.5):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, shrinkA=2, shrinkB=2),
    )
    if label:
        ax.text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, label, fontsize=fs, color=color, ha="center", va="center")


def fig1_endianness_ieee754():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 6.2), gridspec_kw={"height_ratios": [1.05, 1.0]})
    fig.patch.set_facecolor("white")

    # Top panel: Endianness of 0xC0DE00DE
    ax1.set_xlim(0, 12)
    ax1.set_ylim(0, 4.2)
    ax1.axis("off")
    ax1.set_title("A. Thứ tự byte (Endianness) cho giá trị 32-bit 0xC0DE00DE (C2, tr. 6–7 & 22–23)", fontsize=11.5, fontweight="bold", loc="left", color=DARK, pad=6)

    # Original value split
    ax1.text(0.4, 3.45, "Giá trị:", fontsize=10, fontweight="bold", va="center", color=DARK)
    bytes_val = [("C0", "MSB"), ("DE", ""), ("00", ""), ("DE", "LSB")]
    colors_b = [RED_LT, AMBER_LT, GREEN_LT, BLUE_LT]
    ecs_b = [RED, AMBER, GREEN, BLUE]
    for i, ((bv, tag), fc, ec) in enumerate(zip(bytes_val, colors_b, ecs_b)):
        box(ax1, 1.8 + i * 1.15, 3.05, 1.05, 0.78, f"0x{bv}", fc=fc, ec=ec, fs=11, fw="bold")
        if tag:
            ax1.text(2.325 + i * 1.15, 2.82, tag, ha="center", fontsize=8, color=ec, fontweight="bold")

    # Little-endian row
    ax1.text(0.4, 1.8, "Little-endian\n(x86 / x86-64)", fontsize=9.5, fontweight="bold", va="center", color=BLUE)
    le_bytes = [("DE", 3), ("00", 2), ("DE", 1), ("C0", 0)]
    for i, (bv, cidx) in enumerate(le_bytes):
        box(ax1, 2.7 + i * 1.8, 1.4, 1.6, 0.75, f"0x{bv}", fc=colors_b[cidx], ec=ecs_b[cidx], fs=11, fw="bold")
        ax1.text(3.5 + i * 1.8, 1.12, f"offset +{i}", ha="center", fontsize=8.5, color=GRAY)
    ax1.text(10.1, 1.77, "Byte thấp (LSB)\nở địa chỉ nhỏ nhất", fontsize=8.5, va="center", color=BLUE)

    # Big-endian row
    ax1.text(0.4, 0.52, "Big-endian\n(mạng / một số RISC)", fontsize=9.5, fontweight="bold", va="center", color=RED)
    be_bytes = [("C0", 0), ("DE", 1), ("00", 2), ("DE", 3)]
    for i, (bv, cidx) in enumerate(be_bytes):
        box(ax1, 2.7 + i * 1.8, 0.15, 1.6, 0.75, f"0x{bv}", fc=colors_b[cidx], ec=ecs_b[cidx], fs=11, fw="bold")
        ax1.text(3.5 + i * 1.8, -0.1, f"offset +{i}", ha="center", fontsize=8.5, color=GRAY)
    ax1.text(10.1, 0.52, "Byte cao (MSB)\nở địa chỉ nhỏ nhất", fontsize=8.5, va="center", color=RED)

    # Bottom panel: IEEE 754 FP32 for 0x419C0000 = 19.5
    ax2.set_xlim(0, 12)
    ax2.set_ylim(0, 3.6)
    ax2.axis("off")
    ax2.set_title("B. Cấu trúc số thực IEEE 754 FP32 (32-bit) — Ví dụ 0x419C0000 = 19.5 (C2, tr. 14)", fontsize=11.5, fontweight="bold", loc="left", color=DARK, pad=6)

    # Bit layout bar (proportional: 1, 8, 23 mapped cleanly)
    x0 = 0.4
    w_s, w_e, w_f = 0.85, 3.15, 7.2
    box(ax2, x0, 1.65, w_s, 1.0, "S\n0", fc=RED_LT, ec=RED, lw=1.6, fs=11, fw="bold", color=RED)
    box(ax2, x0 + w_s + 0.08, 1.65, w_e, 1.0, "E_raw = E + 127\n10000011₂ = 131", fc=AMBER_LT, ec=AMBER, lw=1.6, fs=10, fw="bold", color=DARK)
    box(ax2, x0 + w_s + w_e + 0.16, 1.65, w_f, 1.0, "Fraction F (23 bit)\n0011100 00000000 00000000₂", fc=BLUE_LT, ec=BLUE, lw=1.6, fs=10, fw="bold", color=DARK)

    # Bit indices above
    ax2.text(x0 + w_s / 2, 2.86, "bit 31\n(1 bit)", ha="center", va="bottom", fontsize=8.3, color=RED)
    ax2.text(x0 + w_s + 0.08 + w_e / 2, 2.86, "bit 30 … 23\n(8 bit, Bias = 127)", ha="center", va="bottom", fontsize=8.3, color=AMBER)
    ax2.text(x0 + w_s + w_e + 0.16 + w_f / 2, 2.86, "bit 22 … 0\n(23 bit, có bit 1 ngầm định khi 0 < E_raw < 255)", ha="center", va="bottom", fontsize=8.3, color=BLUE)

    # Formula boxes below
    box(ax2, 0.4, 0.25, 11.3, 1.05,
        "R = (-1)^S × (1.F)₂ × 2^(E_raw − 127)  =  (+1) × (1.00111)₂ × 2^(131 − 127)  =  10011.1₂  =  19.5₁₀\n"
        "Đặc biệt: E_raw = 0 ⇒ Subnormal (0.F × 2⁻¹²⁶) hoặc ±0 (F = 0)  |  E_raw = 255 ⇒ ±∞ (F = 0) hoặc NaN (F ≠ 0)",
        fc=GRAY_LT, ec=GRAY, lw=1.1, fs=9.2, color=DARK)

    fig.tight_layout(pad=1.2)
    fig.savefig(OUT_DIR / "ch01_endianness_ieee754.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def fig2_registers_hierarchy():
    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 12)
    ax.set_ylim(-0.55, 7.2)
    ax.axis("off")
    ax.set_title("Phân rã thanh ghi x86-64 (RAX) và 16 thanh ghi đa dụng theo System V AMD64 ABI (3-GioiThieuHopNgu, tr. 13–16)", fontsize=10.8, fontweight="bold", loc="left", color=DARK, pad=6)

    # Top: RAX decomposition
    y_top = 4.55
    ax.text(0.4, y_top + 2.05, "1. Phân rã thanh ghi 64-bit (%rax) — Quy tắc Zero-Extension khi ghi vào thanh ghi 32-bit:", fontsize=9.8, fontweight="bold", color=DARK)
    box(ax, 0.4, y_top + 1.15, 11.2, 0.65, "RAX  (64 bit: bit 63 … 0)", fc=BLUE_LT, ec=BLUE, lw=1.4, fs=10, fw="bold")
    box(ax, 6.0, y_top + 0.45, 5.6, 0.65, "EAX  (32 bit thấp: bit 31 … 0)  → ghi EAX tự xóa 32 bit cao!", fc=GREEN_LT, ec=GREEN, lw=1.4, fs=9.2, fw="bold")
    box(ax, 0.4, y_top + 0.45, 5.55, 0.65, "32 bit cao (bit 63 … 32)\nTự động về 0 khi ghi vào EAX", fc=GRAY_LT, ec=GRAY, lw=1.0, fs=8.3, color=GRAY)
    box(ax, 8.8, y_top - 0.25, 2.8, 0.65, "AX  (16 bit: 15 … 0)", fc=AMBER_LT, ec=AMBER, lw=1.3, fs=9, fw="bold")
    box(ax, 8.8, y_top - 0.95, 1.38, 0.65, "AH (15..8)", fc=RED_LT, ec=RED, lw=1.2, fs=8.7, fw="bold")
    box(ax, 10.22, y_top - 0.95, 1.38, 0.65, "AL (7..0)", fc=PURPLE_LT, ec=PURPLE, lw=1.2, fs=8.7, fw="bold")

    # Bit markers
    for bx, lbl in [(0.4, "63"), (6.0, "32 | 31"), (8.78, "16 | 15"), (10.2, "8 | 7"), (11.6, "0")]:
        ax.text(bx, y_top + 1.88, lbl, ha="center", fontsize=8, color=GRAY)

    # Bottom: Table of 16 GPRs
    ax.text(0.4, 3.15, "2. Vai trò 16 thanh ghi đa dụng trong Linux x86-64 (System V AMD64 ABI):", fontsize=9.8, fontweight="bold", color=DARK)

    cols = [
        ("64-bit / 32-bit", 2.0),
        ("Vai trò chính", 3.6),
        ("Quy ước lưu", 2.2),
        ("Ghi chú", 3.4),
    ]
    rows = [
        ("%rax / %eax", "Giá trị trả về / Syscall ID", "Caller-saved", "Syscall: write=1, exit=60, execve=59", GREEN_LT, GREEN),
        ("%rdi, %rsi, %rdx, %rcx", "Tham số hàm 1, 2, 3, 4", "Caller-saved", "Windows x64: RCX, RDX, R8, R9", BLUE_LT, BLUE),
        ("%r8, %r9", "Tham số hàm 5, 6", "Caller-saved", "Tham số ≥ 7 truyền qua Stack", BLUE_LT, BLUE),
        ("%r10, %r11", "Biến tạm", "Caller-saved", "Không đảm bảo giữ sau call", AMBER_LT, AMBER),
        ("%rbx, %r12–%r15", "Biến lưu dài hạn", "Callee-saved", "Hàm con phải push/pop nếu dùng", PURPLE_LT, PURPLE),
        ("%rbp / %ebp", "Frame pointer (tùy chọn ở x64)", "Callee-saved", "Bắt buộc chuẩn ở IA32; x64 thường bỏ", PURPLE_LT, PURPLE),
        ("%rsp / %esp", "Stack pointer (đỉnh stack)", "Special (Callee)", "Luôn trỏ địa chỉ thấp nhất của stack", RED_LT, RED),
    ]

    x_start = 0.4
    y_hdr = 2.65
    cx = x_start
    for title, cw in cols:
        box(ax, cx, y_hdr, cw - 0.05, 0.4, title, fc=DARK, ec=DARK, fs=8.8, fw="bold", color="white", radius=0.03)
        cx += cw

    for r_idx, (c1, c2, c3, c4, fc, ec) in enumerate(rows):
        ry = y_hdr - (r_idx + 1) * 0.42
        cx = x_start
        for val, cw in zip([c1, c2, c3, c4], [c[1] for c in cols]):
            box(ax, cx, ry, cw - 0.05, 0.37, val, fc=fc if cx == x_start else "white", ec=ec if cx == x_start else "#CBD5E1", lw=0.9, fs=8.2, fw="bold" if cx == x_start else "normal", radius=0.02)
            cx += cw

    fig.tight_layout(pad=0.8)
    fig.savefig(OUT_DIR / "ch02_registers_hierarchy.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def fig3_control_flow():
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 4.9))
    fig.patch.set_facecolor("white")

    # Panel 1: if/else
    ax = axes[0]
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 7.5)
    ax.axis("off")
    ax.set_title("A. if (cond) … else …\n(Tuan04, tr. 19)", fontsize=10.2, fontweight="bold", color=DARK)
    box(ax, 1.3, 6.1, 3.4, 0.9, "cmp / test\n(!cond)", fc=AMBER_LT, ec=AMBER, fs=9, fw="bold")
    box(ax, 0.3, 3.6, 2.4, 1.0, "then-block", fc=GREEN_LT, ec=GREEN, fs=9, fw="bold")
    box(ax, 3.3, 3.6, 2.4, 1.0, "False:\nelse-block", fc=RED_LT, ec=RED, fs=9, fw="bold")
    box(ax, 1.5, 1.2, 3.0, 0.9, "Done:\n(tiếp tục)", fc=BLUE_LT, ec=BLUE, fs=9, fw="bold")
    arrow(ax, 2.2, 6.1, 1.5, 4.65, color=GREEN, label="false", lx=-0.5, ly=0.1)
    arrow(ax, 3.8, 6.1, 4.5, 4.65, color=RED, label="jX False", lx=0.72, ly=0.1)
    arrow(ax, 1.5, 3.6, 2.4, 2.15, color=DARK, label="jmp Done", lx=-0.55, ly=-0.1)
    arrow(ax, 4.5, 3.6, 3.6, 2.15, color=DARK)

    # Panel 2: while jump-to-middle (-Og)
    ax = axes[1]
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 7.5)
    ax.axis("off")
    ax.set_title("B. while — Jump-to-middle\n(gcc -Og, Tuan04 tr. 32)", fontsize=10.2, fontweight="bold", color=DARK)
    box(ax, 1.6, 6.1, 2.8, 0.85, "goto test", fc=GRAY_LT, ec=GRAY, fs=9, fw="bold")
    box(ax, 1.4, 4.15, 3.2, 1.0, "loop:\nBody", fc=GREEN_LT, ec=GREEN, fs=9, fw="bold")
    box(ax, 1.4, 2.2, 3.2, 1.0, "test:\nif (Test) goto loop", fc=AMBER_LT, ec=AMBER, fs=9, fw="bold")
    box(ax, 1.6, 0.45, 2.8, 0.8, "done:", fc=BLUE_LT, ec=BLUE, fs=9, fw="bold")
    # goto test curve
    ax.annotate("", xy=(4.65, 2.7), xytext=(4.45, 6.5),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4, connectionstyle="arc3,rad=-0.45"))
    ax.text(5.72, 4.65, "jmp\ntest", fontsize=8.0, color=BLUE, ha="center")
    arrow(ax, 3.0, 4.15, 3.0, 3.23, color=DARK)
    ax.annotate("", xy=(1.35, 4.65), xytext=(1.35, 2.7),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.4, connectionstyle="arc3,rad=-0.45"))
    ax.text(0.55, 3.68, "Test\nđúng", fontsize=8.0, color=GREEN, ha="center")
    arrow(ax, 3.0, 2.2, 3.0, 1.28, color=RED, label="sai", lx=0.45)

    # Panel 3: while guarded-do (-O1)
    ax = axes[2]
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 7.5)
    ax.axis("off")
    ax.set_title("C. while — Guarded-do\n(gcc -O1, Tuan04 tr. 34)", fontsize=10.2, fontweight="bold", color=DARK)
    box(ax, 1.3, 6.0, 3.4, 0.95, "if (!Test)\ngoto done", fc=AMBER_LT, ec=AMBER, fs=9, fw="bold")
    box(ax, 1.4, 3.9, 3.2, 1.0, "loop:\nBody", fc=GREEN_LT, ec=GREEN, fs=9, fw="bold")
    box(ax, 1.4, 2.1, 3.2, 0.95, "if (Test) goto loop", fc=AMBER_LT, ec=AMBER, fs=9, fw="bold")
    box(ax, 1.6, 0.45, 2.8, 0.8, "done:", fc=BLUE_LT, ec=BLUE, fs=9, fw="bold")
    arrow(ax, 3.0, 6.0, 3.0, 4.95, color=GREEN, label="đúng", lx=0.55)
    ax.annotate("", xy=(4.45, 0.85), xytext=(4.72, 6.45),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.4, connectionstyle="arc3,rad=-0.35"))
    ax.text(5.72, 3.6, "!Test\n(0 lần)", fontsize=7.9, color=RED, ha="center")
    arrow(ax, 3.0, 3.9, 3.0, 3.08, color=DARK)
    ax.annotate("", xy=(1.35, 4.4), xytext=(1.35, 2.55),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.4, connectionstyle="arc3,rad=-0.45"))
    ax.text(0.55, 3.48, "lặp", fontsize=8.2, color=GREEN, ha="center")
    arrow(ax, 3.0, 2.1, 3.0, 1.28, color=RED, label="sai", lx=0.45)

    fig.tight_layout(pad=1.0)
    fig.savefig(OUT_DIR / "ch03_control_flow.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def fig4_ia32_stack_frame():
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 7.6)
    ax.axis("off")
    ax.set_title("Stack Frame IA32 (32-bit, cdecl) — Minh họa gọi func(5, 6) (Tuan06, tr. 38–39 & 53)", fontsize=11.2, fontweight="bold", loc="left", color=DARK, pad=6)

    # Address arrow on far left
    ax.annotate("", xy=(0.55, 0.55), xytext=(0.55, 6.7),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.6))
    ax.text(0.55, 6.92, "Địa chỉ CAO", ha="center", fontsize=8.8, fontweight="bold", color=GRAY)
    ax.text(0.55, 0.3, "Địa chỉ THẤP\n(Stack tăng ↓)", ha="center", fontsize=8.3, fontweight="bold", color=GRAY)

    # Stack slots (top to bottom: high addr to low addr)
    slots = [
        ("Caller's Frame (main)\n… biến cục bộ của main …", GRAY_LT, GRAY, "", "Caller Frame"),
        ("Tham số 2:  y = 6", BLUE_LT, BLUE, "%ebp + 12", "pushl $6 (đẩy ngược)"),
        ("Tham số 1:  x = 5", BLUE_LT, BLUE, "%ebp + 8", "pushl $5"),
        ("Return Address (địa chỉ về)", RED_LT, RED, "%ebp + 4", "call func tự push (4B)"),
        ("Saved Old %ebp", AMBER_LT, AMBER, "%ebp  (0)", "pushl %ebp; movl %esp,%ebp"),
        ("Biến cục bộ:  sum = 0 → 11", GREEN_LT, GREEN, "%ebp − 4", "movl $0, -4(%ebp)"),
        ("Không gian dự trữ (12 byte)\n(do subl $16, %esp)", GRAY_LT, GRAY, "%ebp − 8 … −16", "Căn chỉnh / biến tạm"),
    ]

    x_box = 2.6
    w_box = 4.6
    y_curr = 6.05
    h_slot = 0.72
    for i, (label, fc, ec, offset, note) in enumerate(slots):
        y_top = y_curr - i * (h_slot + 0.08)
        box(ax, x_box, y_top, w_box, h_slot, label, fc=fc, ec=ec, lw=1.3, fs=9.2, fw="bold" if i in (1, 2, 3, 4, 5) else "normal")
        if offset:
            ax.text(x_box - 0.18, y_top + h_slot / 2, offset, ha="right", va="center", fontsize=8.7, fontweight="bold", color=ec)
        ax.text(x_box + w_box + 0.25, y_top + h_slot / 2, note, ha="left", va="center", fontsize=8.7, color=DARK)

    # %ebp and %esp pointers (placed cleanly above/below text or arrow on left of note)
    y_ebp = 6.05 - 4 * 0.8 + h_slot / 2
    y_esp = 6.05 - 6 * 0.8 + h_slot / 2
    arrow(ax, 10.65, y_ebp - 0.24, 7.25, y_ebp - 0.24, color=AMBER, lw=2.0)
    ax.text(10.75, y_ebp - 0.12, "%ebp\n(mốc cố định)", va="center", fontsize=8.8, fontweight="bold", color=AMBER)

    arrow(ax, 10.65, y_esp - 0.24, 7.25, y_esp - 0.24, color=RED, lw=2.0)
    ax.text(10.75, y_esp - 0.12, "%esp\n(đỉnh stack)", va="center", fontsize=8.8, fontweight="bold", color=RED)

    # Note at bottom
    box(ax, 1.2, 0.05, 10.5, 0.75,
        "Kết thúc hàm (epilogue):  leave  ≡  movl %ebp, %esp ; popl %ebp     →     ret  ≡  popl %eip (nhảy về Return Address).\n"
        "Giá trị trả về của hàm (sum = 11) đặt trong thanh ghi %eax. Caller dọn 8 byte tham số bằng: addl $8, %esp.",
        fc="#F8FAFC", ec="#94A3B8", lw=1.0, fs=8.7, color=DARK)

    fig.tight_layout(pad=0.8)
    fig.savefig(OUT_DIR / "ch04_ia32_stack_frame.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def fig5_x86_64_stack_and_call():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.2), gridspec_kw={"width_ratios": [1.05, 1.15]})
    fig.patch.set_facecolor("white")

    # Left: call_incr() stack state across steps
    ax1.set_xlim(0, 8.2)
    ax1.set_ylim(0, 6.2)
    ax1.axis("off")
    ax1.set_title("A. Stack x86-64: call_incr() (Tuan07-8-9, tr. 17–21)", fontsize=10.2, fontweight="bold", loc="left", color=DARK)

    stages = [
        ("1. Trước subq $16", 0.3, [("Rtn addr", RED_LT, RED, "%rsp (đỉnh)")]),
        ("2. Gọi incr(&v1,3000)", 2.95, [("Rtn addr", RED_LT, RED, ""), ("v1=15213", BLUE_LT, BLUE, "%rsp+8"), ("unused", GRAY_LT, GRAY, "%rsp")]),
        ("3. Sau incr trả về", 5.6, [("Rtn addr", RED_LT, RED, ""), ("v1=18213", GREEN_LT, GREEN, "%rsp+8"), ("unused", GRAY_LT, GRAY, "%rsp")]),
    ]
    for title, sx, items in stages:
        ax1.text(sx + 1.1, 5.4, title, ha="center", fontsize=8.8, fontweight="bold", color=DARK)
        for j, (txt, fc, ec, ptr) in enumerate(items):
            yy = 4.25 - j * 1.0
            box(ax1, sx, yy, 2.2, 0.78, txt, fc=fc, ec=ec, lw=1.2, fs=8.7, fw="bold")
            if ptr:
                ax1.text(sx + 1.1, yy - 0.06, ptr, ha="center", va="top", fontsize=7.3, color=ec, fontweight="bold")
    arrow(ax1, 2.58, 4.65, 2.88, 4.65, color=GRAY)
    arrow(ax1, 5.23, 4.65, 5.53, 4.65, color=GRAY)

    box(ax1, 0.3, 0.65, 7.6, 1.35,
        "• %rdi = &v1 (%rsp+8), %rsi = 3000 (không đẩy stack!)\n"
        "• incr() ghi v1 = 15213 + 3000 = 18213, trả về %rax = 15213\n"
        "• call_incr(): addq 8(%rsp), %rax → 18213 + 15213 = 33426\n"
        "• Không cần dùng %rbp; cấp phát/thu hồi gọn với %rsp.",
        fc=GRAY_LT, ec=GRAY, lw=1.0, fs=8.3, color=DARK)

    # Right: IA32 vs x86-64 comparison
    ax2.set_xlim(0, 8.6)
    ax2.set_ylim(0, 6.2)
    ax2.axis("off")
    ax2.set_title("B. So sánh gọi hàm IA32 vs x86-64 (System V)", fontsize=10.2, fontweight="bold", loc="left", color=DARK)

    hdrs = [("Tiêu chí", 2.2), ("IA32 (32-bit)", 3.0), ("x86-64 (64-bit)", 3.1)]
    cx = 0.15
    for h, w in hdrs:
        box(ax2, cx, 5.0, w - 0.06, 0.55, h, fc=DARK, ec=DARK, fs=8.8, fw="bold", color="white", radius=0.03)
        cx += w

    comp_rows = [
        ("Số thanh ghi GPR", "8 (32-bit)", "16 (64-bit)"),
        ("Truyền tham số", "Tất cả qua Stack\n(%ebp+8, +12, …)", "6 đầu: %rdi,%rsi,%rdx,\n%rcx,%r8,%r9; ≥7 Stack"),
        ("Giá trị trả về", "%eax", "%rax"),
        ("Return addr size", "4 byte", "8 byte"),
        ("Frame pointer", "Thường dùng %ebp", "Tùy chọn (%rsp-based)"),
        ("Caller-saved", "%eax, %edx, %ecx", "%rax,%rdi,%rsi,%rdx,\n%rcx,%r8–%r11"),
        ("Callee-saved", "%ebx, %esi, %edi", "%rbx,%rbp,%r12–%r15"),
        ("Red zone", "Không có", "128 byte dưới %rsp"),
    ]
    for r, (k, v1, v2) in enumerate(comp_rows):
        ry = 4.38 - r * 0.56
        cx = 0.15
        for val, w, fc in [(k, 2.2, BLUE_LT), (v1, 3.0, "#FFF7ED"), (v2, 3.1, GREEN_LT)]:
            box(ax2, cx, ry, w - 0.06, 0.51, val, fc=fc, ec="#CBD5E1", lw=0.8, fs=7.9, fw="bold" if cx == 0.15 else "normal", radius=0.02)
            cx += w

    fig.tight_layout(pad=1.0)
    fig.savefig(OUT_DIR / "ch05_x86_64_stack_and_call.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_endianness_ieee754()
    fig2_registers_hierarchy()
    fig3_control_flow()
    fig4_ia32_stack_frame()
    fig5_x86_64_stack_and_call()
    print("Generated 5 diagrams in", OUT_DIR)

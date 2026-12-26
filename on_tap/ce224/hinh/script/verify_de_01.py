#!/usr/bin/env python3
"""Verify all numerical calculations in CE224 exam 01 (de_01.json)."""

import math


def verify_mc_calculations() -> None:
    # Q02 (Ch.1): 10-bit ADC, Vref = 3.3 V, code = 620
    v_ref = 3.3
    n_bits = 10
    step_10 = v_ref / (2 ** n_bits - 1)
    v_in = 620 * step_10
    assert abs(step_10 * 1000 - 3.2258) < 0.01
    assert abs(v_in - 2.000) < 0.01, f"Got {v_in}"

    # Q06 (Ch.3): 2-way set-associative cache 16 KB, block 32 B, 32-bit addr
    cache_size = 16 * 1024
    block_size = 32
    ways = 2
    num_sets = cache_size // (block_size * ways)
    offset_bits = int(math.log2(block_size))
    index_bits = int(math.log2(num_sets))
    tag_bits = 32 - offset_bits - index_bits
    assert (tag_bits, index_bits, offset_bits) == (19, 8, 5), (tag_bits, index_bits, offset_bits)

    # Q08 (Ch.4): UART 115200 bps, 8N1 (10 bits/frame), 5760 bytes
    frame_bits = 1 + 8 + 0 + 1
    baud = 115200
    n_bytes = 5760
    t_uart = (n_bytes * frame_bits) / baud
    assert abs(t_uart - 0.5) < 1e-9, f"Got {t_uart}"

    # Q12 (Ch.5): Struct alignment on 32-bit ARM Cortex-M4
    # struct { char a; int b; char c; } -> 1 + 3(pad) + 4 + 1 + 3(pad) = 12 bytes
    struct_size = 1 + 3 + 4 + 1 + 3
    assert struct_size == 12

    # Q15 (Ch.6): RM Liu-Layland bound for n = 4
    n = 4
    u_rm4 = n * (2 ** (1 / n) - 1)
    assert abs(u_rm4 - 0.7568) < 0.001, f"Got {u_rm4}"

    # Q18 (Ch.7): Amdahl speedup with 25% sequential, N = 8 cores
    s = 0.25
    cores = 8
    speedup = 1.0 / (s + (1.0 - s) / cores)
    assert abs(speedup - 2.9091) < 0.001, f"Got {speedup}"

    print("MC calculations verified OK:")
    print(f"  ADC 10-bit (620/1023 * 3.3V) = {v_in:.3f} V (LSB = {step_10*1000:.2f} mV)")
    print(f"  2-way Cache 16KB/32B: Tag={tag_bits}, Index={index_bits}, Offset={offset_bits}")
    print(f"  UART 5760 B @ 115200 8N1 = {t_uart:.2f} s")
    print(f"  struct {{char; int; char;}} = {struct_size} bytes")
    print(f"  RM bound (n=4) = {u_rm4:.4f} ({u_rm4*100:.2f}%)")
    print(f"  Amdahl (s=0.25, N=8) = {speedup:.4f}x")


def verify_essay_calculations() -> None:
    # Essay 1 (Ch.1 & Ch.4): 12-bit ADC & PWM
    v_ref = 3.3
    lsb_12 = v_ref / (2 ** 12 - 1)
    code = round(1.65 / lsb_12)
    assert abs(lsb_12 * 1000 - 0.80586) < 0.001
    assert code in (2047, 2048), f"Got {code}"

    f_tim = 84_000_000
    psc = 41
    f_cnt = f_tim // (psc + 1)
    f_pwm = 2000
    arr = f_cnt // f_pwm - 1
    ccr = round(0.35 * (arr + 1))
    assert f_cnt == 2_000_000
    assert arr == 999
    assert ccr == 350

    # Essay 2 (Ch.3): Direct-mapped cache 32 KB, block 64 B, 32-bit addr
    cache_size = 32 * 1024
    block_size = 64
    num_lines = cache_size // block_size
    offset_bits = int(math.log2(block_size))
    index_bits = int(math.log2(num_lines))
    tag_bits = 32 - offset_bits - index_bits
    assert (tag_bits, index_bits, offset_bits) == (17, 9, 6)

    hit_time = 1.0
    mr1, mr2 = 0.06, 0.03
    miss_penalty = 18.0
    amat1 = hit_time + mr1 * miss_penalty
    amat2 = hit_time + mr2 * miss_penalty
    assert abs(amat1 - 2.08) < 1e-9
    assert abs(amat2 - 1.54) < 1e-9

    # Essay 3 (Ch.6): RM & EDF schedulability
    tasks = [(1, 4), (2, 6), (2, 12)]  # (C, T)
    u_total = sum(c / t for c, t in tasks)
    u_rm3 = 3 * (2 ** (1 / 3) - 1)
    hyperperiod = math.lcm(*(t for _, t in tasks))
    assert abs(u_total - 0.75) < 1e-9
    assert abs(u_rm3 - 0.7798) < 0.001
    assert u_total <= u_rm3
    assert hyperperiod == 12

    # Simulate RM on [0, 12)
    remaining = [0, 0, 0]
    timeline = []
    for tick in range(hyperperiod):
        for i, (c, t) in enumerate(tasks):
            if tick % t == 0:
                remaining[i] += c
        chosen = next((i for i in range(len(tasks)) if remaining[i] > 0), None)
        if chosen is not None:
            remaining[chosen] -= 1
            timeline.append(f"T{chosen + 1}")
        else:
            timeline.append("IDLE")
    assert all(r == 0 for r in remaining), f"Missed deadline: {remaining}"

    # Essay 4 (Ch.7 & Ch.8): Amdahl + CAN arbitration
    s = 0.2
    sp4 = 1.0 / (s + (1.0 - s) / 4)
    sp_inf = 1.0 / s
    assert abs(sp4 - 2.5) < 1e-9
    assert abs(sp_inf - 5.0) < 1e-9

    id_a = 0x124  # 001 0010 0100
    id_b = 0x126  # 001 0010 0110
    bits_a = f"{id_a:011b}"
    bits_b = f"{id_b:011b}"
    first_diff = next(i for i in range(11) if bits_a[i] != bits_b[i])
    assert bits_a[first_diff] == "0" and bits_b[first_diff] == "1"

    print("Essay calculations verified OK:")
    print(f"  Essay 1: LSB={lsb_12*1000:.3f} mV, code(1.65V)={code}, ARR={arr}, CCR={ccr}")
    print(f"  Essay 2: Tag={tag_bits}, Index={index_bits}, Offset={offset_bits}, AMAT1={amat1:.2f}, AMAT2={amat2:.2f}")
    print(f"  Essay 3: U={u_total:.2f} <= U_RM(3)={u_rm3:.4f}, H={hyperperiod}, RM={timeline}")
    print(f"  Essay 4: Amdahl(4)={sp4:.2f}x, Amdahl(inf)={sp_inf:.1f}x, CAN diff at bit {10 - first_diff} (0x124 wins)")


if __name__ == "__main__":
    verify_mc_calculations()
    verify_essay_calculations()
    print("ALL DE_01 CHECKS PASSED.")

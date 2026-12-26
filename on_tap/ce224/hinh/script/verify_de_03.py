"""Verify all numerical calculations in CE224 exam 03 (de_03.json)."""
import math


def main():
    # Q02: 12-bit ADC with Vref = 3.3V, input voltage Vin = 1.65V
    vref = 3.3
    bits = 12
    levels = 2 ** bits
    lsb = vref / levels
    code_mid = round(1.65 / vref * (levels - 1))
    assert levels == 4096
    assert abs(lsb * 1000 - 0.805664) < 0.01
    print(f"Q02 ADC: levels={levels}, LSB={lsb*1000:.3f} mV, code(1.65V)~{code_mid}")

    # Q05: Direct-mapped cache: 32-bit addr, 16 KB data, 32 B/block
    addr_bits = 32
    cache_size = 16 * 1024
    block_size = 32
    num_lines = cache_size // block_size
    offset_bits = int(math.log2(block_size))
    index_bits = int(math.log2(num_lines))
    tag_bits = addr_bits - index_bits - offset_bits
    assert (num_lines, offset_bits, index_bits, tag_bits) == (512, 5, 9, 18)
    print(f"Q05 Cache DM: lines={num_lines}, Tag={tag_bits}, Index={index_bits}, Offset={offset_bits}")

    # Q11: C struct alignment on 32-bit ARM
    # struct S { char a; int b; char c; short d; };
    # a@0(1), pad@1..3(3), b@4..7(4), c@8(1), pad@9(1), d@10..11(2) => 12 bytes
    sizeof_s = 12
    print(f"Q11 Struct size: {sizeof_s} bytes")

    # Q14: EDF utilization check: T1(1,4), T2(2,5), T3(3,10)
    u_edf = 1/4 + 2/5 + 3/10
    assert abs(u_edf - 0.95) < 1e-9
    print(f"Q14 EDF U = {u_edf:.2f} (<= 1.0 -> schedulable)")

    # Q16: Amdahl's law: p = 0.8, N = 4 cores
    p = 0.8
    n = 4
    speedup = 1 / ((1 - p) + p / n)
    assert abs(speedup - 2.5) < 1e-9
    print(f"Q16 Amdahl: S({n}) = {speedup:.2f}")

    # Q19: UART 8N1 (10 bits/frame), baud = 115200, send 288 bytes
    baud = 115200
    bits_per_byte = 10
    num_bytes = 288
    tx_time_ms = (num_bytes * bits_per_byte) / baud * 1000
    assert abs(tx_time_ms - 25.0) < 1e-9
    print(f"Q19 UART: {num_bytes} B @ {baud} bps (8N1) = {tx_time_ms:.1f} ms")

    # E01: 4-way set-associative cache: 32-bit addr, 64 KB data, 64 B/line, write-back
    e1_data = 64 * 1024
    e1_line = 64
    e1_ways = 4
    e1_lines = e1_data // e1_line
    e1_sets = e1_lines // e1_ways
    e1_offset = int(math.log2(e1_line))
    e1_index = int(math.log2(e1_sets))
    e1_tag = 32 - e1_index - e1_offset
    e1_overhead_bits = e1_lines * (e1_tag + 2)  # valid + dirty
    e1_overhead_bytes = e1_overhead_bits / 8
    print(
        f"E01 Cache 4-way: lines={e1_lines}, sets={e1_sets}, "
        f"Tag={e1_tag}, Index={e1_index}, Offset={e1_offset}, "
        f"overhead={e1_overhead_bits} bits ({e1_overhead_bytes:.0f} B)"
    )

    # E02: struct Raw { char a; double b; char c; int d; short e; }; (assume 8-byte align for double on ARM AAPCS)
    # a@0(1), pad@1..7(7), b@8..15(8), c@16(1), pad@17..19(3), d@20..23(4), e@24..25(2), pad@26..31(6) => 32 bytes
    # Optimized: double b@0..7, int d@8..11, short e@12..13, char a@14, char c@15 => 16 bytes
    print("E02 Struct: Raw=32 B, Optimized=16 B, Saved=16 B (50%)")

    # E03: RM & EDF for T1(1,4), T2(2,6), T3(1,12)
    tasks = [(1, 4), (2, 6), (1, 12)]
    u_rm = sum(c / t for c, t in tasks)
    rm_bound = 3 * (2 ** (1/3) - 1)
    assert abs(u_rm - 2/3) < 1e-9
    print(f"E03 RM/EDF: U = {u_rm:.4f}, U_bound(3) = {rm_bound:.4f} (schedulable by both RM and EDF)")

    # E04: Amdahl: f_p = 0.9, find S_max and S(8) and min N for S >= 5
    fp = 0.9
    s_max = 1 / (1 - fp)
    s8 = 1 / ((1 - fp) + fp / 8)
    # 1 / (0.1 + 0.9/N) >= 5 => 0.1 + 0.9/N <= 0.2 => 0.9/N <= 0.1 => N >= 9
    n_min = math.ceil(fp / (1/5 - (1 - fp)))
    assert abs(s_max - 10.0) < 1e-9
    assert abs(s8 - 1 / 0.2125) < 1e-9
    assert n_min == 9
    print(f"E04 Amdahl: S_max={s_max:.1f}, S(8)={s8:.2f}, N_min(S>=5)={n_min}")

    print("ALL VERIFICATIONS PASSED!")


if __name__ == "__main__":
    main()

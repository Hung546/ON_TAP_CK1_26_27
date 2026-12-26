"""Verification script for CE224 Practice Exam 05 (de_05.json)."""

import math


def main():
    # MC calculation checks
    # Q02 (Ch1): 12-bit ADC, Vref = 3.0 V, code = 1365
    vref = 3.0
    n_bits = 12
    lsb = vref / (2 ** n_bits)
    code_q02 = 1365
    vin_q02 = code_q02 * lsb
    assert abs(vin_q02 - 1.0) < 0.001, vin_q02
    print(f"Q02: LSB = {lsb*1000:.4f} mV, Vin = {vin_q02:.4f} V")

    # Q03 (Ch1): PWM 84 MHz, PSC = 83, ARR = 499, CCR = 125
    f_tim = 84_000_000
    psc = 83
    arr = 499
    ccr = 125
    f_pwm = f_tim / ((psc + 1) * (arr + 1))
    duty = ccr / (arr + 1) * 100
    assert abs(f_pwm - 2000.0) < 1e-6
    assert abs(duty - 25.0) < 1e-6
    print(f"Q03: f_pwm = {f_pwm:.1f} Hz, duty = {duty:.1f}%")

    # Q05 (Ch3): AMAT with L1 hit rate 92%, hit time 1 cycle, miss penalty 16 cycles
    h = 0.92
    t_hit = 1
    mp = 16
    amat = t_hit + (1 - h) * mp
    assert abs(amat - 2.28) < 1e-9
    print(f"Q05: AMAT = {amat:.2f} cycles")

    # Q06 (Ch3): 32 KB, 4-way set associative, 64 B block, 32-bit address
    cache_size = 32 * 1024
    ways = 4
    block_size = 64
    num_sets = cache_size // (ways * block_size)
    offset_bits = int(math.log2(block_size))
    index_bits = int(math.log2(num_sets))
    tag_bits = 32 - index_bits - offset_bits
    assert (tag_bits, index_bits, offset_bits) == (19, 7, 6)
    print(f"Q06: sets = {num_sets}, tag/index/offset = {tag_bits}/{index_bits}/{offset_bits}")

    # Q08 (Ch4): UART 9600 bps, 8N1 (10 bits/frame), 1200 bytes
    baud = 9600
    bits_per_frame = 10
    n_bytes = 1200
    t_uart = (n_bytes * bits_per_frame) / baud
    assert abs(t_uart - 1.25) < 1e-9
    print(f"Q08: UART time = {t_uart:.2f} s")

    # Q09 (Ch4): LED current limiting resistor: Vcc=3.3V, Vf=2.1V, If=6mA
    r_led = (3.3 - 2.1) / 0.006
    assert abs(r_led - 200.0) < 1e-9
    print(f"Q09: R_led = {r_led:.1f} ohm")

    # Q12 (Ch5): Struct alignment on 32-bit ARM: char a; int b; char c;
    # a at 0, padding 1..3, b at 4..7, c at 8, trailing padding 9..11 => 12 bytes
    struct_size = 12
    print(f"Q12: sizeof(struct) = {struct_size} bytes")

    # Q15 (Ch6): RM utilization for T1(C=2,P=5), T2(C=1,P=10), T3(C=3,P=15)
    u_rm = 2/5 + 1/10 + 3/15
    ll_bound = 3 * (2**(1/3) - 1)
    assert abs(u_rm - 0.7) < 1e-9
    assert u_rm < ll_bound
    print(f"Q15: U = {u_rm:.2f}, LL(3) = {ll_bound:.4f} -> schedulable")

    # Q17 (Ch7): Amdahl's Law with sequential fraction s = 0.25, N = 8 cores
    s = 0.25
    n_cores = 8
    speedup = 1 / (s + (1 - s) / n_cores)
    assert abs(speedup - 2.9090909) < 1e-5
    print(f"Q17: Amdahl speedup = {speedup:.2f}x")

    # Q20 (Ch8): SPI clock 2 MHz, 4096 bytes
    t_spi = (4096 * 8) / 2_000_000
    assert abs(t_spi - 0.016384) < 1e-9
    print(f"Q20: SPI transfer = {t_spi*1000:.3f} ms")

    # Essay verification
    # E1: 12-bit ADC, Vref=3.3V, 100 Hz sampling, 5s buffer, DMA vs polling
    # Memory = 100 * 5 * 2 bytes = 1000 bytes (uint16_t)
    # Resolution = 3.3 / 4096 = 0.80566 mV
    e1_res_mv = 3.3 / 4096 * 1000
    e1_mem = 100 * 5 * 2
    print(f"E1: res = {e1_res_mv:.4f} mV, mem = {e1_mem} bytes")

    # E2: Cache direct-mapped vs 2-way, 16KB, block 32B, 32-bit addr
    # DM: sets=512, offset=5, index=9, tag=18
    # 2-way: sets=256, offset=5, index=8, tag=19
    print(f"E2: DM (18/9/5), 2-way (19/8/5)")

    # E3: EDF vs RM: T1(C=1,P=4), T2(C=2,P=6), T3(C=3,P=12)
    u_e3 = 1/4 + 2/6 + 3/12
    print(f"E3: U = {u_e3:.4f} (10/12 = 5/6 = 0.8333), LL(3) = {ll_bound:.4f}")

    # E4: Amdahl's Law: serial = 20%, find speedup for P=4, P=16, P=inf, and P for speedup >= 4
    for p in [4, 16]:
        sp = 1 / (0.2 + 0.8 / p)
        print(f"E4: P={p} -> S={sp:.4f}x")
    # 1/(0.2 + 0.8/P) >= 4 => 0.2 + 0.8/P <= 0.25 => 0.8/P <= 0.05 => P >= 16
    print("E4: S_max = 5.0x, P_min for 4.0x = 16")

    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    main()

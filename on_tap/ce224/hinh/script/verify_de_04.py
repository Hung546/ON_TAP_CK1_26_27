"""Verify all numerical calculations in CE224 exam 04 (de_04.json)."""
import math


def main():
    # Q02: PWM on STM32F407 (f_CLK = 84 MHz, PSC = 83, ARR = 999, 35% duty)
    f_clk = 84_000_000
    psc = 83
    arr = 999
    f_pwm = f_clk / ((psc + 1) * (arr + 1))
    ccr_35 = round(0.35 * (arr + 1))
    assert abs(f_pwm - 1000.0) < 1e-9
    assert ccr_35 == 350
    print(f"Q02 PWM: f_pwm={f_pwm:.1f} Hz, CCR(35%)={ccr_35}")

    # Q05: AMAT: hit_time = 1, hit_rate = 0.95, miss_penalty = 40
    hit_time = 1.0
    miss_rate = 1.0 - 0.95
    miss_penalty = 40.0
    amat = hit_time + miss_rate * miss_penalty
    assert abs(amat - 3.0) < 1e-9
    print(f"Q05 AMAT: {amat:.2f} cycles")

    # Q08: GPIO LED resistor: Vdd = 3.3V, Vf = 2.1V, If = 12 mA
    vdd, vf, i_f = 3.3, 2.1, 0.012
    r_led = (vdd - vf) / i_f
    assert abs(r_led - 100.0) < 1e-9
    print(f"Q08 LED R: {r_led:.1f} Ohm")

    # Q11: Little-Endian storage of 0x12345678 at 0x20000000
    val = 0x12345678
    b = val.to_bytes(4, byteorder="little")
    assert b[2] == 0x34
    print(f"Q11 Little-Endian byte[2] = 0x{b[2]:02X}")

    # Q14: RM utilization bound for T1(1,5), T2(2,8), T3(1,20)
    u_rm = 1/5 + 2/8 + 1/20
    u_bound_3 = 3 * (2 ** (1/3) - 1)
    assert abs(u_rm - 0.50) < 1e-9
    assert u_rm <= u_bound_3
    print(f"Q14 RM: U={u_rm:.2f}, bound(3)={u_bound_3:.4f}")

    # Q17: Amdahl: p = 0.75, N = 6
    p17, n17 = 0.75, 6
    s17 = 1 / ((1 - p17) + p17 / n17)
    assert abs(s17 - (1 / 0.375)) < 1e-9
    print(f"Q17 Amdahl: S({n17})={s17:.2f}")

    # Q20: I2C 100 kHz, 1 byte (8 data + 1 ACK = 9 clocks)
    t_i2c_us = (9 / 100_000) * 1e6
    assert abs(t_i2c_us - 90.0) < 1e-9
    print(f"Q20 I2C 1 byte @ 100kHz = {t_i2c_us:.1f} us")

    # E01: 2-way set-associative cache, 32-bit addr, 32 KB data, 32 B/block, write-through
    e1_data = 32 * 1024
    e1_block = 32
    e1_ways = 2
    e1_lines = e1_data // e1_block
    e1_sets = e1_lines // e1_ways
    e1_offset = int(math.log2(e1_block))
    e1_index = int(math.log2(e1_sets))
    e1_tag = 32 - e1_index - e1_offset
    e1_overhead_bits = e1_lines * (e1_tag + 1)  # valid bit only (write-through)
    e1_overhead_bytes = e1_overhead_bits // 8
    assert (e1_lines, e1_sets, e1_tag, e1_index, e1_offset) == (1024, 512, 18, 9, 5)
    assert e1_overhead_bytes == 2432
    print(
        f"E01 Cache 2-way: lines={e1_lines}, sets={e1_sets}, "
        f"Tag={e1_tag}, Index={e1_index}, Offset={e1_offset}, "
        f"overhead={e1_overhead_bits} bits ({e1_overhead_bytes} B)"
    )

    # E02: ADC 10-bit (Vref=3.3V, 10mV/C at 45C) + PWM (84MHz, 20kHz, ARR=419)
    vin = 0.45
    adc_code = round(vin / 3.3 * (2**10 - 1))
    psc_e2 = int(f_clk / (20_000 * (419 + 1))) - 1
    assert adc_code == 140
    assert psc_e2 == 9
    print(f"E02 ADC code(45C)={adc_code}, PWM PSC={psc_e2}")

    # E03: RM & EDF for T1(2,6), T2(2,10), T3(3,15)
    tasks = [(2, 6), (2, 10), (3, 15)]
    u_e3 = sum(c / t for c, t in tasks)
    assert abs(u_e3 - (2/6 + 2/10 + 3/15)) < 1e-9
    assert u_e3 <= u_bound_3
    print(f"E03 RM/EDF: U={u_e3:.4f}, bound(3)={u_bound_3:.4f}")

    # E04: Amdahl: serial = 0.15, p = 0.85
    p_e4 = 0.85
    s_max = 1 / (1 - p_e4)
    s5 = 1 / ((1 - p_e4) + p_e4 / 5)
    n_min = math.ceil(p_e4 / (1/4 - (1 - p_e4)))
    assert abs(s_max - 1/0.15) < 1e-9
    assert abs(s5 - 3.125) < 1e-9
    assert n_min == 9
    print(f"E04 Amdahl: S_max={s_max:.2f}, S(5)={s5:.3f}, N_min(S>=4)={n_min}")

    print("ALL VERIFICATIONS PASSED!")


if __name__ == "__main__":
    main()

"""Verify numerical calculations for CE224 Exam 06 (de_06.json)."""

import math


def verify_all() -> None:
    # MC q02: ADC 10-bit, Vref = 3.3V, code = 775 -> Vin
    vref = 3.3
    code = 775
    vin = code * (vref / 1024)
    assert abs(vin - 2.4976) < 0.01, f"q02 mismatch: {vin}"
    print(f"q02 ADC Vin = {vin:.4f} V (~2.50 V)")

    # MC q03: Timer 168 MHz, PSC = 167, ARR = 1999, CCR = 600 -> f_pwm, duty
    f_clk = 168_000_000
    psc, arr, ccr = 167, 1999, 600
    f_pwm = f_clk / ((psc + 1) * (arr + 1))
    duty = ccr / (arr + 1) * 100
    assert abs(f_pwm - 500.0) < 1e-6 and abs(duty - 30.0) < 1e-6
    print(f"q03 PWM = {f_pwm:.1f} Hz, Duty = {duty:.1f}%")

    # MC q05: AMAT: hit_time = 2 cycles, hit_rate = 0.95, miss_penalty = 40 cycles
    hit_time, hit_rate, miss_penalty = 2, 0.95, 40
    amat = hit_time + (1 - hit_rate) * miss_penalty
    assert abs(amat - 4.0) < 1e-6
    print(f"q05 AMAT = {amat:.2f} cycles")

    # MC q06: Direct-mapped cache 32 KB, block 64 B, 32-bit addr -> offset, index, tag bits
    cache_size = 32 * 1024
    block_size = 64
    num_lines = cache_size // block_size
    offset_bits = int(math.log2(block_size))
    index_bits = int(math.log2(num_lines))
    tag_bits = 32 - offset_bits - index_bits
    assert (offset_bits, index_bits, tag_bits) == (6, 9, 17)
    print(f"q06 Cache bits: offset={offset_bits}, index={index_bits}, tag={tag_bits}")

    # MC q09: UART 8N1, baud = 9600, 120 bytes -> transmission time
    baud = 9600
    bits_per_byte = 1 + 8 + 1
    total_bits = 120 * bits_per_byte
    tx_time_ms = total_bits / baud * 1000
    assert abs(tx_time_ms - 125.0) < 1e-6
    print(f"q09 UART tx time = {tx_time_ms:.2f} ms")

    # MC q12: RMS utilization bound for n=3 tasks
    n = 3
    rms_bound = n * (2 ** (1 / n) - 1)
    assert abs(rms_bound - 0.7798) < 0.001
    print(f"q12 RMS bound (n=3) = {rms_bound * 100:.2f}%")

    # MC q15: Nyquist sampling for signal max freq 4.5 kHz
    f_max = 4500
    f_nyquist = 2 * f_max
    assert f_nyquist == 9000
    print(f"q15 Nyquist = {f_nyquist} Hz")

    # MC q18: Amdahl's Law: speedup of part = 4, fraction = 0.6
    f, s = 0.6, 4.0
    speedup = 1 / ((1 - f) + f / s)
    assert abs(speedup - 1 / 0.55) < 1e-6
    print(f"q18 Amdahl speedup = {speedup:.4f}")

    # MC q21: Power dynamic P = C * V^2 * f, reduce V by 20% (0.8V), keep f same -> ratio
    p_ratio = 0.8 ** 2
    reduction = (1 - p_ratio) * 100
    assert abs(reduction - 36.0) < 1e-6
    print(f"q21 Dynamic power reduction = {reduction:.1f}%")

    # MC q24: MTTF = 4000 h, MTTR = 10 h -> availability
    mttf, mttr = 4000, 10
    avail = mttf / (mttf + mttr) * 100
    assert abs(avail - 99.7506) < 0.01
    print(f"q24 Availability = {avail:.4f}%")

    # Essay e01: RMS schedulability check: T1=(C=1, P=4), T2=(C=2, P=6), T3=(C=2, P=12)
    u = 1 / 4 + 2 / 6 + 2 / 12
    assert abs(u - 0.75) < 1e-6
    print(f"e01 Total utilization U = {u:.4f} (75.00%) <= {rms_bound * 100:.2f}%")

    # Essay e02: I2C/SPI transfer time: SPI 4 MHz, 256 bytes
    spi_clk = 4_000_000
    spi_time_us = (256 * 8) / spi_clk * 1e6
    assert abs(spi_time_us - 512.0) < 1e-6
    print(f"e02 SPI 256B @ 4MHz = {spi_time_us:.1f} us")

    # Essay e03: Battery life: 2400 mAh, sleep 50 uA (99% time), active 40 mA (1% time)
    i_avg_ma = 0.99 * 0.05 + 0.01 * 40.0
    hours = 2400 / i_avg_ma
    days = hours / 24
    print(f"e03 I_avg = {i_avg_ma:.4f} mA, lifetime = {hours:.1f} h ({days:.1f} days)")

    # Essay e04: 2-way set-associative cache 16 KB, block 32 B, 32-bit address
    c2_size = 16 * 1024
    c2_block = 32
    c2_ways = 2
    c2_sets = c2_size // (c2_block * c2_ways)
    off2 = int(math.log2(c2_block))
    idx2 = int(math.log2(c2_sets))
    tag2 = 32 - off2 - idx2
    assert (off2, idx2, tag2) == (5, 8, 19)
    print(f"e04 2-way Cache: sets={c2_sets}, offset={off2}, index={idx2}, tag={tag2}")

    print("ALL VERIFICATIONS PASSED!")


if __name__ == "__main__":
    verify_all()

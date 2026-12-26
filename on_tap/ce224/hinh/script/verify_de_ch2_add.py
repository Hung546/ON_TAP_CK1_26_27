#!/usr/bin/env python3
"""Verify numerical calculations for the 96 newly added MC questions (q25..q40) in de_01..de_06."""

import math


def verify_all() -> None:
    # --- de_01 ---
    # d01_q26 (Ch.2): Address bus 20-bit -> 2^20 bytes = 1 MiB
    assert 2 ** 20 == 1_048_576
    # d01_q28 (Ch.2): PWM T = 2 ms (f = 500 Hz), Ton = 0.7 ms -> D = 35%
    assert abs((0.7 / 2.0) * 100 - 35.0) < 1e-9
    # d01_q30 (Ch.3): AMAT: hit = 1 cycle, miss rate = 8%, miss penalty = 25 cycles -> 1 + 0.08*25 = 3.0 cycles
    amat_d01 = 1 + 0.08 * 25
    assert abs(amat_d01 - 3.0) < 1e-9
    # d01_q36 (Ch.6): RM bound n = 3 -> 3*(2^(1/3) - 1) = 0.7798 (77.98%)
    u_rm3 = 3 * (2 ** (1 / 3) - 1)
    assert abs(u_rm3 - 0.7798) < 0.0005
    # d01_q37 (Ch.7): Amdahl s = 0.2, N = 4 -> 1 / (0.2 + 0.8/4) = 2.5x
    assert abs(1 / (0.2 + 0.8 / 4) - 2.5) < 1e-9

    # --- de_02 ---
    # d02_q26 (Ch.2): Address bus 16-bit, word = 2 bytes -> 2^16 * 2 = 128 KiB
    assert (2 ** 16 * 2) // 1024 == 128
    # d02_q28 (Ch.2): PWM f = 2 kHz, D = 25% -> Ton = 125 us
    t_us = (1 / 2000) * 1e6
    ton_us = t_us * 0.25
    assert abs(t_us - 500.0) < 1e-9 and abs(ton_us - 125.0) < 1e-9
    # d02_q30 (Ch.3): Direct-mapped cache 8 KB, block 64 B, 32-bit addr -> Offset=6, Index=7, Tag=19
    assert (32 - 6 - 7, int(math.log2(8192 // 64)), int(math.log2(64))) == (19, 7, 6)
    # d02_q33 (Ch.4): UART 9600 bps, 8E1 (1+8+1+1 = 11 bits/frame), 960 bytes -> 1.1 s
    t_uart_d02 = (960 * 11) / 9600
    assert abs(t_uart_d02 - 1.1) < 1e-9
    # d02_q36 (Ch.6): Utilization of tasks (1,5), (2,10), (1,4) -> 0.2 + 0.2 + 0.25 = 0.65 (65%)
    u_d02 = 1 / 5 + 2 / 10 + 1 / 4
    assert abs(u_d02 - 0.65) < 1e-9

    # --- de_03 ---
    # d03_q26 (Ch.2): Address bus 22-bit -> 2^22 B = 4 MiB
    assert (2 ** 22) // (1024 ** 2) == 4
    # d03_q28 (Ch.2): PWM T = 10 ms, D = 60% -> Ton = 6 ms, Toff = 4 ms
    assert abs(10 * 0.6 - 6.0) < 1e-9 and abs(10 * 0.4 - 4.0) < 1e-9
    # d03_q29 (Ch.1): ADC 12-bit, Vref = 3.3 V -> LSB = 3.3/4095 ≈ 0.806 mV
    lsb_12 = (3.3 / 4095) * 1000
    assert abs(lsb_12 - 0.8059) < 0.001
    # d03_q32 (Ch.4): LED R = (3.3 - 2.0) / 0.01 = 130 Ohm
    r_led = (3.3 - 2.0) / 0.01
    assert abs(r_led - 130.0) < 1e-9
    # d03_q37 (Ch.7): Amdahl s = 0.1, N = 5 -> 1 / (0.1 + 0.9/5) = 3.57x
    sp_d03 = 1 / (0.1 + 0.9 / 5)
    assert abs(sp_d03 - 3.5714) < 0.001

    # --- de_04 ---
    # d04_q26 (Ch.2): Address bus 26-bit -> 2^26 B = 64 MiB
    assert (2 ** 26) // (1024 ** 2) == 64
    # d04_q28 (Ch.2): PWM f = 400 Hz -> T = 2.5 ms; Ton = 0.5 ms -> D = 20%
    assert abs((1 / 400) * 1000 - 2.5) < 1e-9
    assert abs((0.5 / 2.5) * 100 - 20.0) < 1e-9
    # d04_q30 (Ch.3): AMAT hit=2 cycles, miss=5%, penalty=40 cycles -> 4.0 cycles
    assert abs((2 + 0.05 * 40) - 4.0) < 1e-9
    # d04_q34 (Ch.5): struct { short a; char b; int c; } on 32-bit -> 2 + 1 + 1(pad) + 4 = 8 bytes
    assert 2 + 1 + 1 + 4 == 8
    # d04_q38 (Ch.8): SPI 4 MHz, 8 bytes (64 bits) -> 16 us
    assert abs((8 * 8) / 4e6 * 1e6 - 16.0) < 1e-9

    # --- de_05 ---
    # d05_q26 (Ch.2): Address bus 18-bit -> 2^18 B = 256 KiB
    assert (2 ** 18) // 1024 == 256
    # d05_q28 (Ch.2): PWM T = 4 ms, Ton = 3 ms -> D = 75%
    assert abs((3 / 4) * 100 - 75.0) < 1e-9
    # d05_q29 (Ch.1): ADC 8-bit, Vref = 5.0 V, code = 102 -> 102/255 * 5.0 = 2.0 V
    assert abs((102 / 255) * 5.0 - 2.0) < 1e-9
    # d05_q31 (Ch.3): 4-way cache 32 KB, block 32 B, 32-bit addr -> sets=256 (8b), off=5b, tag=19b
    assert (32 - 8 - 5, int(math.log2(32768 // (32 * 4))), int(math.log2(32))) == (19, 8, 5)
    # d05_q36 (Ch.6): RM bound n = 5 -> 5*(2^(1/5)-1) = 0.7435 (74.35%)
    u_rm5 = 5 * (2 ** (1 / 5) - 1)
    assert abs(u_rm5 - 0.7435) < 0.0005

    # --- de_06 ---
    # d06_q26 (Ch.2): Address bus 28-bit -> 2^28 B = 256 MiB
    assert (2 ** 28) // (1024 ** 2) == 256
    # d06_q28 (Ch.2): PWM f = 1 kHz (T = 1 ms), D = 40% -> Ton = 400 us
    assert abs((1 / 1000) * 1e6 * 0.4 - 400.0) < 1e-9
    # d06_q31 (Ch.3): AMAT hit=1 cycle, miss=4%, penalty=50 -> 3.0 cycles
    assert abs((1 + 0.04 * 50) - 3.0) < 1e-9
    # d06_q34 (Ch.5): struct { char a; char b; short c; int d; } -> 1+1+2+4 = 8 bytes
    assert 1 + 1 + 2 + 4 == 8
    # d06_q37 (Ch.7): Amdahl s = 0.25, N -> inf => max speedup = 4x
    assert abs((1 / 0.25) - 4.0) < 1e-9
    # d06_q39 (Ch.8): UART 57600 bps, 8N1 (10 bits), 2880 B -> 0.5 s
    assert abs((2880 * 10) / 57600 - 0.5) < 1e-9

    print("✔ All new MC calculations across de_01..de_06 verified OK!")


if __name__ == "__main__":
    verify_all()

#!/usr/bin/env python3
"""Verify all numerical calculations in CE224 exam 02 (de_02.json)."""

import math


def verify_mc_calculations() -> None:
    # Q02 (Ch.1): PWM frequency & duty cycle on STM32 timer
    f_tim = 84_000_000
    psc = 83
    arr = 499
    ccr = 125
    f_cnt = f_tim // (psc + 1)
    f_pwm = f_cnt / (arr + 1)
    duty = ccr / (arr + 1)
    assert f_cnt == 1_000_000
    assert abs(f_pwm - 2000.0) < 1e-9
    assert abs(duty - 0.25) < 1e-9

    # Q05 (Ch.3): AMAT with hit time 1 cycle, miss rate 5%, miss penalty 20 cycles
    amat = 1.0 + 0.05 * 20.0
    assert abs(amat - 2.0) < 1e-9

    # Q09 (Ch.4): GPIO current-limiting resistor for LED
    # Vdd = 3.3 V, Vf = 2.0 V, I = 10 mA -> R = (3.3 - 2.0) / 0.01 = 130 ohm
    r_led = (3.3 - 2.0) / 0.010
    assert abs(r_led - 130.0) < 1e-9

    # Q12 (Ch.5): Little-endian byte ordering of 0x12345678
    val = 0x12345678
    le_bytes = val.to_bytes(4, byteorder="little")
    assert list(le_bytes) == [0x78, 0x56, 0x34, 0x12]

    # Q15 (Ch.6): CPU utilization of 2 periodic tasks (1, 5) and (2, 8)
    u = 1 / 5 + 2 / 8
    u_rm2 = 2 * (2 ** 0.5 - 1)
    assert abs(u - 0.45) < 1e-9
    assert u <= u_rm2

    # Q18 (Ch.7): Amdahl speedup with 10% sequential, N = 4 cores
    s = 0.10
    speedup = 1.0 / (s + (1.0 - s) / 4)
    assert abs(speedup - (1.0 / 0.325)) < 1e-9
    assert abs(speedup - 3.0769) < 0.001

    print("MC calculations verified OK:")
    print(f"  PWM: f_cnt={f_cnt} Hz, f_pwm={f_pwm:.0f} Hz, duty={duty*100:.0f}%")
    print(f"  AMAT = {amat:.2f} cycles")
    print(f"  LED resistor = {r_led:.0f} ohm")
    print(f"  Little-endian 0x12345678 = {[f'0x{b:02X}' for b in le_bytes]}")
    print(f"  U = {u:.2f} <= U_RM(2) = {u_rm2:.4f}")
    print(f"  Amdahl (s=0.10, N=4) = {speedup:.4f}x")


def verify_essay_calculations() -> None:
    # Essay 1 (Ch.1 & Ch.3): 12-bit ADC + 4-way set-associative cache
    v_ref = 3.3
    lsb = v_ref / (2 ** 12 - 1)
    v_in = 1.25
    code = round(v_in / lsb)
    assert abs(lsb * 1000 - 0.80586) < 0.001
    assert code == 1551, f"Got {code}"

    cache_size = 64 * 1024
    block_size = 64
    ways = 4
    num_sets = cache_size // (block_size * ways)
    offset_bits = int(math.log2(block_size))
    index_bits = int(math.log2(num_sets))
    tag_bits = 32 - offset_bits - index_bits
    assert num_sets == 256
    assert (tag_bits, index_bits, offset_bits) == (18, 8, 6)

    # Essay 2 (Ch.4): UART 9600 bps, 8E1 (1 start + 8 data + 1 parity + 1 stop = 11 bits)
    baud = 9600
    frame_bits = 1 + 8 + 1 + 1
    n_bytes = 2400
    t_tx = (n_bytes * frame_bits) / baud
    assert abs(t_tx - 2.75) < 1e-9, f"Got {t_tx}"

    # Essay 3 (Ch.6): EDF schedulability for T1(2,5), T2(2,10), T3(4,10)
    tasks = [(2, 5), (2, 10), (4, 10)]
    u_total = sum(c / t for c, t in tasks)
    u_rm3 = 3 * (2 ** (1 / 3) - 1)
    hyperperiod = math.lcm(*(t for _, t in tasks))
    assert abs(u_total - 1.0) < 1e-9
    assert u_total > u_rm3
    assert hyperperiod == 10

    # Simulate EDF on [0, 10)
    jobs = []
    for i, (c, t) in enumerate(tasks):
        for release in range(0, hyperperiod, t):
            jobs.append({"task": i + 1, "release": release, "deadline": release + t, "rem": c})
    timeline = []
    for tick in range(hyperperiod):
        ready = [j for j in jobs if j["release"] <= tick and j["rem"] > 0]
        ready.sort(key=lambda j: (j["deadline"], j["task"]))
        assert ready, f"Unexpected idle at {tick}"
        chosen = ready[0]
        chosen["rem"] -= 1
        timeline.append(f"T{chosen['task']}")
    assert all(j["rem"] == 0 for j in jobs), f"Missed deadline: {jobs}"

    # Essay 4 (Ch.8): CAN arbitration between 0x2A0 and 0x2A8
    id_a, id_b = 0x2A0, 0x2A8
    bits_a, bits_b = f"{id_a:011b}", f"{id_b:011b}"
    first_diff = next(i for i in range(11) if bits_a[i] != bits_b[i])
    assert bits_a[first_diff] == "0" and bits_b[first_diff] == "1"
    bit_pos = 10 - first_diff
    assert bit_pos == 3

    print("Essay calculations verified OK:")
    print(f"  Essay 1: ADC code(1.25V)={code}, 4-way 64KB/64B: Tag={tag_bits}, Index={index_bits}, Offset={offset_bits}")
    print(f"  Essay 2: UART 2400 B @ 9600 8E1 = {t_tx:.2f} s")
    print(f"  Essay 3: U={u_total:.2f} > U_RM(3)={u_rm3:.4f}, H={hyperperiod}, EDF={timeline}")
    print(f"  Essay 4: CAN diff at bit {bit_pos} (0x2A0 wins)")


if __name__ == "__main__":
    verify_mc_calculations()
    verify_essay_calculations()
    print("ALL DE_02 CHECKS PASSED.")

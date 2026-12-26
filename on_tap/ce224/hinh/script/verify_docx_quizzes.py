#!/usr/bin/env python3
"""Verify all calculations, quotas, scope hygiene, and option answers for the 4 CE224 docx-aligned quizzes."""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path

QUIZ_DIR = Path("/home/hung/UIT/CK1/on_tap/ce224/trac_nghiem")
EXAM_DIR = Path("/home/hung/UIT/CK1/on_tap/ce224/de_thi")

FILES = [
    "nhom_01_tin_hieu_phan_cung.json",
    "nhom_02_giao_tiep_fsm.json",
    "nhom_03_thoi_gian_thuc.json",
    "nhom_04_iot_pin_kiem_thu.json",
]

FORBIDDEN_TERMS = [
    r"\bthumb\b",
    r"\bmpu\b",
    r"\bdwt\b",
    r"linker\s*script",
    r"hu\s*(?:&|and|–|-)\s*richard",
    r"\bmesi\b",
    r"\bcan\s*bus\b",
    r"\bfreertos\b",
    r"\bxtask",
    r"\bxqueue",
    r"\bvtask",
    r"\bstm32f407\b",
    r"\bnvic\b",
    r"\bbsrr\b",
    r"\bodr\b",
    r"\bamdahl\b",
    r"\brate\s*monotonic\b",
    r"\bedf\b",
    r"\bmmu\b",
    r"\btlb\b",
]


def load_all() -> dict[str, dict]:
    by_id: dict[str, dict] = {}
    for fname in FILES:
        path = QUIZ_DIR / fname
        data = json.loads(path.read_text(encoding="utf-8"))
        qs = data["questions"]
        assert len(qs) == 32, f"{fname}: expected 32 questions, got {len(qs)}"
        assert data["meta"]["total_questions"] == 32, f"{fname}: bad total_questions"

        ans = Counter(q["answer_index"] for q in qs)
        lvl = Counter(q["level"] for q in qs)
        assert ans == {0: 8, 1: 8, 2: 8, 3: 8}, f"{fname}: unbalanced answers {ans}"
        assert lvl == {"nhan_biet": 12, "hieu_ap_dung": 12, "van_dung": 8}, f"{fname}: bad levels {lvl}"

        # Longest-option bias check
        longest_correct = 0
        for q in qs:
            opts = q["options"]
            ai = q["answer_index"]
            lens = [len(o) for o in opts]
            if lens[ai] == max(lens) and lens.count(max(lens)) == 1:
                longest_correct += 1
            by_id[q["id"]] = q

            # Out-of-scope check across question + options + explanation
            blob = " ".join([q["question"], *opts, q["explanation"], q["topic"]]).lower()
            for pat in FORBIDDEN_TERMS:
                assert not re.search(pat, blob), f"{q['id']}: forbidden term matched /{pat}/"

        bias_ratio = longest_correct / len(qs)
        print(f"[CHECK] {fname}: 32 Q | ans=8/8/8/8 | lvl=12/12/8 | longest_correct={longest_correct}/32 ({bias_ratio:.1%})")
        assert bias_ratio <= 0.45, f"{fname}: longest-option bias {bias_ratio:.1%} > 45%"
    return by_id


def check_no_verbatim_overlap(by_id: dict[str, dict]) -> None:
    orig_stems = set()
    for ename in ("de_a_goc.json", "de_b_goc.json"):
        data = json.loads((EXAM_DIR / ename).read_text(encoding="utf-8"))
        for q in data.get("multiple_choice", []):
            orig_stems.add(q["question"].strip().lower())
    for qid, q in by_id.items():
        assert q["question"].strip().lower() not in orig_stems, f"{qid}: verbatim duplicate of original exam!"
    print(f"[CHECK] No verbatim overlap with {len(orig_stems)} original De A/B questions.")


def simulate_dm_cache(addrs: list[int], block_size: int, num_lines: int) -> tuple[int, int]:
    lines: dict[int, int] = {}
    hits = misses = 0
    for a in addrs:
        block = a // block_size
        line = block % num_lines
        if lines.get(line) == block:
            hits += 1
        else:
            misses += 1
            lines[line] = block
    return misses, hits


def ans_text(by_id: dict[str, dict], qid: str) -> str:
    q = by_id[qid]
    assert q["verified_by_script"] is True, f"{qid}: expected verified_by_script=True"
    return q["options"][q["answer_index"]]


def verify_nhom_01(by_id: dict[str, dict]) -> int:
    count = 0
    # n1_q05: 10-bit ADC levels & range
    assert 2**10 == 1024 and 2**10 - 1 == 1023
    assert "1024" in ans_text(by_id, "ce224_n1_q05") and "0 đến 1023" in ans_text(by_id, "ce224_n1_q05")
    count += 1

    # n1_q13: GPIO 11001010
    val = 0b11001010
    high_bits = [b for b in range(8) if (val >> b) & 1]
    assert high_bits == [1, 3, 6, 7]
    assert ans_text(by_id, "ce224_n1_q13") == "1, 3, 6, 7"
    count += 1

    # n1_q16: 12-bit ADC, Vref=3.072 V, noise=4.5 mV
    q_mv = (3.072 / 4096) * 1000
    assert math.isclose(q_mv, 0.75)
    steps = 4.5 / q_mv
    assert math.isclose(steps, 6.0)
    assert "6 bước" in ans_text(by_id, "ce224_n1_q16")
    count += 1

    # n1_q17: 10-bit ADC, Vref=4.096 V, Vin=2.055 V, floor
    q_v = 4.096 / (2**10)
    code = min(max(math.floor(2.055 / q_v), 0), 2**10 - 1)
    assert code == 513
    assert ans_text(by_id, "ce224_n1_q17") == "513"
    count += 1

    # n1_q18: 200 samples/s * 15 s * 2 bytes
    total_bytes = 200 * 15 * 2
    assert total_bytes == 6000
    assert "6000 byte" in ans_text(by_id, "ce224_n1_q18")
    count += 1

    # n1_q19: (249 + 11) mod 256
    assert (249 + 11) % 256 == 4
    assert ans_text(by_id, "ce224_n1_q19") == "4"
    count += 1

    # n1_q20: (1040 - 280) * 0.5 us
    assert (1040 - 280) * 0.5 == 380.0
    assert "380 µs" in ans_text(by_id, "ce224_n1_q20")
    count += 1

    # n1_q21: 1 MHz, period=400 ticks, high=140 ticks
    t_us = 400 * 1.0
    f_khz = 1000.0 / t_us
    duty = 140 / 400 * 100
    assert math.isclose(f_khz, 2.5) and math.isclose(duty, 35.0)
    assert "2,5 kHz" in ans_text(by_id, "ce224_n1_q21") and "35%" in ans_text(by_id, "ce224_n1_q21")
    count += 1

    # n1_q22: direct-mapped cache 8 lines, block 16B, addr 215
    blk = 215 // 16
    line = blk % 8
    assert blk == 13 and line == 5
    assert "Khối 13, dòng 5" in ans_text(by_id, "ce224_n1_q22")
    count += 1

    # n1_q23: 128B sequential / 32B block from boundary
    assert 128 // 32 == 4
    assert "4 lần trượt" in ans_text(by_id, "ce224_n1_q23")
    count += 1

    # n1_q24: 800 reads, 56 misses -> hit rate
    hr = (800 - 56) / 800 * 100
    assert math.isclose(hr, 93.0)
    assert ans_text(by_id, "ce224_n1_q24") == "93%"
    count += 1

    # n1_q26: 8-bit timer, tick=2us, rise=240, fall=24, next_rise=84
    t_high_ticks = (24 - 240) % 256
    t_per_ticks = (84 - 240) % 256
    assert t_high_ticks == 40 and t_per_ticks == 100
    assert t_per_ticks * 2 == 200 and math.isclose(t_high_ticks / t_per_ticks * 100, 40.0)
    assert "200 µs" in ans_text(by_id, "ce224_n1_q26") and "40%" in ans_text(by_id, "ce224_n1_q26")
    count += 1

    # n1_q27: 12-bit ADC Vref=4.096, Vin=4.200 clipped
    clipped = min(max(math.floor(4.200 / (4.096 / 4096)), 0), 4095)
    assert clipped == 4095
    assert "4095" in ans_text(by_id, "ce224_n1_q27")
    count += 1

    # n1_q28: cache 4 lines, 16B block, seq [4, 9, 20, 68, 4]
    m, h = simulate_dm_cache([4, 9, 20, 68, 4], 16, 4)
    assert (m, h) == (4, 1)
    assert "4 lần trượt" in ans_text(by_id, "ce224_n1_q28") and "1 lần trúng" in ans_text(by_id, "ce224_n1_q28")
    count += 1

    # n1_q29: cache 4 lines, 16B block, seq [12, 15, 33, 35, 13]
    m, h = simulate_dm_cache([12, 15, 33, 35, 13], 16, 4)
    assert (m, h) == (2, 3)
    assert "3 lần trúng" in ans_text(by_id, "ce224_n1_q29")
    count += 1

    # n1_q30: AMAT = 3 + (3/5)*40
    amat = 3 + (3 / 5) * 40
    assert math.isclose(amat, 27.0)
    assert "27 ns" in ans_text(by_id, "ce224_n1_q30")
    count += 1

    # n1_q31: 2 + mr*50 <= 7 -> hr >= 90%
    mr_max = (7 - 2) / 50
    hr_min = (1 - mr_max) * 100
    assert math.isclose(hr_min, 90.0)
    assert ans_text(by_id, "ce224_n1_q31") == "90%"
    count += 1

    # n1_q32: 2 ch * 500 sps * 2 bytes = 2000 B/s, 20000 B -> 10 s
    assert 20000 / (2 * 500 * 2) == 10.0
    assert "10 giây" in ans_text(by_id, "ce224_n1_q32")
    count += 1

    return count


def verify_nhom_02(by_id: dict[str, dict]) -> int:
    count = 0
    # n2_q13: UART 8N1 30 bytes at 19200 bit/s
    t_ms = (30 * 10) / 19200 * 1000
    assert math.isclose(t_ms, 15.625)
    assert "15,625 ms" in ans_text(by_id, "ce224_n2_q13")
    count += 1

    # n2_q14: SPI full-duplex 6 bytes -> 48 clocks
    assert 6 * 8 == 48
    assert "48 xung" in ans_text(by_id, "ce224_n2_q14")
    count += 1

    # n2_q15: SPI 40 bytes at 2 MHz
    t_us = (40 * 8) / 2e6 * 1e6
    assert math.isclose(t_us, 160.0)
    assert "160 µs" in ans_text(by_id, "ce224_n2_q15")
    count += 1

    # n2_q16: 5 SPI slaves -> 5 CS
    assert 3 + 1 + 1 == 5
    assert "5 chân CS" in ans_text(by_id, "ce224_n2_q16")
    count += 1

    # n2_q17: 72 bytes / 1600 B/s = 45 ms
    t_ms = 72 / 1600 * 1000
    assert math.isclose(t_ms, 45.0)
    assert "45 ms" in ans_text(by_id, "ce224_n2_q17")
    count += 1

    # n2_q18: payload 54 / (54+10+2)
    ratio = 54 / (54 + 10 + 2) * 100
    assert math.isclose(ratio, 81.8181818, abs_tol=0.01)
    assert "81,8%" in ans_text(by_id, "ce224_n2_q18")
    count += 1

    # n2_q19: bus X=18, Y=14, Z=11
    assert 18 + 14 + 11 == 43
    assert "43 µs" in ans_text(by_id, "ce224_n2_q19")
    count += 1

    # n2_q20: I2C 5 bytes * 9 clock at 100 kHz
    t_us = (5 * 9) / 100_000 * 1e6
    assert math.isclose(t_us, 450.0)
    assert "450 µs" in ans_text(by_id, "ce224_n2_q20")
    count += 1

    # n2_q21: FIFO simulation
    q = ["K", "L", "M", "N"]
    q.pop(0); q.pop(0)
    q.extend(["O", "P"])
    q.pop(0)
    assert q[0] == "N"
    assert ans_text(by_id, "ce224_n2_q21") == "N"
    count += 1

    # n2_q22: ring buffer size 12, write=9, +7
    assert (9 + 7) % 12 == 4
    assert "Ô 4" in ans_text(by_id, "ce224_n2_q22")
    count += 1

    # n2_q23: FSM cycle 4 states, start S2 (2), +11
    assert (2 + 11) % 4 == 1
    assert ans_text(by_id, "ce224_n2_q23") == "S1"
    count += 1

    # n2_q27: 48B UART 8N1 @ 9600 vs SPI @ 200 kHz
    t_uart = (48 * 10) / 9600 * 1000
    t_spi = (48 * 8) / 200_000 * 1000
    assert math.isclose(t_uart, 50.0) and math.isclose(t_spi, 1.92)
    assert "50 ms" in ans_text(by_id, "ce224_n2_q27") and "1,92 ms" in ans_text(by_id, "ce224_n2_q27")
    count += 1

    # n2_q28: 18B UART 8N1 in <= 30% of 50 ms
    baud_min = (18 * 10) / (0.30 * 0.050)
    assert math.isclose(baud_min, 12000.0)
    assert "12 000 bit/s" in ans_text(by_id, "ce224_n2_q28")
    count += 1

    # n2_q29: I2C 8 bytes * 9 clock @ 400 kHz every 2 ms
    t_ms = (8 * 9) / 400_000 * 1000
    util = t_ms / 2 * 100
    assert math.isclose(t_ms, 0.18) and math.isclose(util, 9.0)
    assert "9,0%" in ans_text(by_id, "ce224_n2_q29")
    count += 1

    # n2_q30: double buffer 100 samples at 500 sps
    assert 100 / 500 * 1000 == 200.0
    assert "200 ms" in ans_text(by_id, "ce224_n2_q30")
    count += 1

    # n2_q31: UART 8N1 115200 bps, 48B frame with 42B payload
    goodput = (115200 / 10) * (42 / 48)
    assert math.isclose(goodput, 10080.0)
    assert "10 080 byte/s" in ans_text(by_id, "ce224_n2_q31")
    count += 1

    # n2_q32: ring buffer 8, w=2, +5 -3 +4
    w_new = (2 + 5 + 4) % 8
    count_in = 5 - 3 + 4
    assert w_new == 3 and count_in == 6
    assert "tại 3" in ans_text(by_id, "ce224_n2_q32") and "6 phần tử" in ans_text(by_id, "ce224_n2_q32")
    count += 1

    return count


def verify_nhom_03(by_id: dict[str, dict]) -> int:
    count = 0
    # n3_q13: 4 + max(2,6,9) = 13
    assert 4 + max(2, 6, 9) == 13
    assert "13 ms" in ans_text(by_id, "ce224_n3_q13")
    count += 1

    # n3_q14: jitter
    actual = [0, 22, 37, 61, 80]
    ideal = [0, 20, 40, 60, 80]
    jitter = max(abs(a - i) for a, i in zip(actual, ideal))
    assert jitter == 3
    assert "3 ms" in ans_text(by_id, "ce224_n3_q14")
    count += 1

    # n3_q15: R = 5 + 4 = 9 <= 10 (slack 1)
    assert 5 + 4 == 9 and 10 - 9 == 1
    assert "R = 9 ms" in ans_text(by_id, "ce224_n3_q15") and "dư 1 ms" in ans_text(by_id, "ce224_n3_q15")
    count += 1

    # n3_q16: 50 * 3.5 ms / 1000 ms
    assert math.isclose(50 * 3.5 / 10, 17.5)
    assert "17,5%" in ans_text(by_id, "ce224_n3_q16")
    count += 1

    # n3_q17: 40 - 13 = 27
    assert 40 - 13 == 27
    assert "27 ms" in ans_text(by_id, "ce224_n3_q17")
    count += 1

    # n3_q18: lost update from 25 -> 26
    assert 25 + 1 == 26
    assert ans_text(by_id, "ce224_n3_q18") == "26"
    count += 1

    # n3_q19: max(12, 7) + 3 = 15
    assert max(12, 7) + 3 == 15
    assert "15 ms" in ans_text(by_id, "ce224_n3_q19")
    count += 1

    # n3_q20: 24 + 96 / 4 = 48
    assert 24 + 96 / 4 == 48
    assert "48 ms" in ans_text(by_id, "ce224_n3_q20")
    count += 1

    # n3_q21: max(3, 9, 5) = 9
    assert max(3, 9, 5) == 9
    assert "9 ms/mẫu" in ans_text(by_id, "ce224_n3_q21")
    count += 1

    # n3_q22: U = 2/10 + 3/15 + 6/30 = 0.60
    u = (2 / 10 + 3 / 15 + 6 / 30) * 100
    assert math.isclose(u, 60.0)
    assert ans_text(by_id, "ce224_n3_q22") == "60%"
    count += 1

    # n3_q23: D_abs = 14 + 18 = 32, slack = 2
    assert 14 + 18 == 32 and 32 - 30 == 2
    assert "32 ms" in ans_text(by_id, "ce224_n3_q23") and "dư 2 ms" in ans_text(by_id, "ce224_n3_q23")
    count += 1

    # n3_q24: throughput = 1 / 0.008 = 125
    assert math.isclose(1000 / max(4, 8), 125.0)
    assert "125 mẫu/s" in ans_text(by_id, "ce224_n3_q24")
    count += 1

    # n3_q25: A(r=0, C=5, D=8, T=12), B(r=2, C=4, T=16)
    u = (5 / 12 + 4 / 16) * 100
    r_a = 5 + 4
    assert math.isclose(u, 66.6667, abs_tol=0.05) and r_a == 9 and r_a - 8 == 1
    assert "66,7%" in ans_text(by_id, "ce224_n3_q25") and "9 ms" in ans_text(by_id, "ce224_n3_q25")
    count += 1

    # n3_q26: max C_B = 8 - 5 = 3
    assert 8 - 5 == 3
    assert "3 ms" in ans_text(by_id, "ce224_n3_q26")
    count += 1

    # n3_q27: pipeline (2,5,4), 6 samples
    t6 = (2 + 5 + 4) + (6 - 1) * max(2, 5, 4)
    assert t6 == 36
    assert "36 ms" in ans_text(by_id, "ce224_n3_q27")
    count += 1

    # n3_q28: pipeline (3,4,5), 5 samples
    t5 = (3 + 4 + 5) + (5 - 1) * max(3, 4, 5)
    assert max(3, 4, 5) == 5 and t5 == 32
    assert "5 ms" in ans_text(by_id, "ce224_n3_q28") and "32 ms" in ans_text(by_id, "ce224_n3_q28")
    count += 1

    # n3_q29: seq vs pipeline for (2,7,3), 4 samples
    seq = 4 * (2 + 7 + 3)
    pipe = (2 + 7 + 3) + 3 * max(2, 7, 3)
    assert seq - pipe == 15
    assert "15 ms" in ans_text(by_id, "ce224_n3_q29")
    count += 1

    # n3_q32: 15 + 60/p <= 27 -> p >= 5
    p_min = math.ceil(60 / (27 - 15))
    assert p_min == 5
    assert "5 lõi" in ans_text(by_id, "ce224_n3_q32")
    count += 1

    return count


def verify_nhom_04(by_id: dict[str, dict]) -> int:
    count = 0
    # n4_q13: 4 * 45 = 180 rec * 25B = 4500 B
    assert 4 * 45 == 180 and 180 * 25 == 4500
    assert "180 bản ghi" in ans_text(by_id, "ce224_n4_q13") and "4500 byte" in ans_text(by_id, "ce224_n4_q13")
    count += 1

    # n4_q14: received [112, 113, 115, 118, 119]
    rx = {112, 113, 115, 118, 119}
    missing = set(range(112, 120)) - rx
    assert missing == {114, 116, 117} and len(missing) == 3
    assert "3 bản tin" in ans_text(by_id, "ce224_n4_q14")
    count += 1

    # n4_q15: 4 nodes * (1000/250) pkt/s * 60 B = 960 B/s
    assert 4 * (1000 // 250) * 60 == 960
    assert "960 byte/s" in ans_text(by_id, "ce224_n4_q15")
    count += 1

    # n4_q16: 180 / (8 - 2) = 30 s
    assert 180 / (8 - 2) == 30
    assert "30 s" in ans_text(by_id, "ce224_n4_q16")
    count += 1

    # n4_q17: (30*2 + 1*18) / 20 = 3.9 mA
    iavg = (30 * 2 + 1 * 18) / 20
    assert math.isclose(iavg, 3.9)
    assert "3,9 mA" in ans_text(by_id, "ce224_n4_q17")
    count += 1

    # n4_q18: 600 mAh / 120 h = 5 mA
    assert 600 / 120 == 5
    assert "5 mA" in ans_text(by_id, "ce224_n4_q18")
    count += 1

    # n4_q19: (10*1 + 35*1 + 0.5*8)/10 = 4.9 mA; 980 / 4.9 = 200 h
    iavg = (10 * 1 + 35 * 1 + 0.5 * 8) / 10
    assert math.isclose(iavg, 4.9) and math.isclose(980 / iavg, 200.0)
    assert "200 giờ" in ans_text(by_id, "ce224_n4_q19")
    count += 1

    # n4_q20: 15*3 + 4 + 2 = 51 ms
    assert 15 * 3 + 4 + 2 == 51
    assert "51 ms" in ans_text(by_id, "ce224_n4_q20")
    count += 1

    # n4_q21: 40 + 3*50 = 190 pkt * 16 B = 3040 B
    pkts = 40 + 3 * 50
    assert pkts == 190 and pkts * 16 == 3040
    assert "190 gói" in ans_text(by_id, "ce224_n4_q21") and "3040 byte" in ans_text(by_id, "ce224_n4_q21")
    count += 1

    # n4_q22: cycle 15 s -> 4 msg/min, sleep 13/15 = 86.7%
    assert 60 / 15 == 4 and math.isclose(13 / 15 * 100, 86.6667, abs_tol=0.05)
    assert "4 bản tin/phút" in ans_text(by_id, "ce224_n4_q22") and "86,7%" in ans_text(by_id, "ce224_n4_q22")
    count += 1

    # n4_q23: 25*2 + 5 + 4 = 59 > 55 by 4 ms
    rmax = 25 * 2 + 5 + 4
    assert rmax == 59 and rmax - 55 == 4
    assert "59 ms" in ans_text(by_id, "ce224_n4_q23") and "vượt hạn 4 ms" in ans_text(by_id, "ce224_n4_q23")
    count += 1

    # n4_q24: 150 + 3*20 - 7*20 = 70
    assert 150 + 3 * 20 - 7 * 20 == 70
    assert "70 gói" in ans_text(by_id, "ce224_n4_q24")
    count += 1

    # n4_q25: net = 300/25 = 12, send = 16 pkt/s, 16*20 = 320 B/s
    send_pkt = 300 / 25 + 4
    assert send_pkt == 16 and send_pkt * 20 == 320
    assert "16 gói/s" in ans_text(by_id, "ce224_n4_q25") and "320 byte/s" in ans_text(by_id, "ce224_n4_q25")
    count += 1

    # n4_q26: save_tx = 20 mA*s vs save_sleep = 3.2 mA*s
    assert math.isclose(40 * 0.5 * 1, 20.0) and math.isclose(0.8 * 0.5 * 8, 3.2)
    assert "20 mA·s" in ans_text(by_id, "ce224_n4_q26") and "3,2 mA·s" in ans_text(by_id, "ce224_n4_q26")
    count += 1

    # n4_q27: (12*1 + 36*1 + 0.5*28)/30 = 62/30 = 2.0667
    iavg = (12 * 1 + 36 * 1 + 0.5 * 28) / 30
    assert math.isclose(iavg, 2.0667, abs_tol=0.001)
    assert "2,067 mA" in ans_text(by_id, "ce224_n4_q27")
    count += 1

    # n4_q28: 3T + 6 + 3 <= 60 -> T <= 17
    t_max = math.floor((60 - 6 - 3) / 3)
    assert t_max == 17
    assert "17 ms" in ans_text(by_id, "ce224_n4_q28")
    count += 1

    # n4_q29: 2T + 5 + 4 <= 48 -> T <= 19.5 -> 19
    t_max = math.floor((48 - 5 - 4) / 2)
    assert t_max == 19
    assert "19 ms" in ans_text(by_id, "ce224_n4_q29")
    count += 1

    # n4_q30: 5 * 2 * 40 * 30 = 12000 B
    assert 5 * (1000 // 500) * 40 * 30 == 12000
    assert "12 000 byte" in ans_text(by_id, "ce224_n4_q30")
    count += 1

    # n4_q31: 120 + (3-2)*30 = 150
    assert 120 + (3 - 2) * 30 == 150
    assert "150 gói" in ans_text(by_id, "ce224_n4_q31")
    count += 1

    # n4_q32: 40*t + 0.8*(10-t) <= 48 -> t <= 40/39.2 = 1.0204 s
    t_max = (4.8 * 10 - 0.8 * 10) / (40 - 0.8)
    assert math.isclose(t_max, 1.0204, abs_tol=0.001)
    assert "1,02 s" in ans_text(by_id, "ce224_n4_q32")
    count += 1

    return count


def main() -> None:
    by_id = load_all()
    check_no_verbatim_overlap(by_id)
    c1 = verify_nhom_01(by_id)
    c2 = verify_nhom_02(by_id)
    c3 = verify_nhom_03(by_id)
    c4 = verify_nhom_04(by_id)
    total_verified = sum(1 for q in by_id.values() if q.get("verified_by_script"))
    checked = c1 + c2 + c3 + c4
    assert checked == total_verified, f"Checked {checked} != flagged {total_verified}"
    print(f"ALL {checked} CALCULATED QUESTIONS VERIFIED (N1={c1}, N2={c2}, N3={c3}, N4={c4}) — PASS 100%!")


if __name__ == "__main__":
    main()

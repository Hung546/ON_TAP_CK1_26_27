#!/usr/bin/env python3
"""Verify math, essay calculations, structure, uniqueness, and scope for de_luyen_01..04."""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

DE_DIR = Path("/home/hung/UIT/CK1/on_tap/ce224/de_thi")
EXAMS = [f"de_luyen_0{i}" for i in range(1, 5)]
REF_EXAMS = ["de_a_goc", "de_b_goc"]

FORBIDDEN_PATTERNS = [
    r"\bThumb\b",
    r"\bMPU\b",
    r"\bDWT\b",
    r"linker\s*script",
    r"\.bss\b",
    r"\.rodata\b",
    r"Hu\s*&\s*Richard",
    r"Hu-TC",
    r"\bMESI\b",
    r"\bCAN\b",
    r"FreeRTOS",
    r"\bxTask",
    r"\bvTask",
    r"\bxSemaphore",
    r"\bxQueue",
    r"Liu[\s-]Layland",
    r"69[,.]3\s*%",
    r"\bEDF\b",
    r"\bRMS\b",
    r"Rate\s+Monotonic",
    r"\bAmdahl\b",
]


def load_exam(name: str) -> dict:
    return json.loads((DE_DIR / f"{name}.json").read_text(encoding="utf-8"))


def norm_text(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", s.lower())).strip()


def extract_cd(topic: str) -> int:
    m = re.search(r"\(CĐ\s*(\d+)\)", topic)
    assert m, f"Cannot extract CĐ number from topic: {topic!r}"
    return int(m.group(1))


def assert_opt(qmap: dict[str, dict], qid: str, expected_substr: str) -> None:
    q = qmap[qid]
    chosen = q["options"][q["answer_index"]]
    assert expected_substr in chosen, f"{qid}: expected {expected_substr!r} in {chosen!r}"


def verify_calculations(qmaps: dict[str, dict[str, dict]]) -> int:
    checked = 0

    def chk(exam: str, qid: str, cond: bool, expected: str) -> None:
        nonlocal checked
        assert cond, f"{exam}/{qid}: formula check failed"
        assert_opt(qmaps[exam], qid, expected)
        checked += 1

    # --- DE LUYEN 01 ---
    e = "de_luyen_01"
    chk(e, "ce224_dl01_q01", abs(5.0 * 0.6 - 3.0) < 1e-9, "0–3,0 V")
    chk(e, "ce224_dl01_q02", int("11001010", 2) == 202, "202")
    q_step = 4.096 / (2 ** 10)
    chk(e, "ce224_dl01_q03", math.floor(1.203 / q_step) == 300, "300")
    chk(e, "ce224_dl01_q04", 200 * 5 * 2 == 2000, "2000 byte")
    chk(e, "ce224_dl01_q05", ((35 - 240) % 256) * 2 == 102, "102 µs")
    chk(e, "ce224_dl01_q08", abs(2 + 0.10 * 40 - 6.0) < 1e-9, "6 ns")
    chk(e, "ce224_dl01_q09", abs((12 * 10 / 9600) * 1000 - 12.5) < 1e-9, "12,5 ms")
    chk(e, "ce224_dl01_q10", abs((4 * 9 / 100_000) * 1e6 - 360) < 1e-9, "360 µs")
    chk(e, "ce224_dl01_q12", abs((10 * 8 / 2_000_000) * 1e6 - 40) < 1e-9, "40 µs")
    chk(e, "ce224_dl01_q17", (13 + 6) % 16 == 3, "3")
    chk(e, "ce224_dl01_q19", 5 + 4 == 9 and 9 > 8, "9 ms")
    chk(e, "ce224_dl01_q24", (2 + 5 + 3) + (4 - 1) * max(2, 5, 3) == 25, "25 ms")
    chk(e, "ce224_dl01_q25", 4 + 6 == 10, "10 ms")
    chk(e, "ce224_dl01_q26", 180 / (9 - 3) == 30, "30 s")
    sav_tx = (40 / 2) * 1
    sav_meas = (10 / 2) * 1
    sav_sleep = (0.5 / 2) * 8
    chk(e, "ce224_dl01_q28", sav_tx > sav_meas > sav_sleep, "dòng gửi")
    chk(e, "ce224_dl01_q29", 15 * 2 + 4 + 3 == 37, "37 ms")

    # --- DE LUYEN 02 ---
    e = "de_luyen_02"
    q_step = 3.072 / (2 ** 12)
    chk(e, "ce224_dl02_q03", abs(0.003 / q_step - 4.0) < 1e-9, "4 bước")
    q_step = 4.096 / (2 ** 10)
    chk(e, "ce224_dl02_q04", abs(250 * q_step - 1.000) < 1e-9 and abs(251 * q_step - 1.004) < 1e-9, "[1,000 V; 1,004 V)")
    T_us = 800 * 0.5
    chk(e, "ce224_dl02_q05", abs(1000 / T_us - 2.5) < 1e-9 and abs(300 / 800 * 100 - 37.5) < 1e-9, "2,5 kHz và 37,5%")
    lines = [None] * 4
    misses = 0
    for addr in [2, 7, 18, 66, 2]:
        blk = addr // 16
        idx = blk % 4
        if lines[idx] != blk:
            misses += 1
            lines[idx] = blk
    chk(e, "ce224_dl02_q07", misses == 4, "4")
    chk(e, "ce224_dl02_q09", abs((24 * 10 / 38_400) * 1000 - 6.25) < 1e-9, "6,25 ms")
    chk(e, "ce224_dl02_q12", abs(40 / (40 + 10) * 100 - 80) < 1e-9, "80%")
    chk(e, "ce224_dl02_q13", 15 + 10 == 25, "25 µs")
    chk(e, "ce224_dl02_q16", (2 + 7) % 4 == 1, "S1")
    chk(e, "ce224_dl02_q17", max(abs(a - b) for a, b in zip([0, 22, 37, 61], [0, 20, 40, 60])) == 3, "3 ms")
    chk(e, "ce224_dl02_q18", abs((25 * 2) / 1000 * 100 - 5.0) < 1e-9, "5%")
    chk(e, "ce224_dl02_q19", 40 - 11 == 29, "29 ms")
    chk(e, "ce224_dl02_q23", abs(20 + 80 / 4 - 40) < 1e-9, "40 ms")
    chk(e, "ce224_dl02_q25", abs(120 / 20 + 4 - 10) < 1e-9, "10 gói/s")
    chk(e, "ce224_dl02_q27", abs((12 * 1 + 36 * 1 + 0.5 * 18) / 20 - 2.85) < 1e-9, "2,85 mA")
    chk(e, "ce224_dl02_q29", math.floor((50 - 7) / 2) == 21, "21 ms")

    # --- DE LUYEN 03 ---
    e = "de_luyen_03"
    chk(e, "ce224_dl03_q03", 50 * 2 * 3600 == 360_000, "360 000 byte")
    chk(e, "ce224_dl03_q05", ((15 - 250) % 256) * 1 == 21, "21 µs")
    chk(e, "ce224_dl03_q06", (270 - 120) * 4 == 600, "600 µs")
    chk(e, "ce224_dl03_q07", (4 // 16) % 4 == (68 // 16) % 4, "4 và 68")
    chk(e, "ce224_dl03_q08", abs((800 - 48) / 800 * 100 - 94) < 1e-9, "94%")
    chk(e, "ce224_dl03_q09", abs((64 / 1600) * 1000 - 40) < 1e-9, "40 ms")
    chk(e, "ce224_dl03_q10", abs((8 * 9 / 400_000) * 1e6 - 180) < 1e-9, "180 µs")
    chk(e, "ce224_dl03_q14", 5 * 10 == 50, "50 bit")
    fifo = ["A", "B", "C", "D"]
    fifo = fifo[2:]
    fifo.append("E")
    fifo = fifo[1:]
    chk(e, "ce224_dl03_q16", fifo[0] == "D", "D")
    chk(e, "ce224_dl03_q18", 4 + max(3, 6, 5) == 10, "10 ms")
    chk(e, "ce224_dl03_q19", 10 - (5 + 4) == 1, "dư 1 ms")
    chk(e, "ce224_dl03_q23", max(9, 6) + 3 == 12, "12 ms")
    chk(e, "ce224_dl03_q24", max(2, 3, 4) == 4, "4 ms")
    chk(e, "ce224_dl03_q25", 50 + 5 * 40 == 250, "250 bản ghi")
    chk(e, "ce224_dl03_q26", 4 * (1000 // 250) * 50 == 800, "800 byte/s")
    chk(e, "ce224_dl03_q27", abs(1000 / 2.5 - 400) < 1e-9, "400 giờ")
    chk(e, "ce224_dl03_q28", abs((18 * 1 + 1 * 4) / 5 - 4.4) < 1e-9, "4,4 mA")

    # --- DE LUYEN 04 ---
    e = "de_luyen_04"
    chk(e, "ce224_dl04_q03", min(max(math.floor(2.65 / 0.01), 0), 255) == 255, "255")
    chk(e, "ce224_dl04_q04", 240 * 2 == 480 and 480 - 360 == 120, "480 byte")
    chk(e, "ce224_dl04_q05", (1019 + 12) % 1024 == 7, "7")
    chk(e, "ce224_dl04_q07", 128 // 32 == 4, "4")
    chk(e, "ce224_dl04_q08", abs((1 + 0.12 * 25) - (1 + 0.04 * 25) - 2.0) < 1e-9, "2 ns")
    chk(e, "ce224_dl04_q09", abs((144 / 36_000) * 1000 - 4.0) < 1e-9, "4 ms")
    chk(e, "ce224_dl04_q10", 4 * 8 == 32, "32")
    chk(e, "ce224_dl04_q11", abs(16 / (16 + 16) * 100 - 50) < 1e-9, "50%")
    chk(e, "ce224_dl04_q16", (8 + 4) % 10 == 2, "2")
    # Task A: 0..3 (left 1), B: 3..5, A: 5..6 => finish 6 == D=6
    chk(e, "ce224_dl04_q17", 4 + 2 == 6, "6 ms")
    chk(e, "ce224_dl04_q18", abs((2 / 10 + 6 / 20) * 100 - 50) < 1e-9, "50%")
    chk(e, "ce224_dl04_q20", max(abs(a - b) for a, b in zip([0, 13, 18, 30], [0, 10, 20, 30])) == 3, "3 ms")
    chk(e, "ce224_dl04_q23", 3 + 7 + 5 == 15, "15 ms")
    chk(e, "ce224_dl04_q24", (4 + 9) + (3 - 1) * max(4, 9) == 31, "31 ms")
    chk(e, "ce224_dl04_q26", 107 - 103 - 1 == 3, "3 gói")
    chk(e, "ce224_dl04_q27", 60 // (1 + 1 + 18) == 3, "3 bản tin")

    return checked


def verify_essays() -> None:
    # Essay 01: Conveyor counter + periodic capture + UART 8N1
    n_max = 80 * 0.250
    assert n_max == 20
    bits_min = math.ceil(math.log2(int(n_max) + 1))
    assert bits_min == 5
    bits_uart = 12 * 10
    assert bits_uart == 120
    t_uart_ms = (bits_uart / 4800) * 1000
    assert abs(t_uart_ms - 25.0) < 1e-9
    duty_pct = (t_uart_ms / 250.0) * 100
    assert abs(duty_pct - 10.0) < 1e-9
    r_max = 250.0 + t_uart_ms
    assert abs(r_max - 275.0) < 1e-9 and r_max <= 280.0
    assert (12 - 248) % 256 == 20

    # Essay 02: IoT RAM buffer + backlog + t_drain + battery
    backlog = 60 + 4 * 75
    assert backlog == 360
    assert backlog * 25 == 9000
    free_pkts = 400 - backlog
    assert free_pkts == 40 and free_pkts * 25 == 1000
    t_drain = backlog / (10 - 4)
    assert abs(t_drain - 60.0) < 1e-9
    charge = 15 * 1 + 45 * 1 + 0.5 * 18
    assert abs(charge - 69.0) < 1e-9
    i_avg = charge / 20.0
    assert abs(i_avg - 3.45) < 1e-9
    t_bat = 1380.0 / i_avg
    assert abs(t_bat - 400.0) < 1e-9
    t_full = (400 - 60) / 4.0
    assert abs(t_full - 85.0) < 1e-9

    # Essay 03: ADC/SPI -> FIFO RAM when Flash/SD busy
    rate_bps = 500 * 2
    assert rate_bps == 1000
    n_480 = 500 * 0.480
    assert abs(n_480 - 240.0) < 1e-9
    b_480 = n_480 * 2
    assert abs(b_480 - 480.0) < 1e-9
    rem_b = 640 - b_480
    assert abs(rem_b - 160.0) < 1e-9
    t_full_ms = (640 / rate_bps) * 1000
    assert abs(t_full_ms - 640.0) < 1e-9
    assert 640 // 2 == 320

    # Essay 04: Periodic sampling (N=3) + FSM + PWM/UART + R_max <= D
    t_uart_ms = (12 * 10 / 9600) * 1000
    assert abs(t_uart_ms - 12.5) < 1e-9
    r_max_25 = 25 * 3 + 5 + t_uart_ms
    assert abs(r_max_25 - 92.5) < 1e-9 and r_max_25 > 80.0
    t_max_bound = (80.0 - 5.0 - t_uart_ms) / 3.0
    assert abs(t_max_bound - 62.5 / 3.0) < 1e-9
    t_new = math.floor(t_max_bound)
    assert t_new == 20 and t_new >= t_uart_ms
    r_max_20 = t_new * 3 + 5 + t_uart_ms
    assert abs(r_max_20 - 77.5) < 1e-9 and r_max_20 <= 80.0
    assert abs(t_new - t_uart_ms - 7.5) < 1e-9


def main() -> None:
    loaded = {name: load_exam(name) for name in REF_EXAMS + EXAMS}
    qmaps: dict[str, dict[str, dict]] = {}

    for name in EXAMS:
        data = loaded[name]
        meta = data["meta"]
        assert meta["duration_minutes"] == 75
        assert meta["mc_points"] == 7.5
        assert meta["essay_points"] == 2.5
        assert meta["disclaimer"] == "Đề luyện tập mô phỏng theo cấu trúc CE224_De_A/B.docx (AI biên soạn)"

        mc = data["multiple_choice"]
        assert len(mc) == 30, f"{name}: expected 30 MC, got {len(mc)}"
        qmaps[name] = {q["id"]: q for q in mc}

        # Group counts
        cds = [extract_cd(q["topic"]) for q in mc]
        g1 = sum(1 for c in cds if 1 <= c <= 4)
        g2 = sum(1 for c in cds if 5 <= c <= 6)
        g3 = sum(1 for c in cds if 7 <= c <= 9)
        g4 = sum(1 for c in cds if 10 <= c <= 12)
        assert g1 == 8, f"{name}: G1={g1} != 8"
        assert g2 in (8, 9), f"{name}: G2={g2} not in (8,9)"
        assert g3 in (7, 8), f"{name}: G3={g3} not in (7,8)"
        assert g4 in (5, 6), f"{name}: G4={g4} not in (5,6)"

        # Answer & level balance
        ans_cnt = dict(sorted(Counter(q["answer_index"] for q in mc).items()))
        assert ans_cnt == {0: 8, 1: 8, 2: 7, 3: 7}, f"{name}: ans={ans_cnt}"
        lvl_cnt = dict(Counter(q["level"] for q in mc))
        for k, v in lvl_cnt.items():
            assert 9 <= v <= 11, f"{name}: level {k}={v} outside 9..11"

        # Longest-option bias
        longest = 0
        for q in mc:
            lens = [len(o) for o in q["options"]]
            ai = q["answer_index"]
            if lens[ai] == max(lens) and lens.count(max(lens)) == 1:
                longest += 1
        assert longest / 30 <= 0.45, f"{name}: longest-option bias {longest}/30"

        # Essay rubric
        assert len(data["essay"]) == 1
        es = data["essay"][0]
        assert abs(es["points"] - 2.5) < 1e-9
        rubric_pts = [r["points"] for r in es["rubric"]]
        assert all(abs(p - 0.25) < 1e-9 for p in rubric_pts), f"{name}: non-0.25 rubric step: {rubric_pts}"
        assert abs(sum(rubric_pts) - 2.5) < 1e-9

        # Forbidden out-of-scope terms
        blob = json.dumps(data, ensure_ascii=False)
        for pat in FORBIDDEN_PATTERNS:
            m = re.search(pat, blob, flags=re.IGNORECASE)
            assert not m, f"{name}: forbidden term matched {pat!r}: {m.group(0)!r}"

        print(f"OK {name}: G=({g1},{g2},{g3},{g4}) ans={ans_cnt} lvl={lvl_cnt} longest={longest}/30 ({longest/30:.1%})")

    # Check exact & near-duplicate MC questions across all 6 exams (15 pairs)
    all_names = REF_EXAMS + EXAMS
    seen_exact: dict[str, str] = {}
    high_sim: list[tuple[float, str, str]] = []
    for i, a in enumerate(all_names):
        qs_a = loaded[a]["multiple_choice"]
        for qa in qs_a:
            na = norm_text(qa["question"])
            assert na not in seen_exact, f"Duplicate prompt: {qa['id']} == {seen_exact[na]}"
            seen_exact[na] = qa["id"]
        for b in all_names[i + 1 :]:
            qs_b = loaded[b]["multiple_choice"]
            for qa in qs_a:
                na = norm_text(qa["question"])
                for qb in qs_b:
                    nb = norm_text(qb["question"])
                    sim = SequenceMatcher(None, na, nb).ratio()
                    if sim >= 0.85:
                        high_sim.append((sim, qa["id"], qb["id"]))
    assert not high_sim, f"Near-duplicate questions (>=0.85): {high_sim[:5]}"

    n_verified = verify_calculations(qmaps)
    verify_essays()
    print(f"✔ VERIFY PASS 100%: {n_verified} MC calculation checks + 4 essays + 0 duplicates across {len(all_names)} exams ({len(all_names)*(len(all_names)-1)//2} pairs) + 0 out-of-scope terms")


if __name__ == "__main__":
    main()

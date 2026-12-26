#!/usr/bin/env python3
"""Verify every calculation question marked verified_by_script=true in CE124 chapter quizzes."""

from __future__ import annotations

import json
import math
from pathlib import Path

QUIZ_DIR = Path(__file__).resolve().parents[2] / "trac_nghiem"

RESULTS: list[tuple[str, bool, str]] = []


def check(qid: str, actual: float, expected: float, tol: float = 0.02, unit: str = "") -> None:
    ok = abs(actual - expected) <= tol
    detail = f"actual={actual:.6g}{unit}, expected={expected:.6g}{unit}, tol={tol}"
    RESULTS.append((qid, ok, detail))
    if not ok:
        raise AssertionError(f"FAIL {qid}: {detail}")


def check_true(qid: str, cond: bool, detail: str) -> None:
    RESULTS.append((qid, cond, detail))
    if not cond:
        raise AssertionError(f"FAIL {qid}: {detail}")


def verify_c01() -> None:
    # q13: Q = I * t = 8 * 180
    check("ce124_c01_q13", 8 * 3 * 60, 1440, 1e-6, " C")
    # q14: P = 5 * 10mA
    check("ce124_c01_q14", 5 * 0.01, 0.05, 1e-6, " W")
    # q15: I = 12 / 4.7k
    check("ce124_c01_q15", 12 / 4.7, 2.55, 0.01, " mA")
    # q16: voltage divider
    check("ce124_c01_q16", 18 * 6 / (3 + 6), 12, 1e-6, " V")
    # q17: current divider
    check("ce124_c01_q17", 6 * 4 / (2 + 4), 4, 1e-6, " A")
    # q18: parallel 10k || 5.6k
    check("ce124_c01_q18", (10 * 5.6) / (10 + 5.6), 3.59, 0.01, " kΩ")
    # q19: X_C = 1 / (2π f C)
    check("ce124_c01_q19", 1 / (2 * math.pi * 1000 * 10e-6), 15.92, 0.01, " Ω")
    # q20: X_L = 2π f L
    check("ce124_c01_q20", 2 * math.pi * 1000 * 10e-3, 62.83, 0.01, " Ω")
    # q22: V_TH
    check("ce124_c01_q22", 12 * 4 / (2 + 4), 8, 1e-6, " V")
    # q23: R_TH
    check("ce124_c01_q23", (2 * 4) / (2 + 4), 1.33, 0.01, " Ω")
    # q24: P = I^2 R
    check("ce124_c01_q24", (0.1 ** 2) * 100, 1.0, 1e-6, " W")
    # q25: I_L with Thevenin
    check("ce124_c01_q25", 8 / (4 / 3 + 4), 1.5, 1e-6, " A")
    # q26: U_L with Thevenin
    check("ce124_c01_q26", 10 * 8 / (2 + 8), 8, 1e-6, " V")
    # q27: I and P on 2.2k @ 11V
    i27 = 11 / 2.2
    check("ce124_c01_q27", i27, 5, 1e-6, " mA")
    check("ce124_c01_q27", 11 * i27, 55, 1e-6, " mW")
    # q28: 15V -> 1k -> (2k || 2k)
    r23 = (2 * 2) / (2 + 2)
    check("ce124_c01_q28", 15 * r23 / (1 + r23), 7.5, 1e-6, " V")
    # q29: P = 0.15^2 * 100
    check("ce124_c01_q29", (0.15 ** 2) * 100, 2.25, 1e-6, " W")
    # q30: 3-resistor divider
    check("ce124_c01_q30", 24 * 2 / (1 + 2 + 3), 8, 1e-6, " V")


def verify_c02() -> None:
    # q13: transformer
    check("ce124_c02_q13", (50 / 1000) * 220, 11, 1e-6, " Vrms")
    # q14: half-wave Vp(out)
    check("ce124_c02_q14", 12 - 0.7, 11.3, 1e-6, " V")
    # q15: half-wave Vavg
    check("ce124_c02_q15", 11.3 / math.pi, 3.60, 0.01, " V")
    # q16: bridge Vp(out) & fout
    check("ce124_c02_q16", 12 - 1.4, 10.6, 1e-6, " V")
    # q17: bridge Vavg
    check("ce124_c02_q17", 2 * 10.6 / math.pi, 6.75, 0.01, " V")
    # q18: bridge PIV
    check("ce124_c02_q18", 10.6 + 0.7, 11.3, 1e-6, " V")
    # q19: center-tap Vp(out) & PIV
    vp_ct = 24 / 2 - 0.7
    check("ce124_c02_q19", vp_ct, 11.3, 1e-6, " V")
    check("ce124_c02_q19", 2 * vp_ct + 0.7, 23.3, 1e-6, " V")
    # q20: ripple bridge
    check("ce124_c02_q20", 10 / (100 * 500 * 1000e-6), 0.20, 1e-6, " V")
    # q21: Vdc bridge
    check("ce124_c02_q21", (1 - 1 / (2 * 100 * 500 * 1000e-6)) * 10, 9.90, 1e-6, " V")
    # q22: error %
    check("ce124_c02_q22", ((7 - 6.3) / 7) * 100, 10.0, 1e-6, "%")
    # q23: Zener off check
    vrl_prime = 15 * 100 / (100 + 100)
    check("ce124_c02_q23", vrl_prime, 7.5, 1e-6, " V")
    check_true("ce124_c02_q23", vrl_prime < 10, "V_RL' < V_Z => Zener OFF")
    # q24: ripple factor r
    check("ce124_c02_q24", 0.5 / 10, 0.05, 1e-6, "")
    # q25: Zener currents (Vi=30, Vz=20, Rs=100, RL=400)
    i_rs = (30 - 20) / 100 * 1000
    i_l = 20 / 400 * 1000
    i_z = i_rs - i_l
    check("ce124_c02_q25", i_rs, 100, 1e-6, " mA")
    check("ce124_c02_q25", i_l, 50, 1e-6, " mA")
    check("ce124_c02_q25", i_z, 50, 1e-6, " mA")
    # q26: R_Lmin
    i_lmax = 0.1 - 0.005
    check("ce124_c02_q26", 20 / i_lmax, 210.5, 0.05, " Ω")
    # q27: open load Zener
    check("ce124_c02_q27", 20 * 0.1, 2.0, 1e-6, " W")
    # q28: P_RS
    i_rs28 = (24 - 12) / 120
    check("ce124_c02_q28", (i_rs28 ** 2) * 120, 1.2, 1e-6, " W")
    # q29: half-wave filter
    vr29 = 20 / (50 * 1000 * 1000e-6)
    vdc29 = (1 - 1 / (2 * 50 * 1000 * 1000e-6)) * 20
    check("ce124_c02_q29", vr29, 0.40, 1e-6, " V")
    check("ce124_c02_q29", vdc29, 19.80, 1e-6, " V")
    # q30: R_Lmax
    i_rs30 = (20 - 10) / 50
    i_lmin = i_rs30 - 0.15
    check("ce124_c02_q30", 10 / i_lmin, 200, 1e-6, " Ω")


def verify_c03() -> None:
    # q13: beta = alpha / (1 - alpha)
    check("ce124_c03_q13", 0.98 / (1 - 0.98), 49, 1e-6, "")
    # q14: Ic, Ie
    check("ce124_c03_q14", 100 * 0.05, 5.0, 1e-6, " mA")
    check("ce124_c03_q14", 101 * 0.05, 5.05, 1e-6, " mA")
    # q15: load line endpoints
    check("ce124_c03_q15", 12 / 2, 6, 1e-6, " mA")
    # q16: Ic(sat) with Re
    check("ce124_c03_q16", 10 / (1000 + 560) * 1000, 6.41, 0.01, " mA")
    # q17: two-supply fixed bias Ib
    ib17 = (6 - 0.7) / 22
    check("ce124_c03_q17", ib17, 0.241, 0.001, " mA")
    # q18: two-supply Vce
    ic18 = 90 * ib17
    check("ce124_c03_q18", 9 - ic18 * 0.220, 4.23, 0.01, " V")
    # q19: region check
    check_true("ce124_c03_q19", abs((2.7 - 2.0) - 0.7) < 1e-6 and 6.5 > 2.7, "active region")
    # q20: Vb approx
    check("ce124_c03_q20", 10 * 5.6 / (10 + 5.6), 3.59, 0.01, " V")
    # q21: Vcb = Vce - Vbe
    check("ce124_c03_q21", 4.23 - 0.7, 3.53, 1e-6, " V")
    # q22: fixed bias 1 supply
    ib22 = (12 - 0.7) / 226
    check("ce124_c03_q22", 100 * ib22, 5.0, 1e-6, " mA")
    # q23: R_TH
    check("ce124_c03_q23", (10 * 5.6) / (10 + 5.6), 3.59, 0.01, " kΩ")
    # q24: saturation check
    check_true("ce124_c03_q24", 100 * 0.2 > 10 / 1, "beta*Ib > Ic(sat)")
    check("ce124_c03_q24", (10 - 0.2) / 1, 9.8, 1e-6, " mA")
    # q25: voltage divider approx
    vb25 = 10 * 5.6 / 15.6
    ie25 = (vb25 - 0.7) / 560 * 1000
    vce25 = 10 - (ie25 / 1000) * 1560
    check("ce124_c03_q25", ie25, 5.16, 0.01, " mA")
    check("ce124_c03_q25", vce25, 1.95, 0.01, " V")
    # q26: voltage divider Thevenin
    vth = 10 * 5.6 / 15.6
    rth = (10000 * 5600) / 15600
    ib26 = (vth - 0.7) / (rth + 101 * 560)
    ic26 = 100 * ib26 * 1000
    check("ce124_c03_q26", ib26 * 1e6, 48.0, 0.1, " µA")
    check("ce124_c03_q26", ic26, 4.80, 0.01, " mA")
    # q27: emitter-bias Ic
    ib27 = (20 - 0.7) / (430 + 51 * 1)
    ic27 = 50 * ib27
    check("ce124_c03_q27", ic27, 2.01, 0.01, " mA")
    # q28: emitter-bias Vce
    check("ce124_c03_q28", 20 - ic27 * 3, 13.98, 0.01, " V")
    # q29: collector-feedback Ib
    ib29 = (12 - 0.7) / (250 + 90 * (4.7 + 1.2))
    check("ce124_c03_q29", ib29 * 1000, 14.47, 0.01, " µA")
    # q30: Thevenin Vce
    ie26 = 101 * ib26
    vce30 = 10 - (100 * ib26) * 1000 - ie26 * 560
    check("ce124_c03_q30", vce30, 2.48, 0.01, " V")


def verify_c04() -> None:
    # q13: re
    check("ce124_c04_q13", 26 / 2, 13.0, 1e-6, " Ω")
    # q14: Zb with Ce
    check("ce124_c04_q14", 100 * 5.41, 541, 1e-6, " Ω")
    # q15: Av with Ce
    check("ce124_c04_q15", -1000 / 5.41, -184.8, 0.1, "")
    # q16: Av without Ce
    check("ce124_c04_q16", -1000 / (5.41 + 560), -1.77, 0.01, "")
    # q17: Av with load
    rc17 = (2000 * 2000) / 4000
    check("ce124_c04_q17", -rc17 / 10, -100, 1e-6, "")
    # q18: CC Av
    check("ce124_c04_q18", 990 / (10 + 990), 0.99, 1e-6, "")
    # q20: CC Zo
    check("ce124_c04_q20", (1000 * 10) / 1010, 9.90, 0.01, " Ω")
    # q21: vo = Av * vi
    check("ce124_c04_q21", -120 * 0.01, -1.2, 1e-6, " V")
    # q22: re from Ic=4.804
    check("ce124_c04_q22", 26 / 4.804, 5.41, 0.01, " Ω")
    # q23: Zb without Ce
    check("ce124_c04_q23", 100 * (5.41 + 560) / 1000, 56.54, 0.01, " kΩ")
    # q24: Ai
    check("ce124_c04_q24", -(-100) * (1 / 2), 50, 1e-6, "")
    # q25: Zi with Ce
    zb25 = 541.0
    zi25 = (3590 * zb25) / (3590 + zb25)
    check("ce124_c04_q25", zi25, 470.3, 0.2, " Ω")
    # q26: Zi without Ce
    zb26 = 56.541
    zi26 = (3.59 * zb26) / (3.59 + zb26)
    check("ce124_c04_q26", zi26, 3.37, 0.01, " kΩ")
    # q27: Ai & Ap
    ai27 = 184.8 * (470.3 / 1000)
    ap27 = abs(-184.8 * ai27)
    check("ce124_c04_q27", ai27, 86.9, 0.1, "")
    check("ce124_c04_q27", ap27, 16060, 15, "")
    # q28: full CE with load
    re28 = 26 / 1.3
    rc28 = (4000 * 4000) / 8000
    check("ce124_c04_q28", re28, 20, 1e-6, " Ω")
    check("ce124_c04_q28", -rc28 / re28, -100, 1e-6, "")
    # q29: CC Zi
    zb29 = 100 * (13 + 1000) / 1000
    zi29 = (100 * zb29) / (100 + zb29)
    check("ce124_c04_q29", zi29, 50.3, 0.1, " kΩ")
    # q30: gain boost ratio
    check("ce124_c04_q30", (10 + 1000) / 10, 101, 1e-6, "x")


def verify_c05() -> None:
    # q13: Shockley
    check("ce124_c05_q13", 12 * (1 - (-2) / (-4)) ** 2, 3.0, 1e-6, " mA")
    # q14: gm0
    check("ce124_c05_q14", 2 * 10 / 4, 5.0, 1e-6, " mS")
    # q15: gm
    check("ce124_c05_q15", 5.0 * (1 - (-1) / (-4)), 3.75, 1e-6, " mS")
    # q16: CS Av
    check("ce124_c05_q16", -3.75 * 1.5, -5.625, 1e-6, "")
    # q17: E-MOSFET K
    check("ce124_c05_q17", 200 / ((4 - 2) ** 2), 50, 1e-6, " mA/V²")
    # q18: E-MOSFET Id
    check("ce124_c05_q18", 50 * ((3 - 2) ** 2), 50, 1e-6, " mA")
    # q19: find Idss
    check("ce124_c05_q19", 2.0 / ((1 - (-2) / (-4)) ** 2), 8.0, 1e-6, " mA")
    # q20: D-MOSFET enhancement
    check("ce124_c05_q20", 8 * ((1 - 1 / (-4)) ** 2), 12.5, 1e-6, " mA")
    # q21: self-bias Vgs
    check("ce124_c05_q21", -4 * 0.5, -2.0, 1e-6, " V")
    # q22: Buoi 06 Bai 1
    vgs22 = 0.63 - 2.0
    id22 = 1.65 * ((1 - vgs22 / (-2.0)) ** 2)
    check("ce124_c05_q22", vgs22, -1.37, 1e-6, " V")
    check("ce124_c05_q22", id22, 0.164, 0.001, " mA")
    # q23: self-bias Vds
    check("ce124_c05_q23", 15 - 3 * (2.2 + 0.5), 6.9, 1e-6, " V")
    # q24: voltage divider Vg
    check("ce124_c05_q24", 16 * 0.4 / (1.2 + 0.4), 4.0, 1e-6, " V")
    # q25: Buoi 06 Bai 3 Q-point
    id25 = 10 * ((1 - (-1) / (-4)) ** 2)
    vds25 = 15 - id25 * 1.5
    check("ce124_c05_q25", id25, 5.625, 1e-6, " mA")
    check("ce124_c05_q25", vds25, 6.56, 0.01, " V")
    # q26: Buoi 06 Bai 1 gm0, gm
    gm0_26 = 2 * 1.65 / 2
    gm_26 = gm0_26 * (1 - (-1.37) / (-2.0))
    check("ce124_c05_q26", gm0_26, 1.65, 1e-6, " mS")
    check("ce124_c05_q26", gm_26, 0.520, 0.001, " mS")
    # q27: voltage-divider Vs, Vgs
    vs27 = 2.5 * 2
    check("ce124_c05_q27", vs27, 5.0, 1e-6, " V")
    check("ce124_c05_q27", 4.0 - vs27, -1.0, 1e-6, " V")
    # q28: inverse Shockley
    check("ce124_c05_q28", -4 * (1 - math.sqrt(4 / 16)), -2.0, 1e-6, " V")
    # q29: drain-feedback E-MOSFET
    check("ce124_c05_q29", 12 - 4 * 2, 4, 1e-6, " V")
    # q30: CS with load
    check("ce124_c05_q30", -4 * ((3 * 3) / 6), -6.0, 1e-6, "")


def verify_c06cb() -> None:
    # q13: CMRR dB
    check("ce124_c06cb_q13", 20 * math.log10(200000 / 0.5), 112.04, 0.01, " dB")
    # q14: non-inverting Acl
    check("ce124_c06cb_q14", 1 + 90 / 10, 10, 1e-6, "")
    # q15: inverting Acl
    check("ce124_c06cb_q15", -47 / 10, -4.7, 1e-6, "")
    # q16: B
    check("ce124_c06cb_q16", 10 / (10 + 90), 0.10, 1e-6, "")
    # q17: non-inverting Vout
    check("ce124_c06cb_q17", (1 + 8 / 2) * 1.5, 7.5, 1e-6, " V")
    # q18: inverting Vout
    check("ce124_c06cb_q18", -(25 / 5) * 1.2, -6.0, 1e-6, " V")
    # q19: Rc = Ri || Rf
    check("ce124_c06cb_q19", (10 * 40) / 50, 8, 1e-6, " kΩ")
    # q20: GBW
    check("ce124_c06cb_q20", 1000 / 20, 50, 1e-6, " kHz")
    # q21: Rf for Acl=11
    check("ce124_c06cb_q21", (11 - 1) * 4.7, 47, 1e-6, " kΩ")
    # q22: saturation clip
    check_true("ce124_c06cb_q22", 10 * 2 > 13, "clamped at +13 V")
    # q23: Acm from CMRR(dB)=80
    check("ce124_c06cb_q23", 100000 / (10 ** (80 / 20)), 10.0, 1e-6, "")
    # q25: Zin(NI)
    check("ce124_c06cb_q25", (1 + 100000 * 0.05) * 2e6 / 1e9, 10.002, 0.01, " GΩ")
    # q26: Zout
    check("ce124_c06cb_q26", 100 / (1 + 100000 * 0.05), 0.02, 0.001, " Ω")
    # q27: KCL inverting
    i_ri = 0.4 / 2
    check("ce124_c06cb_q27", i_ri, 0.2, 1e-6, " mA")
    check("ce124_c06cb_q27", -i_ri * 10, -2.0, 1e-6, " V")
    # q28: 2-stage cascade
    check("ce124_c06cb_q28", (1 + 30 / 10) * (-15 / 5), -12, 1e-6, "")
    # q29: max Vin before clipping
    check("ce124_c06cb_q29", 13 / (65 / 10), 2.0, 1e-6, " V")
    # q30: GBW rescale
    check("ce124_c06cb_q30", (10 * 100) / 25, 40, 1e-6, " kHz")


def verify_c06ud() -> None:
    # q13: Schmitt Trigger
    b = 10 / (10 + 30)
    check("ce124_c06ud_q13", b, 0.25, 1e-6, "")
    check("ce124_c06ud_q13", b * 12, 3, 1e-6, " V")
    # q14: hysteresis
    check("ce124_c06ud_q14", 3 - (-3), 6, 1e-6, " V")
    # q15: equal summing amp
    check("ce124_c06ud_q15", -(1 + 2 - 0.5), -2.5, 1e-6, " V")
    # q16: weighted summing amp
    check("ce124_c06ud_q16", -((20 / 10) * 1.5 + (20 / 20) * 2.0), -5.0, 1e-6, " V")
    # q17: Wien bridge fr
    check("ce124_c06ud_q17", 1 / (2 * math.pi * 10e3 * 10e-9), 1591.55, 0.05, " Hz")
    # q18: Wien R3
    check("ce124_c06ud_q18", 2 * 10, 20, 1e-6, " kΩ")
    # q19: integrator slope
    check("ce124_c06ud_q19", -2 / (10e3 * 10e-9) / 1000, -20, 1e-6, " V/ms")
    # q20: dual zener clamp
    check("ce124_c06ud_q20", 5.1 + 0.7, 5.8, 1e-6, " V")
    # q21: differentiator
    check("ce124_c06ud_q21", -(10e3 * 0.1e-6) * 500, -0.5, 1e-6, " V")
    # q22: Schmitt ±15V
    check("ce124_c06ud_q22", (1 / (1 + 9)) * 15, 1.5, 1e-6, " V")
    # q23: comparator
    check_true("ce124_c06ud_q23", 2.0 < 3.5, "V+ < V- => -12 V")
    # q24: Wien C
    check("ce124_c06ud_q24", 1 / (2 * math.pi * 15920 * 1000) * 1e9, 10.0, 0.05, " nF")
    # q25: weighted summing design
    check("ce124_c06ud_q25", 10 / 0.1, 100, 1e-6, " kΩ")
    check("ce124_c06ud_q25", 10 / 0.2, 50, 1e-6, " kΩ")
    check("ce124_c06ud_q25", 10 / 0.3, 33.33, 0.01, " kΩ")
    check("ce124_c06ud_q25", 10 / 0.4, 25, 1e-6, " kΩ")
    # q26: integrator after 0.2ms
    check("ce124_c06ud_q26", -20 * 0.2, -4.0, 1e-6, " V")
    # q27: design R2
    check("ce124_c06ud_q27", 10 / 0.2 - 10, 40, 1e-6, " kΩ")
    # q28: 4-bit DAC 1010
    vout28 = -((10 / 10) * 5 + (10 / 40) * 5)
    check("ce124_c06ud_q28", vout28, -6.25, 1e-6, " V")
    # q29: summing amp saturation
    vout29 = -((30 / 10) * 3 + (30 / 15) * 2)
    check("ce124_c06ud_q29", vout29, -13, 1e-6, " V")
    check_true("ce124_c06ud_q29", vout29 < -12, "clamped at -12 V")
    # q30: Wien double R
    check("ce124_c06ud_q30", 2 / 2, 1, 1e-6, " kHz")


def verify_c07() -> None:
    # q13: RC fc
    check("ce124_c07_q13", 1 / (2 * math.pi * 1000 * 0.1e-6), 1591.55, 0.05, " Hz")
    # q14: 4th order roll-off
    check("ce124_c07_q14", -20 * 4, -80, 1e-6, " dB/dec")
    # q15: active 1st order Acl
    check("ce124_c07_q15", 1 + 4.7 / 1.0, 5.7, 1e-6, "")
    # q16: BPF BW, f0
    check("ce124_c07_q16", 1600 - 400, 1200, 1e-6, " Hz")
    check("ce124_c07_q16", math.sqrt(400 * 1600), 800, 1e-6, " Hz")
    # q17: Q
    check("ce124_c07_q17", 800 / 1200, 0.67, 0.01, "")
    # q18: Sallen-Key unequal R
    fc18 = 1 / (2 * math.pi * math.sqrt(1e3 * 4e3 * 10e-9 * 10e-9)) / 1000
    check("ce124_c07_q18", fc18, 7.96, 0.01, " kHz")
    # q19: DF = 3 - Acl
    check("ce124_c07_q19", 3 - 1.414, 1.586, 1e-6, "")
    # q20: 2nd order @ 1 dec
    check("ce124_c07_q20", -40 * math.log10(10 / 1), -40, 1e-6, " dB")
    # q21: Butterworth 2nd R1
    check("ce124_c07_q21", 0.586 * 1000, 586, 1e-6, " Ω")
    # q22: 6th order
    check("ce124_c07_q22", -20 * 6, -120, 1e-6, " dB/dec")
    # q23: -3dB amplitude
    check("ce124_c07_q23", 10 / math.sqrt(2), 7.07, 0.01, " V")
    # q24: MFB A0
    check("ce124_c07_q24", 10 / (2 * 1), 5, 1e-6, "")
    # q25: Sallen-Key example
    fc25 = 1 / (2 * math.pi * 1000 * 0.022e-6) / 1000
    check("ce124_c07_q25", fc25, 7.23, 0.01, " kHz")
    check("ce124_c07_q25", 0.586 * 1000, 586, 1e-6, " Ω")
    # q26: Butterworth 4th C
    c26 = 1 / (2 * math.pi * 1800 * 2680) * 1e9
    check("ce124_c07_q26", c26, 33.0, 0.1, " nF")
    # q27: Butterworth 4th R1, R3
    check("ce124_c07_q27", 0.152 * 1800, 274, 1, " Ω")
    check("ce124_c07_q27", 1.235 * 1800 / 1000, 2.22, 0.01, " kΩ")
    # q28: 3rd order @ 2 dec
    check("ce124_c07_q28", -60 * math.log10(10000 / 100), -120, 1e-6, " dB")
    # q29: MFB f0
    f0_29 = (1 / (2 * math.pi * 10e-9)) * math.sqrt((1000 + 1000) / (1000 * 10000 * 1000)) / 1000
    check("ce124_c07_q29", f0_29, 7.12, 0.01, " kHz")
    # q30: BW = f0 / Q
    check("ce124_c07_q30", 1000 / 5, 200, 1e-6, " Hz")


def main() -> None:
    verify_c01()
    verify_c02()
    verify_c03()
    verify_c04()
    verify_c05()
    verify_c06cb()
    verify_c06ud()
    verify_c07()

    # Cross-check that every verified_by_script=True question ID in JSONs was checked
    checked_ids = {qid for qid, _, _ in RESULTS}
    json_verified_ids: set[str] = set()
    for p in sorted(QUIZ_DIR.glob("chuong_*.json")):
        data = json.loads(p.read_text(encoding="utf-8"))
        for q in data["questions"]:
            if q.get("verified_by_script"):
                json_verified_ids.add(q["id"])

    missing = sorted(json_verified_ids - checked_ids)
    extra = sorted(checked_ids - json_verified_ids)
    if missing or extra:
        raise AssertionError(f"ID mismatch! missing={missing}, extra={extra}")

    passed = sum(1 for _, ok, _ in RESULTS if ok)
    print(f"✔ ALL {passed}/{len(RESULTS)} assertions PASS across {len(checked_ids)} verified_by_script questions (0 missing, 0 extra).")


if __name__ == "__main__":
    main()

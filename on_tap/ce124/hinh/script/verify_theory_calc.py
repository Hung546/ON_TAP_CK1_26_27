"""Verify all worked numerical examples in CE124 theory notes.
Run with: /home/hung/UIT/CK1/on_tap/.venv/bin/python verify_theory_calc.py
"""
import math

passed = 0
failed = 0


def check(name, actual, expected, tol=0.05):
    global passed, failed
    ok = abs(actual - expected) <= tol
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: actual={actual:.4f}, expected={expected:.4f} (tol={tol})")
    if ok:
        passed += 1
    else:
        failed += 1


print("=== CHƯƠNG 1 ===")
# Q = I * t (Buổi 01 p28): 8 A, 3 min -> 1440 C
check("Ch01 Q = I*t", 8 * (3 * 60), 1440, tol=1e-6)
# P = U * I (Buổi 01 p31): 5 V, 10 mA -> 0.05 W
check("Ch01 P = U*I", 5 * 10e-3, 0.05, tol=1e-6)
# Thevenin demo (ch01_thevenin_demo.png): U=12V, R1=2, R2=4
u_th = 12 * 4 / (2 + 4)
r_th = (2 * 4) / (2 + 4)
check("Ch01 V_TH", u_th, 8.0, tol=1e-4)
check("Ch01 R_TH", r_th, 4 / 3, tol=1e-4)

print("\n=== CHƯƠNG 2 ===")
# Half-wave & full-wave bridge with Vp(in) = 12 V, V_gamma = 0.7 V
check("Ch02 HW Vp(out)", 12 - 0.7, 11.3)
check("Ch02 HW Vavg", 11.3 / math.pi, 3.5969, tol=0.01)
check("Ch02 Bridge Vp(out)", 12 - 1.4, 10.6)
check("Ch02 Bridge Vavg", 2 * 10.6 / math.pi, 6.7482, tol=0.01)
# Zener regulator (Buồi 02 p49 with illustrative Vi = 30 V, Vz = 20 V, Rs = 100, RL = 400)
Vi, Vz, Rs, RL = 30.0, 20.0, 100.0, 400.0
Irs = (Vi - Vz) / Rs
IL = Vz / RL
Iz = Irs - IL
Prs = Irs ** 2 * Rs
check("Ch02 Zener I_RS (mA)", Irs * 1e3, 100.0)
check("Ch02 Zener I_L (mA)", IL * 1e3, 50.0)
check("Ch02 Zener I_Z (mA)", Iz * 1e3, 50.0)
check("Ch02 Zener P_RS (W)", Prs, 1.0)
# No-load RL = inf: Iz = Irs = 100 mA <= Izm = 200 mA -> safe
assert 5.0 <= Irs * 1e3 <= 200.0

print("\n=== CHƯƠNG 3 ===")
# Buồi 03 p32: VBB=6V, VCC=9V, RB=22k, RC=220, VBE=0.7V, beta=90
IB = (6 - 0.7) / 22e3
IC = 90 * IB
IE = IB + IC
VCE = 9 - IC * 220
VCB = VCE - 0.7
check("Ch03 p32 IB (mA)", IB * 1e3, 0.24, tol=0.01)
check("Ch03 p32 IC (mA)", IC * 1e3, 21.6, tol=0.1)
check("Ch03 p32 IE (mA)", IE * 1e3, 21.84, tol=0.1)
check("Ch03 p32 VCE (V)", VCE, 4.25, tol=0.05)
check("Ch03 p32 VCB (V)", VCB, 3.55, tol=0.05)

# Buồi 03 p72 (ideal stiff divider): VCC=10V, R1=10k, R2=5.6k, RC=1k, RE=560, beta=100
VB_ideal = 10 * 5.6 / (10 + 5.6)
VE_ideal = VB_ideal - 0.7
IE_ideal = VE_ideal / 560
VCE_ideal = 10 - IE_ideal * (1000 + 560)
check("Ch03 p72 IC_ideal (mA)", IE_ideal * 1e3, 5.16, tol=0.02)
check("Ch03 p72 VCE_ideal (V)", VCE_ideal, 1.95, tol=0.02)

# Buồi 03 p73 (Thevenin exact): Rth = 10k || 5.6k = 3.5897 kOhm (slide typo: 3.59 Ohm!)
Vth = VB_ideal
Rth = (10e3 * 5.6e3) / (10e3 + 5.6e3)
IB_th = (Vth - 0.7) / (Rth + 101 * 560)
IC_th = 100 * IB_th
IE_th = 101 * IB_th
VCE_th = 10 - IC_th * 1000 - IE_th * 560
check("Ch03 p73 V_TH (V)", Vth, 3.59, tol=0.01)
check("Ch03 p73 R_TH (kOhm)", Rth / 1e3, 3.59, tol=0.01)
check("Ch03 p73 IC (mA)", IC_th * 1e3, 4.85, tol=0.05)
check("Ch03 p73 VCE (V)", VCE_th, 2.43, tol=0.05)

print("\n=== CHƯƠNG 4 ===")
# CE amplifier AC analysis using Q-point from Ch03 p73 (IC = 4.805 mA, beta = 100, RC = 1k, RE = 560)
re = 0.026 / IC_th
Av_unbypassed = -1000 / (re + 560)
Av_bypassed = -1000 / re
Zb_unbypassed = 100 * (re + 560)
Zi_unbypassed = 1 / (1 / Rth + 1 / Zb_unbypassed)
Zi_bypassed = 1 / (1 / Rth + 1 / (100 * re))
check("Ch04 r_e (Ohm)", re, 5.41, tol=0.05)
check("Ch04 Av (no CE)", Av_unbypassed, -1.77, tol=0.02)
check("Ch04 Av (with CE)", Av_bypassed, -184.8, tol=1.0)
check("Ch04 Zi (no CE, kOhm)", Zi_unbypassed / 1e3, 3.37, tol=0.05)
check("Ch04 Zi (with CE, Ohm)", Zi_bypassed, 470.5, tol=5.0)

print("\n=== CHƯƠNG 5 ===")
# Buổi 06 Bài 1: JFET IDSS = 1.65 mA, VPo = 2 V (VGSoff = -2 V), VGS + VPo = 0.63 -> VGS = -1.37 V
VGS_b1 = 0.63 - 2.0
ID_b1 = 1.65e-3 * (1 - VGS_b1 / (-2.0)) ** 2
gm0_b1 = 2 * 1.65e-3 / 2.0
gm_b1 = gm0_b1 * (1 - VGS_b1 / (-2.0))
check("Ch05 B1 VGS (V)", VGS_b1, -1.37, tol=0.01)
check("Ch05 B1 ID (mA)", ID_b1 * 1e3, 0.1637, tol=0.01)
check("Ch05 B1 gm (mS)", gm_b1 * 1e3, 0.5198, tol=0.01)

# Buổi 05 p39: E-MOSFET ID(on) = 200 mA at VGS = 4 V, VGS(th) = 2 V
K_em = 200e-3 / (4 - 2) ** 2
check("Ch05 E-MOSFET K (mA/V^2)", K_em * 1e3, 50.0, tol=0.01)

# Buổi 06 Bài 3: Fixed-bias JFET IDSS=10mA, VGSoff=-4V, VGG=-1V, VDD=15V, RD=1.5k, RG=1M
ID_b3 = 10e-3 * (1 - (-1.0) / (-4.0)) ** 2
VDS_b3 = 15 - ID_b3 * 1.5e3
gm_b3 = (2 * 10e-3 / 4.0) * (1 - (-1.0) / (-4.0))
Av_b3 = -gm_b3 * 1.5e3
check("Ch05 B3 ID (mA)", ID_b3 * 1e3, 5.625, tol=0.01)
check("Ch05 B3 VDS (V)", VDS_b3, 6.5625, tol=0.01)
check("Ch05 B3 gm (mS)", gm_b3 * 1e3, 3.75, tol=0.01)
check("Ch05 B3 Av", Av_b3, -5.625, tol=0.01)

print("\n=== CHƯƠNG 6 (OP-AMP) ===")
# Non-inverting: Ri = 10k, Rf = 90k -> Acl = 10
check("Ch06 Acl (NI)", 1 + 90 / 10, 10.0)
# Inverting: Ri = 10k, Rf = 47k -> Acl = -4.7
check("Ch06 Acl (I)", -47 / 10, -4.7)
# CMRR (dB): Aol = 200,000, Acm = 0.5
check("Ch06 CMRR (dB)", 20 * math.log10(200000 / 0.5), 112.04, tol=0.05)
# Schmitt trigger: R1 = 10k, R2 = 30k, +-Vmax = +-12 V -> B = R1/(R1+R2) = 0.25 -> UTP=+3V, LTP=-3V
B_st = 10 / (10 + 30)
check("Ch06 Schmitt UTP (V)", B_st * 12, 3.0)
# Buổi 12 p12: VOUT = -(0.1V1 + 0.2V2 + 0.3V3 + 0.4V4), Rf = 10 kOhm
Rf_sum = 10.0
for idx, w in enumerate([0.1, 0.2, 0.3, 0.4], 1):
    check(f"Ch06 Summer R{idx} (kOhm)", Rf_sum / w, [100, 50, 33.3333, 25][idx - 1], tol=0.01)
# Wien bridge: R = 10 kOhm, C = 10 nF -> fr = 1/(2*pi*R*C)
fr_wien = 1 / (2 * math.pi * 10e3 * 10e-9)
check("Ch06 Wien fr (Hz)", fr_wien, 1591.55, tol=0.5)
# Integrator rate of change (Buổi 12 p13): Vin = 2V, R = 10k, C = 10nF -> -Vin/(RC) = -20 V/ms
check("Ch06 Integrator slope (V/ms)", -2.0 / (10e3 * 10e-9) * 1e-3, -20.0)

print("\n=== CHƯƠNG 7 (MẠCH LỌC) ===")
# Buổi 14 p11: Sallen-Key LPF Butterworth 2nd order: RA=RB=1k, CA=CB=0.022 uF, R2=1k
fc_p11 = 1 / (2 * math.pi * 1e3 * 0.022e-6)
R1_p11 = 0.586 * 1e3
check("Ch07 p11 fc (kHz)", fc_p11 / 1e3, 7.23, tol=0.02)
check("Ch07 p11 R1 (Ohm)", R1_p11, 586.0, tol=1.0)

# Buổi 14 p13: 4th-order Butterworth LPF: RA=RB=R2=R4=1.8k, fc=2.68 kHz
C_p13 = 1 / (2 * math.pi * 1.8e3 * 2.68e3)
R1_p13 = 0.152 * 1.8e3
R3_p13 = 1.235 * 1.8e3
check("Ch07 p13 C (nF)", C_p13 * 1e9, 33.0, tol=0.2)
check("Ch07 p13 R1 (Ohm)", R1_p13, 274.0, tol=1.0)
check("Ch07 p13 R3 (kOhm)", R3_p13 / 1e3, 2.22, tol=0.02)

print(f"\nSUMMARY: {passed} passed, {failed} failed.")
raise SystemExit(0 if failed == 0 else 1)

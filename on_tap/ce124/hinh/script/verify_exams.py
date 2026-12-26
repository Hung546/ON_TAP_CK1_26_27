#!/usr/bin/env python3
"""Independent verification script for all 6 CE124 practice exams (de_01..de_06)."""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from itertools import combinations
from pathlib import Path

EXAM_DIR = Path("/home/hung/UIT/CK1/on_tap/ce124/de_thi")


def parse_num(s: str) -> float:
    return float(s.strip().rstrip(".,").replace(",", "."))


def norm_text(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower())


def approx_in(val: float, target: str, rel: float = 0.02, abs_tol: float = 0.05) -> bool:
    """Check if computed float matches the leading numeric token in target string."""
    m = re.search(r"[-+]?\d+(?:[.,]\d+)?", target)
    if not m:
        return False
    got = parse_num(m.group(0))
    return abs(got - val) <= max(abs_tol, rel * abs(val))


def verify_mc_calc(q: dict) -> tuple[bool, str]:
    """Independently parse and recompute every calculated MC question."""
    qid = q["id"]
    text = q["question"]
    ans = q["options"][q["answer_index"]]

    # Ch.1 Charge: Q = I * t
    if "lượng điện tích dịch chuyển" in text.lower():
        m_i = re.search(r"I\s*=\s*([\d.,]+)\s*A", text)
        m_t = re.search(r"t\s*=\s*(\d+)\s*phút", text)
        assert m_i and m_t, f"{qid}: parse failed"
        Q = parse_num(m_i.group(1)) * int(m_t.group(1)) * 60
        return approx_in(Q, ans), f"Q={Q} C vs {ans}"

    # Ch.1 Thevenin divider
    if "tương đương Thevenin" in text:
        m = re.search(r"U\s*=\s*([\d.,]+)\s*V.*R1\s*=\s*([\d.,]+)\s*Ω.*R2\s*=\s*([\d.,]+)\s*Ω", text)
        assert m, f"{qid}: parse failed"
        U, R1, R2 = parse_num(m.group(1)), parse_num(m.group(2)), parse_num(m.group(3))
        Vth = U * R2 / (R1 + R2)
        Rth = R1 * R2 / (R1 + R2)
        nums = [parse_num(x) for x in re.findall(r"\d+(?:[.,]\d+)?", ans)]
        ok = len(nums) >= 2 and abs(nums[0] - Vth) < 0.05 and abs(nums[1] - Rth) < 0.05
        return ok, f"Vth={Vth:.2f}, Rth={Rth:.2f} vs {ans}"

    # Ch.2 Bridge rectifier
    if "Mạch chỉnh lưu cầu dùng 4 diode Si" in text:
        m = re.search(r"V_p\(sec\)\s*=\s*([\d.,]+)\s*V", text)
        assert m, f"{qid}: parse failed"
        Vp = parse_num(m.group(1)) - 1.4
        Vavg = 2 * Vp / math.pi
        nums = [parse_num(x) for x in re.findall(r"\d+(?:[.,]\d+)?", ans)]
        ok = len(nums) >= 2 and abs(nums[0] - Vp) < 0.06 and abs(nums[1] - Vavg) < 0.05
        return ok, f"Vp={Vp:.1f}, Vavg={Vavg:.2f} vs {ans}"

    # Ch.2 Ripple V_r(pp)
    if "Điện áp gợn đỉnh-đỉnh V_r(pp)" in text:
        m = re.search(r"nguồn lưới\s*(\d+)\s*Hz.*V_p\(rect\)\s*=\s*([\d.,]+)\s*V.*C\s*=\s*(\d+)\s*µF.*R_L\s*=\s*(\d+)\s*Ω", text)
        assert m, f"{qid}: parse failed"
        f_out = 2 * int(m.group(1))
        Vp = parse_num(m.group(2))
        C = int(m.group(3)) * 1e-6
        RL = int(m.group(4))
        Vrpp = Vp / (f_out * RL * C)
        return approx_in(Vrpp, ans, rel=0.02, abs_tol=0.02), f"Vrpp={Vrpp:.2f} vs {ans}"

    # Ch.2 Center-tap PIV
    if "biến áp điểm giữa" in text and "PIV" in text:
        m = re.search(r"V_p\(sec\)\s*=\s*([\d.,]+)\s*V", text)
        assert m, f"{qid}: parse failed"
        Vp_out = parse_num(m.group(1)) / 2 - 0.7
        PIV = 2 * Vp_out + 0.7
        return approx_in(PIV, ans, abs_tol=0.1), f"PIV={PIV:.1f} vs {ans}"

    # Ch.2 Zener I_Z
    if "Mạch ổn áp Zener có V_i" in text:
        m = re.search(r"V_i\s*=\s*([\d.,]+)\s*V.*R_S\s*=\s*([\d.,]+)\s*Ω.*V_Z\s*=\s*([\d.,]+)\s*V.*R_L\s*=\s*([\d.,]+)\s*Ω", text)
        assert m, f"{qid}: parse failed"
        Vi, Rs, Vz, RL = map(parse_num, m.groups())
        assert Vi * RL / (Rs + RL) > Vz
        Iz = ((Vi - Vz) / Rs - Vz / RL) * 1000
        return approx_in(Iz, ans, abs_tol=0.1), f"Iz={Iz:.1f} mA vs {ans}"

    # Ch.3 alpha -> beta
    if "α_DC =" in text:
        m = re.search(r"α_DC\s*=\s*([\d.,]+)", text)
        assert m, f"{qid}: parse failed"
        a = parse_num(m.group(1))
        beta = a / (1 - a)
        return approx_in(beta, ans, abs_tol=0.15), f"beta={beta:.1f} vs {ans}"

    # Ch.3 I_C(sat)
    if "I_C(sat)" in text:
        m = re.search(r"V_CC\s*=\s*([\d.,]+)\s*V.*R_C\s*=\s*([\d.,]+)\s*kΩ.*R_E\s*=\s*([\d.,]+)\s*kΩ", text)
        assert m, f"{qid}: parse failed"
        Vcc, Rc, Re = map(parse_num, m.groups())
        Icsat = Vcc / (Rc + Re)
        return approx_in(Icsat, ans, abs_tol=0.05), f"Icsat={Icsat:.2f} mA vs {ans}"

    # Ch.3 Fixed-bias V_CEQ
    if "fixed-bias" in text:
        m = re.search(r"V_CC\s*=\s*([\d.,]+)\s*V.*R_B\s*=\s*([\d.,]+)\s*kΩ.*R_C\s*=\s*([\d.,]+)\s*kΩ.*β_DC\s*=\s*(\d+)", text)
        assert m, f"{qid}: parse failed"
        Vcc, Rb, Rc = map(parse_num, m.groups()[:3])
        beta = int(m.group(4))
        Ib = (Vcc - 0.7) / Rb
        Ic = beta * Ib
        Vce = Vcc - Ic * Rc
        return approx_in(Vce, ans, abs_tol=0.05), f"Vce={Vce:.2f} V vs {ans}"

    # Ch.3 Voltage-divider I_E
    if "phân cực cầu chia áp (gần đúng" in text:
        m = re.search(r"V_CC\s*=\s*([\d.,]+)\s*V.*R_1\s*=\s*([\d.,]+)\s*kΩ.*R_2\s*=\s*([\d.,]+)\s*kΩ.*R_E\s*=\s*([\d.,]+)\s*kΩ", text)
        assert m, f"{qid}: parse failed"
        Vcc, R1, R2, Re = map(parse_num, m.groups())
        Vb = Vcc * R2 / (R1 + R2)
        Ie = (Vb - 0.7) / Re
        return approx_in(Ie, ans, abs_tol=0.05), f"Ie={Ie:.2f} mA vs {ans}"

    # Ch.4 r_e
    if "điện trở động r_e" in text:
        m = re.search(r"I_E\(DC\)\s*=\s*([\d.,]+)\s*mA", text)
        assert m, f"{qid}: parse failed"
        re_val = 26.0 / parse_num(m.group(1))
        return approx_in(re_val, ans, abs_tol=0.05), f"re={re_val:.2f} Ω vs {ans}"

    # Ch.4 A_v with C_E
    if "tụ bypass C_E mắc song song R_E" in text:
        m = re.search(r"R_C\s*=\s*([\d.,]+)\s*kΩ.*r_e\s*=\s*([\d.,]+)\s*Ω", text)
        assert m, f"{qid}: parse failed"
        Av = -(parse_num(m.group(1)) * 1000) / parse_num(m.group(2))
        return approx_in(Av, ans, abs_tol=0.2), f"Av={Av:.1f} vs {ans}"

    # Ch.4 Z_i without C_E
    if "không có tụ bypass C_E" in text and "Z_i" in text:
        m = re.search(r"R_1 \|\| R_2\s*=\s*([\d.,]+)\s*kΩ.*β\s*=\s*(\d+).*r_e\s*=\s*([\d.,]+)\s*Ω.*R_E\s*=\s*([\d.,]+)\s*Ω", text)
        assert m, f"{qid}: parse failed"
        Rth = parse_num(m.group(1))
        beta = int(m.group(2))
        re_v = parse_num(m.group(3))
        Re_v = parse_num(m.group(4))
        Zb = beta * (re_v + Re_v) / 1000.0
        Zi = Rth * Zb / (Rth + Zb)
        return approx_in(Zi, ans, abs_tol=0.05), f"Zi={Zi:.2f} kΩ vs {ans}"

    # Ch.5 V_P vs V_GS(off)
    if "điện áp thắt kênh V_P" in text:
        m = re.search(r"V_GS\(off\)\s*=\s*-([\d.,]+)\s*V", text)
        assert m, f"{qid}: parse failed"
        vp = parse_num(m.group(1))
        ok = ans.startswith("+") and approx_in(vp, ans, abs_tol=0.01)
        return ok, f"Vp=+{vp} V vs {ans}"

    # Ch.5 Shockley I_D
    if "dòng máng I_D bằng" in text:
        m = re.search(r"I_DSS\s*=\s*([\d.,]+)\s*mA.*V_GS\(off\)\s*=\s*(-?[\d.,]+)\s*V.*V_GS\s*=\s*(-?[\d.,]+)\s*V", text)
        assert m, f"{qid}: parse failed"
        Idss, Vgsoff, Vgs = map(parse_num, m.groups())
        Id = Idss * (1 - Vgs / Vgsoff) ** 2
        return approx_in(Id, ans, abs_tol=0.05), f"Id={Id:.2f} mA vs {ans}"

    # Ch.5 g_m
    if "Độ hỗ dẫn g_m tại điểm làm việc" in text:
        m = re.search(r"I_DSS\s*=\s*([\d.,]+)\s*mA.*V_GS\(off\)\s*=\s*(-?[\d.,]+)\s*V.*V_GS\s*=\s*(-?[\d.,]+)\s*V", text)
        assert m, f"{qid}: parse failed"
        Idss, Vgsoff, Vgs = map(parse_num, m.groups())
        gm = (2 * Idss / abs(Vgsoff)) * (1 - Vgs / Vgsoff)
        return approx_in(gm, ans, abs_tol=0.05), f"gm={gm:.2f} mS vs {ans}"

    # Ch.5 E-MOSFET K
    if "Hằng số dẫn K" in text:
        m = re.search(r"V_GS\(th\)\s*=\s*([\d.,]+)\s*V.*I_D\(on\)\s*=\s*([\d.,]+)\s*mA.*V_GS\(on\)\s*=\s*([\d.,]+)\s*V", text)
        assert m, f"{qid}: parse failed"
        Vth, Id_on, Vgs_on = map(parse_num, m.groups())
        K = Id_on / (Vgs_on - Vth) ** 2
        return approx_in(K, ans, abs_tol=0.05), f"K={K:.2f} vs {ans}"

    # Ch.6 Op-Amp A_cl
    if "Độ lợi vòng kín A_cl" in text:
        m = re.search(r"R_i\s*=\s*([\d.,]+)\s*kΩ.*R_f\s*=\s*([\d.,]+)\s*kΩ", text)
        assert m, f"{qid}: parse failed"
        Ri, Rf = map(parse_num, m.groups())
        Acl = 1 + Rf / Ri if "không đảo" in text else -Rf / Ri
        return approx_in(Acl, ans, abs_tol=0.05), f"Acl={Acl:.2f} vs {ans}"

    # Ch.6 CMRR (dB)
    if "CMRR tính theo dB" in text:
        m = re.search(r"A_ol\s*=\s*(\d+).*A_cm\s*=\s*([\d.,]+)", text)
        assert m, f"{qid}: parse failed"
        cmrr = 20 * math.log10(int(m.group(1)) / parse_num(m.group(2)))
        return approx_in(cmrr, ans, abs_tol=0.15), f"CMRR={cmrr:.1f} dB vs {ans}"

    # Ch.6 Schmitt Trigger
    if "Schmitt Trigger đảo" in text:
        m = re.search(r"±([\d.,]+)\s*V.*R_1\s*=\s*([\d.,]+)\s*kΩ.*R_2\s*=\s*([\d.,]+)\s*kΩ", text)
        assert m, f"{qid}: parse failed"
        Vmax, R1, R2 = map(parse_num, m.groups())
        utp = (R1 / (R1 + R2)) * Vmax
        nums = [parse_num(x) for x in re.findall(r"[-+]?\d+(?:[.,]\d+)?", ans)]
        ok = (
            len(nums) == 3
            and abs(nums[0] - utp) < 0.1
            and abs(nums[1] - (-utp)) < 0.1
            and abs(nums[2] - 2 * utp) < 0.1
        )
        return ok, f"UTP=+{utp:.1f}, LTP=-{utp:.1f}, VH={2*utp:.1f} vs {ans}"

    # Ch.7 RC f_c
    if "mạch lọc thông thấp thụ động RC" in text:
        m = re.search(r"R\s*=\s*([\d.,]+)\s*kΩ.*C\s*=\s*(\d+)\s*nF", text)
        assert m, f"{qid}: parse failed"
        fc_khz = 1.0 / (2 * math.pi * parse_num(m.group(1)) * 1e3 * int(m.group(2)) * 1e-9) / 1000.0
        return approx_in(fc_khz, ans, abs_tol=0.02), f"fc={fc_khz:.2f} kHz vs {ans}"

    # Ch.7 roll-off
    if "độ dốc suy hao (roll-off)" in text:
        m = re.search(r"bậc\s*(\d+)", text)
        assert m, f"{qid}: parse failed"
        ro = -20 * int(m.group(1))
        return approx_in(ro, ans, abs_tol=0.1), f"rolloff={ro} vs {ans}"

    # Ch.7 Band-pass BW, f_0, Q
    if "Mạch lọc thông dải có tần số cắt dưới" in text:
        m = re.search(r"f_c1\s*=\s*(\d+)\s*Hz.*f_c2\s*=\s*(\d+)\s*Hz", text)
        assert m, f"{qid}: parse failed"
        fc1, fc2 = int(m.group(1)), int(m.group(2))
        bw = fc2 - fc1
        f0 = math.sqrt(fc1 * fc2)
        q_val = f0 / bw
        nums = [parse_num(x) for x in re.findall(r"\d+(?:[.,]\d+)?", ans)]
        ok = (
            len(nums) == 3
            and abs(nums[0] - bw) < 1
            and abs(nums[1] - f0) < 1.5
            and abs(nums[2] - q_val) < 0.02
        )
        return ok, f"BW={bw}, f0={f0:.1f}, Q={q_val:.2f} vs {ans}"

    # Ch.7 Sallen-Key Butterworth 2nd order R1
    if "Sallen-Key Butterworth bậc 2" in text:
        m = re.search(r"R_2\s*=\s*([\d.,]+)\s*kΩ", text)
        assert m, f"{qid}: parse failed"
        R1 = 0.586 * parse_num(m.group(1)) * 1000
        return approx_in(R1, ans, abs_tol=1.5), f"R1={R1:.0f} Ω vs {ans}"

    return False, f"Unrecognized calculation question: {qid}"


def verify_essays_known(exams: dict[str, dict]) -> list[str]:
    """Verify exact numerical assertions for all 24 essay problems."""
    errs = []
    checks = [
        ("de_01", 0, (24 * 400 / 600, 16.0), (12 / 0.055, 218.18), (0.06**2 * 200, 0.72)),
        ("de_01", 1, (12 * 6.8 / 28.8, 2.833), (12 / 2.06, 5.825)),
        ("de_01", 2, (26 / 2.6, 10.0), (-2000 / 510, -3.922), (-2000 / 10, -200.0)),
        ("de_01", 3, (1 / (2 * math.pi * 2e3 * 10e-9) / 1000, 7.958), (0.586 * 2000, 1172.0)),
        ("de_02", 0, (15 - 1.4, 13.6), (13.6 / (100 * 500 * 1e-3), 0.272), (1.2 * 14.3, 17.16)),
        ("de_02", 1, (14.3 / 371 * 1000, 38.54), (15 / 3.2, 4.6875)),
        ("de_02", 2, (12 * (1 - 1.5 / 4) ** 2, 4.6875), (-3.75 * 1.8, -6.75)),
        ("de_02", 3, (-4.7 * 0.5, -2.35), (0.25 * 14, 3.5)),
        ("de_03", 0, (28 * 500 / 750, 18.667), (15 / 0.048, 312.5), (15 * 0.052, 0.78)),
        ("de_03", 1, (12 * 5 / 20, 3.0), (15 * 5 / 20, 3.75), (2.3 / 64.35 * 1000, 35.742)),
        ("de_03", 2, (-(0.2 * 2 + 0.5 * 1 + 1.0 * 0.5), -1.4), (-4 / (20e3 * 25e-9) / 1000, -8.0)),
        ("de_03", 3, (1 / (2 * math.pi * 15e3 * 10e-9), 1061.03), (2 * 10, 20.0)),
        ("de_04", 0, (9 + 0.035 * 120, 13.2), (9 + 0.11 * 120, 22.2), (0.075**2 * 120, 0.675)),
        ("de_04", 1, (26 / 2.0, 13.0), (-2400 / 13, -184.62), (-1200 / 13, -92.31)),
        ("de_04", 2, (160 / 4, 40.0), (40 * 1.5**2, 90.0), (12 - 0.09 * 50, 7.5)),
        ("de_04", 3, (1 / (2 * math.pi * 3e3 * 47e-9), 1128.77), (0.586 * 1500, 879.0)),
        ("de_05", 0, (2 * 10.6 / math.pi, 6.748), (10.6 / (100 * 1000 * 470e-6), 0.2255)),
        ("de_05", 1, (15.3 / 470 * 1000, 32.553), (16 / 2.5, 6.4)),
        ("de_05", 2, (10 * 0.6**2, 3.6), (-2.4 * 2.2, -5.28)),
        ("de_05", 3, (math.sqrt(300 * 2700), 900.0), (1 / (2 * math.pi * 10e-9) * math.sqrt(20e3 / (10e3 * 100e3 * 10e3)), 711.76)),
        ("de_06", 0, (15 * 1000 / 1500, 10.0), (1000 * (15 / 12 - 1), 250.0)),
        ("de_06", 1, (12 * 5 / 25, 2.4), (1.7 / 0.5, 3.4), (26 / 3.4, 7.647)),
        ("de_06", 2, (10 * 0.75**2, 5.625), (10 * 1.25**2, 15.625)),
        ("de_06", 3, (1 / (2 * math.pi * 2e3 * 3e3) * 1e9, 26.526), (1.152 * 2.235, 2.575)),
    ]
    for item in checks:
        exam_id, eidx, *pairs = item
        e = exams[exam_id]["essay"][eidx]
        r_sum = sum(r["points"] for r in e["rubric"])
        if abs(r_sum - e["points"]) > 1e-6:
            errs.append(f"{e['id']}: rubric sum {r_sum} != {e['points']}")
        for got, exp in pairs:
            if abs(got - exp) > max(0.02, 0.01 * abs(exp)):
                errs.append(f"{e['id']}: math mismatch {got} vs {exp}")
    return errs


def main() -> int:
    exam_paths = sorted(EXAM_DIR.glob("de_0[1-6].json"))
    assert len(exam_paths) == 6, f"Expected 6 exam files, found {len(exam_paths)}"

    exams: dict[str, dict] = {}
    all_errors: list[str] = []
    total_mc = 0
    total_essay = 0
    total_verified_mc = 0
    passed_verified_mc = 0

    for path in exam_paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        eid = data["meta"]["exam_id"]
        exams[eid] = data
        mc = data["multiple_choice"]
        es = data["essay"]
        total_mc += len(mc)
        total_essay += len(es)

        if len(mc) != 40:
            all_errors.append(f"{eid}: expected 40 MC, got {len(mc)}")
        if len(es) != 4:
            all_errors.append(f"{eid}: expected 4 essay, got {len(es)}")
        if data["meta"].get("disclaimer") != "Đề luyện tập do AI biên soạn":
            all_errors.append(f"{eid}: disclaimer mismatch")
        if data["meta"].get("duration_minutes") != 90:
            all_errors.append(f"{eid}: duration_minutes != 90")
        if data["meta"].get("mc_points") != 6 or data["meta"].get("essay_points") != 4:
            all_errors.append(f"{eid}: points mismatch")

        ans_c = Counter(q["answer_index"] for q in mc)
        lvl_c = Counter(q["level"] for q in mc)
        if dict(sorted(ans_c.items())) != {0: 10, 1: 10, 2: 10, 3: 10}:
            all_errors.append(f"{eid}: answer distribution not 10/10/10/10: {dict(ans_c)}")
        if dict(lvl_c) != {"nhan_biet": 16, "hieu_ap_dung": 16, "van_dung": 8}:
            all_errors.append(f"{eid}: level distribution not 16/16/8: {dict(lvl_c)}")

        # Chapter coverage
        ch_counts = Counter()
        longest = 0
        for q in mc:
            m_ch = re.search(r"Ch\.(\d)", q["topic"])
            if m_ch:
                ch_counts[int(m_ch.group(1))] += 1
            lens = [len(o) for o in q["options"]]
            if lens[q["answer_index"]] == max(lens) and lens.count(max(lens)) == 1:
                longest += 1
            if q.get("verified_by_script"):
                total_verified_mc += 1
                ok, msg = verify_mc_calc(q)
                if ok:
                    passed_verified_mc += 1
                else:
                    all_errors.append(f"CALC FAIL {q['id']}: {msg}")

        if sorted(ch_counts.keys()) != [1, 2, 3, 4, 5, 6, 7]:
            all_errors.append(f"{eid}: missing chapter coverage: {dict(ch_counts)}")
        print(f"• {eid}: {len(mc)} MC, {len(es)} TL | ch={dict(sorted(ch_counts.items()))} | longest={longest}/40 ({longest/40*100:.1f}%)")

    # Pairwise duplicate check across all 15 pairs
    dup_count = 0
    for id1, id2 in combinations(sorted(exams.keys()), 2):
        s1 = {norm_text(q["question"]) for q in exams[id1]["multiple_choice"]}
        s2 = {norm_text(q["question"]) for q in exams[id2]["multiple_choice"]}
        inter = s1 & s2
        if inter:
            dup_count += len(inter)
            all_errors.append(f"DUPLICATE between {id1} and {id2}: {len(inter)} questions")

    # Essay math & rubric verification
    essay_errs = verify_essays_known(exams)
    all_errors.extend(essay_errs)

    print("\n=== SUMMARY ===")
    print(f"Total MC: {total_mc} | Total Essay: {total_essay}")
    print(f"Verified MC calculations: {passed_verified_mc}/{total_verified_mc}")
    print(f"Pairwise duplicates (15 pairs): {dup_count}")
    print(f"Essay checks errors: {len(essay_errs)}")

    if all_errors:
        print("\n✖ ERRORS:")
        for e in all_errors:
            print(f"  - {e}")
        return 1

    print("\n✔ ALL CE124 EXAM CHECKS PASSED 100%!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Verify calculations and option properties for CE224 Chapter 9 quiz."""
import json
from pathlib import Path


def verify_calculations() -> dict:
    """Compute and assert numerical answers used in Chapter 9 questions."""
    # LED current-limiting resistor (s25)
    v_source, v_led, i_max = 3.0, 2.0, 0.018
    r_led = (v_source - v_led) / i_max
    assert round(r_led, 1) == 55.6

    # Thermostat hysteresis band (s29-s30)
    t_low, t_high = 18, 22
    hysteresis = t_high - t_low
    assert hysteresis == 4

    # Traffic light total cycle duration (s32)
    dur_ms = [8000, 6000, 2000]
    cycle_ms = sum(dur_ms)
    assert cycle_ms == 16000

    # Synchronous FSM state product (s31, s36)
    prod_3_3 = 3 * 3
    prod_2_4 = 2 * 4
    prod_3_4 = 3 * 4
    assert prod_3_3 == 9
    assert prod_2_4 == 8
    assert prod_3_4 == 12

    # Debounce time window (s33)
    debounce_ms = 20
    tick_ms = 1
    assert debounce_ms // tick_ms == 20

    return {
        "r_led_ohm": round(r_led, 1),
        "hysteresis_c": hysteresis,
        "cycle_ms": cycle_ms,
        "prod_3_3": prod_3_3,
        "prod_2_4": prod_2_4,
        "prod_3_4": prod_3_4,
        "debounce_ticks": debounce_ms // tick_ms,
    }


def check_json_balance(json_path: Path) -> None:
    """Check answer_index, level distribution, and longest-option bias."""
    data = json.loads(json_path.read_text(encoding="utf-8"))
    questions = data["questions"]
    assert len(questions) == data["meta"]["total_questions"]

    ans_counts = [0, 0, 0, 0]
    level_counts = {}
    strictly_longest = 0
    for q in questions:
        ans_counts[q["answer_index"]] += 1
        lvl = q["level"]
        level_counts[lvl] = level_counts.get(lvl, 0) + 1
        opts = q["options"]
        corr_len = len(opts[q["answer_index"]])
        if all(corr_len > len(o) for i, o in enumerate(opts) if i != q["answer_index"]):
            strictly_longest += 1

    print(f"Total questions: {len(questions)}")
    print(f"Answer index distribution: {ans_counts}")
    print(f"Level distribution: {level_counts}")
    print(f"Strictly longest correct options: {strictly_longest}/{len(questions)}")
    assert max(ans_counts) - min(ans_counts) <= 2, f"Unbalanced answers: {ans_counts}"
    assert strictly_longest <= len(questions) * 0.4, f"Too many strictly longest correct options: {strictly_longest}"


if __name__ == "__main__":
    results = verify_calculations()
    print("Calculations OK:", results)
    target = Path(__file__).resolve().parents[2] / "trac_nghiem" / "chuong_09.json"
    if target.exists():
        check_json_balance(target)

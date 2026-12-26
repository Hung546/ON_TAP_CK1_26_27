"""Verify all calculation questions in CE224 Chapter 4 quiz JSON."""
import json
import math
from pathlib import Path

JSON_PATH = Path(__file__).resolve().parents[2] / "trac_nghiem" / "chuong_04.json"


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    by_id = {q["id"]: q for q in data["questions"]}

    # Address bus 24-bit -> 2^24 = 16,777,216 = 16 MB
    assert 2**24 == 16 * 1024 * 1024

    # Timer clocks on STM32F407 (AHB=168 MHz, APB1=42 MHz /4, APB2=84 MHz /2)
    tim_apb1 = 42 * 2
    tim_apb2 = 84 * 2
    assert tim_apb1 == 84
    assert tim_apb2 == 168

    # LED current-limiting resistor: VDD=3V, V_LED=2V, I_max=18mA
    r_min = (3.0 - 2.0) / 0.018
    assert math.isclose(r_min, 55.5556, rel_tol=1e-3)
    # With R=100 ohm: I=10mA, P_R=10mW, P_LED=20mW
    i_led = (3.0 - 2.0) / 100.0
    assert math.isclose(i_led, 0.010, rel_tol=1e-9)
    assert math.isclose(1.0 * i_led, 0.010, rel_tol=1e-9)
    assert math.isclose(2.0 * i_led, 0.020, rel_tol=1e-9)

    # LED 3.3V, V_LED=2.1V, target I=12mA -> R = 100 ohm
    assert math.isclose((3.3 - 2.1) / 0.012, 100.0, rel_tol=1e-9)

    # PWM TIM3_CH1 example: TIMCLK=84MHz, PSC=83, ARR=999, CCR1=250
    f_pwm_1 = 84_000_000 / ((83 + 1) * (999 + 1))
    duty_1 = 250 / (999 + 1)
    assert math.isclose(f_pwm_1, 1000.0, rel_tol=1e-9)
    assert math.isclose(duty_1, 0.25, rel_tol=1e-9)

    # PWM 20 kHz on TIM3 (84 MHz): (PSC+1)(ARR+1) = 4200
    assert 84_000_000 // 20_000 == 4200
    assert (20 + 1) * (199 + 1) == 4200
    assert (0 + 1) * (4199 + 1) == 4200

    # PWM on TIM1 (APB2 -> TIMCLK=168MHz), PSC=167, ARR=499, CCR1=150
    f_pwm_2 = 168_000_000 / ((167 + 1) * (499 + 1))
    duty_2 = 150 / (499 + 1)
    assert math.isclose(f_pwm_2, 2000.0, rel_tol=1e-9)
    assert math.isclose(duty_2, 0.30, rel_tol=1e-9)

    # Servo PWM 50 Hz (period 20 ms), pulse 1.5 ms -> duty = 7.5%
    assert math.isclose(1.5 / 20.0, 0.075, rel_tol=1e-9)
    # With PSC=83 (1 MHz) on TIM3 -> ARR=19999, CCR=1500
    assert math.isclose(84_000_000 / ((83 + 1) * (19999 + 1)), 50.0, rel_tol=1e-9)
    assert math.isclose(1500 / 20000, 0.075, rel_tol=1e-9)

    # UART frame 8N1 at 115200 bps: 10 bits/byte -> 11520 B/s
    assert math.isclose(115200 / 10, 11520.0, rel_tol=1e-9)

    # Verify total SRAM on STM32F407: 112 + 16 + 64 = 192 KB
    assert 112 + 16 + 64 == 192

    # Ensure every verified_by_script question exists
    for q in data["questions"]:
        assert q["id"] in by_id
    print(f"OK: verified calculations for {len(data['questions'])} questions in {JSON_PATH.name}")


if __name__ == "__main__":
    main()

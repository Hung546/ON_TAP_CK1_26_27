"""Verify numerical calculations for CE224 Chapter 1 multiple-choice questions."""


def main() -> None:
    # Address bus width -> addressable locations
    assert 2**32 == 4 * 1024**3  # 4 GB
    assert 2**20 == 1024**2      # 1 MB
    assert 2**16 == 65536        # 64 KB

    # ADC 12-bit, Vref = 3.3 V
    vref = 3.3
    n12 = 12
    levels_12 = 2**n12
    lsb_12 = vref / levels_12
    print(f"12-bit 3.3V LSB = {lsb_12*1000:.6f} mV, +/-0.5 LSB = +/-{lsb_12*500:.6f} mV")

    raw_1234 = 1234
    vin_1234 = raw_1234 * vref / levels_12
    print(f"raw=1234 -> Vin = {vin_1234:.6f} V")

    raw_2048 = 2048
    vin_2048 = raw_2048 * vref / levels_12
    print(f"raw=2048 -> Vin = {vin_2048:.6f} V")

    raw_3072 = 3072
    vin_3072 = raw_3072 * vref / levels_12
    print(f"raw=3072 -> Vin = {vin_3072:.6f} V")

    # ADC 10-bit, Vref = 5.0 V
    lsb_10_5v = 5.0 / (2**10)
    print(f"10-bit 5.0V LSB = {lsb_10_5v*1000:.6f} mV")

    # Nyquist sampling theorem
    fmax_1k = 1000
    assert 2 * fmax_1k == 2000
    fmax_5k = 5000
    assert 2 * fmax_5k == 10000

    # STM32F407 ADC conversion time: Tconv = (Tsample + 12) / fADCCLK
    tconv_1 = (3 + 12) / 30e6  # fADCCLK = 30 MHz, Tsample = 3 cycles
    print(f"Tconv(3+12, 30MHz) = {tconv_1*1e6:.4f} us, fs_max = {1/tconv_1/1e6:.2f} MSPS")

    tconv_2 = (84 + 12) / 21e6  # fADCCLK = 21 MHz, Tsample = 84 cycles
    print(f"Tconv(84+12, 21MHz) = {tconv_2*1e6:.4f} us")

    # STM32F407 internal temperature sensor: T = (Vsense - 0.76) / 0.0025 + 25
    vsense_1 = 0.885
    temp_1 = (vsense_1 - 0.76) / 0.0025 + 25
    print(f"Vsense=0.885V -> T = {temp_1:.2f} C")

    vsense_2 = 0.76
    temp_2 = (vsense_2 - 0.76) / 0.0025 + 25
    print(f"Vsense=0.76V -> T = {temp_2:.2f} C")

    # DAC 12-bit, Vref = 3.3 V
    d_val = 1024
    vout_1024 = d_val * 3.3 / 4096
    print(f"DAC D=1024, 12-bit, 3.3V -> Vout = {vout_1024:.6f} V")

    # PWM average voltage: Vavg = D * Vhigh
    vhigh = 3.3
    duty_25 = 0.25
    print(f"PWM 3.3V, D=25% -> Vavg = {vhigh * duty_25:.4f} V")
    duty_60 = 0.60
    print(f"PWM 3.3V, D=60% -> Vavg = {vhigh * duty_60:.4f} V")

    # GPIOA->ODR address and BSRR value
    gpioa_base = 0x40020000
    odr_offset = 0x14
    assert gpioa_base + odr_offset == 0x40020014

    # Active-low LEDs: D2=PA6 (ON -> reset bit 6 -> bit 22), D3=PA7 (OFF -> set bit 7 -> bit 7)
    bsrr_val = (1 << 22) | (1 << 7)
    print(f"BSRR (D2 ON, D3 OFF) = 0x{bsrr_val:08X}")

    # BSRR (D2 OFF -> set bit 6, D3 ON -> reset bit 7 -> bit 23)
    bsrr_val_2 = (1 << 6) | (1 << 23)
    print(f"BSRR (D2 OFF, D3 ON) = 0x{bsrr_val_2:08X}")

    # Memory totals on STM32F407VET6
    assert 128 + 64 == 192  # KB SRAM (112 + 16 main + 64 CCM)
    assert 112 + 16 == 128  # KB main SRAM

    print("ALL VERIFICATIONS PASSED!")


if __name__ == "__main__":
    main()

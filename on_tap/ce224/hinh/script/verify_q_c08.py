"""Verify numerical calculations used in CE224 Chapter 8 quiz."""


def main() -> None:
    # UART 115200 8N1
    t_bit_115200 = 1.0 / 115200 * 1e6
    t_byte_8n1 = 10 * t_bit_115200
    tp_8n1 = 115200 // 10
    assert abs(t_bit_115200 - 8.680555) < 0.01
    assert abs(t_byte_8n1 - 86.805555) < 0.05
    assert tp_8n1 == 11520

    # UART 9600 8E2
    t_byte_8e2 = 12.0 / 9600 * 1e6
    tp_8e2 = 9600 // 12
    assert abs(t_byte_8e2 - 1250.0) < 0.01
    assert tp_8e2 == 800

    # STM32 USARTDIV: f_CK = 84 MHz (APB2), OVER8 = 0, Baud = 115200
    f_ck = 84_000_000
    usartdiv = f_ck / (8 * (2 - 0) * 115200)
    assert abs(usartdiv - 45.5729) < 0.01

    # SPI wire count for n = 4 slaves
    n_slaves = 4
    spi_wires = 3 + n_slaves
    assert spi_wires == 7

    # SPI 5 MHz (7 bytes = 56 clocks) vs I2C 400 kHz (9 bytes * 9 clocks = 81 clocks)
    t_spi_us = (7 * 8) / 5e6 * 1e6
    t_i2c_us = (9 * 9) / 400e3 * 1e6
    ratio = t_i2c_us / t_spi_us
    assert abs(t_spi_us - 11.2) < 0.01
    assert abs(t_i2c_us - 202.5) < 0.01
    assert abs(ratio - 18.08) < 0.1

    # I2C arbitration: 0x44 vs 0x4C (7-bit MSB first)
    m1 = f"{0x44:07b}"
    m2 = f"{0x4C:07b}"
    assert m1 == "1000100"
    assert m2 == "1001100"
    first_diff = next(i for i, (a, b) in enumerate(zip(m1, m2), start=1) if a != b)
    assert first_diff == 4
    assert m1[first_diff - 1] == "0"

    # HAL 8-bit shifted address for MPU6050 (0x68)
    assert (0x68 << 1) == 0xD0

    # Packet overhead: 6 bytes header + 2 bytes CRC, 12 bytes payload
    overhead = (6 + 2) / (6 + 2 + 12) * 100
    assert abs(overhead - 40.0) < 0.01

    # Crossbar n=8 switches (n^2) vs multistage n*log2(n)
    assert 8 ** 2 == 64
    assert 8 * 3 == 24

    print("ALL VERIFIED OK: CE224 Chapter 8 calculations match quiz answers.")


if __name__ == "__main__":
    main()

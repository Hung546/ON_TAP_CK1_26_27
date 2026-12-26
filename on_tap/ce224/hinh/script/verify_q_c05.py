"""Verify numerical and algorithmic answers for CE224 Chapter 5 quiz."""


def verify_all():
    # 1. CPU cycle time and DWT->CYCCNT overflow at 168 MHz
    freq_hz = 168_000_000
    cycle_ns = 1e9 / freq_hz
    assert round(cycle_ns, 2) == 5.95, f"cycle_ns={cycle_ns}"

    overflow_s = (2**32) / freq_hz
    assert abs(overflow_s - 25.565) < 0.01, f"overflow_s={overflow_s}"

    # 2. Cycle count to microseconds conversion
    dt_cycles = 1680
    dt_us = dt_cycles / 168.0
    assert dt_us == 10.0

    # 3. FPU hard vs soft vs double (1000 float multiplications @ 168 MHz)
    cyc_hard = 1060
    cyc_double = 3200
    cyc_soft = 22400
    t_hard_us = cyc_hard / 168.0
    t_double_us = cyc_double / 168.0
    t_soft_us = cyc_soft / 168.0
    speedup_hard_vs_soft = cyc_soft / cyc_hard
    assert round(t_hard_us, 1) == 6.3
    assert round(t_double_us, 1) == 19.0
    assert round(t_soft_us, 1) == 133.3
    assert round(speedup_hard_vs_soft, 1) == 21.1

    # 4. Struct alignment (4-byte int, 1-byte char, 2-byte short)
    def struct_size(fields):
        offset = 0
        max_align = 1
        for size in fields:
            max_align = max(max_align, size)
            if offset % size != 0:
                offset += size - (offset % size)
            offset += size
        if offset % max_align != 0:
            offset += max_align - (offset % max_align)
        return offset

    assert struct_size([1, 4, 1]) == 12   # char, int, char
    assert struct_size([4, 1, 1]) == 8    # int, char, char
    assert struct_size([1, 2, 4, 1]) == 12  # char, short, int, char
    assert struct_size([4, 2, 1, 1]) == 8   # int, short, char, char

    # 5. Cortex-M ISR auto-stacked context size (8 words x 4 bytes)
    isr_words = 8
    isr_bytes = isr_words * 4
    assert isr_bytes == 32

    # 6. Little-endian representation of 0x12345678
    val = 0x12345678
    le_bytes = list(val.to_bytes(4, byteorder="little"))
    assert le_bytes == [0x78, 0x56, 0x34, 0x12]

    # 7. Little-endian 32-bit byte-swap (__REV)
    rev_val = int.from_bytes(val.to_bytes(4, byteorder="little"), byteorder="big")
    assert rev_val == 0x78563412

    print("OK: All CE224 Chapter 5 calculations verified.")


if __name__ == "__main__":
    verify_all()

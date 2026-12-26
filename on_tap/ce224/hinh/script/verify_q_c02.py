"""Verify calculation questions in CE224 Chapter 2 quiz (chuong_02.json)."""
import json
import os

# q30: 2^20 bytes = 1 MiB
q30 = 2**20 / (1024 * 1024)
assert q30 == 1.0, q30

# q31: 64 MiB -> log2(64 * 1024^2) = 26 bits
q31 = (64 * 1024 * 1024).bit_length() - 1
assert q31 == 26, q31

# q32: f = 2 kHz, Ton = 125 us -> D = 25%
T_us = 1e6 / 2000
q32 = (125 / T_us) * 100
assert abs(q32 - 25.0) < 1e-9, q32

# q33: f = 500 Hz, D = 35% -> Ton = 0.70 ms
T_ms = 1e3 / 500
q33 = 0.35 * T_ms
assert abs(q33 - 0.70) < 1e-9, q33

# q34: SRAM 0x20000000..0x3FFFFFFF -> 512 MiB (0.5 GiB)
size_bytes = 0x3FFFFFFF - 0x20000000 + 1
assert size_bytes == 512 * 1024 * 1024, size_bytes

# q35: 2^16 cells * 2 bytes/cell = 128 KiB
q35 = (2**16 * 2) / 1024
assert q35 == 128.0, q35

print("ALL CE224 Ch.2 calculation checks PASSED!")

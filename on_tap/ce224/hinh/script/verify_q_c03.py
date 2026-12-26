"""Verification script for CE224 Chapter 3 quiz calculation questions."""

import math


def verify_cache_params(m, S, E, B):
    """Compute cache bit fields (t, s, b) and total data capacity C in bytes."""
    b = int(math.log2(B))
    s = int(math.log2(S))
    t = m - s - b
    C = S * E * B
    return t, s, b, C


def verify_amat(miss_rate, hit_cost, miss_cost):
    """Compute Average Memory Access Time (AMAT) in clock cycles."""
    return (1.0 - miss_rate) * hit_cost + miss_rate * miss_cost


def main():
    # Q: (m, S, E, B) = (32, 8, 1, 8)
    assert verify_cache_params(32, 8, 1, 8) == (26, 3, 3, 64)

    # Q: (m, S, E, B) = (32, 64, 4, 32)
    assert verify_cache_params(32, 64, 4, 32) == (21, 6, 5, 8192)

    # Q: Fully associative (m=32, S=1, E=16, B=16)
    assert verify_cache_params(32, 1, 16, 16) == (28, 0, 4, 256)

    # Q: AMAT for 2 KB, 4 KB, 8 KB caches with miss_cost = 20
    assert math.isclose(verify_amat(0.15, 2, 20), 4.700, rel_tol=1e-9)
    assert math.isclose(verify_amat(0.065, 3, 20), 4.105, rel_tol=1e-9)
    assert math.isclose(verify_amat(0.05565, 4, 20), 4.8904, rel_tol=1e-9)

    # Q: AMAT from slide 35 exercise (miss=15%, hit=3, miss_cost=25)
    assert math.isclose(verify_amat(0.15, 3, 25), 6.300, rel_tol=1e-9)

    # Q: Custom AMAT problem (miss=10%, hit=2, miss_cost=30)
    assert math.isclose(verify_amat(0.10, 2, 30), 4.800, rel_tol=1e-9)

    # Q: int data[16] with 4 bytes/int and block size B=8 bytes
    array_bytes = 16 * 4
    block_bytes = 8
    cold_misses = math.ceil(array_bytes / block_bytes)
    assert array_bytes == 64 and cold_misses == 8

    # Q: int data[32] with 4 bytes/int and block size B=16 bytes
    assert math.ceil((32 * 4) / 16) == 8

    # Q: ART Accelerator instruction cache capacity: 64 lines * 128 bits
    art_bytes = (64 * 128) // 8
    assert art_bytes == 1024

    print("ALL CHAPTER 3 CALCULATIONS VERIFIED: PASS")


if __name__ == "__main__":
    main()

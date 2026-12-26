"""Verify numerical calculations for CE224 Chapter 7 quiz questions."""

import math


def amdahl_speedup(p: float, n: float) -> float:
    """Compute Amdahl speedup S(N) for parallelizable fraction p and n cores."""
    return 1.0 / ((1.0 - p) + p / n)


def amdahl_required_p(target_s: float, n: int) -> float:
    """Solve for required parallelizable fraction P to reach target_s on n cores."""
    return (1.0 - 1.0 / target_s) / (1.0 - 1.0 / n)


def main() -> None:
    # Amdahl calculations
    assert abs(amdahl_speedup(0.85, 2) - 1.74) < 0.01
    assert abs(amdahl_speedup(0.85, 4) - 2.76) < 0.01
    assert abs(amdahl_speedup(0.85, 16) - 4.92) < 0.01
    assert abs(amdahl_speedup(0.85, 64) - 6.12) < 0.01
    assert abs(1.0 / (1.0 - 0.85) - 6.67) < 0.01
    assert abs(amdahl_required_p(10.0, 16) - 0.96) < 1e-6

    # Additional Amdahl quiz numbers
    assert abs(amdahl_speedup(0.75, 4) - 1.0 / (0.25 + 0.75 / 4)) < 1e-9
    assert abs(amdahl_speedup(0.75, 4) - 16.0 / 7.0) < 1e-9
    assert abs(1.0 / (1.0 - 0.80) - 5.0) < 1e-9
    assert abs(amdahl_speedup(0.90, 10) - 1.0 / 0.19) < 1e-9
    assert abs(amdahl_required_p(4.0, 8) - 6.0 / 7.0) < 1e-9

    # Topology costs & latency
    n_ports = 8
    assert n_ports * n_ports == 64  # Crossbar 8x8
    assert (n_ports // 2) * int(math.log2(n_ports)) == 12  # Omega 8x8 switches
    assert int(math.log2(n_ports)) == 3  # Omega 8x8 stages

    n_16 = 16
    assert n_16 * n_16 == 256  # Crossbar 16x16
    assert (n_16 // 2) * int(math.log2(n_16)) == 32  # Omega 16x16 switches
    assert int(math.log2(n_16)) == 4  # Omega 16x16 stages
    assert 2 * (int(math.sqrt(n_16)) - 1) == 6  # Mesh 2D 4x4 diameter

    n_64 = 64
    assert 2 * (int(math.sqrt(n_64)) - 1) == 14  # Mesh 2D 8x8 diameter

    # Dynamic power comparison: 2 cores @ 100 MHz, 0.8V vs 1 core @ 200 MHz, 1.0V
    p_single = 1 * (1.0 ** 2) * 200
    p_dual_lower_v = 2 * (0.8 ** 2) * 100
    assert abs(p_dual_lower_v / p_single - 0.64) < 1e-9

    # Hu's level scheduling example (s34 BT3)
    # t1 -> {t2, t3}, t2 -> {t4, t5}, t3 -> t6, all e_i = 1
    e = {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1}
    succ = {1: [2, 3], 2: [4, 5], 3: [6], 4: [], 5: [], 6: []}
    level = {}
    for node in [6, 5, 4, 3, 2, 1]:
        if not succ[node]:
            level[node] = e[node]
        else:
            level[node] = e[node] + max(level[s] for s in succ[node])
    assert level == {6: 1, 5: 1, 4: 1, 3: 2, 2: 2, 1: 3}

    print("ALL CE224 CH7 VERIFICATIONS PASSED")
    print(f"Amdahl P=0.85: S(2)={amdahl_speedup(0.85, 2):.2f}, S(4)={amdahl_speedup(0.85, 4):.2f}, "
          f"S(16)={amdahl_speedup(0.85, 16):.2f}, S(64)={amdahl_speedup(0.85, 64):.2f}, Smax={1/0.15:.2f}")
    print(f"Amdahl P for S(16)=10: {amdahl_required_p(10, 16)*100:.1f}%")
    print(f"Amdahl P=0.75, N=4: {amdahl_speedup(0.75, 4):.2f}x")
    print(f"Amdahl P=0.90, N=10: {amdahl_speedup(0.90, 10):.2f}x")
    print(f"Omega 8x8 switches={12}, stages={3}; Omega 16x16 switches={32}, stages={4}")
    print(f"Mesh 2D 4x4 diameter={6}; 8x8 diameter={14}")
    print(f"Power ratio (2 cores @ 0.8V,100MHz vs 1 core @ 1.0V,200MHz): {p_dual_lower_v/p_single:.2f}")


if __name__ == "__main__":
    main()

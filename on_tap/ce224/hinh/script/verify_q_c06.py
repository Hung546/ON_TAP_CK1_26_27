"""Verify numerical and scheduling answers for CE224 Chapter 6 quiz."""

import math
from math import gcd


def lcm(a, b):
    return a * b // gcd(a, b)


def rm_bound(n):
    return n * (2 ** (1.0 / n) - 1.0)


def simulate_rm(tasks, horizon):
    """Simulate preemptive Rate Monotonic scheduling (shorter period = higher priority)."""
    # tasks: list of (name, e, p)
    ordered = sorted(tasks, key=lambda t: t[2])
    rem = {}
    dl = {}
    timeline = []
    misses = 0

    for t in range(horizon):
        for name, e, p in ordered:
            if t % p == 0:
                if rem.get(name, 0) > 0:
                    misses += 1
                rem[name] = e
                dl[name] = t + p
        chosen = None
        for name, e, p in ordered:
            if rem.get(name, 0) > 0:
                chosen = name
                break
        if chosen is not None:
            rem[chosen] -= 1
            timeline.append(chosen)
        else:
            timeline.append("IDLE")
    return timeline, misses


def simulate_edf(tasks, horizon):
    """Simulate preemptive Earliest Deadline First scheduling."""
    rem = {}
    dl = {}
    timeline = []
    misses = 0

    for t in range(horizon):
        for name, e, p in tasks:
            if t % p == 0:
                if rem.get(name, 0) > 0:
                    misses += 1
                rem[name] = e
                dl[name] = t + p
        ready = [name for name, _, _ in tasks if rem.get(name, 0) > 0]
        if ready:
            chosen = min(ready, key=lambda nm: dl[nm])
            rem[chosen] -= 1
            timeline.append(chosen)
        else:
            timeline.append("IDLE")
    return timeline, misses


def main():
    # Q: Liu & Layland bound for n=2, n=3, n=4
    assert math.isclose(rm_bound(2), 0.828427, rel_tol=1e-4)
    assert math.isclose(rm_bound(3), 0.779763, rel_tol=1e-4)
    assert math.isclose(rm_bound(4), 0.756828, rel_tol=1e-4)

    # Q: Utilization of T1(1,2), T2(1,3) — slide 32 example
    u1 = 1 / 2 + 1 / 3
    assert math.isclose(u1, 5 / 6, rel_tol=1e-6)
    assert u1 > rm_bound(2) and u1 <= 1.0
    tl_rm1, miss_rm1 = simulate_rm([("T1", 1, 2), ("T2", 1, 3)], lcm(2, 3))
    assert miss_rm1 == 0
    assert tl_rm1 == ["T1", "T2", "T1", "T2", "T1", "IDLE"]

    # Q: Utilization of T1(1,4), T2(7,10) — slide 33 example
    u2 = 1 / 4 + 7 / 10
    assert math.isclose(u2, 0.95, rel_tol=1e-6)
    assert u2 <= 1.0
    tl_edf2, miss_edf2 = simulate_edf([("T1", 1, 4), ("T2", 7, 10)], lcm(4, 10))
    assert miss_edf2 == 0
    assert tl_edf2[8] == "T2" and tl_edf2[9] == "T1"

    # Q: RM on T1(1,4), T2(7,10) — check whether RM misses or succeeds
    tl_rm2, miss_rm2 = simulate_rm([("T1", 1, 4), ("T2", 7, 10)], lcm(4, 10))
    print(f"RM on T1(1,4),T2(7,10): miss={miss_rm2}, timeline={tl_rm2}")

    # Q: FreeRTOS stack words to bytes on Cortex-M (4 bytes/word)
    assert 128 * 4 == 512
    assert 256 * 4 == 1024

    # Q: Response time o_i = f_i - r_i and max lateness L_max = max(f_i - d_i)
    assert (12 - 2) == 10
    assert max(8 - 10, 12 - 11, 15 - 16) == 1

    # Q: Utilization of 3-task set T1(1,4), T2(2,5), T3(1,10)
    u3 = 1 / 4 + 2 / 5 + 1 / 10
    assert math.isclose(u3, 0.75, rel_tol=1e-6)
    assert u3 <= rm_bound(3)

    # Q: Utilization of T1(2,5), T2(3,10), T3(2,10)
    u4 = 2 / 5 + 3 / 10 + 2 / 10
    assert math.isclose(u4, 0.90, rel_tol=1e-6)
    assert u4 > rm_bound(3) and u4 <= 1.0

    # Q: Overloaded set T1(2,4), T2(4,6) -> u = 0.5 + 0.6667 = 1.1667 > 1
    u5 = 2 / 4 + 4 / 6
    assert u5 > 1.0

    print("ALL_CHECKS_PASSED")
    print(f"rm_bound(2)={rm_bound(2):.4f}, rm_bound(3)={rm_bound(3):.4f}, rm_bound(4)={rm_bound(4):.4f}")
    print(f"u1={u1:.4f}, u2={u2:.2f}, u3={u3:.2f}, u4={u4:.2f}, u5={u5:.4f}")


if __name__ == "__main__":
    main()

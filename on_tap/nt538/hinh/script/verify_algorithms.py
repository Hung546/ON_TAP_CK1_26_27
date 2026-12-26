#!/usr/bin/env python3
"""Verify all worked examples and recurrence/complexity bounds for NT538."""
import math


def test_parallel_reduce():
    A = [1, 3, 2, 6, 5, 4, 8, 7]
    # Algorithm 1: shrinking by pairs
    cur = A[:]
    rounds = []
    ops = 0
    while len(cur) > 1:
        if len(cur) % 2 == 1:
            cur.append(0)
        nxt = [cur[2 * i] + cur[2 * i + 1] for i in range(len(cur) // 2)]
        ops += len(nxt)
        rounds.append(nxt)
        cur = nxt
    assert cur[0] == sum(A) == 36
    assert ops == 7 == len(A) - 1
    assert len(rounds) == 3 == int(math.log2(len(A)))
    print(f"[PASS] parallel_reduce: rounds={rounds}, work={ops}, depth={len(rounds)}")


def test_prefix_sum():
    A = [1, 2, 3, 4, 5, 6, 7, 8]
    expected = [1, 3, 6, 10, 15, 21, 28, 36]

    # Algorithm 2: problem-size shrinking (0-indexed, L2 s26)
    def prefix_sum_shrink(In):
        n = len(In)
        if n == 1:
            return [In[0]]
        B = [In[2 * i] + In[2 * i + 1] for i in range(n // 2)]
        C = prefix_sum_shrink(B)
        Out = [0] * n
        Out[0] = In[0]
        for i in range(1, n):
            if i % 2 == 1:
                Out[i] = C[i // 2]
            else:
                Out[i] = C[i // 2 - 1] + In[i]
        return Out

    out_shrink = prefix_sum_shrink(A)
    assert out_shrink == expected, f"{out_shrink} != {expected}"

    # Algorithm 1: D&C scan_r (0-indexed half-open [s, t))
    def build_reduce_sums(arr, s, t):
        if s == t - 1:
            return {("leaf", s): arr[s]}
        mid = (s + t) // 2
        d = {}
        d.update(build_reduce_sums(arr, s, mid))
        d.update(build_reduce_sums(arr, mid, t))
        d[(s, t)] = sum(arr[s:t])
        return d

    B = [0] * len(A)
    def scan_r(arr, B, s, t, offset):
        if s == t - 1:
            B[s] = offset + arr[s]
            return
        mid = (s + t) // 2
        left_sum = sum(arr[s:mid])
        scan_r(arr, B, s, mid, offset)
        scan_r(arr, B, mid, t, offset + left_sum)

    scan_r(A, B, 0, len(A), 0)
    assert B == expected, f"{B} != {expected}"
    print(f"[PASS] prefix_sum: both D&C and shrinking give {expected}")


def test_parallel_fibonacci():
    calls = 0
    def F(n):
        nonlocal calls
        calls += 1
        if n <= 1:
            return n
        return F(n - 1) + F(n - 2)

    val = F(5)
    assert val == 5 and calls == 15
    # Verify exact call count formula: C(n) = 2*F(n+1) - 1
    assert calls == 2 * 8 - 1
    phi = (1 + math.sqrt(5)) / 2
    assert abs(phi - 1.6180339887) < 1e-6
    print(f"[PASS] parallel_fibonacci: F(5)={val}, calls={calls}, phi={phi:.4f}")


def test_matrix_multiplication():
    X = [[1, 2], [3, 4]]
    Y = [[5, 6], [7, 8]]
    Z_seq = [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    # 8-way block formula (corrected Z22 = X21*Y12 + X22*Y22)
    Z_blk = [
        [X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
        [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]],
    ]
    assert Z_seq == Z_blk == [[19, 22], [43, 50]]
    # Master theorem check for W(N) = 8 W(N/2) + O(N^2)
    assert math.log(8, 2) == 3.0
    print(f"[PASS] matrix_multiplication: Z={Z_blk}, log2(8)=3")


def test_flatten():
    A = [["a0", "a1", "a2"], ["b0", "b1", "b2", "b3", "b4"], ["c0", "c1"], ["d0", "d1", "d2"], ["e0", "e1", "e2", "e3"]]
    S = [len(sub) for sub in A]
    assert S == [3, 5, 2, 3, 4]
    offset = []
    acc = 0
    for s in S:
        offset.append(acc)
        acc += s
    assert offset == [0, 3, 8, 10, 13]
    B = [None] * acc
    for i, sub in enumerate(A):
        for j, val in enumerate(sub):
            B[offset[i] + j] = val
    assert B[5] == "b2" and B[14] == "e1" and len(B) == 17
    print(f"[PASS] flatten: S={S}, offset={offset}, B[5]={B[5]}, B[14]={B[14]}")


def test_tableau_edit_distance():
    A = "atcacac"
    B = "tcat"
    m, n = len(B), len(A)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if B[i - 1] == A[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1)
    # Match exact L3 slide 26 table row by row
    expected_rows = [
        [0, 1, 2, 3, 4, 5, 6, 7],
        [1, 2, 1, 2, 3, 4, 5, 6],
        [2, 3, 2, 1, 2, 3, 4, 5],
        [3, 2, 3, 2, 1, 2, 3, 4],
        [4, 3, 2, 3, 2, 3, 4, 5],
    ]
    assert dp == expected_rows, f"{dp} != {expected_rows}"
    # Check 4-way and 9-way exponents
    d4 = math.log(3, 2)
    d9 = math.log(5, 3)
    assert abs(d4 - 1.58496) < 1e-3 and abs(d9 - 1.46497) < 1e-3
    print(f"[PASS] tableau_edit_distance: S[4][7]={dp[m][n]}, log2(3)={d4:.2f}, log3(5)={d9:.2f}")


def test_parallel_filter():
    A = [6, 2, 9, 4, 1, 3, 5, 8, 7, 0]
    pivot = 6
    flag = [1 if x < pivot else 0 for x in A]
    assert flag == [0, 1, 0, 1, 1, 1, 1, 0, 0, 1]
    scan1 = []
    acc = 0
    for f in flag:
        acc += f
        scan1.append(acc)
    assert scan1 == [0, 1, 1, 2, 3, 4, 5, 5, 5, 6]
    scan2 = [(i + 1) - scan1[i] for i in range(len(A))]
    assert scan2 == [1, 1, 2, 2, 2, 2, 2, 3, 4, 4]
    left = [A[i] for i in range(len(A)) if flag[i] == 1]
    right = [A[i] for i in range(len(A)) if flag[i] == 0]
    assert left == [2, 4, 1, 3, 5, 0] and right == [6, 9, 8, 7]
    print(f"[PASS] parallel_filter: left={left}, right={right}")


def test_parallel_quicksort():
    A = [6, 2, 9, 4, 1, 3, 5, 8, 7, 0]
    def pqsort(arr):
        if len(arr) <= 1:
            return arr
        p = arr[0]
        lt = [x for x in arr if x < p]
        eq = [x for x in arr if x == p]
        gt = [x for x in arr if x > p]
        return pqsort(lt) + eq + pqsort(gt)
    assert pqsort(A) == sorted(A) == list(range(10))
    print(f"[PASS] parallel_quicksort: {pqsort(A)}")


def test_parallel_mergesort():
    A = [2, 3, 4, 6, 9]
    B = [0, 1, 5, 7, 8]
    def pmerge(a, b):
        if not a:
            return b[:]
        if not b:
            return a[:]
        m = len(a) // 2
        val = a[m]
        # count elements in b strictly less than val (binary search)
        lo, hi = 0, len(b)
        while lo < hi:
            mid = (lo + hi) // 2
            if b[mid] < val:
                lo = mid + 1
            else:
                hi = mid
        m2 = lo
        return pmerge(a[:m], b[:m2]) + [val] + pmerge(a[m + 1:], b[m2:])

    merged = pmerge(A, B)
    assert merged == list(range(10))
    print(f"[PASS] parallel_mergesort: merged={merged}")


def test_deterministic_knuth_shuffle():
    A_seq = list("abcdefgh")
    H = [1, 1, 2, 4, 2, 3, 4, 2]  # 1-indexed H[1..8]
    # Sequential Knuth shuffle (L5 s24: for i = n down to 1: swap(A[H[i]], A[i]))
    for i in range(8, 0, -1):
        j = H[i - 1]
        A_seq[i - 1], A_seq[j - 1] = A_seq[j - 1], A_seq[i - 1]

    # Parallel deterministic Knuth shuffle (L5 s38: priority write max index)
    A_par = list("abcdefgh")
    remaining = list(range(1, 9))
    rounds = []
    while remaining:
        R = [0] * 9
        for i in remaining:
            hi = H[i - 1]
            R[i] = max(R[i], i)
            R[hi] = max(R[hi], i)
        winners = [i for i in remaining if R[i] == i and R[H[i - 1]] == i]
        for i in winners:
            hi = H[i - 1]
            A_par[i - 1], A_par[hi - 1] = A_par[hi - 1], A_par[i - 1]
        rounds.append((winners, A_par[:]))
        remaining = [i for i in remaining if i not in winners]

    assert A_par == A_seq, f"Parallel {A_par} != Sequential {A_seq}"
    assert rounds[0][0] == [6, 7, 8]
    print(f"[PASS] deterministic_knuth_shuffle: seq==par=={''.join(A_par)}, rounds={[w for w, _ in rounds]}")
    print(f"       Round 1 A={''.join(rounds[0][1])} (slide L5 s40 showed ahgfedcb — note difference!)")


if __name__ == "__main__":
    test_parallel_reduce()
    test_prefix_sum()
    test_parallel_fibonacci()
    test_matrix_multiplication()
    test_flatten()
    test_tableau_edit_distance()
    test_parallel_filter()
    test_parallel_quicksort()
    test_parallel_mergesort()
    test_deterministic_knuth_shuffle()
    print("\nALL 10 NT538 ALGORITHM VERIFICATIONS PASSED!")

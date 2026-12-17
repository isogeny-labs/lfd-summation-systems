"""Exact support counts and a comparison with the full binary filtration."""

from math import comb

from check_active import require


def core(k, d):
    return set(range(d)) | {
        ((1 << i) + c) % (1 << k) for i in range(k) for c in range(d)
    }


def width(k, d):
    h = d.bit_length() - 1
    return (2 << h) + (k - h - 1) * d


def main():
    cases = 0
    for k in range(2, 11):
        for d in range(1, 1 << k):
            indices = core(k, d)
            expected = {0} | {
                e for e in range(1, 1 << k) if e - (1 << (e.bit_length() - 1)) < d
            }
            require(indices == expected and len(indices) == width(k, d), (k, d))
            cases += 1
    print("interval checks", cases)
    print("m k D full_columns core_columns")
    for m in range(2, 9):
        for k in range(m, 65):
            n, r = m * k, m - 1
            B = n - k
            D = B + r + 1
            full = sum(comb(n, j) for j in range(D + 1))
            masked = width(k, 1 << r) << B
            require(1 << (n - 1) <= full <= 1 << n and masked <= full, (k, m))
            if m in (2, 5) and k in (8, 16, 32):
                print(m, k, D, full, masked)


if __name__ == "__main__":
    main()

"""Check bare-column radix masks and exhaust tiny binomial instances."""

from itertools import combinations

from check_active import P, insert, plus, require, selectors, times
from check_mask import restricted_basis


def contains_one(rows, B, k, r, mask):
    basis = restricted_basis(rows, B, k, B + r + 1, mask)
    return insert(basis, {(0, 0): 1}) is None


def radix(B, k, r, b):
    M, N, L = 1 << B, 1 << k, 1 << r
    mask = {(a, j) for a in range(M) for j in range(L + 1)}
    for i in range(0, k, b):
        h = 1 << i
        mask.update((a, h + c) for a in range(M) for c in range(L))
        mask.update((0, h * j) for j in range(1, 1 << min(b, k - i)))
    return mask


def main():
    counts = []
    for k in [2, 3]:
        q = {(0, 1): 1, (0, 0): P - 3}
        for size in range(2, k + 2):
            found = 0
            for extra in combinations(range(2, 1 << k), size - 2):
                mask = {(0, j) for j in (0, 1, *extra)}
                found += contains_one([q], 0, k, 1, mask)
            require(bool(found) == (size == k + 1), "minimal mask")
            counts.append((k, size, found))
    print("depth, size, successes", counts)

    n = 0
    for B, k, r in [(0, 3, 1), (1, 4, 1), (1, 5, 2), (2, 4, 1), (1, 6, 1)]:
        M, N, L = 1 << B, 1 << k, 1 << r
        for b in range(1, B + r + 1):
            mask = radix(B, k, r, b)
            for unit in [False, True]:
                q = {}
                for i, e in enumerate(selectors(B)):
                    # X^d-3 has no N-th root if N/gcd(N,d) < 16.
                    d = L if i % 2 == 0 else 1
                    if unit and N // d >= 16:
                        # Irreducible with norm 1, roots have order dividing 18 and exceeding 2.
                        f = plus(plus(times(e, 0, 2, M, N), times(e, 0, 1, M, N), 3), e)
                    else:
                        f = plus(times(e, 0, d, M, N), e, -3 if unit else -1)
                    q = plus(q, f)
                require(contains_one([q], B, k, r, mask) == unit, (B, k, r, b, unit))
                n += 1
    print("radix checks", n)


if __name__ == "__main__":
    main()

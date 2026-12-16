"""Exercise the balanced support bound with independent finite closure tests."""

from random import Random

from check_active import P, degree, plus, selectors, times
from check_mask import audit


def mask(B, k, L, terms):
    allowed = {(a, j) for a in range(1 << B) for j in range(L + 1)}
    allowed.update((0, j) for j in range(1 << k))
    for a, j in terms:
        while a:
            allowed.add((a, j))
            a &= a - 1
    return allowed


def main():
    fixed = extras = 0
    rng = Random(641)
    for B, k, r, L in [(2, 3, 1, 2), (2, 4, 2, 6), (3, 4, 1, 2), (1, 3, 2, 5)]:
        M, N = 1 << B, 1 << k
        for seed in range(8):
            rows = [{}, {}]
            for index, e in enumerate(selectors(B)):
                d = (index + seed) % (L + 1)
                f = times(e, 0, d, M, N)
                if d:
                    f = plus(f, e, -1 if seed % 2 else rng.randrange(1, P))
                rows[index % 2] = plus(rows[index % 2], f)
            late = {(1, N - 1): 1, (M - 1, L + 1): 3}
            for T in range(B + r + 1, B + k + 1):
                audit(rows, B, k, r, T, mask(B, k, L, []))
                fixed += 1
                extended = rows + ([late] if degree(late) <= T else [])
                terms = [(a, j) for f in extended for a, j in f]
                terms.append((M - 1, N // 2))
                audit(extended, B, k, r, T, mask(B, k, L, terms))
                extras += 1
    print("balanced masks", fixed, "with query and visible extras", extras)


if __name__ == "__main__":
    main()

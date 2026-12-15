"""Check forward and backward polynomial identities independently."""

from check_depth import samples
from check_transfer import require
from stage_cut import minimal
from stage_depth import DepthLaw
from stage_polynomial import chain, pullback
from stage_scan import evaluate_mod
from stages import monic_gcd, residues


def main():
    forward = backward = 0
    for prime, p in samples():
        bound = DepthLaw(p, prime).bound + 2
        table = chain(p, bound, prime)
        for j, t in enumerate(residues(p, bound, prime)):
            mu = table[j]
            require(minimal(t, p, prime) == mu, (prime, p, j, mu))
            forward += 1
            if j:
                prev = table[j - 1]
                a = {i // 2: c for i, c in prev.items() if i % 2 == 0}
                b = {i // 2: c for i, c in prev.items() if i % 2}
                require(max(prev) - max(mu) == max(monic_gcd(a, b, prime)), "loss")
            for test in [
                {0: 1},
                {1: 1},
                {1: 1, 0: prime - 1},
                {2: 1, 0: prime - 1},
                p,
                mu,
            ]:
                oracle = monic_gcd(p, evaluate_mod(test, t, p, prime), prime)
                require(pullback(table, j, test, prime) == oracle, (p, j, test))
                backward += 1
    require(chain({0: 1}, 2, 3) == [{0: 1}] * 3, "unit")
    # 1 and 4 in F17 first merge on the second squaring.
    require(list(map(max, chain({2: 1, 1: 12, 0: 4}, 2, 17))) == [2, 2, 1], "plateau")
    print("minimal polynomials", forward, "pullbacks", backward)


if __name__ == "__main__":
    main()

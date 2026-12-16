"""Finite rankings for the eighth comparison. No asymptotic inference."""

from itertools import product
from math import gcd, log2

from check_minimizer import finite, octave
from check_second_states import require
from check_sixth_states import direct, recurse


def ranking():
    pairs = [(p, q) for p in range(1, 64, 2) for q in range(1, 64, 2)
             if gcd(p, q) == 1]
    require(len(pairs) == len({octave(p, q) for p, q in pairs}) == 825)
    small = [t for t in pairs if max(t) <= 31]
    require(len(small) == 213)
    first = [(p, 1) for p in (1, 3, 5, 11, 21, 15, 17)]
    for model in ("entry", "column"):
        start = finite(12, model, pairs)
        end = finite(16, model, pairs)
        score = {t: end[t]/start[t] for t in pairs}
        for group, candidate in ((small, (7, 1)), (pairs, (43, 1))):
            order = sorted(group, key=score.get, reverse=True)
            require(order[:8] == first + [candidate])
            require(all(score[a] > score[b] for a, b in zip(order[:8], order[1:9])))
            print(model, len(group), "pairs, eighth finite estimate",
                  octave(*candidate), f"{-log2(score[candidate])/4:.9f}")
        require(order[8] == (7, 1))


def examples():
    for p in (7, 43):
        count = 0
        for depth, target in product(range(1, 7), range(p+1)):
            args = (p, depth, target, (1, 2), (-3, 1), (2, -1))
            value = direct(*args)
            require(value == recurse(*args))
            if target == 0 and depth in (1, 6):
                print("p", p, "depth", depth, "target zero", value)
            count += 1
        print(count, "direct column tests passed")


if __name__ == "__main__":
    ranking()
    examples()

"""Exact coverage of odd pairs and separate finite-depth ranking examples."""

from collections import Counter
from fractions import Fraction
from math import gcd, log2

from check_eighth_classes import DELAYED, ORDINARY
from check_minimizer import cyclic_correlation, finite, octave, weights


FIRST = [(n, 1) for n in (1, 3, 5, 11, 21, 15, 17, 43, 7)]
WINDOWS = DELAYED + ((1, 1, 10, 6),)


def require(value):
    if not value:
        raise ArithmeticError("ninth-slope check failed")


def classify(p, q):
    # Clear the odd denominator before choosing a sign. For a delayed
    # match, delta/q is exactly the difference from the specified center
    # after multiplication by its denominator.
    matches = []
    for sign in (1, -1):
        for m, group in ORDINARY.items():
            for a in group:
                if (sign*p - a*q) % m == 0:
                    matches.append(("ordinary", (m, a), None))
        for a, b, D, _ in WINDOWS:
            delta = sign*b*p - a*q
            if delta % (2 << D):
                continue
            if not delta:
                require((p, q) == (a, b))
                matches.append(("center", (a, b), None))
                continue
            c = (delta & -delta).bit_length() - 1
            w = Fraction(delta, q << c)
            require(c > D and w.numerator % 2 and w.denominator % 2)
            matches.append(("delay", (a, b), c))
    require(len(matches) == 1)
    return matches[0]


def coverage():
    # Traverse both test sets in one pass. For p+q < 2048 a match at
    # ±1 mod 2048 forces p=q, hence p=q=1 by coprimality.
    pairs = []
    centers = set()
    total, small, delays = Counter(), Counter(), Counter()
    for p in range(1, 2048, 2):
        for q in range(1, 2048-p, 2):
            if gcd(p, q) != 1:
                continue
            kind, key, c = classify(p, q)
            total[kind] += 1
            linked = (p-q) % 2048 == 0 or (p+q) % 2048 == 0
            require(linked == (key == (1, 1)) == (p == q == 1))
            if kind == "center":
                centers.add((p, q))
            if max(p, q) <= 127:
                pairs.append((p, q))
                small[kind] += 1
                if kind == "delay":
                    delays[c] += 1
                    require(key not in ((1, 1), (1, 3)))
    require(centers == set(FIRST) | {(1, 3)})
    require(sum(total.values()) == 424457)
    require(total == {"ordinary": 328150, "delay": 96297, "center": 10})
    require(classify(1025, 1023) == ("delay", (1, 1), 11))
    require(len(pairs) == len({octave(*pq) for pq in pairs}) == 3327)
    require(small == {"ordinary": 2593, "delay": 724, "center": 10})
    require(delays == {6: 105, 7: 212, 8: 233, 9: 113, 10: 41, 11: 17, 12: 3})
    print("p+q < 2048", sum(total.values()), dict(total))
    print("through 127", len(pairs), dict(small), "delay counts", sorted(delays.items()))
    return pairs


def masses(depth, model, pairs):
    # Cyclic autocorrelation is even. Pair k and N-k and count 0,N/2
    # only once. Both residues are fixed under all odd multipliers.
    n = 1 << depth
    w, u = weights(depth, model)
    corr = cyclic_correlation(w)
    require(corr[1:] == corr[:0:-1])
    fixed = u[0]*corr[0] + u[n//2]*corr[n//2]
    folded = [u[k]+u[-k] for k in range(1, n//2)]
    denominator = sum(w)**2 * sum(u)
    mask = n-1
    cache, result = {}, {}
    for p, q in pairs:
        t = p*pow(q, -1, n) % n
        t = min(t, n-t)
        if t not in cache:
            value = fixed + sum(v*corr[(k*t) & mask] for k, v in enumerate(folded, 1))
            cache[t] = Fraction(value, denominator)
        result[p, q] = cache[t]
    if depth == 16:
        require(len(cache) == len(pairs))
    # Compare to the original, unfolded computation on a small sample.
    for pq, score in finite(depth, model, [(7, 1), (63, 127), (1, 3)]).items():
        require(result[pq] == score)
    return result


def ranking(pairs):
    # The exact finite ratios are examples only. No asymptotic ordering
    # is inferred from them. Only the printed logarithms are rounded.
    for model in ("entry", "column"):
        for depth in (14, 16):
            start = masses(depth-4, model, pairs)
            end = masses(depth, model, pairs)
            score = {t: end[t]/start[t] for t in pairs}
            order = sorted(pairs, key=score.get, reverse=True)
            candidate = (7, 1)
            rank = 1 + sum(v > score[candidate] for v in score.values())
            require(sum(v == score[candidate] for v in score.values()) == 1)
            if depth == 14 and model == "entry":
                require(rank == 13 and order[8] == (65, 1))
            else:
                require(rank == 9 and order[:9] == FIRST)
                require(all(score[a] > score[b] for a, b in zip(order[:9], order[1:10])))
            if depth == 16:
                tenth = (63, 1) if model == "entry" else (65, 1)
                require(order[9] == tenth and score[tenth] > score[order[10]])
                print(model, "12 to 16 tenth", octave(*tenth), f"{-log2(score[tenth])/4:.9f}")
            print(model, depth-4, "to", depth, "ninth", octave(*order[8]),
                  "rank of 7/4", rank, f"{-log2(score[candidate])/4:.9f}")


if __name__ == "__main__":
    ranking(coverage())

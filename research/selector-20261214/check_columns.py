"""Shift whole columns after the base character disappears. Split-base F17 replay."""

from math import comb

from check_active import P, plus, require, times
from check_profile import mul_mod
from check_reduced import best, scale
from check_transfer import remainder
from check_twist import change
from check_windows import Script, exact, fixture, mul, plan, solve, sub
from stage_scan import optimize_pivot
from stages import backward, ranks, synthesize


def weights(grid, sites, chi, L):
    # Make the top coefficient of lambda * chi^(L-1) vanish.
    n = len(sites)
    require(n >= 2, "need two nonconstant sites")
    values = ([1, 1, -2] if n % 2 else []) + [1, -1] * ((n - 3 * (n % 2)) // 2)
    return {
        i: v * pow(grid[i] * pow(chi[i], L - 1, P), -1, P) % P
        for i, v in zip(sites, values)
    }


def replay(B, k, r, e, qs, fs, scaled=True, divisor=None):
    script = Script(B, k, r)
    L, M, N = script.L, script.M, script.N
    require(
        0 <= e < M and len(qs) == len(fs) == M and all(len(f) == k - r + 1 for f in fs),
        "shape",
    )
    grid = [a for a in range(1, P) if pow(a, M, P) == 1]
    chi = [pow(a, e, P) for a in grid]
    sites = [i for i, q in enumerate(qs) if q and max(q) > 0]
    require(sites, "no nonconstant pivot")
    lam = weights(grid, sites, chi, L) if scaled else dict.fromkeys(sites, 1)
    lead = {}
    p = None
    for i in sites:
        z = change(qs[i], pow(chi[i], -1, P))
        lead[i] = z[max(z)]
        monic = scale(z, pow(lead[i], -1, P))
        if p is None:
            p = monic
        require(monic == p and max(p) <= L, "no common pivot")
    d = max(p)
    plans = [plan(q, f, L) for q, f in zip(qs, fs)]

    def restore(polys, h):
        return script.lift(
            [
                scale(
                    f, pow(lam.get(i, 1) * pow(chi[i], h if i in lam else 0, P), -1, P)
                )
                for i, f in enumerate(polys)
            ]
        )

    full, cost = best(1, B + r)
    last, final = best(k - r + 2, B + r)
    q = script.lift(qs)
    const = script.batch([(q, script.lift([v["constant"] for v in plans]))], full)
    inv = script.lift(
        [{0: lam[i] * pow(lead[i], -1, P) % P} if i in lam else {} for i in range(M)]
    )
    pivot = script.batch([(q, inv)], full)
    start = script.lift(
        [
            scale(v["start"], lam.get(i, 0) * pow(chi[i], L, P))
            for i, v in enumerate(plans)
        ]
    )
    w = script.batch([(q, start)], full)
    predicted = 3 * cost + final + (k - r)
    rem = remainder({L: 1}, p, P)
    windows = []
    columns = None
    mature = 0
    schedule = None
    if divisor is not None:
        require(max(B, r) < k, "no late stages")
        other = exact(p, divisor)
        u = mul(divisor, solve(divisor, {0: 1}, other))
        schedule = backward(p, k, max(B, r), u, P)
        require(
            {i: len(v) for i, v in schedule.items()}
            == ranks(divisor, other, k, max(B, r), P),
            "rank mismatch",
        )
    labels = [{j: 1} for j in range(d)]
    for i in range(r, k):
        h = 1 << i
        windows.append(
            (
                plus(w, script.shift(const, (0, h))),
                restore([f[i - r + 1] for f in fs], h),
            )
        )
        if i < B:
            square = mul(rem, rem)
            nxt = remainder(square, p, P)
            correction = exact(sub(square, nxt), p)
            ell = max(1, (d - 1).bit_length())
            bits = [(0, 1 << j) for j in reversed(range(ell))]
            cut, price = best(2, ell)
            prefixes = {b: e * b[1] % M for b in bits}
            extra = sum(
                prefixes[b].bit_count() * (2 << j if j < cut else 1 << (ell - 1 - j))
                for j, b in enumerate(bits)
            )
            terms = [
                (w, {(0, j): a for j, a in rem.items()}),
                (pivot, {(0, j): a for j, a in correction.items()}),
            ]
            w = plus(
                script.shifted_bit(w, (0, h), e * h % M),
                script.batch(terms, cut, bits, prefixes),
            )
            predicted += 1 + (e * h % M).bit_count() + price + extra
            rem = nxt
            continue

        if columns is None:
            columns = [w]
            predicted += (d - 1) * (1 + e.bit_count())
            saved = rem
            for _ in range(1, d):
                columns.append(
                    plus(
                        script.shifted_bit(columns[-1], (0, 1), e),
                        pivot,
                        rem.get(d - 1, 0),
                    )
                )
                rem = mul_mod(rem, {1: 1}, p)
            rem = saved
        old = {max(v): (v, row) for v, row in zip(labels, columns)}
        labels = schedule[i + 1] if schedule is not None else labels
        columns = []
        for v in labels:
            source = synthesize(old, v, P)
            correction = synthesize(old, mul_mod(rem, v, p), P)
            columns.append(plus(script.shift(source, (0, h)), correction))
        predicted += len(labels)
        mature += len(labels)
        rem = mul_mod(rem, rem, p)
        w = columns[0] if columns else {}
        # Compare each carried row with its ordinary remainder, including the wrap.
        for v, row in zip(labels, columns):
            polys = []
            coeffs = mul_mod(rem, v, p)
            for a, c in enumerate(chi):
                lead_poly = {
                    (2 * h + j) % N: z * pow(c, 2 * h + j, P) % P for j, z in v.items()
                }
                delta = sub(lead_poly, change(coeffs, c))
                polys.append(scale(delta, lam.get(a, 0)))
            require(row == script.lift(polys), "column identity")

    windows.extend(
        [
            (plus(w, const), restore([v["end"] for v in plans], N)),
            (q, script.lift([v["correct"] for v in plans])),
        ]
    )
    result = script.batch(windows, last)
    expected = {}
    for j, h in enumerate([0] + [1 << i for i in range(r, k)]):
        expected = plus(expected, times(script.lift([f[j] for f in fs]), 0, h, M, N))
    require(result == expected and predicted == script.paid, "target or charge")
    return script.paid, mature


def main():
    counts = []
    compressed = []
    optimal = []
    for B, k, r in [
        (1, 5, 1),
        (3, 8, 2),
        (4, 3, 2),
        (4, 5, 1),
        (4, 12, 3),
        (3, 16, 3),
        (2, 4, 3),
    ]:
        M = 1 << B
        for d in sorted({1, (1 << r) - 1, 1 << r}):
            seen = set()
            for p in [
                {d: 1},
                {d: 1, 0: P - 1},
                {i: 1 for i in range(d + 1)},
                {i: comb(d, i) * (-1) ** (d - i) % P for i in range(d + 1)},
            ]:
                if tuple(sorted(p.items())) in seen:
                    continue
                seen.add(tuple(sorted(p.items())))
                for e in sorted({1, M - 1}):
                    qs = []
                    for i, y in enumerate(a for a in range(1, P) if pow(a, M, P) == 1):
                        q = scale(change(p, pow(y, e, P)), i + 1)
                        if i % 4 == 2:
                            q = {}
                        if i % 4 == 3:
                            q = {0: i + 1}
                        qs.append(q)
                    _, fs = fixture(B, k, r, 641, pivots=qs)
                    counts.append(replay(B, k, r, e, qs, fs))
                    if max(B, r) < k:
                        price, g = optimize_pivot(p, k, max(B, r), P)
                        run = replay(B, k, r, e, qs, fs, divisor=g)
                        require(run[1] == price, "optimum replay")
                        optimal.append(run)
                    else:
                        optimal.append(counts[-1])
                    compressed.append(
                        replay(B, k, r, e, qs, fs, divisor={0: 1})
                        if max(B, r) < k
                        else counts[-1]
                    )
    print(
        "scripts",
        len(counts),
        "products",
        sum(x for x, _ in counts),
        "column shifts",
        sum(y for _, y in counts),
    )
    print(
        "same scripts, compressed",
        sum(x for x, _ in compressed),
        "column shifts",
        sum(y for _, y in compressed),
    )
    print(
        "stage optimum",
        sum(x for x, _ in optimal),
        "column shifts",
        sum(y for _, y in optimal),
    )
    qs = [{2: pow(y, 2, P), 0: P - 1} for y in range(1, P) if pow(y, 4, P) == 1]
    _, fs = fixture(2, 4, 1, 641, pivots=qs)
    replay(2, 4, 1, 3, qs, fs)
    try:
        replay(2, 4, 1, 3, qs, fs, scaled=False)
    except ValueError as err:
        require(str(err) == "illegal source", "wrong failure")
    else:
        raise ValueError("saturated column accepted")


if __name__ == "__main__":
    main()

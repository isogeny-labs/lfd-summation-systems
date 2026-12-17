"""Replay Z=Y^e X certificates in the original X basis over F17."""

from check_active import P, plus, require, times
from check_reduced import best, pivots, scale
from check_windows import Script, fixture, plan


def change(poly, c):
    return {j: v * pow(c, j, P) % P for j, v in poly.items()}


def replay(B, k, r, b, e, qs, fs):
    script = Script(B, k, r)
    M, N, L = script.M, script.N, script.L
    require(0 <= e < M and 0 <= b <= B, "twist parameters")
    require(len(qs) == len(fs) == M and all(len(f) == k - r + 1 for f in fs), "shape")
    require(all(max(q, default=0) <= L for q in qs), "input degree")
    grid = [x for x in range(1, P) if pow(x, M, P) == 1]
    chi = [pow(x, e, P) for x in grid]
    stride = M >> b
    groups = [pow(x, stride, P) for x in grid]
    lead = {}
    representatives = {}
    norm = {}
    for i, q in enumerate(qs):
        if not q or max(q) == 0:
            continue
        p = change(q, pow(chi[i], -1, P))
        lead[i] = p[max(p)]
        norm[i] = scale(p, pow(lead[i], -1, P))
        j = representatives.setdefault(groups[i], i)
        require(norm[i] == norm[j], "incompatible twist")
    require(norm, "need a nonconstant pivot")
    d = max(max(p) for p in norm.values())
    ell = max(1, (d - 1).bit_length())
    xbits = [(0, 1 << j) for j in range(ell)]
    base = [(1 << i, 0) for i in range(B - b, B)]
    bits = xbits[1::2] + base + xbits[::2][::-1]
    cut = len(bits) // 2
    prefix = {bit: e * bit[1] % stride for bit in xbits}
    overhead = sum(
        (1 << ((i + 1) // 2)) * prefix[bit].bit_count() for i, bit in enumerate(xbits)
    )
    unit = 2 * ((1 << cut) - 1) + (1 << (len(bits) - cut)) - 1 + overhead
    # The quotient and the terminal congruence are planned in X.
    plans = [plan(q, f, L) for q, f in zip(qs, fs)]

    def lift(key, power=0):
        return script.lift(
            [scale(p[key], pow(c, power, P)) for p, c in zip(plans, chi)]
        )

    def low(key, power):
        values = []
        for group in groups:
            i = representatives.get(group)
            if i is None:
                values.append({})
                continue
            # Convert the coefficient function to Z, then absorb the
            # retained pieces of the bit multipliers into its coefficients.
            poly = plans[i][key]
            factor = lead[i] if key[0] == "step" else 1
            factor = factor * pow(chi[i], power, P) % P
            out = {}
            for j, c in poly.items():
                kept = sum(e * x - (e * x % stride) for _, x in xbits if x & j)
                out[j] = c * factor * pow(chi[i], -j, P) * pow(grid[i], kept, P) % P
            values.append(out)
        return script.lift(values)

    full, first_cost = best(1, B + r)
    last, last_cost = best(k - r + 2, B + r)
    q = script.lift(qs)
    inv = script.lift([{0: pow(lead[i], -1, P)} if i in lead else {} for i in range(M)])
    p = script.batch([(q, inv)], full)
    const = script.batch([(q, lift("constant"))], full)
    w = script.batch([(q, lift("start", L))], full)
    windows = []
    charged = 0
    high = 0
    for i in range(k - r):
        h = 1 << (r + i)
        y = e * h % M
        high += 2 * y.bit_count()
        combined = plus(w, script.shifted_bit(const, (0, h), y))
        coeff = script.lift([scale(f[i + 1], pow(c, -h, P)) for f, c in zip(fs, chi)])
        windows.append((combined, coeff))
        shifted = script.shifted_bit(w, (0, h), y)
        rs = [scale(plans[j]["r", i], pow(chi[j], h, P)) for j in norm]
        if all(set(f) <= {0} and f == rs[0] for f in rs):
            w = plus(shifted, w, rs[0].get(0, 0))
        else:
            terms = [(w, low(("r", i), h)), (p, low(("step", i), 2 * h))]
            w = plus(shifted, script.batch(terms, cut, bits, prefix))
            charged += 1

    z = e * N % M
    while z:
        const = script.shift(const, (z & -z, 0))
        z &= z - 1
    u = plus(w, const)
    expected_u = script.lift(
        [scale({0: 1}, pow(c, N, P)) if q_i else {} for c, q_i in zip(chi, qs)]
    )
    from check_profile import mul_mod

    for j, q_i in enumerate(qs):
        if j in norm:
            rem = plans[j]["r", k - r - 1]
            rn = scale(mul_mod(rem, rem, q_i), pow(chi[j], N, P))
            expected_u = plus(
                expected_u, script.lift([rn if i == j else {} for i in range(M)]), -1
            )
    require(u == expected_u, "terminal twist")
    windows.extend([(u, lift("end", -N)), (q, lift("correct"))])
    result = script.batch(windows, last)
    expected = {}
    for i, h in enumerate([0] + [1 << j for j in range(r, k)]):
        expected = plus(expected, times(script.lift([f[i] for f in fs]), 0, h, M, N))
    require(result == expected, "reconstruction")
    total = (
        3 * first_cost
        + last_cost
        + 2 * (k - r)
        + high
        + (e * N % M).bit_count()
        + charged * unit
    )
    require(script.paid == total, "charged count")
    return total, charged


def main():
    costs = []
    wraps = steps = 0
    for B, k, r, b, d in [
        (1, 3, 1, 0, 1),
        (3, 2, 1, 1, 2),
        (4, 3, 2, 1, 4),
        (4, 4, 3, 2, 7),
        (3, 16, 3, 0, 8),
        (4, 7, 4, 3, 16),
    ]:
        for e in sorted({0, 1, 3 % (1 << B), (1 << B) - 1}):
            grid = [x for x in range(1, P) if pow(x, 1 << B, P) == 1]
            for mode in ("general", "late", "scalar"):
                qs = [
                    change(p, pow(x, e, P)) for p, x in zip(pivots(B, b, d, mode), grid)
                ]
                _, fs = fixture(B, k, r, 641, pivots=qs)
                cost, t = replay(B, k, r, b, e, qs, fs)
                costs.append(cost)
                steps += t
                wraps += bool(e * (1 << k) % (1 << B))
    # The selector at Y=3 belongs to (YX-1) for X^8=1.
    grid = [x for x in range(1, P) if pow(x, 16, P) == 1]
    qs = [{1: x, 0: P - 1} for x in grid]
    fs = [[{0: 1} if x == 3 else {}, {}, {}] for x in grid]
    require(pow(3, 8, P) == P - 1, "nontrivial wrap")
    print("indicator witness", replay(4, 3, 1, 0, 1, qs, fs))
    try:
        replay(4, 3, 1, 0, 0, qs, fs)
    except ValueError as err:
        require(str(err) == "incompatible twist", "wrong failure")
    else:
        raise ValueError("untwisted mismatch accepted")
    print(
        "scripts",
        len(costs),
        "paid",
        sum(costs),
        "non-scalar",
        steps,
        "nontrivial wraps",
        wraps,
    )


if __name__ == "__main__":
    main()

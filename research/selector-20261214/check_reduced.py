"""Replay restricted doubling batches and the scalar tail over F17."""

from check_active import P, plus, require, times
from check_windows import Script, fixture, plan


def scale(f, c):
    return {i: c * v % P for i, v in f.items() if c * v % P}


def best(m, n):
    """Best allowed split and its product count for n bits."""
    cost, cut = min((m * ((1 << i) - 1) + (1 << (n - i)) - 1, i) for i in range(n))
    return cut, cost


def replay(B, k, r, b, qs, fs):
    script = Script(B, k, r)
    L = script.L
    require(0 <= b <= B, "suffix length")
    require(len(qs) == len(fs) == script.M, "fibre count")
    require(all(len(f) == k - r + 1 for f in fs), "window count")
    require(all(max(q, default=0) <= L for q in qs), "pivot too large")
    grid = [a for a in range(1, P) if pow(a, 1 << B, P) == 1]
    groups = [pow(a, 1 << (B - b), P) for a in grid]
    nonconstant = [i for i, q in enumerate(qs) if q and max(q) > 0]
    require(nonconstant, "use the ordinary constant construction")
    lead = {i: qs[i][max(qs[i])] for i in nonconstant}
    norm = {i: scale(qs[i], pow(lead[i], -1, P)) for i in nonconstant}
    representatives = {}
    for i in nonconstant:
        j = representatives.setdefault(groups[i], i)
        require(norm[i] == norm[j], "incompatible normalized pivots")
    d = max(max(q) for q in norm.values())
    ell = max(1, (d - 1).bit_length())
    small = [(1 << j, 0) for j in range(B - b, B)] + [
        (0, 1 << j) for j in reversed(range(ell))
    ]
    plans = [plan(q, f, L) for q, f in zip(qs, fs)]

    def get(key):
        return script.lift([p[key] for p in plans])

    def extend(key):
        values = []
        for group in groups:
            j = representatives.get(group)
            if j is None:
                values.append({})
            else:
                # A step coefficient multiplies a monic pivot in this script.
                values.append(scale(plans[j][key], lead[j] if key[0] == "step" else 1))
        return script.lift(values)

    full, first_cost = best(1, B + r)
    cut, step_cost = best(2, len(small))
    final, last_cost = best(k - r + 2, B + r)
    inv = script.lift(
        [{0: pow(lead[i], -1, P)} if i in lead else {} for i in range(script.M)]
    )
    q = script.lift(qs)
    normalized = script.batch([(q, inv)], full)
    constants = script.batch([(q, get("constant"))], full)
    w = script.batch([(q, get("start"))], full)
    windows = []
    steps = 0
    for i in range(k - r):
        h = 1 << (r + i)
        anchor = plus(w, script.shift(constants, (0, h)))
        windows.append((anchor, script.lift([f[i + 1] for f in fs])))
        shifted = script.shift(w, (0, h))
        residues = [plans[j]["r", i] for j in nonconstant]
        if all(z == residues[0] and set(z) <= {0} for z in residues):
            w = plus(shifted, w, residues[0].get(0, 0))
        else:
            correction = script.batch(
                [(w, extend(("r", i))), (normalized, extend(("step", i)))], cut, small
            )
            w = plus(shifted, correction)
            steps += 1
    windows.extend([(plus(w, constants), get("end")), (q, get("correct"))])
    result = script.batch(windows, final)
    expected = {}
    for j, h in enumerate([0] + [1 << i for i in range(r, k)]):
        block = script.lift([f[j] for f in fs])
        expected = plus(expected, times(block, 0, h, script.M, script.N))
    require(expected == result, "reconstruction")
    require(
        script.paid == 3 * first_cost + 2 * (k - r) + steps * step_cost + last_cost,
        "count",
    )
    return script.paid, steps


def pivots(B, b, d, mode):
    qs = []
    for i, a in enumerate(x for x in range(1, P) if pow(x, 1 << B, P) == 1):
        t = pow(a, 1 << (B - b), P)
        if mode == "scalar":
            q = {d: 1, 0: P - 1}
        elif mode == "late":
            q = {d: 1, 0: P - t}
        else:
            q = {j: pow(t, d - j, P) for j in range(d + 1)}
        if i % 5 == 1:
            q = {}
        if i % 5 == 2:
            q = {0: 1}
        qs.append(scale(q, i + 1))
    return qs


def main():
    count = products = ordinary = scalar = 0
    for B, k, r, b, d in [
        (0, 6, 2, 0, 1),
        (3, 7, 2, 1, 2),
        (4, 8, 3, 2, 8),
        (2, 64, 2, 2, 4),
        (3, 9, 4, 0, 8),
        (2, 5, 3, 1, 3),
    ]:
        for mode in ["scalar", "late", "general"]:
            qs, fs = fixture(B, k, r, 641, pivots(B, b, d, mode))
            paid, steps = replay(B, k, r, b, qs, fs)
            if mode == "scalar" and (1 << r) % d == 0:
                require(steps == 0, "scalar shortcut missed")
            if k == 64:
                baseline = Script(B, k, r).replay(qs, fs, 2)
                print(
                    mode,
                    "depth 64 reference",
                    baseline,
                    "restricted",
                    paid,
                    "non-scalar",
                    steps,
                )
            count += 1
            products += paid
            ordinary += steps
            scalar += k - r - steps
    qs, fs = fixture(3, 7, 2, 641, pivots(3, 1, 2, "general"))
    try:
        replay(3, 7, 2, 0, qs, fs)
    except ValueError as exc:
        require(str(exc) == "incompatible normalized pivots", "unexpected failure")
    else:
        raise ValueError("discarded an essential base bit")
    print(
        "scripts",
        count,
        "products",
        products,
        "restricted steps",
        ordinary,
        "scalar steps",
        scalar,
    )


if __name__ == "__main__":
    main()

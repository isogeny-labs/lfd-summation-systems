"""Replay every paid shift in the interval certificate over F17."""

from random import Random

from check_active import P, degree, plus, require, selectors, times
from check_transfer import remainder
from check_width import core


def combine(pairs):
    result = {}
    for row, scalar in pairs:
        if scalar:
            result = plus(result, row, scalar)
    return result


def replay(B, k, r, s, proper):
    M, N, L, S = 1 << B, 1 << k, 1 << r, 1 << s
    R = M // S
    support = core(k, L)
    T = B + r + 1
    paid = 0

    def shift(row, base=0, x=0):
        nonlocal paid
        require(
            base.bit_count() + x.bit_count() == 1 and base < M and x < N, "coordinate"
        )
        require(degree(row) < T, "saturated source")
        paid += 1
        out = times(row, base, x, M, N)
        require(all(j in support for _, j in out), "product outside mask")
        return out

    def translates(row, count):
        rows = [row]
        while len(rows) < count:
            bit = len(rows)
            rows += [shift(f, base=bit) for f in rows]
        return rows

    def fold(rows, bit):
        while len(rows) > 1:
            rows = [plus(a, shift(b, base=bit)) for a, b in zip(rows[::2], rows[1::2])]
            bit *= 2
        return rows[0]

    def forward(source, coeffs):
        out = []
        for start in range(0, len(coeffs), L):
            low = translates(source, R)
            for c in coeffs[start : start + L]:
                groups = [
                    combine((row, c.get(i + j * R, 0)) for i, row in enumerate(low))
                    for j in range(S)
                ]
                out.append(fold(groups, R))
        return out

    def reverse(rows, coeffs):
        low = [translates(row, S) for row in rows]
        groups = [
            combine(
                (row, c.get(i + j * S, 0))
                for block, c in zip(low, coeffs)
                for i, row in enumerate(block)
            )
            for j in range(R)
        ]
        return fold(groups, S)

    # Independent univariate data used to choose the free scalars.
    # On each fibre q is a scalar times 1, X^d, or X^(d-1)(X-1).
    sel = selectors(B)
    grid = [a for a in range(1, P) if pow(a, M, P) == 1]
    qs = []
    for t in range(M):
        d = (t + k) % (L + 1)
        if t == 0:
            d = L
        q = {d: t + 1}
        if proper and d and t % 2 == 0:
            q[d - 1] = P - t - 1
        qs.append(q)

    def lift(polys):
        return combine(
            ({(i, j): v for (i, _), v in e.items()}, c)
            for e, poly in zip(sel, polys)
            for j, c in poly.items()
        )

    def coeff(row, j):
        return {i: c for (i, x), c in row.items() if x == j}

    def rem(poly, q):
        return remainder(poly, q, P)

    def evaluate(row, a):
        out = {}
        for (i, j), c in row.items():
            out[j] = (out.get(j, 0) + c * pow(a, i, P)) % P
        return {j: v for j, v in out.items() if v}

    def multiple(row):
        scalars = []
        for a, q in zip(grid, qs):
            f = evaluate(row, a)
            value = f.get(max(q), 0) * pow(q[max(q)], -1, P) % P
            require(
                f == {j: v * value % P for j, v in q.items() if value},
                "non-scalar correction",
            )
            scalars.append({0: value})
        return coeff(lift(scalars), 0)

    pivot = lift(qs)
    expected = {
        e: plus({(0, e % N): 1}, lift([rem({e: 1}, q) for q in qs]), -1)
        for e in support | {N}
    }
    starts = [1 << i for i in range(r, k)]
    horizontal = list(range(1, L + 1)) + [h + c for h in starts for c in range(1, L)]
    coefficients = [multiple(expected[0])]
    for e in horizontal:
        coefficients.append(
            multiple(plus(expected[e], times(expected[e - 1], 0, 1, M, N), -1))
        )

    target = {(0, 0): 1}
    if proper:
        rng = Random(641)
        target = {}
        for i in range(M):
            for j in sorted(support - {0}):
                target = plus(target, {(i, j): 1, (i, 0): P - 1}, rng.randrange(P))
    residual = lift([rem(evaluate(target, a), q) for a, q in zip(grid, qs)])
    # For these fixtures R_f itself is a multiplier H. On the proper
    # fibres X^N R_f vanishes modulo q since R_f(1)=0 and N>=d.
    H = [coeff(residual, j) for j in range(L)]
    oracle = {}
    for j in reversed(range(L)):
        raw = plus(
            times(oracle, 0, 1, M, N),
            combine((times(expected[N], i, 0, M, N), v) for i, v in H[j].items()),
        )
        oracle = lift([rem(evaluate(raw, a), q) for a, q in zip(grid, qs)])
        if j < L - 1:
            coefficients.append(multiple(plus(oracle, raw, -1)))
    require(oracle == residual, "terminal multiplier")

    # From here on, only the input, paid shifts and linear operations
    # construct the output. Oracle rows are used for assertions only.
    corrections = iter(forward(pivot, coefficients))
    W = {0: next(corrections)}
    for h in [0] + starts:
        for j in range(1, L + 1 if h == 0 else L):
            W[h + j] = plus(shift(W[h + j - 1], x=1), next(corrections))
        if h:
            block = [W[h + j] for j in range(L)]
            rh = plus({(0, h): 1}, W[h], -1)
            W[2 * h] = plus(
                shift(W[h], x=h), reverse(block, [coeff(rh, j) for j in range(L)])
            )
    require(W == expected, "window recurrence")
    hu = forward(W[N], H)
    result = hu[-1]
    for j in reversed(range(L - 1)):
        result = plus(plus(shift(result, x=1), hu[j]), next(corrections))
    require(next(corrections, None) is None, "unused correction")
    for h in [0] + starts:
        result = plus(
            result,
            reverse(
                [W[h + j] for j in range(L)], [coeff(target, h + j) for j in range(L)]
            ),
        )
    require(result == target, "wrong target")
    a = k - r
    limit = (a + 2) * L - 1 + (3 * a + 4) * (R - 1 + L * (S - 1))
    require(paid <= limit, (paid, limit))
    return paid


if __name__ == "__main__":
    counts = [
        replay(B, k, r, s, proper)
        for B, k, r in [(0, 3, 1), (2, 4, 1), (3, 5, 2), (4, 4, 3), (2, 8, 2)]
        for s in range(B + 1)
        for proper in [False, True]
    ]
    print("scripts", len(counts), "charged shifts", sum(counts))

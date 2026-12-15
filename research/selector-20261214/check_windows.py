"""Construct and replay interval certificates over F17 without expanding the X grid."""

from random import Random

from check_active import P, degree, plus, require, selectors, times
from check_transfer import add, remainder
from check_width import core


def sub(f, g):
    return add(f.copy(), -1, g, P)


def mul(f, g):
    out = {}
    for i, a in f.items():
        add(out, a, {i + j: b for j, b in g.items()}, P)
    return out


def exact(f, q):
    """Ordinary exact division, also checking the zero-fibre convention."""
    out = {}
    while f:
        require(q and max(f) >= max(q), "inexact correction")
        j = max(f) - max(q)
        out[j] = f[max(f)] * pow(q[max(q)], -1, P) % P
        f = sub(f, mul({j: out[j]}, q))
    return out


def solve(u, g, q):
    """Solve u v = g mod q, retaining a preimage with each pivot."""
    if not q:
        require(not g, "target on inactive fibre")
        return {}
    basis = {}

    def reduce(f, v):
        while f and max(f) in basis:
            i = max(f)
            a, b = basis[i]
            c = -f[i] * pow(a[i], -1, P)
            add(f, c, a, P)
            add(v, c, b, P)
        return f, v

    for j in range(max(q)):
        f, v = reduce(remainder(mul(u, {j: 1}), q, P), {j: 1})
        if f:
            basis[max(f)] = f, v
    rem, v = reduce(remainder(sub({}, g), q, P), {})
    require(not rem, "target outside ideal")
    return v


def plan(q, blocks, L):
    """Univariate data. The blocks of f are low, L, 2L, ..., N/2."""
    out = {}
    rem = lambda f: remainder(f, q, P) if q else {}
    e = {0: 1} if q else {}
    top = mul({L: 1}, e)
    r = rem(top)
    init = exact(sub(top, r), q)
    out["constant"] = {0: init.pop(L)} if L in init else {}
    out["start"] = init
    g = blocks[0].copy()
    for i, f in enumerate(blocks[1:]):
        out["r", i] = r
        add(g, 1, mul(f, r), P)
        square = mul(r, r)
        r = rem(square)
        out["step", i] = exact(sub(square, r), q)
    u = sub(e, r)
    out["end"] = solve(u, g, q)
    out["correct"] = exact(sub(g, mul(u, out["end"])), q)
    return out


class Script:
    def __init__(self, B, k, r):
        require(0 <= B <= 4 and 1 <= r < k, "unsupported grid")
        self.B, self.k, self.r = B, k, r
        self.M, self.N, self.L = 1 << B, 1 << k, 1 << r
        self.bits = [(1 << i, 0) for i in range(B)] + [
            (0, 1 << i) for i in reversed(range(r))
        ]
        self.mask = core(k, self.L)
        self.sel = selectors(B)
        self.paid = 0

    def lift(self, polys):
        require(len(polys) == self.M, "fibre count")
        result = {}
        for poly, e in zip(polys, self.sel):
            for j, c in poly.items():
                result = plus(result, {(i, j): v for (i, _), v in e.items()}, c)
        return result

    def shift(self, v, bit):
        i, j = bit
        require(
            i.bit_count() + j.bit_count() == 1 and i < self.M and j < self.N,
            "coordinate",
        )
        require(degree(v) < self.B + self.r + 1, "illegal source")
        result = times(v, i, j, self.M, self.N)
        require(all(x in self.mask for _, x in result), "product outside mask")
        self.paid += 1
        return result

    def shifted_bit(self, row, bit, prefix):
        """Charge each base bit before the requested coordinate product."""
        require(0 <= prefix < self.M, "base prefix")
        while prefix:
            row = self.shift(row, (prefix & -prefix, 0))
            prefix &= prefix - 1
        return self.shift(row, bit)

    def batch(self, terms, cut, bits=None, prefixes=None):
        """Sum of low multipliers times previously derived rows."""
        bits = self.bits if bits is None else bits
        require(
            bits
            and bits[-1] == (0, 1)
            and len(set(bits)) == len(bits)
            and set(bits) <= set(self.bits),
            "bad bit list",
        )
        base = sum(i for i, _ in bits)
        last = sum(j for _, j in bits)
        require(0 <= cut < len(bits), "reserve the last X bit")
        prefixes = {} if prefixes is None else prefixes
        require(set(prefixes) <= set(bits), "missing coordinate")

        def step(row, bit):
            return self.shifted_bit(row, bit, prefixes.get(bit, 0))

        extra = sum(
            prefixes.get(bit, 0).bit_count()
            * (len(terms) * (1 << i) if i < cut else 1 << (len(bits) - 1 - i))
            for i, bit in enumerate(bits)
        )
        start = self.paid
        offsets = [(0, 0)]
        for u, v in bits[cut:]:
            offsets += [(a + u, j + v) for a, j in offsets]
        groups = [{} for _ in offsets]
        for row, coef in terms:
            require(
                all((i & ~base) == 0 and (j & ~last) == 0 for i, j in coef),
                "multiplier too wide",
            )
            table = {(0, 0): row}
            for u, v in bits[:cut]:
                table.update(
                    {(a + u, j + v): step(z, (u, v)) for (a, j), z in table.items()}
                )
            for t, (u, v) in enumerate(offsets):
                for (a, j), z in table.items():
                    c = coef.get((a + u, j + v), 0)
                    if c:
                        groups[t] = plus(groups[t], z, c)
        for bit in bits[cut:]:
            groups = [plus(x, step(y, bit)) for x, y in zip(groups[::2], groups[1::2])]
        require(
            self.paid - start
            == len(terms) * ((1 << cut) - 1) + len(offsets) - 1 + extra,
            "batch count",
        )
        return groups[0]

    def replay(self, qs, fs, cut):
        require(len(qs) == len(fs) == self.M, "fibre count")
        require(all(len(f) == self.k - self.r + 1 for f in fs), "window count")
        anchors = [1 << i for i in range(self.r, self.k)]
        q = self.lift(qs)
        plans = [plan(p, f, self.L) for p, f in zip(qs, fs)]

        def get(key):
            return self.lift([p[key] for p in plans])

        def apply(row, key):
            return self.batch([(row, get(key))], cut)

        # The derived rows start here. All paid products go through shift().
        w = plus(apply(q, "start"), self.shift(apply(q, "constant"), (0, self.L)))
        windows = []
        for i, h in enumerate(anchors):
            windows.append((w, self.lift([f[i + 1] for f in fs])))
            w = plus(
                plus(self.shift(w, (0, h)), apply(w, ("r", i))), apply(q, ("step", i))
            )
        windows.extend([(w, get("end")), (q, get("correct"))])
        result = self.batch(windows, cut)
        expected = {}
        for j, h in enumerate([0] + anchors):
            block = self.lift([f[j] for f in fs])
            expected = plus(expected, times(block, 0, h, self.M, self.N))
        require(result == expected, "reconstruction")
        a = len(anchors)
        S = 1 << cut
        D = self.M * self.L
        require(
            self.paid
            == (2 * a + 2) * (S + D // S - 2) + a + 1 + (a + 2) * (S - 1) + D // S - 1,
            "total",
        )
        return self.paid


def fixture(B, k, r, seed, pivots=None):
    rng = Random(seed)
    L = 1 << r
    qs, fs = [], []
    for t in range(1 << B):
        d = (t + seed) % (L + 2) - 1
        q = {j: rng.randrange(1, P) for j in range(d + 1)}
        if d > 0 and (seed + t) % 3 == 0:
            q = mul({j: 1 for j in range(d)}, {0: P - 1, 1: 1})
        if pivots is not None:
            q = pivots[t]
        blocks = [{} for _ in range(k - r + 1)]
        if q:
            # Choose high coefficients freely, then enforce membership by
            # setting the low remainder modulo gcd(q, X^N-1) to zero.
            from check_profile import gcd

            power = remainder({L: 1}, q, P)
            acc = {}
            for i in range(1, len(blocks)):
                blocks[i] = {j: rng.randrange(1, P) for j in range(L)}
                add(acc, 1, mul(power, blocks[i]), P)
                power = remainder(mul(power, power), q, P)
            g = gcd(q, sub(power, {0: 1}))
            low = {j: rng.randrange(1, P) for j in range(L)}
            blocks[0] = sub(low, remainder(add(acc, 1, low, P), g, P))
        qs.append(q)
        fs.append(blocks)
    return qs, fs


def main():
    costs = []
    for B, k, r in [(0, 3, 1), (1, 4, 2), (3, 4, 3), (2, 7, 1), (1, 32, 2), (3, 5, 1)]:
        for seed in range(6):
            qs, fs = fixture(B, k, r, seed)
            for cut in range(B + r):
                costs.append(Script(B, k, r).replay(qs, fs, cut))
    print("window scripts", len(costs), "products", sum(costs))


if __name__ == "__main__":
    main()

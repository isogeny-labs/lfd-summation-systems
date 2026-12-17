"""Full versus least stabilization. Counts are numbers of monic pivots."""

from math import comb

from check_transfer import require
from stage_depth import valuation_two


def max_gap(q, d, s):
    """The spectrum is every integer from zero through this value."""
    require(q > 2 and q % 2 and d >= 1 and s >= (d - 1).bit_length(), "parameters")
    if d == 1:
        return 0
    return max(int(d >= 3), valuation_two(q - 1) + (d - 1).bit_length() - s - 2)


def choices(count, size, d):
    """Coefficients of (1+x^size)^count through degree d."""
    return {j * size: comb(count, j) for j in range(min(d // size, count) + 1)}


def cumulative(q, d, s, b, v):
    """Number with K<=b and T=v, used only for v>=b+2."""
    if b <= s or d == 1:
        return 0
    h = max(s + 1, b - 1)
    a = valuation_two(q - 1)
    if v - h > a or v > a + (d - 1).bit_length() - 1:
        return 0

    def orbit(t):
        return 1 << max(0, t - a)

    def fiber(t):
        m = orbit(t + h)
        return choices((1 << h) // m, m, d - 1)

    # The second component can be a power of Z of any positive degree.
    other = [1] * d
    odd = (q - 1) >> a
    if odd > 1:
        # Targets with nontrivial odd component and dyadic depth zero.
        poly = {0: 1}
        for j in range(h + 1):
            m = orbit(j)
            block = choices((1 << max(0, j - 1)) // m, m, d - 1)
            new = {}
            for i, c in poly.items():
                for t, f in block.items():
                    if i + t < d:
                        new[i + t] = new.get(i + t, 0) + c * f
            poly = new
        for i, c in poly.items():
            other[i] += (odd - 1) * c
        for t in range(1, a + 1):
            for i, c in fiber(t).items():
                other[i] += (odd - 1) * (1 << (t - 1)) * c
    return (1 << (v - h - 1)) * sum(
        c * other[d - i] for i, c in fiber(v - h).items() if i
    )


def delayed_pairs(q, d, s):
    """Map (K,T) to its positive multiplicity for T-K>=2."""
    if max_gap(q, d, s) < 2:
        return {}
    last = valuation_two(q - 1) + (d - 1).bit_length() - 1
    counts = {}
    for v in range(s + 3, last + 1):
        prev = 0
        for b in range(s + 1, v - 1):
            total = cumulative(q, d, s, b, v)
            if total > prev:
                counts[b, v] = total - prev
            require(total >= prev, "cumulative count")
            prev = total
    return counts

"""Sharp uniform affine onset. Q is an odd prime power, not necessarily prime."""

from check_transfer import require
from stage_depth import valuation_two


def worst_onset(q, d, start):
    """Maximum of the first affine depth over all degree-d monic pivots."""
    require(q > 2 and q % 2 == 1 and d >= 1, "field or degree")
    w = (d - 1).bit_length()
    require(start >= w, "start")
    if d == 1:
        return max(start + 1, valuation_two(q - 1))
    e = d.bit_length() - 1
    n = 1 << e
    bound = valuation_two(q * q - 1) - 1 + e
    extra = 2 * d > 3 * n and (n >= 8 or (q + 1) & q != 0)
    return max(start + w, bound + (d > n), bound + w - 2 + extra)


def witness(q, d, start):
    """Return M and a multiset of exponents of a primitive M-th root.

    The resulting monic polynomial has coefficients in F_q and attains
    worst_onset. This certificate uses cyclic labels, not field coordinates.
    """
    k = worst_onset(q, d, start)
    w = (d - 1).bit_length()
    if k == start + max(1, w):
        return 1, [0] * d
    if d == 1:
        return 1 << k, [1]

    def orbit(a, modulus):
        values = [a]
        b = a * q % modulus
        while b != a:
            values.append(b)
            b = b * q % modulus
        return values

    e = d.bit_length() - 1
    n = 1 << e
    bound = valuation_two(q * q - 1) - 1 + e
    if k == bound + (d > n):
        modulus = 1 << bound
        values = orbit(1, modulus)
        for i in range(1, e):
            if d & (1 << i):
                values.extend(orbit(1 << (e - i), modulus))
        return modulus, values + [0] * (d % 2)

    # Use an odd component with orbit length n/2.
    f = q ** (n // 4) + 1
    f >>= valuation_two(f)
    dyadic = 1 << (k - w + 1)
    modulus = f * dyadic
    values = orbit(dyadic, modulus) + orbit(dyadic + f, modulus)
    return modulus, values + [0] * (d - len(values))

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
    if k == start + max(1, (d - 1).bit_length()):
        return 1, [0] * d
    grid, _ = class_onsets(q, d, start)
    return class_witness(q, d, start, k == grid)


def class_onsets(q, d, start):
    """Sharp onsets for eventual grid and never-grid pivots, respectively."""
    worst_onset(q, d, start)  # Validate the domain.
    if d == 1:
        return max(start + 1, valuation_two(q - 1)), start + 1
    w = (d - 1).bit_length()
    e = d.bit_length() - 1
    n = 1 << e
    bound = valuation_two(q * q - 1) - 1 + e
    grid = max(start + 1, bound + (d > n and bound >= start + 2))
    if d == 2 and (q - 1) & (q - 2) == 0:
        return grid, start + 1
    extra = 2 * d > 3 * n and (n >= 8 or (q + 1) & q != 0)
    loss = d == 5 and (q + 1) & q == 0
    return grid, max(start + w, bound + w - 2 + extra - loss)


def class_witness(q, d, start, grid):
    """As witness, restricted to one class. None denotes the zero root."""
    _, no = class_onsets(q, d, start)
    if d == 1:
        return (1 << valuation_two(q - 1), [1]) if grid else (1, [None])
    w = (d - 1).bit_length()
    if not grid and no == start + w:
        return 1, [0] * d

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
    if grid:
        modulus = 1 << bound
        values = orbit(1, modulus)
        for i in range(1, e):
            if d & (1 << i):
                values.extend(orbit(1 << (e - i), modulus))
        return modulus, values + [0] * (d % 2)

    if n == 2:
        # Degree two needs a nontrivial rational odd component.
        f = (q - 1) >> valuation_two(q - 1) if d == 2 else 1
        if q % 4 == 3:
            dyadic = 1 << bound
            m = f * dyadic
            values = orbit((dyadic + f) % m, m)
            return m, values + ([None] if d == 3 else [])
        dyadic = 1 << (bound - 1)
        m = f * dyadic
        return m, [(dyadic + f) % m] + [dyadic % m] * (d - 1)
    if n == 4 and (q + 1) & q == 0:
        m = 1 << (bound - 1)
        return m, orbit(1, m) + [0] * (d - 2)

    # Use an odd component with orbit length n/2.
    f = q ** (n // 4) + 1
    f >>= valuation_two(f)
    dyadic = 1 << (no - w + 1)
    modulus = f * dyadic
    values = orbit(dyadic, modulus) + orbit(dyadic + f, modulus)
    return modulus, values + [0] * (d - len(values))


def full_class_onsets(q, d, start):
    """Sharp joint affine and full-minimizer onsets in the two classes."""
    grid, other = class_onsets(q, d, start)
    if d == 2:
        other = max(other, valuation_two(q - 1))
    return grid, other

"""Least optimal stage divisor from polynomial arithmetic and a threshold scan."""

from check_transfer import add, require
from stage_cut import minimal
from stages import divide, monic_gcd, multiply, ranks, residues


def evaluate_mod(f, x, q, prime):
    value = {}
    for j in reversed(range(max(f) + 1)):
        value = multiply(value, x, q, prime)
        add(value, 1, {0: f.get(j, 0)}, prime)
    return value


def optimize_pivot(p, k, start, prime):
    """Input a monic pivot, N=2^k and first late anchor 2^start. Return price and g."""
    require(
        0 <= start < k and p and 1 <= max(p) <= 1 << start and p[max(p)] == 1, "pivot"
    )
    require(
        prime > 2 and all(i >= 0 and 0 < c < prime for i, c in p.items()), "field data"
    )
    one = {0: 1}
    powers = residues(p, k, prime)
    grid = monic_gcd(p, add(powers[k].copy(), -1, one, prime), prime)
    optional = divide(grid, monic_gcd(grid, divide(p, grid, prime), prime), prime)
    fixed = divide(p, optional, prime)
    if fixed == one or optional == one:
        return sum(ranks(optional, fixed, k, start, prime).values()), optional
    forced = residues(fixed, k, prime)
    levels = []
    for i in range(start + 1, k):
        m = 1 << (k - 1 - i)
        r = max(minimal(powers[i], p, prime))
        mu = minimal(forced[i], fixed, prime)
        levels.append((i, m, r, mu))

    # No omissions win all ties. Otherwise use the latest optimal threshold.
    price = 1 + sum(min(2 * m, r) for _, m, r, _ in levels)
    threshold = None
    candidate = 1 + sum(m + min(2 * m, max(mu)) for _, m, _, mu in levels)
    for i, m, r, mu in levels:
        if candidate < price or (threshold is not None and candidate == price):
            price = candidate
            threshold = i, mu
        candidate += r - m - min(2 * m, max(mu))
    g = one
    if threshold is not None:
        i, mu = threshold
        # optional divides p, so powers[i] represents Z^(2^i) here too.
        value = evaluate_mod(mu, powers[i], optional, prime)
        g = divide(optional, monic_gcd(optional, value, prime), prime)
    require(
        price == sum(ranks(g, divide(p, g, prime), k, start, prime).values()),
        "scan price",
    )
    return price, g

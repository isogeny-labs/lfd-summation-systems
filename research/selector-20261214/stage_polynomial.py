"""Forward minimal polynomials and backward gcds over a prime field."""

from check_transfer import add
from stages import divide, monic_gcd


def square(f, prime):
    result = {}
    for i, c in f.items():
        add(result, c, {i + j: b for j, b in f.items()}, prime)
    return result


def square_minimal(mu, prime):
    """Monic generator of {h in K[X] : mu(Y) divides h(Y^2)}."""
    a = {j // 2: c for j, c in mu.items() if j % 2 == 0}
    b = {j // 2: c for j, c in mu.items() if j % 2}
    common = monic_gcd(a, b, prime)
    shifted = {j + 1: c for j, c in square(b, prime).items()}
    norm = add(square(a, prime), -1, shifted, prime)
    out = divide(norm, common, prime)
    return add({}, pow(out[max(out)], -1, prime), out, prime)


def chain(p, last, prime):
    table = [p]
    for _ in range(last):
        table.append(square_minimal(table[-1], prime))
    return table


def pullback(table, j, test, prime):
    """Return gcd(table[0],test(Z^(2^j))) without expanding that power."""
    g = monic_gcd(table[j], test, prime)
    for i in range(j - 1, -1, -1):
        g = monic_gcd(table[i], {2 * e: c for e, c in g.items()}, prime)
    return g


def grid_parts(table, k, prime):
    grid = pullback(table, k, {1: 1, 0: prime - 1}, prime)
    common = monic_gcd(grid, divide(table[0], grid, prime), prime)
    return grid, divide(grid, common, prime)


def scan(table, k, start, prime):
    """Bounded-depth threshold scan using only the polynomial chains."""
    one = {0: 1}
    p = table[0]
    _, optional = grid_parts(table, k, prime)
    levels = range(start + 1, k)
    if optional == p:
        return sum(min(1 << (k - i - 1), max(table[i])) for i in levels), p.copy()
    price = 1 + sum(min(1 << (k - i), max(table[i])) for i in levels)
    if optional == one:
        return price, one

    fixed = chain(divide(p, optional, prime), k - 1, prime)
    # Sweep thresholds backwards. Preserve the latest strict improvement,
    # with no omissions winning ties against every threshold.
    candidate = 1 + sum(max(table[i]) for i in levels)
    threshold = None
    for i in reversed(levels):
        m = 1 << (k - i - 1)
        candidate += m + min(2 * m, max(fixed[i])) - max(table[i])
        if candidate < price:
            threshold, price = i, candidate
    if threshold is None:
        return price, one
    collision = pullback(table, threshold, fixed[threshold], prime)
    return price, divide(optional, monic_gcd(optional, collision, prime), prime)

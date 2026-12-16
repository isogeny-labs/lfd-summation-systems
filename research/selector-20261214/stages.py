"""Residue spaces for the late doubling stages, over a prime field."""

from check_transfer import add, reduce_by, remainder, require


def multiply(a, b, q, prime):
    f = {}
    for i, c in a.items():
        add(f, c, {i + j: v for j, v in b.items()}, prime)
    return remainder(f, q, prime)


def insert(basis, v, prime):
    v = reduce_by(basis, v, prime)
    if v:
        key = max(v)
        basis[key] = add({}, pow(v[key], -1, prime), v, prime)


def powers(t, q, length, prime):
    basis = {}
    row = remainder({0: 1}, q, prime)
    for _ in range(min(length, max(q))):
        size = len(basis)
        insert(basis, row, prime)
        if len(basis) == size:
            break
        row = multiply(t, row, q, prime)
    return len(basis)


def residues(q, k, prime):
    row = remainder({1: 1}, q, prime)
    result = [row]
    for _ in range(k):
        row = multiply(row, row, q, prime)
        result.append(row)
    return result


def ranks(g, other, k, start, prime):
    """Predicted prices, keyed by destination exponent index."""
    a, b = residues(g, k, prime), residues(other, k, prime)
    out = {k: int(max(other) > 0)}
    for i in range(k - 1, start, -1):
        m = 1 << (k - 1 - i)
        out[i] = powers(a[i], g, m, prime) + powers(b[i], other, 2 * m, prime)
    return out


def backward(p, k, start, u, prime):
    """Terminal entry stores shift sources, earlier entries store carried labels."""
    t = residues(p, k, prime)
    delta = add(u.copy(), -1, {0: 1}, prime)
    require(
        multiply(delta, add({0: 1}, -1, t[k], prime), p, prime) == {},
        "invalid terminal",
    )
    out = {k: [u] if u else []}
    for i in range(k - 1, start, -1):
        basis = {0: {0: 1}}
        for v in out[i + 1]:
            insert(basis, v, prime)
            insert(basis, multiply(t[i], v, p, prime), prime)
        out[i] = list(basis.values())
    return out


def synthesize(columns, v, prime):
    """Express a label in the carried echelon basis, applying only free operations."""
    coeff = v.copy()
    row = {}
    while coeff:
        key = max(coeff)
        label, source = columns[key]
        c = coeff[key]
        add(coeff, -c, label, prime)
        add(row, c, source, prime)
    return row


def monic_gcd(p, u, prime):
    while u:
        p, u = u, remainder(p, u, prime)
    return add({}, pow(p[max(p)], -1, prime), p, prime)


def divide(p, g, prime):
    f = p.copy()
    out = {}
    while f:
        j = max(f) - max(g)
        require(j >= 0, "not divisible")
        out[j] = f[max(f)]
        add(f, -out[j], {i + j: v for i, v in g.items()}, prime)
    return out

"""Optimize the staged shift count given the simple grid factors."""

from collections import defaultdict, deque

from check_transfer import add, remainder, require
from stages import multiply, ranks, residues


def minimal(t, q, prime):
    """First dependence among consecutive powers, carrying its coefficients."""
    pivots = {}
    row = remainder({0: 1}, q, prime)
    for j in range(max(q) + 1):
        v = row.copy()
        f = {j: 1}
        while v and max(v) in pivots:
            a, b = pivots[max(v)]
            c = -v[max(v)]
            add(v, c, a, prime)
            add(f, c, b, prime)
        if not v:
            return f
        i = max(v)
        scale = pow(v[i], -1, prime)
        pivots[i] = (add({}, scale, v, prime), add({}, scale, f, prime))
        row = multiply(row, t, q, prime)
    raise ValueError("missing dependence")


def mincut(edges):
    """Shortest augmenting paths. Return flow and the least source side."""
    capacity = defaultdict(lambda: defaultdict(int))
    for a, b, c in edges:
        capacity[a][b] += c
    total = 0
    while True:
        queue = deque(["s"])
        parent = {"s": None}
        while queue and "t" not in parent:
            a = queue.popleft()
            for b, value in capacity[a].items():
                if value > 0 and b not in parent:
                    parent[b] = a
                    queue.append(b)
        if "t" not in parent:
            return total, set(parent)
        path = []
        node = "t"
        while node != "s":
            path.append((parent[node], node))
            node = parent[node]
        value = min(capacity[a][b] for a, b in path)
        for a, b in path:
            capacity[a][b] -= value
            capacity[b][a] += value
        total += value


def product_poly(factors, prime):
    p = {0: 1}
    for f in factors:
        out = {}
        for i, c in f.items():
            add(out, c, {i + j: v for j, v in p.items()}, prime)
        p = out
    return p


def optimize(fixed, optional, k, start, prime):
    """Return cost and omitted indices. Caller supplies a complete factor split.

    optional contains the distinct monic irreducible grid factors of
    multiplicity one. fixed contains the rest of p, or 1.
    """
    d = max(fixed) + sum(max(f) for f in optional)
    require(0 <= start < k and 1 <= d <= 1 << start, "invalid stage sizes")
    high = d * (k - start) + 1
    base = residues(fixed, k, prime)
    powers = [residues(f, k, prime) for f in optional]
    edges = []
    for i in range(start + 1, k):
        m = 1 << (k - 1 - i)
        fixed_poly = minimal(base[i], fixed, prime)
        groups = defaultdict(list)
        for j, q in enumerate(optional):
            phi = minimal(powers[j][i], q, prime)
            groups[tuple(sorted(phi.items()))].append(j)
        left, right = ("drop", i), ("keep", i)
        edges.extend(
            [
                (left, "t", min(m, d)),
                ("s", right, min(2 * m, d)),
                (right, "t", max(fixed_poly)),
            ]
        )
        for index, (key, members) in enumerate(groups.items()):
            phi = dict(key)
            drop = ("a", i, index)
            edges.extend((j, drop, high) for j in members)
            edges.append((drop, left, max(phi)))
            if remainder(fixed_poly, phi, prime):
                keep = ("b", i, index)
                edges.extend((keep, j, high) for j in members)
                edges.append((right, keep, max(phi)))
    if max(fixed):
        edges.append(("s", "t", 1))
    else:
        edges.append(("s", "wrap", 1))
        edges.extend(("wrap", j, high) for j in range(len(optional)))
    value, source = mincut(edges)
    chosen = {j for j in range(len(optional)) if j in source}
    g = product_poly([f for j, f in enumerate(optional) if j in chosen], prime)
    other = product_poly(
        [fixed] + [f for j, f in enumerate(optional) if j not in chosen], prime
    )
    require(
        value == sum(ranks(g, other, k, start, prime).values()), "cut and rank disagree"
    )
    return value, chosen

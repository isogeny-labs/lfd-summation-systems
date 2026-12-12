"""Finite checks of the shift matching used in entropy.md."""


def check_overlaps():
    cases = opposites = tight = 0
    for n in range(2, 13):
        for b in range(1, n):
            for mask in range(1, 1 << n):
                sources = {i for i in range(n) if mask >> i & 1}
                targets = {(i + b) % n for i in sources}
                if sources.isdisjoint(targets):
                    continue
                cases += 1
                opposites += 2 * b == n
                remaining = [(i, (i + b) % n) for i in sorted(sources)]
                vertices = set()
                while remaining:
                    i, j = remaining[0]
                    assert i != j and vertices.isdisjoint((i, j))
                    vertices.update((i, j))
                    old = len(remaining)
                    remaining = [e for e in remaining if vertices.isdisjoint(e)]
                    assert 1 <= old - len(remaining) <= 3
                assert 3 * len(vertices) >= 2 * len(sources)
                tight += 3 * len(vertices) == 2 * len(sources)
    print("overlapping graphs", cases, "opposite edges", opposites, "tight", tight)


if __name__ == "__main__":
    check_overlaps()

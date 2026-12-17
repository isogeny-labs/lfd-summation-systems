"""Exact finite tests for the logarithmic Hausdorff measure argument."""
from fractions import Fraction as Q
from itertools import product


if not __debug__:
    raise RuntimeError("Enable assertions")


def nested_grids():
    # Every earlier grid occurs again inside the next. Work in units
    # of the finest grid so repeated centers are detected exactly.
    tested = selected = collisions = 0
    for base, levels, denom in product((8, 12, 16), range(1, 6), (1, 2, 4)):
        top = base*2**(levels-1)
        retained = set()
        mass = Q(0)
        for i in range(levels):
            n = base*2**i
            step = (top//n)**2
            count = n*n//denom
            candidates = set(range(step, step*(count+1), step))
            assert retained <= candidates
            assert 6*len(retained) <= count
            collisions += len(retained)
            batch = sorted(candidates-retained)[:count//2]
            assert len(batch) == count//2
            retained.update(batch)
            selected += len(batch)
            weight = Q(1, levels*len(batch))
            # g_2(2^-n)=1/n^2 using base-two logarithms.
            assert weight*n*n <= Q(4*denom, levels)
            mass += weight*len(batch)
        assert mass == 1
        assert Q(1, top**2) > Q(1, 4*top**6)
        tested += 1
    print("nested grid families", tested)
    print("coincident candidates removed", collisions)
    print("selected centers", selected)


def endpoint_scales():
    # Base-two logarithms and lengths 2^-n. Work with integer
    # exponents, never materializing the exponentially large grids.
    scenarios = checks = 0
    for m, depth, budget in product(range(1, 6), (4, 8, 16), (1, 2, 4)):
        parent_length = Q(1, 2**depth)
        parent_mass = Q(1, budget*depth**2)
        density = parent_mass/parent_length
        xi = Q(1, 2**m*8)
        need = 4*density/xi
        levels = -(-need.numerator//need.denominator)
        assert 4*density/levels <= xi
        k = depth+1
        while True:
            n = 2**k
            # Delta/2 = 2^(-3-6(k+levels-1)).
            log_gap = 3+6*(k+levels-1)
            if n > log_gap+1 and 16*density/n <= Q(1, 2**m*log_gap**2):
                break
            k += 1
        for size in range(depth, k+1):
            t = Q(1, 2**size)
            assert t*size**2 <= parent_length*depth**2
            assert 8*density*(t+Q(1, n)) <= Q(16, budget*size**2)
            checks += 1
        for size in (k+1, (k+log_gap)//2, log_gap):
            assert 16*density/n <= Q(1, 2**m*size**2)
            checks += 1
        scenarios += 1
    print("critical mass scenarios", scenarios)
    print("intermediate scale bounds", checks)


def clustering():
    # Synthetic test T_j(r) = jr + 1/j, with centers solving T_j=m.
    # Perturb exact centers by +/- N^-8 and thin at spacing N^-6.
    total = kept = 0
    for n in (8, 16, 32, 64):
        points = []
        for j in range(n, 2*n+1):
            for m in range(1, j+1):
                exact = Q(m, j)-Q(1, j*j)
                for sign in (-1, 1):
                    points.append((exact+Q(sign, n**8), j, m))
        total += len(points)
        points.sort()
        pos = 0
        while pos < len(points):
            r = points[pos][0]
            indices = set()
            while pos < len(points) and points[pos][0]-r <= Q(1, n**6):
                _, j, m = points[pos]
                assert abs(j*r+Q(1, j)-m) < Q(1, j**4)
                indices.add(j)
                pos += 1
            assert len(indices) <= 2
            kept += 1
    print("perturbed test centers", total)
    print("retained test centers", kept)


if __name__ == "__main__":
    nested_grids()
    endpoint_scales()
    clustering()

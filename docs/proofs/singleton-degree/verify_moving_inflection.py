"""Exact cubic tie checks for The moving inflection and fine phase gap."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")

C = Q(8, 9)


def check_tie(k, contacts):
    # Center the inflection at zero. Use F'(x) = C (t^2 - x^2)/2.
    t = Q(1, 2**k)
    s = 2*t + t**6
    left = -s

    def smooth(x):
        return C*(t*t*x - x**3/3)/2

    def slope(x):
        return C*(t*t-x*x)/2

    gain = smooth(left)-smooth(t)
    force = -slope(left)
    assert gain == C*(s-2*t)*(s+t)**2/6 > 0
    assert force > 0 and slope(t) == 0
    mean = 3*gain/(2*force)
    depths = [mean] if contacts == 1 else [3*mean/2, mean/2]
    locations = [left+depth for depth in depths]
    b = max(locations)
    delta = -b
    assert -Q(1, 8) < left < min(locations) <= b < 0 < t < Q(1, 8)
    # z_i = lambda_i sqrt(depth_i) is rational and positive.
    z = 2*force/(3*contacts)
    weight_sq = [z*z/depth for depth in depths]
    assert all(w > 1 for w in weight_sq)
    assert all(w*d == z*z for w, d in zip(weight_sq, depths))
    assert slope(left)+3*contacts*z/2 == 0
    assert smooth(left)-sum(z*d for d in depths) == smooth(t)
    # The top contact alone dominates the smooth curvature to the left.
    assert 9*weight_sq[0]/16 > (C/8)**2 * (b+Q(1, 8))
    assert -slope(b)*(b-left) >= smooth(t)-smooth(b) > 0
    # Relative comparisons at every scale on this grid.
    ratios = [(t-b)/(3*delta/2), -slope(b)/(delta**2/3),
              contacts*z/(2*delta**2/9)]
    if contacts == 1:
        ratios.append((b-left)*weight_sq[0]/(4*delta**4/81))
    else:
        assert locations[0] > locations[1]
        assert (b-left)*weight_sq[0] < 4*delta**4/81
    assert all(abs(r-1) < 20*t**5 for r in ratios)
    return len(ratios)


if __name__ == "__main__":
    powers = list(range(5, 101)) + [128, 256, 512, 1024]
    checks = sum(check_tie(k, m) for k in powers for m in (1, 2))
    print("single-contact cubic ties", len(powers))
    print("two-contact cubic ties", len(powers))
    print("relative comparisons", checks)
    print("smallest right distance 2^-" + str(max(powers)))

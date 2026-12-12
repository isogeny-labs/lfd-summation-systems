"""Rational certificates for Dimensions in the endpoint scale metric."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

from verify_profile_laws import log_bounds

if not __debug__:
    raise RuntimeError("Enable assertions")

A = (128, 256)
LOW = {128: Q(10511, 1000), 256: Q(11897, 1000)}
HIGH = {128: Q(10519, 1000), 256: Q(11906, 1000)}


def certify_roofs():
    qmin = Q(255, 512)/(Q(3, 2)+Q(4, 3*128**2)*Q(257, 512))
    qmax = Q(257, 512)/Q(3, 2)
    for w in A:
        assert LOW[w] < log_bounds(3*w*w/(4*qmax))[0]
        assert log_bounds(3*w*w/(4*qmin))[1] < HIGH[w]


def exp_minus(x):
    """Adjacent odd and even Taylor sums enclosing exp(-x)."""
    assert 0 < x < 1
    term = total = Q(1)
    for i in range(1, 16):
        term *= -x/i
        total += term
    return total, total-term


def pressure():
    lo, hi = Q(6190, 100000), Q(6195, 100000)
    assert sum(exp_minus(lo*HIGH[w])[0] for w in A) > 1
    assert sum(exp_minus(hi*LOW[w])[1] for w in A) < 1
    print("pressure zero strictly between 0.06190 and 0.06195")


def dimensions():
    log2 = log_bounds(Q(2))
    for t, lo, hi in ((Q(1, 4), 1476, 1479), (Q(3, 4), 4565, 4570),
                      (Q(1), 6181, 6187)):
        def mean(bounds):
            return t*sum(bounds.values())/2+(1-t)*bounds[256]
        assert Q(lo, 100000) < t*log2[0]/mean(HIGH)
        assert t*log2[1]/mean(LOW) < Q(hi, 100000)
        print("fair component", t, "ratio strictly between", lo, "and", hi,
              "in hundred-thousandths")


def stopping():
    # Directly use the one-sided step bounds, valid for every continuation.
    counts = Counter()
    for word in product(A, repeat=10):
        lo = hi = Q(0)
        for i, w in enumerate(word, 1):
            lo += LOW[w]
            hi += HIGH[w]
            if lo >= 100:
                counts[word[:i]] += 1
                break
            assert hi < 100
        else:
            raise AssertionError("no stop by depth ten")
    assert all(v == 2**(10-len(u)) for u, v in counts.items())
    assert sum(Q(1, 2**len(u)) for u in counts) == 1
    lengths = Counter(map(len, counts))
    assert set(lengths) == {9, 10}
    print("radius exp(-100), length and number of stopping cylinders",
          sorted(lengths.items()))


if __name__ == "__main__":
    certify_roofs()
    pressure()
    dimensions()
    stopping()

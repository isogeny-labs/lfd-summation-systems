"""Exact coefficient, endpoint and interval checks for worst-heights.md."""
from fractions import Fraction as F
from itertools import product


def powers():
    for a in (F(54), F(109, 2), F(100), F(300)):
        p = 1/a
        alpha = 1-2*p
        assert alpha > 0 and alpha/p == a-2
        assert 1-2*p/(1-p) >= F(51, 53)
        for y in (F(0), F(1), F(100)):
            tail = (a-1+y)*(2-a) + a + alpha*y
            assert tail <= -2702
            # Approximation error Q^(-a-y) gives U=Q^y.
            assert a+alpha*y == 2+alpha*(a+y)
    print("exponent examples", 12)


def endpoint():
    # With x=b+t, the derivative sign on b <= x <= a+b
    # changes where a-t = 2 sqrt((x-a)t) after simplification
    # of sqrt(x) = sqrt(x-a) + sqrt(t). Test the squared root formula.
    # The unsquared left side is a-t.
    for a, b in product(range(1, 11), range(10, 21)):
        def polynomial(t):
            return 3*t*t+(4*b-2*a)*t-a*a
        assert polynomial(0) < 0 < polynomial(a)
        assert 4*b-2*a > 0
        for t in (0, F(a, 3), F(a, 2), a):
            assert polynomial(t) == 4*(b+t-a)*t-(a-t)**2
    print("peak polynomial examples", 110)


def placements():
    # q models lambda^(-alpha), inner lengths >= scale = q^i.
    examples = 0
    for q, pattern, direction in product((F(1, 2), F(2, 3), F(4, 5), F(9, 10)),
                                          range(9), (-1, 1)):
        left, right = F(0), F(1)
        outer_left = left-q*q/20
        outer_right = right+q*q/20
        for i in range(1, 41):
            scale = q**i
            length = scale*(1+(i*pattern) % 5)
            budget = scale*q*q/10
            lo = budget*F((i+pattern) % 9, 8)
            hi = budget-lo
            if direction*(-1)**i > 0:
                assert outer_right-right <= length/10
                assert right-lo >= left
                right += length
                outer_right = right+hi
            else:
                assert left-outer_left <= length/10
                assert left+hi <= right
                left -= length
                outer_left = left-lo
            assert 0 <= left-outer_left <= q**(i+1)/10
            assert 0 <= outer_right-right <= q**(i+1)/10
            examples += 1
    print("alternating additions", examples)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    powers()
    endpoint()
    placements()

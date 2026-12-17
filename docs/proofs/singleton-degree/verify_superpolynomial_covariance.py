"""Directed checks for superpolynomial-covariance.md. Python 3.10+."""
from fractions import Fraction as F

from verify_averaged_variance import DATA, TINY, box, pair, refine
from verify_maximizer import as_interval
from verify_microscopic_edge import report
from verify_prescribed_covariance import derivatives
from verify_switches import small_log


def differencing():
    # Logarithmic units of m. Charge all floors together at most 1/16.
    cases = 0
    for r in range(1, 129):
        budgets = [F(1, 8*2**i) for i in reversed(range(r))]
        assert sum(budgets) < F(1, 4)
        assert all(2*u == v for u, v in zip(budgets, budgets[1:]))
        for n in (F(1), F(3, 2), F(4), F(8)):
            # L = log(1/b)/m. Test the endpoints and both clipping breaks.
            for L in (1, (r+2)*n-1, n+F(1, 4), (r+1)*n):
                S = min(max(L-n, F(1, 4)), r*n)
                assert sum(budgets) <= S <= r*n
                log_product = S-L
                assert 1-2*n <= log_product <= -F(3, 4)
                lower = log_product-F(1, 4)-F(1, 16)-F(1, 16)
                upper = log_product+F(1, 16)
                assert upper-lower/2 <= -F(1, 8)
                assert -n-lower/2 <= -F(1, 8)
                cases += 1
    print("shift budget and clipping checks", cases)


def check(b):
    print("ratio", b)
    i, _, _, first, second = DATA[b]
    vec = [box(x, TINY) for row in (first, second) for x in row[:2]]
    for _ in range(3):
        vec = refine(b, vec)
    r, y, s, z = vec
    for root, anchor, row in ((r, y, first), (s, z, second)):
        _, _, f, _, _, g = pair(root, anchor, row)
        assert g.hi < 0 < f.lo
        report("tie derivative", f-g, 10)
    v, f2, f3 = derivatives(b, i, r)
    w, g2, g3 = derivatives(b, i-1, s)
    sigma = w*v.inv()
    K = g2-sigma*f2
    A = K*(v*v).inv()
    B = (g3-sigma*f3-3*A*v*f2)*(v*v*v).inv()
    assert K.lo > 0 and B.hi < 0
    report("limiting slope derivative", K*v.inv(), 12)
    report("limiting inverse second derivative", -B*(A*A*A).inv(), 6)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    differencing()
    log2 = small_log(as_interval(2))
    report("irrational leading constant", (2*log2).inv(), 14)
    report("rational leading constant", log2.inv(), 14)
    for b in (2, 4):
        check(b)

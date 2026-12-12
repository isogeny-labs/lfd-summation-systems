"""Directed checks for expansions.md, Python 3.10+ with assertions."""
from fractions import Fraction as Q

from verify_comparison import rate
from verify_constants import CENTERS, RESULTS, other_q
from verify_density import A, PRICES, rows_at
from verify_maximizer import B, I, as_interval, branch, hull, residual
from verify_minima import box


def peaks(u, v):
    # Enclose height and slope at each potentially active vertical maximum.
    q = hull(u, v)
    center = (u+v)/2
    c = as_interval(center)
    rad = hull(u-center, v-center)
    choices = [".316", ".310", ".307", ".305", ".305", ".304", ".304", ".304"]
    for h, y in zip(PRICES, choices):
        x = as_interval(y)
        _, _, fx, _, _, xx = branch(c, x, rows_at(c, x), h)
        # A single Newton step supplies a test point only.
        x = x+fx*(-xx).inv()
        x.inside(".298", ".318")
        f, fq, fx, *_ = branch(c, x, rows_at(c, x), h)
        mixed = branch(q, x, rows_at(q, x), h)[4]
        d = 2*(fx+mixed*rad).magnitude()
        region = I(x.lo-d, x.hi+d)
        region.inside(".278", ".345")
        rows = rows_at(q, region)
        if residual(rows, h).lo > 0 or residual(rows, h-1).hi < 0:
            continue
        _, _, _, a, b, _ = branch(q, region, rows, h)
        slope = fq+a*rad+b*I(-d, d)
        height = f+slope*rad+I(0, (fx.magnitude()**2+B-1)//B)
        if height.hi > A*B:
            yield h, height, slope


def overlaps():
    assert rate("1.19").hi < 8*rate("1.07").lo
    cells = []
    for i in range(535, 595):
        l, r = Q(i, 1000), Q(i+1, 1000)
        rates = I(rate(2*l).lo, rate(2*r).hi)
        cells.append((i, rates, list(peaks(l, r))))
    count = 0
    for i, r, left in cells:
        for j, s, right in cells:
            for k in (2, 4):
                if k*r.lo > s.hi or s.lo > k*r.hi:
                    continue
                for h, f, df in left:
                    for p, g, dg in right:
                        if f.hi < g.lo or g.hi < f.lo:
                            continue
                        assert df.lo*200 > B and dg.hi*100 < -B
                        print("possible pair", i, j, "ratio", k, "prices", h, p)
                        count += 1
    print("opposite slopes in all", count, "possible pairs")


def contacts():
    tested = outside = 0
    for h, j, u, _ in CENTERS:
        if (h, j) not in RESULTS:
            continue
        t = rate(2*box(Q(u), Q("1e-19")))
        z = box(Q(RESULTS[h, j][0]), Q("1e-13"))
        for k in (-2, -1, 1, 2):
            q = other_q(t*Q(2)**k)
            if q is None:
                outside += 1
                continue
            for _, height, _ in peaks(Q(q.lo, B), Q(q.hi, B)):
                assert height.hi < z.lo or z.hi < height.lo, (h, j, k)
            tested += 1
    assert tested+outside == 4*len(RESULTS)
    print("contacts without other-level peak", tested, "inside,", outside, "outside")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    overlaps()
    contacts()

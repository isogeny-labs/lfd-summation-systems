"""Directed inputs to translated-minimum.md. Python 3.10+."""
from fractions import Fraction as F

from verify_distribution import slopes
from verify_microscopic_edge import report
from verify_minima import DATA, HALF, TINY, active, box
from verify_shrinking_lower_tail import curvature
from verify_switches import small_log


def certify(b):
    i, u, _, first, second = DATA[b]
    print("ratio", b)
    for l, row, lo, hi, sign in [(i, first, 10, 14, 1),
                                 (i-1, second, 6, 8, -1)]:
        r = box(row[0], TINY)
        x = box(row[1], TINY)
        d = small_log(r)
        velocity = d.inv()
        velocity.inside(lo, hi)
        report("velocity at level "+str(l), velocity, 8)
        slope = slopes(b, l, row)[0]
        (sign*slope).inside(".0002", ".0005")
        pos = d*x*active(HALF*r, x, row[2])[2]
        neg = -d*r*x*active(HALF*r, r*x, row[3])[2]
        for v in (pos, neg):
            v.inside(".0005", ".0018")
    curv = curvature(box(first[0], TINY), box(second[0], TINY),
                     box(u, F("1e-13")))
    curv.inside(".0001", ".0004")
    report("curvature coefficient", curv, 10)


def margins():
    slow, fast = F(".0002"), F(".0005")
    small, large = F(".0005"), F(".0018")
    assert 100*(fast+large) < 1
    scale = 1/slow
    phase = (1+fast*scale)/small
    assert scale == 5000 and phase == 7000
    assert scale+phase/10 < 20000 and phase*(1+F(8, 10)) < 20000
    l, L = 2000*F(".0001"), 2800*F(".0004")
    assert (l, L) == (F(".2"), F("1.12"))
    assert F(1, 2)**(-2) > L+2
    assert l/(4*F(".0004")) == 125
    print("inner 100, outer 20000, retained length at least 125 times scale times gap")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2, 4):
        certify(b)
    margins()

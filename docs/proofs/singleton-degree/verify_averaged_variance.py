"""Directed certificates for averaged-variance.md. Python 3.10+."""
from fractions import Fraction as F

from verify_maximizer import B, I, as_interval
from verify_microscopic_edge import report
from verify_minima import DATA, HALF, TINY, active, box
from verify_shrinking_lower_tail import curvature
from verify_switches import small_log


def rate(r):
    return 1-r+r*small_log(r)


def pair(r, y, row):
    f, fq, fx = active(r*HALF, y, row[2])
    g, gq, gx = active(r*HALF, r*y, row[3])
    return f, fq*HALF, fx, g, gq*HALF+y*gx, r*gx


def system(b, vec):
    r, y, s, x = vec
    f, fr, fy, g, gr, gy = pair(r, y, DATA[b][3])
    h, hs, hx, k, ks, kx = pair(s, x, DATA[b][4])
    zero = as_interval(0)
    return [f-g, h-k, f-h, b*rate(r)-rate(s)], [
        [fr-gr, fy-gy, zero, zero],
        [zero, zero, hs-ks, hx-kx],
        [fr, fy, -hs, -hx],
        [b*small_log(r), zero, -small_log(s), zero],
    ]


def refine(b, vec):
    # Solve J*(center-root)=F(center) with an interval mean Jacobian.
    mid = [as_interval(F(x.lo+x.hi, 2*B)) for x in vec]
    rhs = system(b, mid)[0]
    rows = [v+[a] for v, a in zip(system(b, vec)[1], rhs)]
    for i in range(4):
        j = max(range(i, 4), key=lambda k: rows[k][i].magnitude())
        rows[i], rows[j] = rows[j], rows[i]
        p = rows[i][i]
        inv = p.inv() if p.lo > 0 else -(-p).inv()
        rows[i] = [a*inv for a in rows[i]]
        for k in range(4):
            if k != i:
                rows[k] = [a-rows[k][i]*d for a, d in zip(rows[k], rows[i])]
    out = [x-row[-1] for x, row in zip(mid, rows)]
    return [I(max(x.lo, y.lo), min(x.hi, y.hi)) for x, y in zip(vec, out)]


def bracket(sigma, limit):
    # Farey neighbors, checked solely by their determinant, order and denominator sum.
    c = F(sigma.lo+sigma.hi, 2*B)
    n, d = c.numerator, c.denominator
    a, b, p, q = 0, 1, 1, 0
    while d:
        k, rem = divmod(n, d)
        if b+k*q > limit:
            break
        a, b, p, q = p, q, a+k*p, b+k*q
        n, d = d, rem
    assert q > 0 and d
    k = (limit-b)//q
    lo, hi = sorted((F(p, q), F(a+k*p, b+k*q)))
    assert hi.numerator*lo.denominator-lo.numerator*hi.denominator == 1
    assert lo.denominator+hi.denominator > limit
    sigma.inside(lo, hi)
    print("Farey bracket", lo, hi)


def slopes(b, l, r, y, row):
    _, fr, fy, _, gr, gy = pair(r, y, row)
    log = small_log(r)
    slope = (fy*gr-gy*fr)*((fy-gy)*b**l*log).inv()
    width = (fy.inv()+(-gy).inv())*(log*y).inv()
    return slope, width


def check(b):
    print("ratio", b)
    i, _, _, first, second = DATA[b]
    vec = [box(x, TINY) for row in (first, second) for x in row[:2]]
    for _ in range(3):
        vec = refine(b, vec)
    r, y, s, x = vec
    u = b**i*rate(r)
    u.inside(1, b)
    d = small_log(r)
    V = d.inv()
    sigma = d*small_log(s).inv()
    K = V*V*curvature(r, s, u)
    alpha, Wi = slopes(b, i, r, y, first)
    neg, Wj = slopes(b, i-1, s, x, second)
    gamma = -neg
    omega = (u*(1 if b == 2 else 2)*small_log(as_interval(2))).inv()
    span = alpha.inv()+gamma.inv()
    U = sigma*Wi*alpha*span
    W = Wj*gamma*span
    scale = U*U*W*W*(sigma*sigma).inv()
    answer = omega*omega*span*scale*(12*V*(U+W)).inv()
    report("sigma", sigma, 30)
    bracket(sigma, 10**16)
    report("U", U, 9)
    report("W", W, 9)
    report("continuum constant", answer, 6)
    report("lattice prefactor", 2*omega*omega*scale*K.inv(), 0)
    report("V/K", V*K.inv(), 6)
    report("span", span, 6)
    U.inside(2000, 5000)
    W.inside(2000, 5000)
    (V*K.inv()).inside(200, 600)
    span.inside(4000, 8000)
    (2*omega*omega*scale*K.inv()).inside(0, 26*10**15)
    assert 26*10**15*(9*16+25) < 440*10**16


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2, 4):
        check(b)

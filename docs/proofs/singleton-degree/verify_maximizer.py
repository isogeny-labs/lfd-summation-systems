"""Directed integer certificates for maximizer.md. Python 3.10+."""
from fractions import Fraction as Q

from verify_large_pool import S, upper


def cover():
    todo = [(0, S, S*2 >> i, S*4 >> i) for i in range(17)]
    tested = 0
    while todo:
        a, b, c, d = todo.pop()
        tested += 1
        if (55*S < 100*a and 100*b < 58*S and
                30*S < 100*c and 100*d < 32*S):
            continue
        if 10000*upper(a, b, c, d) < 2175*S:
            continue
        mid, half = (a+b)//2, (c+d)//2
        assert a < mid < b and c < half < d
        for q1, q2 in [(a, mid), (mid, b)]:
            for x1, x2 in [(c, half), (half, d)]:
                todo.append((q1, q2, x1, x2))
    print("global cover", tested)


# Closed intervals with endpoints in units of 2^-240.
B = 1 << 240


def as_interval(x):
    if isinstance(x, I):
        return x
    return hull(x, x)


def hull(lo, hi):
    return I(int(Q(lo)*B//1), -int(-Q(hi)*B//1))


class I:
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        v = as_interval(other)
        return I(self.lo+v.lo, self.hi+v.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self+(-as_interval(other))

    def __rsub__(self, other):
        return -self+other

    def __mul__(self, other):
        if isinstance(other, int):
            a, b = self.lo*other, self.hi*other
            return I(min(a, b), max(a, b))
        v = as_interval(other)
        p = (self.lo*v.lo, self.lo*v.hi, self.hi*v.lo, self.hi*v.hi)
        return I(min(p)//B, -(-max(p)//B))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo > 0
        return I(B*B//self.hi, -(-B*B//self.lo))

    def magnitude(self):
        return max(abs(self.lo), abs(self.hi))

    def inside(self, lo, hi):
        assert Q(lo)*B < self.lo and self.hi < Q(hi)*B, (self.lo/B, self.hi/B)


def terms(q, x):
    # exp(-x/2^120) in [1-z, 1-z+z^2], then square to index -8.
    z = x*Q(1, 1 << 120)
    y = 1-z
    e = I(y.lo, (y+z*z).hi)
    for _ in range(112):
        e = e*e
    powers = {0: as_interval(1)}
    inv = q.inv()
    for i in range(1, 10):
        powers[i] = powers[i-1]*q
        powers[-i] = powers[1-i]*inv
    rows = {}
    for i in range(-8, 10):
        t = as_interval(Q(2)**i)
        rows[i] = t, e, powers[i]
        e = e*e
    return rows


TAIL = hull("-1e-45", "1e-45")


def residual(rows, h):
    # Budget remaining after h groups, divided by 1-q.
    return sum(p*(e-int(i < 0)) for i, (_, e, p) in rows.items() if i >= -h)+TAIL


def branch(q, x, rows, h):
    # value, gradient, and three entries of the symmetric Hessian
    inv = q.inv()
    u = as_interval(Q(1, 2**h))
    val = gq = gx = qq = qx = xx = TAIL
    for i, (t, e, p) in rows.items():
        if i <= -h:
            continue
        v = e-int(i < 0)
        c = t-u
        a = (1-q)*p
        b = (1-q)*p*i*inv-p
        d = (1-q)*p*i*(i-1)*inv*inv-2*i*p*inv
        f = c*x*v
        df = c*(v-x*t*e)
        ddf = c*t*e*(x*t-2)
        val += a*f
        gq += b*f
        gx += a*df
        qq += d*f
        qx += b*df
        xx += a*ddf
    return val, gq, gx, qq, qx, xx


def curvature():
    q, x = hull(".55", ".58"), hull(".30", ".32")
    rows = terms(q, x)
    assert residual(rows, 4).lo > 0
    assert residual(rows, 8).hi < 0
    checks = 0
    for i in range(550, 580, 2):
        for j in range(300, 320, 2):
            q = hull(Q(i, 1000), Q(i+2, 1000))
            x = hull(Q(j, 1000), Q(j+2, 1000))
            rows = terms(q, x)
            for h in range(5, 9):
                _, _, _, qq, qx, xx = branch(q, x, rows, h)
                assert max(qq.hi, xx.hi)+qx.magnitude() < -B
                checks += 1
    print("curvature checks", checks)


def stationary():
    # Strong concavity bounds the maximum by value + ||gradient||^2/2.
    for h, a, b in [(5, ".55875328", ".31639858"),
                    (7, ".56899938", ".30723094"),
                    (8, ".57112970", ".30552464")]:
        q, x = as_interval(a), as_interval(b)
        val, gq, gx, *_ = branch(q, x, terms(q, x), h)
        upper_num = 2*B*val.hi+gq.magnitude()**2+gx.magnitude()**2
        assert upper_num*10000 < 2175*2*B**2
    print("excluded final groups 5 7 8")
    a, b = Q(".5652701122979951216818"), Q(".3104185332488143611920")
    q, x = as_interval(a), as_interval(b)
    val, gq, gx, *_ = branch(q, x, terms(q, x), 6)
    radius = Q("1e-20")
    assert gq.magnitude()+gx.magnitude() < radius*B
    val.inside(".217507622585885422730", ".217507622585885422732")
    assert Q(val.hi, B)+radius**2/2 < Q(".217507622585885422732")
    q, x = hull(a-radius, a+radius), hull(b-radius, b+radius)
    rows = terms(q, x)
    assert residual(rows, 5).lo > 0 and residual(rows, 6).hi < 0
    print("group 6 strictly partial, coordinate radius 1e-20")
    print("0.217507622585885422730 < C < 0.217507622585885422732")
    _, _, _, qq, _, _ = branch(q, x, rows, 6)
    # ln(2q) by alternating upper and lower sums at y=2q-1.
    y = 2*q-1
    assert 0 < y.lo < y.hi < B
    power, partial = as_interval(1), as_interval(0)
    for i in range(1, 42):
        power *= y
        partial += power*Q((-1)**(i+1), i)
        if i == 40:
            lo = partial.lo
    rate = (2*q).inv()-1+I(lo, partial.hi)
    correction = -rate*q*q*qq*Q(1, 2)
    correction.inside(".0024194297118996745", ".0024194297118996747")
    print("0.0024194297118996745 < K < 0.0024194297118996747")


def finite_checks():
    # Illustrations at rounded cutoffs, separate from the proof certificate.
    from math import log, pi
    from verify_large_pool import local

    a, b = .5652701122979951, .31041853324881436
    optimum, kappa = .21750762258588542, .0024194297118996746

    def rate(q):
        return 1/(2*q)-1+log(2*q)

    j = rate(a)
    offset = .5*log(j/(2*pi))-log((1-a)*b)
    for t in (100, 1000, 10000, 100000):
        m = round((t-.5*log(t)+offset)/j)

        def log_ratio(q):
            weight = z = 1.
            for i in range(160):
                weight *= q*(1-i/m)
                z += weight
            return t-m*rate(q)-.5*log(2*pi*m)-1/(12*m)+log(z/b)

        lo, hi = a-.1/t, a+.1/t
        assert log_ratio(lo) > 0 > log_ratio(hi)
        for _ in range(60):
            mid = (lo+hi)/2
            if log_ratio(mid) > 0:
                lo = mid
            else:
                hi = mid
        gain = local(mid, b, m)
        residual = (gain-optimum-kappa/t)*t*t-kappa*log(t)/2
        assert abs(residual) < .1
        print("log multiplier", t, "rounded cutoff", m,
              "scaled residual", format(residual, ".4f"))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    curvature()
    stationary()
    cover()
    finite_checks()

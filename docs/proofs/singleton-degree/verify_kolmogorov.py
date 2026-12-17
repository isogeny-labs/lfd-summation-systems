"""Directed checks for kolmogorov.md. Python 3.10+ with assertions."""
from fractions import Fraction as Q
from math import gcd

from verify_comparison import sqrt_interval
from verify_constants import jet
from verify_density import PRICES
from verify_corners import PAIRS
from verify_maximizer import B, as_interval as iv, hull
from verify_minima import box
from verify_switches import atan_inv, small_log


# b, price at smaller rate, price at larger rate, numerator, denominator,
# q, s and vertical peak coordinates x, y at the rational direction.
DATA = [
    (2, 6, 7, 48298088356240609327, 67368452059148156159,
     "0.5546344035170644852318077531663749871456882781971383011416192345167",
     "0.5778158602859598521491297980291299103933370025934181446948298682748",
     "0.3101783833171446448524182788434040405432082203930625030220178249716",
     "0.3072613768475881398159696065216685374441115519593091390118345078746"),
    (4, 5, 8, 19238482281194539162635, 37479081758572687767172,
     "0.5429002769787717603517246548903194794898727134261788534257852404435",
     "0.586969856202887006976531111145151730753141467563419003327667367336",
     "0.3162055524484012995040299169585028116731742503599617900693416839791",
     "0.3054972713542018519967744624512677408738707588083527563521709155946"),
]

PI = 16*atan_inv(5)-4*atan_inv(239)
TOL = hull("-1e-65", "1e-65")
TESTS = (Q(".00015"), Q(".00079"))


def log(v):
    z = (v-1)*(v+1).inv()
    assert 10*z.magnitude() < B
    power = z
    result = TOL
    for i in range(35):
        result += power*Q(2, 2*i+1)
        power *= z*z
    return result


def rate(q):
    return 1-2*q+2*q*log(2*q)


def value(q, x, h):
    """Tighter truncation for the value at a fixed vertical probe."""
    x.inside(".30", ".32")
    q.inside(".54", ".59")
    assert 5 <= h <= 8
    term = iv(1)
    exp = term+TOL
    for i in range(1, 25):
        term *= -x*Q(1, 256*i)
        exp += term
    power = iv(1)
    for _ in range(8):
        power *= q.inv()
    total = TOL
    for k in range(-8, 10):
        if k > -h:
            total += power*(Q(2)**k-Q(2)**(-h))*(exp-int(k < 0))
        power *= q
        exp *= exp
    return total*x*(1-q)


def stationary(b, p, D, u, v):
    """Sign test in the smaller horizontal coordinate."""
    assert gcd(p, D) == 1 and 10**19 < D < 10**23
    eps = Q("1e-57")
    for sign in (-1, 1):
        q = iv(u+sign*eps)
        center = v+sign*eps*b*p/D
        tiny = Q("1e-60")
        assert rate(iv(center-tiny)).hi < (b*rate(q)).lo
        assert rate(iv(center+tiny)).lo > (b*rate(q)).hi
        s = box(center, tiny)
        assert (sign*(D*log(2*q)-p*log(2*s))).lo > 0
    return box(u, eps), box(v, 4*eps)


def height(q, x, h):
    probe = iv(x)
    slope = jet(q, probe, h)[2]
    assert slope.magnitude() < B*Q("1e-32")
    return value(q, probe, h)+hull(0, "1e-64")


def direction(b, q, s):
    l, r = log(2*q), log(2*s)
    R = l*r.inv()
    derivative = (q.inv()-R*b*R*s.inv())*r.inv()
    derivative.inside(".15", ".30")
    # Larger rate is the first level, with phase derivative 1/r.
    u = b**(8 if b == 2 else 5)*rate(q)
    u.inside(1, b)
    diff = (rate(q)*(2*q*l*l).inv()-rate(s)*(2*s*r*r).inv())*(u*r).inv()
    assert diff.lo > 0
    return 2*(u*small_log(iv(2))*(b//2)
              *PI*PI*R*sqrt_interval(diff)).inv()


def exclude(q, h, sign, b):
    # All other prices are low on the indicated outer half-strip.
    cap = ".21738" if b == 2 else ".21713"
    probes = [".316", ".310", ".307", ".3055", ".3046", ".3041", ".3039", ".3037"]
    for j, probe in zip(PRICES, probes, strict=True):
        if j == h:
            continue
        v, fq, fx, *_ = jet(q, iv(probe), j)
        assert (sign*fq).lo > 0
        assert (v+fx*fx).hi < Q(cap)*B


def geometry(b, h, j, p, D, u, v, x, y):
    q, s = stationary(b, p, D, u, v)
    low, high = height(q, x, h), height(s, y, j)
    gap = (high-low)*D*D
    if b == 2:
        gap.inside(".0005177350", ".0005177351")
    else:
        gap.inside("-.0011157873", "-.0011157871")
    for z in (low, high):
        z.inside(".217388" if b == 2 else ".217135", ".2174")
    # Bounds on the whole neighborhood containing any joint exceedance.
    qwide, swide = box(u, Q("1e-12")), box(v, Q("1e-12"))
    # Compare the crossing of the two maxima from Corners with this box.
    _, _, _, _, q0, s0, *_ = next(row for row in PAIRS if row[1:4] == (b, h, j))
    assert abs(Q(q0)-u)+Q("1e-15") < Q("1e-12")
    assert abs(Q(s0)-v)+Q("1e-13") < Q("1e-12")
    for r, price, point, sign in [(qwide, h, x, 1), (swide, j, y, -1)]:
        r.inside(".54290" if b == 2 else ".535", ".58696" if b == 2 else ".595")
        f, fq, fx, *_ = jet(r, iv(point), price)
        assert fx.magnitude() < Q("1e-9")*B
        assert f.hi < min(low.lo, high.lo)+Q("1e-10")*B
        (sign*jet(r, box(point, Q("1e-6")), price)[1]).inside(".018", ".04")
    exclude(qwide, h, 1, b)
    exclude(swide, j, -1, b)
    W = direction(b, qwide, swide)
    W.inside(".53", "1.60")
    assert W.hi*100 < 101*W.lo
    for coord, price, point, sign, loss in [
            (qwide, h, x, 1, max(0, -gap.lo)),
            (swide, j, y, -1, max(0, gap.hi))]:
        fq = sign*jet(coord, iv(point), price)[1]
        fq.inside(".018", ".04")
        assert loss+B*max(TESTS)+B*D*D*Q("1e-64") < fq.lo*Q(".08")
    assert (b*log(2*qwide)*log(2*swide).inv()).lo > B
    assert 4*small_log(iv("1.07")).lo > small_log(iv("1.19")).hi
    assert small_log(iv("1.19")).hi < 3*small_log(iv("1.07")).lo
    return q, s, gap


def arc(q, h, x, ratio, loss):
    # At the retained scale, loss is D^2 times the peak-to-threshold gap.
    X = box(x, Q("1e-9"))
    fxx = jet(q, X, h)[5]
    loss.inside(".0001", ".002")
    # Each half-length in the phase coordinate times the absolute frequency.
    half = ratio*sqrt_interval(2*loss*(-fxx).inv())*(X*log(2*q)).inv()
    half.inside(0, 2)
    assert half.hi-half.lo < Q("1e-6")*B
    return 2*half


def lengths(b, h, j, p, D, u, v, x, y):
    q, s, gap = geometry(b, h, j, p, D, u, v, x, y)
    out = []
    for test in TESTS:
        low = iv(test) if b == 2 else test-gap
        high = test+gap if b == 2 else iv(test)
        # The first frequency is D at the larger rate.
        out.append((arc(s, j, y, iv(1), high), arc(q, h, x, iv(Q(p, D)), low)))
    return out


def sine(t):
    # sin(pi*t), reducing by the nearest integer to the left endpoint.
    n = (2*t.lo+B)//(2*B)
    x = (t-n)*PI
    assert x.magnitude() < 2*B
    term = x
    result = x
    for k in range(1, 12):
        term *= -x*x*Q(1, 2*k*(2*k+1))
        result += term
    return (-1)**n*result+hull("-1e-17", "1e-17")


N = 1024
L = 24


def harmonic_test(arcs, cosines):
    coeff = [[sine(k*a)*sine(k*c)*sqrt_interval(iv(k**5)).inv()
              for k in range(1, L+1)] for a, c in arcs]
    least = B
    for i in range(N):
        best = 0
        for row in coeff:
            value = sum(x*cosines[k*i % N] for k, x in enumerate(row, 1))
            best = max(best, value.lo, -value.hi)
        least = min(best, least)
    assert least > Q(".06")*B
    print("24 harmonics, 1024 grid points, minimum of maxima above 0.06")
    # The true center shift in cycles is below 1e-6 for both arcs together.
    shift = Q(1, 2*N)+Q("1e-6")
    err = 6*PI*shift+2*sqrt_interval(iv(L**3)).inv()*Q(1, 3)
    assert err.hi < Q(".02")*B
    eta = iv(".025")
    rivals = (2*eta*Q(5, 3)+4)*eta*sqrt_interval(eta)*Q("1.01")
    assert rivals.hi < Q(".017")*B


def verify():
    assert Q(".53")*(Q(".04")-Q(".017")) > Q(".01")
    cosines = [sine(iv(Q(2*i, N)+Q(3, 4))) for i in range(N)]
    for b, h, j, p, D, *centers in DATA:
        arcs = lengths(b, h, j, p, D, *map(Q, centers))
        print("ratio", b, "mode", D, -p)
        harmonic_test(arcs, cosines)
        print("normalized retained maximum above 0.04, competing sum below 0.017")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()

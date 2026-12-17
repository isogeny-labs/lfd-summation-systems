"""Outward-rounded certificates for microscopic-edge.md, Python 3.10+."""
from fractions import Fraction as F
from math import isqrt

from verify_distribution import upper_constant
from verify_maximizer import B as SCALE, I, TAIL, as_interval, branch, hull, terms
from verify_switches import atan_inv, coefficients, small_log


def root(t):
    assert t.lo > 0
    return I(isqrt(SCALE*t.lo), isqrt(SCALE*t.hi)+1)


def report(label, val, places=11):
    unit = 10**places
    lo, hi = val.lo*unit//SCALE-1, -(-val.hi*unit//SCALE)+1
    assert hi-lo <= 4
    val.inside(F(lo, unit), F(hi, unit))

    def decimal(n):
        return ("-" if n < 0 else "")+f"{abs(n)//unit}.{abs(n)%unit:0{places}d}"

    print(decimal(lo), "<", label, "<", decimal(hi))


def constants():
    a, b, err = F(".5652701122979951216818"), F(".3104185332488143611920"), F("1e-20")
    q, x = hull(a-err, a+err), hull(b-err, b+err)
    rows = terms(q, x)
    _, _, _, qq, qx, xx = branch(q, x, rows, 6)
    c = -xx
    det = qq*xx-qx*qx
    kappa = det*(8*c).inv()

    # Differentiate the limiting price directly at the stationary point.
    qqq = qqx = TAIL
    for i, (t, e, power) in rows.items():
        if i <= -6:
            continue
        v = e-int(i < 0)
        weight = power*i*(i-1)*q.inv()*q.inv()
        d2 = weight*(1-q)-2*power*i*q.inv()
        d3 = weight*((i-2)*q.inv()*(1-q)-3)
        qqq += d3*(t-F(1, 64))*x*v
        qqx += d2*(t-F(1, 64))*(v-t*x*e)

    h = -q*qq*F(1, 4)
    gq = -(qq+q*(qqq+2*qq*(1-q).inv()))*F(1, 4)
    gx = -q*(qqx+2*qx*(1-q).inv())*F(1, 4)
    rq = (c*gq+qx*gx)*det.inv()
    rx = (qx*gq-qq*gx)*det.inv()
    _, _, _, _, _, H, W, _ = coefficients()
    assert (2*q*h-H).lo <= 0 <= (2*q*h-H).hi
    sigma = 2*rq
    D = W*(4*q*q).inv()+(gq*rq+gx*rx)*F(1, 2)
    h.inside(".29606", ".29607")
    sigma.inside("1.38855", "1.38856")
    D.inside("-1.27369", "-1.27368")
    kappa.inside(".26186", ".26187")
    c.inside("1.82082", "1.82083")
    for name, value in [("h*", h), ("sigma", sigma), ("r_x", rx),
                        ("D", D), ("kappa", kappa), ("c", c), ("Q_qx", -qx)]:
        report(name, value)

    pi = 16*atan_inv(5)-4*atan_inv(239)
    for b, B in [(2, 128), (4, 256)]:
        u = B*(1-2*q+2*q*small_log(2*q))
        u.inside(1, b)
        logb = (1 if b == 2 else 2)*small_log(as_interval(2))
        prefactor = 2*root(2*c.inv())*(B*x*u*logb).inv()
        slope = prefactor*pi*B**2*(2*root(kappa)).inv()
        difference = slope-upper_constant(b)
        assert difference.lo <= 0 <= difference.hi
        print("ratio", b)
        report("u*", u)
        report("prefactor", prefactor)
        report("slope", slope, 9)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    constants()

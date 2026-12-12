"""Integer enclosures and numerical switch checks for switches.md, Python 3.10+."""
from fractions import Fraction as F
from verify_maximizer import (B as SCALE, TAIL, as_interval, branch,
                               hull, terms)


def atan_inv(n):
    def term(k):
        return F((-1)**k, (2*k+1)*n**(2*k+1))

    s = sum(term(k) for k in range(40))
    return hull(s, s+term(40))


def small_log(v):
    # ln(v) = 2 atanh((v-1)/(v+1)).
    z = (v-1)*(v+1).inv()
    assert 100*z.magnitude() < 34*SCALE
    power, result = z, as_interval(0)
    for i in range(50):
        result += power*F(2, 2*i+1)
        power *= z*z
    return result+hull("-1e-44", "1e-44")


def coefficients():
    a, b, eps = F(".5652701122979951216818"), F(".3104185332488143611920"), F("1e-20")
    q, x = hull(a-eps, a+eps), hull(b-eps, b+eps)
    rows = terms(q, x)
    G, Gq, Gx, Gqq, Gqx, Gxx = branch(q, x, rows, 6)
    aa, ab, bb = -Gqq, -Gqx, -Gxx
    n1 = n1q = n1x = n2 = TAIL
    for i, (t, e, power) in rows.items():
        if i < -5:
            continue
        v = e-int(i < 0)
        f = (t-F(1, 64))*x*v
        fx = (t-F(1, 64))*(v-x*t*e)
        first = -i*(i-1)//2
        second = (first**2-i*(i-1)*(2*i-1)//6)//2
        n1 += power*first*f
        n1q += power*i*q.inv()*first*f
        n1x += power*first*fx
        n2 += power*second*f
    Z = (1-q).inv()
    Z1 = -q*q*Z*Z*Z
    Z1q = -2*q*Z*Z*Z+3*Z1*Z
    Z2 = q*q*q*Z*Z*Z*Z*(2+3*q*Z)
    H = (n1-G*Z1)*(1-q)
    Hq = (n1q-Gq*Z1-G*Z1q-H*Z*Z)*(1-q)
    Hx = (n1x-Gx*Z1)*(1-q)
    W = (n2-G*Z2-H*Z1)*(1-q)

    pi = 16*atan_inv(5)-4*atan_inv(239)
    log2 = small_log(as_interval(2))
    j = (2*q).inv()-1+small_log(2*q)
    jp = (2*q-1)*(2*q*q).inv()
    delta = ((small_log(1024*j*(2*pi).inv())-10*log2)*F(1, 2)
             +small_log(Z*F(1, 2))+3*log2-small_log(4*x))
    c = j*j*jp.inv()
    gq, gx = H*jp+j*Hq, j*Hx
    schur = aa-ab*ab*bb.inv()
    u = (gq-ab*gx*bb.inv())*schur.inv()
    v = (gx-ab*u)*bb.inv()
    B = j*j*W-j*H*delta+(gq*u+gx*v)*F(1, 2)
    D = schur*c*c*F(1, 2)
    eta = -u*c.inv()
    return B, D, eta, delta, j, H, W, v


def enclose():
    B, D, eta, *_ = coefficients()
    for name, val, lo, hi in [
        ("B", B, ".004927961417206026", ".004927961417206027"),
        ("D", D, ".00000006853599317649", ".00000006853599317650"),
        ("eta", eta, "-157.756247003084", "-157.756247003083"),
    ]:
        val.inside(lo, hi)
        print(lo, "<", name, "<", hi)


def comparison():
    # This section illustrates the formulas. It is independent of enclose().
    from decimal import Decimal as R, localcontext

    with localcontext() as ctx:
        ctx.prec = 66
        q0 = R(".5652701122979951216818001096743626412564229283723577468")
        x0 = R(".310418533248814361192048529983133769147896370762311521")
        pi = R("3.141592653589793238462643383279502884197169399375105820974944592")
        C = R(".2175076225858854227310878627689678763427847733093798086")
        K = R(".002419429711899674564785744827411273197840010488357338068")
        B, D, eta = [R(v.lo+v.hi)/(2*SCALE) for v in coefficients()[:3]]

        def rate(q):
            return 1/(2*q)-1+(2*q).ln()

        j = rate(q0)
        delta = (j/(2*pi)).ln()/2-((1-q0)*x0).ln()

        def solve(m, t):
            # Backward Poisson ratios and normalization, then optimize x.
            def weights(q):
                p = [R(1)]
                for i in range(300):
                    p.append(p[-1]*q*(m-i)/m)
                return p, sum(p), sum(i*v for i, v in enumerate(p))/q

            q, x = q0, x0
            logfactor = (2*pi*m).ln()/2+R(1)/(12*m)-R(1)/(360*m**3)
            for _ in range(9):
                for _ in range(7):
                    w, z, dz = weights(q)
                    err = t-m*rate(q)-logfactor+z.ln()-x.ln()
                    E = m*(2*q-1)/(2*q*q)-dz/z
                    q += err/E
                assert abs(err) < R("1e-47")
                p = {i: w[i] for i in range(10)}
                for l in range(1, 7):
                    p[-l] = p[1-l]*m/(q*(m+l))
                n = nq = nx = R(0)
                left = R(0)
                for i in range(9, -7, -1):
                    u = R(2)**i
                    e = (-u*x).exp()
                    v = e-int(i < 0)
                    left += p[i]*v
                    if i == -5:
                        assert left > 0
                    if i == -6:
                        assert left < 0
                    f = (u-R(1)/64)*p[i]
                    n += f*x*v
                    nq += f*x*v*i/q
                    nx += f*(v-u*x*e)
                gain = n/z
                gq = (nq-gain*dz)/z
                slope = gq/E
                grad = nx/z-slope/x
                x += grad/R("1.820823")
            assert abs(grad) < R("1e-30")
            return t*t*(gain-C-K/t)-K*t.ln()/2, slope

        for m in (10**7, 10**10, 10**13):
            errors, ratios = [], []
            for phase in (R(".25"), R(".5"), R(".75")):
                t = (m+phase-eta)*j-delta
                for _ in range(12):
                    t = (m+phase-eta)*j-delta+t.ln()/2
                left, dl = solve(m, t)
                right, dr = solve(m+1, t)
                errors.extend((abs(left-B+D*phase**2), abs(right-B+D*(1-phase)**2)))
                ratios.append(t*t*(dr-dl)*j/(2*D))
                if phase != R(".5"):
                    assert (right > left) == (phase > R(".5"))
            print("cutoff", m, "max residual error", format(max(errors), ".4E"),
                  "max relative slope error", format(max(abs(z-1) for z in ratios), ".4E"))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    enclose()
    comparison()

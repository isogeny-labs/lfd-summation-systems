"""Build approximate full ties and certify them with rational interval arithmetic.

Run from the proof directory. Pass --csv PATH to save the normalized data.
Only the interval pass and the inequalities in uniform-ties.md certify accuracy.
"""
from argparse import ArgumentParser
import csv
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from verify_nested_ties import Box

if not __debug__:
    raise RuntimeError("Enable assertions")

L, R = -Q(27, 64), Q(81, 64)
DEPTH = 12


def bound(interval):
    return max(abs(interval.lo), abs(interval.hi))


def coefficients(weights, a, num):
    s = [num(0)] + [num(1)/(w*w) for w in weights]
    q = [num(0)] + [-a[i-1]/(num(3)/2-4*s[i]*a[i]/3)
                    for i in range(1, len(a))]
    t = [4*h*b/3 for h, b in zip(s, q)]
    return s, q, t


def regular(i, v, s, t, num, depth=DEPTH):
    """U(v)/v^2, U'(v)/v and U''(v), with removable limits at zero."""
    one = num(1)
    if i == 0:
        return one/2, one, one
    if depth == 0:
        if num is D:
            return one/2, one, one
        # Use the enclosure (1) on the entire discarded history.
        assert bound(v) <= Q(9, 4)
        c = Box(1-Q(1, 4096), 1+Q(1, 4096))
        return c/2, c, c
    h = t[i]
    w = (one-16*s[i]*v/9).sqrt()
    a, b, c = regular(i-1, h*h*v, s, t, num, depth-1)
    return (h*a+4*(w+one/2)/(3*(one+w)*(one+w)),
            h*b+2*one/(one+w), h*c+one/w)


def evaluate(i, v, a, s, t, num, negative):
    energy, grad, curvature = regular(i, v, s, t, num)
    value = a[i]*v-v*v*energy
    slope = a[i]-v*grad
    if negative:
        return value, slope, -curvature
    r = v.sqrt()
    return value+v*r, slope+3*r/2, -curvature+num(3)/(4*r)


def gaps(values, q, s, t):
    result = [values[i-1]+s[i]*q[i]*q[i]*q[i]-t[i]*t[i]*t[i]*values[i]
              for i in range(1, len(t))]
    return result+[(values[-2]-values[-1])*16/27]


def centers(k):
    return [Q(1)]*k + [R, L]


def propose(weights):
    k = len(weights)
    a = [-D(1)/2]*k + [-D(27)/64]
    points = [D(c.numerator)/c.denominator for c in centers(k)]
    for step in range(13):
        s, q, t = coefficients(weights, a, D)
        values = []
        for j, v in enumerate(points):
            args = (a, s, t, D, j > k)
            for _ in range(4):
                _, slope, curvature = evaluate(min(j, k), v, *args)
                v -= slope/curvature
            points[j] = v
            values.append(evaluate(min(j, k), v, *args)[0])
        if step < 12:
            a = [x-y for x, y in zip(a, gaps(values, q, s, t))]
    return a, points


def certify(weights, approx, points):
    k = len(weights)
    assert min(weights) >= 128 and len(approx) == k+1 and len(points) == k+2
    a = [Box(Q(x)) for x in approx]
    for i, x in enumerate(a):
        assert bound(x-(L if i == k else -Q(1, 2))) <= Q(1, 512)
    s, q, t = coefficients(weights, a, Box)
    values = []
    for j, (candidate, center) in enumerate(zip(points, centers(k))):
        v = Box(Q(candidate))
        assert bound(v-center) < Q(1, 64)
        value, slope, _ = evaluate(min(j, k), v, a, s, t, Box, j > k)
        error = bound(slope)
        assert 5*error < Q(1, 2**124)
        # Integrate to the bracketed critical point. The derivative decreases.
        values.append(value+Box(0, 5*error*error))
    residual = max(map(bound, gaps(values, q, s, t)))
    delta = Q(32, 31)*residual
    assert delta < Q(1, 2**120)
    point_error = 6*delta+Q(1, 2**124)
    assert point_error < Q(1, 2**117)
    return delta


def run(weights, writer):
    with localcontext() as context:
        context.prec = 74
        a, points = propose(weights)
        certify(weights, a, points)
        if writer:
            for i, slope in enumerate(a):
                writer.writerow([len(weights), i, weights[i-1] if i else "",
                                 str(slope), str(points[i]),
                                 str(points[-1]) if i == len(weights) else ""])
        print("contacts", len(weights), "weight range", min(weights), max(weights),
              "slope error < 2^-120, position error < 2^-117")
        print("first and last slope", format(a[0], ".20f"), format(a[-1], ".20f"))


def constants():
    e, q = Q(1, 16384), Q(3, 8)
    t, v = e/2, Q(13, 10)
    assert 26*e < Q(1, 512)
    assert (1-4*e)**3 > Q(4, 9)  # 2/(1-4e)^(3/2) < 3
    assert (1-4*e-Q(1, 5))**2 > Q(9, 16)/Q(63, 64)
    assert Q(1, 512)+4*e*v < Q(1, 320)
    assert Q(1, 64)+12*e+2*(6*e*q*q+45*t*t*e+2*t**3) < Q(1, 32)
    assert 9+2*(q**3+3*e*q*q+15*t*t+9*t**3) < 11
    assert Q(16, 27)*(Q(2, 64)+24*e) < Q(1, 32)
    assert Q(16, 27)*18 < 11
    assert 11*e + Q(1, 32*512) < Q(1, 512)
    assert 5*(1+13*e*v) < 6 and 5*9*v < 60
    print("uniform contraction and bracket inequalities passed")


def main(writer=None):
    constants()
    if writer:
        writer.writerow(["k", "i", "W_i", "A_i", "v_i", "l"])
    run([128], writer)
    run([128, 2**32], writer)
    run([128]*16, writer)
    run([2**(7+(17*i) % 58) for i in range(128)], writer)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--csv")
    option = parser.parse_args()
    if option.csv:
        with open(option.csv, "w", newline="", encoding="utf-8") as stream:
            main(csv.writer(stream))
    else:
        main()

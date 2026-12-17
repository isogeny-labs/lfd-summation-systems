"""Directed enclosures for density.md. Python 3.10+."""
from fractions import Fraction as Q

from verify_large_pool import S, upper
from verify_maximizer import B, as_interval, branch, hull, residual, terms
from verify_minima import box


def exterior():
    todo = [(0, S, S*2 >> i, S*4 >> i) for i in range(17)]
    tested = 0
    while todo:
        a, b, c, d = todo.pop()
        tested += 1
        if (535*S < 1000*a and 1000*b < 595*S and
                278*S < 1000*c and 1000*d < 345*S):
            continue
        if 1000000*upper(a, b, c, d) < 216880*S:
            continue
        mid, half = (a+b)//2, (c+d)//2
        assert a < mid < b and c < half < d, (a/S,c/S)
        for q1, q2 in [(a, mid), (mid, b)]:
            for x1, x2 in [(c, half), (half, d)]:
                todo.append((q1, q2, x1, x2))
    print("exterior boxes", tested)


PRICES = range(5, 13)
A = Q(".21688")


def rows_at(q, x):
    rows = terms(q, x)
    low = terms(q, x*Q(1, 16))
    inv = q.inv()
    for j in range(9, 13):
        t, e, p = low[4-j]
        rows[-j] = (t*Q(1, 16), e, p*inv*inv*inv*inv)
    return rows


def curvature():
    rows = rows_at(hull(".535", ".595"), hull(".278", ".345"))
    assert residual(rows, 3).lo > 0
    assert residual(rows, 12).hi < 0
    tested = 0
    for i in range(535, 595, 5):
        for j in range(278, 345, 5):
            q = hull(Q(i, 1000), Q(i+5, 1000))
            x = hull(Q(j, 1000), Q(min(j+5, 345), 1000))
            rows = rows_at(q, x)
            for h in range(4, 13):
                _, _, _, a, b, d = branch(q, x, rows, h)
                assert 2*(max(a.hi, d.hi)+b.magnitude()) < -B, (i, j, h, (max(a.hi, d.hi)+b.magnitude())/B)
                tested += 1
    print("Hessian tests", tested)


def stationary():
    q, x = as_interval(".54724926"), as_interval(".32782828")
    v, a, b, *_ = branch(q, x, rows_at(q, x), 4)
    assert B*v.hi+a.magnitude()**2+b.magnitude()**2 < A*B**2
    centers = {
        5: (".55875328", ".31639858"),
        7: (".56899938", ".30723094"),
        8: (".57112970", ".30552464"),
        9: (".57233739", ".30461371"),
        10: (".57301501", ".30413018"),
        11: (".57339095", ".30387526"),
        12: (".57359721", ".30374179"),
    }
    eps = Q("1e-5")
    for h, (u, w) in centers.items():
        q, x = as_interval(u), as_interval(w)
        _, a, b, *_ = branch(q, x, rows_at(q, x), h)
        assert 2*(a.magnitude()+b.magnitude()) < eps*B
        rows = rows_at(box(Q(u), eps), box(Q(w), eps))
        if h == 5:
            assert residual(rows, h).lo > 0
        else:
            assert residual(rows, h-1).hi < 0
    print("price 4 excluded, seven stationary boxes inactive")


def vertical():
    assert Q("1.07")*Q(".298") > Q(".318")
    checks = 0
    for i in range(535, 595, 5):
        center, radius = Q(2*i+5, 2000), Q(1, 400)
        q, qc = box(center, radius), as_interval(center)
        for sign, y in [(1, ".298"), (-1, ".318")]:
            x = as_interval(y)
            rows, central = rows_at(q, x), rows_at(qc, x)
            for h in PRICES:
                slope = sign*branch(qc, x, central, h)[2]
                mixed = branch(q, x, rows, h)[4]
                assert slope.lo > radius*mixed.magnitude(), (h, i, y)
                checks += 1
    print("vertical derivative tests", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    stationary()
    vertical()
    curvature()
    exterior()

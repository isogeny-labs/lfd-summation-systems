"""Directed bounds for regularity.md, Python 3.10+."""
from fractions import Fraction as Q

from verify_maximizer import B, as_interval, branch, terms


def single_hit():
    assert Q(".326") < Q("1.106")*Q(".296")
    for j, a in enumerate([".55875", ".56527", ".56900", ".57113"], 5):
        q = as_interval(a)
        for y, sign in [(".296", 1), (".326", -1)]:
            x = as_interval(y)
            v, vq, vx, *_ = branch(q, x, terms(q, x), j)
            assert (sign*vx).lo > 0
            assert 2*B*v.hi+vq.magnitude()**2 < 2*Q(".217388")*B**2
    print("single grid hit certified by eight tangent bounds")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    single_hit()

"""Rational checks for finite-excess.md, Python 3.10+."""
from fractions import Fraction as F
from itertools import product


def powers():
    # a = 1/p >= 54. The two strict margins increase on this ray.
    def margins(a):
        return 1-F(3)/(a-1), (a-1)*(a-2)-a

    endpoint = margins(54)
    assert endpoint == (F(50, 53), 2702)
    print("endpoint margins", *endpoint)
    for a in (F(54), F(109, 2), F(100), F(301, 2), F(1000)):
        p = 1/a
        e, t = margins(a)
        assert e == 1-3*p/(1-p) and e >= endpoint[0]
        assert t == -(a-1)*(2-a)-a and t >= endpoint[1]
        # K/H factors: two explicit powers and the first geometric term.
        assert 2+(1-2*p)/p == a
        assert (-1+2*p)/p-2 == -a
        assert a*(1-p) == a-1
    print("exponent examples", 5)


def periodic():
    # Union lengths on an interval under shifts of a 1/d-periodic cover.
    count = positive = 0
    for d, offset, phase in product((2, 3, 4, 7, 13), range(11), range(13)):
        length = F(1, d**54)
        eps = F(1, 1000)
        start = F(phase, 13*d) + (offset-5)*length/8
        centers = [(F(phase, 13*d)+length*j/8) % F(1, d) for j in range(4)]
        arcs = []
        for center, weight in zip(centers, (1, 2, 3, 4)):
            radius = eps*length*weight/20
            for k in range(-1, 3):
                x = center+F(k, d)
                left = max(start, x-radius)
                right = min(start+length, x+radius)
                if left < right:
                    arcs.append((left, right))
        # The sum before merging also bounds the loss from above.
        loss = sum((v-u for u, v in arcs), F(0))
        assert loss <= 2*eps*length
        positive += loss > 0
        count += 1
    assert 0 < positive < count
    print("periodic examples", count, "positive", positive)


def packing():
    eps = F(1, 1000)
    assert 2*eps+eps < F(1, 100)
    assert F(99, 100)-F(3, 100) == F(96, 100)
    assert F(1, 2)/3 == F(1, 6)
    print("retained fraction at least", 1-3*eps)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    powers()
    periodic()
    packing()

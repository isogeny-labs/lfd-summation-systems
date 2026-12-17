"""Exact algebra and grid checks for exceptional-translations.md."""
from fractions import Fraction as F
from math import gcd


def exponents():
    count = 0
    for tau in (F(1, 54), F(1, 100), F(1, 1000)):
        assert 2*tau < 1
        for mu in (2, 1/tau, 2/tau, 5/tau, None):
            inv = F(1, mu) if mu else 0
            g = max(F(0), tau-inv)
            for beta in (0, g/2, g):
                p = tau-beta
                if beta:
                    assert p >= inv
                for theta in ((p+F(1, 2))/2, p+F(1, 100)):
                    assert p < theta < F(1, 2)
                    assert -(1-2*p)*theta + p*(1-2*theta) == p-theta < 0
                    count += 1
    print("covering exponent examples", count)


def grid():
    count = 0
    for d in range(1, 19):
        for m in range(d+1):
            if gcd(m, d) != 1:
                continue
            eta, action = F(2, 7), F(-5, 13)
            shift = F(m, d)*eta-action
            for j in range(-2, 2*d+1):
                xi = shift + F(j, 2*d) + F(j % 3, 7*d)
                phase = d*(action+xi)-m*eta
                signed = (phase+F(1, 2)) % 1 - F(1, 2)
                distance = min(abs((xi-shift-F(k, d)+F(1, 2)) % 1-F(1, 2))
                               for k in range(d))
                assert distance == abs(signed)/d
                count += 1
    print("signed distance examples", count)


def critical():
    # Synthetic local continued fraction steps at tau = 1/54.
    for j in (2, 3, 7, 11):
        q, previous = 6*j, 6*j-1
        for factor in (F(1, j), F(1), F(j)):
            a = q**52*factor
            assert a.denominator == 1
            nxt = a*q+previous
            assert nxt/q**53 == factor+F(previous, q**53)
            # The 54th power of q * E^(1/54) is q^54 E.
            assert q**53/(nxt+q) < 1/factor
            assert 1/(factor+F(2, q**52)) < q**53/(nxt+q) < q**53/nxt < 1/factor
    print("critical local examples", 12)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exponents()
    grid()
    critical()

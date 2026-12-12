"""Prefix certificates for arbitrary tails of an infinite tied objective."""
from argparse import ArgumentParser
import csv
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q

from verify_uniform_ties import certify, propose

if not __debug__:
    raise RuntimeError("Enable assertions")

N, LAST = 48, 20


def power(bits):
    return Q(1, 2**bits)


def scientific(value):
    assert value > 0
    text = format(D(value.numerator)/D(value.denominator), ".44E")
    assert abs(Q(text)/value-1) < power(140)
    return text


def check(label, weights, writer):
    assert len(weights) == N
    with localcontext() as context:
        context.prec = 74
        a, points = propose(weights)
        residual_bound = certify(weights, a, points)
        product = Q(1)
        for i in range(LAST+1):
            d = power(8+5*(N-1-i))
            slope_error = residual_bound+d
            pos_error = 6*slope_error + power(124)
            assert slope_error < power(119)
            assert pos_error < power(116)
            # Both the proposed and exact normalized positions exceed 1/2.
            assert Q(points[i]) > Q(1, 2)
            # 2^-139 covers the conversion of a positive rational to text.
            assert 6*i*slope_error+2*pos_error+power(139) < power(112)
            contact = ""
            if i:
                s = Q(1, weights[i-1]**2)
                q = -Q(a[i-1])/(Q(3, 2)-4*s*Q(a[i])/3)
                contact = scientific(product**2*s*q**2)
                product *= 4*s*q/3
            value = scientific(product**2*Q(points[i]))
            if writer:
                writer.writerow([label, i, weights[i-1] if i else "",
                                 str(a[i]), str(points[i]), scientific(product),
                                 contact, value])
        print(label, "slope", format(a[0], ".20f"),
              "position at stage", LAST, format(D(value), ".12E"))


def main(writer=None):
    if writer:
        writer.writerow(["sequence", "i", "W_i", "A_i", "v_i", "P_i", "b_i", "y_i"])
    check("constant", [128]*N, writer)
    check("alternating", [128, 2**32]*(N//2), writer)
    check("growing", [2**(7+i) for i in range(1, N+1)], writer)
    assert power(8+5*(N-1-LAST)) == power(143)
    print("prefix certificates", 3*(LAST+1), "finite contacts per vector", N)
    print("absolute errors A < 2^-119, v < 2^-116")
    print("absolute log errors P, b, y < 2^-112")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--csv")
    option = parser.parse_args()
    if option.csv:
        with open(option.csv, "w", newline="", encoding="utf-8") as stream:
            main(csv.writer(stream))
    else:
        main()

"""Check one first-axis value using an exact seven-bit product."""
from fractions import Fraction as Q
import sys

from check_queue_products import J, require, word


def check(path):
    with open(path, encoding="ascii") as stream:
        matrix = [list(map(int, line.split())) for line in stream]
    require(len(matrix) == 12 and all(len(r) == 12 for r in matrix))
    require(max(abs(x) for r in matrix for x in r) <= 4*2**58)
    product = word((0,)*7)
    weight = product[0][0]
    require(weight > 0)
    center = sum(J[i]*matrix[i][j]*product[j][i]
                 for i in range(12) for j in range(12))
    require(8000*sum(Q(13, 10)**i for i in range(13)) < 781001)
    radius = 781001*sum(abs(x) for r in product for x in r)
    lo, hi = [Q(t, weight*2**58) for t in (center-radius, center+radius)]
    require(Q(-757, 10**9) < lo < hi < Q(-7569, 10**10))
    print("normalized first-axis bounds", float(lo), float(hi))


if __name__ == "__main__":
    require(len(sys.argv) == 2)
    check(sys.argv[1])

"""Check two directions using exact seven- and eight-bit products."""
from fractions import Fraction as Q
import sys

from check_queue_products import J, require, word


def check(path, weights=None):
    with open(path, encoding="ascii") as stream:
        matrix = [list(map(int, line.split())) for line in stream]
    require(len(matrix) == 12 and all(len(r) == 12 for r in matrix))
    if weights is None:
        product = word((0,)*7)
        signs, factor = J, 1
    else:
        # The same graph uses the first seven bits. The eighth bit
        # may be either value when enforcing a common local cap.
        from check_suffix_graph import read_table, TARGET
        v = read_table(weights)
        parent = v[4096-768][71]
        largest = max(v[i][j] for i in (384, 385) for j in (112, 113))
        require((parent, largest) == (10000344525, 10000293751))
        require(TARGET*parent < 24817127*largest)
        product = word((1, 0, 0, 0, 1, 1, 1, 0))
        signs, factor = (1,)*12, 4
    require(max(abs(x) for r in matrix for x in r) <= factor*4*2**58)
    weight = product[0][0]
    require(weight > 0)
    center = sum(signs[i]*matrix[i][j]*product[j][i]
                 for i in range(12) for j in range(12))
    require(8000*sum(Q(13, 10)**i for i in range(13)) < 781001)
    radius = factor*781001*sum(abs(x) for r in product for x in r)
    lo, hi = [Q(t, weight*2**58) for t in (center-radius, center+radius)]
    if weights is None:
        require(Q(-757, 10**9) < lo < hi < Q(-7569, 10**10))
    else:
        require(Q(-868, 10**9) < lo < hi < Q(-867, 10**9))
    print("normalized directional bounds", float(lo), float(hi))


if __name__ == "__main__":
    require(len(sys.argv) in (2, 3))
    check(*sys.argv[1:])

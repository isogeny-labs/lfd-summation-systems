"""Check scalar error bounds and emit the ordered delay-20 word table."""
from fractions import Fraction as Q
from itertools import product

from check_deep_bounds import GAIN, LOCAL
from check_queue_products import require, word


def bounds():
    require(24824000 < 25000000 and 24824000*4*2**58*22200000 < 2**109)
    require(LOCAL*sum(GAIN**i for i in range(13)) < 781001)
    error = (4*(Q(781001, 2**58) + Q(1, 2**31))
             + Q(2**28, 2**31*2**25) + Q(1, 2**48))
    require(error < Q(1, 2**27))
    require(2**25*4*2**25 == 2**52)
    require(14000*(2**44 + 2*2**21) < 2**58)
    require(4098*128*8256*2 == 8661270528)
    require(Q(206006, 8301)/Q(24817, 1000) == Q(2482000, 2481999))


def words():
    for bits in product((0, 1), repeat=7):
        g = word(bits)
        a = g[0][0]
        require(a > 0 and sum(abs(t) for row in g for t in row) < 4*a)
        # Transpose for the trace. The C++ verifier splits rows by J sign.
        ticks = [v*2**25//a for col in zip(*g) for v in col]
        require(len(ticks) == 144 and sum(map(abs, ticks)) <= 4*2**25)
        print(*ticks)


if __name__ == "__main__":
    bounds()
    words()

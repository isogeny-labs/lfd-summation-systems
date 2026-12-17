"""Check scalar errors and emit finite signed word tables."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product

from check_deep_bounds import GAIN, LOCAL
from check_queue_products import require, word


def bounds(mass=4):
    require(mass in (4, 6))
    require(24824000 < 25000000 and 24824000*4*2**58*22200000 < 2**109)
    require(LOCAL*sum(GAIN**i for i in range(13)) < 781001)
    error = (mass*(Q(781001, 2**58) + Q(1, 2**31))
             + Q(2**28, 2**31*2**25) + Q(1, 2**48))
    require(error < Q(1, 2**27))
    require(2**25*mass*2**25 < 2**53)
    require(14000*(mass*2**42 + 2*2**21) < 2**59)
    require(4098*128*8256*2 == 8661270528)
    require(4098*256*8256*2 == 17322541056)
    require(Q(206006, 8301)/Q(24817, 1000) == Q(2482000, 2481999))


def words(length=7, mass=4):
    for bits in product((0, 1), repeat=length):
        g = word(bits)
        a = g[0][0]
        require(a > 0 and sum(abs(t) for row in g for t in row) < mass*a)
        # Transpose for the trace. The C++ verifier splits rows by J sign.
        ticks = [v*2**25//a for col in zip(*g) for v in col]
        require(len(ticks) == 144 and sum(map(abs, ticks)) <= mass*2**25)
        require(max(map(abs, ticks)) <= 2**25)
        print(*ticks)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--delay21", action="store_true")
    mode.add_argument("--retuned208", action="store_true")
    args = parser.parse_args()
    if args.retuned208:
        bounds(6)
        for length in range(5, 9):
            words(length, 6)
    else:
        bounds()
        words(8 if args.delay21 else 7)

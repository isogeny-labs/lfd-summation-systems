"""Arithmetic for the next-rank isolation criterion."""

from fractions import Fraction as F

from check_center_states import require, transitions
from check_retuned_cells import rates
from check_sixteenth_attainment import CENTERS, margins
from check_thirteenth_partition import DELAYED


def check():
    margins()
    endpoint_cube = rates()
    require(F("24.815444842111")**3 < endpoint_cube < F("24.815444842112")**3)
    early = set(CENTERS) | {255, 257}
    late = {127: 8, 129: 8, 1023: 11, 1025: 11}
    require(len(early | late.keys()) == 21)
    require(all(p % 2 and p > 0 for p in early | late.keys()))
    costs = {p: DELAYED[p, 1, d] for p, d in late.items()}
    require(costs == {127: 24812434, 129: 24815307, 1023: 24810747, 1025: 24811281})
    require(2*(128+129+1)*64**3 == 135266304)
    costs[129] = 24804838
    require(max(costs.values()) == 24812434)
    require(F("24.8104") < F(max(costs.values()), 10**6) < F("24.815444842112"))
    # Include all omitted and retained carries at each tested center.
    tests = ((511, 4342), (513, 1792), (2047, 288), (2049, 288))
    require([((p+1)//2)*n*(n+1)//2 for p, n in tests] ==
            [2413735168, 412877696, 42614784, 42656400])
    require(sum(transitions(p) for p, _ in tests) == 20496)
    require(256*1792*1793//2 == 411271168)
    require(F(248152434-248152219, 10**7) == F("0.0000215"))
    unit = 4*10**7
    require(2481512*unit + 100000*16*(9*unit+8) < 2**50)
    require(24812434*24816200 < 24814317**2)
    require(24813341 < 24814317 < 24815120 < F(248152219, 10))
    require(248149736 < 248151200 < 248152219)
    require(F(248152219, 10**7) < F("24.815444842112"))
    # Each test family uses odd parts p*(2^c-1). They are distinct
    # for c>=1 and outside all exclusions once c>=11.
    for p in early | late.keys():
        samples = [p*(2**c-1) for c in range(11, 27)]
        require(min(samples) > max(early | late.keys()))
        require(len(set(samples)) == 16 and all(n % 2 for n in samples))
    print("21 excluded odd parts, 336 distinct-delay examples")


if __name__ == "__main__":
    check()

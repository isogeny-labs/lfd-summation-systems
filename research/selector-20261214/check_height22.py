"""Explicit rank-22 height and accumulation estimates without expanding the towers."""
from fractions import Fraction as F
from math import gcd

from check_height_constants import QUAD, RAY, rays
from check_row_products import require
from check_sixteenth_attainment import CENTERS
from check_thirteenth_partition import DELAYED
from check_twelfth_gap import CUT, DISCOUNT, factors

T = F('24.8152219')
C = 2**34
P = 2**38
L = 2**49
EPS = F(1, 1200)
G0 = F(1, 65536)  # upper bound on gamma and on gamma'
K = F('24.815')


def finite():
    earlier = set(CENTERS) | {127, 129, 255, 257, 1023, 1025}
    require(len(earlier) == 21 and max(earlier) == 1025 and 511 not in earlier)
    require(all(p % 4096 not in (1, 4095) for p in earlier if p != 1))
    # gamma/8 < 2^-32 by the definition. Use 2^x <= 1+x on [0,1].
    require(16 + 2*L + 3 > 32)
    require(1+F(1, 2**32) < F('1.00000001') < T/F('24.815207'))
    require((CUT/T)**1200 < 2)
    for name in ('extra', 'double_shift'):
        require(all(0 < x <= 1 for x in factors(name)))
    require(DISCOUNT == F(199, 200) and DISCOUNT**128 > F(1, 2))
    require(16*100**2*(8*10**7)**2 < 2**128)
    require(128+C+(3*2**43)//128 < P)
    require(F(108, 121)*25**2 < 1024)
    require(C+12 < P and F(C+12, (3*2**43)) < EPS)
    require(F('24.8162') < 25 and 1024*511 < 2**20)
    print("21 exclusions and uniform finite estimates checked")


def smoothing(length, overhead, epsilon):
    k = 4096
    require(16**2*4 <= 2**12)
    require((RAY**2*QUAD/(2*K))**157 < F(1, 2))
    require(F(1, 157)-F(13, length) > F(1, 160))
    require((4*QUAD/K)**128 < F(1, 2**34))
    require(2*(k+1)**2 < 2**26)
    require(F(1, 4)-F(26, k)-F(k+1, 256*length) > F(23, 100))
    require(F(23, 100)*length/(length+2*k)-F(1, 256) > F(1, 5))
    require(length > 160*overhead)
    penalty = (F(1, 5)+F(1, 256))*F(overhead, length)
    require(epsilon+penalty-F(1, 5*160) < -F(1, 4096))
    require(5*G0 < F(1, 4096))
    require(F(34, 128)-F(1, 4) == F(1, 64))
    print("tree and lattice margins at length", length)


def widths():
    # Scale the widths by gamma/J or gamma^2/J before comparing.
    require(L > C and EPS+F(P, L) < F(1, 16))
    require(F(1, 16)+F(2, 256) < F(1, 8))
    require(F(10, 256*L)+F(7, 8)*G0 < F(1, 64))
    require(-F(1, 2)+F(2, 16)+F(2, 256) < 0)
    require(2*16*(256+10) <= 2**16)
    require(2**16 >= 4*256 and 256*L > 10)
    require(F(1, 16)-F(1, 4) < -F(1, 8))


def accumulation():
    m = 9600
    require(m % 8 == 0 and (K/F('24.8059'))**(4*m) > 2**20)
    length, overhead = 2**21, m+10
    require(F(108, 121)*50**2 < 2**(overhead-(m-5)))
    smoothing(length, overhead, F(0))
    require(8*overhead <= 256*length)
    require(16+2*length+1 > 32)
    require(F('24.812434') < K < F('24.815198478'))
    require(F('24.815198478')*(1+F(1, 2**32)) < T)
    require(G0 < F(1, 64) and m-5 == 9595)
    require(DELAYED[511, 1, 10] == 24810287 < 24815207)
    require(24815199 < 24815207)
    for c in range(12, 16):
        for sign in (-1, 1):
            p = 2**c + sign
            for j in range(c+2, c+12):
                r = p*(1-2**j)
                require((r-p) % 2**(j+1) == 2**j)
                require((r-sign) % 2**(c+1) == 2**c)
    # The endpoints of the possible delay range really occur in H.
    for c in (16, m-5):
        x, y = 2**(c-1)+1, 2**(c-1)-1
        require(max(x, y) < 2**(m-5) and gcd(x, y) == 1)
        require(x+y == 2**c and (x+y) % 65536 == 0)
    print("accumulation margins and guard overhead checked")


def directions():
    # Exhaust odd residues at width 14. At each n use all nonzero
    # lattice vectors of sup norm below 2^n/4 with positive denominator.
    count = 0
    for r in range(1, 2**14, 2):
        previous = set()
        for n in range(4, 8):
            h, q = 2**(n-2), 2**(2*n)
            current = set()
            for d in range(1, h):
                a = (d*r+q//2) % q-q//2
                if abs(a) >= h:
                    continue
                div = gcd(a, d)
                x, y = a//div, d//div
                require(x % 2 == y % 2 == 1 and (x-r*y) % 2**n == 0)
                current.add((x, y))
            require(len(previous | current) <= 1)
            count += bool(previous and current)
            previous = current
    require(count == 832)
    print(count, "consecutive short-vector tests")


if __name__ == '__main__':
    rays()
    finite()
    smoothing(L, P, EPS)
    widths()
    accumulation()
    directions()

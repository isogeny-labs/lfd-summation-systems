"""Exact scalar bounds and grouping tests for a deeper signed comparison.

These bounds do not test positivity of the difference at any depth.
"""
from fractions import Fraction as Q
from itertools import product
from struct import unpack
import sys

from check_queue_products import F, J, S, require
from check_difference_bounds import SEAM as E, estimates, ten_step_bounds

SCALE = 1 << 58
RAYS = 128
PAIRS = RAYS*(RAYS+1)//2
GAIN = Q(13, 10)
LOCAL = 8000


def transpose(a):
    return tuple(zip(*a))


def multiply(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(r, c)) for c in transpose(b))
                 for r in a)


def positive(a):
    """Exact symmetric Gaussian elimination by Schur complements."""
    require(a == transpose(a))
    while a:
        p = Q(a[0][0])
        require(p > 0)
        a = tuple(tuple(t-r[0]*c/p for t, c in zip(r[1:], a[0][1:])) for r in a[1:])


def metrics():
    require(len(J) == 12 and S == 10**7 and set(J) == {-1, 1})
    for f in F:
        require(len(f) == len(f[0]) == 12)
        # (115 S)^2 I - 10000 F^T F positive definite, F integer here.
        g = multiply(transpose(f), f)
        positive(tuple(tuple((115*S)**2*(i == j)-10000*x for j, x in enumerate(r))
                       for i, r in enumerate(g)))
        require(max(sum(map(abs, row)) for row in f) < 21700000)
        require(max(sum(map(abs, col)) for col in transpose(f)) < 22200000)
        require(f[0][0] < 10230000 and
                sum(x*x for x in f[0][1:]) < (4*(10230000-f[0][0]))**2)
    require(F[1] == tuple(tuple(t*J[i]*J[j] for j, t in enumerate(r))
                          for i, r in enumerate(F[0])))

    # Q(x,y)=x^2+y^2-7xy/8, stored here at scale 16.
    q = ((16,-7),(-7,16))
    a = (((1,0),(1,-2)), ((-2,1),(0,1)))
    images = [multiply(transpose(k), multiply(q, k)) for k in a]
    g = tuple(tuple(257*q[i][j]-50*sum(t[i][j] for t in images) for j in range(2))
              for i in range(2))
    require(g == ((12,1),(1,12)))
    positive(g)
    # 16Q - 9I is 7(x-y)^2. Recover mixed errors by polarization.
    require(q[0][0]+q[0][1] == q[1][1]+q[1][0] == 9)
    require(sum(q[0][0]+q[1][1]+2*sgn*q[0][1] for sgn in (-1,1)) == 4*16)

    # Error norm = max over rays, groups and columns j of
    # sup_z ||(z^T E_ij z)_i||_2 / Q(z), where E_ij has entries a,b,b,c.
    # This norm bounds individual entries by the two basis evaluations
    # and the difference of evaluations on (1,1),(1,-1), divided by four.
    # Interpolate in each k, then evaluate at A_k z and multiply on the
    # LEFT by F_k. Both k share z. Bound the sum of the two Q values.
    per_k = Q(218,1000) + Q(8,SCALE)
    require(per_k < Q(219,1000))
    require(Q(219,1000)*Q(115,100)*Q(257,50) < GAIN)

    # Each blend loses <8*4+1 ticks on stored arguments. The pullback
    # has absolute row sum <=4. At depth zero include both initial input
    # truncations separately and allow lambda/25 <= 1 on the parent.
    local = (8*4+1)*4*2*Q(217,100)+1
    converted = 2*per_k*4*Q(217,100)
    require(converted < 4 and local+4+Q(222,100)+1 < 640)
    # |z^T E_ij z| <= 640 (|x|+|y|)^2 <= 1280 ||z||^2.
    require(12*(1280*16)**2 < (9*LOCAL)**2)
    print("Both F spectral norms < 1.15, metric residual", g, "at scale 800")
    print("Column error amplification < 1.30, local norm ticks <", LOCAL)


def bounds():
    # Corners and the original normalized trace-error estimate. A suffix
    # shorter than three needs an additional direct finite test.
    for u,v in product((-1,1), repeat=2):
        a,b = 64*(1+u),25*(1-u)
        require(abs(a+b+80*v)+abs(2*a-2*b)+abs(a+b-80*v) <= 3*256)
    require((1+Q(10,3)*Q(26,100))*(1+Q(10,3)*Q(25,100)) < 4)
    require(all(x >= y for x, y in zip(E,E[1:])))
    # Same shortened-suffix seam estimates require the original product
    # verification. Only the propagation and resulting costs change here.
    def ceiling(x):
        return -(-x.numerator//x.denominator)

    delta = 0
    for d in range(31):
        delta = LOCAL + GAIN*delta
        require(delta == LOCAL*sum(GAIN**k for k in range(d+1)))
        def cost(m):
            return (3*delta/(1<<20)+1)*(4+11*Q(E[min(m,10)],1000))
        if d <= 14:
            require(cost(3) < 80)
        if d <= 17:
            require(cost(0) < 400)
        require(cost(0) < 32768)
        if d in (*range(9,18),20,25,30):
            print("d", d, "delta ceil", ceiling(delta), "cost ceil at m=0,3,5",
                  *(ceiling(cost(m)) for m in (0,3,5)))
        if d == 14:
            require(delta < 1338291 and cost(3) < 76)
    # Multipliers and old signed integer bounds for 5-decimal thresholds.
    for p in (2481912,2481810):
        require(p < 2500000 and p*4*SCALE*22200000 < 2**106)
    require(514*8256 == 4243584)
    # Integer interpolation determinants are at most 2*360^2. A nonzero
    # ray weight has numerator >=1, gauge quotient >=1/2 on each linear
    # axis, and divisor 25, so no positive edge disappears by truncation.
    require(100*(2*360**2)**2 < (1<<43) < SCALE)
    require(4*Q(218,1000)*SCALE**2 < 2**127)
    require(4*4*Q(218,1000)*SCALE < 2**63)
    require(2*4*SCALE*21700000 < 2**127)
    # Split costs from the original maximum still bound all smaller starts.
    h = 32768
    for _ in range(15):
        h = (1023*h+999)//1000+4+(11*E[3]+999)//1000
    require(h <= 47000)
    # At length 0,1,2 or 3, exact word products and traces fit int128.
    for ell in range(4):
        top = 21700000**ell
        require(12*(1<<36)*top < 2**113 and h*top < 2**89)


def groups(c=18):
    """Check all grouped branch transitions and the propagation domain."""
    count = 0
    for d in range(1, c):
        suffix = c-1-d
        require(suffix+1 == c-1-(d-1))
        lo = -(1<<d)
        child_lo = -(1<<(d-1))
        for x in range(lo,2):
            t = x//2
            require(child_lo <= t and t+1 <= 1)
            require(lo <= lo+1-x <= 1)
            # One representative of every x suffices because the digit j
            # and new group depend only on x. Include every possible carry.
            first = max(-1,x)
            last = min(1,x+(1<<d)-1)
            require(first <= last)
            for s in range(first,last+1):
                prefix = s-x
                require(0 <= prefix < 1<<d)
                require(-s-((1<<d)-1-prefix) == lo+1-x)
                found = 0
                for i,k in ((0,0),(0,1),(1,0),(1,1)):
                    a = s+1+k-(prefix&1)-i
                    child,j = divmod(a,2)
                    y = child-(prefix>>1)
                    require(-1 <= child <= 1)
                    require((y,j) == divmod(x+1+k-i,2) and y in (t,t+1))
                    found |= 1 << (y-t)
                    count += 1
                require(found == 3)
        # Inverse neighborhood of each unresolved child y.
        for y in range(child_lo,2):
            for x in range(max(lo,2*y-3),min(2,2*y+3)):
                require((y in (x//2,x//2+1)) == (2*y-2 <= x <= 2*y+1))
    print(count,"ungrouped transitions checked through d =",c-1)
    # The child suffix consists of the old W followed by k xor eps.
    # Verify this as a symbolic identity in each bit of W.
    for d in range(1,c):
        m = c-1-d
        for w in (0,(1<<m)-1,*(1<<j for j in range(m))):
            for eps,k,b in product((0,1), repeat=3):
                prefix = (1<<d)-1
                packed = prefix + (b<<d) + (w<<(d+1))
                shifted = (packed>>1) + ((k^eps)<<(c-1))
                require(shifted == (prefix>>1)+(b<<(d-1))+((w+((k^eps)<<m))<<d))
    print("Fixed c =", c, "allows d=14 with m=3. Further depths require short cases.")


def prepared(path):
    """Check F and the stored interpolation masses without reading the trial H."""
    with open(path, 'rb') as f:
        def ints(n):
            return unpack('<'+str(n)+'q',f.read(8*n))
        require(ints(288) == tuple(x for a in F for row in a for x in row))
        require(ints(12) == J)
        ints(2*11*11)
        peak = 0
        for _ in range(PAIRS):
            row = ints(32)
            require(all(0<=i<PAIRS for i in row[::2]) and min(row[1::2])>=0)
            q = [sum(row[i+1:i+8:2]) for i in range(0,32,8)]
            peak = max(peak,q[0]+q[3],q[1]+q[2])
        require(1000*peak < 218*SCALE)
        print("Maximum stored parity weight sum",peak,"/",SCALE)


if __name__ == "__main__":
    estimates()
    ten_step_bounds()
    metrics()
    bounds()
    groups()
    if len(sys.argv)>1:
        prepared(sys.argv[1])

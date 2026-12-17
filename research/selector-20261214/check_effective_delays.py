"""Rational cutoffs, upper-half energy, and finite lattice checks."""
from fractions import Fraction as F
from math import gcd

from check_counterexample import raw_mesh, geometry, comparison, direct, recurse
from check_fine_constants import log_interval
from check_row_products import data, require
from check_three_windows import convolution

M = 5504
CUTOFF = 230_000_000
target = F(11493,463) / F('1.00000001')
cap = F('24.8059')
eta = F('24.81722')
twist = F(15170,611)


def constants():
    require(M%8 == CUTOFF%8 == 0 and 2*256 < 32**2)
    require(F('4.839')**6 * F('18146.362') < cap**6 < target**6)
    require(192**2 < 34**3)
    cost = 165*F('6.655')**6
    require(9*34*cost < (target/cap)**(6*M))
    log2 = log_interval(F(2))[1]
    require(cost < 2**24)
    require(9031*log_interval(target/eta)[0] > log_interval(F('7.88'))[1])
    require(1900000%8 == 0)
    require(6*1900000*log_interval(target/cap)[0] > (2*(M+3)+24)*log2)
    require(40*8*28**4*twist**3 < 2**42)
    require(CUTOFF*log_interval(target**2/(eta*twist))[0] > (M+3+42)*log2)
    require(F(1518,482)*F(102,97)**3 < 4)
    require(4*(F('2.2')**2*F('1.17')**2*F('2.02')/F('.56'))**3 < 40**3)
    require((4*31029+256*1250)*320**2*5*10**9 < 2**68)


def geometry31():
    m = 320
    n, refined, edge = geometry(m, list(range(2*m+1)))
    raw = raw_mesh(m)
    require(n == 1280 and len(raw) == 3182 and set(refined) == set(raw))
    require(8*len(raw)*(len(raw)+1) == 81026448)
    for x,y in raw.values():
        for v,cap in (((x,y),2*m),((x,x-2*y),4*m),((y-2*x,y),4*m)):
            require(sum(a for _,a in edge(v)) <= cap)
    for depth in range(1,5):
        for t in range(32):
            args = (31,depth,t,(1,-3),(2,1),(-1,4))
            require(direct(*args) == recurse(*args))
    comparison(31,2,[0,1,2,3,4])
    require(1284*m*m*5*10**9 < 2**60)
    require(257*m*m*(5*10**9)**2 < 2**90)
    print("31: 9546 projections, 128 direct carry checks")


def energy(m):
    q = 1 << m
    v = data(m)[0]
    def sixth(a):
        return sum(x*x for x in convolution(a,convolution(a,a)))
    original = sixth(v)
    count = 0
    for w in range(1,q*q,2):
        # All possible differences of three-term sums before reducing mod q.
        allowed = {x for x in range(-3*q+3,3*q-2)
                   if min(w*x % (q*q), -w*x % (q*q)) <= 3*(q-1)}
        for D in range(q):
            # A multiple of q in D translates the entire pushed measure.
            weights = [0]*q
            for x in range(q):
                weights[(w*x+D)//q % q] += v[x]
            require(sixth(weights) <= len(allowed)*original)
            count += 1
    return count


def direction(m,w):
    q = 1 << m
    # Toy adjacent widths with q/2 in place of q/32 at stride eight.
    for b in range(1,q//2):
        a = (w*b+q*q//2) % (q*q)-q*q//2
        if abs(a) < q//2:
            g = gcd(a,b)
            require(a//g%2 == b//g%2 == 1)
            require((w*(b//g)-a//g) % (4*q) == 0)
            return a//g,b//g


def chains():
    count = 0
    for m in range(2,7):
        for w in range(1,1 << (2*m+2),2):
            p,r = direction(m,w),direction(m+1,w)
            if p and r:
                require(p == r)
                count += 1
    return count


def carries():
    count = 0
    for m,c,l in [(1,1,1),(2,3,1),(3,3,2)]:
        q = 1 << m
        j = l+m+c
        for w in range(1,q*q,2):
            for X in range(1 << (j+m)):
                A,B,P = ((X>>k)%q for k in (l,l+m,j))
                D = w*(X % (1 << l)) >> l
                guess = P+w*B+((w*A+D)//q)
                actual = ((1+(w<<c))*X) >> j
                require((actual-guess) % q in (0,1))
                count += 1
    return count


if __name__ == '__main__':
    constants()
    geometry31()
    print("uniform cutoff", CUTOFF, "lattice width", M)
    print(sum(energy(m) for m in range(1,5)), "energies,", chains(),
          "consecutive directions,", carries(), "carry checks")

"""Exact small examples for compact shells and rational rate brackets."""
from fractions import Fraction as F
from itertools import product
from math import gcd

from check_row_products import SCALE, correlation, data, matrices, require


def delay(x):
    # Sign the odd argument to be 1 modulo 4.
    a = (x if x%4 == 1 else -x)-1
    return (a & -a).bit_length()-1 if a else float('inf')


def prefixes(n,lo,hi):
    """The projection of the two signed shells, omitting the isolated points."""
    q = 1 << n
    if n <= lo:
        return {1,q-1}
    return {x for sign in (1,-1) for x in range(sign % (1 << lo),q,1 << lo)
            if n < hi or (x-sign) % (1 << hi)}


def bracket(n,r,upper):
    q = 1 << n
    v = data(n)[0]
    C = correlation(n,upper)
    return F(max(sum(y*C[(r*x+t) % q] for x,y in enumerate(v)) for t in range(q)),
             SCALE**2)


def examples():
    # Use small shells so that a finite grid reaches both sides of each boundary.
    tests = 0
    for lo,hi in [(2,4),(3,5),(4,6)]:
        for n in range(1,8):
            represented = {x % (1 << n) for x in range(1,1 << max(hi,n),2)
                           if lo <= delay(x) < hi}
            require(represented == prefixes(n,lo,hi))
            tests += 1
    for n in (1,4,5,13,14,15,16):
        p = prefixes(n,14,230_000_000)
        require(len(p) == min(2,1 << (n-1)) * (1 << max(0,n-14)))
    # Compare both sides of all width splits using opposite rounding.
    upper = {}
    for n in range(1,8):
        q = 1 << n
        for r in range(1,q,2):
            upper[n,r] = bracket(n,r,True)
            require(bracket(n,r,False) <= upper[n,r])
    splits = 0
    for (n,r),value in upper.items():
        for j in range(1,n):
            left = bracket(j,r,False)
            right = bracket(n-j,r,False)
            require(value <= left*right)
            splits += 1
    print(tests,"shell projections, 7 actual prefix counts,",splits,"width splits")


def gram():
    A = matrices(2)
    H = [[sum(r[i]*r[j] for r in A) for j in range(4)] for i in range(4)]
    for i,d in enumerate((-2,2,2,-2)):
        H[i][3-i] += d
    require(H == [[22,-4,2,10],[-4,6,-2,2],[2,-2,6,-4],[10,2,-4,22]])

    def det(rows):
        if not rows:
            return 1
        return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in rows[1:]])
                   for i,x in enumerate(rows[0]))
    T = [[3*x-11*(i==j) for j,x in enumerate(row)] for i,row in enumerate(H)]
    require([det([r[:i] for r in T[:i]]) for i in range(1,5)] == [55,241,319,49])


def guards():
    # Test k=2 with three-bit data, two-bit guards, and every translated target.
    m = 3
    q = 1 << m
    count = 0
    for a,b in ((1,1),(-3,5),(31,1),(7,3)):
        require(gcd(a,b) == 1)
        L = abs(a)+2*b
        for t in range(q):
            blocks = []
            for i,j,x in product(range(q),repeat=3):
                s,rem = divmod(b*(i-j-t)-a*x,q)
                if not rem:
                    require(-L < s < L)
                    blocks.append((i,j,x,s))
            offsets = set()
            for i,j,x,s in blocks:
                for U,V,B in product(range(4),repeat=3):
                    offset = s+b*(U-V)-a*B
                    offsets.add(offset)
                    target = b*t*(1+4*q) + q*offset
                    for I,J,X,_ in blocks:
                        diff = b*(i-j+q*(U-V)+4*q*(I-J))-a*(x+q*B+4*q*X)
                        require((diff-target) % (4*q*q) == 0)
                        count += 1
            require(len(offsets) <= 4*L)
    print(count,"translated joins")


if __name__ == '__main__':
    gram()
    examples()
    guards()

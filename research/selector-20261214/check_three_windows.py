"""Finite carry identities, triple sums, and rational rate comparisons."""
from fractions import Fraction as F
from itertools import product

from check_fine_constants import alpha, base, lo, target
from check_row_products import correlation, data, require


def carries(m,c,d,a,b,z):
    # X' starts at bit l. Only X below l may determine the shared translate.
    count = 0
    q = 1 << m
    for l in range(3):
        j = l+c+d
        modulus = q << j
        u = a*pow(b,-1,modulus) % modulus
        r = 1+(u << c)+(z << (c+d))
        allowed = {i*pow(b,-1,q) % q for i in range(min(a,0)-b,max(a,0)+3*b+1)}
        for X in range(modulus):
            low = X % (1 << l)
            offset = (z*low) >> l
            fixed = (X >> j) + u*((X >> (j-c)) % q) + z*((X >> l) % q) + offset
            for e in (0,1):
                actual = ((r*X % modulus) >> j) + e
                require((actual-fixed) % q in allowed)
                count += 1
    return count


def convolution(a,b):
    return [sum(x*b[j-i] for i,x in enumerate(a)) for j in range(len(a))]


def triple(m):
    q = 1 << m
    v = data(m)[0]
    C = correlation(m,True)
    sixth = sum(x**6 for x in C)
    energy = sum(x*x for x in convolution(v,convolution(v,v)))
    count = 0
    for u,z in product(range(1,q,2),repeat=2):
        # Direct enumeration, independent of the convolution identity.
        weights = [0]*q
        for p,y,x in product(range(q),repeat=3):
            weights[(p+u*y+z*x) % q] += v[p]*v[y]*v[x]
        require(sum(x*x for x in weights) <= energy)
        for t in range(q):
            lhs = sum(w*C[j-t]**3 for j,w in enumerate(weights))
            require(lhs**2 <= sixth*energy)
            count += 1
    return count


if __name__ == '__main__':
    count = sum(carries(m,c,d,a,b,z)
                for m,c,d in [(1,2,1),(2,2,3),(2,4,2),(3,3,4)]
                for a,b in [(1,1),(-1,1),(7,3),(-3,5)] for z in (-7,1,9))
    print(count, "carry checks,", sum(triple(m) for m in range(1,5)), "shifted triple sums")
    cap = F('24.8059')
    require(F('4.839')**6 * F('18146.362') < cap**6)
    for N,m in [(6,5000),(70,6200),(1000,7504)]:
        require(m%8 == 0 and 165*N*N*F('6.655')**6 < (target/cap)**(6*m))
    fine = F('24.81723')
    require(base**3*(alpha+F(51,10**6)/lo) < fine**3)
    require(fine*F(15170,611) < target**2)
    print("root < 24.8059, three finite thresholds, fine root < 24.81723")

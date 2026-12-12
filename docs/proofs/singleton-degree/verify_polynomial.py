"""Budget and two-level jet tests for polynomial.md. Standard library."""
from math import comb
import check as jets


def budgets(D):
    m = 20 + D.bit_length()
    q = 1 << m
    assert q >= 2**20*(D+1)
    B = [0] + [(q//1024-64*i)*q**(i-1) for i in range(1, D+1)]
    sums = 0
    powers = 0
    for i in range(1,D+1):
        C = B[i]+1+3*powers
        assert 2048*B[i] >= q**i >= 1024*B[i]
        assert C <= 2*B[i] and 32*C <= q**i
        assert 3*powers+2*C <= 5*B[i]
        assert 1+7*sums <= 64*q**(i-1)
        sums += B[i]
        powers += q**i
    for i in range(1, D):
        for j in range(1, D-i+1):
            assert B[i] + (q**i//2)*B[j] <= B[i+j]
            assert B[i+j] + 64*i*q**(i+j-1) == q**i*B[j]
    R = 4*m*D
    G = 4*R+1
    S = (D-1)*G+R
    P = 10**34*(D+1)**48
    assert P == (10**9*(10*(D+1)**3)**8)**2
    w = (1+R)*P**2
    assert 1+S*(1+4*comb(D,2)) < w and 4*D*(G+2*R+2) < w
    assert D*(P+2*D*(2*w).bit_length()+D*(2*D*P).bit_length()) < w
    assert 1+R <= 100*(D+1)**2
    assert 1+2+48*514 == 24675
    return m, R


def two_levels(c, q, B1, B2):
    # At x=1+z, h=0 work over F4[[z]] with z-adic precision 4096.
    mul, sq, xor, deriv, power = jets.mul, jets.sq, jets.xor, jets.deriv, jets.power
    x, one, h = (3,0), (1,0), (0,0)
    for _ in range(jets.N.bit_length()+1):
        h = mul((jets.MASK,0), xor(sq(x),one,mul(xor(c,x),sq(h))))
    assert xor(sq(x),mul(x,xor(h,sq(h))),one,mul(c,sq(h))) == (0,0)
    assert deriv(h) == xor(h,sq(h)) and deriv(x) == x
    assert q*q <= jets.N
    def space(B):
        return ([power(h,i) for i in range(B+1)] +
                [mul(x,power(h,i)) for i in range(B-1)])
    def extend(rows, candidates):
        basis = {}
        def insert(f):
            return jets.insert(basis, f[0] | (f[1] << jets.N))
        out = []
        for i, f in enumerate(rows+candidates):
            accepted = insert(f)
            assert insert(mul(f,(0,1))) == accepted
            if accepted and i >= len(rows):
                out.append(f)
        return out
    first = extend([], [deriv(h),deriv(x)]+list(map(deriv,space(B1))))
    assert jets.rank4(first,q) == len(first)
    tails = space(B2//q+1)
    lower = [mul(d,power(t,q)) for d in first for t in tails]
    candidates = list(map(deriv,space(B2)))
    second = extend(lower,candidates)
    # A set linearly independent over K^(q^2) modulo the first K^q-span
    # is certified by a full q^2-jet rank, using z=x+1 as local parameter.
    columns = [mul(d,(1 << (q*i),0)) for d in first for i in range(q)] + second
    rank = jets.rank4(columns,q*q)
    print("c", c, "q", q, "heights", B1, B2, "letters", len(first), len(second),
          "jet rank", rank, "columns", len(columns))
    assert rank == len(columns)
    assert jets.rank4(lower+second) == jets.rank4(lower+candidates)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    count = 0
    for D in list(range(2,65))+[96,128,192,256]:
        m,R = budgets(D)
        count += D*(D-1)//2
        if D in (2,4,16,64,256):
            print("D", D, "m", m, "radius", R)
    print("merge budgets", count)
    for c in [(0,1),(1,1)]:
        for args in [(16,2,20),(32,4,96),(64,6,192)]:
            two_levels(c,*args)

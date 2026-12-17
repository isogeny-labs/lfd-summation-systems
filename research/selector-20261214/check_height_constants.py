"""Exact inequalities for the height theorem. Never expand the height bound."""
from fractions import Fraction as F

from check_row_products import require
from check_sixth_c import mesh, det
from check_twelfth_gap import factors

BASE = F('24.8228')
L = 2**56
P = 2**44
RAY = F('3.105')
QUAD = F(41,8)


def rays():
    # Build rational linear substitutions. Each row acts on one column.
    p = mesh()
    pairs = list(zip(p,p[1:]+[(-360,360)]))
    rows = []
    for x,y in p:
        row = []
        for a,b in ((x,x-2*y),(y-2*x,y)):
            if a+b < 0 or (a+b == 0 and a < 0):
                a,b = -a,-b
            for i,(u,v) in enumerate(pairs):
                c,d,h = det((a,b),v),det(u,(a,b)),det(u,v)
                if c>0 and d>=0:
                    require(h>0 and tuple(c*r+d*s for r,s in zip(u,v)) == (a*h,b*h))
                    row.extend(((i,F(c,h)),((i+1)%len(p),F(d,h))))
                    break
            else:
                raise ArithmeticError("ray missing")
        rows.append(row)

    def apply(z):
        return [sum(t*z[j] for j,t in row) for row in rows]

    f = [10**9]*len(p)
    for _ in range(48):
        f = [int(y/RAY) for y in apply(f)]
    require(all(y<RAY*x for x,y in zip(f,apply(f))))
    require(min(f)>0 and max(f)<4*min(f))
    require((0,360) in p and (360,0) in p)
    print(len(p),"linear ray bounds")


def finite():
    require(F(11493,463) > BASE)
    require((F(15170,611)/BASE)**3072 < 2)
    for name in ('extra','double_shift','exact'):
        require(all(0 < x <= 1 for x in factors(name)))
    require(16*100**2*(8*10**7)**2 < 2**128)
    require(128+230_000_000+2**43 < P)
    require(F(108,121)*25**2 < 1024)
    require(F(230_000_000+12,2**43)+F(1,3072) < F(1,2048))
    require(230_000_000+12 < P)
    require(16**2*4 <= 2**12)
    require((RAY**2*QUAD/(2*BASE))**156 < F(1,2))
    require(F(1,156)-F(13,L) > F(1,160))
    require((4*QUAD/BASE)**128 < F(1,2**34))
    print("finite prefactor, mass and pair estimates passed")


def selection():
    k = 4096
    require(2*(k+1)**2 < 2**26)
    require(F(1,4)-F(26,k)-F(k+1,256*L) > F(23,100))
    require(F(23,100)*L/(L+2*k)-F(1,256) > F(1,5))
    require(F(1,2048) + F(2*P,L) - F(1,5*160) < -F(1,4096))
    # gamma*ell = 2^-16, gamma*n >= 256 L for n >= N.
    require(F(5,65536) < F(1,4096))
    require(F(34,128)-F(1,4) == F(1,64))
    # For the exceptional term 512*2^(-n/64+gamma*n/8).
    require(F(10,256*L)+F(7,8*65536) < F(1,64))
    print("subtree, smoothing and separation budgets passed")


def widths():
    # Use only the products gamma*N/J and gamma^2*M/J.
    require(F(1,2048)+F(P,L) < F(1,16))
    require(F(1,16)+F(2,256) < F(1,8))
    require(-F(1,2)+F(2,16)+F(2,256) < 0)
    require(2*16*(256+10) <= 2**16)
    require(256*2 < 2**16 and L > 230_000_000)
    require(F(1,16)-F(1,4) < -F(1,8))
    print("width and height comparisons passed")


if __name__ == '__main__':
    rays()
    finite()
    selection()
    widths()

"""Compare the two local carries with the unsplit twisted differences."""
from itertools import product

from check_row_products import correlation, data, require


def direct(m,u):
    q = 1 << m
    v,_,w = data(m)
    C = correlation(m,True)
    expected = sum(v[x]*v[y]*C[u*(x-y) % q]**2 for x,y in product(range(q), repeat=2))
    total = 0
    for x,y in product(range(q),repeat=2):
        # Use independent I,J choices on both edges but one common coarse carry.
        pair_sum = 0
        for first,second in product(range(q),repeat=2):
            a = 0
            e = [0,0]
            comp = [0,0]
            for k in range(m):
                a,t = divmod(a+u*(((x>>k)&1)-((y>>k)&1)),2)
                for l,z in enumerate((first,second)):
                    e[l],j = divmod(e[l]+t+1-((z>>k)&1),2)
                    comp[l] += j << k
            pair_sum += w[first]*w[second]*w[comp[0]]*w[comp[1]]
        total += v[x]*v[y]*pair_sum
    require(total == expected)
    return q**4


if __name__ == '__main__':
    digits = paths = 0
    for u in (3,5,7,9,11,15,17,21,43,63,65):
        for a in range(-u,u):
            for x,y,e,i in product((0,1),repeat=4):
                b,t = divmod(a+u*(x-y),2)
                f,j = divmod(e+t+1-i,2)
                require(-u <= b < u and 0 <= f <= 1)
                require(2*(b+f) == a+e+1+u*(x-y)-i-j)
                digits += 1
        paths += sum(direct(m,u) for m in range(1,5))
    print(digits,"local transitions,",paths,"paths through width four")

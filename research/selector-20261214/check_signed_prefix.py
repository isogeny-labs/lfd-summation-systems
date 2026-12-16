"""Exhaustively group signed transfer prefixes by the carry minus the low word."""
from collections import Counter
from itertools import product

from check_queue_products import require


def branches(s, u):
    for i,k in product((0,1),repeat=2):
        v,j = divmod(s+1+k-(u%2)-i,2)
        require(-1 <= v <= 1)
        yield (i,j,k,v,u//2)


def check():
    total = 0
    for d in range(1,13):
        n = 1 << d
        seen = Counter()
        for s,u in product((-1,0,1),range(n)):
            x = s-u
            seen[x] += 1
            for i,j,k,v,w in branches(s,u):
                y = v-w
                require(-n//2 <= y <= 1)
                require(2*y == x+1+k-i-j)
                require(j == (x+1+k-i)%2)
                total += 1
        require(set(seen) == set(range(-n,2)))
        require(sum(seen.values()) == 3*n)
    require(total == 98280)
    print(total, "prefix branches across depths 1 through 12")


if __name__ == "__main__":
    check()

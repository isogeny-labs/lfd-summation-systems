"""Finite witnesses for the eight-change, b=0 block obstruction."""

from functools import lru_cache
from itertools import product
from math import prod

from check_restricted_exact import weights


def require(ok):
    if not ok:
        raise ArithmeticError("restricted block check failed")


D, L, H = 10, 8, 128
BITS = (0, 1)


def witness(c, length, e, h, ell, extra, low, high, tail):
    # Fill the top L bits to encode h,ell. Use one spare bit when available.
    digit = ell ^ e
    t = digit << (c-1)
    for i in range(L-1):
        digit ^= (h >> i) & 1
        t |= digit << (c-2-i)
    t |= tail << (c-high)
    t |= extra << (low+length+1)
    require(t % (1 << (low+length+1)) == 0)
    return t


def reach(c, length, e, u, t):
    R = 1 << c
    N = R*R
    r = 1+(1-2*e)*R
    K = N-R*t-1 if e else R*t
    a = N+(1-t)*R-1 if e else R*t
    if e == 0 and t == 0:
        K, a = 1, R+1
    require(r*K == N*(t-e*R)+a and 0 < a < N)
    I, J = max(a-N*u, 0), max(N*u-a, 0)
    require(0 <= min(I, J, K) <= max(I, J, K) < N)
    # Start the witness at a block boundary. Earlier zero triples leave
    # T=0 with its initial decomposition unchanged.
    padding = (-2*c) % length
    s, x = e, e*(R-1)
    for j in range(-padding, 2*c):
        i, v, k = ((word >> j) & 1 if j >= 0 else 0 for word in (I, J, K))
        s, parity = divmod(s+x%2-i+v+k, 2)
        require(parity == 0 and 0 <= s <= 2)
        x = x//2+(k ^ e)*(R//2)
    require((s, x) == (u, t) and (padding+2*c) % length == 0)


def check(low=D, high=L, extras=BITS):
    w = weights()

    @lru_cache(None)
    def patterns(c, t):
        return tuple(sum((((t >> (j-i)) ^ (t >> (j-i-1))) & 1) << i
                         for i in range(L)) for j in range(D, c))

    heads = reached = paths = 0
    for length, extra in product((1, 2, 3), extras):
        c = low+length+high+1+extra
        R, n = 1 << c, 1 << length
        for e, u, h, ell, tail in product(BITS, BITS, range(H), BITS, range(1 << (high-L))):
            r = 1+(1-2*e)*R
            t = witness(c, length, e, h, ell, extra, low, high, tail)
            old = patterns(c, t)
            require(old[-1] % H == h and (t >> (c-1)) ^ e == ell)
            require(old[:length] == (0,)*length)
            heads += 1
            if extra or not e:
                reach(c, length, e, u, t)
                reached += 1
            T = u+t-R*e
            for I, K in product(range(n), repeat=2):
                J = (I-r*K-T) % n
                terminal = (T-I+J+r*K)//n
                v, a, l = u, h, ell
                top = t >> (c-high)
                incoming = []
                for j in range(length):
                    i, k = (I >> j) & 1, (K >> j) & 1
                    digit = (v+i+k) % 2
                    require(digit == (J >> j) & 1)
                    v = (v-i+digit+k)//2
                    p = 2*a+(l ^ k)
                    a, l = p % H, k
                    top = (top >> 1) + ((k ^ e) << (high-1))
                    incoming.append(p)
                new = terminal+e*R-v
                require(0 <= new < R and new % (1 << (low+1)) == 0 and v in BITS)
                require(new >> (c-high) == top)
                after = patterns(c, new)
                require(after[0] == 0)
                require(after == old[length:] + tuple(incoming))
                require((after[-1] % H, (new >> (c-1)) ^ e) == (a, l))
                require(prod(w[p] for p in after)*w[0]**length ==
                        prod(w[p] for p in old)*prod(w[p] for p in incoming))
                paths += 1
    copies = 1 << (high-L)
    require(heads == copies*len(extras)*3072 and reached == copies*(len(extras)+sum(extras))*1536)
    require(paths == copies*len(extras)*86016)
    print(heads, "block witnesses,", reached, "aligned prefixes,", paths, "paths checked")


if __name__ == "__main__":
    check()
    check(D+2, L+2, (1,))

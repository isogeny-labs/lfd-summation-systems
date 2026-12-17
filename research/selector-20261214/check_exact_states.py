"""Folded shift for the two exact signs. Run with L [D], default 8 10."""

from itertools import product
from sys import argv


def require(condition):
    if not condition:
        raise ArithmeticError("exact shift check failed")


def check(L=8, D=10):
    require(2 <= L < D)
    A, n = 1 << L, 1 << (D-L)
    H, S = A//2, n+2
    bits = (0, 1)
    # Reverse the L change bits to place the newest one at the low end.
    rev = [int(format(x, f"0{L}b")[::-1], 2) for x in range(A)]

    def label(t, j):
        return rev[((t ^ (t >> 1)) >> (j-L)) % A]

    def complement(q):
        a, u, h, ell = q
        return A-1-a, S-1-u, h, 1-ell

    def child(q, b, i, k):
        a, u, h, ell = q
        j = (u+i+k) % 2
        v = (u-i+j+k)//2 + (n//2)*(a % 2)
        return a//2+H*b, v, (2*h+(ell ^ k)) % H, k

    slab = S*H*2
    written = bytearray(H*slab)
    # Each pair of outputs consumes exactly two input slabs, each once.
    inputs = [a for d in range(H//2) for a in (d, H-1-d)]
    require(sorted(inputs) == list(range(H)))
    for a, b in product(range(H), bits):
        x = a+A*b
        pattern = 0
        for _ in range(L):
            pattern = 2*pattern + ((x ^ (x >> 1)) & 1)
            x //= 2
        require(label(a+A*b, L) == label(2*A-1-a-A*b, L) == pattern)

    count = 0
    for a, u, low, ell in product(range(H), range(S), range(H//2), bits):
        base = a*slab + (u*H+low)*2 + ell
        for h in (low, low+H//2):
            q = a, u, h, ell
            dest = base+2*(h-low)
            require(divmod(dest, slab) == (a, (u*H+h)*2+ell))
            written[dest] += 1
            dual = complement(q)
            for b, i, k in product(bits, repeat=3):
                direct = child(q, b, i, k)
                j = (u+i+k) % 2
                require(child(q, b, 1-j, k) == direct and (u+1-j+k) % 2 == 1-i)
                require(child(dual, 1-b, 1-i, 1-k) == complement(direct))
                require(ell ^ k == dual[3] ^ (1-k))
                aa, vv, hh, ll = complement(direct) if b else direct
                require(aa == inputs[2*(a//2)+b] and 0 <= vv < S)
                v = (u-i+j+k)//2 + n//2*(a % 2)
                off = ((S-1-v if b else v)*H + 2*low+(ell ^ k))*2+(k ^ b)
                require(0 <= off < slab and off == (vv*H+hh)*2+ll)
                count += 1
    require(min(written) == max(written) == 1 and count == 8*H*slab)
    print(f"L={L}, D={D}, {H*slab} states, {count} folded branches")

    # Decompose actual signed targets, including overlaps and both seams.
    # e=1 for w=-1. The raw high part -e is fixed by every update.
    count = 0
    for c in range(D+1, D+L+3):
        B = 1 << c
        words = {j*(B-1)//256 for j in range(257)}
        words.update((1 << j)+k for j in range(c) for k in (-1, 0, 1))
        for e in bits:
            r = 1+B*(1-2*e)

            def state(s, t):
                return t//n % A, s+t%n, label(t, c-1) % H, e ^ (t >> (c-1))

            s, t = e, e*(B-1)
            require(s+t-B*e == 0 and state(s, t)[2:] == (0, 0))
            for t in words:
                before = [label(t, j) for j in range(D, c)]
                b = (t >> D) & 1
                require(before[0] == label(t//n % A+A*b, L))
                for k in bits:
                    T = t//2 + (k ^ e)*(B//2)
                    after = [label(T, j) for j in range(D, c)]
                    # Exact pattern shift verifies the ratio for ANY positive weights.
                    incoming = 2*(before[-1] % H) + ((t >> (c-1)) ^ e ^ k)
                    require(after == before[1:] + [incoming])
                    for s, i in product(range(3), bits):
                        q = state(s, t)
                        require(complement(q) == state(2-s, B-1-t))
                        target = s+t-B*e
                        j = (target+i+r*k) % 2
                        new, parity = divmod(target-i+j+r*k, 2)
                        carry = new-T+B*e
                        require(parity == 0 and 0 <= carry <= 2)
                        require(child(q, b, i, k) == state(carry, T))
                        count += 1
    print(count, "signed transitions and window updates")


if __name__ == "__main__":
    check(*map(int, argv[1:]))

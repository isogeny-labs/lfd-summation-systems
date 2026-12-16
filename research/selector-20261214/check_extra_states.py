"""Check the additional linked prediction against unfurled target arithmetic."""

from itertools import product

from check_fourth_states import windows
from check_second_states import require


def check(L, D, m):
    require(4 <= L <= 6 and 8 <= D <= 10 and L < D and m in (0, 1))
    n, A, H = 1 << (D-L), 1 << L, 1 << (L-1)
    bits = (0, 1)

    def high(y, w):
        w1 = w >> 1 & 1
        return tuple(((y >> i) & 1) ^ w1 for i in range(3))

    def complement(q):
        a, u, h, e, z, l = q
        return A-1-a, n+1-u, h, e, z ^ e, 1-l

    def child(q, b, lam, i, k):
        a, u, h, e, z, l = q
        j = (u+i+k) % 2
        v = (u-i+j+k)//2 + (n//2)*(a % 2)
        t = 2*h + (e ^ l ^ k)
        return a//2 + H*b, v, t % H, z ^ (e & k), lam ^ (k & (m ^ (e & z))), e ^ k

    def slot(e, z, l):
        return 4*z + 2*e + l

    # The high formulas use only y,w modulo eight. Include signed examples.
    units = [w for w in range(-7, 8, 2) if ((w >> 1) ^ (w >> 2)) & 1 == m]
    for y, w, k in product(range(-8, 8), units, bits):
        e, z, lam = high(y, w)
        Y, bit = divmod(y+w*k, 2)
        require(high(Y, w)[:2] == (z ^ (e & k), lam ^ (k & (m ^ (e & z)))))
        require(bit ^ (w >> 1 & 1) == e ^ k)
        require(high(w-1-y, w) == (e, z ^ e, lam ^ m ^ (e | z)))

    # Independently reconstruct packed accesses and both symmetries.
    patterns = [windows(x, L+1, L, L)[0] for x in range(2*A)]
    count = 0
    for q in product(range(H), range(n+2), range(H), bits, bits, bits):
        a, u, h, e, z, l = q
        for b, lam, i, k in product(bits, repeat=4):
            j = (u+i+k) % 2
            direct = child(q, b, lam, i, k)
            require(child(q, b, lam, 1-j, k) == direct and (u+1-j+k) % 2 == 1-i)
            dual = child(complement(q), 1-b, lam ^ m ^ (e | z), 1-i, 1-k)
            require(dual == complement(direct))
            require(patterns[a+A*b] == patterns[2*A-1-a-A*b])
            require((e ^ l ^ k) == (e ^ (1-l) ^ (1-k)))
            aa, v, hh, E, Z, ll = complement(direct) if b else direct
            require(0 <= v <= n+1 and aa == (H-1-a//2 if b else a//2))
            require(hh == 2*(h % (H//2)) + (e ^ l ^ k))
            expected_e = z ^ (e & k)
            expected_z = lam ^ (k & (m ^ (e & z))) ^ (b & expected_e)
            require(slot(E, Z, ll) == 4*expected_z + 2*expected_e + (e ^ k ^ b))
            count += 1
    require(count == H*(n+2)*H*8*16)
    print(count, "packed branches checked")

    # Check short overlapping windows and one disjoint pair of windows.
    # Sample up to 257 low words per delay, including both endpoints.
    count = 0
    for c in range(D+1, D+L+2):
        B = 1 << c
        for t in (i*(B-1)//256 for i in range(257)):
            before = windows(t, c, D, L)
            after = [windows(t//2 + bit*(B//2), c, D, L) for bit in bits]
            a, b, h = t//n % A, (t >> D) & 1, before[-1] % H
            require(before[0] == patterns[a+A*b])
            require(before == windows(B-1-t, c, D, L))
            for y, w in product(range(-4, 4), units):
                e, z, lam = high(y, w)
                w1 = w >> 1 & 1
                l = (t >> (c-1)) ^ w1
                for k in bits:
                    Y, bit = divmod(y+w*k, 2)
                    T = t//2 + bit*(B//2)
                    require(after[bit] == before[1:] + [2*h+(e ^ l ^ k)])
                    E, Z, _ = high(Y, w)
                    for s, i in product(range(3), bits):
                        q = a, s+t%n, h, e, z, l
                        j = (s+t+i+k) % 2
                        S = (s+t%2-i+j+k)//2
                        require(0 <= S <= 2)
                        require(2*(S+T+B*Y) == s+t+B*y-i+j+(1+B*w)*k)
                        actual = T//n % A, S+T%n, after[bit][-1] % H, E, Z, bit ^ w1
                        require(actual == child(q, b, lam, i, k))
                        count += 1
    print(count, "raw transitions checked for L, D, m =", L, D, m)


def check_boundary():
    covered = 0
    for q in range(1, 4096, 2):
        p = 4096-q
        r = (-p*pow(q, -1, 32768)) % 32768
        require(r % 8192 == 4097)
        w = (r-1)//4096
        require(w == (-q) % 8)
        covered += w in (3, 5)
    require(covered == 1024)
    print(covered, "of 2048 pairs covered at sum 4096")


if __name__ == "__main__":
    check(6, 9, 1)
    check_boundary()

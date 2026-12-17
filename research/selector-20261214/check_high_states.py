"""Compare longer high registers with direct 2-adic updates."""

from itertools import product

from check_fourth_states import windows
from check_second_states import require


def check(depth, normalized=None):
    L, D, R = 5, 8, 1 << depth
    n, A, H = 1 << (D-L), 1 << L, 1 << (L-1)
    bits = (0, 1)
    W = R+1 if normalized is None else normalized
    units = (-W, W-2*R, 2*R-W, W)

    def flip(P):
        # Borrow in bit depth of W-1-U.
        return ((W-1)//R) ^ (P > (W-1) % R)

    def high(y, w):
        return (y % (2*R)) ^ ((2*R-1)*((w >> 1) & 1))

    # Track P below the freely chosen high bit mu.
    def complement(q):
        a, u, h, P, l = q
        return A-1-a, n+1-u, h, (W-1-P) % R, 1-l

    def child(q, b, mu, i, k):
        a, u, h, P, l = q
        j = (u+i+k) % 2
        v = (u-i+j+k)//2 + (n//2)*(a % 2)
        t = 2*h + ((P & 1) ^ l ^ k)
        p = (P+R*mu+W*k) % (2*R) // 2
        return a//2+H*b, v, t % H, p, (P & 1) ^ k

    # Work directly modulo 2R before shifting. Include signed examples.
    for y, w, k in product(range(-2*R, 2*R), units, bits):
        U = high(y, w)
        mu, P = divmod(U, R)
        Y, bit = divmod(y+w*k, 2)
        require(high(y+w*k, w) == (U+W*k) % (2*R))
        require(high(Y, w) % R == (U+W*k) % (2*R) // 2)
        require(bit ^ (w >> 1 & 1) == (P & 1) ^ k)
        require(high(w-1-y, w) == (W-1-U) % (2*R))
        require(high(w-1-y, w)//R == mu ^ flip(P))

    # Compare the packed bit formulas with the single modular addition.
    patterns = [windows(x, L+1, L, L)[0] for x in range(2*A)]
    count = 0
    for q in product(range(H), range(n+2), range(H), range(R), bits):
        a, u, h, P, l = q
        e = P & 1
        for b, mu, i, k in product(bits, repeat=4):
            j = (u+i+k) % 2
            direct = child(q, b, mu, i, k)
            require(child(q, b, mu, 1-j, k) == direct and (u+1-j+k) % 2 == 1-i)
            dual = child(complement(q), 1-b, mu ^ flip(P), 1-i, 1-k)
            require(dual == complement(direct))
            require(patterns[a+A*b] == patterns[2*A-1-a-A*b])
            require((e ^ l ^ k) == (e ^ (1-l) ^ (1-k)))
            aa, v, hh, p, ll = complement(direct) if b else direct
            require(0 <= v <= n+1 and aa == (H-1-a//2 if b else a//2))
            require(hh == 2*(h % (H//2)) + (e ^ l ^ k))
            # Independent bitwise carry with normalized multiplier W.
            carry = 0
            digits = 0
            for r in range(depth+1):
                digit = (P >> r) & 1 if r < depth else mu
                carry, bit = divmod(digit+carry+k*((W >> r) & 1), 2)
                digits |= bit << r
            recovered = digits//2
            if b:
                recovered = (W-1-recovered) % R
            require(2*p + ll == 2*recovered + ((digits & 1) ^ b))
            count += 1
    require(count == H*(n+2)*H*2*R*16)
    print(count, "packed branches checked")

    # Overlapping and disjoint windows. Include both endpoints at each delay.
    count = 0
    for c in range(D+1, D+L+2):
        B = 1 << c
        for t in (i*(B-1)//256 for i in range(257)):
            before = windows(t, c, D, L)
            after = [windows(t//2 + bit*(B//2), c, D, L) for bit in bits]
            a, b, h = t//n % A, (t >> D) & 1, before[-1] % H
            require(before[0] == patterns[a+A*b])
            require(before == windows(B-1-t, c, D, L))
            for y, w in product((-2*R, -1, 0, 1, R-1, 2*R-1), units):
                mu, P = divmod(high(y, w), R)
                w1 = w >> 1 & 1
                l = (t >> (c-1)) ^ w1
                for k in bits:
                    Y, bit = divmod(y+w*k, 2)
                    T = t//2 + bit*(B//2)
                    require(after[bit] == before[1:] + [2*h+((P & 1) ^ l ^ k)])
                    p = high(Y, w) % R
                    for s, i in product(range(3), bits):
                        q = a, s+t%n, h, P, l
                        j = (s+t+i+k) % 2
                        S = (s+t%2-i+j+k)//2
                        require(0 <= S <= 2)
                        require(2*(S+T+B*Y) == s+t+B*y-i+j+(1+B*w)*k)
                        actual = T//n % A, S+T%n, after[bit][-1] % H, p, bit ^ w1
                        require(actual == child(q, b, mu, i, k))
                        count += 1
    print(count, "raw transitions checked for depth", depth, "and W", W)


def check_boundary():
    counts = [0]*7
    modulus = 4096*128
    for q in range(1, 4096, 2):
        p = 4096-q
        r = (-p*pow(q, -1, modulus)) % modulus
        require(r % 8192 == 4097)
        w = (r-1)//4096
        require(w == (-pow(q, -1, 128)) % 128)
        hits = 0
        for depth in range(2, 7):
            R = 1 << depth
            if w % (2*R) in (R-1, R+1):
                counts[depth] += 1
                hits += 1
        require(hits == int(w not in (1, 127)))
    require(counts[2:] == [1024, 512, 256, 128, 64])
    print(sum(counts), "pairs at sum 4096 covered by the union of the high-register tests")


if __name__ == "__main__":
    for depth in range(3, 7):
        check(depth)
    check_boundary()
    for W in (5, 13):
        check(3, W)

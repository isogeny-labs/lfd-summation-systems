"""Check the residue partition and shifts in the eighth comparison."""

from itertools import product

from check_fourth_states import windows
from check_second_states import require


ORDINARY = {
    64: (13, 19, 23, 25, 27),
    128: (9, 29, 31, 33, 35, 47, 49, 55, 57, 59, 61),
    256: (63, 65, 111, 113, 125, 127),
    512: (85, 255),
    1024: (511,),
    2048: (1023,),
}

# p, q, D, L. After choosing sign, q*r = p + 2^c*w, c > D.
DELAYED = (
    (3, 1, 7, 4), (5, 1, 6, 2), (1, 3, 8, 2), (7, 1, 6, 1), (11, 1, 5, 1),
    (21, 1, 6, 1), (15, 1, 7, 1), (17, 1, 7, 1), (43, 1, 7, 1),
)


def partition():
    counts = [0, 0, 0]
    for r in range(1, 2048, 2):
        ordinary = sum(r % m in (p, m-p) for m, group in ORDINARY.items() for p in group)
        delayed = sum((q*r % (2 << D)) in (p, (2 << D)-p) for p, q, D, L in DELAYED)
        remaining = int(r in (1, 2047))
        require(ordinary + delayed + remaining == 1)
        for i, value in enumerate((ordinary, delayed, remaining)):
            counts[i] += value
    require(counts == [790, 232, 2])
    print("ordinary, delayed, linked", counts)


def shifts(p, q, D, L):
    n, A, H = 1 << (D-L), 1 << L, 1 << (L-1)
    count = 0
    states = set()
    for c in range(D+1, D+L+2):
        B = 1 << c
        patterns = [windows(t, c, D, L) for t in range(B)]
        for t, old in enumerate(patterns):
            a, b, h = t//n % A, (t >> D) & 1, old[-1] % H
            require(old[0] == windows(a+A*b, L+1, L, L)[0])
            for y, k in product((-1, 2), (0, 1)):
                Y, bit = divmod(y-3*k, 2)
                T = t//2 + bit*(B//2)
                delta = k ^ (y & 1) ^ (t >> (c-1))
                require(patterns[T] == old[1:] + [2*h+delta])
                require(T//n % A == a//2 + H*b)
                for s in range(1-q, p+q+1):
                    u = s + t%n
                    states.add((u, a, h))
                    for i in (0, 1):
                        j = (u+i+k) % 2
                        S = (s+t%2-q*i+q*j+p*k)//2
                        require(1-q <= S <= p+q)
                        require(S+T%n == (u-q*i+q*j+p*k)//2 + (n//2)*(a%2))
                        require(2*(S+T+B*Y) == s+t+B*y-q*i+q*j+(p-3*B)*k)
                        count += 1
    require(len(states) == (n+p+2*q-1)*A*H)
    print(f"{p}/{q}", count, "transitions across", len(states), "states")
    return count


def check_one():
    def state(s, t, y, w, c, h):
        w1 = (w >> 1) & 1
        return t//16 % 64, s+t%16, h, (y & 1) ^ w1, (t >> (c-1)) ^ w1

    def complement(q):
        a, u, h, e, l = q
        return 63-a, 17-u, h, e, 1-l

    def child(q, b, z, i, k):
        a, u, h, e, l = q
        j = (u+i+k) % 2
        v = (u-i+j+k)//2 + 8*(a%2)
        return a//2+32*b, v, (2*h+(k ^ e ^ l))%32, z ^ (e & k), e ^ k

    stored = set(product(range(32), range(18), range(32), range(2), range(2)))
    for q in stored:
        a, u, h, e, l = q
        for b, z, i, k in product(range(2), repeat=4):
            j = (u+i+k) % 2
            direct = child(q, b, z, i, k)
            require(child(q, b, z, 1-j, k) == direct)
            require((u+1-j+k) % 2 == 1-i)
            require(child(complement(q), 1-b, z ^ e, 1-i, 1-k) == complement(direct))
            source = complement(direct) if b else direct
            require(source in stored and source[0] == (31-a//2 if b else a//2))
    print(len(stored)*16, "packed transitions checked under both symmetries")

    count, reached = 0, set()
    for c in range(11, 16):
        B = 1 << c
        patterns = [windows(t, c, 10, 6) for t in range(B)]
        for t, old in enumerate(patterns):
            b, h = (t >> 10) % 2, old[-1] % 32
            require(old == patterns[B-1-t])
            require(old[0] == windows(t//16 % 128, 7, 6, 6)[0])
            for s, y, w in product(range(3), range(-2, 2), (-1, 5)):
                q = state(s, t, y, w, c, h)
                reached.add(q if q[0] < 32 else complement(q))
                z = ((y >> 1) ^ (w >> 1)) & 1
                require(complement(q) == state(2-s, B-1-t, w-1-y, w, c, h))
                require((((w-1-y) >> 1) ^ (w >> 1)) & 1 == z ^ q[3])
                for i, k in product(range(2), repeat=2):
                    j = (s+t+i+k) % 2
                    S = (s+t%2-i+j+k)//2
                    Y, v = divmod(y+w*k, 2)
                    T = t//2 + v*(B//2)
                    require(0 <= S <= 2)
                    require(2*(S+T+B*Y) == s+t+B*y-i+j+(1+B*w)*k)
                    delta = v ^ (t >> (c-1))
                    require(patterns[T] == old[1:] + [2*h+delta])
                    require(state(S, T, Y, w, c, patterns[T][-1]%32) ==
                            child(q, b, z, i, k))
                    count += 1
    require(reached == stored)
    print(count, "delayed 1 transitions checked across", len(reached), "states")


if __name__ == "__main__":
    partition()
    print(sum(shifts(*row) for row in DELAYED), "raw transitions")
    check_one()

"""Independent checks of two linked shifts, with a single-change second weight."""

from itertools import product
from sys import argv
from check_fourth_states import windows
from check_second_states import require


def check(L=6, D=9, J=2):
    require(2 <= L < D and J >= 2)
    n, A, H, Q = 1 << (D-L), 1 << L, 1 << (L-1), 1 << (J-1)
    bits = (0, 1)

    def complement(q):
        a, u, h, bit, d, l = q
        return A-1-a, n+1-u, h, 1-bit, Q-d, 1-l

    def step(q, b, mu, i, k):
        a, u, h, bit, d, l = q
        j = (u+i+k) % 2
        v = (u-i+j+k)//2 + n//2*(a%2)
        p = (d+k)//2 + Q//2*bit
        return a//2+H*b, v, (2*h+(k ^ l ^ (d & 1))) % H, mu, p, k ^ (d & 1)

    # Both digit symmetries and the packed storage order.
    count = 0
    labels = [windows(x, L+1, L, L)[0] for x in range(2*A)]
    for q in product(range(H), range(n+2), range(H), bits, range(Q+1), bits):
        a, u, h, bit, d, l = q
        for b, mu, i, k in product(bits, repeat=4):
            j = (u+i+k) % 2
            new = step(q, b, mu, i, k)
            require(step(q, b, mu, 1-j, k) == new and (u+1-j+k) % 2 == 1-i)
            require(step(complement(q), 1-b, 1-mu, 1-i, 1-k) == complement(new))
            require(labels[a+A*b] == labels[2*A-1-a-A*b])
            require((bit ^ mu) == ((1-bit) ^ (1-mu)))
            aa, v, hh, t, p, ll = complement(new) if b else new
            require(0 <= v <= n+1 and aa == (H-1-a//2 if b else a//2))
            require(hh == 2*(h % (H//2)) + (k ^ l ^ (d & 1)))
            x = (d+k)//2 + Q//2*bit
            slot = 2*((Q+1)*(b ^ mu) + (Q-x if b else x)) + ((d & 1) ^ k ^ b)
            require(0 <= p <= Q and slot == 2*((Q+1)*t+p)+ll)
            count += 1
    print(count, "packed branches checked")

    # Second shift at every word through J+5 bits. Negative w is
    # normalized using y_normal = -1-y, which reverses the inserted bit.
    count = 0
    for s in range(J+1, J+6):
        B = 1 << s
        patterns = [windows(x, s, J, 1) for x in range(B)]
        for x, sigma, v, yb, k in product(range(B), bits, (-3, -1, 1, 5), range(-2, 2), bits):
            d, bit, mu = sigma+x%Q, x//Q%2, (x >> J) & 1
            g = (yb & 1) ^ (x >> (s-1))
            y, w = sigma+x+B*yb, 1+B*v
            Yb, high = divmod(yb+v*k, 2)
            X = x//2 + high*(B//2)
            S, low = divmod(sigma+x%2+k, 2)
            Y = S+X+B*Yb
            require(2*Y+low == y+w*k and low == (d%2 ^ k))
            require(2*(-1-Y)+(1-low) == (-1-y)+(-w)*k)
            require(S+X%Q == (d+k)//2+Q//2*bit and X//Q%2 == mu)
            require(patterns[x][0] == (bit ^ mu))
            require(patterns[X] == patterns[x][1:] + [g ^ k])
            require(patterns[x] == patterns[B-1-x])
            require((1-sigma)+(B-1-x)+B*(v-1-yb) == w-1-y)
            require((((B-1-x) >> (s-1)) ^ ((v-1-yb) & 1)) == (1-g))
            count += 1
    print(count, "second-register transitions checked")

    # Raw first shift with both signs of the high odd part.
    count = 0
    for c in range(D+1, D+L+2):
        B = 1 << c
        for t in (j*(B-1)//128 for j in range(129)):
            old = windows(t, c, D, L)
            a, b, h = t//n%A, (t >> D) & 1, old[-1]%H
            require(old[0] == labels[a+A*b])
            after = [windows(t//2+v*(B//2), c, D, L) for v in bits]
            for y, w, k in product(range(-4, 4), (-9, -7, 7, 9), bits):
                Y, low = divmod(y+w*k, 2)
                T, w1 = t//2 + low*(B//2), (w >> 1) & 1
                e, l = (y & 1) ^ w1, (t >> (c-1)) ^ w1
                require(after[low] == old[1:] + [2*h+(k ^ e ^ l)])
                for r, i in product(range(3), bits):
                    j = (r+t+i+k) % 2
                    R = (r+t%2-i+j+k)//2
                    require(0 <= R <= 2)
                    require(2*(R+T+B*Y) == r+t+B*y-i+j+(1+B*w)*k)
                    require(R+T%n == (r+t%n-i+j+k)//2+n//2*(a%2))
                    require(T//n%A == a//2+H*b)
                    count += 1
    print(count, "first-register transitions checked")


def check_centers():
    # The signed target is zero. The high value is fixed for either digit.
    for c, w in product(range(12, 31), (-1, 1)):
        s, t, y = (0, 0, 0) if w == 1 else (1, (1 << c)-1, -1)
        require(s+t+(y << c) == 0)
        for k in (0, 1):
            Y, bit = divmod(y+w*k, 2)
            require(Y == y and (bit ^ (w == -1)) == k)
    # At p+q=4096 test the two remaining signed identities directly.
    pending = []
    for q in range(1, 4096, 2):
        p = 4096-q
        if -p in ((1-4096)*q, (1+4096)*q):
            pending.append((p, q))
    require(pending == [(4095, 1)])


if __name__ == "__main__":
    check(*map(int, argv[1:]))
    check_centers()

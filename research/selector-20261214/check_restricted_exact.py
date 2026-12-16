"""Eight-change restriction of the exact-sequence comparison.

The fully expanded test uses a small grid.
"""

from itertools import product
from pathlib import Path
from random import Random

from check_close_states import apply, canonical, geometry, require


A, H, D, L = 256, 128, 10, 8
BITS = (0, 1)


def weights():
    text = Path(__file__).with_name("check_exact.cpp").read_text()
    literal = text.split("const vector<I> w={", 1)[1].split("};", 1)[0]
    w = tuple(map(int, literal.split(",")))
    require(len(w) == A and min(w) >= 9500000 and max(w) == w[0] == 10000000)
    source = Path(__file__).with_name("check_close.cpp").read_text()
    other = source.split("static constexpr Int eight[]={", 1)[1].split("};", 1)[0]
    require(w == tuple(map(int, other.split(","))))
    return w


def windows(t, c):
    # Build labels by reading successive actual digits, newest first.
    digits = [(t >> j) & 1 for j in range(c)]
    changes = [x ^ y for x, y in zip(digits, digits[1:])]
    return [sum(changes[j-r-1] << r for r in range(L)) for j in range(D, c)]


def branch(u, h, ell, i, k):
    j = (u+i+k) % 2
    v = (u-i+j+k)//2
    p = 2*h+(ell ^ k)
    require(v in BITS)
    return j, v, p % H, k, p


def states(w):
    count = signed = 0
    for u, h, ell, i, k in product(BITS, range(H), BITS, BITS, BITS):
        j, v, t, l, p = branch(u, h, ell, i, k)
        require(branch(1-u, h, 1-ell, 1-i, 1-k) == (1-j, 1-v, t, 1-l, p))
        require(branch(u, h, ell, 1-j, k) == (1-i, v, t, l, p))
        # A stored row has u=0. The two child codes are the arguments
        # to eval, including its 511-c reflection of the nonstored half.
        if u == 0:
            incoming = (2*h+ell) ^ k
            child = 2*(incoming % H)+k
            first = 511-(child ^ 1) if k else child
            target = first if i == 0 else child
            require(target == (511-(2*t+1-l) if v else 2*t+l))
            require(p == incoming and w[p] == w[incoming])
        count += 1

        # For either sign realize each one-step branch by a signed target.
        # This does not give a simultaneous realization for all depths.
        for e, c in product(BITS, (D+L+1, D+L+4)):
            B = 1 << c
            digit = ell ^ e
            word = digit << (c-1)
            for r in range(L-1):
                digit ^= (h >> r) & 1
                word += digit << (c-2-r)
            require(word % (1 << (D+1)) == 0)
            before = windows(word, c)
            require(before[0] == 0 and before[-1] % H == h)
            slope = 1+(1-2*e)*B
            target = u+word-e*B
            nxt, parity = divmod(target-i+j+slope*k, 2)
            high, new = divmod(nxt-v, B)
            require(parity == 0 and high == -e)
            require(new == word//2+(k ^ e)*(B//2))
            require(new % (1 << D) == 0 and new//(B//2) ^ e == l)
            require(windows(new, c) == before[1:] + [p])
            # After c-D shifts the branch with k != e forces b=1.
            require((new >> (c-1)) == k ^ e)
            signed += 1
    require(count == 2048 and signed == 8192)
    print(count, "restricted branches and", signed, "signed realizations")


def expanded(w):
    # The first two coordinates of the folded comparison are (X,JY).
    # Expand a symmetric table in the original (X,Y) coordinates.
    n, refined, edge = geometry(2, [0, 1, 2, 3, 4])
    rng = Random(681)
    stored, full = {}, {}
    for h, ell in product(range(H), BITS):
        for j in range(n):
            for i in range(j+1):
                z = rng.randrange(100, 200), rng.randrange(-90, 91), rng.randrange(100, 200)
                stored[2*h+ell, i, j] = z
                for x, y in ((i, -j % n), (j, -i % n)):
                    full[0, h, ell, x, y] = z
                    full[1, h, 1-ell, -x % n, -y % n] = z[::-1]
    require(len(full) == 2*A*n*n)
    edges = {(bit, v): edge(apply(bit, v)) for bit in BITS for v in refined}

    def read(code, i, j):
        flip = code >= A
        if flip:
            code, i, j = 511-code, -i % n, -j % n
        z = stored[code, min(i, j), max(i, j)]
        return z[::-1] if flip else z

    def interp(code, x, y):
        a = b = c = 0
        for i, s in x:
            for j, t in y:
                r, v, z = read(code, i, j)
                a += s*t*r
                b += s*t*v
                c += s*t*z
        return a, b, c

    def value(form, x, y):
        a, b, c = form
        return a*x*x+2*b*x*y+c*y*y

    def trunc(x):
        return x//w[0] if x >= 0 else -((-x)//w[0])

    probes = ((1, 0), (0, 1), (1, 1))
    count = 0
    for h, ell in product(range(H), BITS):
        code = 2*h+ell
        for x, y in product(refined, repeat=2):
            # Fold, add both i terms at each k, then round down as a matrix.
            exact = [0]*3
            for k in BITS:
                p = code ^ k
                child = 2*(p % H)+k
                first = 511-(child ^ 1) if k else child
                f = interp(first, edges[0, x], edges[1-k, y])
                g = interp(child, edges[1, x], edges[k, y])
                a, b, c = (u+v for u, v in zip(f, g))
                z = (4*a, -2*(a+b), a+2*b+c) if k else (a+2*b+c, -2*(b+c), 4*c)
                for d in range(3):
                    exact[d] += z[d]*w[p]
                gap = [v*w[p]-w[0]*(trunc(v*w[p])-(0 if d == 1 else 2))
                       for d, v in enumerate(z)]
                require(gap[0] > 0 and gap[0]*gap[2] > gap[1]**2)

            # Compare against all four raw branches at each of the two carries.
            for u in BITS:
                X = canonical(x[::-1]) if u else x
                Y = y if u else canonical(y[::-1])
                direct = [0]*3
                for i, j, k in product(BITS, repeat=3):
                    v, parity = divmod(u-i+j+k, 2)
                    if parity:
                        continue
                    p = 2*h+((ell ^ u) ^ k)
                    for d, probe in enumerate(probes):
                        a, b = apply(k, probe)
                        direct[d] += w[p]*sum(s*t*value(full[v, p % H, k, r, z], a, b)
                                              for r, s in edges[i, X] for z, t in edges[j, Y])
                expected = exact[::-1] if u else exact
                require(direct == [value(expected, *probe) for probe in probes])
                count += 1
    require(count == 2*A*len(refined)**2)
    print(count, "expanded comparisons on", len(refined), "refined directions")


def check():
    m = 96
    w = weights()
    states(w)
    n, refined, _ = geometry(m, list(range(2*m+1)))
    r = len(refined)
    require((n, r, A*r*(r+1)//2) == (384, 940, 113221120))
    scale = 5*10**9
    require(128*m*m*scale*max(w) < 2**76)
    require((4*31029+256*1250)*m*m*scale+5000 < 2**65)
    print(n, "base rays,", r, "refined directions,", A*r*(r+1)//2, "packed comparisons")
    expanded(w)


if __name__ == "__main__":
    check()

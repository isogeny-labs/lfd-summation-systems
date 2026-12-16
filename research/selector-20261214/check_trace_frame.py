"""Exact low-block check of adjacent polygon-weight correlations."""
from fractions import Fraction
from struct import unpack
import sys

GRID = 10
SCALE = 10**6
Q = 64


def profiles(vertices, maps):
    """Return (upper, lower) arrays at the corners of each angular sector.

    A whole sector and all maps in one group share one supporting
    vertex per low index. All row inputs have an extra factor 4.
    """
    rays = [(GRID, j-GRID) if j < 2*GRID else (3*GRID-j, GRID)
            for j in range(4*GRID + 1)]
    result = []
    for left, right in zip(rays, rays[1:]):
        rows = []
        for link in maps:
            for a, b in (left, right):
                # None is the cyclic swap. Otherwise link is 4 times the
                # upper left entry of [[link/4, 1], [-1, 0]].
                if link == 'identity':
                    row = (4*a, 4*b)
                elif link is None:
                    row = (4*b, 4*a)
                else:
                    row = (link*a-4*b, 4*a)
                words = [row]
                while len(words) < Q:
                    words = [v for x,y in words for v in ((x+y,-2*y), (-2*x,x+y))]
                rows.append(words)
        upper, lower = [[] for _ in rows], [[] for _ in rows]
        for column in zip(*rows):
            cx = sum(x for x, _ in column)
            cy = sum(y for _, y in column)
            X, Y, H = max(vertices, key=lambda v: abs(cx*v[0]+cy*v[1])//v[2])
            sign = 1 if cx*X + cy*Y >= 0 else -1
            lo = [sign*(x*X+y*Y)//H for x,y in column]
            if min(lo) < 0:
                lo = [0]*len(lo)
            for j, (x,y) in enumerate(column):
                lower[j].append(lo[j])
                upper[j].append(1 + max(abs(x*u+y*v)//h for u,v,h in vertices))
        result.extend(zip(upper, lower))
    return result


def check(ticks, h):
    n = len(h)
    assert len(ticks) == n and min(h) > 0
    assert ticks[0] == 0 and all(ticks[i]+ticks[-i] == 1440 for i in range(1,n))
    # Vertices scaled by SCALE, with h stored in units of 2^(-51).
    vertices = []
    for i,t in enumerate(ticks):
        x,y = (360,t-360) if t<720 else (1080-t,360)
        vertices.append((x*SCALE*2**51, y*SCALE*2**51, 360*min(h[i],h[-i])))
    base = profiles(vertices, ['identity'])
    count = 0
    worst = 0
    for maps in ([None], [-8], [0], [-4], [-3,-2]):
        for j, (hi,lo) in enumerate(profiles(vertices, maps)):
            a,b = base[2*(j//(2*len(maps))) + j%2]
            upper, lower = a+hi, b+lo
            for d in range(Q):
                top,bot = upper[d:d+Q], lower[d+1:d+Q+1]
                for x,y in base:
                    u = sum(a*b for a,b in zip(top,x))
                    v = sum(a*b for a,b in zip(bot,y))
                    assert 100*u < 121*v
                    worst = max(worst, (10**6*u)//v+1)
                    count += 1
    print('linked checks', count, 'strict ratio bound in millionths', worst)



N, D, R = 128, 96, 32
S = 2**51
SCALE_START = 10**8


def det(x, y):
    return x[0]*y[1] - x[1]*y[0]


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def coefficients(ticks, h):
    """Check the gauge polygon and expand its half-perimeter in mesh rays."""
    p = [(360, t-360) if t < 720 else (1080-t, 360) for t in ticks]
    g = [min(h[i], h[-i]) for i in range(N)]
    for i, (x, y) in enumerate(p):
        assert 25*S*S*(x*x+y*y) <= (11*360*g[i])**2
        if ticks[i] in (360, 1080):
            assert 100*g[i] < 59*S
    X = [(Fraction(a*S, 360*g[i]), Fraction(b*S, 360*g[i]))
         for i, (a, b) in enumerate(p)]
    X += [(-a, -b) for a, b in X]
    for i in range(N):
        v = sub(X[i+1], X[i])
        assert all(det(v, sub(x, X[i])) >= 0 for x in X)
    weights = [Fraction(0)] * N
    for i in range(N):
        w = sub(X[i+1], X[i])
        for k in range(2*N):
            l = (k+1) % (2*N)
            a, b, c = det(w, X[l]), det(X[k], w), det(X[k], X[l])
            assert c > 0
            if a >= 0 and b >= 0:
                weights[k % N] += a*h[k % N]/(2*c*g[k % N])
                weights[l % N] += b*h[l % N]/(2*c*g[l % N])
                break
        else:
            raise AssertionError("missing enclosing rays")
    return [-((-w*SCALE_START)//1) for w in weights]


def check_start(path, retuned=False):
    """Use exactly the same cyclic rounding and ordering as the C++ verifier."""
    with open(path, "rb") as stream:
        def read(k):
            return unpack('<%dq' % k, stream.read(8*k))
        ticks, h = read(N), read(N)
        table, core = read(3*N*(N+1)//2*R), read(D**3)
    check(ticks, h)
    weights = coefficients(ticks, h)
    assert sum(weights)*10 < 16*SCALE_START
    sums = [0]*R
    for i in range(N):
        for j in range(i+1):
            offset = (N*(N+1)//2 + i*(i+1)//2 + j)*R
            w = weights[i]*weights[j]*(1 if i == j else 2)
            for a in range(R):
                sums[a] += w*table[offset+a]
    cols = [z*v for z in sums for v in (356, 312, 356)]
    total = 0
    for i in range(D):
        for j in range(D):
            x = cols[i]*cols[j]
            for k in range(D):
                g = min(core[(i*D+j)*D+k], core[(j*D+k)*D+i], core[(k*D+i)*D+j])
                total += g*x*cols[k]
    initial = Fraction(total, S*(289*S*SCALE_START**2)**3)
    terminal = Fraction(482, 1000)*Fraction(97, 100)**3
    if N == 208:
        assert initial < Fraction('120.809251' if retuned else '120.774018')
    assert 0 < initial < 275*terminal
    print("trace boundary factor below 275")


if __name__ == '__main__':
    if sys.argv[2:] in (["--endpoint208"], ["--retuned208"]):
        N = 208
    elif sys.argv[2:] in (["--isolation352"], ["--isolation384"]):
        N = int(sys.argv[2][-3:])
    elif len(sys.argv) != 2:
        raise SystemExit("usage: check_trace_frame.py CANDIDATE [--endpoint208|--retuned208|--isolation352|--isolation384]")
    check_start(sys.argv[1], sys.argv[2:] == ["--retuned208"])

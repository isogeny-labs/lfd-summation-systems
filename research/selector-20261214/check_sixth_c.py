"""Integer upper certificate for the mean sixth power of the cyclic correlation."""
from collections import defaultdict

TICKS = (
    0, 77, 115, 136, 180, 216, 241, 270, 285, 300, 318, 338, 360, 380, 394, 405,
    420, 432, 440, 450, 462, 480, 500, 518, 540, 560, 577, 600, 614, 630, 652, 680,
    720, 760, 788, 810, 826, 840, 863, 880, 900, 922, 940, 960, 978, 990, 1000, 1008,
    1020, 1035, 1046, 1060, 1080, 1102, 1122, 1140, 1155, 1170, 1199, 1224, 1260,
    1304, 1325, 1363,
)
N = len(TICKS)
DEPTH = 8
SCALE = 10**9


def require(ok):
    if not ok:
        raise ArithmeticError('sixth correlation check failed')


def det(p, q):
    return p[0]*q[1] - p[1]*q[0]


def mesh():
    require(0 == min(TICKS) and max(TICKS) < 1440 and 360 in TICKS and 1080 in TICKS)
    require(all(i < j for i,j in zip(TICKS, TICKS[1:])))
    rays = [(360, t-360) if t < 720 else (1080-t, 360) for t in TICKS]
    return rays


def stencil():
    rays = mesh()
    pairs = list(zip(rays, rays[1:] + [(-360,360)]))
    require(all(det(u,v) > 0 for u,v in pairs))

    def interpolate(p):
        x, y = p
        if x+y < 0 or (x+y == 0 and x < 0):
            p = -x, -y
        for j, (u,v) in enumerate(pairs):
            a, b, q = det(p,v), det(u,p), det(u,v)
            if a > 0 and b >= 0:
                require(all(a*u[k] + b*v[k] == q*p[k] for k in (0,1)))
                return [(i % N,w,q) for i,w in ((j,a),(j+1,b)) if w]
        raise ArithmeticError('outside mesh')

    arcs = [(interpolate((x,x-2*y)), interpolate((y-2*x,y))) for x,y in rays]
    index = [(s,i,j) for s in (0,1) for i in range(N) for j in range(i+1)]
    lookup = {z:k for k,z in enumerate(index)}
    matrices = []
    for d in (0,1):
        matrix = []
        for s,i,j in index:
            row = defaultdict(int)
            for a in (0,1):
                b = (s+d+1-a) % 2
                t = (s+d+1-a-b)//2
                require(t in (0,1))
                for u,x,p in arcs[i][a]:
                    for v,y,q in arcs[j][b]:
                        child = lookup[t,max(u,v),min(u,v)]
                        row[child] += (SCALE*x*y + p*q-1)//(p*q)
            matrix.append(tuple(row.items()))
        matrices.append(matrix)
    return matrices


def fit(matrices):
    # Only a proposal. No floating point enters the inequality test.
    import numpy as np
    from scipy.sparse import csr_matrix
    operators = []
    n = len(matrices[0])
    for matrix in matrices:
        a,b,w = zip(*((i,j,x) for i,row in enumerate(matrix) for j,x in row))
        operators.append(csr_matrix((np.array(w)/SCALE,(a,b)), shape=(n,n)))
    h = np.ones(n)
    for _ in range(16):
        z = h[:,None]
        for _ in range(DEPTH):
            z = np.column_stack([A@z for A in operators])
        h = np.mean(z**6,axis=1)**(1/6)
        h /= h.max()
    return [int(x*SCALE) for x in h]


def verify(matrices, h):
    require(len(h) == N*(N+1) and all(type(x) is int and x > 0 for x in h))
    rays = mesh()
    axes = [TICKS.index(t) for t in (360, 1080)]
    start = sum(h[max(i,j)*(max(i,j)+1)//2+min(i,j)] for i in axes for j in axes)
    norms = [x*x+y*y for x,y in rays]
    for k,x in enumerate(h):
        row = k % (N*(N+1)//2)
        i = max(i for i in range(N) if i*(i+1)//2 <= row)
        j = row-i*(i+1)//2
        require((1000*start)**2*norms[i]*norms[j] < (6655*360**2*x)**2)
    total = [0]*len(h)

    def visit(depth, v):
        if depth == 0:
            for i,x in enumerate(v):
                total[i] += x**6
        else:
            for matrix in matrices:
                child = [(sum(a*v[j] for j,a in row)+SCALE-1)//SCALE for row in matrix]
                visit(depth-1, child)

    visit(DEPTH,h)
    for t,x in zip(total,h):
        require(t*1000**(6*DEPTH) < (1 << DEPTH)*x**6*4839**(6*DEPTH))
    print(len(h), 'unordered pair states,', 1 << DEPTH, 'difference blocks, root < 4.839, prefactor < 6.655')


if __name__ == '__main__':
    matrices = stencil()
    verify(matrices,fit(matrices))

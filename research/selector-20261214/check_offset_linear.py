"""Check the linear columns and the four-term continuation ratios."""
from itertools import product
import sys
from struct import unpack

import numpy as np

import check_trace_frame as frame

UNIT = 10000
BOUNDS = (
    6589, 6832, 6301, 6519, 6066, 6106, 6216, 6346,
    6122, 6279, 6022, 6199, 6116, 6225, 6080, 6478,
    6146, 6547, 6136, 6076, 6136, 6177, 6078, 6471,
    6176, 6398, 6189, 6028, 6080, 6579, 6370, 6816,
    6661, 6816, 6369, 6580, 6080, 6063, 6189, 6398,
    6175, 6470, 6078, 6178, 6136, 6099, 6152, 6555,
    6196, 6581, 6153, 6268, 6163, 6205, 6023, 6280,
    6199, 6474, 6221, 6149, 6106, 6571, 6400, 6958,
)


RETUNED_BOUNDS = (
    6546, 6821, 6265, 6412, 6041, 6093, 6194, 6330,
    6063, 6252, 5907, 6159, 6088, 6216, 6028, 6426,
    6136, 6510, 6104, 6012, 6080, 6066, 6039, 6429,
    6135, 6354, 6134, 5984, 6007, 6433, 6291, 6763,
    6575, 6763, 6291, 6433, 6007, 5984, 6134, 6354,
    6133, 6430, 6039, 6065, 6080, 6022, 6111, 6513,
    6152, 6523, 6109, 6229, 6133, 6159, 5906, 6252,
    6105, 6410, 6194, 6103, 6063, 6471, 6350, 6887,
)
RETUNED_S = 1185  # thousandths
RETUNED_R = 12029  # ten-thousandths


def base_rows(grid):
    rays = [(grid, j-grid) if j < 2*grid else (3*grid-j, grid)
            for j in range(4*grid+1)]
    rows = []
    for pair in zip(rays, rays[1:]):
        for x, y in pair:
            words = [(4*x, 4*y)]
            while len(words) < 64:
                words = [t for r, s in words for t in ((r+s, -2*s), (-2*r, r+s))]
            rows.append(words)
    return np.array(rows, dtype=np.int64)


def profiles(vertices, maps):
    data = frame.profiles(vertices, maps)
    upper, lower = np.array(data, dtype=np.int64).transpose(1, 0, 2)
    assert 0 <= lower.min() and (lower <= upper).all() and upper.max() < 1300000
    return upper, lower


def columns(rows, high, low, scale):
    # Replace quadratic-over-linear by a quadratic upper bound for each
    # corner. Where no good common support is available use the trivial
    # bound by the dual norm on the whole sector.
    valid = (5*low >= 3*high).reshape(-1,2,64).all(axis=1)
    ok = np.repeat(valid,2,axis=0)
    assert abs(rows).max() * scale <= 800000
    x,y = (scale*rows).transpose(2,0,1)
    divisor = np.maximum(low,1)
    a = np.where(ok,x*x//divisor+2,0)
    b = np.where(ok,x*y//divisor,0)
    c = np.where(ok,y*y//divisor+2,0)
    d = np.where(ok,0,high)
    return a,b,c,d


def check(path, retuned=False):
    grid, scale = (24, 40) if retuned else (12, 80)
    bounds = RETUNED_BOUNDS if retuned else BOUNDS
    continuation = RETUNED_S if retuned else 1188
    with open(path,'rb') as f:
        ticks,h = [unpack('<208q',f.read(8*208)) for _ in range(2)]
    vertices = []
    coords = []
    for i,t in enumerate(ticks):
        x,y = (360,t-360) if t<720 else (1080-t,360)
        a,b,c = x*frame.S,y*frame.S,360*min(h[i],h[-i])
        vertices.append((a*scale,b*scale,c))
        u,v,w = [UNIT*t//(c*c) for t in (a*a,2*a*b,b*b)]
        coords.append((u+1,v,w+1))
    coords = np.array(coords,dtype=np.int64).T.copy()
    frame.GRID,frame.SCALE = grid,scale
    high,low = profiles(vertices,['identity'])
    rows = base_rows(grid)
    a,b,c,d = columns(rows,high,low,scale)
    max_row = max(abs(x).max().item() for x in (a,b,c,d,low))
    assert max_row < 450000 and abs(coords).max() < 49000
    count = peak = grouped = 0
    assert high.max() < 450000
    assert 450000*1300000*64*85*continuation < 2**63
    assert 450000*1300000*64*RETUNED_R < 2**63
    for maps in ([None], [-8], [0], [-4], [-3,-2]):
        upper,lower = profiles(vertices,maps)
        def merge(base,other):
            start = np.tile(base.reshape(4*grid,2,64),[1,len(maps),1])
            return np.concatenate([start.reshape(-1,64),other],axis=1)
        upper,lower = merge(high,upper),merge(low,lower)
        assert 450000*1300000*64*(3*49000+UNIT+1) < 2**63
        for j in range(64):
            top = upper[:,j:j+64]
            mat = np.stack([(top @ v.T).ravel() for v in (a,b,c)],axis=1)
            extra = (top @ d.T).ravel()*UNIT + np.maximum(0,mat[:,1])
            bot = (lower[:,j:j+64] @ low.T).ravel()
            # Round z_1^2 and z_2^2 up. For either sign of the
            # mixed coefficient use the appropriate endpoint.
            lhs = (mat @ coords).max(axis=1) + extra
            assert bot.min() > 0
            assert (lhs < bounds[j]*bot).all()
            if retuned:
                # Shift the second word by one on the same pair of prefixes.
                num = top @ high.T
                den = lower[:,j+1:j+65] @ low.T
                assert den.min() > 0 and (UNIT*num < RETUNED_R*den).all()
            peak = max(peak, 1+(lhs//bot).max())
            count += len(bot)
        for j in range(0,64,4):
            top = np.stack([upper[:,k:k+64] @ high.T for k in range(j,j+4)])
            bot = np.stack([lower[:,k:k+64] @ low.T for k in range(j+1,j+5)])
            for signs in product((-1,1), repeat=3):
                exps = np.cumsum([0]+list(signs))
                w = 4**(exps-exps.min())
                assert sum(w) <= 85
                num = w @ top.reshape(4,-1)
                den = w @ bot.reshape(4,-1)
                assert (1000*num < continuation*den).all()
                grouped += len(num)
    assert count == 64*6*(8*grid)**2 and grouped == 2*count
    print(grouped, "grouped comparisons at", continuation/1000)
    if retuned:
        print(count, "adjacent comparisons at", RETUNED_R/UNIT)
    print(count, 'linear tests, upper bound in ten-thousandths', peak)


if __name__ == '__main__':
    if len(sys.argv) != 2 and sys.argv[2:] != ["--retuned208"]:
        raise SystemExit("usage: check_offset_linear.py CANDIDATE [--retuned208]")
    check(sys.argv[1], sys.argv[2:] == ["--retuned208"])

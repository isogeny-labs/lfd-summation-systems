"""Directed enclosures for constants.md, Python 3.10+ with assertions."""
from fractions import Fraction as Q

from verify_comparison import rate, sqrt_interval
from verify_density import A, PRICES, rows_at
from verify_maximizer import B, as_interval, branch, hull, residual
from verify_minima import box
from verify_switches import small_log

# j = 0 denotes the exact fill after h. Otherwise j is the price at 2qx.
CENTERS = [
    (5, 0, "0.5570783874720812129567883245", "0.3179012817371520104206134226"),
    (6, 0, "0.5699264759779212538646739299", "0.3064267017195952920169472923"),
    (7, 0, "0.579145829241273201060692448", "0.2988639403518980197792731459"),
    (8, 0, "0.5859416878727981793262103516", "0.2937158405553715556101919844"),
    (9, 0, "0.5910531235456745176188000006", "0.2901276456400165345826671737"),
    (10, 0, "0.5949583488535063771457710015", "0.287581692423119242298719401"),
    (5, 5, "0.5549339393721428034415923663", "0.3001062160125795686153264878"),
    (6, 5, "0.5584038589465077234625664551", "0.2950834701729572113585942434"),
    (6, 6, "0.5613456864447941157429863088", "0.292625570059040154461156102"),
    (7, 5, "0.560769831972538000025411548", "0.2939105575335120080056683336"),
    (7, 6, "0.5635553299958852303591534648", "0.2915616655118158843267775703"),
    (7, 7, "0.5650482116167971705969513845", "0.2885962890419162360406843918"),
    (8, 5, "0.5626141187908239416137861486", "0.2937502033222371424482105539"),
    (8, 6, "0.565104542515960051515492988", "0.2915221723599257719206415239"),
    (8, 7, "0.5662980184580322620988436359", "0.2885992882678782027622794637"),
    (8, 8, "0.5671774731559206311217611765", "0.2864109190738768249609335882"),
    (9, 5, "0.5638855067781146707126341223", "0.2937898903887825209509081942"),
    (9, 6, "0.5661466751695353988843330477", "0.291688144201806905929931626"),
    (9, 7, "0.5671234314443963096224436292", "0.288824363674363218715974743"),
    (9, 8, "0.5678651352897221293178895769", "0.2866379754491376444762823209"),
    (9, 9, "0.5683911253133178041037190441", "0.2852270183047437286943769879"),
    (10, 5, "0.5646799524490256973099315472", "0.2938553835646658212012047815"),
    (10, 6, "0.5667975932287463257361099904", "0.2918461013809504463094128224"),
    (10, 7, "0.5676398096414244243097583434", "0.2890310456540252387350405905"),
    (10, 8, "0.5682920946292513624461171121", "0.2868542044340159241391103945"),
    (10, 9, "0.5687665442062737840608062203", "0.2854407297345194216866635054"),
    (10, 10, "0.5690752752411190662180661179", "0.2845889189965511292882225012"),
    (11, 5, "0.5651485380191924410243683399", "0.2939094003680640176892415641"),
    (11, 6, "0.5671823323921298661462824313", "0.2919581053141216120468973428"),
    (11, 7, "0.5679463789032904108460020753", "0.2891755228408347140441725374"),
    (11, 8, "0.5685452325516043322449301839", "0.2870073318196276371926104471"),
    (11, 9, "0.5689882983747563618139252236", "0.2855941576372726014012356517"),
    (11, 10, "0.5692793707728443251935983256", "0.2847409770132250141860396624"),
    (11, 11, "0.5694564448439720161480621712", "0.2842473208294171938642061104"),
    (12, 5, "0.5654151285375122015593614959", "0.2939466831386403178002933691"),
    (12, 6, "0.5674014155544919709924819256", "0.2920291727633883213219755342"),
    (12, 7, "0.5681215085159235928938562521", "0.2892661573003390812258865136"),
    (12, 8, "0.5686898292892878169488178586", "0.2871038827701626064104904506"),
    (12, 9, "0.569114750895716685222157753", "0.2856915002609120658656434384"),
    (12, 10, "0.5693955477577033347129635745", "0.2848378923184883733762834572"),
    (12, 11, "0.569566890561843388881606199", "0.284343737857554604630611421"),
    (12, 12, "0.5696663863742256283636587328", "0.2840657666885188885413064376"),
]


def jet(q, x, h):
    return branch(q, x, rows_at(q, x), h)


def pair(q, x, h, j):
    f = jet(q, x, h)
    if not j:
        return f, jet(q, x, h+1)
    v, a, b, c, d, e = jet(q, 2*q*x, j)
    return f, (v, a+2*x*b, 2*q*b, c+4*x*d+4*x*x*e,
               2*b+2*q*d+4*q*x*e, 4*q*q*e)


def along(f, g):
    # H=f-g increases in x. Differentiate H(q,X(q))=0 twice.
    _, a, b, c, d, e = [s-t for s, t in zip(f, g)]
    inv = b.inv()
    p = -a*inv
    pp = -(c+2*d*p+e*p*p)*inv
    _, a, b, c, d, e = f
    return a+b*p, c+2*d*p+e*p*p+b*pp


def active(q, x, h):
    rows = rows_at(q, x)
    l, r = residual(rows, h-1), residual(rows, h)
    if l.hi < 0 or r.lo > 0:
        return False
    assert l.lo > 0 > r.hi
    return True


def isolate(h, j, u, v):
    eps = Q("1e-19")
    for dq, dx in [(0, Q("1e-25")), (eps, (20000 if not j and h >= 9 else 2000)*eps)]:
        q, x = box(u, dq), box(v, dx)
        q.inside(".535", ".595")
        x.inside(".278", ".345")
        if j:
            (2*q*x).inside(".278", ".345")
        for sign in (-1, 1):
            f, g = pair(q, as_interval(v+sign*dx), h, j)
            assert (sign*(f[0]-g[0])).lo > 0, (h, j, dq)
        f, g = pair(q, x, h, j)
        slope, second = along(f, g)
        if not dq:
            assert slope.magnitude() < eps*B, (h, j, slope.magnitude()/B)
    assert second.hi < -B
    if j:
        assert f[2].lo > 0 > g[2].hi
        if not (active(q, x, h) and active(q, 2*q*x, j)):
            return None
    elif h >= 9:
        assert f[0].hi < A*B
        return None
    assert f[0].lo > A*B
    # All other translates inside the rectangle must be strictly smaller.
    for m in range(-3, 4):
        if m == 0 or (m == 1 and j):
            continue
        y = x
        for _ in range(abs(m)):
            y *= 2*q if m > 0 else (2*q).inv()
        if y.hi < Q(".278")*B or y.lo > Q(".345")*B:
            continue
        y.inside(".278", ".345")
        assert all(jet(q, y, k)[0].hi < f[0].lo for k in PRICES)
    return q, x, f[0], f[2], g[2], -second


def last_price():
    for u, v in [(".59", ".278"), (".595", ".287")]:
        assert residual(rows_at(as_interval(u), as_interval(v)), 11).hi < 0
    val, a, b, *_ = jet(as_interval(".59"), as_interval(".287"), 11)
    assert val.hi < A*B and a.hi < 0 < b.lo
    assert Q("1.07")**4*Q(".278") > Q(".345")


def other_q(target):
    lo, hi = Q(".535"), Q(".595")
    if target.hi < rate(lo*2).lo or target.lo > rate(hi*2).hi:
        return None
    assert rate(2*lo).hi < target.lo and target.hi < rate(2*hi).lo
    for _ in range(40):
        mid = (lo+hi)/2
        val = rate(2*mid)
        if val.hi < target.lo:
            lo = mid
        else:
            assert target.hi < val.lo
            hi = mid
    return hull(lo, hi)


# Endpoints for a union of price intervals. Each adjacent pair of knots
# has a single price strictly above z throughout its inner approximation.
PARTIAL = {
    (7, 0, -1): (".299424255471", ".325979463735", (6, 5)),
    (8, 0, -2): (".307163552609", ".325314469439", (5,)),
    (6, 5, 1): (".301988850981", ".311524542707", (8, 7)),
}


def width(key, q, z):
    if q is None:
        return as_interval(1)
    if key == (8, 0, -1):
        for x in (".29", ".33"):
            assert jet(q, as_interval(x), 6)[0].lo > z.hi
        assert Q(".29")*2*q.hi < Q(".33")*B
        return as_interval(0)
    if key not in PARTIAL:
        for h, w in zip(PRICES, [".316", ".310", ".307", ".305",
                                ".305", ".304", ".304", ".304"]):
            f, _, fx, *_ = jet(q, as_interval(w), h)
            assert B*f.hi+fx.magnitude()**2 < B*z.lo, (key, h)
        return as_interval(1)
    l, r, prices = PARTIAL[key]
    l, r, eps = Q(l), Q(r), Q("1e-10")
    for x, sign in [(l-eps, -1), (r+eps, 1)]:
        for h in PRICES:
            f, _, fx, *_ = jet(q, as_interval(x), h)
            assert B*f.hi+max(0, (sign*fx).hi)**2 < B*z.lo, (key, h, x)
    knots = [l+eps, r-eps]
    if len(prices) == 2:
        knots.insert(1, (l+r)/2)
    for i, h in enumerate(prices):
        for x in knots[i:i+2]:
            assert jet(q, as_interval(x), h)[0].lo > z.hi, (key, h, x)
    span = small_log(box(r, eps)*box(l, eps).inv())
    d = 1-span*small_log(2*q).inv()
    d.inside(0, 1)
    return d


def reciprocal(x):
    return x.inv() if x.lo > 0 else -(-x).inv()


def contributions(h, j, data):
    q, x, z, a, b, K = data
    assert a.lo > b.hi
    t = rate(2*q)
    weights = {}
    for k in [-2, -1, 1, 2]:
        other = other_q(t*Q(2)**k)
        weights[k] = width((h, j, k), other, z)
    c = 2*sqrt_interval(2*K.inv())*(reciprocal(b)-reciprocal(a))
    unweighted = c*(x*t*small_log(as_interval(2))).inv()
    b4 = weights[-2]*weights[2]
    b2 = b4*weights[-1]*weights[1]
    return z, b2, b4, 2*b2*unweighted, b4*unweighted


# Rational centers. Height radius 1e-13, probability radius 1e-7
# (integers exact), coefficient radius .005 except 1e-5 at P6.
RESULTS = {
    (5, 0): (".2173830929406", "1", "1", "577211.390", "288605.695"),
    (6, 0): (".2174705905135", "1", "1", "638853.412578", "319426.706289"),
    (7, 0): (".2172976716546", ".19359016", "1", "2720.580", "7026.649"),
    (8, 0): (".2170438653202", "0", ".29464683", "0", "377.449"),
    (6, 5): (".2172383354622", ".79807933", "1", "-166718.033", "-104449.537"),
    (7, 5): (".2172329506978", "1", "1", "-192729.915", "-96364.958"),
}


def verify():
    last_price()
    assert rate("1.19").hi < 8*rate("1.07").lo
    expected = {(h, 0) for h in range(5, 11)}
    expected |= {(h, j) for h in PRICES for j in PRICES if j <= h}
    assert len(CENTERS) == len(expected) == 42
    assert {(h, j) for h, j, _, _ in CENTERS} == expected
    found = {}
    for h, j, u, v in CENTERS:
        data = isolate(h, j, Q(u), Q(v))
        if data is None:
            continue
        result = contributions(h, j, data)
        found[h, j] = result
        eps = Q("1e-5") if (h, j) == (6, 0) else Q(".005")
        radii = [Q("1e-13"), Q("1e-7"), Q("1e-7"), eps, eps]
        for w, s, rad in zip(result, RESULTS[h, j], radii):
            if s in ("0", "1"):
                assert w.lo == w.hi == int(s)*B
            else:
                w.inside(Q(s)-rad, Q(s)+rad)
                if rad == eps and abs(Q(s)) > 1:
                    assert 2*rad < Q(".0001")*(abs(Q(s))-rad)
        name = f"G{h}{j}" if j else f"P{h}"
        print(name, *RESULTS[h, j])
    assert found.keys() == RESULTS.keys()
    for key, (z, *_) in found.items():
        if key == (8, 0):
            z.inside(".216897", ".217150")
        else:
            z.inside(".217151", ".217507")
        for other, (y, *_) in found.items():
            if other != key:
                assert z.hi < y.lo or y.hi < z.lo
    for i in [3, 4]:
        largest = found[6, 0][i]
        assert all(w[i].magnitude() < largest.lo
                   for key, w in found.items() if key != (6, 0))
    print("36 grid pairs and 7 exact fills checked, P6 uniquely largest for both")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()

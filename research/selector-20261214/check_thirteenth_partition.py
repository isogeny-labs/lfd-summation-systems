"""Exact residue partition at the thirteenth comparison. Integer output bounds in millionths."""

from collections import Counter
from fractions import Fraction


def require(condition):
    if not condition:
        raise AssertionError


ORDINARY = {
    64: {25: 24810850, 27: 24813321},
    128: {19: 24807174, 23: 24804715, 29: 24811564, 41: 24815982,
          45: 24815741, 49: 24819075, 51: 24796952, 53: 24794560, 55: 24770238,
          57: 24777840, 59: 24818473, 61: 24817522},
    256: {35: 24813981, 47: 24817683, 81: 24819286, 93: 24812384,
          95: 24798565, 97: 24801100, 107: 24782490, 111: 24769190,
          113: 24775211, 115: 24766585, 117: 24796299, 125: 24813116},
    512: {191: 24807647, 223: 24756616, 225: 24761012, 235: 24787402,
          241: 24775969, 245: 24769936, 253: 24801561},
    1024: {171: 24815272, 509: 24798526},
}
# Delayed bounds apply at all finite deviations. Exact centers require
# separate comparisons or an explicit rank exception.
DELAYED = {
    (3, 1, 9): 24815834,
    (1, 3, 9): 24818696,
    (5, 1, 6): 24820324, (7, 1, 6): 24804444, (9, 1, 6): 24818991,
    (11, 1, 8): 24819708, (15, 1, 8): 24812264, (21, 1, 8): 24813341,
    (13, 1, 7): 24808884, (17, 1, 7): 24816993, (31, 1, 8): 24803531,
    (33, 1, 8): 24804317, (43, 1, 7): 24818271, (63, 1, 7): 24820352,
    (65, 1, 8): 24799548, (85, 1, 8): 24810894, (127, 1, 8): 24812434,
    (129, 1, 8): 24815307, (255, 1, 9): 24813581, (257, 1, 9): 24814507,
    (511, 1, 10): 24810287, (513, 1, 10): 24811193,
    (1023, 1, 11): 24810747, (1025, 1, 11): 24811281,
}
PENDING = {(1, 1, 10)}


def partition():
    ordinary = ORDINARY
    pending = PENDING
    bounds = list(DELAYED.values()) + [u for row in ordinary.values() for u in row.values()]
    require(0 < min(bounds) <= max(bounds) <= 24821200)
    require(Fraction(24821200, 10**6) < Fraction(49643, 2000))
    groups = [('ordinary', p, 1, m) for m in ordinary for p in ordinary[m]]
    groups += [('delayed', p, q, 2 << d) for p, q, d in DELAYED]
    groups += [('pending', p, q, 2 << d) for p, q, d in pending]
    table = {}
    for kind, p, q, m in groups:
        require(4096 % m == 0 and 0 < p < m//2 and p % 2 == q % 2 == 1)
        for sign in (-1, 1):
            start = sign*p*pow(q, -1, m) % m
            for r in range(start, 4096, m):
                require(r not in table)
                table[r] = kind, p, q, m
    for r in range(1, 4096, 2):
        hits = [(k, p, q, m) for k, p, q, m in groups if q*r % m in (p, m-p)]
        require(len(hits) == 1 and table[r] == hits[0] == table[4096-r])
    counts = Counter(row[0] for row in table.values())
    target = (1536, 508, 4)
    require(tuple(counts[key] for key in ("ordinary", "delayed", "pending")) == target)
    print("ordinary, delayed, pending", target)
    return table


def lift_transitions():
    count = 0
    for m, row in ORDINARY.items():
        for p in row:
            for t in range(2*m):
                b, d = divmod(t % m, m//2)
                for r in (p, p+m):
                    for i in (0, 1):
                        for k in (0, 1):
                            j = (d+i+k) % 2
                            child, parity = divmod(t-i+j+r*k, 2)
                            stored = ((d+b*(m//2)-i+j+p*k) % m)//2
                            require(parity == 0 and child % (m//2) == stored)
                            count += 1
    require(count == 165888)
    print(count, "ordinary lift transitions")


ENDPOINTS = {
    (2047, 1, 12): 24821443, (2049, 1, 12): 24821946,
}


def endpoint_lifts():
    # These refinements have their own slightly larger cap.
    require(max(ENDPOINTS.values()) <= 24822000)
    require(Fraction(24822000, 10**6) < Fraction(9929, 400))
    modulus = 8192
    counts = Counter()
    for r in range(1, modulus, 2):
        hits = [p for p, q, d in ENDPOINTS if (q*r) % (2 << d) in (p, (2 << d)-p)]
        tail = r % 4096 in (1, 4095)
        require(len(hits)+tail == int(r % 2048 in (1, 2047)))
        if tail:
            counts[1] += 1
        elif hits:
            counts[hits[0]] += 1
    require(counts == {2047: 2, 2049: 2, 1: 4})
    print("endpoint lifts and tail", counts)


def delayed_carries():
    # For a single change, the only history is h=0. The two
    # possible changes are selected by the unknown high digit xor k.
    count = 0
    for p, q, d in (*DELAYED, *ENDPOINTS):
        if p in (3, 5) or q == 3:  # multiple changes
            continue
        n = 1 << (d-1)
        require(q == 1)
        for u in range(n+p+1):
            # Realize both extreme decompositions u=s+x.
            for x in {max(0, u-p-1), min(n-1, u)}:
                s = u-x
                require(0 <= s <= p+1 and 0 <= x < n)
                for a in (0, 1):
                    t = x+n*a
                    for i in (0, 1):
                        for k in (0, 1):
                            j = (u+i+k) % 2
                            v, bit = divmod(s+t%2-i+j+p*k, 2)
                            require(bit == 0 and 0 <= v <= p+1)
                            require(v+t//2 == (u-i+j+p*k)//2 + (n//2)*a)
                            count += 1
    require(count == 148944 + 16*(4096+4098) - 32)
    print(count, "delayed carry checks")


if __name__ == "__main__":
    partition()
    lift_transitions()
    endpoint_lifts()
    delayed_carries()
    from check_eighth_classes import shifts
    shifts(1, 3, 9, 2)
    shifts(3, 1, 9, 4)

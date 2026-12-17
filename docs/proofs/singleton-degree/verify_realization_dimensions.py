"""Exact finite checks for Dimensions of joint realization sets."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def counts():
    checked = 0
    for n in range(1, 11):
        for l in range(1, min(n, 4)+1):
            groups = defaultdict(set)
            for u in product((0, 1), repeat=n):
                c = Counter((u+u)[i:i+l] for i in range(n))
                groups[tuple(sorted(c.items()))].add(u)
            for hist, words in groups.items():
                # Smaller periods contribute each rotation with multiplicity.
                rotations = Counter(u[i:]+u[:i] for u in words for i in range(n))
                assert set(rotations) == words and set(rotations.values()) == {n}
                # Exponentiate n times the entropy inequality for this group.
                blocks, rem = divmod(n, l)
                den = prod(c**c for _, c in hist)
                assert len(words)**n * den**blocks <= 2**(n*rem)*n**(n*blocks)
                checked += 1
    print("cyclic marginal classes and entropy bounds", checked)


def schedules():
    # Binary exact pieces separated by connectors of length one or two.
    words = ("00", "01", "10", "11")
    multiset = words*2
    groups = defaultdict(set)
    for order in set(permutations(multiset)):
        schedule = tuple((1+int(u[0]), 2-int(u[0])) for u in order)
        x = "".join("0"*a+u+"0"*b for u, (a, b) in zip(order, schedule))
        pos = 0
        for (a, b), u in zip(schedule, order):
            assert x[pos+a:pos+a+2] == u
            pos += a+2+b
        assert pos == len(x) and x not in groups[schedule]
        groups[schedule].add(x)
    total = factorial(8)//(factorial(2)**4)
    assert sum(map(len, groups.values())) == total
    assert len(groups) <= 2**16
    largest = max(groups.values(), key=len)
    assert len(largest)*len(groups) >= total
    print("lists, schedules, largest injective group", total, len(groups), len(largest))
    return largest


def cylinders(family):
    # Test all prefix masses for products of the selected family and a second one.
    choices = [family, {"000", "010", "011"}, {"01", "11"}]
    data = ["".join(row) for row in product(*choices)]
    size = prod(len(group) for group in choices)
    assert len(set(data)) == size
    cuts = [0]
    for group in choices:
        lengths = {len(x) for x in group}
        assert len(lengths) == 1
        cuts.append(cuts[-1]+lengths.pop())
    for n in range(len(data[0])+1):
        frequencies = Counter(x[:n] for x in data)
        complete = sum(end <= n for end in cuts[1:])
        cap = Q(1, prod(len(group) for group in choices[:complete]))
        assert Q(max(frequencies.values()), size) <= cap
        if n in cuts:
            assert all(Q(v, size) == cap for v in frequencies.values())
    print("product words and prefix levels", size, len(data[0])+1)


def example():
    # 0 and 1 belong to B, symbol 2 is c.
    for n in range(2, 9):
        legal = []
        for u in product(range(3), repeat=n):
            changes = [i for i in range(1, n) if (u[i] == 2) != (u[i-1] == 2)]
            if len(changes) <= 1:
                legal.append(u)
        assert len(legal) == 2**n+1+2*sum(2**j for j in range(1, n))
        # Check the exact atom products behind H_n=H(t)+nt log(2).
        for m in (1, 2, 3):
            den = 4*2**n
            masses = [m]*2**n+[(4-m)*2**n]
            assert sum(masses) == den
            lhs = Q(den**den, prod(x**x for x in masses))
            rhs = Q(4**4, m**m*(4-m)**(4-m))**(2**n)*2**(m*n*2**n)
            assert lhs == rhs
    print("one-change language and mixture entropy identities through length 8")


if __name__ == "__main__":
    counts()
    cylinders(schedules())
    example()

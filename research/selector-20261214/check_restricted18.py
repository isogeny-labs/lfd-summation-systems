"""Partition and count the restricted octave from the rank 18 comparison."""
from functools import lru_cache
from fractions import Fraction

from check_row_products import require
from check_sixteenth import census
from check_thirteenth_partition import DELAYED, ORDINARY, partition


NEW = {(128, 49): 24808836, (128, 59): 24808253, (128, 61): 24807211,
       (256, 47): 24807535, (256, 81): 24809209}
OPEN = {(1, 3, 9), (5, 1, 6), (9, 1, 6), (11, 1, 8), (43, 1, 7)}


def classes():
    table = partition()
    omitted = set()
    bounds = []
    for r, (kind, p, q, m) in table.items():
        if kind == "ordinary":
            require(q == 1)
            bounds.append(NEW.get((m, p), ORDINARY[m][p]))
        elif kind == "delayed":
            key = p, q, m.bit_length()-2
            if key in OPEN:
                omitted.add(r)
            elif p in (17, 63):
                require((m, q) == (256, 1))
                k = min(r % 512, -r % 512)
                bounds.append({17: 24805303, 63: 24816512,
                               239: 24780191, 193: 24804068}[k])
            else:
                bounds.append(DELAYED[key])
    require((len(bounds), len(omitted), max(bounds)) == (1860, 184, 24816512))
    require(omitted == {r for r in range(1, 4096, 2)
                        if any((q*r-s*p) % (2 << d) == 0
                               for p, q, d in OPEN for s in (-1, 1))})
    require(sum(m//2*64**3 for m, _ in NEW) == 117440512)
    require(512*48**3 == 56623104)
    require(2*(128+63+1)*64**3 == 100663296)
    require((125*72+3102)*(6*12)**2*6*10**10 < 2**62)
    require(Fraction(24816600, 10**6)*Fraction(100000001, 100000000)
            < Fraction(1762, 71))
    print(len(bounds), "covered residues,", len(omitted), "unresolved deviations")
    return omitted


def boxes(omitted):
    groups = census()
    @lru_cache(None)
    def primitive(n):
        # Count numerators in each progression without modular inversion.
        # The omitted classes are invariant under common odd rescaling.
        total = 0
        for p, q, d in OPEN:
            modulus = 2 << d
            for y in range(1, n+1, 2):
                # q is 1 or 3. For q=3 solve q*x = ±p*y mod modulus
                # by selecting one of q consecutive lifts.
                for sign in (-1, 1):
                    a = sign*p*y % modulus
                    x = next((a+modulus*i)//q for i in range(q)
                             if (a+modulus*i) % q == 0)
                    total += (n+modulus-x)//modulus
        return total-sum(primitive(n//g) for g in range(3, n+1, 2))

    for n, expected in ((257, 1165), (8191, 1221885)):
        require(2*n < 2**16)
        hits = primitive(n)
        if n == 8191:
            require(hits == sum(sum(g) for r, g in groups.items() if r % 4096 in omitted))
        # Restore the five center pairs. Remove exactly the remaining
        # powers of two plus or minus 1 in the box.
        missing = [2**c+s for c in range(9, 16) for s in (-1, 1) if 2**c+s <= n]
        require(all(p % 4096 not in omitted for p in missing))
        require(all(p <= n and q <= n for p, q, d in OPEN))
        require(hits-len(OPEN)+len(missing) == expected)
        print(n, "excluded", expected, "centers", missing)


if __name__ == "__main__":
    boxes(classes())

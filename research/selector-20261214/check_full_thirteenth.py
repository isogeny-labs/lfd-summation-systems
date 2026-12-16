"""Assemble the thirteenth partition and audit the two new integer scalings.

Run the separate matrix verifiers for the upper and lower inequalities.
"""

from fractions import Fraction

from check_thirteenth_partition import DELAYED, ORDINARY, partition, require


def assembly():
    cap = Fraction(9929, 400)
    lower = Fraction(11493, 463)
    require(lower / cap == Fraction(4597200, 4597127) > 1)
    first_twelve = {1, 3, 5, 11, 21, 15, 17, 43, 7, 9, 65, 63}
    require(len(first_twelve) == 12 and 31 not in first_twelve)
    # Excluding the endpoint, these are exactly the delayed centers.
    ranked = {(p, 1) for p in first_twelve - {1}} | {(31, 1)}
    direct = {(2**c+s, 1) for c in range(7, 11) for s in (-1, 1)}
    direct.add((13, 1))
    caps = {pair: Fraction(248212, 10000) for pair in direct}
    caps.update({(33, 1): Fraction(12411, 500), (85, 1): cap,
                 (1, 3): Fraction(695, 28)})
    require(max(caps.values()) <= cap and ranked.isdisjoint(caps))
    require({(p, q) for p, q, _ in DELAYED} == ranked | set(caps))
    require(max(*DELAYED.values(), *(v for row in ORDINARY.values()
                                     for v in row.values())) < 10**6 * cap)
    table = partition()
    require(all((kind == 'pending') == (r % 2048 in (1, 2047))
                for r, (kind, *_) in table.items()))
    # Each nonendpoint in these residues has a finite c >= 11.
    # For exact signs the direct ranges end at 19, then use the signed test.
    require(all(r % 2048 in (1, 2047) for c in range(11, 20)
                for r in (2**c-1, 2**c+1)))
    for w in range(1, 16, 2):
        normalized = (-w if w & 2 else w) % 16
        require(((w >> 1 ^ w >> 2) & 1) == (w % 8 in (3, 5)))
        require((normalized % 8 == 1) == (w % 8 in (1, 7)))
    require(Fraction(124, 5) < cap)  # irrational bound
    print(len(caps), "other delayed centers, gap ratio", lower/cap)


def arithmetic():
    bound = 40_000_000
    total = 0
    for num, den, states, rays, choices in (
        (9929, 400, 32*10*32*8, 96, 4),
        (9929, 400, 32*10*32*12, 64, 8),
    ):
        require(Fraction(num, den) <= Fraction(9929, 400))
        require(num*104 < den*2583)
        top = 10**7 * num * 104
        right = top // (den * 2583)
        require(top == 10_326_160_000_000 < 2**44 and right <= 10**7)
        diff = 2583*right*bound + 104*16*10**7*(9*bound+8)
        require(diff < 2**63 and diff**2 < 2**127)
        matrices = states * rays * (rays+1) // 2
        total += choices*matrices
        print(rays, "rays,", matrices, "matrices,", choices*matrices,
              "comparisons, entry bound", diff)
    require(total == 3570401280)


if __name__ == "__main__":
    assembly()
    arithmetic()

"""Exact stage prices for large depths over an odd prime field."""

from check_transfer import add, require
from stage_scan import optimize_pivot
from stages import divide, monic_gcd, powers, residues


def valuation_two(n):
    return (n & -n).bit_length() - 1


def capped_sum(rank, length):
    """Sum min(2^j,rank) over 1 <= j <= length, with no depth-sized shift."""
    small = min(length, rank.bit_length() - 1)
    return (2 << small) - 2 + (length - small) * rank


class DepthLaw:
    """Precompute power ranks. The caller supplies an odd prime and monic pivot."""

    def __init__(self, p, prime):
        d = max(p, default=0)
        require(d >= 1 and p[d] == 1 and prime > 2 and prime % 2, "pivot or prime")
        require(all(j >= 0 and 0 < c < prime for j, c in p.items()), "coefficients")
        self.p = p.copy()
        self.prime = prime
        self.min_start = (d - 1).bit_length()
        self.bound = valuation_two(prime * prime - 1) - 1 + d.bit_length() - 1
        table = residues(p, self.bound, prime)
        self.grid_depth = next((i for i, x in enumerate(table) if x == {0: 1}), None)
        self.profile = tuple(powers(t, p, d, prime) for t in table)
        self.slope = self.profile[-1]

    def cutoff(self, start):
        """A sufficient bound on the first depth of the joint affine tail."""
        require(start >= self.min_start, "start")
        return max(
            self.bound + 1, start + 1, max(self.bound - 1, start) + self.min_start
        )

    def onset(self, start):
        """First k with affine prices and constant least divisor from k onward."""
        require(start >= self.min_start, "start")
        v = self.grid_depth
        if v is not None:
            mixed = v >= start + 2 and self.profile[v - 1] > 1
            return max(start + 1, v + int(mixed))

        def delay(rank):
            return max(1, (rank - 1).bit_length())

        first = start + delay(self.slope)
        for i in range(start + 1, self.bound):
            if self.profile[i] > self.slope:
                first = max(first, i + delay(self.profile[i]))
        return first

    def tail_extremes(self, k, start):
        """Return least and greatest minimizing divisors at or after onset.

        If k=start+1, all divisors between the extremes minimize.
        Otherwise only the extremes minimize.
        """
        require(k >= self.onset(start), "before affine tail")
        if self.grid_depth is not None:
            return self.p.copy(), self.p.copy()
        one = {0: 1}
        index = min(k, self.bound)
        grid = monic_gcd(
            self.p,
            add(residues(self.p, index, self.prime)[index], -1, one, self.prime),
            self.prime,
        )
        fixed = divide(self.p, grid, self.prime)
        common = monic_gcd(grid, fixed, self.prime)
        if k == start + 1:
            return one, divide(grid, common, self.prime)
        if grid != one and common == one:
            last = min(k - 1, self.bound)
            image = residues(fixed, last, self.prime)[last]
            if max(image, default=0) == 0:
                return one, grid
        return one, one

    def solve(self, k, start):
        """Minimum and least optimal omitted divisor, with unbounded k and start."""
        require(self.min_start <= start < k, "stage depths")
        if k <= self.bound:
            return optimize_pivot(self.p, k, start, self.prime)
        begin = max(start + 1, self.bound)
        if self.grid_depth is not None:
            return sum(self.profile[start + 1 : self.bound]) + (
                k - begin
            ) * self.slope, self.p.copy()
        cost = 1 + capped_sum(self.slope, k - begin)
        for i in range(start + 1, self.bound):
            # k-i may have millions of bits. Avoid expanding 2^(k-i).
            cost += min(self.profile[i], 1 << min(self.min_start, k - i))
        return cost, {0: 1}

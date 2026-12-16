"""Exact stage prices for large depths over an odd prime field."""

from check_transfer import require
from stage_polynomial import chain, grid_parts, scan
from stages import divide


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
        self.table = chain(self.p, self.bound, prime)
        self.grid_depth = next(
            (i for i, mu in enumerate(self.table) if mu == {1: 1, 0: prime - 1}), None
        )
        self.profile = tuple(map(max, self.table))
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
        grid, optional = grid_parts(self.table, index, self.prime)
        if k == start + 1:
            return one, optional
        if grid != one and grid == optional:
            last = min(k - 1, self.bound)
            fixed = divide(self.p, grid, self.prime)
            if max(chain(fixed, last, self.prime)[-1]) == 1:
                return one, grid
        return one, one

    def full_onset(self, start):
        """First affine depth with the entire minimizing set fixed."""
        first = self.onset(start)
        if self.grid_depth is not None:
            return first
        grid, optional = grid_parts(self.table, self.bound, self.prime)
        terminal = first == start + 1
        if self.slope != 2 or grid == {0: 1} or grid != optional:
            if terminal and self.tail_extremes(first, start)[1] != {0: 1}:
                return first + 1
            return first
        # Exactly two eventual minimizers. Determine the last grid entry.
        table = chain(grid, self.bound, self.prime)
        v = table.index({1: 1, 0: self.prime - 1})
        if not terminal or v > first:
            return max(first, v)
        # At the terminal-only depth all divisors of grid minimize.
        # There are only two iff grid is a single Frobenius orbit.
        if v == 0:
            return first
        same_order = table[v - 1] == {1: 1, 0: 1}
        q = self.prime
        c = valuation_two(q * q - 1) - 1
        degree = 1 if v <= valuation_two(q - 1) else 1 << max(1, v - c)
        return first if same_order and max(grid) == degree else first + 1

    def solve(self, k, start):
        """Minimum and least optimal omitted divisor, with unbounded k and start."""
        require(self.min_start <= start < k, "stage depths")
        if k <= self.bound:
            return scan(self.table, k, start, self.prime)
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

"""Check a lower bound for every admissible three-bit seam."""
from functools import lru_cache
from itertools import product

from check_row_joins import matrix
from check_width3_guard import det, require
from check_row_products import matrices

A = [matrix(3, i) for i in range(8)]
C = (12, 29, 6, 4) + (0,)*5
W = (1, 2, 5, 10, 10, 5, 2, 1)


def positive(weights, threshold, shifts):
    # Add 2s(X00 X11 - X01 X10) on X with entries f_i z_j.
    cols = list(zip(*A))
    gram = [[sum(w*x*y for w, x, y in zip(weights, ci, cj))
             - threshold*(i == j) for j, cj in enumerate(cols)]
            for i, ci in enumerate(cols)]
    for s in shifts:
        test = [row[:] for row in gram]
        for i, sign in enumerate((1, -1, -1, 1)):
            test[i][3-i] += sign*s
        if all(det([row[:k] for row in test[:k]]) > 0 for k in (1, 2, 3, 4)):
            return True
    return False


@lru_cache(None)
def floor(weights):
    for t in (29, 23, 12, 6, 4, 2):
        if positive(weights, t, (-35, 36, 73, 102)):
            return t
    return 0


def check():
    require(tuple(A) == matrices(3))
    for d in range(4):
        ok = 0
        for mask in range(1 << (8-d)):
            left = [0]*8
            right = [0]*8
            for j in range(8-d):
                if mask >> j & 1:
                    left[j+d] = 16
                else:
                    right[j] = 16
            require(floor(tuple(left)) + floor(tuple(right)) >= C[d])
            ok += 1
        print(d, ok)
    for h in range(-1, 9):
        weights = [C[abs(i-h)]*W[i] for i in range(8)]
        prev = max(W[i] for i in range(8) if abs(i-h) <= 1)
        s = [106, 141, 520, 794, 1661][min(h, 7-h)+1]
        require(positive(weights, 64*prev, [s]))
    # Verify both signs and the update of the incoming carry. The positive
    # sign uses incoming carry zero on the first row, then one thereafter.
    checks = 0
    for sign in (-1, 1):
        new = int(sign == 1)
        for previous in range(8):
            for outgoing in range(new-1, new+2):
                h = 8*new-sign*previous-outgoing
                require(-1 <= h <= 8)
                index = previous if sign < 0 else 7-previous
                require(abs(h-index) <= 1 and W[index] == W[previous])
                for b in range(8):
                    for v in range(8):
                        u = v+b-h
                        if 0 <= u < 8:
                            require(sign*previous+outgoing+b-u+v == 8*new)
                            checks += 1
    require(3*25**6 < 16*2**26)
    print("Ten offsets and", checks, "admissible guard triples passed")


@lru_cache(None)
def triples(sign, previous, carry):
    # Enumerate by the full carry equation, without using h or the overlap.
    return [(u, v, b) for u, v, b in product(range(8), repeat=3)
            if sign*previous+carry+b-u+v == 4*(1+sign)]


def paths(sign):
    """Two data rows of width one, starting with previous x zero."""
    for y, i, z, j in product(range(2), repeat=4):
        other = i ^ y
        second = (j, j ^ y ^ z, z)
        if sign == 1:
            second = (second[1], j, 1-z)
        a, b, x = second
        second_total = x+sign*y+(sign+1)//2-a+b
        require(second_total % 2 == 0)
        yield (i, other, y), second, (y-i+other)//2, second_total//2


def merge(lo, guard, hi):
    return tuple(a+2*g+16*b for a, g, b in zip(lo, guard, hi))


def assembled():
    for sign, expected in ((-1, 544), (1, 480)):
        seen = set()
        for lo, hi, carry, _ in paths(sign):
            for g in triples(sign, 0, carry):
                a, b, x = merge(lo, g, hi)
                require((a-b-(1+16*sign)*x) % 32 == 0)
                require((a, b, x) not in seen)
                seen.add((a, b, x))
        require(len(seen) == expected)
    count = 0
    for left, right in product(paths(-1), repeat=2):
        for first in triples(-1, 0, left[2]):
            a, b, x = merge(left[0], first, right[0])
            require((a-b-x) % 32 == 0)
            for second in triples(-1, first[2], left[3]):
                u, v, y = merge(left[1], second, right[1])
                require((u-v-y+x) % 32 == 0)
                count += 1
    require(count == 372096)
    print("544 and 480 delayed paths and", count, "rectangular joins passed")


if __name__ == "__main__":
    check()
    assembled()

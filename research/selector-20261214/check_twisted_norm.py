"""Exact finite tests of twisted row kernels."""

from fractions import Fraction

from check_row_products import correlation, data, require


TRIAL_SCALE = 1 << 25


def ceil_fraction(x):
    return -(-x.numerator // x.denominator)


def bounds(c, v, u, direct=False):
    # The tested operator is P_u(y,x)=v[x]*C(u*(x-y)).
    # Its diagonal conjugate is the symmetric weighted kernel.
    q = len(v)
    require(q == len(c) and min(v) > 0 and min(c) > 0)
    kernel = [c[(u*i) % q] for i in range(q)]
    require(all(kernel[i] == kernel[-i] for i in range(q)))
    # Every cyclic coefficient is at most max(c)*sum(v)*max(F).
    # The same is true before folding since all terms are nonnegative.
    size = max(c)*sum(v)*TRIAL_SCALE
    width = (size.bit_length()+7)//8
    require(size < 1 << (8*width))

    def pack(words):
        return int.from_bytes(b''.join(x.to_bytes(width, 'little') for x in words), 'little')

    A = pack(kernel)
    shift = 8*width*q
    mask = (1 << shift)-1
    F = [1]*q
    for step in range(4):
        require(0 < min(F) <= max(F) <= TRIAL_SCALE)
        z = [x*y for x, y in zip(v, F)]
        product = A*pack(z)
        cyclic = (product & mask)+(product >> shift)
        raw = cyclic.to_bytes(width*q, 'little')
        result = [int.from_bytes(raw[j:j+width], 'little')
                  for j in range(0, len(raw), width)]
        require(0 < min(result) and max(result) <= size)
        for y in (range(q) if direct else (0, q//3, q-1)):
            require(result[y] == sum(z[x]*c[(u*(x-y)) % q] for x in range(q)))
        if step < 3:
            top = max(result)
            F = [x*TRIAL_SCALE//top for x in result]
    # The first three products merely propose a vector.
    ratios = [Fraction(x, y) for x, y in zip(result, F)]
    return min(ratios), max(ratios)


def twists(m):
    q = 1 << m
    v = data(m)[0]
    low, high = correlation(m, False), correlation(m, True)
    require(all(0 < a <= b for a, b in zip(low, high)))
    # Both integer correlation tables have the same scale SCALE**2.
    lower = bounds(low, v, 1, m <= 6)[0]
    worst = Fraction(0)
    count = 0
    for u in range(3, q//2, 2):
        upper = bounds(high, v, u, m <= 6)[1]
        require(10000*upper < 9997*lower)
        if upper > worst:
            worst = upper
            arg = u
        count += 1
    require(count == q//4-1 and arg == q//2-1)
    factor = ceil_fraction(10**6*worst/lower)
    require(factor == (999636, 999190, 999267, 999117,
                       999172, 999133, 999162, 999151)[m-3])
    print(f"m={m}: {count} twists up to sign, worst checked factor {factor}/1000000 at u={arg}")
    return count


def synthetic():
    # Not the selector word norms. The example shows why the generic
    # Gram structure, complement symmetry and neighbor bounds alone
    # do not suffice for a proof of the conjectured ordering.
    W = [6, 3, 4, 4, 4, 4, 3, 6]
    v = [x*x for x in W]
    require(W == W[::-1] and W[0] == max(W))
    require(all(W[i] <= 2*W[i-1] and W[i-1] <= 2*W[i] for i in range(8)))
    C = [sum(W[j]*W[j-t] for j in range(8)) for t in range(8)]
    require(C == [154, 144, 140, 145, 144, 145, 140, 144])

    def test(u):
        def apply(f):
            return [sum(v[x]*C[(u*(x-y)) % 8]*f[x] for x in range(8))
                    for y in range(8)]
        F = apply(apply([1]*8))
        ratios = [Fraction(a, b) for a, b in zip(apply(F), F)]
        return min(ratios), max(ratios)

    upper = test(1)[1]
    lower = test(3)[0]
    require(upper == Fraction(2799864804107, 125412249))
    require(lower == Fraction(5520401964584, 247260719))
    require(upper < 22326 < lower)
    print(f"synthetic: norm(1) <= {upper} < 22326 < {lower} <= norm(3)")


if __name__ == '__main__':
    synthetic()
    checked = sum(twists(m) for m in range(3, 11))
    require(checked == 502)
    print(checked, "nontrivial twists up to sign")

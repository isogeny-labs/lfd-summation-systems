"""Check both exact-center sequences after the two-delay reduction."""

from functools import lru_cache
from itertools import product
from sys import argv


def require(condition):
    if not condition:
        raise ArithmeticError("exact-center check failed")


def image(bit, v):
    x, y = v
    return (y-2*x, y) if bit else (x, x-2*y)


def reflect(bit, v):
    return v[::-1] if bit else v


@lru_cache(None)
def columns(i, j, k, parent, child):
    """Check linear maps on a basis, before any ray interpolation."""
    # The packed parent uses (X,JY,Z) with a common J if complemented.
    # Its digit triple is complemented exactly when the parent is.
    a, b, d = i ^ parent, j ^ parent, k ^ parent
    flip = parent ^ child
    for v in ((1, 0), (0, 1)):
        x = reflect(parent, v)
        y = x[::-1]
        require(reflect(flip, image(a, x)) == reflect(child, image(i, v)))
        require(reflect(flip, image(1-b, y)) == reflect(1-child, image(j, v)))
        require(reflect(flip, image(d, x)) == reflect(child, image(k, v)))

    # An arbitrary symmetric form has three coefficients. Test each one
    # on vectors that determine the output form, including its mixed term.
    for form in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        r, s, t = form[::-1] if flip else form
        pushed = ((4*r, -2*(r+s), r+2*s+t) if d else
                  (r+2*s+t, -2*(s+t), 4*t))
        for x, y in ((1, 0), (0, 1), (1, 1)):
            u, v = reflect(flip, image(d, (x, y)))
            require(pushed[0]*x*x + 2*pushed[1]*x*y + pushed[2]*y*y ==
                    form[0]*u*u + 2*form[1]*u*v + form[2]*v*v)


def transitions(p):
    states = (p+1)//2
    count = 0
    words = list(product((0, 1), repeat=3))
    for target in range(p+1):
        parent = int(target >= states)
        t = min(target, p-target)
        require(0 <= t < states)
        seen = set()
        for i, j, k in words:
            v, remainder = divmod(target-i+j+p*k, 2)
            if remainder:
                continue
            require(0 <= v <= p and 2*v+i-j-p*k == target)
            require((p-target)-(1-i)+(1-j)+p*(1-k) == 2*(p-v))
            require(target-(1-j)+(1-i)+p*k == 2*v)
            # Compare with the packed loop over the independent digits.
            a, d = i ^ parent, k ^ parent
            b = (t+a+d) % 2
            require(b == (j ^ parent) and (t+1-b+d) % 2 == 1-a)
            raw = (t-a+b+p*d)//2
            flip = int(raw >= states)
            stored = p-raw if flip else raw
            child = int(v >= states)
            require(0 <= stored < states and stored == min(v, p-v))
            require(flip == (parent ^ child))
            columns(i, j, k, parent, child)
            seen.add((a, d))
            count += 1
        require(len(seen) == 4)
    require(count == 4*(p+1))
    return count


@lru_cache(None)
def primitive(n):
    """Ordered coprime positive odd pairs of sum at most 2n."""
    # At sum 2j there are j odd pairs. Group the nonprimitive ones
    # by their exact odd gcd d, leaving a primitive pair of sum ≤ 2n/d.
    return n*(n+1)//2 - sum(primitive(n//d) for d in range(3, n+1, 2))


def check(first=12, last=16):
    require(12 <= first <= last)
    total = 0
    for c in range(first, last+1):
        for sign in (-1, 1):
            p = (1 << c)+sign
            require(p % 2 == 1 and (1 << c) <= p+1 < (1 << (c+1)))
            total += transitions(p)
    print(total, "full target branches checked")
    # The two-delay reduction leaves only ratios equal up to sign to
    # 1 ± 2^c. These are integers, so a reduced positive pair has q=1.
    # At the next c the smaller sum is 2^c, doubling at every later c.
    if first == 12:
        lower = 1 << (last+1)
        require((1 << last)+2 < lower)
        pairs = primitive((lower-1)//2)
        if last == 16:
            require(lower == 131072 and pairs == 1740638809)
        print(pairs, "reduced positive odd pairs of sum below", lower)
        print("Conditional on the center bounds, first remaining pair",
              (lower-1, 1), "with sum", lower)


if __name__ == "__main__":
    args = list(map(int, argv[1:]))
    check(*(args*2 if len(args) == 1 else args))

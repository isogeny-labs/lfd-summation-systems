"""Rational checks for logarithmic laws of endpoint profiles."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def log_bracket(x):
    # Twice the atanh series, bounding all later denominators by the first.
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    n = 16
    total = sum(2*z**j/j for j in range(1, 2*n, 2))
    tail = 2*z**(2*n+1)/((2*n+1)*(1-z*z))
    return total, total+tail


def log_bounds(x):
    assert x >= 1
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    return tuple(k*a+b for a, b in zip(log_bracket(Q(2)), log_bracket(x)))


def bias():
    lo = Q(255, 512)/(Q(3, 2)+Q(4, 3*128**2)*Q(257, 512))
    hi = Q(257, 512)/Q(3, 2)
    roofs = []
    for w, lower, upper in [(128, 10511, 10519), (256, 11897, 11906)]:
        left = log_bounds(3*w*w/(4*hi))[0]
        right = log_bounds(3*w*w/(4*lo))[1]
        assert Q(lower, 1000) < left <= right < Q(upper, 1000)
        roofs.append((left, right))
        print("next weight", w, "roof strictly between", lower, "and", upper,
              "in thousandths")
    (a, b), (c, d) = roofs
    assert Q(5307, 10000) < c/(c+b) < d/(d+a) < Q(5312, 10000)
    print("time fraction for 256 strictly between 5307/10000 and 5312/10000")


def check_prefixes():
    # Exhaust periodic prefixes in binary surroundings up to radius two.
    count = 0
    for size in range(1, 5):
        for word in product((0, 1), repeat=size):
            for m in range(1, 3*size+1):
                for ends in product((0, 1), repeat=4):
                    data = ends[:2]+(word*3)[:m]+ends[2:]
                    discrepancy = Q(0)
                    for j in (1, 2):
                        # Each test takes values +/-1 and sees both ends.
                        def test(at, i):
                            return 1 if at(i-j) == at(i+j) else -1
                        observed = sum(test(data.__getitem__, i)
                                       for i in range(2, 2+m))
                        cyclic = sum(test(lambda h: word[h % size], i)
                                     for i in range(size))
                        error = abs(observed-Q(m*cyclic, size))
                        assert error <= 2*size+4*j
                        discrepancy += error/2**j
                    assert discrepancy <= 2*size+8
                    count += 1
    print("periodic prefix and boundary fixtures", count)


def stages():
    # Small binary illustration of (4), including every cut inside a marker.
    markers = [()] + [tuple(x for w in product((0, 1), repeat=2*k+1) for x in w)
                      for k in range(1, 5)]
    words = [(), (0,), (0, 1), (0, 1, 1), (1,)]
    length = ones = 0
    for k in range(1, 4):
        def cost(i):
            return 2*len(markers[i])+2*len(words[i])+8
        target = max(k*(2*length+cost(k)), (k+1)*cost(k+1))
        word, marker = words[k], markers[k]
        l = len(word)
        copies = max(1, (target-length-len(marker)+l-1)//l)
        prev, base = length, ones
        for m, symbol in enumerate(marker+word*copies, 1):
            ones += symbol
            length += 1
            # Compare the count with old data plus m times the periodic mean.
            assert abs((ones-base)*l-m*sum(word)) <= l*cost(k)
            if k > 1:
                assert k*cost(k) <= length
        assert length >= target and (copies == 1 or length-l < target)
        assert length >= k*(2*prev+cost(k))
        assert k*abs(ones*l-length*sum(word)) <= 2*length*l
    print("three stages, all prefix cuts checked", length)


if __name__ == "__main__":
    bias()
    check_prefixes()
    stages()

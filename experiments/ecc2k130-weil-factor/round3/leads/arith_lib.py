"""Shared pure-Python exact-integer helpers for the round-3 lead re-audit.

No external dependency, no CAS.  Exact integer arithmetic only.
"""
import random


# ---------------------------------------------------------------- primality
def is_probable_prime(n, rounds=40):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small + [random.randrange(2, n - 1) for _ in range(rounds)]:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    while True:
        x = random.randrange(2, n)
        y, c, d = x, random.randrange(1, n), 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def factor(n, limit=None):
    """Full factorisation (trial division then Pollard rho).  Returns a dict."""
    out = {}
    n = abs(n)
    for p in range(2, 100000):
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n == 1:
        return out
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        d = pollard_rho(m)
        stack += [d, m // d]
    return out


def pocklington_certificate(n, helper_factors):
    """Pocklington: if F | n-1, F > sqrt(n), and for every prime q | F there is
    a with a^(n-1) = 1 and gcd(a^((n-1)/q) - 1, n) = 1, then n is prime.
    `helper_factors` is a dict of a *partial* factorisation of n-1 that is used
    as F.  Returns (ok, F, witnesses)."""
    F = 1
    for q, e in helper_factors.items():
        F *= q ** e
    if (n - 1) % F != 0:
        return False, F, {}
    if F * F <= n:
        return False, F, {}
    wit = {}
    for q in helper_factors:
        found = None
        for a in range(2, 200):
            if pow(a, n - 1, n) != 1:
                continue
            if gcd(pow(a, (n - 1) // q, n) - 1, n) == 1:
                found = a
                break
        if found is None:
            return False, F, wit
        wit[q] = found
    return True, F, wit


# ---------------------------------------------------------------- symbols
def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


# ---------------------------------------------------------------- Lucas
def lucas_UV(k):
    """U_k, V_k for x^2 + x + 2 (alpha+beta = -1, alpha*beta = 2):
    U_0=0, U_1=1, U_{n+1} = -U_n - 2 U_{n-1};  V_0=2, V_1=-1, same recursion.
    U_k = (alpha^k - beta^k)/(alpha - beta),  V_k = alpha^k + beta^k = t_k."""
    u0, u1 = 0, 1
    v0, v1 = 2, -1
    for _ in range(k):
        u0, u1 = u1, -u1 - 2 * u0
        v0, v1 = v1, -v1 - 2 * v0
    return u0, v0


def t_sequence(n):
    """t_k = alpha^k + beta^k for k = 0..n."""
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t[:n + 1]


# ---------------------------------------------------------------- polys
def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def poly_divmod(a, b):
    """Exact division of integer polynomials (b monic-ish: leading coeff must
    divide).  Lists are little-endian."""
    a = list(a)
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c, r = divmod(a[i + len(b) - 1], b[-1])
        assert r == 0, "non-exact division"
        q[i] = c
        for j, y in enumerate(b):
            a[i + j] -= c * y
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return q, a


def poly_eval(a, x):
    s = 0
    for c in reversed(a):
        s = s * x + c
    return s

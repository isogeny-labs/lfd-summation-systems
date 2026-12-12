"""Numerical checks for periodic.md with Python 3.10+ and assertions enabled."""
from math import cos, erfc, exp, factorial, fsum, log1p, log2, pi, sin, sqrt


def bernoulli(x):
    y = x % 1
    return y*y-y+1/6


def fourier():
    limit = 8192
    for j in range(-64, 65):
        x = j/64
        partial = fsum(cos(2*pi*h*x)/(pi*h)**2 for h in range(1, limit+1))
        assert abs(partial-bernoulli(x)) <= 1/(pi*pi*limit) + 1e-13
    print("Fourier grid", 129, "harmonics", limit)


def poisson(x):
    return [exp(-x)*x**j/factorial(j) for j in range(25)]


def remainder(a, tau):
    # Sum variances and log moduli over the two types of independent marks.
    s = 2**(a+1)
    e = s if tau == 0 else 0
    var = logmod = 0.
    t = 2*pi/(2*a+1)
    for mult, rate, equal in ((s*s//4-e//2, 2/s**2, False), (e, 1/s**2, True)):
        p = poisson(rate)
        r = [log2(factorial(j)) + equal*j for j in range(len(p))]
        mean = fsum(w*y for w, y in zip(p, r))
        var += mult*fsum(w*(y-mean)**2 for w, y in zip(p, r))
        # Real part minus one via half angles for small probabilities.
        re = -2*fsum(w*sin(t*y/2)**2 for w, y in zip(p, r))
        im = fsum(w*sin(t*y) for w, y in zip(p, r))
        logmod += mult*log1p(2*re + re*re + im*im)/2
    return var, logmod


def damping():
    for tau in (0, 1):
        for a in (4, 8, 16):
            s, b = 2**(a+1), 2*a+1
            v, logmod = remainder(a, tau)
            ratio = v * (s if tau == 0 else 2*s*s)
            assert abs(ratio-1) < 1/s
            for rho in (0.001, 0.05, 1.):
                k = round(rho*b*b/v)
                actual, normal = exp(k*logmod), exp(-2*pi*pi*k*v/(b*b))
                assert abs(actual-normal) < 0.03
                if rho == 0.05:
                    print("trace", tau, "a", a, "variance ratio", f"{ratio:.6f}",
                          "first harmonic", f"{actual:.6f}", "predicted", f"{normal:.6f}")


def cumulants(a, k):
    # In trace class one the means are identical.
    s = 2**(a+1)
    m, x = k*s*s//4, 2/s**2
    p = poisson(x)
    info = [x*log2(exp(1))-j*log2(x)+log2(factorial(j)) for j in range(len(p))]
    h = fsum(w*y for w, y in zip(p, info))
    v, c3, c4 = (fsum(w*(y-h)**r for w, y in zip(p, info)) for r in (2, 3, 4))
    return m*h, m*v, m*c3, m*(c4-3*v*v)


def loss_check():
    a = 16
    s, b = 2**(a+1), 2*a+1
    for k in (512, 2048, 8192):
        h, v, c3, c4 = cumulants(a, k)
        sd = sqrt(v)
        mu = k//2
        # Sum Poisson(k/2) weights about their mode. Beyond k the ratio is <1/2.
        weights = [0.]*(k+1)
        weights[mu] = 1.
        for j in range(mu, 0, -1):
            weights[j-1] = weights[j]*j/mu
        for j in range(mu+1, k+1):
            weights[j] = weights[j-1]*mu/j
        assert weights[-1]*b*(k+2) < 1e-25
        norm = fsum(weights)
        for phase in (0, 0.5):
            worst = 0.
            for offset in (-1, 0, 1):
                cut = mu+offset*round(sqrt(mu))-phase
                ell = mu*log2(exp(1))+b*cut
                base = b*fsum(p*max(j-cut, 0) for j, p in enumerate(weights))/norm
                w = (ell-h)/sd
                phi = exp(-w*w/2)/sqrt(2*pi)
                G = phi-w*erfc(w/sqrt(2))/2
                smooth = sd*(G+phi*(c3*w/(6*sd**3)+c4*(w*w-1)/(24*v*v)
                                     +c3*c3*(w**4-6*w*w+3)/(72*v**3)))
                periodic = -b*b*phi*bernoulli(phase)/(2*sd)
                # The error from deleting factorials is <= k/(2s^2) on the
                # positive part and <= k/(2bs^2) on the Bernoulli expectation.
                pad = k/(2*s*s)*(1+b*phi/(2*sd))+1e-8
                error = abs(base-smooth-periodic)+pad
                assert (base-smooth)*periodic > 0
                assert error < 0.1*abs(periodic)
                worst = max(worst, error)
            print("k", k, "phase", f"{phase:.1f}", "max padded error", f"{worst:.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    fourier()
    damping()
    loss_check()

"""Optional floating-point diagnostic for comparison.md, using NumPy >= 2.

This samples a local scale window and uses a truncated greedy allocation.
The directed checks in verify_comparison.py are independent of this script.
"""
import numpy as np


def greedy(q, x):
    loss = budget = 0.
    for i in range(12):
        mass = (1-q)*q**i*np.exp(-x*2**i)
        loss += x*2**i*mass
        budget += mass
    for j in range(1, 18):
        cap = -(1-q)*q**(-j)*np.expm1(-x/2**j)
        take = np.minimum(budget, cap)
        loss -= x*take/2**j
        budget -= take
    return loss


def width(u, i, z):
    rho = np.full_like(u, 1.11 if i == 8 else 1.156)
    for _ in range(5):
        rho -= (1-rho+rho*np.log(rho)-u/2**i)/np.log(rho)
    q = rho/2
    x = np.full_like(q, .31018 if i == 8 else .30726)
    # Locate the local peak with finite differences.
    for _ in range(4):
        a, b, c = [greedy(q, x+t) for t in [-1e-5, 0., 1e-5]]
        x -= .5e-5*(c-a)/(a+c-2*b)
    # If the peak is too low both endpoints stay at the peak.
    edges = []
    for y in [.29, .33]:
        inside = x
        outside = np.full_like(q, y)
        for _ in range(34):
            mid = (inside+outside)/2
            sel = greedy(q, mid) > z
            inside = np.where(sel, mid, inside)
            outside = np.where(sel, outside, mid)
        edges.append(inside)
    return np.log(edges[1]/edges[0])/np.log(rho)


if __name__ == "__main__":
    for eps in [1e-7, 1e-8, 1e-9]:
        u = 1.475468949487044+np.linspace(-3000, 3000, 8193)*eps
        z = .21738852203007988-eps
        density = width(u, 8, z)*width(u, 7, z)/(u*np.log(2))
        print(eps, np.trapezoid(density, u)/eps**2)

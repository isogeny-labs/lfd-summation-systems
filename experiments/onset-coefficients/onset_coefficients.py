#!/usr/bin/env python3
"""Onset coefficients c_m of thm:allm (2), recomputed from the formalized recursion.

c_m(a,b,t) is the coefficient of the top monomial prod_i x_i^(2^(m-1)-1) in
S_{m+1}(x_1, ..., x_m, t).  The paper's Part (2) needs c_m != 0; it is
kernel-checked only at m = 3 (CarryAllM.m3_onset).  paper/notes/carry-allm.tex
records c_4 and c_5 as computed by exact modular interpolation from its own
S_{m+1}.

This script recomputes them from the *formalized* definition instead: the
Sylvester-determinant recursion of formal/ICFallDegrees/SummationPolynomial.lean
(`Summation.S`) and formal/ICFallDegrees/SylvesterDet.lean (`Sylvester.res`),
which the pinned Mathlib forced in place of a resultant.  Everything is exact
arithmetic over a prime field; nothing is floating point and nothing is random
without a fixed seed.

Indexing follows the Lean module.  `S n` is the paper's S_{n+3} in n+3
variables; variable 0 is the slot that carries t in the generator and variables
1..n+2 are the m = n+2 summand variables.  The recursion is

    S (n+1) = res (2^(n+1)) 2 (liftP (S n)) (B3 n),

with A(Y) = S n (Y, v_2, ..., v_{n+3}) of formal degree 2^(n+1) in Y and
B(Y) = s3(a, b, v_1, Y, v_0) of formal degree 2.  The Sylvester matrix is the
one of `Sylvester.sylvester`: rows are indexed by the X-degree 0..N-1, the
first two columns hold X^i * A for i = 0, 1 and the remaining 2^(n+1) columns
hold X^j * B.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from typing import Dict, List, Sequence, Tuple

# Two Mersenne primes, as in the note's independent reproduction.
PRIMES = {"p61": (1 << 61) - 1, "p31": (1 << 31) - 1}

# Weights of the note: x_i and t have weight 1, a has weight 2, b has weight 3,
# and c_m is weighted homogeneous of weight m in (t, a, b).
def weighted_basis(m: int) -> List[Tuple[int, int, int]]:
    """Exponents (i, j, l) of t^i a^j b^l with i + 2j + 3l = m, ordered."""
    out = []
    for l in range(m // 3 + 1):
        for j in range((m - 3 * l) // 2 + 1):
            i = m - 2 * j - 3 * l
            out.append((i, j, l))
    return sorted(out, key=lambda e: (-e[0], e[1], e[2]))


def s3(a: int, b: int, x: int, y: int, z: int, p: int) -> int:
    """Semaev's S_3, exactly as `Summation.s3` expands it."""
    c2 = pow(x - z, 2, p)
    c1 = (-(2 * (x * x % p * z + a * x + x * z * z % p + a * z + 2 * b))) % p
    c0 = (pow(x * z - a, 2, p) - 4 * b * (x + z)) % p
    return (c2 * y % p * y + c1 * y + c0) % p


def det_mod(mat: List[List[int]], p: int) -> int:
    """Determinant by fraction-free-free Gaussian elimination over F_p."""
    n = len(mat)
    m = [row[:] for row in mat]
    det = 1
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col]:
                piv = r
                break
        if piv is None:
            return 0
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det % p
        inv = pow(m[col][col], p - 2, p)
        det = det * m[col][col] % p
        for r in range(col + 1, n):
            if m[r][col]:
                f = m[r][col] * inv % p
                row_r, row_c = m[r], m[col]
                for c in range(col, n):
                    row_r[c] = (row_r[c] - f * row_c[c]) % p
    return det % p


def lagrange_coeff_vector(nodes: Sequence[int], degree: int, p: int) -> List[int]:
    """lambda with sum_j lambda_j f(nodes_j) = [x^degree] f for deg f <= len(nodes)-1."""
    n = len(nodes)
    lam = [0] * n
    for j in range(n):
        # Basis polynomial prod_{i != j} (x - nodes_i) / (nodes_j - nodes_i).
        coeffs = [1]  # coefficients, lowest degree first
        denom = 1
        for i in range(n):
            if i == j:
                continue
            denom = denom * (nodes[j] - nodes[i]) % p
            new = [0] * (len(coeffs) + 1)
            for d, c in enumerate(coeffs):
                new[d] = (new[d] - c * nodes[i]) % p
                new[d + 1] = (new[d + 1] + c) % p
            coeffs = new
        lam[j] = coeffs[degree] * pow(denom, p - 2, p) % p
    return lam


class Summation:
    """S n over F_p for fixed curve parameters, with memoized evaluation."""

    def __init__(self, a: int, b: int, p: int, use_symmetry: bool = True):
        self.a = a % p
        self.b = b % p
        self.p = p
        self.use_symmetry = use_symmetry
        self.cache: Dict[Tuple[int, Tuple[int, ...]], int] = {}
        self.evals = 0

    def eval(self, n: int, w: Sequence[int]) -> int:
        assert len(w) == n + 3
        key_args = tuple(sorted(x % self.p for x in w)) if self.use_symmetry else tuple(
            x % self.p for x in w
        )
        key = (n, key_args)
        hit = self.cache.get(key)
        if hit is not None:
            return hit
        value = self._eval(n, [x % self.p for x in w])
        self.cache[key] = value
        return value

    def _eval(self, n: int, w: List[int]) -> int:
        p = self.p
        self.evals += 1
        if n == 0:
            return s3(self.a, self.b, w[2], w[1], w[0], p)
        degA = 1 << n  # formal degree of A = S (n-1) in the eliminated variable
        nodes = list(range(degA + 1))
        values = [self.eval(n - 1, [y] + list(w[2:])) for y in nodes]
        acoef = self._interpolate(nodes, values)
        c2 = pow(w[1] - w[0], 2, p)
        c1 = (-(2 * (w[1] * w[1] % p * w[0] + self.a * w[1] + w[1] * w[0] * w[0] % p
                     + self.a * w[0] + 2 * self.b))) % p
        c0 = (pow(w[1] * w[0] - self.a, 2, p) - 4 * self.b * (w[1] + w[0])) % p
        bcoef = [c0, c1, c2]
        size = degA + 2
        mat = [[0] * size for _ in range(size)]
        for row in range(size):
            for i in range(2):  # columns holding X^i * A
                d = row - i
                if 0 <= d < len(acoef):
                    mat[row][i] = acoef[d]
            for j in range(degA):  # columns holding X^j * B
                d = row - j
                if 0 <= d < 3:
                    mat[row][2 + j] = bcoef[d]
        return det_mod(mat, p)

    def _interpolate(self, nodes: Sequence[int], values: Sequence[int]) -> List[int]:
        """Coefficients of the interpolating polynomial, lowest degree first."""
        p = self.p
        n = len(nodes)
        out = [0] * n
        for j in range(n):
            coeffs = [1]
            denom = 1
            for i in range(n):
                if i == j:
                    continue
                denom = denom * (nodes[j] - nodes[i]) % p
                new = [0] * (len(coeffs) + 1)
                for d, c in enumerate(coeffs):
                    new[d] = (new[d] - c * nodes[i]) % p
                    new[d + 1] = (new[d + 1] + c) % p
                coeffs = new
            scale = values[j] * pow(denom, p - 2, p) % p
            for d, c in enumerate(coeffs):
                out[d] = (out[d] + c * scale) % p
        return out


def top_coefficient(m: int, a: int, b: int, t: int, p: int,
                    use_symmetry: bool = True) -> Tuple[int, int]:
    """[prod_i x_i^(2^(m-1)-1)] S_{m+1}(x_1, ..., x_m, t) over F_p, and the eval count."""
    n = m - 2
    degree = 1 << (m - 1)          # degree bound in each summand variable
    tau = degree - 1               # exponent of the top monomial
    nodes = list(range(degree + 1))
    lam = lagrange_coeff_vector(nodes, tau, p)
    sm = Summation(a, b, p, use_symmetry=use_symmetry)
    total = 0
    for idx in itertools.product(range(len(nodes)), repeat=m):
        weight = 1
        for j in idx:
            weight = weight * lam[j] % p
        if weight == 0:
            continue
        point = [t % p] + [nodes[j] for j in idx]
        total = (total + weight * sm.eval(n, point)) % p
    return total % p, sm.evals


def solve_weighted(m: int, p: int, points: Sequence[Tuple[int, int, int]],
                   use_symmetry: bool = True) -> Tuple[List[int], List[Tuple[int, int, int]]]:
    """Solve for the weighted coefficients of c_m from values at the given (a,b,t)."""
    basis = weighted_basis(m)
    rows, rhs = [], []
    for (a, b, t) in points:
        value, _ = top_coefficient(m, a, b, t, p, use_symmetry)
        rows.append([pow(t, i, p) * pow(a, j, p) % p * pow(b, l, p) % p for (i, j, l) in basis])
        rhs.append(value)
    sol = solve_mod(rows, rhs, p)
    return sol, basis


def solve_mod(rows: List[List[int]], rhs: List[int], p: int) -> List[int]:
    n = len(rows[0])
    aug = [row[:] + [r] for row, r in zip(rows, rhs)]
    piv_rows = []
    col = 0
    r = 0
    while r < len(aug) and col < n:
        piv = None
        for rr in range(r, len(aug)):
            if aug[rr][col]:
                piv = rr
                break
        if piv is None:
            col += 1
            continue
        aug[r], aug[piv] = aug[piv], aug[r]
        inv = pow(aug[r][col], p - 2, p)
        aug[r] = [x * inv % p for x in aug[r]]
        for rr in range(len(aug)):
            if rr != r and aug[rr][col]:
                f = aug[rr][col]
                aug[rr] = [(x - f * y) % p for x, y in zip(aug[rr], aug[r])]
        piv_rows.append(col)
        r += 1
        col += 1
    if len(piv_rows) < n:
        raise SystemExit("under-determined system: add more points")
    sol = [0] * n
    for i, c in enumerate(piv_rows):
        sol[c] = aug[i][n]
    return sol


def kappa_partition(m: int) -> int:
    """kappa_m by the partition formula of the note: 2^-m sum_pi (-2^m)^|pi| prod (2|B|-1)!."""
    from math import factorial
    from fractions import Fraction

    def partitions(items: List[int]):
        if not items:
            yield []
            return
        first, rest = items[0], items[1:]
        for smaller in partitions(rest):
            for i in range(len(smaller)):
                yield smaller[:i] + [[first] + smaller[i]] + smaller[i + 1:]
            yield [[first]] + smaller

    total = Fraction(0)
    for pi in partitions(list(range(m))):
        term = Fraction((-(2 ** m)) ** len(pi))
        for block in pi:
            term *= factorial(2 * len(block) - 1)
        total += term
    total /= 2 ** m
    assert total.denominator == 1, total
    return int(total)


def signed(value: int, p: int) -> int:
    """Lift to the symmetric residue range, so small integers print as themselves."""
    return value - p if value > p // 2 else value


def format_poly(sol: Sequence[int], basis: Sequence[Tuple[int, int, int]], p: int) -> str:
    names = []
    for coeff, (i, j, l) in zip(sol, basis):
        c = signed(coeff, p)
        if c == 0:
            continue
        mon = "".join(x for x in (f"t^{i}" if i > 1 else ("t" if i == 1 else ""),
                                  f"a^{j}" if j > 1 else ("a" if j == 1 else ""),
                                  f"b^{l}" if l > 1 else ("b" if l == 1 else "")) if x)
        names.append(f"{c:+d}*{mon}" if mon else f"{c:+d}")
    return " ".join(names) if names else "0"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--max-m", type=int, default=4, help="largest number of summands (default 4)")
    ap.add_argument("--prime", choices=sorted(PRIMES) + ["both"], default="both")
    ap.add_argument("--out", help="write the results as JSON to this path")
    ap.add_argument("--no-symmetry", action="store_true",
                    help="do not reuse evaluations across permuted points")
    args = ap.parse_args()

    primes = sorted(PRIMES) if args.prime == "both" else [args.prime]
    # Fixed, not random: four solve points and two check points, enough for weight 5.
    solve_points = [(1, 1, 1), (2, 3, 5), (7, 11, 13), (4, 9, 2), (6, 5, 3)]
    check_points = [(3, 2, 8), (10, 7, 6)]

    results: Dict[str, dict] = {}
    known = {2: "-2*(t^2+a)", 3: "-8*(5t^3+3at+6b)",
             4: "-16*(47t^4+84at^2-12bt-3a^2)",
             5: "-128*(1487t^5-365at^3+1545bt^2+318a^2t+57ab)"}
    for m in range(2, args.max_m + 1):
        entry: Dict[str, object] = {"summands": m, "top_exponent": (1 << (m - 1)) - 1,
                                    "note_closed_form": known.get(m)}
        per_prime = {}
        for name in primes:
            p = PRIMES[name]
            basis = weighted_basis(m)
            pts = solve_points[: len(basis)]
            sol, basis = solve_weighted(m, p, pts, use_symmetry=not args.no_symmetry)
            terms = {f"t^{i} a^{j} b^{l}": signed(c, p) for c, (i, j, l) in zip(sol, basis)}
            # Independent checks at points not used in the solve.
            checks = []
            for (a, b, t) in check_points:
                value, _ = top_coefficient(m, a, b, t, p, not args.no_symmetry)
                predicted = 0
                for c, (i, j, l) in zip(sol, basis):
                    predicted = (predicted + c * pow(t, i, p) * pow(a, j, p) * pow(b, l, p)) % p
                checks.append({"a": a, "b": b, "t": t, "computed": signed(value, p),
                               "from_closed_form": signed(predicted, p),
                               "agree": value == predicted})
            kappa_value, _ = top_coefficient(m, 0, 0, 1, p, not args.no_symmetry)
            per_prime[name] = {
                "prime": p,
                "solve_points": [list(x) for x in pts],
                "weighted_terms": terms,
                "printed": format_poly(sol, basis, p),
                "checks": checks,
                "c_m_at_0_0_1": signed(kappa_value, p),
            }
        entry["per_prime"] = per_prime
        entry["kappa_partition_formula"] = kappa_partition(m)
        entry["kappa_matches"] = all(
            per_prime[name]["c_m_at_0_0_1"] == entry["kappa_partition_formula"]
            for name in per_prime
        )
        entry["primes_agree"] = len({json.dumps(per_prime[n]["weighted_terms"], sort_keys=True)
                                     for n in per_prime}) == 1
        results[f"m{m}"] = entry
        print(f"m = {m}: c_{m} = {per_prime[primes[0]]['printed']}")
        print(f"        note:  {known.get(m, '(not recorded)')}")
        print(f"        c_{m}(0,0,1) = {entry['per_prime'][primes[0]]['c_m_at_0_0_1']}, "
              f"kappa_{m} = {entry['kappa_partition_formula']}, "
              f"match = {entry['kappa_matches']}, primes agree = {entry['primes_agree']}")
        for chk in per_prime[primes[0]]["checks"]:
            print(f"        check (a,b,t)=({chk['a']},{chk['b']},{chk['t']}): "
                  f"{'agrees' if chk['agree'] else 'DISAGREES'}")

    # The four-summand instances recorded in paper/notes/carry-allm.tex, with the
    # values that note reports, recomputed here from the formalized recursion.
    recorded = [
        {"name": "U1", "m": 4, "p": 2013265921, "a": 137549545, "b": 257513864,
         "t": 171427433, "note_value": 431449230},
        {"name": "U2", "m": 4, "p": 998244353, "a": 538530846, "b": 574242499,
         "t": 522220447, "note_value": 430513295},
        {"name": "P-m4k3-p193", "m": 4, "p": 193, "a": 167, "b": 167, "t": 116,
         "note_value": 164},
    ]
    instances = []
    for inst in recorded:
        value, _ = top_coefficient(inst["m"], inst["a"], inst["b"], inst["t"], inst["p"],
                                   not args.no_symmetry)
        row = dict(inst)
        row["computed"] = value
        row["agrees"] = value % inst["p"] == inst["note_value"] % inst["p"]
        row["nonzero"] = value % inst["p"] != 0
        instances.append(row)
        print(f"instance {inst['name']}: c_4 = {value} (note {inst['note_value']}), "
              f"agrees = {row['agrees']}, nonzero = {row['nonzero']}")

    kappas = {f"kappa_{m}": kappa_partition(m) for m in range(1, 9)}
    print("kappa_1..8 (partition formula):", kappas)
    if args.out:
        with open(args.out, "w") as fh:
            json.dump({"results": results, "kappa_1_to_8": kappas,
                       "recorded_instances": instances}, fh, indent=2)
            fh.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

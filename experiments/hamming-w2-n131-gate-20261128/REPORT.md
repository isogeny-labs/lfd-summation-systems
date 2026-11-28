# Weight-two Hamming ball at ECC2K-130: exact probability gate

## Scope and decision

The [matched degree-17/19 Hamming-ball screen](https://github.com/isogeny-labs/ml-cryptanalysis/blob/main/experiments/fb-koblitz-hamming-v2/report.md)
found an exploratory cost-per-relation advantage for a Frobenius-stable
weight-two ball. That *fixed weight* cannot transfer to ECC2K-130's
degree-131 field under the standard uniform-subgroup-target relation stream:
even with a free 131-target Frobenius orbit and all four torsion corrections,
the chance that one target orbit contains a two-summand relation is at most
\(2^{-91.811}\). Thus one expected hit needs at least \(2^{91.811}\)
independent target-orbit queries. This is a counting gate, not a solver timing
or a statement about balls whose weight grows with the field degree.

## Exact argument

Let \(H\) be the prime-order subgroup of ECC2K-130 with
\(r=680564733841876926932320129493409985129\). The exact order and the
degree-131 curve are independently recorded in the
[ECC2K-130 orbit audit](https://github.com/isogeny-labs/crypto-autoresearcher/blob/main/analysis/frobenius-orbit-ecc2k130/README.md).
The [Galbraith–Granger–Merz–Petit construction](https://pure-oai.bham.ac.uk/ws/files/104974339/On_Index_Calculus_Algorithms_for_Subfield_Curves.pdf)
motivates Frobenius-stable factor bases and orbit reduction. A normal-basis
Hamming ball of weight at most two contains exactly

\[
 B_2=\binom{131}{0}+\binom{131}{1}+\binom{131}{2}=8647
\]

abscissas. Each abscissa has at most two rational curve points, so any point
base supported on it has \(|F|\le 2B_2=17294\). For uniform \(R\in H\),
each ordered pair \((P,Q)\in F^2\) and each torsion correction \(T\) hits
at most one possible \(R=P+Q+T\). Therefore, by Markov's inequality,

\[
 \Pr[\exists P,Q,T:P+Q+T=R]\le \frac{4|F|^2}{r}
 \le\frac{4(2B_2)^2}{r}.
\]

Grant all 131 Frobenius conjugates of the target for free. The union bound
gives

\[
 \Pr[\text{orbit hit}]\le
 \frac{131\cdot4\cdot(2B_2)^2}{r}
 =2^{-91.811\ldots}.
\]

The four-torsion and 131-conjugate credits are deliberately generous: no
independence of their hit events is assumed. The bound uses no assumption
about distribution of pair sums; it is an average over a uniform subgroup
target. For independently sampled target orbits, the geometric waiting-time
expectation is at least the reciprocal of that upper bound.

## Size sensitivity

The [replay script](gate.py) computes the same generous two-summand bound
for several weights using exact integer binomial coefficients and the saved
subgroup order. Exponents are rounded for display only.

| Maximum weight | Abscissas | Lower bound on expected target-orbit queries for first hit |
|---:|---:|---:|
| 2 | 8,647 | \(2^{91.811}\) |
| 3 | 374,792 | \(2^{80.935}\) |
| 4 | 12,091,432 | \(2^{70.912}\) |
| 5 | 309,694,088 | \(2^{61.554}\) |
| 6 | 6,559,349,864 | \(2^{52.745}\) |

The [orbit audit](https://github.com/isogeny-labs/crypto-autoresearcher/blob/main/analysis/frobenius-orbit-ecc2k130/README.md)
prices the matched Frobenius-aware rho reference near \(2^{60.9}\)
iterations. At fixed weight two, the generous *first-relation* query bound
is about 31 bits above that reference before polynomial solving, relation
matrix construction, and verification. Weight five crosses that single-hit
screen but says nothing about total cost: its base and resulting linear
system are vastly larger. In particular, this calculation neither refutes
the measured small-field cost-per-relation effect nor proves that every
Hamming-ball construction is slow at degree 131.

The next meaningful experiment should change **arity and operating weight**
with a frozen end-to-end cost model before spending hours refining the
degree-17/19 weight-two constant. For the degree-131 orbit model, the
existing audit finds its two- and three-summand linear-algebra arms above
rho even under a free-solver assumption; the four-summand \(S_5\) arm is
the first with arithmetic headroom and needs an actual solver-cost test.

## Reproduction

```sh
python3 experiments/hamming-w2-n131-gate-20261128/gate.py
```

The exact integers and display exponents are saved in [results.json](results.json).

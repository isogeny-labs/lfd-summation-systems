# Selector bound beyond two summands

Evidence for Theorem "Selector bound for every number of summands"
(`thm:selectorm`) of `paper/curve-lfd-bounds.tex`, which states

```
LFD  <=  (m-1)k + min(k, m-1) + 1  =  min( mk+1, (m-1)k + m )
```

for the direct m-summand prime chain presentation. At `m = 2` this is the
kernel-checked `k+2` of `thm:selector`; for `k <= m-1` it is the chain
bound `mk+1`; for `k >= m` it is smaller by `k+1-m`.

The proof selects on the first `m-1` blocks and interpolates on one fibre
in the last. Two of its steps are checked here rather than proved.

## `check_fibres.py` -> `fibres.txt`

The argument needs, for every `alpha` in `mu_{2^k}^(m-1)`, that the fibre
`g(alpha, .)` is **not identically zero** and has at most `2^(m-1)` roots
in `mu_{2^k}`. At `m = 2` this follows from the discriminant identity in
the proof of `thm:selector`; beyond that it is a hypothesis of the theorem.

Run over 36 instances (`m = 2..6`, `k = 2..5`, `p = 97, 193, 7681`, planted
and random targets): **no fibre is identically zero in any instance**, and
the largest number of roots of any fibre is 3, against bounds `2^(m-1)` of
2 to 32. The check evaluates the generator on the whole grid `H^m` and
inspects each fibre directly; it does not use the closure.

## `check_univariate.py` -> `univariate.txt`

The argument closes each fibre with the one-block statement: a chain system
of depth `k` whose generator has chain degree `d` has `LFD <= d+1`.

Run at `k = 8` over `p = 65537` on random generators of ordinary degree 1
to 8 with no root in the subgroup (so the ideal is the unit ideal and the
LFD is the least `D` with `1` in `V_D`): `LFD = d+1` in every case, so the
statement holds and is tight. Here `d` is the largest popcount of an
exponent below the ordinary degree, which equals `floor(log2(D+1))`.

## What is not established here

The degree `2^(m-1)` of `S_{m+1}` in each variable is used by the proof and
is the same written step that `thm:allm` leaves outside the Lean kernel for
`m >= 4`. The bound itself is not formalized; see "Future directions" in
the manuscript.

Both scripts are deterministic (fixed seeds) and take under a minute each.
Run them from the repository root.

## Seven summands: attempted, not feasible here

A closure at `(m,k) = (7,2)` was attempted on 19 December 2026 with the
same engine, certificate rule and six-prime protocol as the `(6,2)` cell.
The space has `2^14 = 16,384` chain monomials against `2^12 = 4,096` at
`(6,2)`, a factor of four in the columns.

The first instance (`p = 97`, planted target) ran **1 h 17 min** and
reached **1.58 GB** resident without completing the degree-15 step, against
**12 seconds** for the whole `(6,2)` ladder. The run was stopped. No
seven-summand value is claimed, and none is recorded.

This is an infrastructure limit of the container used (15 GB, 4 cores), not
evidence about the system. The observed scaling from `(6,2)` is far worse
than the `n^3` a dense elimination would suggest, so the cost of `(7,2)`
should be measured rather than extrapolated before it is attempted again.

## `check_fibres_adversarial.py` -> `fibres-adversarial.txt`

Random sampling is the weakest possible test of a hypothesis whose failure
mode is degeneracy, so the fibre condition is also searched on the
degenerate loci rather than sampled off them:

- `t = 0`, which `thm:selectorm` does **not** exclude (unlike `thm:growth`);
- targets of order two, `t^3 + a t + b = 0`, i.e. `Y = 0`;
- `j = 0` (`a = 0`) and `j = 1728` (`b = 0`) curves;
- the carry-exceptional locus `c_3 = 5 t^3 + 3 a t + 6 b = 0` of `thm:allm`.

54 cases over `p = 97, 193, 257`, `m = 3, 4`, `k = 2, 3`: **no fibre is
identically zero in any of them**, and the largest root count is 4 against
bounds `2^(m-1)` of 4 and 8. Singular `(a,b)` are skipped, being outside
the theorem's hypotheses.

This does not prove the hypothesis. It does mean the obvious degeneracies
are not counterexamples, which random instances alone would not have shown.

### Does the faster engine change this?

The direct m-summand engine was sped up on the same day (intrinsic
AVX-512/AVX2 kernels, a 16-bit element path, a tiled cascade): **-12 %**
wall on the `k = 6` cell and **-17 %** on the closedness check. That does
not change the conclusion here. The `(7,2)` instance above had not finished
after 77 minutes, so a 12 % saving leaves it far outside a six-instance
protocol. The same recalibration puts the `m = 4`, `k = 5`, `D = 13` target
at about 505 GB, above every machine available, which is why that cell
stays unrun rather than merely untried.

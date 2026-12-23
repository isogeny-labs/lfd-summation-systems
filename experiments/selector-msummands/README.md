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
in the last. It is now **written out in full** in the paper's Appendix
"Proof of the selector bound for every number of summands"
(`app:selectorm`); the theorem has no hypothesis beyond nonsingularity of
the curve. The two steps that this directory once only checked are lemmas
there: the fibre polynomials never vanish identically (an induction through
the resultant recursion, Lemma `lem:fibrem`), and the one-block statement
holds for generators of **ordinary** degree at most `2^d` (Lemma
`lem:oneblock`). The scripts below remain as independent checks of the
proof's inputs and of the proof itself.

## `execute_proof.py` -> `execute_proof.txt`

Executes the proof with an enforced degree budget, in the manner of the
two-summand check `experiments/ic-bounds-upper/selector_bound_check.py`. A
row can only be created by the three operations the closure allows (the
generator at budget `D >= wt(g)`, a linear combination at one budget, the
product of a row of weight `<= D-1` with one chain variable), and every
creation asserts its budget. For every `alpha` in `mu^(m-1)`: `E_alpha g`
is built one chain variable at a time and compared with
`qbar_alpha E_alpha`; the fibre polynomial is checked to be nonzero of
degree `<= 2^(m-1)`; every row `w_j(h) E_alpha` of the one-block recursion
is built by the two identities of the proof and compared with its defining
value; the level-`k` rows are solved for the multiples of
`z_alpha = gcd(q_alpha, X^N - 1)`; the corrections (a), (b), (C1), (C2) are
built; and the row `w - pi(w)` of the final induction is built for
**every** monomial `w` of the group algebra and compared with `w - pi(w)`
for a projector `pi` computed from the roots of the fibre polynomials and
checked to agree with the identity on the zero set. Instances: `m = 2`
(`k = 2..7`, including `t` in `mu` and a coset base), `m = 3` (`k = 3, 4, 5`,
including `t` in `mu` and a coset base) and `m = 4` (`k = 4`), over
`p = 97, 193, 257`. All pass; the largest weight of any row multiplied by a
variable is `D - 1` within the budget `D`, as the proof requires. Rows
supported on one fibre are kept as `b (x) E_alpha` with `b` in the block-`m`
algebra; their weight is `wt(b) + wt(E_alpha)`, and `wt(E_alpha) = (m-1)k`
is measured directly for every `alpha`.

## `check_univariate_general.py` -> `univariate-general.txt`

Measures the one-block lemma at `k = 7` over `p = 257`: for every
`d <= 6`, random generators of ordinary degree exactly `2^d` and below with
prescribed numbers of roots in `mu_128` have exact `LFD <= d+1` in all 87
cases, with equality in all 27 cases of degree exactly `2^d`. Part B shows
that the chain weight alone does not bound the LFD: of 48 random generators
of chain weight `<= d` and ordinary degree above `2^d`, 22 exceed `d+1`,
by up to 3. Part C verifies the example of the paper's remark: over `F_17`
with `k = 4`, `q = 1 + X + X^4` has chain weight 1, one root in `mu_16`, and
LFD 3.

## `check_fibres.py` -> `fibres.txt`

The argument needs, for every `alpha` in `mu_{2^k}^(m-1)`, that the fibre
`g(alpha, .)` is **not identically zero** and has at most `2^(m-1)` roots
in `mu_{2^k}`. This is now Lemma `lem:fibrem` of the paper; the script is
an independent check of it on the grid.

Run over 36 instances (`m = 2..6`, `k = 2..5`, `p = 97, 193, 7681`, planted
and random targets): **no fibre is identically zero in any instance**, and
the largest number of roots of any fibre is 3, against bounds `2^(m-1)` of
2 to 32. The check evaluates the generator on the whole grid `H^m` and
inspects each fibre directly; it does not use the closure.

## `check_univariate.py` -> `univariate.txt`

The earlier one-block measurement: at `k = 8` over `p = 65537`, random
generators of ordinary degree 1 to 8 with no root in the subgroup have
`LFD = d+1` exactly, where `d` is the largest popcount of an exponent
below the ordinary degree. It is superseded by
`check_univariate_general.py`, which also covers roots in the subgroup and
the weight-alone counterexamples, and is kept for the record.

## Lean status

Theorem `thm:selectorm` is kernel-checked in full. The reduction is
`formal/ICFallDegrees/SelectorMBlock.lean` (with `SelectorLift.lean`,
`SelectorOneBlock.lean`, `SelectorWeights.lean` and
`ChainMonomialDegree.lean`): for every generator with exponents at most
`2^d` whose fibres are nonzero, `LFD <= (m-1)k + d + 1`. The fibre lemma
(exponent bound `2^(m-1)` and nonzero fibres for the summation polynomial
itself) is `SummationPolynomial.lean`, with the Sylvester determinant of
`SylvesterDet.lean` in place of the resultant; `Summation.selector_lfd_bound`
is the theorem with no hypothesis beyond nonsingularity and a primitive
`2^k`-th root of unity, and `SelectorCoset.lean` carries it to every coset
factor base `x_i = c_i u_i` (`Coset.selector_coset_lfd_bound`; at `m = 2`
the coset claim of `thm:selector`). The scripts here remain as independent
numerical checks of the same statements.

All scripts are deterministic (fixed seeds). `execute_proof.py` takes a few
minutes (the `m = 4` instances dominate); the others take under a minute.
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

The hypothesis is now proved (Lemma `lem:fibrem`); these cases remain as
checks on the degenerate loci, which random instances alone would not have
covered.

### Does the faster engine change this?

The direct m-summand engine was sped up on the same day (intrinsic
AVX-512/AVX2 kernels, a 16-bit element path, a tiled cascade): **-12 %**
wall on the `k = 6` cell and **-17 %** on the closedness check. That does
not change the conclusion here. The `(7,2)` instance above had not finished
after 77 minutes, so a 12 % saving leaves it far outside a six-instance
protocol. The same recalibration puts the `m = 4`, `k = 5`, `D = 13` target
at about 505 GB, above every machine available, which is why that cell
stays unrun rather than merely untried.

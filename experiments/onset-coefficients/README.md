# Onset coefficients of the carry bound, recomputed from the formalized recursion

Theorem `thm:allm`(2) of `paper/curve-lfd-bounds.tex` needs the onset coefficient

```
c_m(a,b,t) = [ x_1^(2^(m-1)-1) ... x_m^(2^(m-1)-1) ] S_{m+1}(x_1, ..., x_m, t)
```

to be nonzero. It is kernel-checked only at `m = 3`
(`CarryAllM.m3_onset`, through `M3CarryLower.coeff_s4_333`). The note
`paper/notes/carry-allm.tex` records `c_4` and `c_5` as **computed by exact
modular interpolation, not proved**, from its own construction of `S_{m+1}`,
with the producer's program uncommitted.

`onset_coefficients.py` recomputes them from the **formalized** definition
instead: the Sylvester-determinant recursion of
`formal/ICFallDegrees/SummationPolynomial.lean` (`Summation.S`) together with
`formal/ICFallDegrees/SylvesterDet.lean` (`Sylvester.res`), which the pinned
Mathlib forced in place of a resultant. The script mirrors that definition
exactly, including the row and column layout of `Sylvester.sylvester`, so a
mismatch in sign or normalization between the determinant and the note's
resultant would show up here.

## What it computes

For each `m`, `S_{m+1}` is evaluated over a prime field by the recursion, the
coefficient of the top monomial is extracted by tensor Lagrange interpolation
on `2^(m-1)+1` nodes per summand variable, and `c_m` is solved on the weighted
monomial basis of weight `m` in `(t, a, b)` with weights `1, 2, 3`, which has
exactly `m` members. The exponent bound that makes the interpolation valid is
`Summation.degreeOf_S_le`, now a theorem.

Run it with

```
python3 onset_coefficients.py --max-m 5 --out results.json
```

It is deterministic: the solve and check points are fixed, not random.

## Results

All values below are reproduced over both `2^61 - 1` and `2^31 - 1`, with two
check points per `m` that are not used in the solve.

| m | c_m from this script | note's closed form | agrees |
|---|---|---|---|
| 2 | `-2t^2 - 2a` | `-2(t^2 + a)` | yes |
| 3 | `-40t^3 - 24at - 48b` | `-8(5t^3 + 3at + 6b)` | yes |
| 4 | `-752t^4 - 1344at^2 + 192bt + 48a^2` | `-16(47t^4 + 84at^2 - 12bt - 3a^2)` | yes |
| 5 | `-190336t^5 + 46720at^3 - 197760bt^2 - 40704a^2t - 7296ab` | `-128(1487t^5 - 365at^3 + 1545bt^2 + 318a^2t + 57ab)` | yes |

`m = 3` is the control: its value is the kernel-checked
`M3CarryLower.coeff_s4_333`.

`c_m(0,0,1)` equals `kappa_m` from the partition formula of the note for every
`m` computed, and the script also prints `kappa_1` through `kappa_8`:

```
-1, -2, -40, -752, -190336, 255410944, -1638966823936, 37420631410321408
```

which match the note's `kappa_2` through `kappa_6` and its factorizations
`kappa_7 = -2^10 * 13^2 * 9470731` and `kappa_8 = 2^11 * 4969 * 3677156909`.

The three four-summand instances the note records are reproduced exactly, so
`c_4 != 0` on each, consistent with the measured `deg g = 12`:

| instance | p | c_4 | note | agrees |
|---|---|---|---|---|
| U1 | 2013265921 | 431449230 | 431449230 | yes |
| U2 | 998244353 | 430513295 | 430513295 | yes |
| P-m4k3-p193 | 193 | 164 | 164 | yes |

U1 and U2 use the curve parameters recorded in
`experiments/msum-growth/README.md`.

## Cross-checks

- The symmetry shortcut, which reuses an evaluation across permuted arguments,
  is validated by rerunning `m = 4` with `--no-symmetry`: identical output,
  13.6 s against 1.2 s.
- Two primes, and two check points per `m` outside the solve set.
- `m = 2` and `m = 3` reproduce values that are checked by hand and by the
  Lean kernel respectively.

## What is not established here

This is a computation, not a proof. It does not make `c_4` or `c_5`
kernel-checked, so `thm:allm`(2) remains kernel-checked at `m = 3` only. What
it adds is that the coefficients now follow from the definition the
formalization uses, by a committed and deterministic script, rather than from
the note's uncommitted producer alone.

A kernel check at `m >= 4` is open. The three-summand case needed a
125-entry coefficient table of `S_4`, generated with sympy and verified by
`ring` at four million heartbeats. At four summands that table has `9^4`
entries, and extracting the single top coefficient inside Lean instead would
need convolutions of the `X`-coefficients of `S_4` against the coefficients of
`S_3`. Neither route is within reach of the present modules.

The grid for `m = 6` has `33^6` points, which this script does not attempt;
the note's `c_6(0,0,1)` stands on its own computation.

# N49 least-degree window gate

Written after the unchanged five-declaration core qualified and before
the minimum/floor extension is edited into the source. The core attempt
is preserved as `attempt-1-source.lean` and `attempt-1.log`; its source
SHA256 is `ff67bbbdc29f453dd1e6dec472d1b5c3eb04f4e50b3569125a9ee0eb7b9f78c2`.
The sole executor reported exit zero in 16.111 seconds, five exact
permitted-axiom audits and no diagnostics.

## Six-field gate

| Field | Exact extension |
| --- | --- |
| **1. Structure above** | The existing `HasLFDBound` and `IsLastFallDegree` predicates, their literal multiplier-budget closure, and the now-qualified actual source existence theorem `HigherSummandGrowth.exists_prime_growth`. |
| **2. Existing theorem used as stated** | `Nat.find_spec`, `Nat.find_min`, `Nat.find_min'`, `InClosure.mono`, and `max_le_max`; the existing natural division arithmetic discharged by `omega`. The source-only comparison with `GrowthPrimeNativeWindow` confirms the same minimum construction; no certificate-heavy import is added. |
| **3. Object/predicate/morphism** | The helper is generic over a set of multivariate polynomials over a commutative ring. The final consumer is exactly `HigherSummandRaw.inputs j k hk 0 (-1) t`; its prime, target, unit and parity source are unchanged. |
| **4. Assembly probe** | Prove existence of a least last-fall-degree from an established finite upper bound and a failed lower bound, then specialize the qualified core with `D=(k-10)/14`. Queue the seven-audit complete source through the sole compiler, preserve every attempt, and obtain final source-bound qualification. |
| **5. Missing components only** | Natural well-ordering supplies the actual minimum; closure monotonicity places it above the failed bound. Numerical arithmetic supplies `1 <= (k-10)/14` and `14*((k-10)/14)+10 <= k` from `24 <= k`. No new analytic or source hypothesis is introduced. |
| **6. Inheritance** | Every mathematical source, prime, unit and degree obligation is inherited from the qualified core. The final theorem uses the existing least-degree predicate rather than defining another last-fall-degree model or assuming that a finite minimum exists. |

## Exact endpoint and guards

`exists_prime_lfd_window (j k L : Nat) (hk : max 24 (j+2) <= k)`
returns the same arbitrarily large prime and target data as the core,
including `p % 3 = 2`, `2^k` dividing `p-1`, the strict size bounds,
the actual E0 point and all target guards, and the actual input ideal
containing one. It additionally returns a natural `d` satisfying

```text
IsLastFallDegree (HigherSummandRaw.inputs j k hk0 0 (-1) t) d,
(k-10)/14 < d,
d <= (j+2)*k+1.
```

Here `hk0 : 0 < k` is derived from the numerical depth condition. The
strict lower inequality is the natural-number statement
`floor((k-10)/14)+1 <= d`; no exact value of the minimum is asserted.
The endpoint holds at every admissible depth with primes above every
requested `L`. It does not quantify over a single fixed prime at every
depth, enlarge the curve family beyond E0, or claim native interpolation
or DFT correctness.

The generic minimum helper uses the upper bound to provide the
existential predicate supplied to `Nat.find`. If the resulting minimum
were at most the failed bound, `InClosure.mono` and `max_le_max` would
produce that forbidden bound. `Nat.find_min'` places the minimum below
the given upper bound. This proof uses no unit-ideal premise.

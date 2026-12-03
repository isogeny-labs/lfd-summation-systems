# Independent review of N49: actual higher-summand growth

**Disposition: pass for the exact E0 prime-field family and least-LFD
window.** Root reviewed the complete final source, both pre-edit gates,
the canonical input definition, the exact parity and prime-unit interfaces,
and the pinned compiler evidence. The source author is
`/root/runtime_restore`; the sole compiler is `/root/interchange_proof`.
Root made no source edit and launched no additional Lean process.

The exact source is `formal/ICFallDegrees/HigherSummandGrowth.lean`,
SHA256 `e90cd4246c787127b419f4ba7420a1de7f2ab7843908743a0410d2a2cda0a840`,
Git blob `4c38d2b36a88ff17a7e123e425b2906cd55d9201`. The final Lean
4.19.0 compilation exited zero in 15.248 seconds, produced an importable
artifact, and returned all seven distinct requested axiom answers with
no diagnostics. Log SHA256:
`ca2fc2b1e42b2a88bc246237bba598848a7d2e0e010a4cb296fa168af10554ce`.
The companion review receipt independently checks these bindings, the
three exact direct project imports, manifest, command and axiom map.

## Literal source and closed hypotheses

The source family is exactly `HigherSummandRaw.inputs j k hk 0 (-1) t`:
the j+2 actual squaring-chain blocks and the actual chain normal form of
the canonical stage-j summation polynomial with the original target t.
The number of summands is m=j+2 and the polynomial is S_(m+1). The final
theorems do not quantify over an arbitrary replacement generator or
assume a relation between two separately defined source models.

`exists_prime_growth` takes only the natural parameters j,k,D,L and the
inequalities j+2<=k, D>=1 and 14*D+10<=k. Its conclusion constructs a
prime p>L, the required congruence and divisibility, and an actual E0
target. It proves the actual source ideal contains one, that an LFD
bound D fails, and that (j+2)*k+1 is an LFD bound. There is no FEI,
spread, height, source-membership, nonsingularity, grid-nonvanishing,
unit-ideal or finite-LFD-existence premise in this final theorem.

N25 supplies a prime with 2^k dividing p-1, p congruent to 2 modulo 3,
2*2^k<p and (2*2^k)^(j+2)+5<p. Its actual target satisfies
Y^2=t^3-1, Y nonzero and t outside {0,1,-2}, together with the actual
source unit witness. The new assembly derives p>5 from the existing
size bound and derives the exact N48 large-characteristic inequality
from the strict bound. It does not replace the prime progression or
weaken the source unit obligation.

## Both parities and the curve guards

The standard E0 discriminant is computed as -(2^4*3^3). Characteristic
p>5 gives 2 and 3 nonzero by the existing ZMod divisibility law; hence
the actual curve is nonsingular. No stronger numerical condition such
as p>432 is introduced, and no nonsingularity assumption remains in
the final existence theorem.

For even j, the actual evaluation kernel uses the original target
(t,Y). N27 supplies primality, coordinate-variable exclusion and S3
membership; N48 supplies actual FEI. N23's exact even slice then proves
the source lower bound using the actual source unit witness.

For odd j, N26 supplies the actual translated target
((t+2)/(t-1), -3Y/(t-1)^2). Its denominator and nonzero-coordinate
guards are justified by the original target exclusions. N27's odd
kernel data and N48's FEI apply to this translated kernel. N23's odd
slice still concludes the lower bound for the original source at t.
The unit witness is likewise for that original source, not for a
different target system. The only syntactic reconciliations are the
zero coefficient in -1-a and in t+a+2.

The depth condition j+2<=k is passed to the existing strict support-box
and no-wrap source theorem. Both parity laws use ideal membership of
the exact specialized polynomial, including its scalar and power
factors. The proof therefore does not need a separately charged
derivation of a target power: the source slice has preprocessing cost
zero in this argument. No converse inference from target unit status
to source unit status occurs.

## Upper bound and an actual minimum

The upper bound applies `reduced_inputs_lfd_bound` to the singleton
containing the literal normalized generator. `normalForm_reduced`
discharges its membership in the existing reduced chain space. This
bound is independent of the unit witness and analytic lower bound;
it is valid for the actual normalized source over any field with
2 nonzero. The coefficient  j+2  in (j+2)*k+1 is retained exactly.

The generic minimum helper uses the established upper bound to give a
nonempty predicate to `Nat.find`. `Nat.find_spec` and `Nat.find_min`
produce the existing `IsLastFallDegree` predicate. If that minimum were
at most D, `InClosure.mono` and monotonicity of max would imply the
forbidden bound D. `Nat.find_min'` places the minimum below the supplied
upper bound. Thus existence and minimality are proved from the two
bounds, not postulated through a new LFD definition.

`exists_prime_lfd_window` sets D=(k-10)/14. Its sole depth premise is
k>=max(24,j+2), which gives D>=1 and 14*D+10<=k by natural division.
It retains every original prime, target and source-unit witness and
returns an actual least degree d satisfying

    floor((k-10)/14) + 1 <= d <= (j+2)*k + 1.

The formal lower inequality is the equivalent natural-number statement
(k-10)/14<d. The endpoint includes m=2 and both higher-summand parities.
For fixed m it gives unbounded LFD as k increases, and at each allowed
depth the prime can exceed any supplied L. It does not assert that one
fixed prime supports all depths, give an exact staircase, or prove the
sharper conjectural slope 1/4.

## Evidence and claim boundaries

The five-declaration core and the seven-declaration extension each
passed on their first focused attempt; both exact sources and logs are
preserved. The final source retains the core unchanged and adds only
the separately planned minimum helper and floor-window application.
The final source contains no placeholder, new axiom, native evaluation
or resource-limit override. Every printed dependency list uses only
`propext`, `Classical.choice` and `Quot.sound`.

This completes the local formal existence and growth theorem for the
literal E0 prime-field family. It does not formalize the manuscript's
broader arbitrary-field/all-curve/Hasse statement, native interpolation
or DFT correctness, other polynomial presentations, or cryptanalytic
performance. Default registration, full hosted audit and publication
consistency remain integration gates under PR #370; this local review
does not assert that those later gates have passed.

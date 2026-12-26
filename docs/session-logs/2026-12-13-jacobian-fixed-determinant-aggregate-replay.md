# Fixed-determinant aggregate formula: quantitative error bound and bounded Rust replay

LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Scope is the widest normalized trigonal scroll only. No construction or general nonexistence claim.

## Custody and decision

Live sole exact-lead draft #523, research/jacobian-signature-receipt-20261210, prior head 9bfd422feb73444c4024c17ba930a50c675d3cfd; main base c480975d7b83d30c0636dcdfb4b0f159aafed122. #165/#168/#173 merged. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 read on both branches, scoped docs/session-logs AGENTS 404, goal_brief read. Claim bf30e34817fd47f85646fe3906fe66f1a9dd99eb after released writer checked. Workspace #432 prior head a16200d5be5edab01f31caa26e12bfee1c9be677, ACTIVE claim 2f11e80187ec42d75e181a0ce4defa3a77f4ce68; root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57 and scoped docs/results AGENTS 404. Main and draft checkpoints read; main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, draft d6680002695524e13b10806a121f488d65777870. Prior aggregate proof blob 27d09644445d6c0d28651dc0ffece8524a2ce455. Knowledge and research-kb live READMEs read, exact-lead search returned no results; dedicated KB/atlas unavailable, workspace docs/lead-atlas.md 404. No completeness claim. Local git ls-remote returned exit 128 (Could not resolve host: github.com); rustc absent. Connected isolated branch publication used. No frozen control changed.

## Written audit: explicit rigorous deviation from leading-pole fraction

Let A, C, W and T(P) be as defined in the preceding aggregate proof. Put x=z/2, so A(2x)=(1-2x)^3(1-4x^2)/((1-4x)(1-x)^3(1+x)). Exact partial fractions are
```
A(2x) = 8 + (8/45)/(1-4x) - (81/40)/(1+x)
            - (581/72)/(1-x) + (41/12)/(1-x)^2 - (1/2)/(1-x)^3.
```
The constant is the quotient of leading coefficients; the simple residues at x=1/4 and -1 are 8/45 and -81/40. In y=1-x, numerator starts 3-26y+88y^2 and the remaining denominator is -6+11y-4y^2; division gives -1/2+41y/12-581y^2/72. These determine all principal parts and the constant, hence the rational identity. For j>=1 the coefficient difference between A(2x) and (8/45)/(1-4x) is
```
- (81/40)(-1)^j - 581/72 + (41/12)(j+1) - (1/2)binom(j+2,2).
```
For 1<=j<=60 its absolute value is <1200 by the triangle inequality; j=0 also satisfies that bound. C(2x)=(1-8x^3)/(1-x^3) has all coefficients of absolute value <=7. Thus for either e, for 0<=j<=60,
```
| W_j - (8/27) 2^j | < 2010 * 2^(-j).
```
Sum the geometric bound in the exact T formula. The error in sum W_0..W_60 +2W_59 is <4020+4020*2^(-59). The leading sum is (8/27)(3*2^60-1). Consequently, with denominator D=9*2^131,
```
| T(P) - D/81 | < 2^80,
| T(P)/D - 1/81 | < 2^(-54).
```
This certifies the previously heuristic leading-pole numerical approximation as an absolute bound for the marked-table fraction, conditional on the earlier exact aggregate theorem. It does not imply a comparable bound on curves or on a population conditioned on the other gates. Hand checks: scaled A coefficients in degrees 0,1,2,3 are 1,0,0,14, consistent with the earlier direct enumeration. No independent reviewer.

## Frozen deterministic Rust control

Source docs/session-logs/2026-12-13-jacobian-fixed-determinant-aggregate-check.rs, commit 42a13e5c0ee404fde9a695083330cca7419402f9, blob 945f3c2edfe69b7bdc3bd38dbc9f2bd34e60d53d. Three test functions:
- independent exhaustive totients via direct gcd enumeration for all monic binary V of degrees 0..10 and all three nonzero quadratic residues, versus integral coefficient recurrence for W(2x);
- three small widest-analogue fixed full determinant boxes (n,m)=(6,9), r=3,k=6, degree P=14: deterministic first irreducible P in each nonzero q-residue class, exact enumeration of B,V,E and division for D, no Bezout parameterization in the direct arm. Required total 147456 per P, passing counts 1216 for residue one and 1152 otherwise, obtained from W_0..3 by hand. Direct cubic root test and archived infinity matrix gate; tests aggregate arithmetic, not independent geometric review of that gate;
- coefficient-only degree-60 recurrence: T(P)/256 fits i128, exact difference two. No target-degree table construction or dispatch.

No randomness or seeds. Pinned Rust 1.85.1, edition 2021, --test, --test-threads=1, 120 s build/run timeouts, 512 MiB virtual memory execution cap, five-minute hosted job limit; unchanged checkout and artifact action pins copied from prior scoped receipt pattern. Workflow commit e0b675ed0a85fedb2e359443fb405e2461309434. At writing hosted run 49172761636 queued; no executed scientific result claimed here. Evidence and failures to be retained by workflow; receipt still required.

## Open threads
Next read source-bound hosted job logs, verify the three frozen tests and archive digest or preserve failure; then independent review of conditional local geometry and correlated middle/balanced counting. General genus-130 realization remains open, standing unchanged. No independent reviewer, aggregate CI acceptance, concrete tuple, target dispatch, new random treatment or claim of measured speed. GPT-6.2; exact build, effort, provider session ID and concurrency cap not exposed; peak one coordinator, zero delegates. Keep draft.

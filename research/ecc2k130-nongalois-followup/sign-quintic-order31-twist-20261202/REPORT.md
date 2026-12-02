# Matched order-31 geometric constant-twist and scalar gate

Lead LFD-ECC2K130-NONGALOIS-COVER only. #84/#159/#162/#176/#178/#307 verified merged; #307 final head 20511e25fe8cb1db5b82fe379deb60518d757846, report blob 2ed82297494a898a5fdc94e4414ead455b0c3ee3, checkpoint fb0fd52daf62824d95dd72e05734e873bf3fd51b and session e364019e3c897e070c46fb04750b2a47bb4fa767 present on main. #176 report d69aec842ab33b75c478ae9feec54b58cd3706c4, checkpoint ae4ed7f45879d1a037311d56ddfb317db1185af2. Main at admission 7cadaa9911c094e0ebab5745f852dd2949f8b6df, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; research, lead, docs and session scoped AGENTS 404; exact open lead search empty, prior bounded writer released. KB README and sources.toml c35589d6b4295774af0b2ff3b7eae32c135da9c1 accessible; live KB/atlas tools not exposed; atlas standalone README 404. Workspace #260 open draft. No novelty claim.

## New written mathematical reduction (conditional)

Retain #290/#300 geometry and #307's integral free rank-one R[C2] hypothesis on the branch-disjoint primary, including trace splitting. Let N=1+S in characteristic two, h=X^5+X^4+X^3+X^2+1, lambda the common residual root, and c=(lambda_+-lambda_-)/(2 lambda_+) mod 2. Then on the 10-dimensional primary F=lambda(I+cN), where lambda^31=1 and N^2=0. Consequently

    F^31+I=c(F)N.

Here c(F) means evaluation of the unique degree <5 representative of c in F2[X]/h on the image of N; on that image F=lambda. Since N has rank five and its image is a simple h module, c is uniquely identified by this relation on a basis of ker h(F)^2. This is stronger than merely distinguishing two nullities: it recovers the full extension scalar. On the matched constant twist F'=SF, the corresponding scalar is c+1. Twisted split iff c=1; otherwise, since #300 already excludes c=0, both twists nonsplit. No geometric scalar value is asserted until execution.

One can also recover the **difference** of the two monic unit-root factors modulo four from this scalar, under the integral hypotheses, without knowing their common mod-four baseline. Set delta=(H_- - H_+)/2 mod 2, a polynomial of degree <5. Evaluating at lambda_+ modulo four and expanding about lambda_- gives delta(lambda)=c lambda h'(lambda); equivalently

    delta(X) = c(X) X h'(X) mod h(X) = c(X)*0x15 mod 0x3d.

Indeed X h'=X^5+X^3, which reduces to X^4+X^2+1. The twist changes delta by 0x15. This is a conditional prediction for the difference, not an independent extraction of the individual Hensel factors from zeta coefficients. An independent zeta-based cross-check remains open. Generalizes to any irreducible primary with odd residual root order m by replacing 31 with m. It supplies a finite-coefficient observable but not an existence obstruction by itself.

## Matched geometric computation

Use the identical fixture t=xy+x+y, q=t^2 z, H=(u^3+u^2+1)^2 z', with the original weights and Laurent precision. In the Cech basis the deck involution changes q by t^2 and H by (u^3+u^2+1)^2; unsquared representatives require Laurent exponent e, not 2e. The constant twist adds 1 to the AS equation, so independently recomputing squaring adds t^4 or (u^3+u^2+1)^4 to the respective integral constant terms. The two direct twist matrices must agree with S F, including all columns, S^2=I, FS=SF and 11 pullback naturality equations for both S and F'. This comparison checks the change of integral equations without altering the geometric branch data. Odd-degree trace ensures the relative nullity subtraction; D has no h-primary.

The new Rust file copies the frozen #290 source (blob 2d539d8068d6de70dd92332997337af384b111c0), retains all three prior tests, and adds two tests. It matches all four matrices bit-for-bit against the executed #300 raw receipt (blob 9a7231f00a50a81102d583e84e48e4257b8ffe5f). Three synthetic scalar arms c=0,1,X test split/twist-split/both-nonsplit and the discrepancy formula. The geometric arm checks p-ranks, original and twist nullities, rank of N, uniqueness of scalar among 32 choices, shift by 1, rational fixed dimension control (previously split must become nonsplit), and direct-versus-deck matrix agreement. Expected outcomes for geometry are c=1 or c outside F2, not preselected; any failed gate is recorded, not converted into a verdict. No seeds, no performance benchmark, same 90s test cap.

## Run report

Model GPT-6.2; serving build/effort unknown, no configurable reasoning or delegation interface exposed; cap unknown, peak one coordinator. Isolated GitHub branch; local rustc/cargo/rustup unavailable and git ls-remote failed DNS. Written proof and hand reduction of X h' only; **new Rust tests uncompiled/unexecuted locally**. Pinned proposed CI: rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test research/ecc2k130-nongalois-followup/sign-quintic-order31-twist-20261202/controls.rs -o /tmp/order31-twist; timeout 90s /tmp/order31-twist --nocapture --test-threads=1. No paid compute, no timing claim. Independent mathematical review pending; proposal standing. #84 affine exclusion, #159 alternative-complement constraints, #176 conductor slack 2(131-gD) and endpoint transposition-only inertia unchanged. Do not repeat sign genus or negative Phi5 screens. Full S131 lift, frozen Weil match, action/evaluation/yield/cost remain open.

Next: recover the source-bound CI receipt, classify the actual geometric c only if all gates pass, compare delta with an independent zeta-derived mod-four Hensel difference where feasible. Bounded writer released on publication.

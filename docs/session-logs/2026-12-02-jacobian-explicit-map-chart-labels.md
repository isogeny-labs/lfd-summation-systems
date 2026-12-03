# LFD-ECC2K130-JACOBIAN: exceptional charts and archive labels

2026-12-02 Pacific. Written conditional proof, successor to #346 and #337. This is a dimension-two control, not a genus-130 realization. Independent review and executable replay remain pending.

## Frozen inputs

Explicit map proof cef7362d1c45eb0834e1dde871d83021d2d3d6c4; global geometry review 35627041cd7d69128b980f7daad377563ed430a8; cubic cusp proof b53f0f9e9b57cde5315e47fcc75e52160e39ac5c; F8 coefficient receipt 9cced54a84e533205039e9e6152ec07978c7196d; pinned Rust orbit/model receipt b0895b0063dedc2a495202cc55640c93fe03a2bc. All on the live default branch at preflight. We assume the #337 finite construction/geometry contract and the function identity of #346. We do not elevate that latter written classification to independently reviewed status.

## Exceptional charts and complete ramification of each projection

Write C*: v^2+v=u+u/h+1, h=u^3+u+1; a=r,b=r^2,c=r^4 with r^3+r+1=0. Use R=r^6(u-b)^2(u-c)/(u-a), G=r^3 u+b/(u-b)+r, Z=v+G, f_r=(X,Y)=(R,1+R Z). At each of a,b,c,infinity there is exactly one point upstairs (the corresponding simple reduced Artin-Schreier pole); ord(v)=-1, ord(u-d)=2 at a finite branch d, ord(u)=-2 at infinity. There can be no cancellation between pole orders one and two.

| base branch | ord R | ord Z | target | uniformizer | order of pullback |
|---|---:|---:|---|---|---:|
| a | -2 | -1 | O | X/Y | 1 |
| b | 4 | -2 | T=(0,1) | Y+1 | 2 |
| c | 2 | -1 | T | Y+1 | 1 |
| infinity | -4 | -2 | O | X/Y | 2 |

The parameters are valid: the standard origin parameter X/Y, and at T the derivative of Y^2+XY+X^3+1 with respect to X is 1. This table exhausts poles and zeros of R and poles of G, hence all exceptional affine presentations of this map. The three conjugate maps have the same table cyclically relabeled. At each finite branch point the trace-zero triple is a permutation of (O,T,T); at infinity it is (O,O,O). Consequently exceptional point *values* alone cannot distinguish the three image divisors.

Moreover the invariant differential dX/X on E pulls back to
`dR/R = (1/(u-c)+1/(u-a)) du`.
It is nonzero, so f_r is separable. The degree-two AS quotient has different exponent two at each of the four branch points. Pullback of the divisor of du on P1 therefore gives div(du)=2P_a+2P_b+2P_c-2P_infty. Dividing by (u-c)(u-a) gives div(f_r^*(dX/X))=2P_b+2P_infty. These are the exact different exponents for the degree-three map (both ramification indices two); no other ramification. The total four is consistent with Riemann-Hurwitz for g(C*)=3 and g(E)=1.

## New label certificate: leading tangent at the origin

Choose the normalization parameter w=1/v at infinity. The AS identity implies u=w^(-2)(1+O(w)), with leading coefficient one. Since R has pole order four and Z has pole order two, X/Y=1/(Z+1/R)=r^4 w^2+O(w^3), using (r^3)^(-1)=r^4. The conjugate parameters have leading coefficients (r^4,r,r^2). Use the ordered Weil embeddings and the split coordinates (X,Y)->(X,Y-X,-Y) of the archived global geometry review; here X,Y denote points of E, not affine coordinates. Thus in target local parameters the leading pair is (r^4,r^2); inversion has derivative one in characteristic two. The common cover T(X,Y)=(X-(Frob-1)Y,[3]Y) is etale, with differential [[1,1],[0,1]], its own inverse. In source local parameters U,V the leading pair is (r^4+r^2,r^2)=(r,r^2). The lifted tangent line is U+sV=0 with s=r^6. Higher-order terms of T do not change these leading coefficients. The archived cusp proof computes these very source slopes for the inverse orientation, so this is a label test, not a comparison of unrelated target and source coordinates.

Use the archived t encoding t^3+t^2+1=0, powers t^0..t^6=1,2,4,5,7,3,6. Choose r=t^(-1). Then the three r choices and computed slopes are:

| r code | slope code r^6 | archive inverse-orientation column |
|---:|---:|---|
| 6 (t^6) | 2 (t) | B (id 2) |
| 3 (t^5) | 4 (t^2) | A (id 1) |
| 5 (t^3) | 7 (t^4) | A+B (id 3) |

All three slopes are distinct. The three images are therefore distinct even without counting them via the completeness argument. Given the unordered archive matching of #346, this assigns individual labels uniquely. For a matched wrong-order control, exchanging the second and third conjugates gives leading target pair (r^4,r) and lifted slope (r^4+r)/r=r; its three codes are 6,3,5, disjoint from the accepted set 2,4,7 and precisely the other archived orientation's set. This is an orientation discriminator, unlike cubic nonvanishing. The order of embeddings is part of the certificate; it is not chosen after comparing slopes.

The result is conditional on the frozen global descent/section contract and #346's unordered identification. It does not replace executable rational-function identities, completeness review, or an independent scientific review. The earlier generic classification was inspected: simple-pole survival, impossibility of an odd triple pole cancellation, the single-double case, and both double-double orientations are consistent with the asserted enumeration; no new independent reviewer is available here.

## Run report

Preflight main d7aff4e1db7545aa2ec2eb7496b318057339f3fa; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/AGENTS.md and docs/session-logs/AGENTS.md 404. #165/#168/#173 merged administrative predecessors, #337 executable small control, #346 merged written proof and released bounded writer, live same-lead open search empty before tracking. #353 tracking commit 7f4c06edf1d72106c6b03364c00aff94b6391cc6. Isolated connector branch, not a local checkout. KB README b4b845e3151e764c7542c0b82c29b13f653b236c, knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b; direct research-KB/atlas tools not exposed, no exhaustive novelty claim. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 read; docs/RESULTS.md returned 404. Workspace index update remains pending locating its actual current path; canonical lead note updated here. Model GPT-6.2, exact version/effort and concurrency cap unknown; no exposed delegate controls; peak one coordinator, zero delegates. No provider session ID exposed. Local command -v rustc/cargo returned no paths. No executable scientific computation, Rust/Lean run, random seeds, timing, paid compute or independent new review. Actual checks: hand valuation table, different divisor calculation, explicit leading-coefficient and common-cover differential derivation, three accepted and three wrong-order field powers against archived slope table, remote source identity reads.

## Open threads

Bounded writer released following publication. Next: pinned Rust 1.85.1 replay of rational identity via polynomial cross multiplication, the six orientations and degree-two negative control, plus exceptional valuations and both slope sets; seek independent review of the classification and label bridge, compare the explicit maps to section columns on a disjoint regular grid if further evidence is needed. No general ppav-to-Jacobian criterion or genus-130 answer; the target remains open. No merge requested.

# LFD-ECC2K130-JACOBIAN — affine first-jet certificate
2026-12-02 UTC. Conditional written arithmetic certificate, dimension-two control only. General genus-130 realization open.

## Inputs and conventions
Frozen #317 finite orbit certificate blob 5d4406c4ae45cc554d2f2c1b639a3be5bc24d4ac and #270 coefficient receipt 9cced54a84e533205039e9e6152ec07978c7196d. Retain #312 delta budget and #310 integrality premises. For inverse-orientation columns 0,1 denote sections A,B; C=A+B. On source lifts X,Y=[2]X use affine x=x(X), w=x(Y), z=(y(X)+1)/x, v=(y(Y)+1)/w. Both coordinates nonzero and finite, so x,w are local parameters. All degree-two representatives x=2,4,7; both signs equivalent by archived orbit argument. Frozen F8 encoding t^3+t^2+1=0, powers [1,2,4,5,7,3,6]. No field-root choice necessary for this calculation.

## New exact reduction
From the literal inverse coefficient rows, for each section write
F=P(w)+Q(w)+(v+z)R(w)+x L(w).
Here P is row0 indices 0..7, Q row0 indices 8..13 (coefficient of y(Y)); R=row2=w Q+row0[14], L=row1. All remaining coefficients in rows1,2 vanish. Thus the dependence on the quadratic extension cancels at the lifted points. In ascending powers:
A P=[6,6,6,5,0,5,3,6], Q=[0,3,3,5,5,3], R=[5,0,3,3,5,5,3], L=[3,3,5,5,6,0,5].
B P=[5,5,5,3,0,3,6,5], Q=[0,6,6,3,3,6], R=[3,0,6,6,3,3,6], L=[6,6,3,3,5,0,3].
C is coefficientwise XOR.
Doubling on E gives slope x+z+1/x, w=x^2+x^-2, v+z=d=(x^2+1)/w+x+1/x+1. Differentiating the actual bivariate section BEFORE substituting Y=[2]X gives
F_X=L+(1+x^-2)R,
F_Y=P'+Q'+d R'+(1+w^-2)R+x L'.
Indeed z'=1+x^-2 by implicit differentiation of y^2+xy=x^3+1; likewise v'. Do not differentiate the restricted univariate function along the doubling graph as a substitute for the two ambient derivatives. Étaleness of T and regular trivialization are inherited premises.

## Nine necessary/sufficient local tests
|x|w|d|1+x^-2|A F_X|B F_X|C F_X|
|---|---|---|---|---|---|---|
|2|7|3|2|0|2|2|
|4|2|5|4|4|4|0|
|7|4|6|7|7|0|7|
The six nonzero entries suffice to exclude singularities; no assertion about their other two jet coordinates is needed. The zero entries are evaluated by the following intermediate table (all values in frozen F8 encoding).
|x,section|P|Q|R|L|P'|Q'|R'|L'|1+w^-2|F|F_Y|
|---|---|---|---|---|---|---|---|---|---|---|---|
|2,A|0|4|3|6|6|5|5|4|7|0|0|
|4,C|0|7|5|3|3|6|6|7|2|0|0|
|7,B|0|2|6|5|5|3|3|2|4|0|0|
For reproducibility the w-power rows for w=7,2,4 are [1,7,2,3,4,6,5,1], [1,2,4,5,7,3,6,1], [1,4,7,6,2,5,3,1]. Example A x=2: F=4 XOR (3*3) XOR (2*6)=4 XOR 5 XOR 1=0; F_Y=6 XOR 5 XOR (3*5) XOR (7*3) XOR (2*4)=6 XOR 5 XOR 2 XOR 4 XOR 5=0. C x=4: F=7 XOR 6 XOR 1=0; F_Y=3 XOR 6 XOR 4 XOR 7 XOR 6=0. B x=7: F=2 XOR 3 XOR 1=0; F_Y=5 XOR 3 XOR 7 XOR 2 XOR 3=0.
Six exclusion tests are matched controls for the three zero triples. The pole charts and wrong-orientation controls of #317 remain mandatory in the executable replay. No randomized seeds.

## Consequence
Under the archived rationality, line-bundle identification, integrality and degree-three exclusion premises, each of the three rational cuspidal divisors has exactly one extra singular closed point of degree two. The residual delta budget is <=3; Frobenius conjugates have equal positive integer delta, so each has delta=1 and no further singularity is possible (no other rational points). Hence each normalization has genus 6-1-2=3, not 5. No classification of node versus cusp follows from delta alone. This is a conditional handwritten result, not an executed finite-field experiment or independent review. It does not prove any genus-130 assertion. It suggests the next control question: determine the degree-two singularity type and verify the resulting genus-three normalizations independently; do not assume this produces a target Jacobian.

## Run report
AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, canonical acaeb99e68f2c4e87ebbbd6eecaba857206a4a72; docs/AGENTS and docs/session-logs/AGENTS 404. Main base 49a5f093a2326c7f89d07528d8fabd85db88d8e9; #165/#168/#173/#317 merged; #317 report releases writer; main ACTIVE still showed released #312, exact open-PR search empty before tracking. Dedicated branch, #319 tracking f06f3ec9bb1398ab9fa7895dc394148678fdf845, linked 19865148e9e17562ec3621f1c837feaa7e5a7062. GitHub connector isolated branch; local git ls-remote failed DNS exit 128, rustc/cargo absent on PATH and standard checked directories. Workspace AGENTS read; #265 merged at 0be362ae6921a9cade55c9840af45de5d7744981; research-kb exact query empty and org search returned stale lfd reports; live dedicated KB/atlas interfaces not exposed. No novelty claim. GPT-6.2, build/effort/concurrency cap unknown, no delegation controls, peak one coordinator zero delegates; session/run hash not exposed. Actual checks: literal coefficient row inspection, formal derivative identities, handwritten F8 powers and polynomial evaluations, nine discriminating jet checks (six derivative-only, three full zero triples). No Rust execution, no independent review, no full CI pass, no timing or paid compute.

## Open threads
Keep active and draft. Next implement pinned Rust 1.85.1 replay of all 24 tests with full triples, exact orbit enumeration and F64 embedding, compare this table and all #317 boundary triples, preserve negative controls, hash all inputs/output. Independently verify geometric premises and delta argument before upgrading evidence. General genus-130 question open. Writer released on publication; no merge requested.

Publication correction: initial tree API call lacked a base-tree SHA (commit metadata did not expose it), yielding an incomplete tree. Immediately restored only this task branch to its tracking head using expected-head protection and republished via contents API. No merge requested; verify exact changed paths before review.

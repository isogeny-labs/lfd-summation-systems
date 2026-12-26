# Independent quartic projective classification and exact local census

LFD-ECC2K130-JACOBIAN, 2026-12-15 UTC. Bounded independent-method written certificate for the local quartic fiber classifier and its population weights; no general Jacobian verdict, no target-degree dispatch, no new bound on the correlated global lift set.

## Preflight and custody

Research #523 open draft at 63d6fc4f3936e947f0b7d05f8b71944cea434e70; workspace #432 open draft at b24aff0346fafce7ca038569dc9a1d7509ea0d77. Current PR base SHA fields respectively c480975d7b83d30c0636dcdfb4b0f159aafed122 and 1c1166fd3a1bad5e3e086aca791dfe57375112e3; live default-branch files read separately. #165/#168/#173 and historical active-marker #474/#436 all merged; exact-lead open PR search returned only #523. Branch-specific released markers confirmed, claims be08e493ec7b722eb4a603664c9cf17e2c8b6d5f and 65eac4f15430a9defd8caf1ebba1d434582dee2d. Root research AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, workspace main AGENTS f424667ae419767404f759858daeb9c525eabc59 and branch a5f308e46747341cedbd1ce42659dd0d22075e57 inspected; research docs and session-log scoped instructions and workspace results scoped instructions returned 404. KB README 94edb76b4993a96d20c02509fd8db0a98644c832 and knowledge README 4940005baa03a770032dbb82d131a17548a83831 read, exact-lead code search across research-kb, knowledge and crypto-autoresearcher returned no hits; attempted workspace docs/lead-distillery/LEADS.md returned 404. Dedicated KB/atlas interface not exposed; no comprehensive novelty claim. Local git ls-remote failed DNS; Rust unavailable on PATH. Connected isolated draft branches used, no local worktree or clone. Initial fetch_file argument mismatch corrected without remote writes.

Frozen sources: V2 mixed quartic source blob 3eb3fe56ea7b2e1322607c89840b0674d36a0a17 and V3 cubic source 5f95c3d0af27691b5701492fb5a14dcf315ca64c, prior custody note 2523c53b2aaedf9458ff62e0c43b7013cd1db5d6. Previous direct/affine arms share qfiber and qcategory; this note derives a separate projective criterion and a complete local census, not a duplicate global degree-19 enumeration.

## 1. Projective classifier without transformed cubic or direct enumeration

Work in k=F16 and write p=BE+VD nonzero. Let F(Y,Z)=VY^3+BY^2 Z+EYZ^2+DZ^3, f(Y)=F(Y,1). If V is nonzero, a repeated finite root y would obey Vy^2+E=0 and By^2+D=0, forcing p=0 even over the algebraic closure. Infinity is absent. If V=0 then B and E are nonzero, f is a separable quadratic and infinity is a simple root, as F(1,Z)=BZ+EZ^2+DZ^3. Therefore p nonzero is sufficient for a separable projective cubic. Conversely, for V nonzero and p=0 the equations Vy^2=E and By^2=D share a solution over the algebraic closure; for V=0 and p=0 either B=0 (multiple infinity) or E=0 (inseparable quadratic or multiple infinity). This explains the singular exclusion.

The independent formula for rational roots is
    r = deg gcd(f(Y),Y^16-Y) + [V=0].
The Frobenius polynomial is squarefree and has all 16 affine k-elements as roots, so the gcd degree counts distinct affine roots regardless of normalization; the indicator accounts for the single infinity root. A separable cubic has r in {0,1,3}; two rational roots force the third rational. These labels are exactly I,T,S.

For comparison to the inherited qfiber, if V!=0 the affine change x=Vy+B gives
    x^3+(B^2+VE)x+Vp = V^2 f(y).
If V=0, x=By changes the quadratic to x^2+Ex+DB=B f(y), plus the infinity point. This proves agreement for every local nonsingular input, not just an observed population. The checker deliberately computes gcd on the original polynomial and uses a separate shift-reduce field implementation; it never uses the transformed polynomial on its independent arm. The frozen qfiber and qcategory are the comparators only.

## 2. Exact determinant-conditioned population and independent category derivation

There are |GL2(k)|=(256-1)(256-16)=61,200 nonsingular coefficient tuples per field presentation. Each nonzero determinant has 4,080 tuples. One independent total check comes from counting Frobenius-stable reduced degree-three divisors on P1: split choose(17,3)=680; transposition 17*(256-16)/2=2040; inert (4096-16)/3=1360. Each divisor determines a homogeneous cubic up to a nonzero scalar. Scaling the coefficients by lambda scales p by lambda^2, and squaring is bijective on k*, hence exactly one scalar per prescribed nonzero p. This gives the exact marginal totals (680,2040,1360), without a classifier or an independence assumption.

Now fix p. V=0 gives B in k*, E=p/B, D arbitrary: 240 tuples. By the quadratic trace criterion, for each B exactly eight D split and eight do not, producing (120,120,0).

For V nonzero set c=p/V^2 and normalize the affine coordinate to obtain y^3+a y+c after shifting by B/V. For each fixed V, as B,E run freely and D=(p+BE)/V, a is uniform on k with 16 preimages (for each B the coefficient of E is nonzero). As V runs through k*, c runs bijectively through k*. Five c are cubes and ten are noncubes.

For a split depressed cubic its three roots are x,tx,(1+t)x with x!=0 and t not 0 or 1, and c=x^3 t(1+t). Each unordered root triple corresponds to six ordered pairs. The map t -> t^2+t has image the trace-zero subspace and is two-to-one. Among the five cube elements (the group of fifth roots of unity), 1 has trace zero and each other element has trace one: Frobenius cycles the four nonidentity fifth roots, whose sum is 1 in characteristic two. The six remaining nonzero trace-zero elements distribute three per noncube coset, since Frobenius interchanges those two cosets. Thus there are two t values of cube class and six per noncube class; x^3=c/(t(1+t)) has three solutions for each matching t. Dividing by six gives exactly one split cubic per cube c and three per noncube c. Each x in k* contributes one a=x^2+c/x, yielding 15 root incidences. If s is the split count, the transposition count is 15-3s, and inert count is 1+2s (16 total a). Hence the inherited local counts (1,12,3) and (3,6,7) follow independently from the trace/coset calculation.

Exact expected controls for **each** nonzero p, in S,T,I order:

| V category | S | T | I | total |
|---|---:|---:|---:|---:|
| zero | 120 | 120 | 0 | 240 |
| cube c | 80 | 960 | 240 | 1280 |
| noncube c | 480 | 960 | 1120 | 2560 |
| total | 680 | 2040 | 1360 | 4080 |

The category weights are therefore 1/17, 16/51, 32/51. This independently derives the local weights, **not** the degree-22 global weighted-residue error or independence of common-lift events. Conditioning on actual low-place and infinity jets can change these local frequencies.

## 3. Frozen matched controls

New Rust source [projective classifier](2026-12-15-jacobian-quartic-projective-classifier.rs), preliminary commit 6e0ccbc6ef66abe1db178c28b972dd2623a2a399, explicit bool-to-integer cast clarified before execution freeze at 5bf47aaf62781cf3a13f3c2279ac7724f6c52d12, final blob 28d60450cf8edaeb42a3c0accfc30ff2ee38e347. Includes the unchanged V2 and V3 comparators. Deterministic manifest: field moduli 0x13,0x19,0x1f; lexicographic B,V,D,E in [0,15]^4; no random seeds, no sampled omissions; all determinant-zero tuples are negative controls; each nonzero determinant and all three categories are separate matched controls. Expected 183,600 nonsingular classifier/category comparisons and 13,008 singular exclusions across three presentations (196,608 total). These are planned counts, not executed observations as of this note.

Pin rustc 1.85.1, compile with --edition=2021 --test -O, run only independent_projective_full_local_population with --exact --test-threads=1 --nocapture under the previous 120s/512MiB run bounds; preserve compile failure, timeout or mismatch rather than change the manifest. Frozen dependencies and new source require blob and SHA256 checks. No fresh computation, benchmark, or independent reviewer claimed here; written verification is by the same coordinator with a distinct mathematical method. Hand controls: p=0 rejected, V=0 has one infinity root, split divisor totals sum to 4080, trace coset counts sum to seven nonzero trace-zero elements, local table sums agree with divisor count.

## Open threads

Execute the pinned local census and archive raw evidence. If successful, qualify previously absent *actual global common-lift* category boxes at a separately frozen larger-degree control; local census alone cannot establish global correlation or tighten the ~35.27% ceiling. No general realization, target tuple, full Weil match, aggregate CI or standing upgrade; independent scientific review still open. Model GPT-6.2, exact served build/effort/provider session ID/concurrency cap not exposed; no delegation or effort override interface, one coordinator. Run hash rh1-ff81d94ea8f923bf recomputed from frozen text via sha256sum. Keep draft.

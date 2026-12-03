# Oriented padded interchange: source-bound qualification and canonical row-swap adapter

Lead LFD-HIGHER-SUMMAND-GROWTH only, 2026-12-02 Pacific. Successor to #352, tracking draft #356. Standing: **lean-proven component (split, oriented interchange only)**; new row-swap proof below is written, not kernel checked or independently reviewed. No new full growth theorem, no claim about the conjectured sharp 1/4 slope; written lower slope 1/14 retains its prior conditional standing.

## 1. Source and CI custody

- Workflow run 47012479155 (head a26e716edb93dc0df6d49bd0f8f2425c5cffdf88), all four jobs successful. Lean build and axiom audit job 143933740300. Checkout log explicitly records PR merge checkout 32c31994b8338970dd60cb1e59c030f74a830084.
- Exact source `formal/N10PaddedInterchangeProbe.lean`: blob 4c48d919d57b667805e5aeed0d765a44c76c9e93 on workflow head, actual merge checkout, and current default branch 8d62ba66b228c7549ab954e474e24ba4e42629f5. Hosted summary's recorded source SHA256 4b486a1b99f52d60f86582ae37bf3b3ca6d870eb68597b612185259f1699d498.
- Retained artifact 15677333485, lean-audit, 94180 bytes; downloaded through authenticated connector. Local sha256sum matched GitHub digest 1033c39ebc5e66b70905c09aa9d982e636f5c594764822c420872c4a6b9d9afd. Python zipfile.testzip() returned None (no CRC error). The archive contains six files; no substitution of prior N9 evidence.
- _temp/lean-check/summary.json SHA256 38ff817d585304d0716531325075aca5eaf879c800c78a692a887cbbe9ab1dee; axioms.log SHA256 42804d94612a6e43bca232b0b85a0dfbb9c6b61e84203db3c66c7a51fa5a5b88; build.log SHA256 b7fd4d2d54c5c03bc3ce48dce25f0dd1991dcd403e29151baf4587fdc889c658.
- Lean 4.19.0 (6caaee842e94), Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, 240 build targets, 1065 unique audited declarations, other_axioms empty. N10 has exactly 10 printed declarations. Actual command in retained log: `lake env lean N10PaddedInterchangeProbe.lean`, exit 0, 4 s. All ten individually use exactly Classical.choice, Quot.sound, propext. These are hosted results recovered this iteration, not a fresh local compilation.

Qualified declarations in namespace HigherSummandPaddedProbe:
1. paddedPolynomial_natDegree_bound
2. paddedPolynomial_reconstruct_of_natDegree
3. eval_paddedResultant
4. interchangeLeftInner_degree
5. interchangeRightInner_degree
6. interchange_eval_comm
7. interchangeLeftInner_eval
8. interchangeRightInner_eval
9. interchange_scalar_product
10. interchange_oriented_split

Actual endpoint: for arbitrary CommRing R, prescribed degree d, fixed degree 2, coefficient arrays F,L,Q, and explicit hypotheses paddedPolynomial d F = C(a)*newtonPrefix alpha d and paddedPolynomial 2 L = C(b)*newtonPrefix beta 2, the two oriented padded eliminations are equal. No removal of those split hypotheses, no field assumption, no distinct-root requirement. Intermediate degree bounds and the coefficient truncation at bidegree (2,2) are included in N10. The endpoint is not yet canonical order or universal coefficient descent. No production proof-library registration changed by this receipt.

## 2. New written row-swap adapter (not yet Lean)

Source: formal/N8PaddedResultantProbe.lean, blob 1316d2d8689686aadeec4ca11fb4af62bab62ba2; definition paddedMatrix. Match the actual descending coefficient guards, not an actual-degree resultant library.

Let M = paddedMatrix d e F G and N = paddedMatrix e d G F. Identify columns and rows of Fin(e+d) with Fin(d+e) by preserving their values (the equality of dimensions is Nat.add_comm). Define the row permutation in the pullback direction, new row r to old row s, by

    s(r) = e+r       if r<d,
           r-d       otherwise.

It is bijective, inverse t(s)=d+s for s<e and s-e otherwise. For r<d the old row is a G row, since s=e+r; the old guard is s-e <= c <= s, i.e. r <= c <= r+e, and the coefficient is G(e-(c-r)). This is precisely the first-block guard and coefficient of N. For r>=d the old row is F, s=r-d<e; the old guard is s <= c <= s+d, i.e. r-d <= c <= r, and the coefficient is F(d-(c-(r-d))). This is precisely the second-block guard of N. In either case the guard failure gives zero on both sides. No polynomial leading-coefficient assumption was used. When d=0 or e=0 the permutation reduces to the identity, so there is no invalid subtraction branch. The dimension cast alone is simultaneous row/column reindexing; its determinant multiplier is one.

The ordered list of old row values in N is [e,...,e+d-1,0,...,e-1]. Each block is increasing, and every cross-block pair is an inversion. There are exactly d*e inversions. Equivalently, moving the e original first rows past the d other rows takes exactly d*e adjacent transpositions with no extra permutations. By determinant row alternation the multiplier is (-1)^(d*e) (integer sign mapped into R); this holds also over rings with zero divisors and in characteristic 2. Hence the written general identity is

    paddedResultant e d G F = (-1)^(d*e) * paddedResultant d e F G.

For the outer N10 left swap take (d',e')=(2,2*d); exponent 4*d is even. For the right inner swap take (d',e')=(2,2); exponent 4 is even. The latter identity is in R[X], and equality of coefficient functions follows by congrArg Polynomial.coeff at each index. Thus, conditional on the existing split hypotheses, the canonical order follows from N10 without extra signs:

    R_(2d,2)^w(R_(d,2)^z(P,Q), L)
      = R_(d,4)^z(P,R_(2,2)^w(Q,L)).

This is the canonical statement in universal-recursion/CHECKPOINT.md section 3, but still *only under the split hypotheses*. The sign derivation is not a Lean declaration or a claim of generic interchange. Generic coefficient descent remains separate, via independent universal coefficients over Z, injective map to a splitting field of its fraction field, and specialization using map_paddedResultant. Must show the ring map injective and actual formal leading coefficients nonzero there; cannot infer equality from finite-field evaluation.

Hand controls (not executed): d=1,e=2 gives row list [2,0,1] (two inversions, positive sign); d=e=1 gives [1,0] (one inversion, negative sign); for F=X-1,G=X-3, det [[1,-1],[1,-3]]=-2, swapped determinant +2, rejecting the signless general swap; d=0,e=2 and d=2,e=0 give identity order and sign +1. In characteristic 2 negative equals positive, so integer odd-block control is necessary. Prior padding counterexamples remain applicable. No new scientific computation or randomized trials.

## 3. Run boundaries and next action

Preflight main 8d62ba66b228c7549ab954e474e24ba4e42629f5; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief live, ACTIVE 3cf90526be320f2212d26f60b027b7a75d5a2ee7. #45/#163/#171/#201/#352 merged. #352's stale active line reconciled with its actual release comment 7364490007 and empty live open PR list; no competing writer found at start. Tracking-first #356, isolated authenticated branch. Scoped formal/experiments AGENTS 404; current session log directory has no filename matching higher/summand/Newton/interchange, so used the actual #352 source, comments and universal-recursion checkpoint. Research-KB atlas path returned HTTP 404, no KB/agent control exposed; knowledge ACTIVE read, no matching lines. Workspace AGENTS read; workspace #264 is the existing index draft; no foreign Conductor requirement applied. Local git ls-remote failed DNS; lean/lake/elan/rustc/cargo/gh not found on PATH; connector used instead of checkout. No local Lean/Rust compilation, independent review, paid compute or timings. Run model GPT-6.2, exact version/effort and cap unknown, peak one coordinator, no child workers; run hash rh1-ff81d94ea8f923bf (frozen hash input model=gpt-6.2, version=unknown, thinking=unknown); provider session ID unavailable, local session label higher-summand-interchange-qualification-20261202.

Next exact iteration: implement the finite row equivalence and pointwise row identity with explicit Nat.add_comm cast; use determinant reindex and permutation sign API at the pinned Mathlib revision; establish sign for the even-block swaps (general sign adapter preferred if available) with a Lean odd-block negative regression. Then bind to the qualified interchange_oriented_split and kernel-check canonical split interchange before universal descent. Source specialization, native recursion/grouping/interpolation, FEI premise, and prime-field target existence remain open; no result promotion beyond N10's exact component. Index handoff: add a source-bound lean-proven component for N10 only; written sign adapter and independent review remain open. Lead active.

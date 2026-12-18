# Standalone formalization paper: scope and contributions

**Working title.** *Degree-bounded ideal closure and the last fall degree in
Lean 4*

**Status.** Outline only, 2026-12-18. No LaTeX source exists yet. Nothing here
changes a bound, a label or an evidence status in `curve-lfd-bounds`.

---

## 1. Why a separate paper

The Lean development is currently an appendix to a cryptanalysis paper, where
it is read as supporting evidence for a claim about the ECDLP. That placement
costs it three things.

**It is the durable half.** The ECDLP result is contingent: it holds until
someone proves Conjecture `conj:law`, finds a faster-growing lower bound, or
decides that slope 1/14 was never the interesting question. A formalized
definition is not contingent. Anyone who later formalizes the solving degree,
the degree of regularity, semi-regular sequences or XL-family complexity must
either use these definitions or say why not.

**It is clean where the main paper is soft.** Every structural weakness
recorded in `sec:limitations` — review by no human referee, preregistration
attested only by file dates, the uncertified depth-14 lift, a growth theorem
no feasible computation can falsify — touches the formalization contribution
not at all. A formalization paper is the one genre in which the kernel does
the refereeing and the referee's task reduces to reading definitions for
faithfulness.

**Its audience does not read cryptanalysis venues.** The people who would
cite `InClosure` are formalization people. They cite artifacts as a matter of
course, and they will not find this inside Appendix A of an ePrint posting
about summation polynomials.

Target venues, in order: **ITP** (LIPIcs, ~18 pages excluding references),
**CPP** (ACM, ~13 pages), **CICM** (LNCS, ~15 pages). The budget below assumes
ITP; cutting to CPP means dropping §8 and compressing §6.

---

## 2. Contributions

Stated as the referee will read them, most defensible first.

- **C1. The first formalization of the degree-bounded ideal closure
  `V_{F,D}` and of the last fall degree.** `InClosure` as an inductive
  predicate, `closureSpace` as a `Submodule`, `HasLFDBound` and
  `IsLastFallDegree`. General over an arbitrary variable type `σ` and an
  arbitrary `CommRing K` — strictly more general than the field setting of
  Huang–Kosters–Yang–Yeo.

- **C2. The first fall degree and the comparison `FFD ≤ LFD`.**
  `HasStrictFall`, `IsFirstStrictFall`, `strictFall_le_lfd_bound`. Three
  declarations, 26 lines, and it is the inequality the cryptanalysis
  literature uses constantly without a proof on record.

- **C3. The least-space characterization.** `closure_minimal`: the inductive
  closure is contained in every input-containing submodule closed under
  permitted multiplication. This is the workhorse behind every upper bound in
  the development and the lemma most likely to be reused, because it converts
  "derive this" into "exhibit a closed space".

- **C4. Reusable lower-bound machinery.** `finite_quotient_lfd` (the
  graded-lex finite-quotient theorem) and the `QuotientLowerBound` exclusion
  principle, which turns a dimension count into a non-membership proof.

- **C5. A kernel-checked certificate format for degree-bounded ideal
  membership, with no `native_decide`.** An inductive `Certificate` type, a
  `checkCertificate` interpreter and `checkCertificate_sound`; plus the
  engineering that makes it affordable, namely packing each echelon row into a
  single large integer so a membership test is a few bignum multiply-adds.
  **This is the contribution the ITP audience will care about most**, and it
  is currently invisible — buried in Appendix A of the main paper and
  advertised as a result nowhere.

- **C6. A faithfulness argument, with a definitional stress test.** A
  line-by-line comparison against HKYY's definition, paired with
  `PrimeCounterexample.lfd_is_not_ideal_invariant`: two presentations of one
  ideal with different last fall degrees. A definition able to prove its own
  non-invariance is a definition with teeth.

**Not a contribution, and said so in the abstract:** the solving degree is not
formalized. `grep -rn 'solvingDegree\|SolvingDegree\|solving_degree' formal/
--include=*.lean` returns nothing. It enters the main paper only through
written proofs via Caminata–Gorla. See §9.

---

## 3. Scope fence

**In.** The seven core modules: `Closure`, `FirstFall`, `FiniteQuotient`,
`QuotientLowerBound`, `Certificate`, `NormalFormBound`, `LowerBounds` — 641
lines, 39 declarations. Plus the certificate instances that demonstrate the
technique at scale, and `PrimeCounterexample`.

**Out.** The growth theorem and every `N8-*` module. The depth-14 lift. The
cost model and the Pollard rho comparison. Conjecture `conj:law`. The
binary/Koblitz families beyond one sentence. The closure engines, the GPU
runs, the second engine, and all of `experiments/`.

**Elliptic material appears exactly three times:** as one paragraph of
motivation in §1, as the scale case study in §8, and as the non-invariance
counterexample in §5. A reader who does not care about elliptic curves should
be able to use the library after reading §§3–7.

**Boundary rule for drafting.** If a sentence needs a fact certified by a
closure engine rather than by the kernel, it belongs in the other paper.

---

## 4. Section outline, with page budget

| § | Title | pp | Content |
|---|---|---|---|
| 1 | Introduction | 1.5 | The invariant, why solver-degree estimates in algebraic cryptanalysis rest on it, the gap in the record, contributions C1–C6, artifact pointer. |
| 2 | Fall degrees and why they are subtle | 2.0 | `V_{F,D}`, LFD, FFD; the multiplier budget applying to *derived* rows, not only inputs; LFD as an invariant of the input list and not of the ideal; the naming collision in which FFD is sometimes called the degree of regularity. Motivates every design decision in §3. |
| 3 | Degree-bounded closure in Lean | 2.5 | `InClosure` and its five constructors; why an inductive predicate rather than an iterated `Submodule` span; `degree_le`, `sound`, `mono`, `transport`; `closureSpace`; `closure_minimal` (**C3**) with the proof sketch. Generality: `{σ K : Type*} [CommRing K]`. |
| 4 | The two fall degrees | 1.5 | `HasLFDBound` with the `max d f.totalDegree` convention and why it is needed; `IsLastFallDegree` stated without a choice of minimum or an assumed finite bound; `HasStrictFall`; `strictFall_le_lfd_bound` (**C1**, **C2**). |
| 5 | Faithfulness | 2.0 | **The section the paper is won or lost on.** See §5 below. |
| 6 | Lower bounds from quotients | 2.0 | `IsGroebner`, `Standard`, `reducedSpace`, `exists_reduced_remainder`, `reduced_unique`; `finite_quotient_lfd`; `closure_le_quotient_span` and the exclusion principle (**C4**). Note the overlap with Mathlib PR #29203 and the upstreaming intent. |
| 7 | Certificates the kernel can check | 3.0 | **C5.** See §6 below. |
| 8 | The development at scale | 1.5 | 275 modules, 1496 declarations in the all-module audit, 689 in the default audit, zero `sorry`, zero project axioms, nothing beyond `propext` / `Classical.choice` / `Quot.sound`. Pinned Lean 4.19.0 and Mathlib `c44e0c8e`; hosted CI run 49861241813 at `6adf75f`. What breaks at this size: elaboration memory (`GeneratedPrimeLower` needs 7.8 GB and 18m46s), build ordering, `decide` chunking. |
| 9 | What is not formalized | 0.5 | Solving degree, degree of regularity, the growth theorem's analytic core. Stated plainly, before a referee finds it. |
| 10 | Related work | 1.0 | See §7 below. |
| 11 | Conclusion and upstreaming | 0.5 | Mathlib plan, Zenodo DOI, the open invitation on the solving degree. |

Total ≈ 18 pp.

---

## 5. The faithfulness section, in detail

Worked out in full in [`FAITHFULNESS.md`](FAITHFULNESS.md), 2026-12-18. The
plan below supersedes an earlier draft of this section, which anticipated
three divergences from the literature; **two of the three are not
divergences**, and the real finding is 5.2.

**5.1 The closure correspondence, as a theorem rather than a table.**
Caminata–Gorla define `V_{F,i}` by a minimality property (their Def. 1.5);
Lean defines it inductively. The agreement is already proved in the
development: `closureSpace F D` satisfies their clauses (a) and (b) by its
constructors, and `closure_minimal` — whose two hypotheses are literally (a)
and (b) — puts it inside every submodule that satisfies them. Write §5 around
this, not around a symbol-matching table.

Two clauses still earn a numbered remark, as *confirmations*: that multipliers
apply to derived elements and not only to inputs (their (b) hypothesises
`f ∈ V_{F,i}`, as Lean's `mul` does), and that
`a.totalDegree + f.totalDegree ≤ D` is their `g ∈ R_{≤ i − deg f}` rearranged,
the two agreeing because membership forces `deg f ≤ i` (`InClosure.degree_le`).

The `max d f.totalDegree` convention needs **explaining but not defending**: it
is Caminata–Gorla's `max{d, deg(f)}` symbol for symbol, and `def:lfd`'s too.

**5.2 Derive the characterization theorems — the real work of this section.**
Caminata–Gorla Prop. 2.1 (`d_F` is least with `V_{F,e} = (F)_{≤e}` for all
`e ≥ d`), Lemma 2.7, Thm. 2.8 (`d_F` is the largest degree fall) and Thm. 2.9
are what pin the definition down, and **none is formalized**; of Thm. 2.8 only
the `≤` half exists, as `strictFall_le_lfd_bound`. Deriving Prop. 2.1 and
Thm. 2.8 from the Lean definition would show it *behaves* like the published
invariant, not merely that it *looks* like it — evidence a comparison table
cannot give. Both appear to be within reach of the existing API. This should
be done before §5 is drafted, and claimed as a contribution.

Note also that `sec:lfd` of the main paper asserts Prop. 2.1 in prose as
though it were an observation of its own; either formalize it or cite
Caminata–Gorla at that sentence.

**5.3 Genuine divergences**, all generalizations: `CommRing` for their field
(the Gröbner layer re-imposes `Field K`); arbitrary variable type for their
finite `n`; `F : Set` without finiteness. One is representational and must be
stated plainly — Lean has no `∞`, so `IsLastFallDegree` expresses only a
finite value and unboundedness is `∀ d, ¬ HasLFDBound F d`; the
well-definedness bridge a referee will look for is
`HigherSummandGrowth.exists_lastFallDegree_of_bounds`.

**5.4 The non-invariance theorem as a stress test.**
`PrimeCounterexample.lfd_is_not_ideal_invariant`, with
`normalized_lfd_three`, `raw_lfd_four` and `presentations_same_ideal`: one
ideal, two presentations, LFD 3 and 4. The usual way to mis-state this
definition is to collapse it to a property of the ideal, which is exactly what
this refutes. Pair it with `PresentationTransport`, which proves the
invariance that *should* hold, under affine change of variables.

**5.5 Agreement with hand computation.** The small exactly-known cases
(`QuadraticFamily.exact_lfd_three`, `BooleanPair.exact_lfd_three`,
`BooleanSharp.exact_lfd`) as a regression suite against values a reader can
check by hand.

---

## 6. The certificate section, in detail

This is the contribution with reuse value outside cryptanalysis, so it gets
the most space after faithfulness.

**6.1 The problem.** Verifying that a specific polynomial lies in a
degree-bounded closure means checking thousands of linear-algebra memberships
over a large ground field. `native_decide` would do it and is routinely used
for exactly this; it also moves the compiler and the evaluator into the
trusted base, which a cryptanalysis result claiming machine-checked status
cannot afford.

**6.2 The format.** The inductive `Certificate` type (`zero`, `input`, `add`,
`scale`, `mul`), the `checkCertificate` interpreter returning
`Option (MvPolynomial σ K)`, and `checkCertificate_sound` relating a
successful check to `InClosure`. Emphasize that the certificate is *data*:
produced by an untrusted external engine, consumed by a trusted checker.
`checkCertificate_ideal_sound` gives the ideal-membership corollary.

**6.3 The technique that makes it affordable.** Pack each echelon row into one
large integer, so that a membership test becomes a few bignum multiply-adds
followed by a check of each free slot modulo `p`; for the depth-6 instance a
vector is one integer with 128×128 slots, a shift is multiplication by a power
of two, and the wrap `x^64 = 1` is folded once per row.

**6.4 Measured cost.** 3,220 memberships in roughly 2×10⁷ kernel operations,
in 42 `decide +kernel` chunks per instance; 125 `decide +kernel` theorems for
the depth-6 statement. Give the wall-clock and the chunking heuristic, since
that is what a reader reusing this needs.

**6.5 Limits.** Where it stops scaling, and why the depth-14 closure is
outside its reach — stated as an engineering boundary, with no reference to
the lift's evidence status.

---

## 7. Related work, and a bibliography gap to close

Gröbner bases are formalized in Coq (Théry 2001), Isabelle/HOL
(Maletzky–Immler 2018) and Lean (Guo–Shen–Liu–Zhi, arXiv:2602.12772). **The
main paper cites only the last of these for Lean, and its bibliography stops
in February 2026.** Four further items landed during 2026 and must appear
here, and should be back-ported into `curve-lfd-bounds` as well:

- *Automated Tactics for Polynomial Reasoning in Lean 4*, arXiv:2604.13514
  (`idealeq`, `gb_solve`, `add_gb_hyp`) — closest neighbour to §6, since it
  also attacks certificate-style ideal membership; distinguish carefully.
- *Formalizing Wu-Ritt Method in Lean 4*, arXiv:2604.14912.
- Infinite Gröbner bases / Iima–Yoshino, arXiv:2609.06477.
- Mathlib PR #29203, adding Gröbner bases to Mathlib proper — the upstream
  target for §6 and a potential duplication of `FiniteQuotient`'s small
  Gröbner layer.

A paper dated December 2026 that misses September 2026 work in its own
subfield invites the flag to land precisely on the priority sentence. Citing
all five *strengthens* the claim: five formalization efforts in this space
within one year, none of which touches a fall degree, is better evidence of a
gap than silence.

**The motivating hook.** The semi-regular-sequences literature records an
explicit rigor gap: using the degree of regularity to estimate the solving
degree "has never been formalized", with no proof on record that it bounds
the solving degree and known counterexamples (arXiv:2011.01032). That is a
standing invitation addressed to this artifact, and it belongs in §1.

---

## 8. Anticipated referee objections

| Objection | Answer |
|---|---|
| "A thin wrapper over Mathlib's `Ideal.span`." | `closure_minimal`, the degree budget on derived rows, and `transport` are not available from `Ideal.span`; the closure is a filtration, not an ideal. |
| "Why not `native_decide`?" | §6.1, with the cost numbers that show the trusted route is affordable. |
| "Does this match HKYY?" | §5, the whole section. |
| "Overlaps guo26 / Mathlib #29203." | §7 positioning plus the stated upstreaming plan; the fall-degree layer sits above any Gröbner foundation and is agnostic to which one. |
| "641 lines is thin for a paper." | The core is small *by design* and that is a selling point for upstreaming; the paper's weight is the certificate technique, the faithfulness argument and a 1496-declaration application. Say this in §1 rather than letting it be discovered. |
| "The application is unrefereed." | Correct, and irrelevant: no claim in this paper depends on a closure engine. §3's boundary rule guarantees it. |

---

## 9. Artifact and reproducibility

- Pinned Lean 4.19.0, Mathlib `c44e0c8e`, `lake-manifest.json` committed.
- Hosted CI receipt: run 49861241813 on `main` at `6adf75f`.
- **Zenodo DOI before submission.** `CITATION.cff` currently carries
  `status: preprint` and no DOI; this is an afternoon's work and makes the
  artifact citable independently of either paper's fate.
- Decide whether the artifact is this repository or an extracted
  `lfd-lean` repository containing only the core plus examples. An extraction
  is friendlier to an artifact evaluation committee and to Mathlib review; it
  costs a build-and-audit pass.

---

## 10. Follow-ups, not decided here

1. **Formalize Caminata–Gorla Prop. 2.1 and Thm. 2.8** (see
   [`FAITHFULNESS.md`](FAITHFULNESS.md) §6 and §9). Highest value of these.
2. Confirm the `def:lfd` attribution (HKY15 vs HKYY) against both originals;
   needs a browser or institutional access.
3. Zenodo DOI and `CITATION.cff` update.
4. Back-port the four missing citations into `curve-lfd-bounds`.
5. Open a Mathlib discussion on upstreaming `Closure.lean` and
   `FirstFall.lean` on top of PR #29203.
6. Choose the venue and therefore the page budget.
7. Decide repository extraction versus citing this repository as the artifact.

Items 1 to 5 are independent of the venue decision and can start now.

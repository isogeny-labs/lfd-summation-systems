# Main manuscript: ePrint preparation

## Current source revision: canonical higher-summand growth

The manuscript now includes Proposition `prop:e0highergrowth`, the exact
kernel-checked E0 family. For every `m >= 2`, `k >= max(24,m)` and prime
threshold `L`, it constructs a prime `p > L`, with `p % 3 = 2`,
`2^k` dividing `p-1` and `(2*2^k)^m+5 < p`, and an actual target
`(t,Y)` on `y^2=x^3-1`, with `Y != 0` and `t != 0,1,-2`. The literal
canonical normalized input generates the unit ideal and has a genuine
least last fall degree `d` with

```text
floor((k-10)/14)+1 <= d <= m*k+1.
```

The theorem is `HigherSummandGrowth.exists_prime_lfd_window`, with
`m=j+2`; the more general positive-D lower exclusion is
`exists_prime_growth`. It has no remaining FEI, unit, grid nonvanishing,
height or abstract curve-model premise. Its source-bound local
qualification and author checkpoint are in
[`n49-higher-summand-growth/`](../experiments/higher-summand-growth-20261202-universal-interchange/n49-higher-summand-growth/).

The prime-field nonzero-ordinate case now has actual spread and FEI in
`GrowthEllipticSpread`, using the standard short-curve function field,
Frobenius coefficients, derivation, Wronskians, product formula and actual
coordinate support. The canonical parity slices and normal-form binding
are proved in `HigherSummandRaw`; the source target stays at the original
`t` in the odd case. Direct prime-ideal membership gives preprocessing
cost `C_m=0`. The older proved `4*(m-2)` derivation route is retained as
historical context, not a depth condition of the new theorem.

The broader arbitrary-field/all-curve corollary and its Hasse-based target
count are retained with their written-proof label. The new closed
existence theorem is specifically the E0 prime family; it does not assert
native interpolation/DFT correctness or formalize the characteristic-zero
genus-one specialization.

**Publication status, 17 December 2026:** the N48 and N49 modules are
locally qualified with 14 and seven selected axiom audits respectively, and
the standard root import and default audit register 689 names (the previous
679 plus three N48 endpoints and all seven N49 declarations). Hosted
qualification for that expanded source has since been obtained: the `ci`
workflow of
[run 49861241813](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49861241813)
on `main` at `6adf75f` (16 December 2026) built the development under Lean
4.19.0 and Mathlib `c44e0c8e` and audited all 689 declarations with no
project axiom, `sorry` or placeholder; the all-module check in the same run
built 277 modules, audited 1496 declarations and found no axiom beyond
`propext`, `Classical.choice` and `Quot.sound`. The canonical PDF has been
rebuilt from the revised source and is the committed 70-page A4 file; the
engine change and the new digests are recorded in
[`eprint-curve-lfd-bounds/EPRINT.md`](eprint-curve-lfd-bounds/EPRINT.md).
Must-fix item M1 of the pre-submission review was decided by the owner on
20 December 2026 as **option (b)** and applied: the split `(m,k)=(5,3)` cell
is reported as `LFD >= 8` with `LFD <= 8` as a corroboration rather than as
an exact value, the degree-8 obligation stays open, and S12 is applied with
it. What remains is the author's own review of the ePrint form and the
submission itself, which only an author can make, and the two open author
decisions S10 and S11 (the abstract's qualifier on `LFD <= 7` at `k = 14`,
and the breadth of its ECDLP sentence).
**Revision, 19 December 2026 (PR #694): background expansion.** Section 2
of the manuscript is now a self-contained account of the four degree
invariants the paper's results are stated in. It gives the Macaulay-matrix
and Lazard-strategy solver model with the cost exponent made explicit; the
first fall degree with its provenance (Dubois-Gama), the competing notions
of triviality (Ding-Schmidt, used by Caminata-Gorla) and the first fall
degree assumption; a new section on the degree of regularity that separates
the Bardet-Faugere-Salvy algebraic invariant from the number a solver
prints, which is what the experiments this paper compares against report;
the last fall degree with the Caminata-Gorla degree-fall characterizations;
a new section stating the solving degree, the static XL degree and an
order-free total solving degree; and a comparison table with two separating
examples. The definition of the solving degree and Caminata-Gorla Theorem
3.1 moved out of Section 7 into Section 2.6. Twelve bibliography entries
were added. No bound, numeric value, theorem statement or evidence label
changed and the abstract is byte-identical; the PDF is now 74 A4 pages,
built with pdfLaTeX with no warnings or overfull boxes, and the publication
guard passes 497/497 with 70 tests.

The editorial pass of 17 December (PR #687) changed prose only
(revision-history wording, the undefined acronym FEI, em dashes, the
Appendix B audit paragraph, Lean jargon) and rebuilt the PDF with the same
toolchain: 69 pages, abstract unchanged, publication guard 497/497.

The dated revision and audit entries below are historical records. Their
counts and statements about remaining formalization refer to the versions
they identify, not to the current N49 source.

## Historical preparation and revisions

**Status, 20 November 2026:** ready for submission at that snapshot. The revision of 20
November is a readability pass: the abstract now explains what the last
fall degree is and states the contrast with the first fall degree (both
already proved in the paper; no new claim), and the manuscript gained three
conceptual figures in the background and roadmaps for the later sections.
What remains is the
author's own confirmation of the ePrint form (license, publication
information, authorship) and the submission itself, which only an author can
make. The cleanup of
17 November put the full proof of the growth theorem into Appendix C,
shortened the abstract, added a statement on the use of AI tools (the author
must confirm its wording before submission) and removed wording about
earlier drafts. The revision of 18 November shortened the abstract further,
added a significance paragraph in the introduction, and added the
second-engine corroboration at depth 14 on the unit instance over p = 65537
([update note](latest-update-20261118.md)). The revision of 19 November
(abstract unchanged) adds the remaining corroborations of those runs: a
third, separately written lift of the second engine's depth-14 spaces on
both unit instances (1 in V_7), its depth-14 closure over p = 163841, and degree-6 closures
without 1 at depths 15 and 16 whose profiles follow the recursion predicted
on 10 November; none is a certificate, and LFD <= 7 at depths 15 and 16 is
open ([update note](latest-update-20261119.md)). Also on 19 November the
E6 proper-ideal growth theorem of PR #33 was folded into item (5) of the
target-of-order-two theorem: the lower bound holds at every admissible prime
for k >= 38 without a unit-ideal premise, which also settles the
Fermat-factor caveat of item (4) in that range; the capped local searches of
PR #35 were merged as a record and change no claim. The records of the second engine and of the third lift,
the lift itself and a standalone extract of the engine (gated here against the recorded closures) were then
moved from `isogeny-labs/crypto` into [`../second-engine/`](../second-engine/README.md), and the paper cites
those paths; the runs were made with binaries built from crypto commits listed in
[`PROVENANCE.md`](../second-engine/PROVENANCE.md). It
combines the rational prime-field growth results, the solving-degree section
and the kernel-checked function field and pole orders for targets that are
not of order two (Proposition "Function field and pole orders"). No ePrint
submission or editorial acceptance is recorded by this review. This is a
technical and artifact review, not independent certification of every proof.

Title: *Last fall degrees of elliptic curve summation systems: machine-checked
bounds and exact values*, Adam Buran.

- [Manuscript PDF](curve-lfd-bounds.pdf), with its [LaTeX source](curve-lfd-bounds.tex).
- [Review, corrections and remaining evidence gaps](../docs/reviews-publication-20261114.md).
- [Submission form sheet](eprint-curve-lfd-bounds/EPRINT.md) and
  [plain-text abstract](eprint-curve-lfd-bounds/eprint-abstract.txt).
- [Draft request for an outside review](eprint-curve-lfd-bounds/REVIEW-REQUEST.md)
  (recipient to be chosen by the author; not sent).

**Pre-submission check, 22 November 2026** (no source, abstract or PDF
change): the form was re-read, the skill's form generator and the 452
publication checks pass, a separate pdfLaTeX build passes the build gate,
and every clause of the abstract is mapped to its evidence label in
[`proof-status.json`](proof-status.json) (`abstract_claims`); details in the
form sheet. Still owed by the author: confirm the form fields and the "Use
of AI tools" wording, submit, then record the ePrint number in
`../CITATION.cff`, here and on the website.

**Revision, 24 November 2026** (PR #59): the finite FFD/LFD grid and two
exact split (5,3) instances are reported with a portable evidence package in
`../experiments/ffd-lfd-grid-20261124/`. The depth-14 and depth-18
publication obligations remain explicit. The manuscript and PDF were rebuilt;
the abstract is unchanged.

**Revision, 24 November 2026** (PR #58): the abstract gains the
owner-approved clause on growth with any fixed number of summands
(Corollary "Growth for every number of summands"); `eprint-abstract.txt`,
`proof-status.json` (`abstract_claims`) and the submission sheet are
resynced. No other source change.

**Revision, 23 November 2026** (PR #49; abstract unchanged, owner-approved
text kept). New Section 6.3, Corollary "Growth for every number of
summands" (written proof): fixing all but two summands to cancelling pairs
of factor-base points maps the m-summand closure into a two-summand closure
whose generator lies on the same curve model, so the growth bound
floor((k-10)/14)+1 holds for unit-ideal direct presentations with any fixed
m, on every nonsingular curve and for all but at most three targets, with
unit instances on every curve once p > 2^(m(k+1)+1)+12. The reduction is
kernel-checked with the splitting property as a hypothesis
(`formal/ICFallDegrees/GrowthSlice.lean`); the membership of the sliced
generator in the curve-model ideal uses the defining property of S_(m+1)
and is checked numerically (`../experiments/higher-summand-identities/`).
The bound exceeds the constant floor m(m-1)+1 only from k = 90 (m = 3) and
k = 167 (m = 4), and with it no cost-model crossover moves up to 2^1024
(exploratory, `../experiments/ic-costmodel/`). Remark 28 records the PR #45
route through a point of order two (identities re-checked independently).
The ECDLP section, limitations, future directions, conclusion and the Lean
table were updated to match.

## Companion literature note

[Semaev splitting and Gröbner-basis cost](../docs/proofs/semaev-splitting-cost.md)
formalizes a published binary-field benchmark and proves a resultant
correspondence on a restricted locus. It is a written note, not a
kernel-checked result or an independently reproduced benchmark, and makes
no new claim about this manuscript's presentations or asymptotic costs.

## Scope and evidence

The manuscript gives bounds on specified polynomial presentations, exact
finite-instance closure results, and a conjectural depth profile. Its chain,
selector and carry bounds have a saved source-bound Lean audit. The growth
theorem retains its written proof in the full arbitrary-field scope. Its
general Lean reduction has an explicit curve-model hypothesis; the earlier
order-two family discharges it (over the complex numbers for a
one-parameter family of curves, and for every allowed rational parameter over admissible prime fields above
an explicit denominator-sensitive cutoff; E6 retains the sharper cutoff B_k=9^(4^k)). The new prime-field
construction discharges actual spread and FEI for nonsingular short curves
with rational targets `t*Y != 0`, and the canonical E0 family now has the
closed unit-and-least-LFD existence theorem above. This does not enlarge
the formal endpoint to the broader all-curve/Hasse corollary. For prime factors of Fermat numbers,
the ideal is proper (also kernel-checked), so the unit-ideal argument does not
establish the LFD lower bound; for k >= 38 item (5) of that theorem supplies
it from a degree-two witness, and below k = 38 it remains undecided. At depth 14 the lower bound is certified, and the upper bound
uses a degree lift replicated by a second implementation on both unit instances.
The lift still assumes that its input space is contained in the true degree-6
closure; the independent closed-space check proves the reverse inclusion.
There is no independent certificate for that input containment; since 18 November
it also follows if the later version of the second engine, whose degree-6 closure of
the unit instance over p = 65537 has the same dimension (one run, not certified),
adds only admissible products. Since 19 November a third, separately written lift of
that engine's space over p = 65537 also gives 1 in V_7 (one run, not certified). Binary replications
use the same engine. These qualifications are part of the paper's claims.
The manuscript makes no discrete-logarithm cost claim.

The rational prime-field extension passed Linux CI at `1c929ae`:
[run 43777495526](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/43777495526).
The complete build covers 225 modules and audits 883 distinct declarations
across 87 files; the default audit covers 671 declarations. All 275 recorded
source hashes match, with only the three allowed foundational axioms and no
project axioms or placeholders. The paper update preserves those Lean sources.
The new corollary, its explicit denominator guards, the six exceptional-prime
profiles and the finite rational-reduction checks are mapped to declarations
and records in the appendices.

Earlier build history follows. The saved audit covers 671 declarations of `Audit.lean` and matches every
recorded source digest. After the review of 14 November the complete project
was built from an empty build directory (macOS, Lean 4.19.0, pinned Mathlib):
all 217 modules build, and the 840 declarations over all files that print
axioms use only `propext`, `Classical.choice` and `Quot.sound`
(`../experiments/ic-lean/BUILD-COLD-20261114.md`). Two modules were added
afterwards (219 modules; incremental build, addendum of the same file). The workflow
`.github/workflows/ci.yml` repeats the build and audit on Linux for every
pull request. The archived cold build of 12 November covers the earlier 513
declarations.

The complete Linux audit subsequently passed at commit `49585b5`: 219 library
modules and 848 declarations across 82 audit files. The proper-ideal wording
correction changes no Lean declarations or proofs; the corrected sources also
passed the local 636-declaration audit. Original CI logs and the comparison of
all 270 source hashes are retained in
`../experiments/ic-lean/growth-verification-49585b5/`.

## Build and checks

From the repository root, with Python 3.10+, `requirements.txt`, Tectonic or
pdfLaTeX, and Poppler (`pdfinfo`, `pdftotext`):

```sh
python3 scripts/build_ic_curve_paper.py
python3 scripts/check_publication_artifacts.py
```

The build regenerates the sweep tables and all manuscript figures. It rejects
unresolved references, LaTeX warnings and overfull boxes before replacing the
PDF. The second command checks saved digests, audit-log/report agreement,
sweep identities and counts, the submission abstract, PDF metadata, page
format and first-page author/contact. It performs no Lean or closure replay.
If the abstract changes, update the submission text from the LaTeX abstract
and rerun the check. The pinned Lean reproduction is in
[formal/README.md](../formal/README.md); use a separate clean checkout and
retain its logs rather than overwriting the archived audit.

## Before submission

- CI on the submitted commit must pass both the default Lean audit and the
  all-module check (`scripts/lean_check_all.py`). The current registration
  selects 689 default names; its hosted adoption is pending. The historical reconciliation commit
  `1f3f55a` (PR #32) passed: 235 modules built, 1,038 declarations across 93
  files audited, and no axioms beyond `propext`, `Classical.choice` and
  `Quot.sound`. The older saved default audit covers 671 declarations and is
  not the full count.
- The data appendix cites the combined evidence commit `2cb270c`. It stays
  reachable only if this branch is merged with a merge commit; after a squash
  or a rebase, update the citation and rebuild.
- Read the review's remaining limits, particularly the depth-14 lift and the
  broader arbitrary-field written growth proof. An independent depth-14 certificate would strengthen
  the result; the qualified preprint does not claim to have one.
- The author confirms authorship, publication information and the ePrint
  distribution license. The earlier sheet's CC BY entry is a proposal.
- Every located citation (theorem, definition, lemma, table and section numbers)
  was checked against its source on 20 November 2026; see "Citation check"
  below. One item rests on the section titles only (Cox, Little and O'Shea).

The existing `paper/` layout is retained to preserve this companion repository's
published paths; this change adds no separate research manuscript.

The earlier complex rational-parameter extension is in
`formal/ICFallDegrees/GrowthRationalParameterClassification.lean`: the exact
complex grid-zero classification is a=-3,-1,1, and the growth window now
also covers every rational a outside {-3,-3/4,-1,1}, including a=0,2,-2.
The local default build and 644-declaration audit pass with compiled
dependencies reused; `experiments/rational-parameter-lean-20261114/` records
the commands and scope. Linux CI on the submitted commit is the independent
build check for this extension.

## Revised-paper synchronization

The prose and author contacts from `ml-cryptanalysis` commit `94290676` are
reconciled into this version. At that synchronization two contact addresses
appeared on page 1; since 16 November 2026 the only one, on page 1 and in the
submission sheet, is `adam@isogenylabs.io`. This
version retains the later companion corrections and fixed-curve growth
theorem. The PDF, figures, verification report and ePrint abstract were
regenerated from these sources; the build and all 295 publication checks
pass. `SYNC-94290676.json` records the artifact hashes and source commits.

After that synchronization the growth section of the manuscript was extended
(the kernel-checked theorem now covers a family of curves over the complex
numbers and proves properness of the ideal at Fermat-factor primes; Theorem "Growth for a
target of order two"). The abstract, the author block and the figures did not
change. `SYNC-94290676.json` is the record of the synchronized version and
its hashes of the manuscript source, PDF and build report describe that
version, not the current one; the current hashes are in
`../experiments/ic-curve-paper/verification.json`.

The prime-field extension is in `GrowthRationalPrimeNative.lean` and
`GrowthRationalPrimeCutoff.lean` under `formal/ICFallDegrees/`. For a=m/q
with q>0 it proves the least-LFD window for every admissible prime above
C=2^N H^(N*N)+2N+q+|m+3q|+|4m+3q|, with N=2^k and
H=3q+|m+2q|. The cutoff proves denominator invertibility and nonsingularity;
no lowest-terms assumption is needed. E6 retains the sharper 9^(4^k) cutoff.

## Revision of 16 November 2026

The manuscript sources of pull requests 13 (solving degree) and 19 (rational
prime-field growth) were merged; the one conflict, in the list of
contributions, keeps both items. New text: Section "Targets with nonzero
ordinate: the function field and two places", with matching sentences in the
contributions, the status paragraph of the growth theorem, the limitations,
the future directions, the conclusion, the Lean appendix and the data table.
The abstract gained no claim from that section, because it proves no growth
bound. The section on the solving degree and the abstract sentence about it
are those of pull request 13.

The fall-degree measurements of the `crypto` repository (stage B: three to
six summands) are the split presentation of Section "Three to eight
summands", with one free auxiliary per partial sum. On the cells both have
(three summands, depths 2 to 4) they equal the certified values of this
repository on every unit instance (`scripts/check_crossrepo_stage_b.py`).
The paper reports this agreement and distinguishes the completed certified
split-presentation cells from capped or external-only readings
(`../experiments/crossrepo-pkm-stage-b/`). The 2-isogeny arm of that study is
a different presentation and is not in the paper. An earlier version of this
note called the stage B values inconsistent with the bound 7 for three
summands; that compared the split with the direct presentation and was wrong.

Pull requests 1 (review note of 12 November) and 9 (clean build of the
582-declaration snapshot) are merged as archives; the current status notes
were kept where they conflicted.

## Latest paper reconciliation, 16 November 2026

This revision is based on frozen evidence snapshot `2cb270c` from pending
PR #24. The split-presentation table now includes exact values 6 and 7
on the completed cells; the five-summand depth-3 cell remains a lower
bound of 8 after an out-of-memory termination. The second implementation
of the depth-14 lift agrees on both unit instances over p=65537 and p=163841, with the
shared degree-6 producer limitation stated in the text. The reviewed
[update record](latest-update-20261116.md) distinguishes the saved large-run
records from the fresh bounded CPU replay. No cloud run was launched for
this paper update.

The prose pass retains the isogenylabs.io-only contact. The solving-degree
section and the kernel-checked non-two-torsion function field and pole
orders from the combined manuscript are preserved.

## Citation check, 20 November 2026

Each citation with a locator (`\cite[...]`) was checked against the source text,
and the paper's description of the cited result against its statement.

| Citation | Version read | Verdict |
|---|---|---|
| Caminata–Gorla [Def. 1.1] | arXiv:2112.05579v2 (1 Jun 2022) | Correct: solving degree = least d with rowsp(M_d) containing a Gröbner basis, M_d the iterated (Lazard-strategy) Macaulay matrix of Section 1. |
| Caminata–Gorla [Thm. 3.1] | same | Correct: for every degree-compatible σ, sd_σ(F) = max{d_F, max.GB.deg_σ(F)}. |
| Steiner [Lemma 7.4] | arXiv:2310.03637v2 and the ToSC 2024(1) PDF (pp. 357–411) | Correct in both: sd_DRL(F) ≤ max{d_F, max.GB.deg_DRL(F)}, with d_F defined from W_{F,d}, the row space of the single (non-iterated) Macaulay matrix (Def. 7.2). |
| Gorla–Mueller–Petit [Thm. 4] | arXiv:2011.01050v1 (only version) | Correct: systems with a simple zero; sd = least e with n independent linear forms in V_{E,e}, independent of coordinates and degree-compatible order. (Theorem 11 and Corollary 1, recorded in an older note, are the HFE bounds of the same paper.) |
| Huang–Kosters–Yang–Yeo [Prop. 2.8] | arXiv:1505.02532v2 | Correct; the proposition assumes the ideal radical, now said in the introduction ("zero-dimensional radical systems"). |
| Petit–Kosters–Messeng [§3.3], [Table 4] | author PDF, people.maths.ox.ac.uk | Table 4 ("Prime case, p − 1 subgroups") correct, and the paper's PKM column (4, 4, 5, 5, 5, 6, 6 for k = 2–5, 6–7, 8, 9, 10, 11) and the description of its set-up match. System (4) is defined in §3.1 and specialized to subgroups in §3.3: citation changed to [§§3.1, 3.3]. |
| Voloch 1985 [Theorem 4] | zbMATH review Zbl 0612.10011 (J. H. Silverman) | Correct: "The main result of this paper (theorem 4)", the S-unit bound m(m−1)(2g−2+|S|) over ℂ, found independently by Brownawell–Masser, improving Mason. |
| Garcia–Voloch 1987 [Theorem 1] | quotation "[Th. 1, GV87]" in arXiv:2107.11266, Thm. 3.1 (the article is paywalled) | Correct: linear independence over p^s-th powers iff a Hasse-derivative Wronskian is nonzero. Secondary source. |
| Silverman [Ch. II, §2] | citing literature (arXiv:2005.02920: [Sil09, Ch. II, Cor. 2.12]) | Correct at section level: §2 has the Frobenius map, purely inseparable of degree q. Secondary source. |
| Cox–Little–O'Shea [Ch. 2, §9] | authors' 4th-edition table of contents | 4th ed.: §9 "Refinements of the Buchberger Criterion" (new), §10 "Improvements on Buchberger's Algorithm" (the 3rd edition's §9, where the coprime criterion was Prop. 4). The book text was not available, so the citation is now [Ch. 2, §§9–10]; pin the proposition from the book if wanted. |

Not checked against the published journal versions of Caminata–Gorla, Gorla–Mueller–Petit and
Huang–Kosters–Yang–Yeo (paywalled); their numbering may differ from the preprints read.


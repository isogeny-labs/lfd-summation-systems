# IACR ePrint submission: Last fall degrees of elliptic curve summation systems: machine-checked bounds and exact values

Reviewed against the [current submission form](https://eprint.iacr.org/submit)
on 14 November 2026, again on 15 November 2026, again on 22 November 2026 and
again on 17 December 2026 (same fields, categories and license options each
time; see "Pre-submission check, 17 December 2026" below for the one
constraint that had not been recorded before). The abstract, the page count and the digests below are checked
against the manuscript by
`python3 scripts/check_publication_artifacts.py` (from the repository root).
Update this sheet after any change to the title, authors, abstract or PDF. Submit at
https://eprint.iacr.org/submit. **Only an author submits**: the license is
irrevocable, an accepted paper can never be fully removed, and every named
author must agree.

## Current source revision: exact E0 higher-summand family

The manuscript now states the kernel-checked Proposition
`prop:e0highergrowth`. For every `m >= 2`, `k >= max(24,m)` and threshold
`L`, it constructs an actual unit-ideal canonical E0 input over a prime
`p > L`, with `p % 3 = 2`, `2^k` dividing `p-1` and
`(2*2^k)^m+5 < p`, and a genuine least last fall degree in
`[floor((k-10)/14)+1, m*k+1]`. The actual target has `Y != 0` and
`t != 0,1,-2`; both parities retain the original source target `t`.
The abstract now includes this precise family alongside the broader
written claims already present.

N48 proves actual prime-field spread/FEI for nonsingular short curves
with rational `t*Y != 0`. N49 uses the canonical raw/normal-form parity
adapters, actual prime/unit witnesses and that FEI theorem. Direct
prime-ideal membership gives `C_m=0`; the old `4*(m-2)` preprocessing
route remains historical. The arbitrary-field/all-curve/Hasse corollary
retains its written-proof status. No native interpolation/DFT correctness
or characteristic-zero genus-one extension is asserted by the new result.

**Pending publication steps (17 December 2026):** N48 and N49 have
source-bound local qualification with 14 and seven selected audits, and the
root/default registration selects 689 names. A source-matched hosted receipt
now exists for that extension: the `ci` run
[49861241813](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49861241813)
on `main` at `6adf75f` (16 December 2026) reports `build: passed` under Lean
4.19.0 and Mathlib `c44e0c8e`, 689 audited declarations, no project axioms
and no placeholders, and its all-module check built 277 modules and audited
1496 declarations with no axiom beyond `propext`, `Classical.choice` and
`Quot.sound`. The manuscript cites that run in Appendix B. What remains
before submission is the author's own review, the ePrint form confirmations
below, and the must-fix item M1 of the pre-submission review of 1 December
(the degree-8 certificate for the split `(m,k)=(5,3)` cell). The historical
entries below retain their original scope; none is reused as hosted evidence
for N12-N49.

| field | value |
|---|---|
| Title | Last fall degrees of elliptic curve summation systems: machine-checked bounds and exact values |
| Authors (in order, UTF-8) | Adam Buran <adam@isogenylabs.io> |
| Affiliation / contact (on page 1) | adam@isogenylabs.io (a contact address; page 1 has no affiliation line, which the archive does not require when a contact address is given) |
| Abstract | paste `eprint-abstract.txt` (2243 chars; `$…$` math renders with MathJax) |
| Category | Attacks and cryptanalysis |
| Keywords | last fall degree, index calculus, summation polynomials, elliptic curve discrete logarithm, Lean (96 characters; see the note below) |
| Publication information | Published nowhere else (the author confirms; this sheet does not attest it) |
| Content | `../curve-lfd-bounds.pdf` (83 pages, A4; revised candidate, author review pending) |
| Additional notes (public) | empty for a first version; on a revision, what changed |
| Message to editors (private) | empty unless something needs explaining |
| License | CC BY (form option `CC BY: Creative Commons Attribution`), the licence of `paper/` in this repository (CC BY 4.0, `../../LICENSE-CC-BY-4.0.txt`); the author confirms, and checks it against any later venue's copyright agreement |
| Confirmation | tick after reading the acceptance, license and withdrawal conditions |

Enter each author with an email where known (at least one is required);
ORCID and ROR identifiers are optional.

## Historical source snapshots and artifact receipts

Regenerated on 19 November 2026 (revision below) on top of the combined
evidence snapshot of the manuscript merged in PR #32, which includes the merged manuscript and proof
work, the completed split-presentation records, the capped five-summand run,
both second-implementation depth-14 lift records in PR #24, the full proof of
the growth theorem (Appendix C), and the validation follow-ups of PR #31.
The limits of the input-space certificate remain in the manuscript.
The data appendix cites the frozen snapshot `2cb270c` for the records added
before 16 November; later additions cite their own commits. The dated
records below describe their respective source snapshots. The working-file
digest table identifies the revised candidate PDF, source and abstract.

Revision of 18 November 2026: shortened abstract (180 words, 1291
characters; previously 432 words), a significance paragraph in the
introduction, the full proof of the growth theorem in Appendix C, a statement
on the use of AI tools, and the second engine's degree-6 closure at k = 14 on
the unit instance over p = 65537 (a corroboration from the `isogeny-labs/crypto`
records at commit `98b7d87`, not a certificate; `../latest-update-20261118.md`).

Revision of 19 November 2026 (abstract unchanged): the remaining results of
the runs `paper-runs-20261118` from the `isogeny-labs/crypto` records at
commit `12308b4`, each a corroboration and not a certificate: a third,
separately written degree lift on the second engine's k = 14 spaces on
both unit instances (1 in V_7, same dimensions as the recorded lifts; the
p = 163841 lift from the records at commit `6fc6ccf`); the second
engine's k = 14 closure on the unit instance over p = 163841; degree-6
closures without 1 at k = 15 (p = 65537) and k = 16 (new unit instance over
p = 786433), whose profiles follow the recursion predicted on 10 November;
the prediction scoring, limitations and future directions updated
accordingly (`../latest-update-20261119.md`).

Revision of 19 November 2026, later the same day (abstract unchanged):
merged the E6 proper-ideal growth theorem (PR #33) into item (5) of
the target-of-order-two growth theorem: for $E_6$ over $\F_p$, every $k\ge38$ and
every prime $p$ with $2^{k+1}\mid p-1$, the lower bound
$\lfd>\lfloor(k-10)/14\rfloor$ holds whether or not the ideal is the
unit ideal, by a degree-two ideal witness rather than the unit-ideal
step. This also decides the Fermat-factor caveat of item (4) for
$k\ge38$. The capped local searches of PR #35 were merged as a record;
they do not change any manuscript claim.

Revision of 19 November 2026, last (abstract unchanged): the records of the
second engine's runs and of the third lift, the lift itself and a standalone
extract of the second engine were moved from `isogeny-labs/crypto` into this
repository (`second-engine/`); the paper now cites those paths. The runs were
made with binaries built from crypto commits `450d5b2` and `43d5c40` (listed
with their hashes in `second-engine/PROVENANCE.md`); the extract reproduces the
recorded closures that fit in 16 GB (`second-engine/gate-20261119/`).

Revision of 20 November 2026 (readability; abstract changed): the abstract
now says what the last fall degree is and states the contrast with the first
fall degree of the two-summand prime systems, $3$ or $4$ at every depth
(kernel-checked, `PrimeM2General.exact_ordinary_ffd`); it makes no claim that
the manuscript does not already prove or certify (1599 characters;
previously 1291). The manuscript gained a framing paragraph and three
conceptual figures in Section 2 (index calculus at a glance; the three
degrees; the degree-fall timeline), roadmaps for Sections 4 to 6 and for the
depth-11-to-16 evidence, and sentence-level splits in the introduction,
limitations, future directions and conclusion; one parenthesis in the future
directions now names both unit instances for the third lift, as Section 5.5
already did. No bound, label, citation or evidence label changed.

Revision of 20 November 2026, later the same day (abstract changed): the
abstract was rewritten for accuracy and readability after an independent
claim-by-claim audit (1278 characters; previously 1599). It now states the
assumption under test (a roughly constant solver degree as the factor base
grows), the kernel-checked bound $\mathrm{LFD}\le k+2$ at every depth
$k\ge2$, the exact values by depth range with the instances that carry them,
the corrected breakpoints of Petit, Kosters and Messeng, that the law
$\lfloor(k+14)/4\rfloor$ was fitted on $k\le13$, and the hypothesis
$p>2^{k+1}$ of the growth theorem; every clause was checked against the
manuscript body and the Lean sources. The text contains one non-ASCII
character, the "ö" of "Gröbner" (UTF-8). The manuscript body is unchanged;
`../proof-status.json` now lists the kernel-checked bounds the paper claims.

Revision of 20 November 2026, second cleanup pass (abstract unchanged): a
sharper prose pass removed remaining mechanical phrasing and tightened the
reporting text throughout, chiefly the depth-11-to-16 corroboration, the
multi-summand and depth-six accounts, the conclusion and the computational
appendices, and moved the not-certified larger split-cell readings into a
compact table. No theorem, lemma, definition, proposition, conjecture body,
proof, table value, figure, label, citation or evidence label changed, and
every numeric value of the previous version is preserved somewhere in the
text. Limitations gains a paragraph saying what the m>=4 data do and do not show: every exact cell with m>=4 but one is forced, the exception (4,4) lands on the onset bound, so no computed cell with m>=4 shows the degree above the onset, and the cell that would test it needs about 440 GB. Future directions gains the Lean path for the new theorem. The manuscript is now 59 pages (previously 60). The abstract and the
"Use of AI tools" paragraph are byte-identical to the previous version.

Revision of 20 November 2026, discrete-logarithm consequence (abstract
changed): the blanket sentence "We make no claim about the cost of discrete
logarithms" is replaced by the consequence the theorems already carry. In
the two-summand relation search of Petit, Kosters and Messeng, an attempt on
a target of order greater than two finds no relation exactly when its ideal
is the unit ideal (a short Frobenius argument, Section "What the results
mean"); there the solving degree equals the LFD, which the growth theorem
bounds by at least floor((k-10)/14)+1 for t != 0 and p > 2^(k+1). Each such
attempt therefore costs a Macaulay-matrix solver at least
binom(2k, floor((k-10)/14)+1) = 2^((0.44+o(1))k) columns, and estimates that
assume a bounded solver degree understate the relation-search cost by a
factor exponential in k. The abstract, introduction, contributions, the
section "What the results mean, and what they do not" and the conclusion
state this; the paragraph "What does not follow" now limits the claim to
the relation search (no total discrete-logarithm cost, no comparison with
Pollard rho). No theorem, lemma, definition, proposition, conjecture body,
proof, table value, figure, label or citation changed. The manuscript is now
60 pages (previously 59); the abstract is 1622 characters.

Revision of 20 November 2026, more summands and a cost model (abstract
changed): Section 5.8 now states the carry bound for every number of
summands (Theorem "Carry bound for every number of summands"): for the
direct m-summand presentation, m >= 3, LFD >= m min(k, m-1) + 1; the exact
value mk + 1 for k <= m-1 (kernel-checked for an arbitrary generator,
`CarryAllM.lfd_eq_full`; the grid step is a written proof); the onset
m(m-1) + 1 for k >= m when c_m(a,b,t) != 0 (kernel-checked for m = 3,
`CarryAllM.m3_onset`; for m >= 4 a written proof with a kernel-checked core,
the step outside Lean being the degree bound of S_{m+1} in each variable);
and genericity (at most m excluded targets per curve when char K = 0 or
char K does not divide kappa_m), with a proof sketch citing the validated
note `../notes/carry-allm.tex`. The second engine's depth-growth closures
(`experiments/msum-growth/`) are added as corroborations, not certificates:
three summands 7 at k = 2..5, 8 at k = 6, >= 8 at k = 7; four summands 13 at
k = 4, >= 13 at k = 5. Section "What the results mean" adds the m-summand
consequence of the proved floor and, as a clearly labelled model-based
conclusion, the fully charged cost model (`experiments/ic-endtoend/`,
`experiments/ic-costmodel/`): with the solver charged at the proved degree
floor, index calculus with m <= 8 does not beat Pollard rho between 2^40 and
2^256 (2.6 to 5.0 bits above rho at prices 0.1 and 1 GAE), with its
assumptions and the excluded literal-top-layer convention. "What does not
follow", the limitations, future directions, conclusion, contributions, the
Lean table and the data tables were updated accordingly. The abstract gains
one sentence (1796 characters; previously 1622); the manuscript is 63 pages
(previously 60).

**Revision of 23 November 2026** (PR #49; abstract and `eprint-abstract.txt`
unchanged). New Section 6.3 with Corollary "Growth for every number of
summands" (written proof; reduction kernel-checked with the splitting
property as a hypothesis, `formal/ICFallDegrees/GrowthSlice.lean`, built
locally and by the all-module CI step) and Remark 28 (the PR #45 route
through a point of order two); matching updates in the contributions, the
ECDLP section, limitations, future directions, conclusion and the Lean
table. The manuscript is 66 pages (previously 63). The PDF was rebuilt by
`python3 scripts/build_ic_curve_paper.py` with Tectonic 0.15.0 as the only
TeX engine on the `PATH`; before the edit, the same build reproduced the
committed PDF of 20 November byte for byte. Figures are byte-identical.

**Revision of 24 November 2026** (PR #58): the abstract gains the
owner-approved clause "and a two-summand slice extends the unbounded growth
to unit-ideal instances with any fixed number of summands" (Corollary
`cor:growthm`, mapped in `../proof-status.json`, `abstract_claims`);
`eprint-abstract.txt` is resynced (1908 characters; previously 1796). No
other source change; 66 pages; rebuilt with Tectonic 0.15.0 by
`python3 scripts/build_ic_curve_paper.py`.

**Certified-grid revision of 24 November 2026** (PR #59; abstract unchanged
from PR #58): the manuscript adds the finite FFD/LFD grid, the two exact
split (5,3) values, and explicit depth-14/depth-18 evidence limits.

Each of these entries describes its own source snapshot. The single digest
table in this sheet is the current one, further below; it is not the digest
table of any of these historical revisions.

**Artifact replay of 2 December 2026** (publication-receipt repair; no
manuscript revision). The unchanged canonical builder regenerated the PDF
and its receipt against the fresh, source-verified Lean receipt described
below. The manuscript source, abstract, `proof-status.json`, generated TeX
tables and numerical input data are byte-identical to the preceding source
snapshot. The PDF at that date had 66 A4 pages; its digest was
`bde12d9cb22255167666b6f2cf6bd91cdbe532990eaabd9003789259c963fbe3`.

This replay used pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), with the builder's
`-no-shell-escape` option and no compilation-time network access. Formats and
font maps were generated in a temporary directory from installed resources.
Documented local configuration restored the published version's Latin
Modern text font families, retained Computer Modern math, preserved the
original CMEX8 parentheses' Unicode labels, and disabled unused automatic
EPS conversion for the six explicitly included PDF figures. No manuscript,
builder, warning gate or publication checker was changed. All 66 pages were
rendered and visually inspected; the final Unicode-label correction leaves
every rendered pixel unchanged from that reviewed build. All fonts are
embedded and scalable. The PDF differs from the earlier Tectonic PDF in
encoding and some line/page breaks; the mathematical text and evidence labels
are unchanged. The regenerated figures have the same rendered pixels as
the previous figures. Exact configuration, hashes, failed preflight records
and page/text comparisons are under
`../../experiments/higher-summand-growth-20261202-newton-factorization/publication-repair/`.

**Candidate rebuild of 12 December 2026 (PR #621).** The unchanged paper builder
used Tectonic 0.17.0 and Matplotlib 3.11.2 with the current 689-declaration
Lean receipt. It produced a 70-page A4 PDF with no TeX warnings, overfull
boxes or unresolved references. The generated receipt matches every source
and output digest. All 70 pages were rendered and inspected in contact sheets;
the first-page author/contact, title metadata and embedded fonts were checked.
An immediate second build reproduced the PDF, figures, generated table and
receipt byte for byte with the same toolchain.
This is a build and layout check, not the author's final publication review.
The source and abstract digests are unchanged from the preceding table.

**Current build: 17 December 2026 (PR #686), engine changed to pdfLaTeX.**
The manuscript source was revised for the should-fix items of the
pre-submission review of 1 December (page-1 date, the hosted Lean receipt in
Appendix B, the attribution of the `k=90`/`k=167` onsets, two figure
captions, the hash-comparison future direction, two data-appendix rows and
one bibliography entry); the abstract is byte-identical to the preceding
revision, so the claim mapping in `../proof-status.json` is unchanged.
Tectonic was not available in this build environment, so
`python3 scripts/build_ic_curve_paper.py` used pdfLaTeX (TeX Live
2023/Debian, pdfTeX 1.40.25) with Matplotlib 3.11.2; the PDF producer is
therefore `pdfTeX-1.40.25` and no longer `xdvipdfmx`. This is the engine
change the pre-submission check of 22 November anticipated: the manuscript's
text layer now extracts the floor brackets and `≠` correctly (figure labels,
which carry Matplotlib's embedded fonts, still extract imperfectly). The
build gate passed with no LaTeX warnings, no unresolved references or
citations and no overfull boxes; the PDF has 70 A4 pages. An immediate
second build reproduced the PDF and the generated receipt byte for byte.
Every vector figure (`curve-sweep.pdf`, `lfd-depth.pdf`, `closure-dims.pdf`,
`msummands.pdf` and the rest) is byte-identical to the preceding build; only
the raster preview `paper/figures/curve-sweep.png` changed, in 45,379 of its
1,096,352 pixels, all of them glyph and line antialiasing from a different
font rasteriser, with every plotted mark, axis and label in the same
position. Page 1 was inspected (title, "Adam Buran", `adam@isogenylabs.io`,
the date 17 December 2026, the abstract) and the PDF metadata gives the
title above with author "Adam Buran".
`python3 scripts/check_publication_artifacts.py` passes all 497 checks (689
audited declarations, 3005 sweep systems) against the digests below. This is
a build, layout and consistency check, not the author's final publication
review, and it does not resolve M1.

**Selector bound beyond two summands, and six-summand closures, 19
December 2026 (PR #696).** Two additions. (1) Section 4.3 gains Theorem
"Selector bound for every number of summands" (written proof):
LFD <= (m-1)k + min(k,m-1) + 1 = min(mk+1, (m-1)k+m) for the direct
m-summand presentation, under the hypothesis that no fibre of the generator
vanishes identically. At m=2 it restates the kernel-checked k+2; for
k <= m-1 it is the chain bound mk+1; for k >= m it is smaller by k+1-m and
is the first bound here that improves on mk+1 at any number of summands.
Its two checked steps are recorded in `../../experiments/selector-msummands/`:
no fibre identically zero and at most 3 roots on 36 instances (m=2..6,
k=2..5), and LFD = d+1 exactly for one-block systems of chain degree d.
The bound is not formalized; the manuscript says so and records the Lean
path. (2) First certified closures with six summands: LFD = 13 at
(m,k)=(6,2) on six prime instances, agreeing with the value that
Table 10 previously carried from the generator degree and `thm:allm`
alone. The msummands figure and its guard now cover m=3..6. No existing
bound, numeric value, theorem statement or evidence label changed; the
abstract is byte-identical, so the claim mapping in `../proof-status.json`
is unchanged. The manuscript is now 76 A4 pages. Same toolchain, no Type 3
fonts, build gate clean. Digests and page count below updated.

**Significance pass of 19 December 2026 (PR #695).** Prose only, no new
result. The introduction gains a "Why this matters" paragraph stating the
assumption the published cost estimates rest on, the verdict, and the
direction of the result: it is a hardness result for summation-polynomial
index calculus, not an improvement to it, and nothing in the paper weakens
any curve. Section 6 gains a paragraph setting out how far the growth
statement now reaches, from the written two-summand theorem through the
kernel-checked order-two family, the rational prime-field corollary, the
every-m slice and the closed E0 family, and it names the open gap between
the proved slope 1/14 and the measured 1/4. Section 8's "What changes" now
leads with the headline instead of the ceiling. No bound, numeric value,
theorem statement or evidence label changed; the abstract is
byte-identical, so the claim mapping in `../proof-status.json` is
unchanged. Still 74 A4 pages, same toolchain, no Type 3 fonts. Digests
below updated.

**Background expansion of 19 December 2026 (PR #694).** Section 2 of the
manuscript was rewritten into a self-contained account of the four degree
invariants: a Macaulay-matrix and Lazard-strategy solver model with the cost
exponent made explicit (Section 2.2), the first fall degree with its
provenance, the competing notions of triviality and the first fall degree
assumption (Section 2.3), a new section on the degree of regularity that
separates the Bardet--Faugère--Salvy invariant from the number a solver
prints (Section 2.4), the last fall degree with the Caminata--Gorla
degree-fall characterizations (Section 2.5), a new section stating the
solving degree, the static XL degree and the order-free total solving
degree (Section 2.6), and a comparison table with two separating examples
(Section 2.7). The definition of the solving degree and Caminata--Gorla
Theorem 3.1 moved from Section 7 into Section 2.6 and are no longer
restated. Twelve bibliography entries were added for sources the new text
relies on. No bound, numeric value, theorem statement or evidence label
changed, and the abstract is byte-identical, so the claim mapping in
`../proof-status.json` is unchanged. The manuscript grew from 70 to 74 A4
pages. Same toolchain as the preceding builds (pdfLaTeX, TeX Live
2023/Debian, pdfTeX 1.40.25, Matplotlib 3.11.2); the build gate passed with
no LaTeX warnings, no unresolved references or citations and no overfull
boxes, and the PDF embeds the same Type 1 SFRM font set as the preceding
build with no Type 3 bitmap fonts. (A first attempt in this build
environment produced Type 3 fonts and a text layer that lost the f-ligature
glyphs, because the `cm-super` T1 Computer Modern fonts were missing;
installing them restored the previous font set. Rebuilds of this manuscript
need `cm-super`, and `pdffonts` on the output is the check.) Digests and
page count below updated.

**Editorial rebuild of 17 December 2026 (PR #687, on top of PR #686).**
A prose-only pass on the manuscript source: revision-history wording
("now proves", "older route", "historical", "current ... pending") removed;
the acronym FEI, used in the contributions list without a definition,
defined at its first uses as the splitting property of Definition `def:fei`
(its name in the Lean sources); em dashes replaced by commas, colons or en
dashes, in tables included; the Appendix B audit paragraph condensed around
the hosted-run citation that PR #686 added; the rhetorical opening of the
depth-six section made a statement; the Lean-jargon "actual" dropped
outside declaration names. No bound, number, label, citation or evidence
status changed, and the abstract is byte-identical. The same builder,
pdfTeX 1.40.25 (TeX Live 2023/Debian) and Matplotlib 3.11.2, produced a
69-page A4 PDF (one page fewer, from the shorter Appendix B paragraph) with
no TeX warnings, overfull boxes or unresolved references; the figure PDFs
are byte-identical to the PR #686 build and `curve-sweep.png` was
regenerated. The generated receipt matches every source and output digest,
and `check_publication_artifacts.py` passes all 497 checks against the
digests below. This is a build and consistency check, not the author's
final publication review, and it does not resolve M1.

**Correction of 18 December 2026 (PR #688).** Remark `rem:binarydraft` no
longer describes the companion binary draft as "without named authors"; it
is by the author. One sentence changed, PDF rebuilt with the same
toolchain; digests below updated, abstract unchanged.

**Scientific-writing pass of 18 December 2026 (PR #689).** Prose-only
revision of the whole manuscript under the scientific-writing and
scientific-prose-style rules: sentences over 30 words split (432 to 92,
the remainder inside verbatim theorem statements and captions), at most
one semicolon per paragraph (390 to under 60, the rest in parentheses
and verbatim statements), lists in results, discussion, future-directions
and conclusion sections rewritten as paragraphs, repeated paragraph
openers varied, filler removed, the introduction's ECDLP sentence given
the hypotheses $t\ne0$ and $p>2^{k+1}$ that its evidence carries. Every
label, reference, citation, maths fragment, number and theorem statement
was checked mechanically to be unchanged; the abstract is byte-identical.
Same toolchain as the preceding build.

**Revision of 20 December 2026: M1 decided as option (b).** The owner chose
option (b) of must-fix item M1 in the pre-submission review of 1 December.
The split `(m,k)=(5,3)` cell is no longer reported as an exact 8. It is
reported as `LFD >= 8`, certified by independently replayed degree-7
exclusions, with `LFD <= 8` as a corroboration: that upper half rests on one
F4 engine trace-replayed in the same source, not on an independently written
implementation, and the repository's completion record keeps the degree-8
obligation open. The blanket claim that all LFD intervals are singletons is
withdrawn for that cell, Tables 7 and 9 carry the new reading, and the
limitations say so. S12 is applied with it: the preregistered study in the
other repository is no longer presented as independent at that cell, because
its reading comes from the degree at which F4 ends and its F4 modes include
the same source as our trace-replay witness.

The abstract makes no claim about that cell and is byte-identical, so the
claim mapping in `../proof-status.json` is unchanged. The manuscript is now
77 pages; the digests below are of this revision. Items **S10** and **S11**
remain open author decisions and are not applied.

*Font note, recorded because it nearly shipped.* The first rebuild on this
host embedded **Type 3 bitmap** fonts, because the Type 1 outlines for the
`T1` encoding were missing: the text layer then lost every `fi`/`fl`
ligature (100 occurrences extracted as `certi`, `nd`, `eld` and so on) and
the file was 277 KB smaller. Installing `cm-super` and rebuilding restored
the same **Type 1** subsets as the 19 December build (`SNYQVZ+SFRM1728`,
`TGOMFO+SFRM1200`, …), with Unicode maps. The committed PDF is that second
build: ligature loss 0, floor brackets and `≠` extracting correctly, and a
word-stream diff against the 19 December PDF showing only this revision's
own text and the table reflow it causes. A Type 3 PDF would have been a poor
submission file; anyone rebuilding this manuscript should check `pdffonts`
output before trusting the result.

**Revision of 20 December 2026: S10 and S11 applied — the abstract changes.**
The owner decided both on 20 December, with the review's own suggested
wording.

*S10.* The abstract said `LFD <= 7` at `k = 14` rests "on a degree lift with a
written proof". The body says it also rests on an uncertified input: the lift
needs `W` inside `V_6(14)`, which holds only if the degree-6 engine adds
nothing but admissible products, and neither property is certified. It now
reads "resting on a degree lift (written proof) of an input space whose
derivation is not certified".

*S11.* The abstract said "For the ECDLP this bounds the cost of these attacks
from below", which reads as a lower bound on the attack. It now bounds "from
below the cost of the Macaulay-matrix step of these attacks", and the
abstract adds the body's own disclaimer, "We prove no lower bound on the
total cost of a discrete logarithm." The claim's label in
`../proof-status.json` becomes "written proof (degree bound) under a
column-count cost convention", because cost there is the column count of the
full Macaulay matrix at the solving degree — a convention, not a theorem
about every F4 or MutantXL schedule.

**The abstract therefore changed**, for the first time since 24 November: it
is now 2243 characters, up from 2,101. `eprint-abstract.txt` was regenerated
with the same transform `scripts/check_publication_artifacts.py` applies when
it compares the two, and that comparison passes. No other claim moved; no
`abstract_claims` entry was added or removed. With M1 settled on 19–20
December, **no item of the pre-submission review is left open to the author**
except the ePrint form confirmations (M2).

**Revision of 22 December 2026: the m-summand selector bound is proved in
full.** Theorem `thm:selectorm` (`LFD <= (m-1)k + min(k, m-1) + 1` for the
direct `m`-summand presentation on nonsingular curves) was stated on 19
December with a fibre hypothesis and a proof sketch whose one-block step was
measured rather than proved. Both are now proved, and the sketch had a third
gap that is also closed: for `m >= 3` the product of the selector with the
generator exceeds the plain weight budget, and a block-capped product rule
(a selected block never has weight above `k`) is needed to keep the `m-1`
successive selections inside one budget. New Appendix "Proof of the
selector bound for every number of summands" (`app:selectorm`) gives every
step: the fibre lemma (an induction through the resultant recursion, over
the algebraic closure), the one-block lemma for generators of ordinary
degree at most `2^d` (with the remark that chain weight alone does not
suffice: `1 + X + X^4` over `F_17`, `k = 4`, has LFD 3), the lifting lemma,
and the projector assembly. The theorem's statement drops the fibre
hypothesis and gains the coset-base clause; the contributions, the
bounds overview, the two-sided table (`tab:twosided`) and the
formalization paragraph of Future directions are updated. **The abstract
is unchanged**; it could now cite the sharper bound for `m` summands, which
is the author's decision. The proof is executed with an enforced degree
budget by `experiments/selector-msummands/execute_proof.py` (every fibre
and every monomial on `m = 2, 3, 4` instances, all pass), and the one-block
lemma is measured by `check_univariate_general.py`. The manuscript is 83
pages (previously 77), Type 1 fonts only, 0 warnings and 0 overfull boxes.
`check_publication_artifacts.py` passes (497 checks), `pytest -q tests` 70
passed.

**Revision of 22 December 2026 (second): the reduction of the m-summand
selector bound is kernel-checked.** New Lean modules
`formal/ICFallDegrees/SelectorMBlock.lean`, `SelectorLift.lean`,
`SelectorOneBlock.lean` and `SelectorWeights.lean` prove
`LFD <= (m-1)k + d + 1` for every `1 <= d <= k` and every generator in the
`m` summand coordinates with exponents at most `2^d` whose fibres over the
grid are nonzero (`SelectorMBlock.lfd_bound`; `lfd_bound_min` is the paper's
form `(m-1)k + min(k, m-1) + 1`, `prime_field_lfd_bound` the prime-field
entry point), with the block-capped product rule, the one-block recursion
and its digit-weight bookkeeping as kernel-checked lemmas; every declaration
depends only on `propext`, `Classical.choice` and `Quot.sound`. The fibre
lemma of the appendix (exponent bound and nonzero fibres for the summation
polynomial itself) is not formalized and enters the Lean statement as a
hypothesis, so `thm:selectorm` is kernel-checked modulo that lemma. The
formalization paragraph of Section 4 and the Future-directions paragraph say
so; the modules are deliberately outside the pinned audit set, as
`ChainMonomialDegree.lean` is. No bound, value or evidence label changed and
**the abstract is unchanged**. The manuscript is 83 pages, Type 1 fonts only,
0 warnings. `check_publication_artifacts.py` passes (497 checks),
`pytest -q tests` 70 passed.

**Revision of 22 December 2026 (third): the m-summand selector bound is
kernel-checked in full.** New Lean modules
`formal/ICFallDegrees/SylvesterDet.lean` and `SummationPolynomial.lean`
formalize the fibre lemma `lem:fibrem`. The pinned Mathlib has no
resultant, so the summation polynomials `S_n` are defined by the recursion
with the resultant taken as the determinant of the explicit Sylvester
matrix of formal degrees `(2^(n-3), 2)`; the exponent bound `2^(m-1)` per
variable is a column-sum bound on the degree of a determinant
(`Summation.degreeOf_S_le`), and the nonvanishing of every fibre over the
algebraic closure for `4a^3 + 27b^2 != 0` is proved without the product
formula, through the kernel of the Sylvester map over a field
(`Sylvester.det_ne_zero_of_isCoprime`, `det_ne_zero_of_roots`;
`Summation.fibreB_ne_zero`, `fibreC_ne_zero`). These discharge the two
hypotheses of `SelectorMBlock.lfd_bound_min`, so
`Summation.selector_lfd_bound` is `thm:selectorm` for the direct
presentation's generator with no hypothesis beyond nonsingularity and a
primitive `2^k`-th root of unity (`selector_prime_field` over `ZMod p`).
The same degree bound makes the inequality of `thm:allm`(2) kernel-checked
for every `m` (`Summation.allm_onset`), together with the leading-term
equality `deg g = m(m-1)` (`Summation.gen_totalDegree_eq`); the hypothesis
`c_m(a,b,t) != 0` of that part is kernel-checked only at `m = 3`. Every declaration depends only on `propext`,
`Classical.choice` and `Quot.sound`. The formalization paragraph of
Section 4, the status paragraph of `thm:allm`, the Lean table and the
remark after `lem:fibrem` say so; the Future-directions paragraph
"Formalizing the fibre lemma" is removed. No bound, value or evidence label
changed and **the abstract is unchanged**. The manuscript is 83 pages,
Type 1 fonts only, 0 warnings. `check_publication_artifacts.py` passes (497 checks),
`pytest -q tests` 70 passed.

**Revision of 23 December 2026: the coset extension of the selector bound
is kernel-checked.** New Lean module `formal/ICFallDegrees/SelectorCoset.lean`
proves `thm:selectorm` for every coset factor base `x_i = c_i u_i` with
`c_i` in `K*` (`Coset.selector_coset_lfd_bound`, prime-field form
`selector_coset_prime_field`), and at `m = 2` the coset claim of
`thm:selector` (`Coset.two_summand_coset`). A coset base leaves the chain
system alone and scales the generator variable by variable, so the exponent
hypothesis survives by support inclusion and the fibre polynomials of the
scaled generator are the fibre polynomials at the scaled point composed with
`X -> c_m X` (`Coset.q_scale`), nonzero because the fibre lemma holds at
every point of the algebraic closure. Every declaration depends only on
`propext`, `Classical.choice` and `Quot.sound`. The Scope paragraph of
Section 8 no longer lists the coset extension as not kernel-checked; the
formalization paragraph of Section 4, the note after `thm:selector` and the
Lean table say so. No bound, value or evidence label changed and **the
abstract is unchanged**. The manuscript is 83 pages, Type 1 fonts only,
0 warnings. `check_publication_artifacts.py` passes (497 checks),
`pytest -q tests` 70 passed.

**Revision of 23 December 2026 (second): the chain-degree lemma is
kernel-checked.** New Lean module
`formal/ICFallDegrees/SelectorChainDegree.lean` proves `lem:degree`, that the
normalized generator `NF(S_{m+1}(x_1, …, x_m, t))` has chain degree at most
`m min(k, m-1)`, hence at most `mk`
(`ChainDegree.gen_chainDegree_le`, `gen_chainDegree_le_mul`, and
`coset_chainDegree_le` for a coset base). The digit count is the one of
`ChainMonomialDegree.lean`, the exponent bound `2^(m-1)` is `lem:fibrem`(a)
through `Summation.degreeOf_S_le`, and the boundary value `2^(m-1)` itself,
a parenthesis in the written proof, is `weight_two_pow_le_one`. Every
declaration depends only on `propext`, `Classical.choice` and `Quot.sound`.
The lemma's evidence label changes from "written proof" to "kernel-checked"
and the Scope paragraph of Section 8 no longer lists it; what Scope still
lists as not kernel-checked is the local-to-global step for prime chains and
the degree lift. No bound or value changed and **the abstract is
unchanged**. The manuscript is 83 pages, Type 1 fonts only, 0 warnings.
`check_publication_artifacts.py` passes (497 checks), `pytest -q tests`
70 passed.

**Revision of 23 December 2026 (third): the local-to-global rank criterion
is kernel-checked.** New Lean module `formal/ICFallDegrees/RankCriterion.lean`
proves the upper-bound criterion of Section 2 in general
(`RankCriterion.lfd_bound_of_rank`): if evaluation at a finite zero set `Z`
is onto `K^Z` from the polynomials of degree at most `s0 < D`, and if
`dim V_D + |Z| = dim M_{<=D}`, then `LFD <= D`. It builds the quotient
algebra and the linear section that
`LocalReductionBound.lfd_bound_of_local` needs, puts the closure inside the
degree-bounded vanishing space by `closure_minimal`, and identifies the two
by rank-nullity on the restricted evaluation map
(`finrank_vanishingSpace_add_card`) together with
`Submodule.eq_of_le_of_finrank_eq`. `chain_lfd_bound_of_rank` is the
instantiation for a prime chain system, with the chain equations discharged
at the tower of squares of a grid point (`eval_chainPolynomial_tower`). The
evaluation rank and the closure dimension stay hypotheses, as the recorded
closures do in `DepthFourteen`: a run is what certifies them. Every
declaration depends only on `propext`, `Classical.choice` and `Quot.sound`.
The Scope paragraph of Section 8 now lists only the degree lift as not
kernel-checked. No bound or value changed and **the abstract is unchanged**.
The manuscript is 83 pages, Type 1 fonts only, 0 warnings.
`check_publication_artifacts.py` passes (497 checks), `pytest -q tests`
70 passed.

**Revision of 23 December 2026 (fourth): the onset coefficients beyond three
summands are reproduced from the formalized recursion.** New experiment
`experiments/onset-coefficients/` recomputes the onset coefficient `c_m` of
`thm:allm`(2) from the Sylvester-determinant definition the Lean modules use
(`Summation.S`, `Sylvester.res`), rather than from the note's own `S_{m+1}`:
the determinant is evaluated over a prime field, the top coefficient is
extracted by tensor Lagrange interpolation on `2^(m-1)+1` nodes per summand
variable, valid by `Summation.degreeOf_S_le`, and `c_m` is solved on the
weighted monomial basis of weight `m`. It returns the note's closed forms for
`c_2` through `c_5` exactly, over both `2^61 - 1` and `2^31 - 1`, with check
points outside the solve set; `c_m(0,0,1)` equals `kappa_m` from the partition
formula for every `m` computed, and the three recorded four-summand instances
U1, U2 and `P-m4k3-p193` reproduce their recorded values, so `c_4 != 0` on each.
The determinant of the formalization and the resultant of the note therefore
agree on these coefficients, sign and normalization included. This is a
computation, not a proof: `thm:allm`(2) stays kernel-checked at `m = 3` only,
and the experiment's README records why a kernel check at `m >= 4` is out of
reach of the present modules. The note's numerics paragraph and the paper's
evidence table name the script. No bound, value or evidence label changed and
**the abstract is unchanged**. The manuscript is 83 pages, Type 1 fonts only,
0 warnings. `check_publication_artifacts.py` passes (497 checks),
`pytest -q tests` 70 passed.

| file | SHA-256 |
|---|---|
| `paper/curve-lfd-bounds.pdf` | `3340923fa3b9446b393375b8479ac0191e7067efe681bf8a6d6ec7d7ece1ae09` |
| `paper/curve-lfd-bounds.tex` | `857dc5303cdb6dff88a71844f621e7281ae2453a21ddcf57edb14a806cee1f53` |
| `paper/eprint-curve-lfd-bounds/eprint-abstract.txt` | `7c7e3930a61fd8a2752e6373f2e00d41acdf9089dec4ee0722cbc498d8af2e56` |

The digests of the preceding builds were `42cbfd0d…0b2355` (PDF) and
`23e2294f…a3a732` (source) for PR #714 of 23 December,
`59e406b1…773cd7` (PDF) and
`99b49f65…b86a3e` (source) for PR #713 of 23 December,
`a7336f41…a981f8` (PDF) and
`83715b3e…7bee1b` (source) for PR #712 of 22 December,
`da9ad936…0dac17` and `14eb6bba…2d6b7f` for PR #711 of the same day, `1d4cb569…aa2c7` and
`cb176bac…1863bc` for the 19 December background expansion,
`6f2ecfd2…f23b` and `8ec136df…22c93` for PR #686 of 17 December, and `a9540a3e…ca3f`
and `7d7ae463…8f3e` for PR #621 of 12 December; the abstract digest is
unchanged throughout.

**Historical build history (not the current PDF).**
The PDF was regenerated on 20 November 2026 with Tectonic 0.17.0
(conda-forge; bundle `tlextras-2022.0r0`) by
`python3 scripts/build_ic_curve_paper.py`, run with only Tectonic on the
`PATH` (the script prefers pdfLaTeX when it is installed); the PDF producer is
xdvipdfmx and the figures are byte-identical to the previous build. The
earlier build of 20 November used pdfTeX 1.40.25; the versions of 19 November
also used Tectonic 0.17.0.
After the citation check of 20 November (three citation locators corrected; see
`../README.md`, "Citation check"), the PDF was rebuilt with Tectonic 0.17.0 built
from crates.io (`cargo install tectonic --version 0.17.0 --locked`), again with
only Tectonic on the `PATH`; the producer is xdvipdfmx and the figures are
byte-identical to the previous build.
The historical artifact hashes identify their corresponding reviewed files; no byte-for-byte
reproducibility claim is made for other TeX engines.

Historical Lean receipt of 20 November 2026 (superseded by the hosted run 49861241813 of 16 December 2026 recorded at the top of this sheet): that saved default audit reports 679 declarations (taken from the CI artifact `lean-audit` of run 44815755702 on commit 13415c6, artifact digest sha256:269350ad…4c58; it adds the eight `CarryAllM` declarations). Final PR CI builds
all modules and checks every printed axiom list with
`python3 scripts/lean_check_all.py`, including the non-two-torsion modules
outside the older default audit, and the modules added by PR #31. The merge
is gated on that final CI run; see PR #32 for the tested commit and run.
This sheet does not treat the older saved audit as evidence for modules
added later.

**Prior Lean receipt, verified 2 December 2026.** The successful Lean job
of hosted run `46997638627`, artifact `15669859253`, regenerated the canonical
receipt using the pinned Lean 4.19.0 and Mathlib revision
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. Its actual tested merge was
`caa45a6c23917b335508543ff4707d7c1e963b68`; all 294 recorded source hashes
match this repair's sources. The adopted, unmodified
`experiments/ic-lean/verification.json` has SHA-256
`4223fae7c176d363f5c4fec1a80f1cd18f56f5abed439aebb60a40e229054622`,
which that paper-build receipt records as an input. Its default audit
still covers 679 declarations. The separate successful all-module audit
covers 1,055 unique declarations, including the nine N9 padded-resultant
declarations; that separate scope is not represented by the number 679.
The generated `experiments/ic-curve-paper/verification.json` has SHA-256
`39287b07f100b7dc007f73f9d6ad94cc011b9ee2bbb027ea4c53f9979e91c259`
and binds that Lean input to the PDF digest in the table above.
This receipt refresh changes no manuscript theorem or proof-status claim
and does not complete the higher-summand growth theorem. See the recorded
hosted-adoption and final paper-replay evidence for the exact custody and
validation chain.

**Historical N11 Lean receipt and artifact replay, verified 3 December 2026.**
The successful Lean job `144084336763` of hosted run `47057418333` produced
artifact `15699057608`. Its archive SHA-256 is
`52d69f816fef3a5e529ca33eb16f6c6eece92f823fbbf96cd275e1b6fdfcde2d`.
The actual tested merge `4b68d9986bf1fdd86bb9d6044aedd6afa8b3138b` has
exactly the published proof commit's tree. All 296 canonical source hashes
match that tree, including the N10/N11 build registration. The canonical
audit still has 679 declarations; the separate all-module audit passed 240
build targets and 101 audit files, with 1,172 printed answers covering 1,085
unique declarations. All 13 N11 universal-interchange declarations agree
with their independently reviewed local receipt. Only propext,
Classical.choice and Quot.sound occur in the audited dependency sets.

The unmodified hosted `experiments/ic-lean/verification.json` has SHA-256
`57d7dbe78eee239a87e8f943332b9f157112c10b5ccf920ff8819bb1c99a9789`.
Running the unchanged canonical paper builder against it, using the same
offline configuration as the prior replay, produced the paper-build receipt
SHA-256 `2e6039344d747f70db55f7b073afb0839059e2c4cd8d21d1a6762a08c8f6b909`.
The PDF and all figures are byte-identical to the preceding reviewed
66-page publication; the PDF digest in the table above is unchanged.
The manuscript, abstract, proof-status claims and numerical data are also
unchanged. The unchanged publication guard passes all 459 consistency checks.

The originating workflow's Python job encountered the expected stale saved
Lake-configuration hash before this repair; the Lean job passed. The fresh
audit does not cover N12-N49. At that snapshot the full higher-summand
theorem had not yet qualified; the current local N49 theorem is recorded
separately above and awaits its own hosted adoption. Exact archive, job log, source verification,
adoption and paper-replay evidence are under
`../../experiments/higher-summand-growth-20261202-universal-interchange/publication-refresh/`.

## Checks of the preceding publication snapshot

- PDF builds without LaTeX warnings, unresolved references or overfull boxes.
- A4, author email on page 1, PDF metadata title matches the manuscript.
- Abstract agrees with the LaTeX source.
- Form constraints checked on 15 November 2026 and again on the texts of 16, 18, 19 and 20 November (including the revision adding more summands): the abstract is ASCII except the "ö" of
  "Gröbner" in the text of 20 November (later), as in the texts before 16 November, with `$…$` math only (no `\emph`, `\cite` or other text commands; the form asks
  for at least 64 characters), and every keyword phrase is at most 40 characters.
  The abstract changed again on 24 November, so that check was repeated on the
  current `eprint-abstract.txt` on 17 December 2026: 2,101 characters (above
  the form's minimum of 64, and the form states no maximum), ASCII except the
  same "ö", no HTML tags, and only the math commands `\colon`, `\ge`, `\le`,
  `\lfloor`, `\mathbb`, `\mathrm`, `\max`, `\min`, `\ne` and `\rfloor` — no
  `\emph`, `\cite` or other text command. Every keyword phrase in the revised
  keyword line is at most 40 characters and the whole line is 96, inside the
  120-character cap.
- Mathematical and reproducibility limits: see `../README.md` and
  `../../docs/reviews-publication-20261114.md`.
- Publication information and license require the author’s confirmation at submission;
  this sheet does not attest that no other submission or publication exists.

## Pre-submission check, 22 November 2026

No manuscript source, abstract or PDF changed in this check; the digests
above still match the files.

- **Form.** The submission form and the operations page were re-read on 22
  November 2026: the same fields, the same seven categories and the same six
  licences; the PDF must fit A4 or US Letter and include the author emails;
  the first page must give the title, author names and a contact address or
  affiliation.
- **Generator.** `.agents/skills/iacr-eprint/scripts/eprint_form.py`
  (workspace trunk) run on this manuscript and the committed PDF, with the
  category, keywords and licence above: every hard rule passes. Its abstract
  output differs from `eprint-abstract.txt` only in leaving `Gr\"obner`
  unconverted; paste `eprint-abstract.txt`, which has the UTF-8 "ö".
- **Build.** A separate build from the same sources with pdfLaTeX (TeX Live
  2023, pdfTeX 1.40.25, Ubuntu 24.04) passed the build gate of
  `scripts/build_ic_curve_paper.py`: no LaTeX warnings, no unresolved
  references or citations, no overfull boxes, 63 A4 pages, figures
  byte-identical. Its PDF differs in bytes and in some line breaks from the
  committed Tectonic PDF, as expected across engines; the committed PDF
  remains the submission file. The text layer of the committed PDF extracts
  the floor brackets and "≠" as `b c` and `6=`; the pdfLaTeX build extracts
  them correctly. If that matters for indexing, rebuild with pdfLaTeX and
  update the digests and this sheet before submitting.
- **Artifact checks.** `python3 scripts/check_publication_artifacts.py`:
  452 checks passed (679 audited declarations, 3005 sweep systems).
- **Page 1.** Inspected: title, "Adam Buran", `adam@isogenylabs.io`, the
  date and the abstract. PDF metadata: title as above, author "Adam Buran".
- **Use of AI tools.** The paragraph is present (page 3, end of Section 1);
  it names the assistants and says that the proof reviews of Appendix B.4
  ("Independent checks") were AI sessions, not human experts. The author
  must confirm its wording (open owner question since PR #27).
- **Claims against `../proof-status.json`.** Every clause of the abstract is
  mapped there (`curve_bounds_manuscript.abstract_claims`) to its evidence
  label: one kernel-checked bound (LFD ≤ k+2), exact computations (the values
  4, 5, 6 and LFD ≥ 7 at k = 14), a lifted upper bound at k = 14, an
  empirical law, written proofs (growth, solving degree, relation-search
  cost) and the m-summand bound (written proof, kernel-checked core). The
  abstract names each label itself, except that the relation-search
  sentence does not repeat that it rests on the written growth proof of the
  sentence before it. No independent human review exists
  (`independent_review: not obtained`).
- **CI.** The `ci` workflow (Python self-tests, Lean build and axiom audit
  with `scripts/lean_check_all.py`) passed on `main` at `7a54f8a`, run
  44864341390. CI on the merge of this sheet's pull request is the check
  for the submitted commit.
- **Work not in this manuscript.** `isogeny-labs/ml-cryptanalysis` PR #356
  (merged 22 November 2026) proves sharper growth constants in Lean there,
  not here: LFD ≥ ⌊(k+1)/14⌋+1 for k ≥ 27 and ⌊(k−5)/13⌋+1 for k ≥ 31
  under the same curve-model hypothesis, and sharper E6 windows (six modules
  `Growth*Sharp`, `GrowthSlope`; written parts still unreviewed). This
  manuscript's weaker statements, ⌊(k−10)/14⌋+1 for k ≥ 38, remain correct.
  The author decides whether to port that work before submitting or in a
  revision.
- **Bundle.** This repository has no `make eprint` target; the form takes
  only the PDF, and the sources are this repository at the submitted commit.

## Pre-submission check, 17 December 2026

The form at <https://eprint.iacr.org/submit> was fetched and read again on
17 December 2026.

- **Unchanged.** The field order (Title, Authors, Abstract, Rendered
  abstract, Category and Keywords, Publication Information, Submission
  Content, Details, License, Confirmation), the seven categories (including
  `Attacks and cryptanalysis`) and the six licences (including
  `CC BY: Creative Commons Attribution`) are exactly as recorded on 22
  November. The abstract still has `minlength="64"` and no stated maximum;
  the PDF help still reads "The paper must be in PDF format and fit on ISO
  A4-sized or US letter-sized paper. The file should include the email
  address(es) of the author(s)."; individual keyword phrases are still
  "limited to at most 40 characters".
- **Correction.** The operations page is at
  <https://eprint.iacr.org/operations.html>; the bare `/operations` path
  returns 404. It is the page that carries "submissions must not be
  anonymous and state title, author name(s), and a contact address or
  affiliation(s) on the first page" and "Any author can submit a paper with
  a technical contribution in the field of cryptology."
- **Keyword length cap, not recorded before.** Besides the 40-character
  limit per phrase, the page's own `checkKeywords` handler marks the whole
  keywords field invalid above 120 characters ("At most 120 characters are
  allowed"). The keyword line carried in this sheet until today was 142
  characters, so the form would have shown it as invalid. The row above now
  holds a 96-character list; `Koblitz curves` and `Groebner bases` were the
  two phrases dropped, and the author may swap any of the five back in while
  the whole line stays at or below 120 characters (for example
  "last fall degree, index calculus, summation polynomials, elliptic curve
  discrete logarithm, Groebner bases" is 106).
- **Not re-run.** The generator
  `.agents/skills/iacr-eprint/scripts/eprint_form.py` was not re-run in this
  check; its result of 22 November stands, except for the keyword line,
  which changed today.

## Author's steps (only the author)

1. Read the form sheet above and confirm authorship, publication
   information, licence and the "Use of AI tools" wording; decide whether
   the sharper constants of ml-cryptanalysis PR #356 go into this version.
2. Optionally send `REVIEW-REQUEST.md` to an outside expert first.
3. Submit at https://eprint.iacr.org/submit with the fields above, the PDF
   `../curve-lfd-bounds.pdf` and the abstract `eprint-abstract.txt`.
4. After acceptance, keep the password, and record the ePrint number in
   `CITATION.cff` (`preferred-citation`), in `../README.md` and on the
   website.

## After acceptance

Keep the password from the acceptance email. Revisions go through
https://eprint.iacr.org/revise on the same number, never as a new entry.
Record the ePrint number in the paper's README.

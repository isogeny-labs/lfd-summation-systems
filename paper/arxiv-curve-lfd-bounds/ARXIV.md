# arXiv submission sheet: curve-lfd-bounds

Companion to [`../eprint-curve-lfd-bounds/EPRINT.md`](../eprint-curve-lfd-bounds/EPRINT.md),
which targets IACR ePrint. The two are independent: posting to one does not
affect the other, and the manuscript source is the same file.

**Only an author submits.** The licence choice is irrevocable, anonymous
submissions are refused, and the account is the author's. Everything below is
prepared for that person to paste or confirm; nothing here has been sent.

Requirements were read from `info.arxiv.org/help/submit_tex.html`,
`prep.html`, `tar.html`, `sizes.html`, `license/index.html`, `cross.html` and
`arxiv.org/category_taxonomy` on 26 December 2026. Where a rule below is
quoted, it is quoted from those pages.

---

## 1. Build the bundle

arXiv takes LaTeX **source**, not a PDF.

```sh
python3 scripts/build_arxiv_package.py
```

It writes `build/arxiv/arxiv-curve-lfd-bounds.tar.gz` (git-ignored) and prints
a JSON report. Upload that tarball. `--keep` also leaves the staged tree at
`build/arxiv/bundle/` for inspection.

The script assembles rather than stores the bundle, so it cannot drift from
the manuscript: a second copy of `curve-lfd-bounds.tex` and the figures in the
repository would go stale the first time either changed, and both change often.

### What it checks, and why each check is there

| Check | Reason |
|---|---|
| compiles **in isolation**, `TEXINPUTS` pinned to the staged tree | a missing `\input` or figure fails here, not after upload |
| 3 passes, `-halt-on-error`, no shell-escape | arXiv "does not permit such software to run during the TeX processing" |
| page count equals the committed PDF | the bundle must rebuild the manuscript, not merely compile |
| extracted text identical to the committed PDF | catches silent substitution |
| ligature count (`prime-field`) agrees | a T1 font fallback breaks text extraction while the log stays clean; this happened once here, see §6 |
| only `.tex` and used figures packaged | arXiv: "do not include any associated auxiliary file"; "do not include unused figure files" |
| deterministic tarball (sorted, fixed mtime, `gzip -n`) | the digest below is reproducible |

Last run: **passed** — 83 pages, text identical to the committed PDF,
0 overfull boxes, 0 LaTeX warnings, 0 undefined citations or references.

| | |
|---|---|
| Files | 9: main source, `curve-sweep-data.tex`, `solving-degree-data.tex`, 6 figures |
| Size | 281,948 bytes |
| sha256 | `9282be60383bc7380e097a1d6e30ef114917212d8a7718a87266ff64c947bc62` |

Six figures are packaged; eight others in `paper/figures/` are not referenced
by this manuscript and are deliberately left out.

---

## 2. Form fields

| Field | Value |
|---|---|
| Title | Last fall degrees of elliptic curve summation systems: machine-checked bounds and exact values |
| Authors | Adam Buran |
| Abstract | paste [`arxiv-abstract.txt`](arxiv-abstract.txt) (1,901 characters) |
| Primary category | **cs.CR** — Cryptography and Security |
| Cross-list | **math.NT** — Number Theory; **math.AC** — Commutative Algebra |
| Licence | **CC BY 4.0** |
| Comments | `83 pages, 6 figures. Lean 4 development, closure engines and records: https://github.com/isogeny-labs/lfd-summation-systems` |
| Journal-ref / DOI | leave empty (not published) |

**Primary category.** The taxonomy has no elliptic-curve-cryptanalysis
category; cs.CR "covers all areas of cryptography and security" and the result
is about the cost of an attack, so it is the fit. math.NT covers "arithmetic
geometry" and math.AC the Gröbner-basis side.

**Cross-list restraint.** arXiv: "It is rarely appropriate to add more than
one or two cross-lists," and "Bad cross-lists will be removed." Two are
proposed. **cs.SC** (Symbolic Computation) is a defensible third if the
author wants the Lean and closure-engine work seen there, but it would be the
third and is left out by default.

**Licence.** CC BY 4.0 matches `LICENSE-CC-BY-4.0.txt`, which already covers
`paper/`. arXiv: "The license chosen is irrevocable and cannot be changed."
Metadata is CC0 regardless of the choice.

---

## 3. The abstract is not the ePrint abstract

Two of arXiv's metadata rules force a separate file:

- **1,920-character limit.** "Abstracts longer than 1920 characters will not
  be accepted." The ePrint abstract is 2,245 characters, so it would be
  rejected as it stands.
- **ASCII only.** "Our metadata fields only accept ASCII input. Unicode
  characters should be converted to its TeX equivalent." The ePrint abstract
  contains `ö` and `≤`.

`arxiv-abstract.txt` is 1,901 characters, pure ASCII, one paragraph, and does
not begin with the word "Abstract" (arXiv asks that it not). Inequalities are
written `<=` and `>=`; `Gr\"obner` uses the TeX form the help page's accent
table gives for `ö`. Plain `Groebner` is an acceptable substitute if the
author prefers it.

Nothing was weakened in the shortening. The claim-limiting sentences are all
still there: the depth-14 upper bound "resting on a degree lift with a written
proof but no certificate", the law "fitted on k <= 13", "under explicit
nondegeneracy conditions", and "We prove no lower bound on the total cost of a
discrete logarithm."

---

## 4. `\pdfoutput` — deliberately absent

Widespread advice says to put `\pdfoutput=1` in the first lines when
submitting pdflatex source with PDF figures. **arXiv's current help says the
opposite**: "You should not use `\pdfoutput` to change the output format." Its
AutoTeX selects the engine itself, and under PDFLaTeX "figures can be included
in JPEG, PNG, or PDF format".

So the bundle does not carry it, and the manuscript compiles without it here.
If AutoTeX nevertheless picks DVI mode and rejects the PDF figures, rebuild
with `--pdfoutput` and re-upload; that is the one failure the flag fixes.

The canonical `paper/curve-lfd-bounds.tex` must not gain the line in either
case — its sha256 is pinned in the ePrint sheet.

---

## 5. Bibliography

The manuscript uses an inline `thebibliography`, so there is no `.bib` and no
`.bbl` to ship. arXiv runs BibTeX only "if at least one necessary `.bib` file
is missing", which does not arise. The last build reported 0 undefined
citations.

---

## 6. A failure worth remembering

A rebuild on 18 December silently produced a PDF 280 KB smaller than the
committed one, in which text extraction turned "prime-field" into "prime-eld".
The cause was a missing `cm-super`, so the T1 fonts fell back; the LaTeX log
was clean throughout. Installing `cm-super`, `lmodern` and
`texlive-fonts-extra` restored a byte-for-byte reproduction.

A submitted PDF with broken ligature extraction is not searchable or
copyable. The ligature check in §1 exists because of this, and it is the one
check here that no amount of reading the build log would replace.

---

## 7. Not done

- **The submission.** No arXiv account is attached to this session, and
  submission is an authenticated web form with a licence choice and
  moderation. This sheet exists so that the author does it in one pass.
- **Endorsement.** Not checked. A first-time submitter in cs.CR may need one.
- **Deciding arXiv instead of, or as well as, ePrint.** Both are prepared;
  which to use, and in what order, is the author's call.

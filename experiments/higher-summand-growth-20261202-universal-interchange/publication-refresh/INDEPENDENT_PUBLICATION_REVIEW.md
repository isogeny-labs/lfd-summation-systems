# Independent review: N11 hosted receipt adoption and paper replay

## Verdict

**Pass within the stated publication-repair scope.** The canonical Lean outputs are exact, unchanged members of the recorded hosted artifact. Their source inventory matches the actual tested merge, its tree equals the published proof commit's tree, and the paper replay changes no manuscript, abstract, proof-status, generated-data, PDF, or figure content. The submission sheet adds bounded receipt provenance and expressly excludes later continuation modules and completion of the full higher-summand growth theorem.

This is an independent custody, script, source-inventory, audit-output, and receipt review. The reviewer did **not** execute the adoption script, run Lean/Lake, rebuild the paper, rerun numerical controls, or rerun the publication guard. Verification used independent read-only Git, archive, byte, hash, and log checks. Only this review and its companion JSON were written.

The original workflow's aggregate result remains **failure**. Its Lean job succeeded. The Python saved-artifact guard failed on the stale Lake configuration hash, and nine later domain checks were skipped. The successful local artifact-consistency guard does not change that historical hosted result.

## 1. Tested tree and archive custody

| Binding | Independently checked value |
| --- | --- |
| Published proof commit | `6611f00423d9f8b495c504b8d876aafe930f01fd` |
| Actual tested merge | `4b68d9986bf1fdd86bb9d6044aedd6afa8b3138b` |
| Equal Git tree | `97c55e60579ca176cd2c2c29f125c60be0c33f45` |
| Hosted workflow run | `47057418333` |
| Successful Lean job | `144084336763` |
| Artifact | `15699057608`, `lean-audit` |
| Original ZIP size | 95,093 bytes |
| Original ZIP SHA256 | `52d69f816fef3a5e529ca33eb16f6c6eece92f823fbbf96cd275e1b6fdfcde2d` |
| Adoption-script SHA256 | `1e8f560500c1452f2b0225d4c5778d97dfd285dc66629f3dd5779c2ffb435adc` |
| Adoption-receipt SHA256 | `36244b3f5b4f2ee2f93458c4eb2801a35b0d3df8c244b8bd77a179a4852fe182` |

The ZIP digest and size match both saved artifact metadata and the hosted upload log. The artifact metadata binds it to the displayed run and published head. The full Lean job log records the actual tested merge, pinned compiler, canonical verifier invocation, all-module verifier invocation, successful results, and final artifact digest and identifier. Its hash matches the adoption receipt.

The ZIP passes CRC checking and contains exactly six distinct expected members: the three canonical `experiments/ic-lean` outputs and the three separate all-module outputs. Every member's digest and size matches the adoption record. All three current canonical files equal their corresponding ZIP payload byte for byte. The three preserved all-module files likewise equal the uploaded payloads. No canonical JSON field was manually repaired or synthesized by this adoption.

## 2. Adoption script and exact source inventory

`verify_hosted_adoption.py` was read in full without execution. Before writing outputs, it checks tree equality, the successful Lean job and steps, artifact size/digest/CRC/member inventory, tested and current source hashes, unchanged validation scripts and workflow, allowed axiom lists, source scans, audit counts and exits, and the N11 component binding. It then copies the uploaded canonical bytes and preserves the separate all-module payloads. The source comparison is against the tested Git tree, not a reconstruction from the later working directory.

Independent checks verified all **296 canonical source hashes** against both the tested tree and the present corresponding files. The inventory consists of **292 Lean files**, three toolchain/configuration files, and the canonical verifier script. The separate all-module inventory consists of the same Lean/configuration files. The validation scripts, figure builder, and workflow also match the tested tree.

The pinned compiler is Lean 4.19.0, commit `6caaee842e94`, and Mathlib is `c44e0c8ee63ca166450922a373c7409c5d26b00b`. A comments-and-strings-aware scan of the exact tested Lean sources found no prohibited placeholder or escape-hatch tokens. The receipt reports no project axioms, placeholders, or native-decision use, and the audit outputs independently support the permitted-axiom boundary below.

Compared with the canonical receipt already in the published tree, the new inventory adds precisely `formal/N10PaddedInterchangeProbe.lean` and `formal/N11PaddedInterchangeDescent.lean`, and changes the existing `formal/lakefile.toml` hash. All canonical fields **other than `source_sha256` are equal**. In particular, this repair does not inflate the canonical audit's 679-declaration scope into the larger all-module scope.

## 3. Independent audit-output checks

| Scope | Checked result |
| --- | --- |
| Canonical default audit | 679 declarations, exactly the `Audit.lean` inventory |
| Separate all-module build | 240 targets; both logged build commands exited 0 |
| Files printing axiom lists | 101; every logged audit invocation exited 0 |
| Printed axiom answers | 1,172 |
| Distinct audited declarations | 1,085 |
| N11 component answers | 13, matching the exact local component receipt |

The independent check parsed every individual printed answer rather than accepting only the final dictionary or totals. Every answer uses only `propext`, `Classical.choice`, and `Quot.sound`. Repeated answers for a declaration agree. For every audit file, the number and order of responses match its actual `#print axioms` commands; qualified output names match the requested name or its namespace-qualified form. The resulting per-file counts and complete declaration maps match the uploaded summaries.

The N11 source is bound to SHA256 `a93f3f07d87a6846550b7b48387466e485b9513fa705ec5dd09c70ecd44308da` and Git blob `b48a5cf9f60fdb837d7d29294538fb89ac8e6ef4`. All thirteen N11 dependency lists match the separately qualified component receipt. The hosted artifact therefore qualifies the displayed N11 source, not a later local continuation.

The successful unchanged canonical verifier includes its existing sparse-demo assertion. No new `sparse-demo.log` is present in the uploaded archive; the adoption receipt correctly identifies the retained local sparse-demo log as historical. This review does not represent that historical file as newly downloaded evidence.

## 4. Paper replay and byte preservation

The before-adoption snapshot contains 27 recorded inputs/outputs. Their bytes and lengths match its manifest, and each snapshot hash also matches the corresponding file in the published proof commit. This binds the baseline independently of the later comparison JSON.

The unchanged canonical paper builder's saved replay records exit 0 and preserves the adopted Lean receipt hash before and after execution. The builder, figure builder, manuscript, and proof-status sources match their pre-replay hashes. Inspection of the builder confirms that it reads the canonical Lean receipt, regenerates its existing data/figures, runs the existing TeX commands, rejects LaTeX warnings and overfull boxes, and emits the normal paper receipt. The builder was not modified to accept a new claim or bypass a check.

All paper receipt fields other than input source hashes equal the previous receipt. The **only changed paper input hash is `experiments/ic-lean/verification.json`**. Every current paper input and output digest matches the new paper receipt. Its output-digest map equals the old one exactly.

The 66-page PDF and all **14 figure files** are byte-identical to the baseline. The manuscript, abstract, proof-status claims, and generated sweep data are also byte-identical. The PDF SHA256 remains

```text
bde12d9cb22255167666b6f2cf6bd91cdbe532990eaabd9003789259c963fbe3
```

The canonical paper receipt is bound to SHA256 `2e6039344d747f70db55f7b073afb0839059e2c4cd8d21d1a6762a08c8f6b909`; the adopted Lean receipt is `57d7dbe78eee239a87e8f943332b9f157112c10b5ccf920ff8819bb1c99a9789`.

### Rendering evidence boundary

All **66 original page rasters** and **six contact sheets** were independently rehashed against the visual-verification receipt. Since the rebuilt PDF is byte-identical, those rasters also represent the final PDF. The saved PDF-info log records 66 pages, and the font log's 65 entries are embedded, with no Type 3 fonts. The log hashes match the visual receipt.

The root agent's visual-inspection account is preserved as its own observation. This reviewer checked the custody and applicability of that evidence, without claiming a second visual inspection or mathematical review of the paper.

## 5. Submission-sheet change and consistency guard

`paper-byte-comparison.json` records the state immediately after the unchanged-builder replay, before the deliberate submission-sheet provenance edit. Its EPRINT hash is therefore the baseline hash. The final EPRINT bytes are separately bound by `publication-final.json` to

```text
dd538f7b20d502ed3503cd0ea1c7d5fd23754f3ecf1e4a9de807874bdab0a0e2
```

The complete EPRINT diff was inspected. It changes the prior receipt label from current to prior, changes the corresponding temporal reference, and adds the current source-custody/replay paragraph. Removing precisely that addition and reversing those two wording updates reproduces the baseline sheet exactly. The new paragraph distinguishes 679 canonical audits from 1,085 all-module declarations, retains the failed Python/aggregate workflow context, and explicitly excludes later local continuation modules and the full higher-summand growth claim.

The final unchanged publication guard receipt records exit 0, **459 checks**, 679 audited declarations, 3,005 sweep systems, and no failures. The checker source, its output log, both canonical receipts, the submission sheet, and PDF match the final receipt's hashes. This is artifact consistency evidence, with the guard's own explicit limit: it is not a fresh Lean build or closure replay.

## 6. Excluded continuation and hosted failure scope

At review time, fifteen later local Lean sources are outside both hosted source inventories. They comprise N12–N14, N16–N22, N24, N26, and the library modules `GrowthSliceGridUnit`, `HigherSummandRaw`, and `HigherSummandUnit`. The companion JSON records the exact filenames. Their local proofs and receipts remain separate; this adoption promotes none of them into hosted qualification.

The metadata shows one failed Python step: number 31, the saved-publication hash guard. The retained excerpts identify its failure as `ic-lean:source_sha256:formal/lakefile.toml`. Steps 32–40 were skipped, including the later growth/native/identity and figure checks. The aggregate `check` job consequently failed. The independently checked Lean job and the later local artifact-repair receipt support exactly their stated scopes; they do not establish that skipped controls were executed.

There is **no broadened growth claim** in the adopted canonical non-source fields, manuscript, abstract, proof-status file, generated output, or EPRINT edit. The companion `independent-publication-review-receipt.json` records all source/artifact bindings and these limits. No correction to the reviewed publication repair is requested.

# Hosted successor verifier checkpoint

## Qualified utility

`verify_hosted_snapshot.py` is a self-contained, standard-library
validator for an immutable N40 or N49 hosted Lean snapshot. It makes no
network request, changes no Git checkout and runs neither Lean nor the
old mutating publication utility. The default mode writes only evidence
to the explicitly supplied output directory. Canonical adoption is
available only through `--adopt` and copies the three original ZIP
payloads byte for byte.

The source is frozen at SHA256
`6df8a6d08f1ab991aa9f05b2560c1aa9504ee97b349725de16216545b3fc517a`.
The independent root reviewer read this complete implementation and
accepted the provenance and adoption boundaries before the final tests.
No functional source change occurred between the two recorded test runs.

The pre-edit design and its receipt bind the checked reference utility
at SHA256
`1e8f560500c1452f2b0225d4c5778d97dfd285dc66629f3dd5779c2ffb435adc`.
That reference was read, never invoked or edited. The new implementation
also requires the two canonical hosted verifier sources to retain their
checked hashes, in addition to testing the complete published/tested
formal, script and workflow source identity.

## Validation contract

The utility checks the original ZIP's size, SHA256, exact six-member
inventory and CRC, then matches the tested Git checkout and published
head. It validates the pinned compiler/Mathlib/manifest, complete source
inventories, default audit, both all-module build commands, every
ordered per-file audit command and successful exit, every axiom answer
and repeated answer, and all summary counts. It binds every component
of the passed N40 or N49 inventory and all its recorded evidence hashes
to the immutable tested commit and the actual all-module artifact.

The old canonical axiom answers must survive unchanged. N40 retains
679 default names; N49 has exactly the ten specified additions and 689
names. All other non-source/non-audit canonical claim fields are
unchanged. Raw Python logs and the saved-publication guard's exact
failure list are retained; Lean success is not labeled as complete CI
success. No absent sparse-demo log is manufactured.

Historical validation deliberately does not compare the current
working tree to an old snapshot. Adoption additionally compares the
complete current scoped source inventory twice, including ignored and
untracked sources, excluding only named managed caches. It preserves
the original canonical files, preflights evidence collisions, and
refuses differing evidence overwrites. The adoption-success receipt is
written only after all three canonical replacements verify. If a
replacement fails, already replaced files are restored from their
preserved originals and no adoption-success receipt is produced.

## Targeted test result

The final run passed **23 tests**, exit zero, in **2.399 seconds**
(unittest's internal run time: 2.217 seconds). These use isolated
synthetic Git commits and audit artifacts to test provenance and writes;
they do not claim any Lean proof or hosted-build qualification.

The tests include archive and JSON ambiguity rejection, changed source
hashes, missing or failing audit blocks, incorrect component names or
inventory bytes, unsupported or conflicting axiom answers, changes to
old axiom answers even when the new logs and reports agree, forbidden
claim changes, wrong run/checkout identity, read-only N40 validation
with newer current sources, exact N49 expansion, adoption refusal for
ignored newer sources, exact original-byte adoption, conflicting-output
refusal, and rollback after a simulated second-file replacement error.

| Artifact | SHA256 |
| --- | --- |
| `test_verify_hosted_snapshot.py` | `124d953602b5df4a275e6ee11980312ad27311120f1e693495ce314fe9576754` |
| `attempt-2-tests.log` | `eecc8f3a317733f220a0203ad1fcfaa8781c2587408b346e51ba2daf3ed45fff` |

The first 20-case run is preserved. Nineteen tests passed; the missing
block test cut its fixture before an exit marker instead of removing
the whole block, and the validator correctly rejected that orphaned
marker earlier than the test expected. The fixture was corrected and
three further targeted write/claim controls were added. Both exact
source snapshots and both test receipts remain available.

A separate read-only parser check against the original N11 ZIP found
101 per-file audit blocks, two successful build blocks and 1,172 printed
axiom answers. This used only the new parser and original archive bytes;
it did not invoke the old adoption utility or promote that older
archive to N40/N49 qualification.

## Invocation and remaining publication step

Use the four required CLI paths shown in `VERIFIER_DESIGN.md`; optional
`--repo-root` selects the Git object database. Raw log locator objects
can bind expected SHA256 and byte counts in the metadata. All supplied
inventory evidence must already be present unchanged in the tested
commit.

Root owns the authenticated metadata/archive/log retrieval, final
independent review receipt and actual invocation. This checkpoint makes
no claim that N40 or N49 hosted output has yet been validated or adopted
by this utility. All canonical outputs remain untouched by its author.

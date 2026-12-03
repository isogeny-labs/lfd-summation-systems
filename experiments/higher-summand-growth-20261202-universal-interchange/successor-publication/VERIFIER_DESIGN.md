# Hosted successor snapshot verifier: pre-edit design

Owner: `/root/interchange_proof`; independent review and invocation:
`/root`. This design precedes the new Python source. The checked
reference is `publication-refresh/verify_hosted_adoption.py`, which is
read as source only and will not be changed or invoked. No existing
canonical verifier or parser is modified.

## Interface and write boundary

```text
python3 verify_hosted_snapshot.py \
  --metadata hosted-metadata.json \
  --archive original-lean-audit.zip \
  --local-inventory successor-local-qualification-n40.json \
  --output-dir immutable-validation
```

The same interface accepts the passed N49 inventory. Validation never
changes canonical outputs. Its only writes preserve original input
bytes, extracted evidence and a deterministic validation receipt in the
explicit output directory. Existing evidence may be reused only when
its bytes are identical; any differing existing evidence is an error.
The sole canonical-write mode is the explicit `--adopt` flag. In that
mode the three canonical files are copied byte for byte from the ZIP;
the report is never manually reconstructed or edited. Pre-adoption
canonical bytes are preserved separately before replacement.

Metadata retains the existing repository, published_head,
tested_checkout, run_id, lean_job_id, jobs and artifact fields. Raw log
paths may be supplied as `lean_job_log` and `python_job_log`, each either
a filename or an object containing `path` and an optional expected
`sha256`/`bytes`, resolved relative to the metadata file. The defaults
are `hosted-lean-job-<id>.log` and `hosted-python-job-<id>.log`; the Python
job is identified by its exact job name. No network request is made.

## Exact verification obligations

1. Require full immutable Git commit IDs for the tested checkout and
   published head. Read their tracked bytes without changing the working
   tree. Their complete `formal/`, `scripts/`, and `.github/workflows/`
   source inventories and bytes must agree. Historical validation uses
   these immutable bytes, never the current source tree.
2. Bind the original ZIP to the artifact's size and SHA256, run ID and
   head SHA. Require exactly the six expected members with no duplicate
   names; validate ZIP CRC before reading their contents. Preserve the
   original archive, metadata and raw job-log bytes unchanged.
3. Require the exact completed successful Lean job, its successful
   build/audit/upload steps and its run ID. Bind the checkout recorded
   in the raw job log and the actual verifier commands. Record every
   supplied job status separately; Lean success is not overall CI
   success.
4. Reconstruct the exact default/all-module source inventories from
   the tested tree. Verify every hash, the pinned Lean 4.19.0 commit,
   Mathlib revision and manifest, and the unchanged foundational-axiom
   policy. Scan the tested Lean code for the same prohibited constructs
   as the frozen source scanners.
5. Match the canonical audit's source commands to its complete output
   and report. Parse every all-module command/exit block, require the
   exact ordered file inventory and counts, and check every printed
   answer. Duplicate answers across files must agree. Match short
   namespace-local source names to the corresponding ordered fully
   qualified compiler answers, and bind component names exactly.
6. Verify the two successful all-module build commands, their complete
   target inventory, the summary's module/file counts and headline
   declarations. The default build log must contain its successful
   completion marker. Preserve original logs rather than synthesizing
   exit evidence that the default verifier did not emit.
7. Require the passed N40 or N49 inventory to be present unchanged in
   the tested commit. Check its complete component-number range, source
   blobs, direct imports, exact audit names/axioms/counts and all recorded
   evidence hashes against immutable Git bytes. Bind every component
   to its actual per-file all-module audit block and aggregate map.
8. Compare the new default report to the tested tree's prior canonical
   report. All non-source/non-audit fields must be identical. Every old
   audit answer is retained unchanged. N40 has the unchanged 679-name
   default audit. N49 has exactly 689 names and only the ten registered
   N48/N49 additions; an already adopted 689-name snapshot may validate
   without adding them again.
9. Preserve the Python publication-guard result and its exact failures.
   Compare the observed stale-source failures with the immutable old
   report and tested sources. Keep unrelated failed/skipped jobs explicit
   and never label a successful Lean artifact as a successful whole CI
   run. The missing uploaded sparse-demo log is also explicit: its
   assertion is enforced by the successful canonical verifier, but no
   new demo log is fabricated or adopted.
10. Only `--adopt` checks the current complete source inventory against
    the tested snapshot. It includes untracked source files and rejects
    any added, missing or changed source under the three scoped roots;
    managed Lake artifacts and Python bytecode caches are excluded.
    This makes an N40 archive valid historical evidence while refusing
    its adoption over the current N41--N49 continuation. Check all output
    collisions and preserve original canonical bytes before any
    canonical replacement.

## Meaningful refusal tests

Use isolated synthetic Git/artifact fixtures to test the trust and write
boundaries, without running Lean or the old mutating utility. Cover
archive digest/member failures, source and axiom mismatches, a failing
or missing audit block, mismatched component evidence, forbidden claim
changes, and wrong run/checkout metadata. Test historical N40 validation
with newer current sources, refusal of adoption in that state, successful
byte-exact adoption only after full source identity, and refusal to
overwrite differing evidence. Preserve an exact test receipt and do not
describe synthetic fixtures as hosted proof qualification.

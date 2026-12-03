# Independent replay of N12–N49 local qualification

Reviewer: `/root/interchange_review`, independent of the aggregate verifier and inventory author. **Disposition: pass for the exact frozen 38-module local qualification inventory.** This is a custody, provenance and replay review. It performs no Lean execution or scientific control rerun and does not replace the individual mathematical reviews.

## Frozen input and fresh replay

| Artifact | SHA256 |
| --- | --- |
| `successor-local-qualification-n49.json` | `7e074e1fc05513d819be72bd8b695796a10d943cca7046e664f7244019d3caac` |
| `verify_successor_local_qualification_n49.py` | `9f2c6abe151b2e13140cb09bf7e3e32d35d1be3073d4e3bfacf46d3df766003a` |
| Frozen N40 inventory | `d98a28b5edbb51dc591f19e9644d9759885d4d45aaebaa5520c8c55d61feb145` |
| Frozen N40 verifier | `33c277107d798e73512e05433bf41fac11d35fcbda737aadb6c850fd7767efce` |

I read the complete new verifier before final use and inspected its bounded corrections before it was frozen. After N49's exact seven-audit source qualification and independent review existed, I ran:

```text
python experiments/higher-summand-growth-20261202-universal-interchange/verify_successor_local_qualification_n49.py --output /workspace/scratch/0fa0dde44471/n49-independent-replay.json
```

It exited 0 and reported 38 modules and 391 exact local axiom answers. The fresh report equals the frozen N49 inventory in every field after removing only the top-level `inspected_utc` timestamp. All Python metadata also matches in this execution. The canonical sorted JSON digest of the compared object is `785bc324ff7ee3b4965c1c330df482f3f5c3ff74ee39c7fd14655591319b36a2`.

I independently recomputed every one of the 265 recorded file hashes, enumerated the printed declarations from every actual source, reconstructed all 38 source-to-olean commands, and checked every historical qualification working directory. There are exactly 38 distinct source paths and 391 distinct printed declaration names. The recorded source Git blobs, compile logs, dependency/import sets, review receipts and axiom maps match the replay. The verifier rechecked 161 referenced review-evidence hashes.

## Exact prefix and runtime metadata

The first 29 component records in the new report are exactly the original frozen N40 component records, including their axiom-map ordering and historical review bindings. The old inventory, verifier, canonical parser/checker scripts, earlier N27 prefix and proof/evidence files are unchanged. The new verifier imports and re-executes the old verifier, then compares all of its evidence fields with the frozen report.

For portability, that internal prefix comparison excludes only `inspected_utc` and `read_only_verifier.python`. It preserves both historical and current Python build strings explicitly under `prior_inventory`. These describe the replay runtime, not the historical Lean kernel execution. No source, dependency, audit, review, command, exit, manifest or evidence hash is excluded. Both strings in this execution are `3.12.16 (main, Oct 26 2026, 14:08:45) [Clang 23.1.3 ]`.

The independent N40 aggregate receipt is itself read and its seven referenced artifacts rehashed, including the canonical `lean_code` and `parse_axioms` source files. Thus the new replay does not silently substitute different parser code while reusing the old verdict.

## New component coverage and independent reviewers

| Component | Audited declarations | Source author | Independent reviewer |
| --- | ---: | --- | --- |
| N41 local Wronskian valuations | 15 | runtime worker | interchange reviewer |
| N42 norm fibers | 8 | proof worker | interchange reviewer |
| N43 actual places and coordinate product | 21 | interchange reviewer | root |
| N44 finite common cofactor budget | 12 | proof worker | root |
| N45 coordinate support | 26 | runtime worker | interchange reviewer |
| N46 actual fraction product and exponents | 28 | interchange reviewer | root |
| N47 actual cofactor height | 11 | proof worker | interchange reviewer |
| N48 actual spread and FEI | 14 | root | interchange reviewer |
| N49 actual growth and least-LFD window | 7 | runtime worker | root |

These nine components add 142 audits to the frozen 249, giving 391. I checked each new review's source hash/blob binding, passing disposition and reviewer identity against its actual source owner. The initial draft verifier mistakenly identified N41's compiler as its source author; this was corrected to the runtime worker from the pre-edit gate before the verifier was frozen. The actual N41 independent reviewer differs from either role, so the mathematical review itself was never affected.

The new verifier checks exact source-derived command shape and the recorded historical `formal` working directory, in addition to the matching command/exit in the log. It requires each new component to have a source-bound independent review receipt. The historical N13 Markdown-only review remains preserved in the unchanged N40 prefix; the new extension does not retrofit or overwrite it.

## Explicit refusal to overwrite evidence

After the successful replay, I invoked the same CLI again with the same existing output path. It exited 1 with `Refusing to overwrite evidence`. The output SHA256 remained `6ec3ff69117c189b973ddeefdec88c8784e84d3294643c586083fbc9e60c9cd7`; no bytes were replaced. The exact command, traceback, exit and unchanged digest are saved in `successor-n49-independent-replay-no-overwrite.log`.

Source inspection additionally confirms exclusive creation with `open("x")` at the actual write step. This closes the gap between the early existence check and writing: a file created during verification would still be refused. The executable check exercised the existing-file refusal; it did not simulate a concurrent writer. The verifier otherwise reads evidence and writes only its explicitly requested new output. It invokes neither Lean, scientific controls nor network operations.

## Scope and conclusion

The inventory binds the locally qualified, independently reviewed source chain through the actual N49 growth and least-degree endpoint. Its successful replay is a statement about the exact preserved local evidence. It is not a new kernel run, hosted-CI attestation, native Rust interpolation/DFT proof, fixed-prime family across all depths, or cryptanalytic performance result. Those exclusions remain explicit in the frozen inventory.

All frozen inventories, verifier sources, proof sources and prior evidence were left unchanged by this independent replay. Only the separate review, receipt, scratch replay output and refusal log were created.

## Final directory-layout correction and replay

During staging, the parent identified that the original refusal-log basename matched the verifier's strict `n49-*` component glob alongside the actual N49 directory. I preserved this review and receipt byte for byte under `successor-aggregate-review-history/n49-before-evidence-log-rename/`, then renamed only the refusal log to `successor-n49-independent-replay-no-overwrite.log`. Its bytes and SHA256 are unchanged. The frozen inventory, both verifiers, every mathematical source and every mathematical qualification/review artifact remain unchanged.

With the renamed log and preserved snapshots already present, I ran the unchanged verifier again with a new exclusive output path:

```text
python experiments/higher-summand-growth-20261202-universal-interchange/verify_successor_local_qualification_n49.py --output /workspace/scratch/0fa0dde44471/n49-independent-final-layout-replay.json
```

This final-layout replay exited 0 with the same 38 modules and 391 exact local axiom answers. Its complete report again equals the frozen inventory after removing only `inspected_utc`; the canonical comparison digest remains `785bc324ff7ee3b4965c1c330df482f3f5c3ff74ee39c7fd14655591319b36a2`. The component glob now returns exactly the N49 component directory. This bounded path correction changes no mathematical evidence or verification result; the final receipt binds both original review snapshots and the renamed exact-byte refusal log.

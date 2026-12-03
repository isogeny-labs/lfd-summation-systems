# Independent replay of N12–N40 local qualification

Reviewer: `/root/interchange_review`, separate from the aggregate verifier and inventory author. Disposition: **pass for the exact published local-evidence inventory**. This review performs no Lean execution, scientific control run, or replacement mathematical review.

## Exact artifact and replay

The published inventory SHA256 is `d98a28b5edbb51dc591f19e9644d9759885d4d45aaebaa5520c8c55d61feb145`. The read-only verifier SHA256 is `33c277107d798e73512e05433bf41fac11d35fcbda737aadb6c850fd7767efce`. I read its complete source, the canonical comment/string stripper `lean_code`, the axiom parser `parse_axioms`, the explanatory checkpoint, and the inventory structure. I then ran:

```text
python experiments/higher-summand-growth-20261202-universal-interchange/verify_successor_local_qualification.py --output /workspace/scratch/0fa0dde44471/n40-independent-replay.json
```

The process exited 0 and reported 29 modules and 249 exact local axiom answers. The fresh JSON equals the published JSON after removing only the top-level `inspected_utc` field. In particular the component order, all 185 recorded file digests, all source Git blobs, compiler commands, direct dependency sets and hashes, audit maps, review bindings, and the 16-component N27 prefix are identical. The canonical JSON digest of the complete compared object is `8aff6620ae729c927b52b39b1fcc74e4aeed41ae632cbfc0f963788150613965`.

## Independent supplementary checks

I separately reconstructed the expected `lake env lean -o` command from every source path, and checked exact equality against each recorded command. All 29 commands target the matching module and its matching output artifact. An independent line scan of each actual source produced the same ordered printed declaration names; their total and distinct count are both 249. This supplements the verifier's canonical token scan, exact log-name multiset check, permitted-axiom check, manifest/toolchain pins, and exact direct-project-import-set comparison.

There are 28 source-bound JSON mathematical-review receipts and one older source-bound Markdown review, N13. N13 explicitly contains the final source SHA256, Git blob, compiler-log SHA256 and exact command, and its Markdown bytes are pinned in the aggregate. The verifier deliberately accepts that historical Markdown binding; this replay does not manufacture a missing JSON receipt or rewrite the frozen N27 prefix. Every other component retains its recorded JSON review receipt, including its referenced evidence hashes. The verifier rechecked 103 such evidence references.

The verifier has no Lean invocation, subprocess execution, scientific control execution, repository mutation or network operation. Its only explicit output is stdout or the supplied `--output` path; importing the canonical parser modules does not execute their `main` routines. The script's fixed N12–N40 range excludes the later N41+ continuation. Its final count assertion is checked after independently enumerating the actual declaration names, not used as a substitute for enumeration.

## Boundaries

This is a custody and replay review of the already independently reviewed exact sources. Compiler logs remain historical local qualifications; this script does not recreate their execution or establish a hosted audit. It does not qualify the native interpolation/DFT implementation, the later global product/height/support/spread steps, or the final Higher Summand Growth endpoint. The published inventory and verifier were left byte-for-byte unchanged. The accompanying receipt additionally pins the two canonical parser source files used by this replay.

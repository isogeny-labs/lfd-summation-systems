# LFD-ECC2K130-JACOBIAN — source-bound high-dimensional ppav execution receipt

2026-12-03. Disposition: exact arithmetic gate passed; independent mathematical review and general genus-130 Jacobian realization remain open. No new experiment or timing claim.

## What was done

Reconciled closed predecessors #165, #168, #173 and open draft #368, branch research/jacobian-regular-lift-replay-20261202, head a864032cb214e7dfc575ad1c5371889be7806596 at preflight. The prior writer explicitly released the task; search identified no competing same-lead draft. Main AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and tools/goal_brief.py blob 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. Main canonical report blob 4ea28ba7ce42797f6d9fccb2bbfa39d31f739318; main ACTIVE blob 8971a039ed318919e0cd40e9ac4d23196c967664; current search snapshot main dc4f2feaa050c0180cddd3b52269fb8466cf6ac8. Read branch canonical report, ACTIVE, exact replay note and source, runner, and workspace #308. Tracking-only ownership claim 764e408ca3d61a9e8dfcca3827dafcc924dd406a. KB backup README d49407ff63d4738f83831757ce5f9ffc255be1a6 and knowledge ACTIVE 598bac7f7ee43f7a4ea88d7ad7ff8a97d03cd017 read; GitHub lead search returned main ACTIVE and theta custody records, not a superseding certificate. Direct research-kb and lead-atlas services not exposed. No exhaustive novelty claim.

## Exact hosted execution

- Source head: a864032cb214e7dfc575ad1c5371889be7806596.
- CI run [47097780812](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47097780812), [job 144223417382](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47097780812/job/144223417382), step 5 completed success; four jobs including aggregate check completed success. Checkout log identifies synthetic merge 730b02c of the above head into dc4f2feaa050c0180cddd3b52269fb8466cf6ac8.
- Rust 1.85.1 (4eb161250 2025-03-15), edition 2021, -D warnings -C overflow-checks=yes -C opt-level=2; 120s timeout; runner blob 9876a8cf5dbcab68504c81c5d55fb7ae02bbcc5a. No randomization or seed manifest required.
- Source docs/session-logs/2026-12-03-jacobian-unit-generator-replay.rs: Git blob 6639d8d6215a8267e7241ad371863ef6a51afc66, SHA256 a57fc70c16587b5ec89e2618068a6118d1480424c7611f8eb377a5516f99aaf8.
- Input experiments/ecc2k130-weil-factor/explicit_ppav.json: Git blob 8b81c7415eafe7dc98d05ba4b84bd616a13b5333, SHA256 6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483.
- Both source and input SHA256 independently recomputed on fetched exact head contents with a separate SHA256 implementation (abc known-answer self-test passed), and match the job log and artifact manifest. Both blob pins match the connector and archived pin files.

Artifact [15712889243](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47097780812/artifacts/15712889243) downloaded via GitHub; 25340 bytes, local SHA256 289fc81f938289d316e388c988fcae4fa925e8ef2a2cba767b7b30af3b64db61 matches GitHub metadata and upload log. ZIP CRC test passed; every one of six entries in ppav-outputs.sha256 was independently hashed from ZIP bytes and matched. Exact manifest SHA256 b4ec4ee59dcd9ae384246847a08d45e3727277bc1aee025fe7f4ad543520c9aa. Compile and run status files both contain 0 plus newline (SHA256 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa). Compile log empty (SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855). Source and input pins checked literally. Complete 289-byte stdout, including trailing newline, follows; SHA256 f7a1fe1f1de200a546d6447c5c07b777487e8f4f3b87c014cdba07fdf330df86.

```text
unit_coefficients=260 signatures=130 wrong_signs=130 coefficient_mutations=260
prime=263 F_and_V_entries=520 local_line_check=passed controls=3
prime=146505763881528721 F_and_V_entries=520 local_line_check=passed controls=3
PASS: exact unit and local generator replay; no Jacobian verdict
```

## Verification boundary

All frozen assertions in the previous source executed with exit zero: 260 coefficients, 130 signatures, 130 sign-negation controls, 260 increment controls, 1040 F/V entries across two primes, two local-line checks and six local controls. These counts are checks on one frozen certificate, not independent random samples. Wrong-sign and increment controls test the comparison predicate, not the full constructor under mutated inputs; no broader fault-coverage claim. This is an independent arithmetic representation relative to the original polynomial reduction, not an independently authored or reviewed proof. The gate does not re-prove maximal order, primality, CM-type orientation or the factorization/local-module premises, nor does it reconstruct the dense principal matrix hash. The written codifferent and fixed-form overlattice classification remain conditional on the complete premises; arithmetic execution gap for this unit/generator gate is closed only. No obstruction or construction in the Torelli locus follows.

Actual checks in this iteration: GitHub live state and sources, exact CI job and log inspection, artifact download, Python standard-library SHA256/ZIP CRC and six manifest entries, both status and pin files, exact stdout, separate source/input SHA256 comparisons. No fresh scientific computation, no rerun of the already successful Rust verifier, no paid compute, no timing, no independent reviewer. Existing small-dimensional controls not reopened. The full CI pass is for the source-bound preceding head's synthetic merge, not a claim of green CI for this new documentation head.

## Open threads

Next bounded obligation: independently check the CM-type orientation and local factorization premises against the original exact construction and then select a characteristic-two Torelli necessary condition that is sensitive to the principal polarization rather than repeating the already closed automorphism or point-count screens. Preserve the separate archive geometry review. General genus-130 question is open. Keep draft, no merge requested; release writer on publication.

Run report: GPT-6.2; exact build/effort unknown, provider session ID unavailable; run hash rh1-ff81d94ea8f923bf (recomputed from model=gpt-6.2, version=unknown, thinking=unknown). No exposed reasoning controls or delegate/cap controls; peak one coordinator, zero delegates. Connector branch is the isolated editing surface, no local git worktree or new Rust execution required for receipt verification.

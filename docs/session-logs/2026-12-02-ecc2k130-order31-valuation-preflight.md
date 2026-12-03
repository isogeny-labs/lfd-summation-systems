# ECC2K order-31 valuation-aware carry preflight

Lead: LFD-ECC2K130-NONGALOIS-COVER. Initial tracking PR #335 merged externally before evidence; substantive successor is PR #340 on research/ecc2k130-order31-valuation-evidence-20261202.

## Result

The finite k=2,3 graph gate is exact-checked: all 256 rows complete (212 nonzero, 44 zero), including four formerly censored cases. The largest raw graph's 64,306,861 edges reduce to 1,994,229 allocated candidate edges and 394,486 cyclic candidate edges. This preserves every positive-power trace modulo2^k by the written return-cost proof, without claiming a nonzero weighted trace or runtime speedup.

The mixed-walk bound limits surviving closed walks to at most k-1 noncore positions. Consequently N^(2k-2)=0 and tr(N^m)=0 for m>=k. Noncore contributions and nilpotent determinant corrections cannot be discarded.

## Evidence

- [Report](../../research/ecc2k130-nongalois-followup/sign-order31-valuation-preflight-20261202/REPORT.md)
- [Checkpoint](../../research/ecc2k130-nongalois-followup/sign-order31-valuation-preflight-20261202/CHECKPOINT.json)
- [Manifest](../../research/ecc2k130-nongalois-followup/sign-order31-valuation-preflight-20261202/MANIFEST.json)
- Pinned Rust1.90.0: five baseline, seven new, three independent oracle tests. Both complete CSVs reproduce exactly.
- Independent oracle: 2,626 cases, 20,976 small trace equalities; three assistant review documents. No formal certificate or human review claim.
- Failures and corrected cap-output handling are retained. No high-degree frozen traces, paid compute, or timing claim.

## Open threads

Next qualify a finite core/excursion transfer under the existing caps, retaining determinant corrections and checking fill-in. Higher precisions4..6, the independent signed factor, full S131 lift, frozen Weil match, target action, evaluation, relation yield and complete transfer cost remain open. The bounded writer is released on substantive publication.

## Run report

Coordinator runtime declaration: GPT-6 Astra Pro; exact served ID/version and root effort unavailable. Initial workers inherit unverified effort; additional mathematical reviewer explicitly configured gpt-6.2-astra/ultra. Concurrency cap4 including coordinator, peak4; four distinct child tasks across the run. Task path /root; unique runtime session ID unavailable. Run hash rh1-95c21a4825f41d59, using the exact labels in MANIFEST.json. No paid compute.

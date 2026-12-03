# SCC parity control preparation

Lead LFD-ECC2K130-NONGALOIS-COVER #371. [Report](../../research/ecc2k130-nongalois-followup/sign-order31-scc-controls-20261203/REPORT.md), [checkpoint](../../research/ecc2k130-nongalois-followup/sign-order31-scc-controls-20261203/CHECKPOINT.json). Exact conditional filter r=r'=0 for reciprocal lookup; deterministic Rust controls published but uncompiled. No frozen execution or standing upgrade. Bounded writer released after publication; compile and independently review next.

## Follow-up: guarded active-arm projection and hosted test gate

Conditional exact Q* filter removes projected edges with zero entry/exit arm counts; guarded 15-bit lane counts allow in-place flags and stable CSR compaction. Largest archived row leaves 47,478 units after fixed augmentation, at most 11,869 active edges for the declared partial schedule; actual active count unknown. Added pinned hosted CI test step (90 s, one thread, no frozen execution). No test receipt yet; intermediate workflow 47097463588 may cancel on subsequent push. See updated REPORT.md and CHECKPOINT.json. Independent review, actual carry fixture qualification and full meter pending. Bounded writer released at final tracking update, keep draft.

## Hosted receipt and next guarded controls

Source head 0aa9daad6e28e6440ad8fa4a9a4ee32403bc4fb7, workflow 47097930814 job 144223815487 step 28: six tests passed, all CI jobs succeeded. Exact excerpt archived in HOSTED-RECEIPT-47097930814.txt. New guarded CSR control source prepared (32768 deterministic configurations and maximum-lane self-loop guard), pinned hosted step pending; no independent review or production execution. Full meter and #366 dependency remain open. Keep draft; writer released at final tracking update.

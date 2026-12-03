# SCC parity control preparation

Lead LFD-ECC2K130-NONGALOIS-COVER #371. [Report](../../research/ecc2k130-nongalois-followup/sign-order31-scc-controls-20261203/REPORT.md), [checkpoint](../../research/ecc2k130-nongalois-followup/sign-order31-scc-controls-20261203/CHECKPOINT.json). Exact conditional filter r=r'=0 for reciprocal lookup; deterministic Rust controls published but uncompiled. No frozen execution or standing upgrade. Bounded writer released after publication; compile and independently review next.

## Follow-up: guarded active-arm projection and hosted test gate

Conditional exact Q* filter removes projected edges with zero entry/exit arm counts; guarded 15-bit lane counts allow in-place flags and stable CSR compaction. Largest archived row leaves 47,478 units after fixed augmentation, at most 11,869 active edges for the declared partial schedule; actual active count unknown. Added pinned hosted CI test step (90 s, one thread, no frozen execution). No test receipt yet; intermediate workflow 47097463588 may cancel on subsequent push. See updated REPORT.md and CHECKPOINT.json. Independent review, actual carry fixture qualification and full meter pending. Bounded writer released at final tracking update, keep draft.

## Hosted receipt and next guarded controls

Source head 0aa9daad6e28e6440ad8fa4a9a4ee32403bc4fb7, workflow 47097930814 job 144223815487 step 28: six tests passed, all CI jobs succeeded. Exact excerpt archived in HOSTED-RECEIPT-47097930814.txt. New guarded CSR control source prepared (32768 deterministic configurations and maximum-lane self-loop guard), pinned hosted step pending; no independent review or production execution. Full meter and #366 dependency remain open. Keep draft; writer released at final tracking update.

## Guarded projection receipt and replacement fold

Workflow 47108104717 at 7f2d574467abf04ade21df88aefccc96e21f5250, job 144259372144 step 29, all CI jobs succeeded; 2/2 pinned Rust tests passed (32768 cases plus maximum lane). Archived HOSTED-RECEIPT-47108104717.txt. Written replacement fold partial delta n+1+5*q_active, allowing at most 56385 active edges on largest archived row before other costs. No execution of replacement fold or frozen graph, actual active count unknown. Next qualify matched counters, masked W1 and actual-carry fixtures, independently review and resolve #366. Writer released, draft retained.

## Matched replacement fold qualification

New standalone source replacement_fold_controls.rs (a8c89da456a1b3552606e8fd3622099e1068f007) prepares 104976 ternary lane/support fixtures, exact fold counter equality, masked W1, preserved q/h, stable CSR, guard/overflow/refusal controls. Pinned hosted CI gate, no receipt or independent review yet. Local Rust absent, GitHub DNS fails; connector publication succeeded. No frozen carry execution, actual active count unknown; #366 dependency open. See REPORT and CHECKPOINT. Next retrieve receipt and qualify actual carry and complete meter. Writer released in final tracking update, draft retained.


2026-12-03: Replacement-fold source-bound workflow 47140438703 succeeded (3/3 tests; 104976 matched deterministic synthetic fixtures, 11/11 cumulative small controls). Receipt archived, production ownership/lifetime boundary and existing small actual-carry fixture entry point audited in REPORT.md. #366 remains open for review; no frozen execution, no actual-carry qualification, no independent review. Next integrate before cyclic_project returns, verify nonvacuous active/inactive coverage and complete metered prefix before downstream pricing. GPT-6.2 family, effort/cap unknown, peak one, no paid compute; release writer in ACTIVE. Keep draft.

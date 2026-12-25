# LFD-ECC2K130-JACOBIAN — second-support exact certificate and frozen panel preparation

2026-12-24 UTC. Written conditional deduction and separately prepared Rust panel, not an executed 317-row sweep. General genus-130 realization open.

## Custody / preflight

Main base b071f987cd338c90c9c701252dc6d975cdb9532a, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs/AGENTS and docs/session-logs/AGENTS returned 404 on main and lead head. #165/#168/#173 merged, #700 review-held and untouched, #709 open draft at 3321986e313cd43c3ac7a026b355122d17fc54f9 preflight, writer released; same-lead search confirmed #709 successor, claim 07e86b14c8297381c394cb20cf716039305cafea. Workspace #876 draft d0d70f820e16e790f006111088c2a4e93f301e47, authoritative record blob 9a8685c59bb42eda6492bfd0d6fbb6fcfc1e818d, 311 preceding checkpoints. Dedicated KB/atlas interfaces unavailable, connected exact-lead search of knowledge/research-kb empty; live historic atlas note docs/notes/ic-lead-stack-rank-20261212/inputs/hist_ecc2k130.md.txt read (historical, not current); fresh public Jacobian-isogeny-class obstruction search found no new applicable general theorem. Local git ls-remote failed DNS exit 128; rustc/cargo absent on PATH and no rustc found in inspected usual locations. Connected dedicated branch used. V3 run 51576308242/job 159407061196 queued, zero artifacts; all seven frozen blob identities verified against workflow. No duplicate dispatch or modification of V3 or its frozen inputs.

Inputs: normalized support CSV blob 4ce349341310fc08bf00005c9bec0467d08f6307, prior receipt SHA256 a08c2fda7bc9a41e770b9378c3848c17ab37daac16d592e1c810f3eb5d8be099; terminal row normalized=317,censors=0; prior scale-lift note 34736611ccc71d035bd26be4e477972a2922ec12; prior fourth-moment certificate 611e90cf838f697cf917d8360922ddce54adf450 and single-support Rust 409bd25ea67a39e3138a949b3c34093cf9294fe8. Exact 317-row completeness is inherited from prior qualified enumeration; no new enumeration run here.

## Second frozen support, exact hand calculation

Prior fourth-moment proof rechecked: F=sum_{r in R}(X^r-X^(-r)), H=F^2, M=[X^0]F^4=sum h_t^2, h_t=h_{-t}. Orthogonality gives sum b_l^2=131*7*e/4 and sum b_l^4=131*49*M/32 on 65 pairs. Holder gives L^2>=41203561/(2M) at e=7. Positivity forces L<T, T=393/2; separate AM-GM yields N<=((T^2-L^2)/65^2)^65. Parity and integrality of the cyclotomic Gram element imply positive integer N>=1, so M<=598 is sufficient for a contradiction; the inherited stronger lower norm bound gives the separately conditional M<=794 cut. No use of a numerical sine or real-completion enumeration.

Second literal CSV row: support,0,64,127,10:30:35:44:45:104:125. R=(10,30,35,44,45,104,125). For nonzero residues choose representative min(t,131-t). The 21 unordered pairs give:

| first root | sum representatives | difference representatives |
|---|---|---|
| 10 | 40,45,54,55,17,4 | 20,25,34,35,37,16 |
| 30 | 65,57,56,3,24 | 5,14,15,57,36 |
| 35 | 52,51,8,29 | 9,10,62,41 |
| 44 | 42,17,38 | 1,60,50 |
| 45 | 18,39 | 59,51 |
| 104 | 33 | 21 |

Diagonal representatives in root order 20,60,61,43,41,54,12. Each diagonal contributes +1, each sum +2 and each difference -2 to its representative and negative. h0=-14. Base sum of squares on 65 representatives is 7+42*4=175. Every overlap is accounted for: sum 17 twice (+8); sum/difference 57 and 51 cancel (-16 total); diagonal/difference 20,60,41 each combine to -1 (-12 total); diagonal/sum 54 combine to +3 (+4). Hence sum h_t^2 for t=1..65 equals 159 and M=196+318=514. Exact threshold comparison: 41203561>137549*257=35350093, so L^2>137549/4 and N<1 if positive. This excludes all integral parity-matched row-sum real completions of the second normalized signed support, conditional on the same inherited Gram formulation. Simultaneous scaling permutes coefficients of H, so all 130 signed lifts of this row are excluded too; the normalized constant is 1, and the prior uniqueness proof makes its orbit disjoint from the first row. Together with the previous hand certificate, 2/317 normalized supports (260/41210 signed lifts), not any complete histogram, branch or general ppav exclusion. The exact first-row M=570 calculation remains a matched regression.

## Additional parity audit and controls

For e distinct signed roots without opposite pairs, H has odd coefficients exactly at the 2e distinct nonzero diagonal residues +/-2r: unordered cross terms are even, and multiplication by 2 is invertible modulo 131. Thus M=4e^2+2 sum_{t=1..65} h_t^2 is congruent to 4e^2+2e modulo 8. For e=7, M=2 mod8. The old integrality-only boundary M<=598 is equivalent on this support domain to M<=594; the next possible residue is 602. The inherited-norm boundary 794 is unchanged, next possible residue 802. No claim that all admissible residue values occur. This is a strict arithmetic invariant, not an additional exclusion criterion beyond the two previous cuts.

The second-row pair table and overlap arithmetic above are same-coordinator written controls; prior first row, one-root and arithmetic-progression controls are preserved. No independent external review. The synthetic one-root control has M=6; progression control M>=888 and must not cut. The written threshold proof and parity invariant do not require the frozen V3 job to finish.

## Deterministic complete-panel qualification preparation

[New Rust panel](2026-12-24-jacobian-support-fourth-moment-panel.rs), commit af4e83b06271cec60c733169fc339f75020800d8, blob d3a96d9501a912e03956893d4886054c53c12729, std only. **Uncompiled and unexecuted.** Parse exactly 317 rows then exact terminal line, validate sorted distinct nonzero roots, distinct square sets within each row, coefficient order and seven root equations, odd moments 0,0,0,124, unique polynomial keys and normalized root lists. For each row compare sparse ordered convolution against unordered sum/difference construction; verify H symmetry, zero sum, diagonal parity, M mod 8 and first two hand values. For each of the 130 dilations per row verify both convolutions, moment and coefficient permutation, then log each normalized row and its M/classification, full M histogram, mutually exclusive norm1/inherited_extra/retained counters, and 41210 lift checks. Negative parser and opposite-pair controls, exact threshold boundaries and synthetic controls are included. No RNG; no branch or geometry inference from a partial or censored output. The two classifications inherit the same assumptions as the prior proof; do not promote either to a general Jacobian verdict.

Next prepare a separately pinned self-hosted qualification workflow after confirming V3 terminal state/runner availability; no new dispatch now while V3 pending. Exact proposed commands, from a fresh checkout of the pinned source with unchanged 512 MiB and 90s per-process limits:

    (ulimit -v 524288; timeout 90s rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-24-jacobian-support-fourth-moment-panel.rs -o /tmp/jacobian-fourth-moment-panel)
    (ulimit -v 524288; timeout 90s /tmp/jacobian-fourth-moment-panel --test-threads=1 --nocapture)

Require exact pinned CSV and code blob/SHA256, toolchain version, both exit statuses, both passing tests, all 317 row records, histogram totals, 41210 lift checks, explicit retained rows and zero censors, archived logs and independent replay before accepting the complete-panel outcome. Separate V3 terminal receipt remains required as regression. Do not dispatch duplicate jobs, alter frozen V3 contract, or infer solver/root/geometry exclusion. Independent scientific review, labeled-lift scope for noninvariant predicates, ICU/exact-reader/root/VIPR gates unchanged.

## Open threads / Run report

New exact hand exclusion of the second support and its 130 simultaneous signed lifts under inherited conditions; prior first support plus this row gives 2/317, no executed panel results. 426/585 conditional branch exclusions,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Local Rust absent, no compiled or executed new code, no independent reviewer, no aggregate CI. GPT-6.2, served build/effort/session/cap unknown, one coordinator, zero delegates or new jobs, no effort override; prior run hash rh1-ff81d94ea8f923bf not recomputed. Research and workspace drafts remain open, no merge requested; generated index official regeneration and main integration pending. Release bounded writer at checkpoint. General realization open.

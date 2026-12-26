# LFD-ECC2K130-JACOBIAN — refined fourth-moment threshold and third support

2026-12-24 UTC. Exact written conditional certificate; no new execution or independent reviewer. General genus-130 realization open.

## Custody and ownership

Live main b071f987cd338c90c9c701252dc6d975cdb9532a (PR base), canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs/AGENTS and docs/session-logs/AGENTS absent (404). #165/#168/#173 merged, #700 separate review-held predecessor, #709 open draft preflight 8f279d6accb8bd055ef91dd529236d5f268c1f6a, writer released, ACTIVE-only claim b30823b033d5985c344db4aa2a7dce326c4cb38b. Workspace #876 draft 4bcaef9f04ba2e58fef4d81b15f8ad98721d490b, record 346555c47dfed01f903694d34eba6160064af81a, 312 entries. Workspace main same record 7b85cba7834db6ffc81ad5424539b6b2def45d99 still has two open entries; do not replace restored history. Dedicated KB/atlas interfaces unexposed; exact-lead PR searches in knowledge and research-kb empty, historical atlas blob f333372088d5594863730105a074b84431d4ebb9 inspected, not current. Fresh public literature searches on finite-field Jacobian isogeny classes and polarization obstructions found no applicable new general theorem. Local Git DNS failure exit 128; Rust/cargo absent on PATH and inspected usual directories. Connected branch used.

V3 run 51576308242 job 159407061196 remains queued, zero artifacts at preflight; all seven blob identities from the unchanged workflow 668fc3c3544e22a872fad0e9cf7d9d7daf14ea78 match. No overlapping dispatch. Frozen 317-support CSV 4ce349341310fc08bf00005c9bec0467d08f6307, prior fourth-moment proof 611e90cf838f697cf917d8360922ddce54adf450, full panel proof e51f6b67bbe78efc624e3e8a374ae94cabef779b and Rust d3a96d9501a912e03956893d4886054c53c12729 unchanged. The next qualification remains the original frozen panel, followed by a separately labeled threshold overlay; no silent treatment change.

## Exact refinement of the inherited norm threshold

Use the earlier definitions d=3, e=7, T=393/2, m=65, M=[X^0]F^4 and positive norm N. Positivity implies L<T, and the earlier Holder/paired AM-GM certificate gives

    L^2 >= 41203561/(2M),
    N <= ((T^2-L^2)/4225)^65.

The inherited collision/valuation lower bound is N >= ell*131^7, ell=146505763881528721. It is strictly greater than 2^106 since ell>2^57=144115188075855872 and 131>128. The earlier panel's sufficient M<=794 condition used the convenient base 3; it is not an optimal comparison.

For M<=802 the rational upper bound on the AM-GM base is at most

    (154449/4 - 41203561/1604)/4225
    = 20730488/6776900 < 49/16.

The last comparison is exact: 16*20730488=331687808 < 49*6776900=332068100. Monotonicity in M>0 suffices; if the upper bound is nonpositive, positivity was already impossible. Furthermore

    (49/16)^5 = 282475249/1048576 < 272 = 2^8*(17/16),
    (17/16)^4 = 83521/65536 < 4/3,
    (17/16)^13 < (17/16)^16 < (4/3)^4 = 256/81 < 4.

Consequently N < (49/16)^65 < 2^104*4 = 2^106 < ell*131^7, contradiction. This extends the inherited-norm sufficient rejection threshold from 794 to 802, one additional admissible fourth-moment residue (M=2 mod8 in the seven-root domain). Integrality-only M<=598 (equivalently 594 in this domain) is unchanged. No assertion that a row with M=802 occurs. For M=810 the new rational comparison fails: its numerator and denominator are 21348284 and 6844500, and 16*21348284=341572544 > 49*6844500=335380500. Treat it as undecided by this sufficient test, not feasible. The inherited lower norm bound is essential for the refined threshold; it is not unconditional across arbitrary Gram inputs.

## Third frozen normalized support: exact written convolution

Third literal CSV row: support,0,94,35,1:3:5:8:10:11:93. R=(1,3,5,8,10,11,93). As before H=F^2, h0=-14, h_t=h_-t. Representatives are min(t,131-t). Each diagonal contributes +1, each unordered sum +2, each difference -2.

| first root | sum representatives | difference representatives |
|---|---|---|
| 1 | 4,6,9,11,12,37 | 2,4,7,9,10,39 |
| 3 | 8,11,13,14,35 | 2,5,7,8,41 |
| 5 | 13,15,16,33 | 3,5,6,43 |
| 8 | 18,19,30 | 2,3,46 |
| 10 | 21,28 | 1,48 |
| 11 | 27 | 49 |

Diagonals: 2,6,10,16,20,22,55. Base sum of squares 7+42*4=175. Complete overlap table (representative, total coefficient, change from separate contributions):

    2,-5,+12
    3,-4,+8
    4,0,-8
    5,-4,+8
    6,1,-8
    7,-4,+8
    8,0,-8
    9,0,-8
    10,-1,-4
    11,4,+8
    13,4,+8
    16,3,+4

All other representatives occur once. Changes sum to +20, so sum_{t=1..65} h_t^2=195 and M=196+390=586. Independent of the real completion, 4*41203561=164814244 > 2*586*137549=161207428, hence the earlier integrality-only test excludes this third row. Check M=586=2 mod8. Dilation permutes H coefficients, so the result covers the row's 130 signed lifts. The earlier distinct normalized-root and uniqueness arguments supply disjointness of all three orbits. Three of 317 normalized rows (390/41210 signed lifts) are now excluded by written certificates conditional on the inherited Gram formulation. This is not a histogram or branch exclusion; the full panel is unexecuted. The third row does not test the new residue 802; it is a regression of the original norm-one criterion.

## Validation and open threads / Run report

Written same-coordinator arithmetic: all 21 sum/difference pairs and seven diagonal entries, overlap correction and M mod8, exact boundary cross-products, rational exponent comparison, monotonicity and inherited lower-bound dependence. Original panel and V3 remain unchanged; no RNG, new compiled/executed Rust, numerical benchmark, full-panel count, independent reviewer or aggregate CI. No new branch cut: 426/585 conditional,159 unresolved,94 relaxed histograms,0 solver-certified. Model GPT-6.2; exact served build, effort, session ID and concurrency cap unexposed; peak one coordinator, zero delegates or new jobs; previous run hash rh1-ff81d94ea8f923bf not recomputed. Next check terminal V3 evidence; after runner availability qualify unchanged original panel with Rust 1.85.1, 512 MiB/90s and single test thread. On complete retained rows apply separately reviewed M=802 overlay and preserve original outcomes; record explicit retained counts and censors. No new source modification to frozen experiment or independent-review/geometry promotion. Official workspace generator and integration pending; no generated-index manual edit. ICU/exact-reader/root/VIPR and labeled-lift gates unchanged. No merge requested; release bounded writer at checkpoint. General realization open.

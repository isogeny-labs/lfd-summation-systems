# LFD-ECC2K130-JACOBIAN — exact paired-energy coverage receipt

2026-12-20 UTC. Conditional arithmetic overlay on the frozen original-E exact minimum root, not a rounded LP verdict or general realization proof. Six additional branches excluded: (3,11), (3,13), (4,21), (4,23), (5,29), (6,35). Both prior overlays (3,15), (3,17) reproduced by this bound. Total 423/585 conditional, 162 unresolved, zero solver-certified.

## Source and derivation

Research draft #523 preflight 577d1e9c43f19edfa52b473beac40c537dffc45f, ownership b9eab175580ad8ab2b4993458a241432a0f21ed7. #165/#168/#173 merged; workspace #432 open draft preflight 6a6e880b7b89867eaa88915426968f972eb07a8f, ownership ab8fcbb447a17d45da42a5f37b8bd2dab230c39b. AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/AGENTS.md and session-logs/AGENTS.md 404. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; draft b0b802118a4f18b123f257b0a33bf23006fdfa25. Workspace instructions, router and theta custody note (7a79fe33ca29674af5a3462223e3b2acd8cc269f) read. Research-kb and knowledge READMEs read, exact lead search empty in both; workspace search located custody note; atlas path 404; dedicated service unavailable. Public literature search performed, no new external theorem or novelty claim. Local Git DNS failed; rustc/cargo/gh absent, isolated remote branches used.

- [Rust source](2026-12-20-jacobian-paired-energy-coverage.rs), commit dea06d1bff0a561a7a2873e8761df4605d5e51f3, blob 88b3905f2b500ab1f0f631dceacdee0e9fb272bd.
- [Frozen manifest](2026-12-18-jacobian-discriminant-coverage.txt) blob 8cc993ce2c351463618fc3d8b29c4f59a0851bdd.
- [Packing proof](2026-12-20-jacobian-paired-spectrum-energy-cutoff.md) blob 611740617fb21158d5a3ad730fbc0c739409cd67; exact feasibility kernel blob 0a747e96888806b81562fbba94c8f6538e7f8750.
- Workflow head 0695072f5ba9519f36ffea8d144a49707754438c, .github/workflows/jacobian-paired-energy-coverage-receipt.yml. [Run 50620202118](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50620202118), job 156195894887 completed success, Rust 1.85.1; 2/2 tests. Artifact 17363692665, 11340 bytes, service and log SHA256 bf8ccecb778e9cbeee328b8df485a9d1e8e649651af6744012b11cc39a43c0e2, ZIP not independently inspected. Build/run each 524288 KiB and 90s, --test-threads=1; deterministic no seeds or RNG; no timing claim.

For each d,k the first admissible E is the least integer >=(k+1)/2 congruent to d modulo 2. Since sum |B_j|<=E, use 4Q=917E, 4U=min(917E,28E^2). Enumerate E in steps of two until the first E>=33, where U=Q; all larger E are covered by scaling down to this tail energy and applying the uncapped packing lemma. No cap from the first E is carried into the tail. For packed positive u_i and zero count n-r, 2 sum a_i(c)=(2n-r)c+sum sqrt(c^2+4u_i). On the 10^-6 grid find first C with lower floor enclosure >=2A; then c*<=C/10^6. Upper ceil enclosures on active a_i and exact integer cross multiplication bound c^(2n-r)*product a_i. Reject only strict norm inequality or impossible positive sum at c=0. If the enclosure is inconclusive the case survives; no false rejection from rounding. Equality, zero energy, cap-sensitive spread, impossible strict positivity, (3,15) positive and (3,1) nonexclusion controls passed.

## Executed receipt

Hosted terminal summary:
```
paired-summary all=585 prior=415 retained=170 energy_cases=2057 paired_cuts=8 overlap=2 additional=6 total_conditional=423 unresolved=162 solver_certified=0
```
Same-coordinator JS receipt structure audit (not scientific arithmetic or independent reviewer): all 170 ordered rows matched manifest; all 2057 coverage cases checked for parity stepping, tail uniqueness, energy/cap identities, comparator/cut status, counts, prior overlap and row summary. The controls' extra output is excluded from the coverage counts. No additional censors. Complete ordered row transcript:
```
paired-row d=3 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=5 cases=16 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=7 cases=15 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=9 cases=15 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=11 cases=14 surviving_cases=0 paired_cut=true prior_overlay=false disposition=conditional-exclusion
paired-row d=3 k=13 cases=14 surviving_cases=0 paired_cut=true prior_overlay=false disposition=conditional-exclusion
paired-row d=3 k=15 cases=13 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=3 k=17 cases=13 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=4 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=3 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=5 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=7 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=9 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=11 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=13 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=15 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=17 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=19 cases=13 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=21 cases=12 surviving_cases=0 paired_cut=true prior_overlay=false disposition=conditional-exclusion
paired-row d=4 k=23 cases=12 surviving_cases=0 paired_cut=true prior_overlay=false disposition=conditional-exclusion
paired-row d=5 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=5 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=7 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=9 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=11 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=13 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=15 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=17 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=19 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=21 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=23 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=25 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=27 cases=10 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=29 cases=10 surviving_cases=0 paired_cut=true prior_overlay=false disposition=conditional-exclusion
paired-row d=6 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=3 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=5 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=7 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=9 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=11 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=13 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=15 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=17 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=19 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=21 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=23 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=25 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=27 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=29 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=31 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=33 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=35 cases=9 surviving_cases=0 paired_cut=true prior_overlay=false disposition=conditional-exclusion
paired-row d=7 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=5 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=7 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=9 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=11 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=13 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=15 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=17 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=19 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=21 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=23 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=25 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=27 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=29 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=31 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=33 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=35 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=37 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=39 cases=7 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=3 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=5 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=7 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=9 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=11 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=13 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=15 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=17 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=19 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=21 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=23 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=25 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=27 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=29 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=31 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=33 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=35 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=37 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=39 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=41 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=43 cases=7 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=5 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=7 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=9 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=11 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=13 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=15 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=17 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=19 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=21 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=23 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=25 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=27 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=29 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=31 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=33 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=35 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=37 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=39 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=41 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=43 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=45 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=3 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=5 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=7 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=9 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=11 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=13 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=15 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=17 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=19 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=21 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=23 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=25 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=27 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=29 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=31 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=33 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=35 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=37 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=39 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=41 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=43 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=45 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=47 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=49 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=5 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=7 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=9 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=11 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=13 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=15 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=17 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=19 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=21 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=23 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=25 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=27 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=29 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=31 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=33 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=35 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=37 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=39 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=41 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=43 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=45 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=47 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=49 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=51 cases=4 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
```

Full case-level transcript remains in the linked job log and uploaded archive. No changes to frozen input or prior standings. Original exact root only; no adjudication of rounded external LP, actual ppav or full Jacobian question.

## Open threads / Run report

Next: strengthen cap using the finite-field vanishing moments rather than only L1<=E (e.g. prove a support/energy-dependent bound on attainable Fourier concentration or use exact discrete x_j energy jointly). First inspect surviving case intervals and independent review of inherited original-E lattice, ramified norm, and packing proof. Do not repeat this same sweep. ICU custody and installed exact reader/root/VIPR qualification remain for external solver work. General realization open, no target dispatch or merge request.

Model GPT-6.2; served build/version, thinking level, provider session ID and concurrency cap not exposed. Run hash rh1-ff81d94ea8f923bf (recomputed from model=gpt-6.2, version=unknown, thinking=unknown using frozen SHA256 format). Peak one coordinator, one hosted sequential job, zero delegated workers; no override/delegation interface. No independent scientific review, aggregate CI, local Rust or artifact byte verification. Both drafts remain open.

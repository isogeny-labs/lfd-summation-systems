# LFD-ECC2K130-JACOBIAN — executed Newton energy-floor overlay

2026-12-20 UTC. Two new conditional exclusions of the original exact root: (7,39), (8,43). Not a general Jacobian nonexistence theorem, rounded LP verdict, or actual ppav test.

## Custody and scope

Research #523 open draft at 3269c6b507210e69510ae6be383fb15b6e3971d6, base c480975d7b83d30c0636dcdfb4b0f159aafed122, ownership claim bc4a888eb3a9aeea1e9181366656aba05e5c507d. #165/#168/#173 merged; exact-lead PR search found #523 the active continuation. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped instructions checked. Workspace #432 draft head 0ea7aedf5a4c14f42db8d5ec7560510dff256a43, writer claim 0fd36d5aee1e39ac354e72aec1f191b826140726; workspace main AGENTS f424667ae419767404f759858daeb9c525eabc59, branch AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, router ff3aab30ed0f96c86dc4cb8281db9231eabcd638, theta recovery note 7a79fe33ca29674af5a3462223e3b2acd8cc269f. Exact lead code searches in research-kb, knowledge and crypto-autoresearcher returned zero; READMEs of first two fetched, atlas README UTF-8 decode 400, dedicated KB/atlas service unavailable. Public Newton identity search performed; no novelty assertion. Git ls-remote DNS failure exit 128; rustc/cargo/gh unavailable locally; connected isolated branches used, not a local worktree.

## Method and frozen controls

Separate [Rust source](2026-12-20-jacobian-newton-energy-coverage.rs) commit a2671742e4ca567fbeffa8f66604eb4afb8ed633 blob 5e6a66972ce972d1a6e7d9202920cc6b6b8b25d8. Original paired checker 88b3905f2b500ab1f0f631dceacdee0e9fb272bd, manifest 8cc993ce2c351463618fc3d8b29c4f59a0851bdd, signed-multiset proof 560f38c476bcb8216f8686e81723a47bc3931acb, packing proof 611740617fb21158d5a3ad730fbc0c739409cd67 and exact root 0a747e96888806b81562fbba94c8f6538e7f8750 unchanged and checked by workflow. Only change to mathematical treatment is E_min=k+1_{k mod 2 != d mod 2}. Enumerate parity class through first E>=33. For any E>=33, cap Q is nonbinding; for larger energy E' scale b by sqrt(E/E') at fixed a, which increases each positive factor a^2-b^2 and preserves positivity, so the packed bound at the first admissible tail covers every higher energy. If k>33 the tail begins at the new actual floor, not at 33 or 34. No finite energy is silently treated as an exact tail representative. Retain equality and inconclusive interval comparisons. Existing matched equality, capped/uncapped, zero-energy, positivity and (3,1) nonexclusion controls retained, all nine prior cuts required, odd/even floor controls added. No RNG, seeds not applicable.

Workflow .github/workflows/jacobian-newton-energy-coverage-receipt.yml at 566c42fb008db50593aac734d121f6dba8a8d102; run 50631520320, job 156231161715, terminal success. Rust 1.85.1, ubuntu-24.04, build and test each under 524288 KiB virtual memory and 90s timeout. Commands: rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-20-jacobian-newton-energy-coverage.rs -o "$RUNNER_TEMP/paired-check"; "$RUNNER_TEMP/paired-check" --test-threads=1 --nocapture paired_. Two tests passed, zero failures. Artifact 17368515296, 9928 bytes, digest sha256:1f8edeb7ade8993b122f01463356120ada987b6badad3712f5395bf15826a49f, matched service and upload log, ZIP not independently inspected.

## Result

170/170 frozen retained rows, 1355 coverage cases (40 control log rows excluded). Prior 415 cutoff rows unchanged. 9 prior overlay cuts reproduced; 2 additional strict cuts, 426/585 conditional /159 unresolved /0 solver-certified. Same-coordinator JS log structure audit checked ordered manifest keys, parity floor, contiguous E sequence, q4/cap4 identities, unique terminal tail, comparator/cut consistency and survivor counts. No new numerical computation in JS. New strict-cut records:

```
energy-case d=7 k=39 E=39 tail=true q4=35763 cap4=35763 c_upper_micro=5641898 cmp=Less cut=true
energy-case d=8 k=43 E=44 tail=true q4=40348 cap4=40348 c_upper_micro=6566083 cmp=Less cut=true
```

Complete ordered rows:

```
paired-row d=3 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=5 cases=15 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=7 cases=14 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=3 k=9 cases=13 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=3 k=11 cases=12 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=3 k=13 cases=11 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=3 k=15 cases=10 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=3 k=17 cases=9 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=4 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=5 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=7 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=9 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=11 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=13 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=15 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=17 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=19 cases=8 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=4 k=21 cases=7 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=4 k=23 cases=6 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=5 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=5 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=7 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=9 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=11 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=13 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=15 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=17 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=19 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=21 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=23 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=25 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=27 cases=4 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=5 k=29 cases=3 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=6 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=5 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=7 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=9 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=11 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=13 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=15 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=17 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=19 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=21 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=23 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=25 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=27 cases=4 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=29 cases=3 surviving_cases=3 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=31 cases=2 surviving_cases=2 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=33 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=6 k=35 cases=1 surviving_cases=0 paired_cut=true prior_overlay=true disposition=conditional-exclusion
paired-row d=7 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=5 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=7 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=9 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=11 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=13 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=15 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=17 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=19 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=21 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=23 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=25 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=27 cases=4 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=29 cases=3 surviving_cases=3 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=31 cases=2 surviving_cases=2 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=33 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=35 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=37 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=7 k=39 cases=1 surviving_cases=0 paired_cut=true prior_overlay=false disposition=conditional-exclusion
paired-row d=8 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=5 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=7 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=9 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=11 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=13 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=15 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=17 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=19 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=21 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=23 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=25 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=27 cases=4 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=29 cases=3 surviving_cases=3 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=31 cases=2 surviving_cases=2 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=33 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=35 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=37 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=39 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=41 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=8 k=43 cases=1 surviving_cases=0 paired_cut=true prior_overlay=false disposition=conditional-exclusion
paired-row d=9 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=5 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=7 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=9 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=11 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=13 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=15 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=17 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=19 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=21 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=23 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=25 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=27 cases=4 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=29 cases=3 surviving_cases=3 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=31 cases=2 surviving_cases=2 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=33 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=35 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=37 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=39 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=41 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=43 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=9 k=45 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=5 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=7 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=9 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=11 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=13 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=15 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=17 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=19 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=21 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=23 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=25 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=27 cases=4 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=29 cases=3 surviving_cases=3 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=31 cases=2 surviving_cases=2 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=33 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=35 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=37 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=39 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=41 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=43 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=45 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=47 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=10 k=49 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=1 cases=17 surviving_cases=17 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=3 cases=16 surviving_cases=16 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=5 cases=15 surviving_cases=15 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=7 cases=14 surviving_cases=14 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=9 cases=13 surviving_cases=13 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=11 cases=12 surviving_cases=12 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=13 cases=11 surviving_cases=11 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=15 cases=10 surviving_cases=10 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=17 cases=9 surviving_cases=9 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=19 cases=8 surviving_cases=8 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=21 cases=7 surviving_cases=7 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=23 cases=6 surviving_cases=6 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=25 cases=5 surviving_cases=5 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=27 cases=4 surviving_cases=4 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=29 cases=3 surviving_cases=3 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=31 cases=2 surviving_cases=2 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=33 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=35 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=37 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=39 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=41 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=43 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=45 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=47 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=49 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
paired-row d=11 k=51 cases=1 surviving_cases=1 paired_cut=false prior_overlay=false disposition=unresolved
```

## Open threads and Run report

Next seek an additional support-sensitive bound using real-coefficient energy and discrete parity, or independently review inherited arithmetic and packing premises. The new floor sweep is complete; do not repeat it. ICU/exact reader/authenticated certificate root/VIPR remain separate open toolchain gates. No external solver, actual geometric target, independent scientific review or aggregate CI. General Jacobian realization remains open. Model GPT-6.2, exact served build, effort, session ID and concurrency cap not exposed; no delegation or effort override exposed; peak one coordinator and one hosted job, zero delegated agents. No timing claim. Both drafts remain open, no merge requested.

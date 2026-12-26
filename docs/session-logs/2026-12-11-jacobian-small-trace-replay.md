# LFD-ECC2K130-JACOBIAN — executed small trace quotient replay

2026-12-11 UTC. Bounded deterministic toy qualification, not a target geometry experiment.

## Preflight
Main c480975d7b83d30c0636dcdfb4b0f159aafed122; canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs, session-logs, .github and workflows AGENTS returned 404. #165/#168/#173 merged; sole open same-lead search result #523, prior head 966f7e5d3f29082cab9ab548f090308e429a995f, canonical blob 8aef483ea91d45dd355f767f8fc9eed48aeff9b1; hand control blob ac01ff037ed19b921004e1195803f09ef2b5ba99. Released owner claimed via ACTIVE-only 430a8502f534f870814da1acd795c893373a11b0. Workspace #432 prior head db8c18914ac6161c9696a0ec28438ba81a554f90, index d6b361ecb9a32fb2d0c75974523f8f3c418aac76, claim e75c4ea67fb7724a05cfe9809cbe0a3f23a327ea. Dedicated KB/atlas tools not exposed; org search returned prior projector/custody and F8 notes. Local git ls-remote DNS failure; rustc/cargo/gh absent. No clone; connected GitHub and existing bounded receipt pattern used.

## Fixed instance and additional exact prediction
Use unchanged hand instance (curve E:y^2+xy=x^3+x^2+1, F8 with t^3+t+1=0, Q order 7, T order 2, C forward shift, Z unimodular, K=<k>, K'=<w>). No random seeds, no timing claim, no target inputs. Code enumerates all E(F8) points, verifies the group law on every triple, then checks all 196 split point pairs and their literal subgroup cosets. In addition to frozen matched controls, the following exact algebraic prediction gives an independent count check: E(F8) has order 14, hence is cyclic. On its 2-primary square C has irreducible polynomial X^2+X+1, so no nonzero fixed point. On the 7-primary square S=4C is diagonal in (k,w), with eigenvalues (2,1). Quotient by K leaves the fixed line <w> (order seven); quotient by K' leaves the nonfixed line <k>. Each finite split-point quotient has order 196/7=28. S^3=1; therefore expect exactly 7 and 1 fixed cosets respectively, and 21 and 27 exact-period-three cosets. These are counts only in the image of E(F8)^2, not a claim about all geometric quotient points.

## Execution receipt
Source docs/session-logs/2026-12-11-jacobian-small-trace-replay.rs, commit 3a56ccb11df66a842fe43411f065af7b6274fc63, blob 515141272bca102da2c1bee92f430799e3f26d38. Workflow .github/workflows/jacobian-small-trace-replay.yml, run head 26e5589cb763a513fa4a0758e889ab22eb916946. Single ubuntu-24.04 runner, 5 min job limit; checkout and artifact actions pinned; Rust 1.85.1 (4eb161250 2025-03-15), rustc +1.85.1 --edition=2021 -O, compile and execution each timeout 120s, execution ulimit -v 524288. No randomized inputs; no timing benchmark. Workflow [48706372035](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48706372035), job 149718478425, completed success; all steps successful. Observed exact log:
```
cosets=28 fixed_cosets=7 period3_cosets=21 fixed_representatives=49
cosets=28 fixed_cosets=1 period3_cosets=27 fixed_representatives=7
PASS fixed F8 curve, 196 tuple rotations, both seven-element kernels, exact period and covector controls
```
Source blob verified by runner; source sha256 check passed. Artifact 16484142115, archive digest sha256:61725b9ba30f74f5f085ffde1bdc94da676e1e7a8c3915e1d5304659907eeb48, 1638 bytes; contains head, source hash, toolchain, build/run logs and statuses, binary hash. Artifact metadata and job log inspected; archive bytes not independently downloaded. The checker discriminates exact membership vs annihilation, forward vs inverse shift, nonrational source vs rational quotient, exact period-three point, and projective normal transport; coset counts are invariant under every representative. No failed compiler/run attempt observed.

## Disposition
Executable same-coordinator toy receipt now replaces the unexecuted small control gap. No principal polarization, orthogonal frame, theta first jet or actual target point certified. Not an independent external reviewer, aggregate CI, or target dispatch. General genus-130 realization, cases I/III, actual global cycle and authorized containment/replay remain open. Next bind actual archived K0, accepted Z and theta section (or document the precise missing serialization) under existing gates; do not repeat the qualified toy replay absent a changed input.

## Run report
GPT-6.2; exact build, reasoning effort, provider session ID and worker cap not exposed; one coordinator, zero delegated workers, one bounded CI job, no effort override. Run hash not recomputed. No target or timing treatment changed. Existing draft retained; no merge requested. 

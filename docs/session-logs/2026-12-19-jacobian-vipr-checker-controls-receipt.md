# LFD-ECC2K130-JACOBIAN — source-pinned independent VIPR checker tiny controls

2026-12-19 UTC. Executed certificate verification and root-provenance qualification on deterministic one-variable toy controls, not on the genus-130 branch.

## What was done

Reconciled live merged #165/#168/#173, sole matching open draft #523 (start d3d5f0726f50ca9e83dbe7cbd0f4c05a93b3839e, main c480975d7b83d30c0636dcdfb4b0f159aafed122) and workspace #432 (start 93d8ba1ba8f2e3dc49dc44a6e9c59a8aebb80e18, base 1c1166fd3a1bad5e3e086aca791dfe57375112e3). Both previous bounded writers released. Existing isolated draft branches claimed in tracking-only commits daad20455d840ab92682e913483e0be25024b7d5 and f2dfebbed31960dd70009078fe31f39bbff81953. Current AGENTS.md (16dce767a08cc83c1157f1f9f2465051ba118615), goal_brief.py, main and draft canonical sources, previous VIPR receipt, workspace AGENTS.md (main f424667ae419767404f759858daeb9c525eabc59; branch a5f308e46747341cedbd1ce42659dd0d22075e57), results and recovery read. Scoped docs/AGENTS.md, docs/session-logs/AGENTS.md, .github/AGENTS.md, .github/workflows/AGENTS.md and workspace docs/results/AGENTS.md returned 404. Knowledge and research-kb READMEs, source registry and exact repository search (empty) checked; workspace search returned recovery and atlas survey pointers, not a decrypted lead record. Dedicated KB/atlas service not exposed. Local git ls-remote failed DNS; rustc, cargo, gh, scip not on PATH. Connected isolated branches and hosted job used, no local worktree. Public exact solver and VIPR documentation refreshed: https://www.scipopt.org/doc/html/EXACT.php and https://www.scipopt.org/doc-10.0.3/html/FAQ.php and https://github.com/scipopt/vipr.

Pinned VIPR 35f6fbf69e2765ebb8a195cf53c04d0d24f7f10c. Source code/viprchk.cpp blob dd69efb5a350f09744aafae80dc9dd42594f21e9, code/CMakeConfig.hpp.in a59dc0a57e773ec22d18e1e397bc7352745ba8cf; actual build path is code/CMakeLists.txt (root CMakeLists.txt 404). Direct upstream single-thread checker compile, substituting version 1.1 and disabling SoPlex in the original generated-header template, avoids TBB dependency/download from parallel checker CMake configuration. This does not change checker source. New Rust control harness commit 16201e189c111b919ce69943c490ad5f62340e7c blob b3eec92239dbc1ac375894cb83720ee2252256f0 includes the unchanged previously qualified root matcher (3638773e433fe1cda3dfc403c03a981d33dee71a). No target root loaded. One hosted job at a time, 5-minute job timeout, 120s commands and 524288 KiB per checker/control process as before; no target proof limits changed. Deterministic hand fixtures, no random seeds.

## Mathematical control and error recovery

Take signed integer x, with 2x >= -3 and -3x >= 4. Over reals, [-3/2,-4/3] is nonempty; over integers the first row gives x >= -1 and second gives -x >= 2 by rounding after positive scaling. Adding gives 0 >= 1. Thus the checker must accept the three-step proof, and the strict root matcher must authenticate its two original rows.

Negative control: omit the second rounded row from the final reason. The named single row x >= -1 cannot imply 0 >= 1. Root is unchanged so root matcher accepts but checker must reject. The first run 50494074105/job 155802879398 at 55b396fe13bd88e992dc25b27f1781d970715247 (workflow blob 6579c98f33d487d0d3a3334ad8794ce954f78d8f) failed its negative assertion: we originally strengthened an already derived falsehood from 0>=1 to 0>=2. VIPR's specified domination rule (cert_spec_v1_0.md 11583a8f6b55f31b24968b17c2039b2ffaaae37e) permits a falsehood to dominate ANY row, so that is a valid derivation, not a checker flaw. First run correctly accepted it, and all other control observations matched. Preserve failed run, artifact 17312450979 (8522 bytes, SHA256 92b83e93d1fa0b48869f7ca9b47c5cc94da2f763897b319af7b7645efa70ecfe). An initial contents update attempt supplying unsupported ref returned INVALID_ARGUMENT, no write; retried without it. Corrected only the misdesigned toy negative and added hash/toolchain logging; no target contract, matcher or upstream checker changes.

Provenance negative: source x=-1 (x>=-1 and -x>=1), additional unauthenticated x>=0 makes certificate root contradictory. The genuine proof of that WRONG root must be accepted by VIPR but rejected by the root matcher. Feasible signed control x=-1, objective zero, exact range [0,0], solution x=-1; checker must accept feasibility/range while infeasibility-only root matcher must reject RTP range. These are distinct obligations. The pinned checker processDER can return success at a global contradiction before consuming trailing derivations; it also verifies range claims separately. Do not interpret exit 0 or arbitrary trailing text as full-file syntax certification. Require authenticated root AND explicit infeasibility verdict on same bytes; no claim that every unused trailing byte is checked.

## Executed verification

Corrected workflow .github/workflows/jacobian-vipr-checker-controls.yml at commit 6c354ace97474a3d3b36af59ec53a539c3c68ab3 blob 1fcff59c657ba329705b0f4af97701c35233749f. [Run 50494156003](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50494156003), job 155803134366 terminal success. Source SHA and both blobs verified before compile. Ubuntu 24.04 g++ 13.3.0-6ubuntu2~24.04.1; GMP packages libgmp-dev/libgmp10/libgmpxx4ldbl 2:6.3.0+dfsg-2ubuntu6.1; Rust 1.85.1 (4eb161250). Exact commands in pinned workflow: g++ -std=c++14 -O2 -DNDEBUG -I<out> <pinned>/code/viprchk.cpp -lgmpxx -lgmp -o <viprchk>; rustc +1.85.1 --edition=2021 -O docs/session-logs/2026-12-19-jacobian-vipr-checker-controls.rs -o <root-controls>. All four files hashed before and after both readers; all digests matched. Status pair (root, checker):
- rounding (0,0), explicit Successfully verified infeasibility.
- invalid-derivation (0,255), Failed to derive constraint c4.
- unauthorized-bound (2,0), unmatched certificate root, checker verified infeasibility of altered root.
- feasible (2,0), root rejects unexpected RTP token, checker verifies solution and optimal range [0,0].

SHA256:
- rounding.vipr 0818d8faeb392051f015e426138d26e69227fd337d02016da93d1c2b47619873
- invalid-derivation.vipr 087049c8982d4984e2cd22ffe81a5676d7094e18d99111f7ab2b8b507aee9466
- unauthorized-bound.vipr c93329ea4f42bc04ab5cbfb2b4d5aa3ae095a9cd9686f21c6cd6d0d26315a49e
- feasible.vipr dc2e13ff5c8100e20defe85864220c36161e94bf453f7e92c8dc4078c266647a
- viprchk 2649c76ce61732369e961674ab9fd593c39c22ba00ce7f13f868e6d18a1b6e98
- root-controls 982726c4e93ba768faa929fadcc80a82c5335d2e95379997292356724de2e1c1
- generated header 6d1e1ebccb60de7d13c8fa2bae101cdfbc52b610b9376c4b3993c8ce59166e61

Artifact 17312645061 (8557 bytes) SHA256 b41f5838643d824f156773d9e680353400c125af905634ec69d2ee5a3dc6ed6d; upload log and service digest agree, ZIP contents not independently inspected. This is an independent checker implementation, not independent scientific peer review or proof of checker correctness.

## Open threads

Next: source-pinned SoPlex 13e2ab2467e0016d02116802ac4dc7a89560dbc1 and SCIP d409edf9f6f25aeab3b849c125826848299953c3 configure/build under a fitting documented budget (SCIP EXACTSOLVE=ON, GMP=ON, MPFR=ON, LPSEXACT=spx, LPS=spx; disable optional PaPILO/ZIMPL/AMPL/IPOPT where compatible; SoPlex GMP/Boost/MPFR ON, PAPILO OFF). No full solver build attempted in this iteration; external generated certificate/readback remains unqualified. Run same signed tiny models through actual exact solver, verify full original row/domain readback and actual transformed proof root with same-file VIPR verdict, preserve any unmatched transformed bound/censor. No target solver dispatch or independent scientific review; 415 conditional exclusions, 170 unresolved, zero solver-certified unchanged, general realization open, standing unchanged. Aggregate CI/full workspace validator remain pending. No merge requested.

## Run report

Model GPT-6.2 family, exact served build/provider session ID/effort/cap unknown/not exposed; no effort override/delegation interface. Run hash rh1-d45a57b7e2894da2, recomputed from model=gpt version=6.2 thinking=unknown using frozen run-hash/v1, not exact served build. Peak one coordinator and one hosted job, zero delegated workers (two sequential jobs). Existing oversized PR bodies preserved; committed report and append-only PR comments rather than truncate previous reports.

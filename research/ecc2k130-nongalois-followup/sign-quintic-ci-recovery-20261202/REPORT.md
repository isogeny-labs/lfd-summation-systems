# Recover the frozen quintic execution receipt and classify its primitive component

Lead LFD-ECC2K130-NONGALOIS-COVER. Tracking/results PR #224. Main at start: 4f48b7665a2591e242dc147bc4010875117f6824. Predecessors #84, #159, #162, #176, #178, #186, #191, #206, #211, #214, #219 all merged on live inspection. #211's stale ACTIVE writer branch no longer exists (404); #214 explicitly released its writer; #219 merged. No open same-lead PR at start. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; complete main tree had no scoped AGENTS. Use tracking-first isolated branch. No changes to affine closures or geometric fixtures.

## Executed receipt, not a repository-wide pass

GitHub Actions run 46804271015, Python self-tests job 143198379905, step 11, 2026-12-02 03:42 UTC. Retrieved actual job logs, with frozen source hash check and pinned Rust 1.90.0. Exact excerpt in ci-receipt.txt. The original #214 controls (Git blob 3cd13faa0ec2270863981a1b6df5b8b764fa6e31; SHA256 15626bcef3d9665c3cb5663f5217f5f2cab1d8cbcb71c901c51c8384eb39abcd) compiled and both tests passed. All eleven count rows printed. The subsequent #219 extended verifier (blob 24da381ed3b256f2e6d2fdd29e2c6c73bae0ba6a; SHA256 2f1fd337c048a02e8338e0a878f3404388d5877ff578e02c51c6d006f4330f17) failed at compile time with E0631: array::map consumes each row while lpoly expects a borrowed row. No extended scientific test ran. Whole Python job and check failed; Lean job passed. The corrected source replaces t.map(lpoly) with t.map(|row| lpoly(&row)), and adds source-bound assertions for the executed negative primitive-spectrum control. Preserve original #214 source and CI workflow, seeds, fields, bounds, and all count rules. The corrected extended replay is unexecuted at publication; no claim of CI success.

## Discriminating mathematical conclusion from the executed rows

The quintic C has genus 11 by the prior written geometry. The first eleven coefficients of its reciprocal Weil numerator printed by the executed Rust test are (0,0,-2,3,2,2,-8,10,4,12,-48). The constant is 1. For a genus-g curve over F2 the functional equation pairs coefficient a_i with 2^(g-i) a_i in degree 2g-i, so coefficients above degree g are even. Thus the full reduction is exactly

    L_C(T) mod 2 = 1 + T^4 = (1+T)^4.
    L_E(T) mod 2 = 1+T.
    (L_C/L_E)(T) mod 2 = (1+T)^3.

This confirms p-rank(C)=4 from actual execution, conditional on the reviewed geometry and normalization in the frozen counter. In particular Phi_5=1+T+T^2+T^3+T^4 is absent. The actual S5 control has no primitive order-five primary component at all, so cannot distinguish two Phi_5 blocks from one Phi_5^2 block. This is a negative control for the specific primitive-extension experiment, not a nonexistence theorem for S5 or S131.

Under the prior #206 endpoint branch quotient and #186 zeta congruence, the branch module contributes (1+T)^10 (cycle sizes 2,4,4), so the relative W reciprocal characteristic polynomial is (1+T)^16. Equivalently the quotient by branch module accounts for two copies of the degree-three C-relative spectrum. This follows conditionally from the earlier written geometric/cohomological results and does not recover the Jordan structure. The previously derived Deuring–Shafarevich formulas give p-rank(D)=6, p-rank(Y)=22, dim W=16, rank N=3; only p-rank(C) was independently calculated from the executed counts. No actual full Y p-rank calculation was run.

Next: recover the corrected extended CI receipt and compare sign and normalization counts. Do not spend a primitive-order-five Jordan test on this fixture: the component is absent. To calibrate the split/nonsplit alternative, select a new small genuine nongalois endpoint control only after independently establishing a nonzero primitive primary factor in L_C/L_E; otherwise record a negative spectrum screen. Keep full Weil realization, explicit transfer/map degree, target action, relation yield and all costs open. No speedup or target curve asserted.

## Scope and validation

No new paid computation. No random seeds; existing deterministic input panel. Local rustc absent; git ls-remote failed DNS, so no local checkout or Rust execution; repository writes via isolated GitHub ref. Remote CI receipt is the only executed scientific evidence in this iteration. Model GPT-6.2, effort/build and concurrency cap not exposed, one coordinator, no delegation interface. Independent review pending. Workspace index PR #260 was read live (proposal standing); KB skill and indexed evidence read, live research-kb/lead-atlas service not exposed in current tool set. No novelty claim. No direct edits to other leads.

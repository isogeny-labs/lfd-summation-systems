# Executed order-31 constant-twist receipt and predicted mod-four factors

Lead: LFD-ECC2K130-NONGALOIS-COVER only. Tracking PR #316. Admission main ca70aaf561208b6fee4ef57ae581e0ce09a9d1c5; #84/#159/#162/#176/#178/#311/#314 verified merged; no exact open lead PR at admission. Main ACTIVE retained #307's released writer. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; research, lead, docs and session scoped AGENTS 404. #176 report/checkpoint d69aec842ab33b75c478ae9feec54b58cd3706c4 / ae4ed7f45879d1a037311d56ddfb317db1185af2; #314 report/checkpoint fbc8ea90e6ce082628d25f7b3f60fba9defc4ae7 / 1e5ca53bb9ac9e6c812cf4488008e2e07ad73014. #311 report and checkpoint as documented in #314, exact control blob 83a32aabcac195806a89689f2aeeb78cebc02ed2 unchanged at final PR head, merge and main. KB README b4b845e3151e764c7542c0b82c29b13f653b236c and knowledge README 5a3f02c076361882fbf7e94bdd4f0fc264898586 readable; live KB/atlas interface absent, standalone lead-atlas README 404, exact lead search of workspace/knowledge empty (not evidence of absence). Workspace #260 open draft.

## Recovered source-bound executions

PR #311 final head dcc42e2652d21ed3f225c71a61fabe6b32785b68, merge 254d0e5c730ca4736c516a9aef82eb977b10b18d. Both CI job receipts now available; both print identical SHA256 d1464f64e9320e33e0459b6e6682aee312b1d0fe446a0c3fcc269fd88baab647 for controls.rs and identical exact matrices/results. The Git blob is identical at those heads and current main. These are two recovered predecessor executions, not fresh local Rust runs.

- PR workflow 46936993665, Python self-tests job 143661125591, successful; push workflow 46934754091, job 143660432305, successful. Each matched Rust step 23 passed 5/5 tests using Rust 1.90.0, overflow checks, warnings as errors, 90 s timeout and one test thread. No seeds.
- Both overall workflows FAILED: Lean build and axiom audit and aggregate check jobs failed. In PR job 143661126376 the final error is `formal/N8PaddedResultantProbe.lean does not elaborate (exit 1); see axioms.log`. Do not claim repository CI passed; no changes to the unrelated formal lead.
- In the matched fixture the deck/direct twist agrees on all columns; S^2=I, FS=SF, 11 pullback identities for deck and twist, p-ranks and all prior exact matrix receipts pass. Original and twisted h-primary nullities both (5,10); D and twisted D have no h-primary. The rational primary flips as expected. All three synthetic scalar arms passed.

## Mathematical disposition

For h=X^5+X^4+X^3+X^2+1 (0x3d, low-to-high binary bit encoding), the executed unique scalar is c=0x19=1+X^3+X^4; twist c'=0x18=X^3+X^4. Neither belongs to F2. The original and constant twist are both nonsplit on the order-31 primary, conditional on the established geometric cohomology presentations. This gives a geometric counterexample to the proposed universal assertion that one of two constant twists must split on every branch-disjoint irreducible primary. It does not assert the same behavior for order 131.

Under #307/#311's integral free rank-one hypothesis, the mod-four discrepancy is c X h' mod h. Hand reduction: 0x19 times 0x15 in F2[X] is 0x1ed; subtract 0x3d shifted by 3 (0x1e8) to obtain 0x5. Twisted discrepancy 0x5 XOR 0x15=0x10. From #314's independently extracted H_+=X^5+X^4+X^3+X^2+2X+1, the negative factor prediction is

    H_- = X^5+X^4+X^3+3X^2+2X+3 (mod 4),
    H_-^tw = X^5+3X^4+X^3+X^2+2X+1 (mod 4).

Indeed H_--H_+=2(1+X^2), and H_-^tw=-H_-(-X), matching 2X^4 discrepancy. Low-to-high coefficients [3,2,3,1,1,1] and [1,2,1,1,3,1]. The original negative trace equals the positive trace modulo four, despite nonsplitting; trace alone cannot certify the extension. These are **predictions**, not independent zeta-extracted factors. The existing #314 Hensel gate remains the independent validation obligation. Do not enumerate degree 30 directly. Evaluate a bounded mod-four signed Artin numerator computation or length-two Witt cohomology as a distinct check, with exact precision and comparison to the predicted factors before admitting any new trial.

## Run report / durable checkpoint

Model GPT-6.2 family, exact serving build and effort unknown; no exposed configurable effort or worker controls; cap unknown, peak one coordinator, runtime session ID unavailable. Isolated GitHub branch, no local worktree required for receipt audit. Local rustc/cargo/rustup not on PATH; git ls-remote failed DNS. No new Rust execution, paid compute, timing claim or experiment; deterministic recovered receipts and hand polynomial arithmetic only. Independent mathematical review pending; proposal standing. Preserve #84 affine closure, #159 alternative complement constraints, #176 endpoint transposition-only inertia and conductor slack 2(131-gD). Full S131 lift, frozen Weil match, action/evaluation/yield/cost remain open. Bounded writer released on publication. Next: bounded independent negative-factor extraction, not another twist replay. Do not repeat sign-genus or Phi5 enumeration.

```json
{
  "lead": "LFD-ECC2K130-NONGALOIS-COVER",
  "tracking_pr": 316,
  "branch": "research/ecc2k130-order31-twist-receipt-20261202",
  "writer": "released on publication",
  "standing": "proposal",
  "source": {
    "main": "ca70aaf561208b6fee4ef57ae581e0ce09a9d1c5",
    "pr311_final": "dcc42e2652d21ed3f225c71a61fabe6b32785b68",
    "controls_blob": "83a32aabcac195806a89689f2aeeb78cebc02ed2",
    "controls_sha256": "d1464f64e9320e33e0459b6e6682aee312b1d0fe446a0c3fcc269fd88baab647"
  },
  "receipt": {
    "runs": [
      46936993665,
      46934754091
    ],
    "jobs": [
      143661125591,
      143660432305
    ],
    "tests_passed_each": 5,
    "overall_ci": "failure",
    "toolchain": "1.90.0",
    "seed_manifest": []
  },
  "result": {
    "c": "0x19",
    "twist_c": "0x18",
    "delta": "0x5",
    "twist_delta": "0x10",
    "nullities": [
      5,
      10
    ],
    "negative_factor_predicted": [
      3,
      2,
      3,
      1,
      1,
      1
    ],
    "twisted_negative_factor_predicted": [
      1,
      2,
      1,
      1,
      3,
      1
    ],
    "independent_negative_factor": null
  },
  "runtime": {
    "model": "GPT-6.2",
    "effort": "unknown",
    "cap": "unknown",
    "peak": 1,
    "paid_compute": false
  },
  "next": "Bounded independent negative Hensel factor extraction; independent review; retain draft and no target claim."
}
```

## Raw receipt excerpts

Job 143661125591:
```text
2026-12-02T18:15:39.0739566Z ##[group]Run src=research/ecc2k130-nongalois-followup/sign-quintic-order31-twist-20261202/controls.rs
2026-12-02T18:15:39.0740178Z src=research/ecc2k130-nongalois-followup/sign-quintic-order31-twist-20261202/controls.rs
2026-12-02T18:15:39.0740578Z sha256sum "$src"
2026-12-02T18:15:39.0740974Z rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$src" -o "$RUNNER_TEMP/order31-twist"
2026-12-02T18:15:39.0741476Z timeout 90s "$RUNNER_TEMP/order31-twist" --nocapture --test-threads=1
2026-12-02T18:15:39.0779054Z shell: /usr/bin/bash -e {0}
2026-12-02T18:15:39.0779275Z env:
2026-12-02T18:15:39.0779508Z   pythonLocation: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T18:15:39.0779863Z   PKG_CONFIG_PATH: /opt/hostedtoolcache/Python/3.11.18/x64/lib/pkgconfig
2026-12-02T18:15:39.0780201Z   Python_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T18:15:39.0780537Z   Python2_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T18:15:39.0780831Z   Python3_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T18:15:39.0781125Z   LD_LIBRARY_PATH: /opt/hostedtoolcache/Python/3.11.18/x64/lib
2026-12-02T18:15:39.0781388Z ##[endgroup]
2026-12-02T18:15:39.0851838Z d1464f64e9320e33e0459b6e6682aee312b1d0fe446a0c3fcc269fd88baab647  research/ecc2k130-nongalois-followup/sign-quintic-order31-twist-20261202/controls.rs
2026-12-02T18:15:39.7746343Z 
2026-12-02T18:15:39.7746851Z running 5 tests
2026-12-02T18:15:39.7769268Z test tests::geometric_constant_twist_and_scalar ... deck D=[1, 3, 4, 9, 10, 21, 41, 81, 101, 201, 401] deck Y=[1, 2, 4, 8, 10, 20, 40, 80, 100, 200, 400, 815, 102b, 2043, 4003, 8003, 10000, 20092, 40126, 8024e, 100406, 200006, 400000, 800008, 1000040, 2000015, 400003d, 8000055, 10000015, 20000000, 40000028, 80000040, 100000640, 200000092, 4000005b2, 8000002d2, 1000000492, 2000000000, 4000000120, 8000000240, 10000000400, 20000000001, 40000000000, 80000000001, 100000000000, 200000000001, 400000000001, 800000000001, 1000000000001, 2000000000001, 4000000000001]
2026-12-02T18:15:39.7773267Z twist D=[1, 2a0, 2a2, 2b, 82, 223, 200, 9, 21, 80, 200] twist Y=[1, 4, 80, 200, 97, 243, 3, ee, 27e, 16, 28, 15151ff7776, 40436ffb0, 101012cc90, 4040451121, 10000104401, 410000, 17f7f01f87f, 1b1b00d839, 18989004811, 222201102e, 8888004006, 2020010000, 8080000000, 8070, 88a1, aac1, 8b1, 8891, 0, 2240, 8000, 5000078e, 5100059b, 150004d1, 4100011d, 11000417, 0, 4000042, 10000002, 40000000, 2a0000000004d, 2a2000000004e, 2a0000000077, 82000000004b, 2220000000052, 2000000000000, 80000000031, 200000000011, 800000000020, 2000000000000]
2026-12-02T18:15:39.7775710Z matched geometric scalar=0x19 twisted=0x18 delta=0x5 twisted_delta=0x10 nullities=(5, 10)
2026-12-02T18:15:39.7776262Z ok
2026-12-02T18:15:39.7783730Z test tests::geometric_primary_and_naturality ... E genus=1 p_rank=1 rational_fixed=1 h_nullities=(0, 0) F_columns=[1]
2026-12-02T18:15:39.7784824Z Cdouble genus=11 p_rank=7 rational_fixed=2 h_nullities=(5, 5) F_columns=[1, 4, 80, 200, 97, 243, 3, ee, 27e, 16, 28]
2026-12-02T18:15:39.7785674Z Ddouble genus=11 p_rank=6 rational_fixed=2 h_nullities=(0, 0) F_columns=[1, 2a1, 2a2, 2a, 82, 222, 201, 8, 20, 81, 201]
2026-12-02T18:15:39.7788164Z Ydouble genus=51 p_rank=28 rational_fixed=4 h_nullities=(5, 10) F_columns=[1, 4, 80, 200, 97, 243, 3, ee, 27e, 16, 28, 15151ff7760, 40436fff6, 101012cc96, 4040451124, 10000104404, 410000, 17f7f01f802, 1b1b00d880, 18989004a80, 2222011082, 8888004082, 2020010000, 8080000200, 8073, 88b7, aa94, 8a4, 8887, 0, 2203, 8003, 500007b3, 510005e6, 150004b9, 41000175, 11000442, 0, 400007f, 10000017, 40000028, 2a0000000004c, 2a2000000004e, 2a0000000076, 82000000004b, 2220000000053, 2000000000001, 80000000030, 200000000010, 800000000021, 2000000000001]
2026-12-02T18:15:39.7791038Z P_columns=[1, 200000000d2, 40000000133, 80000000273, 100000000453, 200000000013, 400000000000, 800000000020, 1000000000040, 2000000000000, 4000000000000] rank=11 naturality=11/11
2026-12-02T18:15:39.7792140Z relative_h_nullity=5 order31_primary=nonsplit
2026-12-02T18:15:39.7792492Z ok
2026-12-02T18:15:39.7792809Z test tests::integral_equations_and_series ... ok
2026-12-02T18:15:39.7793379Z test tests::matched_primary_controls ... matched split=(10,10) nonsplit=(5,10) absent=(0,0)
2026-12-02T18:15:39.7794017Z ok
2026-12-02T18:15:39.7794398Z test tests::matched_scalar_controls ... matched scalar=0x0 twisted=0x1 delta=0x0
2026-12-02T18:15:39.7794912Z matched scalar=0x1 twisted=0x0 delta=0x15
2026-12-02T18:15:39.7795277Z matched scalar=0x2 twisted=0x3 delta=0x17
2026-12-02T18:15:39.7795615Z ok
2026-12-02T18:15:39.7795739Z 
2026-12-02T18:15:39.7795944Z test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

Job 143660432305:
```text
2026-12-02T18:14:57.9642659Z ##[group]Run src=research/ecc2k130-nongalois-followup/sign-quintic-order31-twist-20261202/controls.rs
2026-12-02T18:14:57.9643249Z src=research/ecc2k130-nongalois-followup/sign-quintic-order31-twist-20261202/controls.rs
2026-12-02T18:14:57.9643629Z sha256sum "$src"
2026-12-02T18:14:57.9644261Z rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$src" -o "$RUNNER_TEMP/order31-twist"
2026-12-02T18:14:57.9644798Z timeout 90s "$RUNNER_TEMP/order31-twist" --nocapture --test-threads=1
2026-12-02T18:14:57.9682495Z shell: /usr/bin/bash -e {0}
2026-12-02T18:14:57.9682714Z env:
2026-12-02T18:14:57.9682941Z   pythonLocation: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T18:14:57.9683304Z   PKG_CONFIG_PATH: /opt/hostedtoolcache/Python/3.11.18/x64/lib/pkgconfig
2026-12-02T18:14:57.9683652Z   Python_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T18:14:57.9684210Z   Python2_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T18:14:57.9684527Z   Python3_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T18:14:57.9684838Z   LD_LIBRARY_PATH: /opt/hostedtoolcache/Python/3.11.18/x64/lib
2026-12-02T18:14:57.9685099Z ##[endgroup]
2026-12-02T18:14:57.9749580Z d1464f64e9320e33e0459b6e6682aee312b1d0fe446a0c3fcc269fd88baab647  research/ecc2k130-nongalois-followup/sign-quintic-order31-twist-20261202/controls.rs
2026-12-02T18:14:58.6825948Z 
2026-12-02T18:14:58.6826508Z running 5 tests
2026-12-02T18:14:58.6848733Z test tests::geometric_constant_twist_and_scalar ... deck D=[1, 3, 4, 9, 10, 21, 41, 81, 101, 201, 401] deck Y=[1, 2, 4, 8, 10, 20, 40, 80, 100, 200, 400, 815, 102b, 2043, 4003, 8003, 10000, 20092, 40126, 8024e, 100406, 200006, 400000, 800008, 1000040, 2000015, 400003d, 8000055, 10000015, 20000000, 40000028, 80000040, 100000640, 200000092, 4000005b2, 8000002d2, 1000000492, 2000000000, 4000000120, 8000000240, 10000000400, 20000000001, 40000000000, 80000000001, 100000000000, 200000000001, 400000000001, 800000000001, 1000000000001, 2000000000001, 4000000000001]
2026-12-02T18:14:58.6852690Z twist D=[1, 2a0, 2a2, 2b, 82, 223, 200, 9, 21, 80, 200] twist Y=[1, 4, 80, 200, 97, 243, 3, ee, 27e, 16, 28, 15151ff7776, 40436ffb0, 101012cc90, 4040451121, 10000104401, 410000, 17f7f01f87f, 1b1b00d839, 18989004811, 222201102e, 8888004006, 2020010000, 8080000000, 8070, 88a1, aac1, 8b1, 8891, 0, 2240, 8000, 5000078e, 5100059b, 150004d1, 4100011d, 11000417, 0, 4000042, 10000002, 40000000, 2a0000000004d, 2a2000000004e, 2a0000000077, 82000000004b, 2220000000052, 2000000000000, 80000000031, 200000000011, 800000000020, 2000000000000]
2026-12-02T18:14:58.6855243Z matched geometric scalar=0x19 twisted=0x18 delta=0x5 twisted_delta=0x10 nullities=(5, 10)
2026-12-02T18:14:58.6855807Z ok
2026-12-02T18:14:58.6863348Z test tests::geometric_primary_and_naturality ... E genus=1 p_rank=1 rational_fixed=1 h_nullities=(0, 0) F_columns=[1]
2026-12-02T18:14:58.6864360Z Cdouble genus=11 p_rank=7 rational_fixed=2 h_nullities=(5, 5) F_columns=[1, 4, 80, 200, 97, 243, 3, ee, 27e, 16, 28]
2026-12-02T18:14:58.6865265Z Ddouble genus=11 p_rank=6 rational_fixed=2 h_nullities=(0, 0) F_columns=[1, 2a1, 2a2, 2a, 82, 222, 201, 8, 20, 81, 201]
2026-12-02T18:14:58.6867712Z Ydouble genus=51 p_rank=28 rational_fixed=4 h_nullities=(5, 10) F_columns=[1, 4, 80, 200, 97, 243, 3, ee, 27e, 16, 28, 15151ff7760, 40436fff6, 101012cc96, 4040451124, 10000104404, 410000, 17f7f01f802, 1b1b00d880, 18989004a80, 2222011082, 8888004082, 2020010000, 8080000200, 8073, 88b7, aa94, 8a4, 8887, 0, 2203, 8003, 500007b3, 510005e6, 150004b9, 41000175, 11000442, 0, 400007f, 10000017, 40000028, 2a0000000004c, 2a2000000004e, 2a0000000076, 82000000004b, 2220000000053, 2000000000001, 80000000030, 200000000010, 800000000021, 2000000000001]
2026-12-02T18:14:58.6870735Z P_columns=[1, 200000000d2, 40000000133, 80000000273, 100000000453, 200000000013, 400000000000, 800000000020, 1000000000040, 2000000000000, 4000000000000] rank=11 naturality=11/11
2026-12-02T18:14:58.6871655Z relative_h_nullity=5 order31_primary=nonsplit
2026-12-02T18:14:58.6871909Z ok
2026-12-02T18:14:58.6872118Z test tests::integral_equations_and_series ... ok
2026-12-02T18:14:58.6872642Z test tests::matched_primary_controls ... matched split=(10,10) nonsplit=(5,10) absent=(0,0)
2026-12-02T18:14:58.6873182Z ok
2026-12-02T18:14:58.6873542Z test tests::matched_scalar_controls ... matched scalar=0x0 twisted=0x1 delta=0x0
2026-12-02T18:14:58.6874090Z matched scalar=0x1 twisted=0x0 delta=0x15
2026-12-02T18:14:58.6874353Z matched scalar=0x2 twisted=0x3 delta=0x17
2026-12-02T18:14:58.6874580Z ok
2026-12-02T18:14:58.6874670Z 
2026-12-02T18:14:58.6874863Z test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

# LFD-ECC2K130-JACOBIAN — executed exact variance coverage overlay
2026-12-20 UTC. Conditional exact-root coverage replay, not a new Jacobian nonexistence result.

## Custody and scope
Live main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, #523 base c480975d7b83d30c0636dcdfb4b0f159aafed122, prior draft head 8d11a82217ded9e43c8709865c673764fe73248a. #165/#168/#173 closed; search found #523 as sole open Jacobian PR. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief read; scoped docs/session-logs/.github/workflows AGENTS 404. Released ACTIVE line claimed at 9d96262ded8121056f45d0c05cb181fe63dc37f5; workspace #432 draft claimed at 22aea1c8d05b7497b92d177ac3a8e7578c67674d. Workspace AGENTS and ROUTER read; exact-lead search across research-kb, knowledge and crypto-autoresearcher empty; workspace docs/lead-atlas.json 404; dedicated interfaces unavailable. Public determinant/variance search performed, no external theorem needed. Local rustc/cargo absent and git ls-remote DNS failed, so isolated connected branches and hosted Rust replay used. No change to frozen inputs, scientific contracts or resource limits.

## Exact checker
[Source](2026-12-20-jacobian-variance-coverage.rs) blob 2253bdf1b7f8f2c990fb6d3f3508125404dbaf06, [workflow](../../.github/workflows/jacobian-variance-coverage-receipt.yml) blob fa476750227a637c9aa89885c8f1c4f31df42331 at f22552cb1fe8aabefb01b09947713119a2679e2c. Frozen coverage blob 8cc993ce2c351463618fc3d8b29c4f59a0851bdd and proof ec5f82d7887e901ed9c1842d82148bf60982bec4. If t=sqrt((nQ0-S^2)/(n-1)), let L=floor(1000t). Both square-root endpoint inequalities checked exactly. For P(t)=(S-t)^(n-1)*(S+(n-1)t)/n^n, log derivative for 0<t<S equals -(n-1)/(S-t)+(n-1)/(S+(n-1)t)<0. Consequently P(L/1000) is a certified upper bound, compared by integer cross multiplication with ell*131^k. Base-10^9 limbs, u128 multiplication/carry, no floating arithmetic, no dependencies or RNG. Equality retains the branch. If Q0<=S^2/n use AM-GM; if Q0>=S^2 strict positivity is impossible. Fixed-sum/variance equality, strict negative, retained, AM-GM, impossible-positive and target (3,17)/(3,1) controls included.

## Actual execution
Rust 1.85.1; exact commands in workflow, build and run each bounded to 524288 KiB and 90s, single test thread. First [run 50608098060](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50608098060), job 156157963242, failed after 1/2 tests because the initial parser assumed all retained trace labels were '1'; actual manifest contains '1,5' as well. Preserved failure and corrected parser at 58514402eaa8fa92ac1727dd92b5b7acc3e24119; the support/norm bound is independent of r. No manifest edit. Corrected [run 50608133877](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50608133877), job 156158078821, terminal success, 2/2 tests, 0 failed, 0 ignored, test time 0.01s (not a benchmark). Artifact 17359190446 uploaded, bytes not independently downloaded or inspected here. Connected log replay extracted 170 rows in exact manifest order, no duplicates/missing rows, checked disposition against logged comparison. Exactly one overlay exclusion, (3,17), L=68872, already established by prior hand proof. No additional exclusions at this enclosure resolution. 415 prior + 1 overlay = 416 conditional / 169 unresolved / zero solver-certified. No censors in successful replay. This is same-coordinator review of arithmetic and evidence, not independent scientific verification.

## Full retained-branch receipt
Columns: d k floor(1000t) upper-vs-lower disposition.
```text
3 1 22779 Greater unresolved
3 3 32357 Greater unresolved
3 5 39686 Greater unresolved
3 7 45859 Greater unresolved
3 9 51294 Greater unresolved
3 11 56207 Greater unresolved
3 13 60723 Greater unresolved
3 15 64925 Greater unresolved
3 17 68872 Less conditional-exclusion
4 1 22623 Greater unresolved
4 3 32247 Greater unresolved
4 5 39597 Greater unresolved
4 7 45782 Greater unresolved
4 9 51225 Greater unresolved
4 11 56143 Greater unresolved
4 13 60664 Greater unresolved
4 15 64871 Greater unresolved
4 17 68820 Greater unresolved
4 19 72555 Greater unresolved
4 21 76108 Greater unresolved
4 23 79501 Greater unresolved
5 1 22420 Greater unresolved
5 3 32105 Greater unresolved
5 5 39481 Greater unresolved
5 7 45682 Greater unresolved
5 9 51136 Greater unresolved
5 11 56062 Greater unresolved
5 13 60589 Greater unresolved
5 15 64800 Greater unresolved
5 17 68754 Greater unresolved
5 19 72492 Greater unresolved
5 21 76047 Greater unresolved
5 23 79444 Greater unresolved
5 25 82700 Greater unresolved
5 27 85834 Greater unresolved
5 29 88856 Greater unresolved
6 1 22169 Greater unresolved
6 3 31930 Greater unresolved
6 5 39339 Greater unresolved
6 7 45559 Greater unresolved
6 9 51026 Greater unresolved
6 11 55962 Greater unresolved
6 13 60496 Greater unresolved
6 15 64714 Greater unresolved
6 17 68673 Greater unresolved
6 19 72415 Greater unresolved
6 21 75974 Greater unresolved
6 23 79373 Greater unresolved
6 25 82633 Greater unresolved
6 27 85768 Greater unresolved
6 29 88793 Greater unresolved
6 31 91719 Greater unresolved
6 33 94554 Greater unresolved
6 35 97306 Greater unresolved
7 1 21870 Greater unresolved
7 3 31723 Greater unresolved
7 5 39171 Greater unresolved
7 7 45414 Greater unresolved
7 9 50897 Greater unresolved
7 11 55844 Greater unresolved
7 13 60387 Greater unresolved
7 15 64612 Greater unresolved
7 17 68576 Greater unresolved
7 19 72324 Greater unresolved
7 21 75887 Greater unresolved
7 23 79290 Greater unresolved
7 25 82553 Greater unresolved
7 27 85691 Greater unresolved
7 29 88719 Greater unresolved
7 31 91647 Greater unresolved
7 33 94484 Greater unresolved
7 35 97238 Greater unresolved
7 37 99917 Greater unresolved
7 39 102525 Greater unresolved
8 1 21519 Greater unresolved
8 3 31482 Greater unresolved
8 5 38976 Greater unresolved
8 7 45246 Greater unresolved
8 9 50747 Greater unresolved
8 11 55707 Greater unresolved
8 13 60261 Greater unresolved
8 15 64494 Greater unresolved
8 17 68465 Greater unresolved
8 19 72219 Greater unresolved
8 21 75787 Greater unresolved
8 23 79194 Greater unresolved
8 25 82460 Greater unresolved
8 27 85603 Greater unresolved
8 29 88633 Greater unresolved
8 31 91564 Greater unresolved
8 33 94403 Greater unresolved
8 35 97160 Greater unresolved
8 37 99840 Greater unresolved
8 39 102451 Greater unresolved
8 41 104996 Greater unresolved
8 43 107481 Greater unresolved
9 1 21114 Greater unresolved
9 3 31206 Greater unresolved
9 5 38754 Greater unresolved
9 7 45055 Greater unresolved
9 9 50577 Greater unresolved
9 11 55552 Greater unresolved
9 13 60118 Greater unresolved
9 15 64360 Greater unresolved
9 17 68339 Greater unresolved
9 19 72099 Greater unresolved
9 21 75673 Greater unresolved
9 23 79085 Greater unresolved
9 25 82356 Greater unresolved
9 27 85502 Greater unresolved
9 29 88536 Greater unresolved
9 31 91469 Greater unresolved
9 33 94312 Greater unresolved
9 35 97071 Greater unresolved
9 37 99754 Greater unresolved
9 39 102366 Greater unresolved
9 41 104914 Greater unresolved
9 43 107401 Greater unresolved
9 45 109832 Greater unresolved
10 1 20652 Greater unresolved
10 3 30896 Greater unresolved
10 5 38505 Greater unresolved
10 7 44840 Greater unresolved
10 9 50386 Greater unresolved
10 11 55378 Greater unresolved
10 13 59957 Greater unresolved
10 15 64210 Greater unresolved
10 17 68198 Greater unresolved
10 19 71965 Greater unresolved
10 21 75545 Greater unresolved
10 23 78963 Greater unresolved
10 25 82239 Greater unresolved
10 27 85389 Greater unresolved
10 29 88427 Greater unresolved
10 31 91364 Greater unresolved
10 33 94209 Greater unresolved
10 35 96971 Greater unresolved
10 37 99657 Greater unresolved
10 39 102272 Greater unresolved
10 41 104822 Greater unresolved
10 43 107311 Greater unresolved
10 45 109744 Greater unresolved
10 47 112124 Greater unresolved
10 49 114455 Greater unresolved
11 1 20129 Greater unresolved
11 3 30549 Greater unresolved
11 5 38227 Greater unresolved
11 7 44602 Greater unresolved
11 9 50174 Greater unresolved
11 11 55186 Greater unresolved
11 13 59779 Greater unresolved
11 15 64043 Greater unresolved
11 17 68041 Greater unresolved
11 19 71817 Greater unresolved
11 21 75404 Greater unresolved
11 23 78828 Greater unresolved
11 25 82109 Greater unresolved
11 27 85264 Greater unresolved
11 29 88306 Greater unresolved
11 31 91247 Greater unresolved
11 33 94096 Greater unresolved
11 35 96861 Greater unresolved
11 37 99550 Greater unresolved
11 39 102168 Greater unresolved
11 41 104720 Greater unresolved
11 43 107212 Greater unresolved
11 45 109647 Greater unresolved
11 47 112029 Greater unresolved
11 49 114362 Greater unresolved
11 51 116647 Greater unresolved
```

## Next
Do not repeat the same variance sweep as a new scientific result. Seek a stronger necessary moment/norm inequality (e.g. discrete coefficient-norm constraints coupled to the row sum) or independent review of the inherited arithmetic and polarization premises. An unresolved comparison does not imply feasible original root. The rounded relaxation is not adjudicated; ICU/solver exact reader and VIPR gates remain unchanged. General genus-130 Jacobian realization remains open. No solver or actual target dispatch.

## Run report
GPT-6.2, version unknown, thinking unknown, run hash rh1-ff81d94ea8f923bf; provider session ID and concurrency cap not exposed, no override/delegation; peak one coordinator, one hosted replay job at a time (two sequential jobs); no independent reviewer, no aggregate CI. Both drafts remain open; no merge requested.

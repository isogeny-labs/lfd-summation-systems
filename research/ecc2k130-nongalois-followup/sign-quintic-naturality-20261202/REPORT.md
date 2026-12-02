# Full eleven-column quintic pullback naturality
Lead LFD-ECC2K130-NONGALOIS-COVER only. #266 follows merged #261; source main c295f274f707173f202d625b4d53d2de0617c8c1. #176 and #178 merged; previous writer explicitly released. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs, session-logs, research, lead and new evidence AGENTS returned 404. Exact lead KB PR search empty; no live lead-atlas interface exposed. Workspace #260 draft. No other open quintic PR found before tracking.

## Exact written verification
Use frozen modified quintic and notation of #261. In the formal patch s=x/y, t=xy+1, q=t+(t+1)u+(t+1)u^3+u^4+u^4H. The destination weights are (0,1,2,3,4,6,7,8,9,10) with offsets (0,1,2,4,7,11,17,24,32,41). The q basis exponents are -1,1,...,9. For the low weights needed by q, s^e t reduces as follows: e=-1 gives s^-1 exactly modulo the affine ring because s^-1 t=y²+y/x; e=1 gives s since st=x²+s. For e=2 subtract y then x from s²t to obtain s² modulo s³. For e=3 subtract x and the constant to obtain s^-1 modulo s³. For e=4,...,9 the reduced series modulo s³ are s^-1+s, s², s, s², 0, 0. These follow from s²x=1+s+O(s^6) and t=s^-5((s²x)^2+s^5). Add the constant-coefficient u terms and u^4H term; the base column is 1.

Using 0-based column indices, P[0]=1 and P[i+1]=2^(41+i) XOR low[i] for i=0,...,9, where low=(81,100,200,413,33,40,20,40,0,0) in hexadecimal. Distinct high pivots plus the base column prove rank 11. Comparing with the unchanged #255 receipt (blob cab82ed9c88f8772b73b314722903182c988e961) gives the following hand-derived full panel. Each row reports the common high bit indices (if any) and low hexadecimal word of F_Y P[j] and P F_D[j].

| j | high bit indices | low hex |
|---|---|---|
|0|none|1|
|1|41,45,47,49|93|
|2|43|200|
|3|45,47,49|13|
|4|41,45|b3|
|5|41,43,45,47|292|
|6|45|32|
|7|43,47|221|
|8|45,49|33|
|9|47|21|
|10|49|1|

For example j=5 uses FD[5]=aa, so P[1]+P[3]+P[5]+P[7]; its low word is 81 XOR 200 XOR 33 XOR 20 =292. The other path uses FY[45], FY[0], FY[1], FY[4], FY[5] with low 43 XOR 1 XOR 4 XOR 94 XOR 240=292. All eleven identities agree by written arithmetic, extending the two checked in #261. This is a coordinator check, not independent-agent review. It confirms compatibility of the frozen matrices with the claimed geometric pullback, not a proof of every geometry hypothesis or a new target obstruction.

## Reproducible regression
Frozen receipt source: #255, Git blob cab82ed9c88f8772b73b314722903182c988e961. Original #246 source df4bae4f5b0f2193b60568f23c9351e4f419eb71, SHA256 1540a343481bbc02b3927f8079385b31b04002c677c0d0705bc2bcd6d8f10aa8; unchanged. New standalone Rust recomputes P from Laurent reductions, compares explicit written columns, checks rank and every naturality identity against copied frozen receipt matrices. Matched negative controls flip the E output bit of each FD column separately (necessarily exactly one failed identity because P[0]=1); deleting the last P column reduces rank to 10. No random seeds, exhaustive eleven-column panel. Commands:
```
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test research/ecc2k130-nongalois-followup/sign-quintic-naturality-20261202/controls.rs -o /tmp/quintic-naturality
timeout 90s /tmp/quintic-naturality --nocapture --test-threads=1
```
Local rustc/cargo absent; git ls-remote failed DNS resolution (github.com); connected GitHub used for publication. New Rust source uncompiled/unexecuted at publication. Existing pinned CI step added, not yet certified. No paid compute.

## Run report and disposition
GPT-6.2 family; exact serving build and thinking effort unknown, no controls exposed; concurrency cap unknown, no delegation interface, peak 1 coordinator. No fresh Rust execution, timing, or independent reviewer. Written rank and 11/11 naturality checks, conditional on source geometry; evidence standing proposal pending pinned replay and review. Preserve #84/#159, #176 slack 2(131-gD), #255 nonsplit rational-primary interpretation and two negative Phi5 controls. Next recover execution receipt, then qualify a distinct primitive-positive geometric fixture; full S131 Weil realization, target action, evaluatable map, relation yield and complete transfer cost remain open. Bounded writer released after publication.

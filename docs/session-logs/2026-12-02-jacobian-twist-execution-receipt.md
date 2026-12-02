# LFD-ECC2K130-JACOBIAN — bounded twist-frame execution receipt

2026-12-02 UTC. Executed small-dimensional control only; independent geometric review remains open. No genus-130 verdict.

## What was done

Recovered GitHub Actions run 46826007140, Python self-tests job 143271263710, step 15, from https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46826007140/job/143271263710 . All three jobs (Lean build and axiom audit, Python self-tests, check) report completed/success. Split projector step 14 and bounded twist-frame step 15 succeeded. Source #238 head e1556b15ae86fdf6bab5c4e3c3920447a72ca41a, blob 27b9932733757a274b8eba17378c9bce696351ca, source SHA256 0812ce269910a98f7780ea9baccb95b6fff698ad7201894bc36e3345c2e7d3ef; runner source hash 0812ce269910a98f7780ea9baccb95b6fff698ad7201894bc36e3345c2e7d3ef, comparison MATCH. Reconstructed ASCII stdout by removing the GitHub timestamp prefix from each line from basis_columns through first PASS inclusive and restoring one LF per line. 284 lines, 11794 bytes, SHA256 7491e67458758728655b5f59d690c347c1c18841028711ded6bf6fd5d2a2b71f; runner hash 7491e67458758728655b5f59d690c347c1c18841028711ded6bf6fd5d2a2b71f, comparison MATCH. SHA-256 bookkeeping implementation self-tested against standard abc vector. Original log is the authority if mismatch. Do not infer runtime timings from timestamps.

Compiler rustc 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), x86_64-unknown-linux-gnu, LLVM 19.1.7. Commands from pinned CI: rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes "$src" -o "$RUNNER_TEMP/jacobian-twist-replay"; timeout 120s "$RUNNER_TEMP/jacobian-twist-replay" > "$RUNNER_TEMP/jacobian-twist-replay.log" 2>&1. twist_exit=0. Field inversion/irreducibility, 116 training points, 508 verification points, multiplication-by-three permutation, projector rank/idempotence, five basis columns, six frame pairs, binary normalization, M^3=I, rank(M+I)=4, rank commutator=16 all passed by source assertions and exit marker. 271 x 55 = 14905 pairs; 149050 scalar cross differences, zero failures; same-grid altered-matrix control 59215 nonzero differences. All rejection ledgers preserved below. No new scientific computation or timing experiment launched.

## Actual matrix and written review

C and M=C^t are printed below. For column coefficient vector x, the fixed equation (M+I)x=0 implies x2=x3=x5=0, x1=x4 (one-based indices), giving fixed vector (1,0,0,1,0)^t. Together with the executed order-three identity and F2 irreducibility of t^2+t+1, this proves the recorded characteristic polynomial (t+1)(t^2+t+1)^2 and centralizer dimension 1^2+2*2^2=9. This is a same-coordinator algebraic cross-check, not independent review. Geometric identification and global pole-bound proof remain conditional on archived line-bundle identities; finite projective cross differences alone do not establish a genus-130 theta divisor.

## Next bounded gate

For the recorded coefficient action convention T=M sigma, choose F8=F2[theta]/(theta^3+theta^2+1), irreducible by no binary root. theta^4=theta^2+theta+1, hence theta,theta^2,theta^4 are a normal basis. For binary v, D(v)=theta v+theta^2 Mv+theta^4 M^2v satisfies M sigma D(v)=D(v) by M^3=I. Coefficient comparison in the normal basis proves injectivity and that every fixed vector is of this form. This is a written linear-algebra consequence, not an executed rational-section or geometric descent certificate. The next Rust gate must consume the exact logged M and basis, verify semilinear invariance, rank five over F8, enumerate all 32 fixed vectors and reject the inverse-convention mismatch on a nonfixed vector; separately verify that the geometric cocycle uses M sigma rather than M inverse sigma before claiming descent. No claim about actual theta-divisor singularities or genus 130.

## Run report

Main preflight ac53cb255e1a0165375e87bd698adb9029642331; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, canonical acaeb99e68f2c4e87ebbbd6eecaba857206a4a72, ACTIVE 1fabb7c768f099ba31622d907dfe4aaa3039930c, goal_brief read; docs/AGENTS and docs/session-logs/AGENTS 404. #165/#168/#173/#238 merged; #238 release recorded; same-lead open search empty at preflight. Tracking draft #245 head 9536475ff445d5a7203e7c858c633141ad700f21 checked immediately before write. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0, index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae no matching entry, knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b; workspace/knowledge PR search checked, dedicated research-KB/atlas tools not exposed. No novelty claim. Local git DNS failure, rustc/cargo/gh unavailable; existing remote CI used for evidence, no paid compute newly launched. GPT-6.2; exact effort/cap not exposed; no delegation control, peak one coordinator. Independent reviewer not available. Deterministic run, no random seeds. Prior scoped closures/retractions unchanged.

## Open threads / workspace index handoff

RES-ecc2k130-jacobian-twist-frame-replay-20261202: exact executed small-dimensional verification, standing measured-unverified pending independent review, source #238 and CI run 46826007140, receipt this file, no claim about general Jacobian existence. Central index integration pending via workspace workflow. Keep draft; writer releases after publication. Next: exact F8 fixed-space verification and geometric cocycle convention check.

## Complete reconstructed stdout (LF terminated)

```text
basis_columns=[0, 3, 8, 9, 10] basis_rows=[[1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1], [1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0]]
frame 1 Y=4 X=2 p=[69, 53, 87, 116, 107] q=[43, 47, 123, 33, 20]
frame 2 Y=4 X=3 p=[66, 15, 113, 102, 22] q=[17, 93, 114, 59, 107]
frame 3 Y=4 X=4 p=[5, 36, 74, 122, 42] q=[55, 58, 91, 20, 114]
frame 4 Y=5 X=2 p=[66, 15, 51, 102, 25] q=[17, 93, 99, 59, 54]
frame 5 Y=5 X=3 p=[69, 53, 18, 116, 94] q=[43, 47, 80, 33, 59]
frame_ledger=YYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYPPAAADDDDDDDDPDDDDDDDDDDDDPDDDDDDDDDDDDDDDDDPDDDPDDDDDDDDPDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDPDDDDDDDDDDDDDDDDDDDDDDDDDDPPAA
frame 6 Y=5 X=4 p=[2, 30, 110, 104, 73] q=[6, 90, 8, 117, 24]
sixth_ledger=YYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYPPDDDDDDDDDDDPDDDDDDDDDDDDPDDDDDDDDDDDDDDDDDPDDDPDDDDDDDDPDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDPDDDDDDDDDDDDDDDDDDDDDDDDDDPPDDA
C=[[1, 1, 0, 0, 0], [1, 0, 0, 0, 0], [0, 1, 1, 1, 1], [0, 1, 0, 1, 0], [0, 1, 1, 0, 0]] M=[[1, 1, 0, 0, 0], [1, 0, 1, 1, 1], [0, 0, 1, 0, 1], [0, 0, 1, 1, 0], [0, 0, 1, 0, 0]]
fixed_dim=1 centralizer_dim=9 charpoly=(t+1)(t^2+t+1)^2
grid Y=2 accepted=55 rejected=4
grid Y=3 accepted=55 rejected=4
grid Y=4 accepted=55 rejected=5
grid Y=5 accepted=55 rejected=5
grid Y=6 accepted=55 rejected=3
grid Y=7 accepted=55 rejected=3
grid Y=8 accepted=55 rejected=3
grid Y=9 accepted=55 rejected=3
grid Y=10 accepted=55 rejected=2
grid Y=11 accepted=55 rejected=2
grid Y=12 accepted=55 rejected=2
grid Y=13 accepted=55 rejected=2
grid Y=14 accepted=55 rejected=2
grid Y=15 accepted=55 rejected=2
grid Y=16 accepted=55 rejected=3
grid Y=17 accepted=55 rejected=3
grid Y=18 accepted=55 rejected=2
grid Y=19 accepted=55 rejected=2
grid Y=20 accepted=55 rejected=4
grid Y=21 accepted=55 rejected=4
grid Y=22 accepted=55 rejected=2
grid Y=23 accepted=55 rejected=2
grid Y=24 accepted=55 rejected=3
grid Y=25 accepted=55 rejected=3
grid Y=26 accepted=55 rejected=2
grid Y=27 accepted=55 rejected=2
grid Y=28 accepted=55 rejected=2
grid Y=29 accepted=55 rejected=2
grid Y=30 accepted=55 rejected=3
grid Y=31 accepted=55 rejected=3
grid Y=32 accepted=55 rejected=2
grid Y=33 accepted=55 rejected=2
grid Y=34 accepted=55 rejected=3
grid Y=35 accepted=55 rejected=3
grid Y=36 accepted=55 rejected=2
grid Y=37 accepted=55 rejected=2
grid Y=38 accepted=55 rejected=2
grid Y=39 accepted=55 rejected=2
grid Y=40 accepted=55 rejected=2
grid Y=41 accepted=55 rejected=2
grid Y=42 accepted=55 rejected=2
grid Y=43 accepted=55 rejected=2
grid Y=44 accepted=55 rejected=2
grid Y=45 accepted=55 rejected=2
grid Y=46 accepted=55 rejected=2
grid Y=47 accepted=55 rejected=2
grid Y=48 accepted=55 rejected=3
grid Y=49 accepted=55 rejected=3
grid Y=50 accepted=55 rejected=2
grid Y=51 accepted=55 rejected=2
grid Y=52 accepted=55 rejected=3
grid Y=53 accepted=55 rejected=3
grid Y=54 accepted=55 rejected=2
grid Y=55 accepted=55 rejected=2
grid Y=56 accepted=55 rejected=3
grid Y=57 accepted=55 rejected=3
grid Y=58 accepted=55 rejected=2
grid Y=59 accepted=55 rejected=2
grid Y=60 accepted=55 rejected=2
grid Y=61 accepted=55 rejected=2
grid Y=62 accepted=55 rejected=3
grid Y=63 accepted=55 rejected=3
grid Y=64 accepted=55 rejected=2
grid Y=65 accepted=55 rejected=2
grid Y=66 accepted=55 rejected=2
grid Y=67 accepted=55 rejected=2
grid Y=68 accepted=55 rejected=2
grid Y=69 accepted=55 rejected=2
grid Y=70 accepted=55 rejected=2
grid Y=71 accepted=55 rejected=2
grid Y=72 accepted=55 rejected=2
grid Y=73 accepted=55 rejected=2
grid Y=74 accepted=55 rejected=2
grid Y=75 accepted=55 rejected=2
grid Y=76 accepted=55 rejected=2
grid Y=77 accepted=55 rejected=2
grid Y=78 accepted=55 rejected=2
grid Y=79 accepted=55 rejected=2
grid Y=80 accepted=55 rejected=2
grid Y=81 accepted=55 rejected=3
grid Y=82 accepted=55 rejected=2
grid Y=83 accepted=55 rejected=2
grid Y=84 accepted=55 rejected=2
grid Y=85 accepted=55 rejected=2
grid Y=86 accepted=55 rejected=2
grid Y=87 accepted=55 rejected=2
grid Y=88 accepted=55 rejected=4
grid Y=89 accepted=55 rejected=4
grid Y=90 accepted=55 rejected=2
grid Y=91 accepted=55 rejected=2
grid Y=92 accepted=55 rejected=2
grid Y=93 accepted=55 rejected=2
grid Y=94 accepted=55 rejected=2
grid Y=95 accepted=55 rejected=2
grid Y=96 accepted=55 rejected=2
grid Y=97 accepted=55 rejected=2
grid Y=98 accepted=55 rejected=2
grid Y=99 accepted=55 rejected=2
grid Y=100 accepted=55 rejected=3
grid Y=101 accepted=55 rejected=3
grid Y=102 accepted=55 rejected=2
grid Y=103 accepted=55 rejected=2
grid Y=104 accepted=55 rejected=2
grid Y=105 accepted=55 rejected=2
grid Y=106 accepted=55 rejected=2
grid Y=107 accepted=55 rejected=2
grid Y=108 accepted=55 rejected=2
grid Y=109 accepted=55 rejected=2
grid Y=110 accepted=55 rejected=3
grid Y=111 accepted=55 rejected=3
grid Y=112 accepted=55 rejected=2
grid Y=113 accepted=55 rejected=2
grid Y=114 accepted=55 rejected=2
grid Y=115 accepted=55 rejected=2
grid Y=116 accepted=55 rejected=2
grid Y=117 accepted=55 rejected=2
grid Y=118 accepted=55 rejected=2
grid Y=119 accepted=55 rejected=2
grid Y=120 accepted=55 rejected=2
grid Y=121 accepted=55 rejected=2
grid Y=122 accepted=55 rejected=3
grid Y=123 accepted=55 rejected=3
grid Y=124 accepted=55 rejected=3
grid Y=125 accepted=55 rejected=3
grid Y=126 accepted=55 rejected=4
grid Y=127 accepted=55 rejected=4
grid Y=128 accepted=55 rejected=2
grid Y=129 accepted=55 rejected=2
grid Y=130 accepted=55 rejected=2
grid Y=131 accepted=55 rejected=2
grid Y=132 accepted=55 rejected=2
grid Y=133 accepted=55 rejected=2
grid Y=134 accepted=55 rejected=2
grid Y=135 accepted=55 rejected=2
grid Y=136 accepted=55 rejected=3
grid Y=137 accepted=55 rejected=3
grid Y=138 accepted=55 rejected=2
grid Y=139 accepted=55 rejected=3
grid Y=140 accepted=55 rejected=3
grid Y=141 accepted=55 rejected=3
grid Y=142 accepted=55 rejected=3
grid Y=143 accepted=55 rejected=3
grid Y=144 accepted=55 rejected=2
grid Y=145 accepted=55 rejected=2
grid Y=146 accepted=55 rejected=2
grid Y=147 accepted=55 rejected=2
grid Y=148 accepted=55 rejected=2
grid Y=149 accepted=55 rejected=2
grid Y=150 accepted=55 rejected=2
grid Y=151 accepted=55 rejected=2
grid Y=152 accepted=55 rejected=2
grid Y=153 accepted=55 rejected=2
grid Y=154 accepted=55 rejected=2
grid Y=155 accepted=55 rejected=2
grid Y=156 accepted=55 rejected=2
grid Y=157 accepted=55 rejected=2
grid Y=158 accepted=55 rejected=3
grid Y=159 accepted=55 rejected=2
grid Y=160 accepted=55 rejected=3
grid Y=161 accepted=55 rejected=3
grid Y=162 accepted=55 rejected=2
grid Y=163 accepted=55 rejected=2
grid Y=164 accepted=55 rejected=2
grid Y=165 accepted=55 rejected=2
grid Y=166 accepted=55 rejected=3
grid Y=167 accepted=55 rejected=3
grid Y=168 accepted=55 rejected=3
grid Y=169 accepted=55 rejected=3
grid Y=170 accepted=55 rejected=2
grid Y=171 accepted=55 rejected=2
grid Y=172 accepted=55 rejected=2
grid Y=173 accepted=55 rejected=2
grid Y=174 accepted=55 rejected=3
grid Y=175 accepted=55 rejected=3
grid Y=176 accepted=55 rejected=5
grid Y=177 accepted=55 rejected=5
grid Y=178 accepted=55 rejected=3
grid Y=179 accepted=55 rejected=3
grid Y=180 accepted=55 rejected=2
grid Y=181 accepted=55 rejected=2
grid Y=182 accepted=55 rejected=2
grid Y=183 accepted=55 rejected=2
grid Y=184 accepted=55 rejected=2
grid Y=185 accepted=55 rejected=2
grid Y=186 accepted=55 rejected=2
grid Y=187 accepted=55 rejected=2
grid Y=188 accepted=55 rejected=2
grid Y=189 accepted=55 rejected=2
grid Y=190 accepted=55 rejected=2
grid Y=191 accepted=55 rejected=2
grid Y=192 accepted=55 rejected=3
grid Y=193 accepted=55 rejected=3
grid Y=194 accepted=55 rejected=4
grid Y=195 accepted=55 rejected=4
grid Y=196 accepted=55 rejected=2
grid Y=197 accepted=55 rejected=2
grid Y=198 accepted=55 rejected=2
grid Y=199 accepted=55 rejected=2
grid Y=200 accepted=55 rejected=3
grid Y=201 accepted=55 rejected=3
grid Y=202 accepted=55 rejected=2
grid Y=203 accepted=55 rejected=2
grid Y=204 accepted=55 rejected=2
grid Y=205 accepted=55 rejected=2
grid Y=206 accepted=55 rejected=2
grid Y=207 accepted=55 rejected=2
grid Y=208 accepted=55 rejected=3
grid Y=209 accepted=55 rejected=3
grid Y=210 accepted=55 rejected=2
grid Y=211 accepted=55 rejected=2
grid Y=212 accepted=55 rejected=2
grid Y=213 accepted=55 rejected=2
grid Y=214 accepted=55 rejected=2
grid Y=215 accepted=55 rejected=2
grid Y=216 accepted=55 rejected=2
grid Y=217 accepted=55 rejected=2
grid Y=218 accepted=55 rejected=2
grid Y=219 accepted=55 rejected=2
grid Y=220 accepted=55 rejected=2
grid Y=221 accepted=55 rejected=2
grid Y=222 accepted=55 rejected=2
grid Y=223 accepted=55 rejected=2
grid Y=224 accepted=55 rejected=2
grid Y=225 accepted=55 rejected=2
grid Y=226 accepted=55 rejected=2
grid Y=227 accepted=55 rejected=2
grid Y=228 accepted=55 rejected=2
grid Y=229 accepted=55 rejected=2
grid Y=230 accepted=55 rejected=4
grid Y=231 accepted=55 rejected=4
grid Y=232 accepted=55 rejected=4
grid Y=233 accepted=55 rejected=4
grid Y=234 accepted=55 rejected=4
grid Y=235 accepted=55 rejected=4
grid Y=236 accepted=55 rejected=3
grid Y=237 accepted=55 rejected=3
grid Y=238 accepted=55 rejected=2
grid Y=239 accepted=55 rejected=2
grid Y=240 accepted=55 rejected=2
grid Y=241 accepted=55 rejected=2
grid Y=242 accepted=55 rejected=2
grid Y=243 accepted=55 rejected=2
grid Y=244 accepted=55 rejected=2
grid Y=245 accepted=55 rejected=2
grid Y=246 accepted=55 rejected=2
grid Y=247 accepted=55 rejected=2
grid Y=248 accepted=55 rejected=3
grid Y=249 accepted=55 rejected=3
grid Y=250 accepted=55 rejected=2
grid Y=251 accepted=55 rejected=2
grid Y=252 accepted=55 rejected=2
grid Y=253 accepted=55 rejected=2
grid Y=254 accepted=55 rejected=2
grid Y=255 accepted=55 rejected=2
grid Y=256 accepted=55 rejected=3
grid Y=257 accepted=55 rejected=3
grid Y=258 accepted=55 rejected=2
grid Y=259 accepted=55 rejected=2
grid Y=260 accepted=55 rejected=3
grid Y=261 accepted=55 rejected=3
grid Y=262 accepted=55 rejected=2
grid Y=263 accepted=55 rejected=2
grid Y=264 accepted=55 rejected=2
grid Y=265 accepted=55 rejected=2
grid Y=266 accepted=55 rejected=3
grid Y=267 accepted=55 rejected=3
grid Y=268 accepted=55 rejected=2
grid Y=269 accepted=55 rejected=2
grid Y=270 accepted=55 rejected=2
grid Y=271 accepted=55 rejected=2
grid Y=272 accepted=55 rejected=2
grid_y=271 pairs=14905 scalar_identities=149050 failures=0 altered_matrix_failures=59215
PASS: bounded twist-frame replay (not a Jacobian verdict)
```

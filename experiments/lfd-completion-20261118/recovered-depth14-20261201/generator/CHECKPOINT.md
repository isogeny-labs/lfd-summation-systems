# LFD-DEPTH14-INPUT-CERTIFICATE — exact generator-cone rank and hybrid replay candidate

2026-12-01. Scope p=65537 and p=163841, k=14, D=6 only. GPT-6.2 product identity; exact serving build, thinking setting and run hash unavailable. Status: new written rank proof; local uncompiled Rust candidate; neither original certificate completed. No paid compute, new workflows or remote edits.

## Source and ownership reconciliation

Current default branch snapshot `f1e92db5cac58765cf688dbe9ebbd38111a3e4a7` (latest commit search, merge #161). Root AGENTS blob `16dce767a08cc83c1157f1f9f2465051ba118615`, CLAUDE `1f4bf62001e214f4724c2d87df2058e98f4c2685`, ACTIVE `55c1d6be15ec206c42a29c3b025c82c06b8966f2`; parent/scoped AGENTS paths returned 404. The lane is still unchecked. PR #158 was merged 2026-12-01 01:38:18 UTC; #35 was merged 2026-11-19 17:32:53 UTC; open depth14 PR search and branch-name search returned empty. The current rank sandwich note `dbb6a82c022dca578bbb415f4c7898d2b9e0ba94` and completion README `8a13b1f738976627a5c9fc118e9de1ea057a492c` retain capped-prefix and custody limitations. Search for a generator cone nonvanishing result returned empty, not evidence of novelty. Reconciled the previous local orbit checkpoint, its four available files pass its manifest; its two frozen input files were missing from the mounted set and have been recovered verbatim here from the pinned GitHub blobs. No historical basis or proof archive bytes recovered.

Workspace AGENTS `3b25afb19de9e68ba40ad16b9ccd93595f1e91d0` and `docs/results/index.json` `418a8fe17f13640d3d12c931894d37ce306b51b5` read, no depth14 index match. Dedicated KB/atlas and Conductor/lease endpoints not exposed; a guessed atlas file path returned 404, and connector search across workspace/knowledge had no exact lead-ID hits. This does not prove no duplicate active local process. Unable to acquire or independently verify the repository lease; git remote DNS fails and no local Rust toolchain located. No repository worktree edits, draft successor PR, merge, remote index mutation or admitted experiment; this directory is isolated local preparation and its handoff is not a write-back. Tracking-first draft and lease required before repository edits.

## Exact identity binding

Completion requirements blob `54c43bed76dd00a1d49d2c35ae0073d1a9d60438` retains both false flags. Required ordered original basis hashes:

| p | plus | minus |
|---|---|---|
| 65537 | eeac52ef422214ffe21d411fa9b6da488de2b63e20871875dbd94e81cb3d8c38 | a58c6c7d982c6f3e1144d8a79223e23aeba34bd965f940ffe8a9182defd0fb24 |
| 163841 | e0c4afd72517d56c3b0f78369ce9aaee4a7872b087cdaf383b4c682e5676c170 | 44a89923b4cee5ef2a831892a83a24f0df98a325fbcbafbc70ec0bb77efde905 |

Identity JSON blobs `18c5d26e9c8dc5046d70235ca4f722ac43fe1a97`, `c71f73df52ccfeb0c3df1adde933dffcbcb84ce2` match those ordered hashes. Actual recovered text inputs independently hashed: SHA256 `a878bcd04861493e4798275f0d69454c1870c4c0d813135b1e9f943675f006bb` and `a11b35b4252ad5ac43af547beec8cb825d91847f7e81ed23dbf95a02d4b6d3fd`, Git blob hashes `c79d3976aa836ccece58c594203937ff5ef7ef92` and `adef3d639b3c5c44ca42fa4ec2d1115c2259c474`. These authenticate the initial generators only. Historical containing-space receipts fetched at blobs `e83e0a11d53bd6cb07f255a77aeffb8f40259977`, `39677ef8f36af460c6fef3b37d9c3cfc3fb0daf5`; the rank-sandwich note records the rank 448922 and sector ranks 224688 and 224234 with their basis bindings. No new authentication of original canonical basis bytes, historical execution or lift. No prior cap or negative result changes status.

## New written proof: all degree-four multipliers are independent, not just carry-free pivots

Let N=2^14, and R=F_p[X,Y]/(X^N-1,Y^N-1). The chain variables are x_j=X^(2^j), y_j=Y^(2^j). Their squarefree mask monomials are a basis of R; the number of set bits is chain degree. V6 is the minimal linear space containing the given normalized generator f, closed under admissible degree-bounded variable multiplications. Both original f are of degree two and swap invariant.

At the frozen curve parameters a and b=0 (curve y^2=x^3+a*x), target (t,v), the generator identity is

    f=(X*Y-a)^2-2*t*(X+Y)*(X*Y+a)+t^2*(X-Y)^2
     =(X*Y+a-t*(X+Y))^2-4*X*Y*(a+t^2).

The first expression reduces to the nine input coefficients with masks 0,1,2,16384,16385,16386,32768,32769,32770, namely a^2,-2at,t^2,-2at,-2t^2-2a,-2t,t^2,-2t,1 modulo p. Both input files have exactly this structure and coefficients. The second expression follows by expanding the square; subtracting 4XY(a+t^2) changes (XY+a)^2 to (XY-a)^2 and (X+Y)^2 to (X-Y)^2.

For both primes 2N divides p-1; the Nth roots of unity are nonzero squares, and X^N-1 and Y^N-1 split into distinct linear factors. The target t is nonsquare and v is nonzero, with v^2=t*(a+t^2). Thus a+t^2 is nonzero and nonsquare. For X,Y in the root grid, 4XY is a nonzero square, so 4XY(a+t^2) is nonsquare. The completed-square identity proves f is never zero on the grid. The quotient is a product of fields (CRT), so f is a unit in R. This is not a proof that f has a bounded-degree inverse or that 1 belongs to V6.

Written arithmetic controls, not historical receipt assumptions: at p=65537, (a,t,v)=(1,4271,11720), t^2 mod p=22155 and v^2=t(a+t^2)=58385 mod p. Jacobi reciprocity gives (4271/65537)=(1472/4271)=(23/4271)=-(16/23)=-1, since 1472=64*23 and 4271 mod 23=16. At p=163841, (a,t,v)=(3,73730,28291), t^2 mod p=32361 and v^2=t(a+t^2)=17396 mod p. Factor t=2*5*73*101. The symbols for 2 and 5 are +1; (73/p)=(29/73)=(15/29)=-1; (101/p)=(19/101)=(6/19)=+1. Thus t is nonsquare. The written proof uses the frozen primes; deterministic primality, coefficient identity and Euler-criterion checks are in the Rust test, not yet executed.

Let M4 be the subspace spanned by the squarefree masks of weight at most four. Every h*f with h a basis monomial of M4 is admissible in V6: starting at degree two, multiply the at most four chain variables one at a time; normalization never raises degree. Linearity gives f*M4 subset V6. Multiplication by the unit f is injective on R, hence on M4. In particular **every one of the 24158 admissible multiplier products is linearly independent**, despite collisions of their leading masks. This upgrades the preceding iteration's combinatorial multiplier count into an exact rank for this explicitly described subspace. The rank is sum_{j=0}^4 binom(28,j)=1+28+378+3276+20475=24158. The old generator-only carry-free cone established 17902 independent products, so this proof contributes 6256 additional independent vectors relative to that cone. It does not prove those 6256 are independent of the separately replayed historical prefix.

Swap of X,Y permutes the mask basis, with exactly sum_{j=0}^2 binom(14,j)=106 fixed masks (paired bits, even weight). Each remaining two-cycle contributes one plus and one minus eigenvector; fixed masks contribute plus only (p odd). Multiplication by symmetric f is equivariant and injective, so the exact sector ranks of f*M4 are (24158+106)/2=12132 and (24158-106)/2=12026. In either sector an explicit independent family consists of f*(h+swap(h)) or f*(h-swap(h)) for one representative of each two-cycle, and f*h for fixed masks in the plus sector. This rank proof requires no dense elimination, orbit scans or historical archive. It applies to the generator cone, not to arbitrary replayed rows (a row can be a zero divisor). For example over F17 with N=4, (1-X^2)*(1+X^2)=1-X^4=0 in the quotient; nonzero multipliers alone do not imply independence.

| measure | previous generator-only | new exact generator-only | recorded containing-space rank |
|---|---:|---:|---:|
| plus | 8997 | 12132 | 224688 |
| minus | 8905 | 12026 | 224234 |
| total | 17902 | 24158 | 448922 |

Remaining gap from this small subspace to the recorded containing rank is 424764. Historical coverage counts 302313 (p=65537 priority), 256042 and 256020 (pruned) are larger than this generator-only result; the new bound cannot be added to them without an independent intersection-rank proof. No full-span improvement or fresh replay count is claimed. The full input derivation obligation and exact old-basis or replacement-lift binding are unchanged.

## Hybrid pivot checker candidate

`hybrid_pivots.rs` wraps unchanged `orbit_pivots.rs`. Recomputes f and swap(f) leads and verifies symmetry once per replayed row. If both leading products are carry-free, their exact quotient leads follow from the predecessor lemma. If one leads strictly above the other, both projections retain that term with the corresponding signed coefficient. If their leads agree, modular sum/difference decides whether the leading term survives. Any cancellation not proved to be full cancellation falls back to exact orbit projection. If both f and h are swap invariant, the minus projection is exactly zero; when the ordinary product is carry-free the plus lead is known without scanning. Otherwise exact fallback retains wrap, overlap and lower-degree survivors. This conservative hybrid does not claim to dominate the previous broader sufficient predicate; its aim is simpler proof and exact equality with the orbit checker. It is not a proof replayer or closure checker itself.

Four new deterministic test functions cover original generator identities, complete matched generator panels of 24158 multipliers per prime, exhaustive toy two-term inputs, and the zero-divisor control/rank formula. Existing six orbit tests include an independent rewrite oracle. No random seeds are needed. No tests executed, no timing, no fallback counts, no speedup claims. Candidate is not admitted or qualified. Intended command on an admitted local machine: record `rustc --version --verbose`, `sha256sum -c SHA256SUMS`, then `rustc --edition=2021 --test hybrid_pivots.rs -o /tmp/depth14_hybrid_tests && /tmp/depth14_hybrid_tests --nocapture --test-threads=1`. Record pinned toolchain output and run logs; separately time isolated matched methods only after correctness passes. The source's full generator panel is bounded at 2*24158 multipliers, no full grid materialization.

## Exact next iteration / disposition

Keep active. On the authorized local host, acquire/verify the existing lease and ensure no active writer, create tracking-first focused draft successor to #158, obtain the proof archives and canonical basis bytes (or a distinct admitted fresh prefix). Run the bundled deterministic tests, then compare ordinary, sufficient-sector, exact-orbit and hybrid checks on identical authenticated replayed row streams. Measure actual unique pivot counts and work, retain censoring, and use the new exact generator-only sector ranks as independent sanity bounds on the generator products (not additive to leading coverage). If using a rank certificate rather than explicit derivations, authenticate the containing-space proof and full basis bytes; if replacement, derive and certify replacement and rerun/bind both lifts. Preserve original limits, no paid compute. Both `complete` flags stay false. No independent reviewer or new machine proof. Workspace handoff is local only.

# LFD-ECC2K130-JACOBIAN — exact spectral rejection of the first V2 balanced witness

2026-12-24 UTC. Written certificate, conditional on the inherited original-E Gram formulation; not a new branch exclusion, not a rejection of the full histogram or a Jacobian nonexistence theorem.

## Custody and scope

Live main b071f987cd338c90c9c701252dc6d975cdb9532a, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. Existing draft #709 at cfb72f9c0606e47cf61947b25d748357babf7e54; ACTIVE-only claim 1e123a6ad73df26b1c934900fe173811dc7b6c12. #165/#168/#173 merged, #700 open non-draft and untouched; no newer compatible lead draft found. Root AGENTS main/branch blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. Workspace #876 preflight 5ea60feda1e4bece83312a2a9a4ab511c5475501, authoritative record 248309d43a0bc3737d8177b8ce4c2d1e59b3c5ee. Workspace main AGENTS b6c3e611285b02750635466817c989b3937bc8ac; results scopes returned 404. Dedicated research-KB/atlas interfaces not exposed, knowledge exact lead search empty, workspace historical atlas substitute hist_transfers.md.txt blob 56e22c541b49013eb03a2c37a69ea3046834140b row 19 stale relative to live draft. Fresh public Jacobian-isogeny obstruction search yielded genus-two classification and hyperelliptic restrictions, no applicable general theorem identified. Local git ls-remote failed DNS exit 128; rustc absent on PATH. Connected isolated branch used.

Inputs: [V2 terminal receipt](2026-12-24-jacobian-balanced-first-v2-terminal.md) a9f34dc58ea16d6de0b7342faa4e3ab395cdc095, [V2 Rust](2026-12-23-jacobian-balanced-first-v2.rs) ec5fa218734a02a6fc7af8ae726b461092524a30, [joint trace gate](2026-12-20-jacobian-joint-energy-trace-obstruction.md) re-read. Live artifact metadata for 17750886978 matches previously accepted digest 2f8a483cf77c2381730e652976eaea79cd5608977e9306f5c3aff80594ff4775; not redownloaded. No new execution or treatment change.

## Exact certificate, no numerical trig evaluation

For the frozen first normalized signed support r=(53,82,94,95,97,116,118) modulo 131, use representatives j in [1,65]. Thus B_53=+1 and B_j=-1 for j in (49,37,36,34,15,13), zero elsewhere. C=2A-B in the joint-energy convention, indexed by j (the V2 receipt uses y=j^2). Direct square reduction gives:

| C_j | j | corresponding y |
|---|---|---|
| +1 | 13,49 | 38,43 |
| -1 | 53,37,36,34,15 | 58,59,117,108,94 |
| +2 | 20,46,65,48 | 7,20,33,77 |
| -2 | 4,7,41,47 | 16,49,109,113 |

All indices are distinct; sum C=-3, E_A=39 and E_B=7. Set theta=2*pi/131. The inherited eigenvalue pair at l=1 is a+b,a-b where a=3+sum C_j cos(j theta), b=sqrt(7)*sum B_j sin(j theta). It suffices to reject one sign; no floating-point evaluation or root approximations needed.

Upper bound for a:
* C=+1 contributes at most 1, since cos(13 theta)<=1 and cos(49 theta)<=0.
* C=-1 contributes at most 1+3/2=5/2: -cos(53 theta)<=1; j=34,36,37 are between 131/4 and 131/3, so -cos(j theta)<=1/2; -cos(15 theta)<=0.
* C=+2 contributes at most 2(1-3/2)=-1: cos(20 theta)<=1, and j=46,48,65 lie between 131/3 and 131/2, so cos(j theta)<=-1/2.
* C=-2 contributes at most 1: j=4,7 lie below 131/12, giving cos(j theta)>=sqrt(3)/2>3/4; cos(41 theta),cos(47 theta)>=-1. Hence -2 times the sum is <=1.
Therefore a<=3+1+5/2-1+1=13/2.

For b: sin(53 theta)<=1; j=13,15,49 lie between 131/12 and 5*131/12, hence sin>=1/2. j=34,36,37 lie between 131/6 and 131/3, hence sin>=sqrt(3)/2>4/5 (3/4>16/25). Consequently sum B_j sin(j theta)<1-3/2-12/5=-29/10. Since sqrt(7)>5/2, b<-29/4. Combining, a+b<13/2-29/4=-3/4. Strictly negative; the pinned witness fails the necessary spectral positivity gate.

## Matched written controls and determinant scope

The index mapping uses j=46: 2116=16*131+20, j=65:4225=32*131+33, j=41:1681=12*131+109 and j=47:2209=16*131+113, with the other squares as tabulated. Sign reversal of all B interchanges the pair a+b,a-b and cannot rescue positivity. Simultaneous scaling of the full signed/real support by any nonzero residue (with C even and B odd when passing to representatives) permutes the 130 Fourier values, so the same completed witness's full scale orbit is rejected; this does not assume invariance of the collision/lattice predicate or reject other completions of the normalized support. A control with zero offdiagonal C,B yields a=3,b=0 (positive at this Fourier test but violates row sum); the test is not a blanket impossibility claim.

The scalar determinant-energy gate from the joint trace proof does not reject these energies: D=(18+39-49)/4=2; its AM-GM upper bound, conditional on positivity, (262/65)^65>2^130, while ell*131^7<2^114 using ell=146505763881528721<2^58 and 131<2^8. This is not a determinant measurement or a proof that the actual determinant passes. Once a negative Fourier value is proved, the positive-pair AM-GM argument is inapplicable to the actual witness. No full determinant, lattice, ideal, or geometry computation was done.

## Open threads / Run report

One completed coefficient tuple rejected (and its simultaneous scale orbit); no exhaustion of the first A or histogram, no new branch cut. 94 relaxed histograms, 426/585 conditional,159 unresolved,0 solver-certified unchanged. Next: add a separately versioned, exact certified spectral filter to first-A completion enumeration; continue past rejected witnesses under the same frozen input/caps, record all rejections/censors and never claim exhaustion from first-query success. Qualify Rust 1.85.1 under 512 MiB/90s, self-hosted only; retain original V2, input, labeled-lift, ICU/exact-reader/root/VIPR gates. No RNG. Same-coordinator hand checks of index table, exact quadrant inequalities, square-root rational comparisons, sign/scale controls and determinant-energy arithmetic; no new Rust build/test, solver, external independent review, actual ppav verdict, aggregate CI or dispatch. Model GPT-6.2, exact served build/effort/session/cap unknown, one coordinator, zero delegates; no effort override exposed; run hash not recomputed. Keep draft, no merge. General genus-130 realization open. Workspace authoritative record follow-up; official generator still pending.

# LFD-ECC2K130-JACOBIAN — exact unit and generator replay, independent representation

2026-12-03. Genus 130, fixed principal Deligne module. No Jacobian verdict. Written sign proof and independent-representation Rust implementation; compile/execution receipt pending at publication.

## What was done

Preflight: main AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, canonical main report 4ea28ba7ce42797f6d9fccb2bbfa39d31f739318 read. Main base 9b313d677011c002027ab7dc9acff8a330581976 as reported by live PR. #165/#168/#173 merged; #368 live open draft at 9976263d5c6a245754213c32f3097483a8b40a93, writer released. No competing same-lead draft identified by search. Scoped docs and docs/session-logs AGENTS returned 404. Read latest codifferent note (4d823e8cbe723461b14acdcd200924e55884f4af), explicit ppav document (16616e3bf70a845d61181a3d767974508a556741), original unit and constructor sources (9eecd45721f1e6acfeadff6c671c497d269700e3 and fa31f60ac18861703c82733c260043c218a03c09), exact JSON (8b81c7415eafe7dc98d05ba4b84bd616a13b5333). Tracking commit 9cdd9d51f86ae873e5ba872f4f040f605ef63ecf claimed the released bounded writer. Existing workspace #308 open draft, writer released. KB README d49407ff63d4738f83831757ce5f9ffc255be1a6 and knowledge ACTIVE 598bac7f7ee43f7a4ea88d7ad7ff8a97d03cd017 read; GitHub atlas search returned workspace recovery and older ACTIVE entries, not an independent current certificate. Live KB and lead-atlas services unavailable in this runtime; no exhaustive novelty claim.

## 1. Independent analytic sign proof (written, not a computation receipt)

The original form uses m_i=(-1+sqrt(7) cot(2*pi*i/131))/2. Reduce the angle modulo pi to (0,pi), where cot is strictly decreasing. Its sign changes at theta=atan(sqrt(7)). It suffices to prove

    50*pi/131 < 6/5 < theta < 61/50 < 51*pi/131.

The outer inequalities use 3.14<pi<22/7. At x=6/5, alternating Taylor bounds give sin(x) <= x-x^3/6+x^5/120 = 0.932736 < 0.933, and cos(x) >= 1-x^2/2+x^4/24-x^6/720 = 0.3622528 > 0.362. Since sqrt(7)>2.64, sqrt(7)cos(x)>0.95568>sin(x). At y=61/50, the rational alternating bounds give sin(y)>=y-y^3/6+y^5/120-y^7/5040>0.938 and cos(y)<=1-y^2/2+y^4/24<0.349. Since sqrt(7)<2.65, sqrt(7)cos(y)<0.92485<sin(y). All inequalities are rational comparisons, the sine/cosine terms decrease on these intervals and both angles lie in (0,pi/2).

Thus the first half of the indices has negative signs exactly 26 through 65. In the second half the angle numerator becomes 2i-131, odd, so the first negative occurs at 91 (numerator 51), and all 91 through 130 are negative. This recovers all 130 archived signs with only two endpoint enclosures; no approximate trigonometry or original 130-point Taylor routine needed. Multiplying by the archived circular unit gives positivity if its literal signature matches this sign vector.

## 2. Independent full coefficient representation and bound

New Rust source docs/session-logs/2026-12-03-jacobian-unit-generator-replay.rs, blob 6639d8d6215a8267e7241ad371863ef6a51afc66, commit c60911087521dea7b6abf55229b3902436ca47dc. Rather than reducing modulo Phi_917 at every multiplication, retain the unreduced product in Z[T]/(T^917-1). Each eta factor is a nonnegative sum of a monomials. There are 69*3=207 factors and a<=257; the sum of nonnegative coefficients is <=257^207<2^1863. For a step d=-2h mod 917, the convolution before its monomial shift is Y_k=sum_{j=0}^{a-1} X_(k-jd). Then

    Y_(k+d) = Y_k - X_(k-(a-1)d) + X_(k+d).

As d is coprime to 917, visiting k in steps d gives all coefficients in linear time per factor. The final shift is (a-1)h. Each factor includes a cyclic-return check. Fixed 2048-bit two's-complement addition/subtraction is exact because all true intermediate coefficient magnitudes (including final signed reductions) are bounded by 2^1863. Reduce only at the end by T=zeta_7^3*zeta_131^75 and the two prime cyclotomic sums. Each original coefficient contributes at most once, with sign, to each final basis entry; partial sums satisfy the same bound. Verify coefficient rows 1,2,4 equal and 3,5 zero, then all 260 signed integer coefficients against the exact decimal JSON literals. Verify the chosen signatures by integer residues; sign-flipped unit and each one-increment coefficient are matched negative controls. The proof of the bound and algorithm is written; the comparisons are specified by source, NOT yet observed in an execution.

## 3. Independent local generator verification

Use the archived normalized numerator v directly, not the original characteristic-polynomial projector algorithm. For each p in {263,ell}, check 260 entries each of Fv=s_p v and Vv=s_p v by cyclic shifts and the quadratic relation alpha^2=-alpha-2. Check scalar roots and CRT reduction, v_0=1 and all entries in [0,a). At 263 check alpha v=139v, which selects the intended split coordinate line. At ell check conjugate(v)=v: on the unique inert F_(ell^2) factor, conjugation is the nontrivial residue automorphism; its fixed subspace is exactly the rational line. Since v_0=1, neither local vector is zero. The selected local lines and normalization uniquely identify this lattice generator modulo a under the prior factorization certificate. Controls: wrong F scalar sign, adding the constant basis vector (outside F=s eigenspace), wrong split alpha root or multiplying by alpha at the inert prime (not conjugation-fixed). All are specified, unexecuted. All modular products fit u128 since each modulus is below 2^58. This verifies the archived line choice if replay passes; it does not reconstruct the dense principal matrix hash or prove primality anew.

## Frozen replay and gates

Deterministic exact certificate; no RNG or seed required, no timing claim. Pinned Rust 1.85.1, edition 2021, -D warnings -C overflow-checks=yes -C opt-level=2. Runner scripts/check_jacobian_orbit_jet_replay.sh appends an independent gate (commit 28a90ff62e8718c9d01f7759958d8cee4243b5c6, blob 9876a8cf5dbcab68504c81c5d55fb7ae02bbcc5a). It checks both source/input Git blob hashes, records SHA256, compiler/run exit statuses, exact logs and output hashes, and retains existing 120-second per-run cap and all previous controls. Direct isolated command:
    rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 docs/session-logs/2026-12-03-jacobian-unit-generator-replay.rs -o /tmp/ppav-replay
    timeout 120s /tmp/ppav-replay experiments/ecc2k130-weil-factor/explicit_ppav.json

Acceptance requires all 260 coefficients, 130 signatures, both 520-entry F/V tests, both local-line checks, all mutations, and zero exit status; no partial positive inference if any fail. Retain failures/timeouts. The local environment has git but no rustc/cargo/gh; git ls-remote failed "Could not resolve host: github.com". Connected GitHub contents publication succeeded. No new local native execution, independent reviewer, formal check, or paid compute. Static implementation review and hand sign/bound/local-line reasoning only. Source and input pins verified remotely. The hosted execution receipt is a separate gate; do not infer pass from old CI.

## Decisions made / open threads

The prior codifferent certificate is not promoted until the new exact replay receipt is checked; the sign vector itself has the independent written proof above. This is a fixed ppav certificate, not a Torelli exclusion or exhaustive classification. The general genus-130 Jacobian question remains open; closed cover classes and small controls not reopened. Next recover source-bound hosted replay receipt, review any failed assertion, and independently review the CM-type and local factor premises; only then advance a new Torelli necessary condition (not the same point-count or automorphism screen). Preserve prior archive/geometric independent review obligations.

Run report: GPT-6.2; exact build and reasoning effort unknown, provider session ID unavailable; no exposed effort controls or delegate capability/cap, peak one coordinator, zero delegates. No claim of maximum worker utilization. No merge requested; release writer upon publication.

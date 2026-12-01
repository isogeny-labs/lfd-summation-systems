# Independent review and validation record

Two separate assistant reviewers examined the mathematics independently of the Rust implementation. These are informal mathematical reviews, not external peer review or Lean/kernel certification. The parent reviewed both reports, checked the sources and code, and compiled the integrated artifacts separately.

## Review 1: residue and realization proof

Full record: [reviews/residue-review.md](reviews/residue-review.md).

Disposition: pass for the fixed E/F2 residue identity, sufficiency by genus-one Riemann-Roch, coefficient counts, positive controls, all-genera construction, and sign-conductor comparison. The review supplied an independent proof and checked primary literature.

## Review 2: mathematical red-team

Full record: [reviews/redteam-review.md](reviews/redteam-review.md).

Disposition: pass for those statements and the sharp conductor-equality corollary. The review emphasized that D is a quotient of the Galois closure, not generally of C, and gave a concrete nonconstant unramified twist to demonstrate why coefficient counts are not cover counts.

## Qualifications incorporated

- Nonempty support, positive odd jumps, nonzero leading coefficients, fixed local parameters, and distinct existing closed points are explicit.
- Counts concern reduced principal-part tuples only. They do not fix regular local classes, Frobenius splitting, unramified twists, or the Weil polynomial.
- The theorem is specific to the frozen E over F2; it does not automatically apply to PR159's other elliptic complements or to larger constant fields.
- The actual pole of y/x at (0,1) has order two; its reduced jump is one.
- Apparent denominator zeros at y=0 in the degree-two controls are removable.
- E has no degree-three closed places. Two abstract coefficient profiles using degree three are explicitly negative place-availability controls.
- The endpoint transposition-inertia condition is necessary only; it does not establish a symmetric lift.
- The all-genera family is a family of quadratic covers, without an established required S_n lift or frozen Weil class.
- Rust regression checks and informal proof review are not formal theorem certification.

## Executed controls

The parent independently ran `verify.sh` with pinned Rust 1.90.0, overflow checks and warnings treated as errors. The exact commands and results are recorded in the checkpoint and validation files. No timing observation is used as a performance claim.

PR159's Rust block is copied unchanged into `pr159-replay.rs`; compiling it resolves its arithmetic replay gap only. It does not certify every geometric argument in that predecessor.

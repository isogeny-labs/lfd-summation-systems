# N30 qualified checkpoint

The generic differential Wronskian criterion passed actual pinned Lean
execution. It is stated over a commutative base ring K, fields C and F,
algebra maps K -> F and C -> F, and D : Derivation K F F. Its only
constant-field premise is that every D-constant lies in the image of C.
It does not require D to kill every element of C for this implication.
Every finite C-independent family, including the empty family, has a
nonzero ordinary Wronskian in every characteristic.

Exact qualified source:
`formal/ICFallDegrees/DifferentialWronskian.lean`.
SHA256: `9e70c0789a276946f8fba5a08b463c5ab1324a5890cf4a20ac71b570f54866a1`.
Git blob: `f7985b71f870109d8eca2dac73270a941d556069`.

The sole executor ran the final importable build in 2.867 seconds, exit
zero, with no warnings. `summary.json` SHA256 is
`e26e8afc8076d91c571bc74ac5d0eae37439dec6c6ab5a9841ea4d675a0ce729`;
`compile.log` SHA256 is
`3e41e0bc981e837a516644ce4c5c66e255aa1df35e49ac7a73682f3c22e89e3e`.
The single printed theorem has exactly propext, Classical.choice, and
Quot.sound. Root independently recomputed the source, log, and summary
hashes after execution. The separate reviewer owns semantic and receipt
review; its files provide that exact-source acceptance record.

Pinned environment: Lean 4.19.0, commit 6caaee842e94;
Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b; manifest SHA256
98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547.

## Retained attempts

The first candidate exposed a missing matrix-notation scope and the
explicit natural argument of Fin.castSucc_injective. The second exposed
a simplifier invocation requiring progress even though multiplication
was already in canonical order. The third passed. The attempt logs and
source receipts preserve these diagnostics; no theorem hypothesis or
conclusion changed to repair them.

## Remaining consumer obligations

N29 proves the actual standard elliptic function field's constants;
N34 will apply this criterion to that field and both N28 derivations.
N32 will provide generic normalized cofactor comparison. N31/N33 will
provide local differential estimates. None of these alone supplies the
global product formula, common pole-divisor degree, spread, or FEI. The
full higher-summand growth task remains active.

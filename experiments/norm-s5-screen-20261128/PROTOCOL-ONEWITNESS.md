# Prospective O-aware one-witness norm GB-stage screen

Frozen before any one-witness solver timing. The algebraic and projected
relation checks, generator, and four `.ms` inputs precede this protocol.

Compare the generated `onewitness` input with the previously frozen O-aware
`tree` input on the same four `(n,a,b,t)` queries and identical ordered
factor bases as `PROTOCOL.md`: `(3,0,1,0)`, `(4,0,1,0)`, `(4,0,1,8)`,
`(5,0,1,0)`. The target-eight n=4 query is a failure control. Include all
four; do not select only target zero after observing solver results.

The one-witness input retains `u` and an explicit O flag for the left pair.
On its finite branch it imposes `S3(x1,x2,u)=0` and
`Res_v(S3(x3,x4,v),S3(u,v,t))=0`. On the O branch it imposes
`x1=x2`, `u=0`, and `S3(x3,x4,t)=0`. It also imposes the same leaf
membership and Boolean field equations as the tree. This source uses the
curve and query, never the expected relation set, to build equations.

Run each input in a fresh msolve 0.11.0 process with
`-v 2 -g 2 -c 0 -t 1 --random-seed 12345`, three repetitions,
alternating arm order, 20-second cap, on one host during a clear CPU window.
The driver invocation is `python3 measure.py --candidate onewitness`.
Preserve timeout/error states and raw output. Report both median process
wall and child CPU for completed rows, maximum logged F4 degree, and total
F4 matrix cells; explicitly separate censored cases. Charge input generation
in a later cold full-query comparison.

A GB-stage win must be followed by complete solution extraction and point
verification, failed-query accounting, cold setup, and the matched baseline
before any total-cost claim. A GB-stage loss or timeout is a negative for
this encoding on the frozen range.

## Target-zero reciprocal presentation

Before any solver timing, a third arm is added on the three target-zero
queries only. Write `g(v)=G2*v^2+G1*v+G0`; for `b=1` and `t=0` the inner
resultant is exactly `(G0*u^2+G1*u+G2)^2`. Since squaring is bijective in
the finite field, replacing its coordinate equations by those of the
reciprocal quadratic preserves the relation set. This arm is called
`reciprocal`. It uses the same O flag, left-pair constraints, membership,
and Boolean equations as `onewitness`. The `n=4,t=8` failure control is
retained in the `onewitness` panel; this target-specific reduction does not
apply to it.

Run `python3 measure.py --candidate reciprocal` with the same three
repetitions, alternating tree/reciprocal order, command, timeout, and raw
custody. Compare only to the matched tree rows from that invocation, not
to tree timings from a different host window. This presentation is a
special-order-two-target candidate; a win does not establish a general
target method or complete ECDLP advantage.

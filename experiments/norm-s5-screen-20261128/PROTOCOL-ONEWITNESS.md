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

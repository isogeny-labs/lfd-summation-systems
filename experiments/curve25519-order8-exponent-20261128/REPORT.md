# Curve25519 order-eight symmetry and the $p^{2/5}$ gate

## Result

Curve25519 has a rational order-eight translation that extends the earlier
order-four quarter-turn. On the Edwards model $x^2+y^2=1+d x^2y^2$, take
$S=(a,a)$, where the checker obtains `a` by projecting the first eligible
Montgomery point with `u` in `[2,99]` to the eight-torsion subgroup. It finds
`u=6`, verifies the curve equation and $2S=(1,0)$, $4S=(0,-1)$, $8S=O$.
Translation by $S$ has the explicit rational form

\[
F(x,y)=\left(\frac{a(x+y)}{1+da^2xy},
               \frac{a(y-x)}{1-da^2xy}\right).
\]

Together with point negation $N(x,y)=(-x,y)$, this gives $F^8=N^2=1$
and $NFN=F^{-1}$, a point-action dihedral group of order sixteen. This is
a larger torsion action than the [earlier order-four screen](../curve25519-dihedral-20261128/REPORT.md),
not a new independent ECDLP relation source. An invariant quotient coordinate
exists by the degree-eight isogeny $E\to E/\langle S\rangle$, followed by the
degree-two sign quotient. Its generic map degree is sixteen. The exact
checker found sixteen distinct points in each of eight base-point orbits;
cofactor projection leaves just two signed points per orbit. Hence an
orbit contributes one factor-base column up to sign. Equation sparsity or
solver degree on this quotient has **not** been measured.

This is the full small-order affine-automorphism screen: the RFC group order
is $8\ell$ with prime $\ell$, the checked $j$-invariant differs from
0 and 1728, and automorphisms fixing the identity are only $\pm1$. Thus
the available small rational translations have bounded orbit size; no
symmetry in this class supplies a growing factor in $p$. This statement
does not rule out a coordinate-based decomposition algorithm or a
noninvertible endomorphism strategy.

## Five-summand exponent ledger

For a family with subgroup order $\ell=\Theta(p)$, let $B=p^\alpha$
denote the number of independent factor-base columns **up to sign**. There
are at most $2B$ signed point choices. The number of unordered
five-term multisets is at most
\(M={2B+4\choose5}=\Theta(B^5)\). A uniform target therefore has hit
probability at most \(\min(1,M/\ell)\), regardless of the polynomial
representation. This is a support bound, not a prediction that the
five-sum map is uniformly distributed or that the solver finds every hit.

If the relation matrix needs \(\Omega(B)\) independent rows, relation
collection requires at least \(\Omega(p/B^4)\) target tests when
\(B^5=O(p)\). Write the cost per test, including failed attempts, as
\(p^c\). A conventional sparse linear-algebra budget of \(p^{2\alpha}\)
then gives these **necessary conditions within that cost model** for a
\(p^{2/5+o(1)}\) total bound:

\[
0.15\le\alpha\le0.20,\qquad c\le4\alpha-0.60.
\]

At the constant-coverage endpoint \(B=p^{1/5}\), this requires a
five-summand target test in \(p^{1/5+o(1)}\) time or less and
\(p^{2/5+o(1)}\) sparse linear algebra, with rank and final descent
controlled. At \(B=p^{3/20}\), the target test must be nearly constant
time and relation rarity consumes the entire \(p^{2/5}\) budget. These
conditions do not construct such a test. Strict \(O(p^{2/5})\) would also
need logarithmic factors accounted for. On the fixed RFC curve,
\(p^{2/5}\) is a concrete scale of about $2^{102}$; the exponent
statement properly concerns a growing curve family.

The direct two-plus-three meet in the middle procedure misses the gate.
It builds a reusable two-sum table in $\Theta(B^2)$ group operations,
then enumerates $\Theta(B^3)$ signed triples per random target and
looks up the complementary two-sum. At $B=p^{1/5}$, collecting
$\Theta(B)$ rows costs $\Theta(B^4)=\Theta(p^{4/5})$ triple checks,
even if every target decomposes. Over the interval above, combining its
per-target cost with the support-bound target count gives at least
$p/B=p^{1-\alpha}$ checks, no better than exponent $4/5$.
This calculation applies to that direct procedure; a different batched
or algebraic algorithm would need its own cost proof.

The order-sixteen action changes the five-sum support by at most a
constant factor when columns and torsion labels are counted correctly.
It therefore cannot satisfy the missing $p^c$ decomposition bound on
its own. In a different prime-field construction,
[McGuire and Mueller](https://eprint.iacr.org/2017/1262.pdf) give
heuristic $O(p)$ complexity for their direct signed-sum algorithm and
report that their considered approaches remain above rho. Their analysis
does not rule out other algebraic decomposition methods, but it supplies
no $p^{1/5}$ five-summand test. [Shoup's generic-group lower bound](https://www.shoup.net/papers/dlbounds1.pdf)
is a separate model: it rules out a $p^{2/5}$ **generic** group algorithm,
but does not rule out algebraic coordinate algorithms.

## Evidence and next falsifier

The [protocol](PROTOCOL.md) was frozen before running
[`check.py`](check.py). [`order8-check.json`](order8-check.json) contains
the exact generator, hashes, eight orbit records, and zero exceptional
checks. The order-eight Edwards translation was also checked against
independent Montgomery chord addition on all sampled translates. Public
curve parameters come from [RFC 7748](https://datatracker.ietf.org/doc/html/rfc7748#section-4.1);
the automorphism criterion is [Milne, Proposition 7.13](https://www.jmilne.org/math/Books/EC2.pdf),
and the Montgomery $j$ formula appears in
[Costello and Smith](https://eprint.iacr.org/2017/212.pdf).

The next candidate must give a source-pinned, correctness-checked
five-summand decomposition procedure with an explicit per-target cost
below the ledger bound. A matched experiment must count independent
useful relations, failures, final descent, and linear algebra, against
the same-target rho baseline. An invariant formula alone is insufficient.

Replay: `PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-order8-exponent-20261128/check.py`.

SHA-256: `PROTOCOL.md` `1b0868c5dbd44a02c7dc8bca5412028fc4fe98d65a8e36ba571b362203c47f6d`;
`check.py` `75195bfa0fbe91f6221b54cc25ce224164ebddb0c38d8dcc228833ef4337fb08`;
`order8-check.json` `a30a72e17986e13c5dd5a395253abb40d60864c77429c9e4ce4617c349e8140e`.

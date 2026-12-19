# Selector bound beyond two summands

Evidence for Theorem "Selector bound for every number of summands"
(`thm:selectorm`) of `paper/curve-lfd-bounds.tex`, which states

```
LFD  <=  (m-1)k + min(k, m-1) + 1  =  min( mk+1, (m-1)k + m )
```

for the direct m-summand prime chain presentation. At `m = 2` this is the
kernel-checked `k+2` of `thm:selector`; for `k <= m-1` it is the chain
bound `mk+1`; for `k >= m` it is smaller by `k+1-m`.

The proof selects on the first `m-1` blocks and interpolates on one fibre
in the last. Two of its steps are checked here rather than proved.

## `check_fibres.py` -> `fibres.txt`

The argument needs, for every `alpha` in `mu_{2^k}^(m-1)`, that the fibre
`g(alpha, .)` is **not identically zero** and has at most `2^(m-1)` roots
in `mu_{2^k}`. At `m = 2` this follows from the discriminant identity in
the proof of `thm:selector`; beyond that it is a hypothesis of the theorem.

Run over 36 instances (`m = 2..6`, `k = 2..5`, `p = 97, 193, 7681`, planted
and random targets): **no fibre is identically zero in any instance**, and
the largest number of roots of any fibre is 3, against bounds `2^(m-1)` of
2 to 32. The check evaluates the generator on the whole grid `H^m` and
inspects each fibre directly; it does not use the closure.

## `check_univariate.py` -> `univariate.txt`

The argument closes each fibre with the one-block statement: a chain system
of depth `k` whose generator has chain degree `d` has `LFD <= d+1`.

Run at `k = 8` over `p = 65537` on random generators of ordinary degree 1
to 8 with no root in the subgroup (so the ideal is the unit ideal and the
LFD is the least `D` with `1` in `V_D`): `LFD = d+1` in every case, so the
statement holds and is tight. Here `d` is the largest popcount of an
exponent below the ordinary degree, which equals `floor(log2(D+1))`.

## What is not established here

The degree `2^(m-1)` of `S_{m+1}` in each variable is used by the proof and
is the same written step that `thm:allm` leaves outside the Lean kernel for
`m >= 4`. The bound itself is not formalized; see "Future directions" in
the manuscript.

Both scripts are deterministic (fixed seeds) and take under a minute each.
Run them from the repository root.

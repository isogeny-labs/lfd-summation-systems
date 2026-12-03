# N35 candidate repair record

The exact initial and second candidate source bytes are preserved as
`attempt-1-source.lean` and `attempt-2-source.lean`, together with the sole
compiler owner's failure logs and source/log receipts. The final candidate
is `formal/ICFallDegrees/GrowthEllipticBaseChange.lean`, SHA256
`5f8e186bc6f4c98f552afdd8d5979f36a6cee2c552b31ee4e6acc0fb80e4025e`.
`candidate-repairs.diff` is the exact first-to-final source diff.

## Repairs and mathematical effect

1. Two large concrete-field simp expressions exceeded typeclass search.
   The same ring-hom secant identity and quotient-rule compatibility are
   now proved in tiny private helpers over abstract fields and applied to
   the actual map and derivations. No resource limit was changed. No
   alternate derivation or function field is introduced.
2. The negative `Fin 2` coordinate branch retained an `if False` expression
   under the restricted simp set. Ordinary simplification discharges the
   same boolean branch and uses the existing map-image equalities.
3. Generic map-add rewriting expanded the derivative of the actual basis
   expression before N31's exact basis theorem could match. A local basis
   map identity now preserves that expression; N31 is applied first and
   coefficient mapping is normalized afterward. The actual basis formula
   and quotient computation remain unchanged.
4. `include hp` exposes the already declared and gated premise `2<p` in
   the two prime-field endpoint signatures. The initial failed candidate
   could not resolve hp; no theorem without this premise was qualified.
   This repair retains the intended original-field N34 assumptions.
5. The remaining coefficient goal differed only by `f(2)` versus `2` and
   `f(3)` versus `3`. Explicit `map_ofNat` closes that equality.

The third focused attempt printed exactly all eighteen selected declarations
with only propext, Classical.choice and Quot.sound and no warnings. The sole
executor reported exit zero. Final importable compilation, source-bound
summary and independent root review are separate artifacts; this repair
record itself does not replace them. No earlier formal source or frozen
review/control evidence was modified.

# N25 full root-grid target and actual normalized source unit: instance gate

Parent PR #365. The proof worker owns
`formal/ICFallDegrees/HigherSummandUnit.lean`, this evidence directory and
sole Lean/Lake execution. This gate precedes source edits. The N23 author
owns `HigherSummandRaw.raw`, `eval_raw`, `normalized` and `inputs`.

## Exact endpoints

At stage j the prefix arity is m=j+2. Let N=2^k and let the finite prefix
set contain exactly all functions `Fin (j+2) → ZMod p` whose coordinates
are N-th roots of one. For prime p with N dividing p−1, p%3=2 and
`(2*N)^(j+2)+5 < p`, obtain t,y with

    y²=t³−1, y≠0, t≠0, t≠1, t≠−2,

and all actual `summationPolynomial 0 (-1) (sequenceOfFin u) j` nonzero at
t over that complete root grid. For k>0 the chain equations together with
the exact normalized N23 source `raw j 0 (-1) t` generate one.

Finally instantiate N24 above any requested prime lower bound L, retaining
the subgroup divisibility, modulus-three condition, target guards and
the concrete normalized-source unit statement. Also retain p>2*N for the
subsequent growth consumer. No FEI, prime ideal or model premise is claimed
discharged here.

## Six-field gate

1. **Structure above:** Finset of finite functions, Polynomial roots of
   unity, finite prime fields, MvPolynomial, chain-input ideal and the
   existing exact normal form. No new polynomial family or normalizer.
2. **Named laws reused:** `Fintype.piFinset`, `mem_piFinset`,
   `card_piFinset_const`; `Polynomial.mem_nthRootsFinset`;
   `UnitInstance.exists_primitiveRoot_zmod` and
   `IsPrimitiveRoot.card_nthRootsFinset`; N22 `exists_summation_target`;
   N23 `eval_raw`; N15 `unit_of_raw_grid_nonzero`; N24
   `exists_prime_gt_two_pow_dvd_sub_one_mod_three`.
3. **Instance:** `rootGrid j k` is the finite product of
   `nthRootsFinset (2^k) 1` over Fin(j+2). A primitive root supplied by
   N|(p−1) makes its cardinality exactly N^(j+2). The natural identity
   `2*(N^(j+2)*2^(j+1))=(2*N)^(j+2)` converts N22's bound exactly.
4. **Assembly:** qualify grid membership/cardinality and the scalar target
   before the raw-source unit adapter. N23 may be compiled in a focused
   prerequisite window, then the final N25 source/import/axiom receipt is
   frozen after all declarations pass. Independent review checks the
   complete grid and exact normal-form input set.
5. **Missing obligations only:** product-grid membership/cardinality,
   natural power arithmetic, N23 evaluation rewrite, definitional
   identification of the normalized input set, and assembly of N24's
   arbitrary prime bound with the target/unit endpoint. No new
   nonvanishing, root-counting, finite-grid interpolation, or Fermat proof.
6. **Inheritance:** all recursive polynomial factors come from N12/N20 via
   N22. Full grid coverage comes from the finite-product membership law.
   The source value is N23's literal map of the same family. N15 proves
   unit membership for that exact normalized raw source. N24 supplies
   arbitrarily large admissible primes. All hypotheses enter explicitly
   and no conditional source model is substituted for a proved identity.

## Fidelity and boundaries

| Claim | Exact binding | Initial status |
| --- | --- | --- |
| Full root grid | every coordinate satisfies `x^(2^k)=1` | kernel checked |
| Grid size | named primitive-root and finite-product cardinal laws | kernel checked |
| +5 target bound | exactly `(2*2^k)^(j+2)+5<p` | kernel checked |
| Actual source value | N23 raw eval equals N22 polynomial eval | kernel checked |
| Exact normalization | N23 normalized / inputs definitions | kernel checked |
| Source unit | N15 on complete raw-grid nonvanishing | kernel checked |
| Arbitrary prime supply | N24 above max of all requested lower bounds | kernel checked |
| FEI, curve-model, degree-growth consumer | no new claim | separate |

The target-only theorem includes k=0. The normalized-source unit theorem
uses k>0 exactly because rawEmbed requires it. No no-wrap or source degree
assumption is required for the unit ideal. Native interpolation or DFT
correctness is not asserted by this canonical source theorem.

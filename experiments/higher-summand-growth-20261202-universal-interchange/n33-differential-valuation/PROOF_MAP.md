# N33: generic local differential valuation estimates

Parent PR#365. The proof worker owns
`formal/ICFallDegrees/DifferentialValuation.lean` and this evidence lane.
This gate precedes source. N31/N32 compiler requests have priority over
extended local-source iteration; one Lean/Lake execution owner remains.

## Exact target

Let K be a commutative ring, F a field with K-algebra structure,
D:Derivation K F F, and v:Valuation F (WithZero (Multiplicative Int)).
Assume D preserves the actual valuation ring, expressed as

    forall f, v f <= 1 -> v (D f) <= 1.

Assume an actual uniformizer pi:F with v pi=ofAdd(-1). Prove for every f,
including zero,

    v (D f) <= ofAdd(1) * v f.

Then prove v(D^i f)<=ofAdd(i)*v(f) and
v(D^i f/f)<=ofAdd(i). Separately, valuation-ring preservation alone gives
v(D^i f)<=1 whenever v(f)<=1; for a valuation-unit v(f)=1 this yields
v(D^i f/f)<=1. This is the required no-pole contribution away from the
monomial support. Normalized quotients use the actual field division.

## Six-field gate

1. **Structure above:** existing Mathlib Derivation, integer-valued
   multiplicative Valuation, valuation integer subring, field integer
   powers, Function.iterate, and ordered group-with-zero laws.
2. **Named laws reused:** Derivation.leibniz and leibniz_zpow;
   Valuation.map_add/map_mul/map_div; map_zpow_0; valuation.integer's
   integer-cast membership; WithZero.ne_zero_iff_exists and ofAdd_zpow;
   field division cancellation and existing zpow addition/subtraction;
   Function.iterate_succ_apply'.
3. **Instance and API search:** targeted pinned Valuation, discrete
   valuation, DVR and RatFunc searches found no derivative-valuation
   theorem. Discrete.Basic defines normalized discreteness exactly by
   existence of pi with v pi=ofAdd(-1), and proves surjectivity. The
   actual pi premise is retained; no closed-point regularity instance
   is silently supplied.
4. **Assembly probe:** prove a small valuation-unit times integer-power
   factorization for nonzero f, then the zpow derivative bound, then
   Leibniz/maximum combination, then the two induction corollaries and
   normalized-entry versions. Preserve focused compiler diagnostics.
5. **Missing components only:** factorization in the supplied normalized
   value group and the differential estimate are new generic adapters.
   Do not rederive valuation arithmetic or derivative power formulas.
   Do not construct a new valuation, DVR, curve model or height object.
6. **Inheritance:** v(pi)<=1 gives v(Dpi)<=1; valuation-ring membership
   bounds every integer cast. D(pi^n)=n*pi^(n-1)*Dpi therefore has value
   at most v(pi)^(n-1). For f=u*pi^n with v(u)=1, regularity bounds Du;
   Leibniz and the nonarchimedean triangle inequality give the one-step
   loss. Iteration uses the same actual D and valuation.

## Proof chain and fidelity

| Obligation | Premises actually used | Planned conclusion |
| --- | --- | --- |
| integer-power factorization | normalized actual uniformizer, f!=0 | f=u*pi^n, v(u)=1 |
| power derivative estimate | pi!=0, v(Dpi)<=1 | v(D(pi^n))<=v(pi)^(n-1) |
| one-step local estimate | regularity, normalized pi | v(Df)<=ofAdd(1)*v(f), including f=0 |
| general iterates | one-step estimate | at most i powers of ofAdd(1) |
| normalized general entries | prior bound, field division | v(D^i f/f)<=ofAdd(i) |
| unit entries | regularity and v(f)=1 | v(D^i f/f)<=1 |

These are generic local implications. Regularity of the concrete
elliptic derivation at every closed point, conjugation transport of
point valuations, global product formula and divisor heights, normalized
Wronskian pole sums, circuit spread, and FEI are still separate tasks.

## Verification contract

Pinned Lean4.19.0 and Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
All selected declarations are printed for axiom audit. Accept only
propext,Classical.choice,Quot.sound; no placeholders, project axioms,
native_decide or resource-limit overrides. Preserve failure logs and
source hashes; final receipt binds source/imports/manifest/log and
importable artifact. Independent semantic review checks zero cases,
integer negative exponents, normalization sign and retained hypotheses.

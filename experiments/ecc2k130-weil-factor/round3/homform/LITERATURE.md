# Can an ordinary E have Jac(C) ~ E^g (g=131) over F̄_q? — Literature grounding

**Scope.** Librarian/analysis task, not new theorems. The question: E ordinary over a finite
field of char 2 with CM by the maximal order of Q(√−7) (disc −7, h=1). Can a smooth projective
curve C of genus g=131 have Jac(C) ~ E^g over F̄_q? Context: our target A (130-dim Weil-restriction
factor of Res_{F_2^131/F_2}(E_0), E_0: y²+xy=x³+1) becomes E^130 over F_2^131, so Jac(C) ~ E × A
would be ~ E^131 over F̄_2. E_0 is the Koblitz curve: #E_0(F_2)=4 ⇒ a_2=−1, π²+π+2=0, disc=1−8=−7,
ordinary (a_2 odd). So E_0 is **exactly** an ordinary CM-by-√−7 curve.

**Tooling note.** research-kb MCP (`kb_status`/`search_knowledge`/`search_theorems`) was **NOT** in
this agent's toolset. All findings below are from WebSearch + WebFetch of primary sources (arXiv),
or clearly labelled as INFERENCE / FOLKLORE. PDFs were fetched and text-extracted where possible.

Evidence labels: **[PROVEN-LIT]** = stated as a theorem in a citable source I read;
**[REPORTED]** = reported by search of a source I did not fully verify line-by-line;
**[INFERENCE]** = my reasoning from cited facts; **[FOLKLORE]** = standard but uncited here.

---

## Sub-question 1 — Ordinary vs supersingular E^g Jacobians; is there a finite upper bound on g?

**Headline: YES, ordinary E^g Jacobians of large genus provably exist in char 2, built by Weil
restriction — the exact mechanism of our ECC2K-130 setup. No absolute (base-field-independent)
upper bound on g is known.**

- **Bouw, Diem, Scholten, "Ordinary elliptic curves of high rank over F̄_p(x) with constant
  j-invariant," arXiv:math/0305064 (2003).** [PROVEN-LIT, text read]
  - **Theorem 1 (verbatim):** "For all r ∈ N, there exists a hyperelliptic curve H over F_{2^r}
    such that the Jacobian variety JH is completely decomposable into ordinary elliptic curves and
    JH ∼ E^r × A for some ordinary elliptic curve E and a (ordinary, completely decomposable)
    abelian variety A. If r is a Mersenne prime, there exists a hyperelliptic curve H over F_{2^r}
    of genus r whose Jacobian variety is isogenous to the power of one ordinary elliptic curve."
  - So for **Mersenne r** (e.g. r = 127 = 2⁷−1), there is a genus-127 hyperelliptic curve over
    F_{2^127} with **Jac ~ E^127, E ordinary**. This is genus 127 — four short of our 131 — and is
    literally an ordinary-E^g Jacobian in char 2.
  - The proof (Section 2) is via Artin–Schreier covers / Weil-restriction: the Mersenne condition
    makes the r Frobenius-conjugate genus-1 subextensions coincide as the r distinct ones, giving
    JM ~ JL^r (p.6–7 of the extract). **This is structurally our construction** (our A is literally
    a Weil restriction); the "JH ∼ E^r × A" shape is exactly "Jac(C) ~ E × A" in our chain.
  - **Theorem 2:** for odd primes p, ℓ with p generating (Z/ℓZ)*/⟨−1⟩, a hyperelliptic curve over
    F_p of genus (ℓ−1)/2 has Jac isogenous to a power of one **ordinary** elliptic curve. (Odd-char
    analogue; Artin's primitive-root conjecture gives arbitrarily large such ℓ.)
  - **Implication for our case:** The supersingular/maximal-curve folklore (Hermitian curve, Fermat
    quotients ⇒ E^g with E supersingular) is NOT the only regime: ordinary E^g Jacobians of large
    genus exist and are built by the same Weil-restriction machine we use. This is strong evidence
    that **no general non-existence obstruction closes g=131.** 131 is *not* Mersenne (nearest are
    127=2⁷−1 and 8191=2¹³−1), so BDS does not literally hand us g=131 as a *pure* power; for
    non-Mersenne r its Theorem 1 gives genus >r with JH ~ E^r × A (E^r as a factor, not the whole).

- **Ekedahl, Serre, "Exemples de courbes algébriques à jacobienne complètement décomposable,"
  CRAS 317 (1993).** [REPORTED] The Ekedahl–Serre *question* — does a completely decomposable
  Jacobian (~ product of elliptic curves) exist in every genus? — remains **open**. Their examples
  are largely modular curves; the smallest genus with no known completely-decomposable Jacobian was
  38, later pushed to 56 by follow-up work (e.g. arXiv:1703.10377 "On a question of Ekedahl and
  Serre"; new genera incl. 113, 135, 137, 157, 159, 169, 409 found). These are *existence* results,
  no non-existence bound. **Implication:** the decomposable-Jacobian literature trends toward "more
  genera realizable," not toward an obstruction.

- **Elkies, Howe, Ritzenthaler, "Genus bounds for curves with fixed Frobenius eigenvalues,"
  Proc. AMS 142 (2014), arXiv:1006.0822.** [PROVEN-LIT, text read] — **the main "bound" results,
  but they are OVER A FIXED FINITE FIELD, not over F̄_q.**
  - **Thm 3.1 (Duursma–Enjalbert):** if C/F_2 has Jac isogenous (over F_2) to a product of the five
    E_t, then **genus ≤ 26** (sharp: X(11), genus 26). **Remark 3.7:** for *ordinary* elliptic
    curves over F_2 the bound sharpens to **genus ≤ 3**.
  - **Cor 1.5:** if C/F_q has Jac isogenous **over F_q** to a product of elliptic curves, then
    **genus ≤ 510·q^(8√q+3)·log q.** Does not require ordinary; not claimed sharp.
  - **Implication for our case (CRITICAL):** these bounds are over the *base* finite field. Our
    isogeny Jac(C) ~ E^131 lives over **F̄_2** (equivalently over F_{2^n} for some possibly large n;
    BDS needs n ≈ r). (i) The g≤26 / g≤3 F_2-bounds do **NOT** apply — they require everything over
    F_2. (ii) For E over F_{2^131}, q=2^131, so Cor 1.5 gives ~510·q^(8√q+3)·log q, an astronomically
    large, completely non-binding number for g=131. **There is NO absolute genus bound over F̄_p;
    the only bounds grow (unboundedly) with q, consistent with BDS needing large q.**

---

## Sub-question 2 — Oort/Coleman CM-Jacobian finiteness is char 0 and does NOT transfer to char p

**Headline: The Coleman–Oort finiteness of CM Jacobians is a characteristic-0 statement. In char p
over a finite field, EVERY ordinary abelian variety is "CM" (Tate), so "CM Jacobian" is not a
special/finite condition — and BDS already exhibits infinitely many.**

- **Tate (1966) / Honda–Tate.** [FOLKLORE/PROVEN-LIT] Over a finite field F_q, End⁰(A) for a simple
  ordinary A is a CM field of degree 2·dim A; every ordinary abelian variety over a finite field
  has CM by an order in a CM algebra. **So "the Jacobian has CM" is automatic for ordinary A over
  finite fields** — it carries none of the rigidity it has in char 0. Misapplying Coleman–Oort here
  would be an error.

- **de Gaay Fortman, Schreieder, "Abelian varieties with no power isogenous to a Jacobian,"
  arXiv:2401.06577, Compositio Math. 161 (2025).** [PROVEN-LIT, abstract read] For a **very general**
  (or very general hyperelliptic) curve of genus ≥ 4, they classify how a power of its Jacobian can
  be isogenous to a product of Jacobians; for a **very general** ppav of dim ≥ 4 (and the
  intermediate Jacobian of a very general cubic threefold), **no power is isogenous to a product of
  Jacobians** — "This confirms some cases of the Coleman–Oort conjecture." The reportedly-cited
  **Lu–Zuo** result (no E^k with k≥12 of a *very general* E is isogenous to a Jacobian) [REPORTED]
  is the same flavour. **Implication:** these are **char 0 and "very general"**. Our E is a *special*
  CM curve in **char 2** — precisely the regime these theorems exclude. They do **not** bound our case.

- **Oort; Chai–Oort (Hecke orbits; CMI/Clay Proc. 2009) and the Torelli-vs-CM picture.**
  [REPORTED] For g>3 the Torelli locus is **not** a special subvariety and is **not** stable under
  Hecke correspondences (Oort's conjecture / Coleman–Oort in char 0). Chai–Oort: in char p the
  **ordinary Hecke orbit is Zariski-dense** in A_g. Shankar–Tsimerman (arXiv:2105.02998) use char-p
  Hecke operators to show abelian varieties *are* isogenous to Jacobians in char-p function-field
  settings — the opposite flavour to char-0 finiteness. **Implication:** the char-p moduli geometry
  (dense ordinary Hecke orbits, Torelli not Hecke-stable, Honda–Tate) gives **no finiteness** of
  ordinary CM Jacobians; char-0 finiteness must not be transported to our problem.

---

## Sub-question 3 — Hom-form / Hermitian-lattice realization (Serre–Lauter; Kirschmer–Narbonne–Ritzenthaler–Robert; Hoffmann; Schiemann)

**Headline: Principal polarizations on E^g (E ordinary, CM by maximal order O) ⟺ unimodular
positive-definite Hermitian O-lattices of rank g. These exist for ALL g, and indecomposable ones
dominate for large g. BUT indecomposability is only NECESSARY, not sufficient, to be a Jacobian
(Schottky/dimension gap). So the lattice theory supplies abundant candidate ppav but does not by
itself produce a genus-131 curve.**

- **Serre's "Hom-form" / Hermitian correspondence** (Serre, course notes §3.8 / letter-appendix to
  Lauter; developed computationally in **Kirschmer, Narbonne, Ritzenthaler, Robert, "Spanning the
  isogeny class of a power of an ordinary elliptic curve over a finite field…," arXiv:2004.08315
  (2020)**, and the appendix to **Lauter, J. Alg. Geom. 10 (2001)**). [PROVEN-LIT abstract +
  REPORTED]
  - The functor F_E gives an **equivalence of categories** between polarized abelian varieties
    isogenous to E^g and positive-definite Hermitian O-lattices (L,h) of rank g; **principally
    polarized** ones ⟺ **unimodular** such lattices. A lattice is **indecomposable ⟺** the ppav is
    indecomposable (not a product of nontrivial polarized subvarieties).
  - **Existence for all g:** the standard lattice (O^g, identity Hermitian form) is unimodular and
    positive-definite, so **E^g always admits a principal polarization** — but it is the
    *decomposable* one (the product polarization). [INFERENCE from the equivalence]
  - **Small-rank data (disc dependence):** [REPORTED] an abelian surface isog. to E² has an
    *indecomposable* p.p. iff t²−4q ∉ {−3,−4,−7}; for threefolds the excluded set is {−3,−4,−8,−11}.
    **Note disc −7 is in the rank-2 excluded set** — so E² (our field) has *no* indecomposable
    p.p. — a small-genus curiosity, not a large-g obstruction.
  - **Growth / indecomposability for large rank:** [REPORTED + INFERENCE] the **Hermitian mass
    formula (Hashimoto 1980)** makes the sum of 1/|Aut| grow super-exponentially with rank, so the
    class number of unimodular Hermitian O-lattices → ∞; **almost all are indecomposable** for large
    rank (decomposables are a vanishing fraction — standard for lattice genera). For disc −3
    (Eisenstein) indecomposable unimodular lattices exist in **every rank except {1,2,3,4,5,7}**
    (Feit; dims 14–15 arXiv:0710.3664). **Hoffmann (1991)** constructs indecomposable unimodular
    positive-definite Hermitian lattices over *almost all* imaginary-quadratic orders; **Kirschmer**,
    "Definite quadratic and Hermitian forms with small class number" (habilitation) tabulates class
    numbers. I did **not** find an explicit rank-131 count for disc −7, but the mass-formula growth
    makes indecomposable rank-131 unimodular lattices over O_{Q(√−7)} essentially certain. [INFERENCE]
  - **Schottky caveat (decisive):** [INFERENCE/FOLKLORE] a Jacobian of a smooth curve is an
    *indecomposable* ppav, so indecomposability is **necessary**. It is **not sufficient**: for g≥4,
    dim M_g = 3g−3 ≪ dim A_g = g(g+1)/2 (for g=131: 390 vs 8646), so the Torelli locus has huge
    codimension and a "generic" indecomposable ppav E^131 is **not** a Jacobian. The Hermitian
    theory parametrizes the *candidate* ppav in the isogeny class E^131 (and tells us indecomposable
    ones are plentiful), but realizing one as a Jacobian is an extra, genuinely harder condition.
  - **Implication for our case:** The Hom-form route guarantees many indecomposable p.p. structures
    on E^131 over O_{Q(√−7)} — so there is **no lattice-level obstruction** to an indecomposable
    ppav E^131. It does **not** certify a Jacobian; that needs the Schottky/Torelli condition, which
    the lattice data alone cannot settle. No "beyond-indecomposability" Schottky criterion phrased
    purely on the Hermitian lattice was found in the literature.

---

## Sub-question 4 — Explicit bound closing g=131, or construction reaching it, for ordinary E in char p?

- **No non-existence theorem closing g=131 for ordinary E in char p was found.** The only genus
  bounds (Elkies–Howe–Ritzenthaler) are over a *fixed* finite field and grow without bound as q→∞;
  for E/F_{2^131} they are non-binding, and over F̄_2 there is no absolute bound. [PROVEN-LIT +
  INFERENCE]
- **Explicit constructions reaching large g with ordinary E:** Bouw–Diem–Scholten Theorem 1 reaches
  **genus 127 = 2⁷−1 (Mersenne)** with **Jac ~ E^127, E ordinary**, in char 2 via Weil restriction,
  and Theorem 2 reaches genus (ℓ−1)/2 in odd char — both with ordinary E. [PROVEN-LIT]
- **g=131 specifically:** 131 is **not** a Mersenne prime, so BDS Thm 1 does not deliver a *pure*
  ordinary E^131 at genus 131; for non-Mersenne r it gives JH ~ E^r × A (E^r only a factor). I found
  **no** construction that produces exactly Jac(C) ~ E^131 for E of disc −7, and **no** theorem
  forbidding it. So g=131 for our specific E is **UNKNOWN** — neither constructed nor obstructed.

---

## Bottom line for the ECC2K-130 "window" route

**The literature does NOT close the case.** It points toward *possible / not-obstructed*:
- The closest, most on-point result (BDS Thm 1) *constructs* ordinary E^g Jacobians in **char 2 by
  Weil restriction** — our exact mechanism — up to **genus 127**, and in general gives Jac ~ E^r × A.
- All non-existence bounds are **char-0** (Coleman–Oort / de Gaay Fortman–Schreieder / Lu–Zuo, all
  "very general") or **fixed-finite-field** (Elkies–Howe–Ritzenthaler), and **none applies** to a
  special CM curve over F̄_2 at g=131.
- The Hom-form/Hermitian theory gives **abundant indecomposable ppav E^131** (no lattice
  obstruction) but **cannot certify a Jacobian** (Schottky/dimension gap, codim ~8000 in A_131).

**Net:** No published obstruction rules out an ordinary E^131 Jacobian in char 2; a direct
construction for the *exact* non-Mersenne r=131, disc −7 case is absent. Status = **UNKNOWN,
leaning POSSIBLE/not-obstructed.** Closing the window would require either (a) a new Schottky-type
non-existence specific to E^131 (not in the literature), or (b) noting that BDS-type Weil-restriction
curves land on genus 127 (Mersenne), not 131, and that our Res_{F_2^131/F_2}(E_0) Jacobian-realization
is a separate, open question.

### Sources
- Bouw, Diem, Scholten, *Ordinary elliptic curves of high rank over F̄_p(x) with constant
  j-invariant*, arXiv:math/0305064 (2003). [Thm 1 read verbatim]
- Diem–Scholten, *… II*, arXiv:math/0509600 (2005).
- Ekedahl–Serre, CRAS 317 (1993); *On a question of Ekedahl and Serre*, arXiv:1703.10377.
- Elkies, Howe, Ritzenthaler, *Genus bounds for curves with fixed Frobenius eigenvalues*,
  Proc. AMS 142 (2014) = arXiv:1006.0822. [Thm 3.1, Rmk 3.7, Cor 1.5 read]
- de Gaay Fortman–Schreieder, *Abelian varieties with no power isogenous to a Jacobian*,
  arXiv:2401.06577, Compositio Math. 161 (2025). [abstract read; char 0]
- Shankar–Tsimerman, *Abelian varieties not isogenous to Jacobians over global fields*,
  arXiv:2105.02998; Chai–Oort, *Hecke orbits* (Clay/CMI Proc. 2009); Oort, Bordeaux 2012 talk.
- Kirschmer, Narbonne, Ritzenthaler, Robert, *Spanning the isogeny class of a power of an ordinary
  elliptic curve over a finite field…*, arXiv:2004.08315 (2020) [Hom-form/Hermitian-lattice];
  Serre course notes §3.8 / appendix to Lauter, J. Alg. Geom. 10 (2001).
- Hoffmann (1991), Kneser-neighbour construction of indecomposable unimodular Hermitian lattices;
  Kirschmer, *Definite quadratic and Hermitian forms with small class number* (habilitation);
  Hashimoto (1980) Hermitian mass formula; Feit / arXiv:0710.3664 (Eisenstein ranks 14–15).

*Prepared by research-librarian subagent, 2026-12-29. research-kb MCP unavailable; web sources only.*

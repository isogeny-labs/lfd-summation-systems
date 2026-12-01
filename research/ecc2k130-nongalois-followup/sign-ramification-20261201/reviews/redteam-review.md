# Independent second review: quadratic sign-cover classification

Date: 2026-12-01. Lead: LFD-ECC2K130-NONGALOIS-COVER, tracking PR #162.

Scope: independent mathematical review of the proposed statements supplied by the parent. No remote writes, no new numerical experiments, and no Lean/kernel verification. I did not read the first review before deriving these conclusions.

## Verdict and required wording

The existence criterion, the two coefficient-count formulas, the genus construction, and the sharp conductor-equality corollary are sound with the qualifications below. The material wording correction is that the formulas count **admissible reduced principal-part coefficient tuples**, not covers or isomorphism classes of covers.

State the hypotheses explicitly: the base is the smooth projective curve E/F2 with affine equation y^2+xy=x^3+1; there are s>=1 distinct actual closed points P_i; d_i=[k(P_i):F2]; each m_i is positive and odd; uniformizers and the corresponding residue-field coefficient embeddings in the completed local fields are fixed; and each leading coefficient a_{i,m_i} is nonzero. The desired cover is unramified outside these points. Prescribed regular local terms, splitting at unramified places, and a Weil polynomial are not part of the data.

## 1. Residue necessity survives local AS changes

The invariant differential omega=dx/x is nonzero, regular, and nowhere vanishing. It is logarithmic, so Cartier satisfies C(omega)=omega. For a local Laurent series h over k(P), Cartier semilinearity and compatibility with residues give

    Res(h^2 omega) = Res(h omega)^2.

Consequently

    Tr_{k(P)/F2} Res((h^2+h) omega)=0.

Regular local terms also contribute zero. A global AS representative may have even-order apparent poles, including at places where the cover is unramified. Reduce it locally; the traced residue is unchanged at each place. The global residue theorem then proves that the sum of the traced residues of the reduced polar parts is zero. This does not assume that an arbitrary given cover has a globally reduced defining function.

The trace is essential. An untraced residue in k(P) is not generally invariant under h^2+h.

## 2. RR sufficiency is exact over F2

Put A=sum_i m_i P_i and N=deg A. The full space V_A of polar parts bounded by A has F2-dimension N. Since N>0 and E has genus one, l(A)=N. The principal-part map therefore embeds L(A)/F2 as an (N-1)-dimensional subspace of V_A.

Define Lambda(v)=sum_i Tr Res(v_i omega). Its kernel contains this image by the residue theorem. Lambda is nonzero: writing omega=(b_{i,0}+b_{i,1}t_i+...)dt_i, its value on a t_i^{-1} at one point is Tr(a b_{i,0}); b_{i,0} is nonzero and the finite-field trace pairing is nondegenerate. Thus ker Lambda also has dimension N-1, proving equality with the image.

An admissible reduced tuple is therefore realized by a global f with those exact polar parts and no other poles. Its nonzero odd leading pole cannot be an AS coboundary even after extending constants. The resulting degree-two separable cover is geometrically connected, has precisely the prescribed branch locus, and has exact jumps m_i. Normalizing and taking the smooth projective model gives the curve meant by the theorem.

This argument proves existence of at least one such cover, not uniqueness of a cover realizing the tuple.

## 3. Counts and zero cases

At a point of degree d and jump m, the number of reduced tuples with nonzero leading coefficient is

    (2^d-1) 2^{d(m-1)/2}.

If at least one m_i>=3, its coefficient a_{i,1} is unrestricted independently of the nonzero leading coefficient. The nonzero functional Tr(a_{i,1}b_{i,0}) is balanced. Exactly half of all tuples satisfy Lambda=0, proving the first formula.

If every m_i=1, use the character (-1)^{Tr(a b_{i,0})}. Its sum over nonzero a is -1. Character orthogonality gives

    N_admissible = (product_i(2^{d_i}-1)+(-1)^s)/2.

This vanishes exactly when s is odd and every d_i=1. Therefore the stated branch-degree/jump-pattern exception is correct, conditional on selecting distinct points that actually exist on E. Numerical degree lists alone do not supply those points. The assertion is about the existence of a coefficient choice; an individually prescribed tuple can fail the residue condition even in a feasible pattern.

The s=0 case is separate. There are nontrivial etale covers, and the displayed branch-data argument should not be presented as their enumeration.

### Cover counting counterexample to stronger wording

For a global f realizing any admissible ramified tuple, f and f+1 have identical polar data and define different covers over F2. There is also a nonconstant unramified twist: z^2+z=x is etale over E. Indeed, with t=x/y at O, the curve equation gives

    x = t^{-2}+t^{-1}+x^{-2}.

Thus x is AS-equivalent to a regular function at O, and it is regular elsewhere. It is not globally an AS coboundary, even over Fbar2: an identity x=h^2+h would force h to have its only pole a simple pole at O, impossible on an elliptic curve. The same argument applies to x+1.

Hence f, f+1, f+x, and f+x+1 are four distinct AS classes with identical reduced polar data. In fact these exhaust the unramified-twist fiber, because H^1_et(E,F2) has dimension two: one constant direction and one Frobenius-fixed H^1(E,O_E) direction. No cover-count claim is needed for the proposed result.

## 4. Genus construction and its limits

At O, v(x)=-2 and v(y)=-3. For every integer g>=3,

    z^2+z=x^{g-3}y

has one pole, of odd order 2g-3, and is geometrically connected. Its different has degree (2g-3)+1=2g-2. Riemann-Hurwitz over the genus-one base gives genus g exactly. In particular every g=3,...,131 is realized as an abstract quadratic cover of E.

A ramified genus-two quadratic cover would require different degree two, hence exactly one rational jump-one branch. The residue criterion excludes this. Unramified geometrically connected double covers have genus one and are a separate possibility.

Use wording such as “quadratic candidates for the sign quotient.” These equations do not establish that any candidate is the sign quotient of a degree-131 S_131 cover with the frozen Jacobian/Weil data. Nor does the classification automatically apply to the trace-0, trace-1, or trace-2 alternative elliptic complements from PR #159.

## 5. Sign conductor and the sharp equality case

Let C->E be the hypothesized separable degree-n cover and work in its arithmetic Galois closure. Let V be the characteristic-zero natural permutation representation and epsilon=det(V) its sign character. At each place P, use the same inertia filtration I_j for both representations. For every subgroup H,

    codim(epsilon^H) <= codim(V^H) = n - number_of_H_orbits.

The first inequality holds because a nontrivial determinant implies a nontrivial action. The Artin conductor formula has nonnegative weights |I_j|/|I_0|, so a_P(epsilon)<=a_P(V). The permutation conductor-discriminant identity identifies the global degree of a(V) with the different degree of C/E, namely 260. For a ramified sign cover D/E the quadratic conductor-discriminant identity gives deg a(epsilon)=2g(D)-2. Thus

    sum_P deg(P)[a_P(V)-a_P(epsilon)] = 2(131-g(D)).

This is an argument inside the common Galois closure; D need not be a quotient of C. An arithmetic sign character that is purely a constant-field character is unramified and does not yield a geometrically connected D over F2, so it must not be included in the ramified case.

If g(D)=131, the global nonnegative sum is zero, hence every ramification-group contribution vanishes. At any ramified P, nontrivial I_0 has codim(V^{I_0})>=1. Equality forces codim(V^{I_0})=codim(epsilon^{I_0})=1. It therefore has exactly one orbit of size two and all other orbits singleton. Faithfulness of the natural permutation action forces I_0 to be C2 generated by that transposition. Every nontrivial higher inertia group is the same C2. There is no additional ramification with trivial sign.

The sharp corollary is correct as a necessary local condition. Its converse is not an existence theorem. For g(D)<131, the exact total slack is 2(131-g(D)); allocations across places must still satisfy all actual inertia-filtration, arithmetic, and global constraints.

## Sources checked

- Kato, Leal, Saito, *Refined Swan conductors mod p of one-dimensional Galois representations*, Section 3.3.2, equation (12): traced residue is Cartier-invariant. https://doi.org/10.1017/nmj.2019.13
- Booher and Cais, *a-Numbers of Curves in Artin-Schreier Covers*, local Cartier formula (1-4), Riemann-Hurwitz (1-1), and local different computation around (3-2). Only these standard local facts are used here. https://arxiv.org/html/1807.10313v3
- Cais and Ulmer, *p-torsion for unramified Artin-Schreier covers of curves*: checked the primary abstract/version record; the explicit cohomology discussion is in the earlier version. The optional twist-fiber statement above is independently derived from the AS exact sequence, not attributed to inaccessible full text. https://arxiv.org/abs/2307.16346

The existence/count/equality deductions above were checked algebraically in this review. No novelty or formal-verification claim is made.

# A unique dyadic tangent at every positive rational resonance

Assume even h≥2. Take a positive rational a, y=a/log 2, and
D=D_a from [the carry theorem](energy_carries.md). Let s=1−β
and N=2^n. There is a nonzero locally finite measure T_y with

    T_(y,n)(A) = N^D M(y+A/N),        T_(y,n) → T_y vaguely,
    T_y(2A) = 2^D T_y(A).

The convergence means convergence against continuous compactly
supported tests, with no subsequence choice. It is specific to
dyadic magnification. Furthermore the functions

    G_n(x) = N^(D−s) ∫_[0,x] e(−Ny t) dH(t)

converge locally uniformly on x≥0 to a nonzero continuous function
G with G(2x)=2^(1−D) G(x). Here e(t)=exp(2πit). We prove that
the real part of G has a strictly positive integral on every
[0,X], X>0. We do not assert that G has no individual zeros.

Write a=p/q in lowest terms. We may assume q odd by multiplying
a by a power of two, since M(2A)=2^s M(A) and D is unchanged.
Indeed T_(2y,n)=2^(s−D) T_(y,n+1). We will prove the physical
limit first, then recover G for every a.

## A representation with fixed integer differences

Use the notation of [the physical comparison](energy_period.md).
In the measure M_L on the right of (1) of [the resonance proof](resonance.md),
split u=(i+U)/2^L and v=(j+V)/2^L. For integer d define the
measure on pairs of projective rows

    Ω_(L,d) = ρ^(−L) ∫ B(z) Σ_{i−j=d} π_z(i)π_z(j)
                         δ_(z_i,z_j) dσ₂(z).

Indices are length-L words, z_i is the terminal row, and B=D_row²/R
uses the original row norm D_row, distinct from the exponent D.
The mass is uniformly bounded by Cauchy–Schwarz and the
[squared mass estimate](energy.md). In Ω_(L+1,d) the part with
the same first bit in the two words equals Ω_(L,d), since

    B(z) π_z(i)² = ρ π'_z(i) B(z_i)          for a single bit i

and σ₂ is stationary for the quadratic transitions. Thus Ω_(L,d)
increases to a finite measure Ω_d in total variation. Since M_L
converges vaguely to M, this gives the exact representation

    M = R(b) Σ_{d∈ℤ} ∫ w(X)² δ_((d+U−V)/((1+X)log 2))
                    dπ_z(U) dπ_v(V) dπ'_b(X) dΩ_d(z,v),

where b=ℓ_1 and w(X)=(1+X)^(−α). Only finitely many d meet any
compact interval. This step takes the limit in L before any
magnification at y.

For fixed starting rows it remains to study

    2^(nD) E [ w(X)² ψ(2^n (c+Y)/(q(1+X)log 2)) ],
    c=qd−p,          Y=q(U−V)−pX,                              (1)

where the three independent laws start from arbitrary rows and
are of types π,π,π' respectively. For ψ continuous and compactly
supported this expression is uniformly bounded by stationary
domination and [the circle estimate](energy_carries.md).
We show that it converges for every starting triple.

## A transfer restricted to interior carries

Use the finite states −q<c<p+q with digit-triple transitions

    c ↦ 2c+q(i−j)−pk.

Track also the three projective rows updated by i,j,k. Define P
by summing over transitions staying in the interior with their
three conditional probabilities multiplied together, and then
multiplying by 2^D. The probabilities use the current rows in
the order of (1). Thus P is a positive operator on continuous
functions of the state and rows.

We first have 0<c₁≤P^n 1≤c₂ uniformly in n and the starting
point. For the upper bound, a path of length n ending at carry
c' has prefix value T_n≡c' modulo 2^n in [the carry notation](energy_carries.md).
The stationary probability is O(2^(−nD)) by the interior
correction estimate there. Sum over finitely many c' and use
uniform domination of conditional rows.

For the lower bound start at zero. The stationary congruent
triples at length n have total probability comparable to
2^(−nD). Add their fixed-length prefix corrections to make
exact words. By [the finite joining argument](energy_carries.md)
one may prepend to each corrected word an exact word of bounded
length so its probability from the prescribed rows is at least
a fixed fraction of the original stationary word probability.
Indeed take the three left matrices in that compactness argument
to be rank-one matrices with the prescribed unit rows. The
product of the resulting matrix norms with degrees 1,1,2 is
comparable to the numerator of the row probability. All added
lengths are bounded, and the original words are recoverable
from their last n digits. Exact paths stay interior at every
step. Hence Σ_{j=0}^J P^(n+j) 1≥c₃ at zero for some fixed J.
The upper bound gives P^(n+j) 1≤c₂ P^n 1, proving the lower
bound there. Each interior carry reaches zero by one of the
fixed-length suffix corrections, of uniformly positive
probability. These paths stay interior since the remaining
suffix must cancel the current carry exactly. For the finitely
many shorter times use their initial segments.

The powers P^n f are equicontinuous for each continuous f. For
a Lipschitz f lift it to a function on three rows homogeneous in
their norms with degrees 1,1,2, using D_row,D_row,√R respectively.
Extend by zero when a row vanishes. On bounded sets this is
Lipschitz by changing one argument at a time and comparing
normalized representatives as in [quadratic mixing](energy_profile.md).
After a word, factor out each matrix norm with its degree.
The lifted difference at two unit starting triples is bounded
by their distance times C_f times the product of those norms
with degrees 1,1,2. The sum of these products over the allowed
words times (2^D/(λ²λ₂))^n is bounded by the same stationary
comparison as in the upper bound. This gives equicontinuity.
Uniform approximation and power boundedness give the general case.

## Simultaneous contraction of triples

First, powers of A_0 after scalar normalization tend to a
nonzero rank-one matrix with image spanned by a column u_*.
Indeed use the [centered polynomial transfer](real_rotations.md)
with h=2d₀. The modes −d₀,…,d₀−1 form an invariant space for
L_0 by halving frequencies. On that space the matrix is A_0
up to the sign (−1)^d₀. On the larger space in that proof, L_0/Λ
is power bounded and has only the simple peripheral eigenvalue
one. To see this, divide a peripheral eigenfunction by the
positive eigenfunction F. As in the mixed-block argument,
maximal modulus propagates to a dense set. The quotient f has
constant nonzero modulus and f(x)=γ f(2x) by continuity.
At zero γ=1. Density of the preimages then forces f constant.
Power boundedness excludes Jordan growth. The limiting rank-one
projection remains nonzero on the smaller invariant space because
it contains 1 and L_0^n 1 is comparable to Λ^n.

For any two starting triples at carry zero we need an exact word
making all six row evaluations on u_* nonzero. As in
[the joining proof](energy_carries.md), vanishing of the product
of these evaluations on all exact words would extend to their
group by Cayley–Hamilton, now on six tensor factors. It suffices
to find a group element avoiding all six zeros.

Write T=A_1 A_0^(−1). The third projection of the group contains
all A_v with code divisible by q, by the leading-zero construction
in the joining proof. It contains T^q as well. To verify this
use the residue graph i ↦ 2i+b modulo q. Choose words W_i from
zero to i and V_i from i to zero, empty at zero. For j=2i+b,
the third group contains

    A_(W_i) A_b A_(W_j)^(−1)

by dividing the two closed-word matrices for W_i b V_j and
W_j V_j. These elements telescope along walks, also for reversed
edges using inverses. The walk consisting of edge 1 followed by
the inverse of edge 0 adds 1/2 modulo q, so q repetitions close
at zero and give T^q. For q=1 both generators are available
directly.

The images of u_* under this third group span the column space:
otherwise a nonzero annihilating row contradicts the residue-zero
row span proved in the joining argument. Choose an element L
in the projection with L u_* nonzero at polynomial evaluation
at one. The [single Jordan block formula](multiplier.md) implies
that for any nonzero row z the leading row of (−1)^j z T^j
is a nonzero multiple of evaluation at one. Thus T^(qj)L for
large j makes both third-row evaluations nonzero. Lift this
element to the triple group and absorb its matrices into the
starting rows.

The triple group contains (g T^k g^(−1),g T^k g^(−1),Id)
for arbitrary g in the original matrix group by the two exact
digits 000 and 110. The same choice as in the joining proof
handles **four** first and second rows simultaneously: for
v_*=(z−1)^(h−1) choose a word L' with L'v_* nonzero at one,
then choose g=T^j L' making every one of the four rows nonzero
on g v_* by the leading-row formula. For large k use that the
leading column of (−1)^k T^k g^(−1)u_* is a nonzero multiple of
v_*. This leaves both third evaluations unchanged. The group
argument now proves existence of the desired positive word.
Following it with repeated 000 brings all corresponding row
pairs arbitrarily close together.

For arbitrary starting carries first take fixed equal-length
paths to zero. The subsequent word just proved brings the two
resulting triples together. A common subsequential Cesàro limit
of P^n 1 averages is a continuous strictly positive function h₀
with P h₀=h₀ by equicontinuity, the uniform bounds and telescoping.
The operator f ↦ P(h₀ f)/h₀ is Markov with equicontinuous powers
on each continuous test. The [extrema argument](multiplier.md)
applies. Along a subsequence take limits of maximizing and
minimizing points. For each fixed length, every allowed path
from either limit point has weight bounded below in its carry
component, so the earlier iterates at its endpoint approach the
respective limiting extrema. Choose the two equal-length paths
above with close endpoints. Equicontinuity forces the limiting
extrema to agree. Consequently P^n f converges uniformly for
each continuous f.

## Endpoint states and evaluation of the tangent

Enlarge to the closed carry range [−q,p+q]. No path exiting
this range can return. At its endpoints only the single loops
100 and 011 respectively stay in range. For the normalized
operator on this closed range the block on the endpoint states
has powers bounded by C(2^D·32/81)^n by the
[single-word estimate](energy_carries.md). This decays
exponentially. In block form the operator is

    [ P  J ]
    [ 0  B ]

with P on the interior and B on the endpoints. The off-diagonal
block at time n is Σ_{j<n} P^(n−1−j) J B^j. Its action on
each continuous test converges by the uniform bounds on P,
summability on the right and convergence for fixed j. This
proves convergence and power boundedness on the closed range.

Choose L fixed with 2^L>2q(log 2) sup{|t|:t in supp ψ},
taking the zero test separately. In (1) stop after n−L digits.
For a contribution the current integer carry must be in the
closed range since the remaining Y' lies in [−p−q,q] and
|carry+Y'|<1. This also excludes starting states outside the
range. Freeze X in w and the denominator at its first j digits,
for fixed j≤n−L. This changes (1) by a quantity tending uniformly
to zero as j grows: the test arguments are bounded wherever
either test is nonzero, their difference there is O_ψ(2^(−j)),
and the normalized surviving mass is bounded by the closed
operator bound times 2^(LD).

For fixed j condition on those initial digits of all three
coordinates. Apply n−L−j steps of the closed transfer to the
terminal test obtained by averaging

    2^(LD) w(x_j)² ψ(2^L (carry+Y')/(q(1+x_j)log 2))

over the three remaining conditional tails, where x_j is the
frozen endpoint. Include the initial path weights multiplied
by 2^(jD). The terminal test is continuous in the rows by the
uniform continuity of the path laws and product approximation.
It is independent of n. The proved convergence and then the
uniform freezing estimate give convergence of (1).

Integrate in the fixed representation, using its uniform bounds.
This gives vague convergence to a positive measure T_y by local
boundedness and the Riesz representation theorem. The rational
power estimate gives T_(y,n)([−R,R]) ≍ R^D for fixed R>0
once n is large. Smooth majorants and minorants at comparable
radii give T_y([−R,R]) ≍ R^D. In particular the limit is nonzero.
Shifting n gives the dyadic scaling law.

## Partial Fourier integrals

For all n,R>0 one has T_(y,n)([−R,R])≤C_y R^D. At R below
a fixed multiple of N this is the rational estimate. At larger
R use [centered growth](energy_gap.md) and D>s. Put
K_x(v)=∫₀ˣ e(tv) dt. By the [Fourier inversion argument](optimal_decay.md)
for intervals and evenness of M,

    G_n(x) = ∫ K_x(v) dT_(y,n)(v).

Indeed M(y+dv/N) scaled by N^s is M(Ny+dv). The kernel tails
beyond R≥1 cost O(R^(D−1)) uniformly by dyadic shells since
|K_x(v)|≤C/|v|. On compact v intervals vague convergence with a
continuous cutoff is uniform for x in compact intervals by a
finite net. Hence G_n converges locally uniformly to ∫K_x dT_y.
Splitting the difference kernel at 1/|x−x'| gives uniform
Hölder exponent 1−D. Scaling gives G(2x)=2^(1−D)G(x).

Finally, for every X>0,

    (2/X) ∫_[0,X] Re G(t) dt = ∫ X (sin(πXv)/(πXv))² dT_y(v) > 0

with upper endpoint X on the left. This is the triangular
identity, using the continuous value at zero. Positivity follows
from the mass bound near zero. Thus each interval (0,X) contains
an open set of fixed cutoffs attaining the sharp ray order along
all sufficiently large dyadic scales.

## Reproduction

Run `node check_rational_tangent.cjs`. For 34 coprime pairs
1≤p≤8 and odd 1≤q≤9, the test checks 7,070 ordered joins
through zero and 68 boundary loops. Over 2,560 finite terminal
laws it compares 70,510 bins to full enumeration, including
17,330 positive bins reached from interior starts at or beyond
a boundary. The independent digit weights are (1,2), (1,3)
and (1,25). This exercises the indexing and boundary arithmetic
and does not test asymptotic mixing numerically.

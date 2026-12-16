# Attainment of the uniform Fourier exponent

Assume even h≥2 and use the [optimal exponent notation](optimal_decay.md).
Then for every X>0,

    F_X(ξ) ≤ C_X (1+|ξ|)^(−(D_*−s)).

Thus the supremal exponent itself works. There are only finitely
many minimizing slopes in [1,2]. More generally **each rational**
in that interval is a strict local minimum of the concentration
exponent d(a), with the relative topology at the endpoints.
This does not locate the minimizers or give a computable separation
between them.

We first prove a fact about measures on the circle. Write T for
doubling, e(t)=exp(2πit), and B(t,r) for a closed ball. Entropies
are in bits. We use the standard variational principle for a
continuous map of a compact metric space, ergodic decomposition,
the ergodic theorem and the Shannon–McMillan–Breiman theorem.
For doubling the binary partition is generating, with terminating
expansions used at dyadic points.

## Convolution powers of a positive-entropy law

Let ν be a doubling-invariant ergodic probability of positive
entropy, and let 0<D<1. For sufficiently large l the law
(ν ∗ ν̃)^{∗l}, with reflection denoted by a tilde, is a mixture
of ergodic doubling laws of entropy strictly greater than D.

Here is a proof that allows a nonergodic product. For a sample
x of ν let p(x) be the conditional probability of its realized
first digit given Tx. Then ∫−log₂ p dν is the entropy, since
conditioning one digit on successively longer futures gives
the entropy rate. The probability of its realized L-digit word
given T^L x equals ∏_{j<L} p(T^j x) almost surely by the
backward chain rule and invariance. By the ergodic theorem this
tends to zero. Consequently the probability of futures for
which the conditional word law has an atom larger than 1/2
tends to zero too. It is bounded by twice the probability of
actually drawing such an atom.

Choose ε small, L large enough that this exceptional probability
is below ε, and an integer b≥L so large that

    (1−2ε)(b−L−1) > b D.

Take 2l independent samples and project by the sum of the first
l minus the sum of the others modulo one. Decompose the joint
law into ergodic components for simultaneous doubling. Almost
every component has each marginal ν by extremality of ν.
Moreover, given the joint future (T^b x_i)_i the first b-digit
blocks still have their original independent conditional laws
in almost every component. Indeed the invariant sigma algebra
is contained modulo null sets in this future sigma algebra:
an invariant event agrees with its pullback by b iterations.
The product conditional kernel therefore disintegrates unchanged,
as can be checked on the finitely many blocks and a countable
generator for the future. Independence of the futures within
a component is not required.

Call a coordinate good when its last L bits in this block given
the future have maximum probability ≤1/2. Its failure probability
in a component is at most ε by the marginal assertion and
stationarity. With probability at least 1−2ε at least l coordinates
are good. Regard the block indices as elements of ℤ/(2^b).
For fixed b,L there is θ<1 bounding the modulus of the transform
of any good block law at all characters of order ≥2^L. Indeed
modulus one would require support on one coset of the kernel,
fixing all last L bits. Compactness gives the strict uniform bound.

The first b bits of the projected sum are the signed sum of the
blocks modulo 2^b plus a carry determined by the joint future.
By Fourier inversion, when at least l coordinates are good,
its conditional maximum atom is at most

    2^(L−b) + θ^l,

since at most 2^L characters have smaller order. Choose l large
so this is at most 2^(L−b+1). Conditional entropy is then at
least b−L−1. The entropy of the projected block conditioned
on its own future is no smaller on average than when conditioned
on the joint future. It equals b times the projected entropy
rate by the backward chain rule. Thus the projected component
has entropy greater than D. It is ergodic as a factor, proving
the assertion.

## Maximal concentration cannot persist on a set of positive entropy

Let ω be a probability on the circle with nonnegative Fourier
coefficients and ω(B(0,r))≤C r^D for 0<r≤1. For fixed A,c>0
consider the compact forward invariant set

    S = {t : ω(B(T^i t,A 2^(−n))) ≥ c 2^(−nD)
              for all integers i≥0, n≥1}.

Closedness follows from upper semicontinuity for closed balls.
If nonempty, S has topological entropy zero. Suppose otherwise
and choose an ergodic probability ν supported there with positive
entropy by the variational principle and ergodic decomposition.
Let f_n be the convolution of ω with the periodic tent of height
2^(nD) and radius 2A 2^(−n), for n large. This tent is a
multiple of an interval autocorrelation. The Fourier coefficients
of f_n are nonnegative and summable. Therefore

    0≤f_n(t)≤f_n(0)≤C',             ∫ f_n dν ≥ c/2.

The last inequality uses the half-height core. Applying Jensen
with Fourier weights normalized by f_n(0) gives for every l≥1

    ∫ f_n d(ν ∗ ν̃)^{∗l} ≥ (∫ f_n dν)^(2l) / f_n(0)^(2l−1).

Indeed the left side is the sum of the Fourier weights times
|ν̂(k)|^(2l). This positive lower bound is independent of n.

Choose l by the preceding lemma. On each projected ergodic
component of entropy h₀>D choose D<d<h₀. By Shannon–McMillan–
Breiman the union of depth-n bins of mass exceeding 2^(−nd)
has component mass tending to zero. Its contribution to the
integral tends to zero by uniform boundedness of f_n. On the
other bins integrate the tent first against the restricted
component. At most O_A(1) bins meet each tent, so the integral
is O_A(2^(−n(d−D))). Now use bounded convergence over components,
contradicting Jensen. This proves the zero entropy claim.

## A rational slope under perturbation

Use the independent laws κ,κ,κ₂ for U,V,X₀ and the maxima C_n(a)
of [the concentration argument](optimal_decay.md). Fix any rational
r=p/q in [1,2] with p,q positive and coprime. Put D=D_r and let
ω be the law of Y=q(U−V)−pX₀ modulo one. We know

    ω̂ ≥ 0,   ω(B(0,δ)) ≍ δ^D,   C_n(r) ≍ 2^(−nD),   0<D<1.

The [tent bound](optimal_decay.md) gives the upper estimate for
ω at every center. Constants below can depend on this fixed r.
We claim, uniformly over 1≤|b|≤2 and a=r+b 2^(−k) in [1,2],

    C_(2k)(a) = o(2^(−2kD)).                                   (1)

Suppose instead that along an increasing sequence of k some
windows of radius B^(−2), B=2^k, have mass at least c₀ B^(−2D)
with centers t and slopes a of this form. Use length-k prefixes
I,J,K of U,V,X₀, leaving tails U',V',X'. Keep all prefix triples
meeting the window. Every continuation then lies within 7/B
of t for the form U−V−rX₀ by the diameter bound and |a−r|≤2/B.
Weight the selected prefix triples by B^D times their stationary
probabilities. The total is bounded since C_k(r)≤C B^(−D).

A continuation in the original window must satisfy

    dist(q(U'−V')−pX'−y_K,ℤ) ≤ 3q/B,
    y_K = qBt + qbK/B   modulo one.

This follows by expanding the three prefixes, discarding the
integer q(I−J)−pK and allowing for the term qbX'/B. Conditional
tails are dominated by C times the stationary product by
[uniform row domination](energy_period.md). Consequently the
integral of B^D ω(B(y_K,3q/B)) against the weighted triples is
bounded below by a fixed positive constant, by the assumed
window mass. Since this integrand is uniformly bounded, a
positive amount of weight lies on centers satisfying

    ω(B(y_K,3q/B)) ≥ c₁ B^(−D).                                (2)

### The centers are spread out

For any l≤k prescribe the first l digits of K. The first l digits
of I,J must have one of boundedly many integer differences, by
the rational strip of width 7/B. For each difference the sum
of the two prefix mass products is O(ρ^l) by Cauchy–Schwarz.
The prescribed third prefix has mass at most max κ₂(I_l),
where I_l ranges over depth-l bins. The [coefficient estimate](energy_period.md)
gives ρ^l max κ₂(I_l)≤C(4/9)^l. For each such prefix triple,
the remaining conditional rational strip costs O(2^(−(k−l)D))
by stationary domination and C_(k−l)(r), using boundedly many
windows. Thus the weighted mass with these prescribed digits
is at most

    C 2^(−l(log₂(9/4)−D)).

The exponent is positive. Under the map K/B ↦ y_K the preimage
of a radius-2^(−l) arc meets boundedly many depth-l bins, since
q≤|qb|≤2q. Restrict to (2), project to y_K and normalize to
probabilities. The same bound holds for arcs through depth k
with a fixed constant. Any weak subsequential limit therefore
has positive Hausdorff dimension by the mass distribution bound
(use open arcs for passage to the limit).

### Every subblock also has high concentration

Fix i≥0,n≥1 with i+n≤k. If Y modulo one lies in the ball in
(2), partition its three input strings into consecutive blocks
of lengths i,n,k−i−n. For a block of length l beginning after
j digits the corresponding integer combination of normalized
block indices differs modulo one from T^j y_K by at most
(3q+2q+p)2^(−l). Indeed the preceding digits disappear modulo
one and the omitted tail contributes at most (2q+p)2^(−l).
For each admissible block all its infinite continuations then
lie within A 2^(−l) of that center, for fixed A=7q+2p.

The probability of simultaneously satisfying these three block
conditions is at most a fixed constant times the product of
their stationary probabilities by conditioning twice. Empty
blocks cost one. For the outer blocks use the uniform upper
bound at arbitrary centers. Retaining the middle term gives

    ω(B(y_K,3q/B)) ≤ C 2^(−(k−n)D) ω(B(T^i y_K,A 2^(−n))).

Thus the limit measure of centers is carried by the set S
above, using (2), closedness of each constraint and the countable
intersection over i,n. But S has zero entropy. To see the
dimension contradiction directly, in the circle metric an
n-step Bowen ball of fixed radius below 1/4 lies in an ordinary
ball of radius O(2^(−n)), since each successive distance to the
center orbit doubles while it stays this small. Zero topological
entropy supplies subexponentially many such balls to cover S,
forcing Hausdorff dimension zero. This contradicts the arc
estimate and proves (1).

## The uniform endpoint

Let K₀≥1 be the uniform constant in
C_(n+m)(a)≤K₀ C_n(a)C_m(a). By (1), for k sufficiently large
and a as there,

    K₀ C_(2k)(a) < 2^(−2kD).

In particular d(a)>D by the supremum formula, so r is a strict
local minimum. For n≤k, comparison to the rational window after
enlarging its radius by at most 2/B gives C_n(a)≤C 2^(−nD).
For n<2k use at most two such pieces. For arbitrary n repeat
blocks of length 2k and bound the remainder as just proved.
The result is C_n(a)≤C' 2^(−nD) uniformly in a neighborhood
of r, including r itself by its rational estimate.

The minimizers of d form a compact set by lower semicontinuity
and all are rational by [the optimal exponent proof](optimal_decay.md).
Each is isolated by the strict inequality, so there are finitely
many. Use the neighborhoods just obtained at these points.
At each other slope one finite block has K₀ C_l(a)<2^(−lD_*),
persisting on a neighborhood by continuity. A finite subcover
and repetition of these blocks yield

    sup_{1≤a≤2} C_n(a) ≤ C 2^(−nD_*).

The [physical comparison and Fourier shell estimate](optimal_decay.md)
now apply with d₀=D_* itself, since D_*<1. This proves the
endpoint bound. The matching rational-ray lower bound there
shows the exponent is sharp.

## Reproduction

Run `node check_endpoint_decay.cjs` in this directory. On cyclic
groups of sizes 4,8,16,32 the verifier checks 2,400 tent
inequalities, 744 character separations and 52 bounds on
convolution maxima. The finite bound allows low-digit atoms up
to 3/4. Four laws with two fixed low bits exhibit the obstruction
when low digits are concentrated. These examples test the finite
inequalities, leaving the ergodic and compactness arguments to
the proof.

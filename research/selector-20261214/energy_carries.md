# The exact power at each rational resonance

Assume even h≥2. Use the physical measure M of
[the resonance theorem](resonance.md). For each positive rational
slope there is an exponent D with 0<D<1 such that, at x₀ equal to
that slope divided by log 2,

    M([x₀−δ,x₀+δ]) ≍ δ^D

for all sufficiently small δ>0. Dyadic rescaling of the slope
preserves D by M(2A)=2^(1−β) M(A). Thus write the slope after
rescaling as p/q with coprime positive p,q and q odd.

Here is an exact growth-rate formula. Take independent U,V,X with
laws κ,κ,κ₂ as in the resonance theorem. At depth n let I,J,K
be their integer prefix indices, between 0 and 2^n−1. Put

    T_n = q(I−J)−pK,
    E_n = Prob(T_n≡0 mod 2^n),     E_0=1.

Then E_n ≍ 2^(−nD) and

    D = −lim_n (log₂ E_n)/n ≥ 1−β.

The formula also admits finite matrix sums in place of stationary
probabilities. For the logarithmic modes of both normalized
profiles, each fixed residue class contains at least c N^(1−D)
nonzero positive indices in [ηN,N) for all large N, for some
fixed η∈(0,1). This count is a lower bound, with η allowed to
depend on h,p,q and the modulus.

## Comparing word probabilities

For a triple of equal-length words W=(I,J,K), using leading zeros,
write P(W) for its probability. The [spanning comparison](energy_period.md)
for stationary rows gives, uniformly over length n and all words,

    P(W) ≍ (λ² λ₂)^(−n) ‖A_I‖ ‖A_J‖ ‖A_K‖².               (1)

Thus P(WY)≤C P(W)P(Y), and adding words of bounded length at
either end changes P by bounded factors above and below by
invertibility. The constants can depend on fixed p,q,h.
In particular the logarithmic limit may use the sum of the right
side of (1) over the congruence, with any fixed operator norm.

Since q is odd, for fixed K the difference of I,J is prescribed
modulo 2^n. By Cauchy–Schwarz its probability is at most the sum
of the squared κ cylinder probabilities, O(ρ^n). Also, by the
[coefficient bound](energy_period.md) on section entries, a
single length-n word has κ mass at most C(2/3)^n and κ₂ mass
at most C(8/9)^n. For the latter use λ₂>λ²/2. In particular

    E_n ≤ C ρ^n,            max_W P(W) ≤ C γ^n,   γ=32/81<1/2.

## Correcting bounded carries

Appending an m-digit triple replaces T_n by 2^m T_n+T_m
where the latter term is the value of the suffix. Stationarity
and the necessary condition on that suffix give E_(n+m)≤E_m,
so the sequence decreases.

For every integer −q<c<p+q we have

    Prob(T_n≡c mod 2^n) ≤ C E_n.                              (2)

Indeed choose one common large length l and a suffix of value
−2^l c for each c. To see existence, choose t in (0,1) with
|pt−c|<q. Take k within q of 2^l t with pk≡2^l c modulo q.
Then (pk−2^l c)/q is a difference of two l-digit indices for
large l. Appending this suffix gives a word counted by E_(n+l)
and costs at most a fixed probability factor by (1).
Monotonicity proves (2).

If a length-(n+m) triple is counted, its length-m suffix satisfies
T_m=2^m a for an integer −p−q<a<q. The prefix therefore has
residue −a modulo 2^n. By (1) and (2),

    E_(n+m) ≤ C E_n E_m.

We also need a correction at the other end. Any word counted by
E_n may be prefixed to make its value exactly zero. Choose a
prefix of value −T_n/2^n. Only finitely many integers occur and
each can be written q(i−j)−pk with i,j,k nonnegative by
coprimality. Pad all these prefixes to one fixed length.

## Joining exact zero words

Call a triple word exact if its integer value is zero.
Concatenations of exact words are exact. We show there is a
finite collection of exact words Z, allowing the empty word,
such that for every two triples W,Y there is a choice with

    P(W Z Y) ≥ c P(W) P(Y).                                  (3)

First fix three nonzero rows r_i and three nonzero columns x_i.
We claim that some exact triple has all three evaluations
r_i A_(Z_i) x_i nonzero. Work temporarily in the group generated
by the exact triples of matrices. If the product of evaluations
vanished on the semigroup it would vanish on this group. Indeed
it is a matrix coefficient on the tensor product of the three
spaces. Holding the other factors fixed, Cayley–Hamilton for
one invertible tensor matrix extends vanishing from nonnegative
powers to all integer powers. Repeat for each position.

The third projection of the group contains A_0 and every A_v
with the binary index of v divisible by q. For the latter prepend
enough zeros to v that p times its index divided by q can be
realized as a difference of indices of the enlarged length, then
remove the extra A_0 powers in the projected group. For the row
r_3, its images by words of index zero modulo q span all rows.
Indeed let V_i be the spans for words with index i modulo q.
Then V_i A_b ⊆ V_(2i+b). Strong connectivity and invertibility
give equalities as in [the routing proof](resonance.md).
The single-block matrix T=A_1 A_0^(−1) takes V_i to V_(i+1/2)
modulo q. Invariance under T^q gives invariance under T by
polynomial inversion, and irreducibility gives the assertion.
For q=1 use irreducibility directly. Choose a group element making
the third evaluation nonzero and absorb its matrices into the rows.

For each g in the group generated by A_0,A_1 the triple group
contains (g,g,A_0^s) for some integer s, by the exact digits
000 and 110. It contains (T,T,Id), hence also

    (g T^k g^(−1), g T^k g^(−1), Id).

Write v_*=(z−1)^(h−1) for the eigenvector of T in the polynomial
model. Choose a word L for which L v_* has nonzero evaluation
at one by irreducibility. For any nonzero row r, (−1)^j r T^j
is polynomial in j with nonzero leading row proportional to
evaluation at one. This follows from the single Jordan block
and the [jet formula](multiplier.md). Thus g=T^j L for a common
large j gives r_i g v_*≠0 for i=1,2. For each nonzero g^(−1)x_i
the leading vector of (−1)^k T^k g^(−1)x_i is proportional to
v_* and nonzero. Taking k large makes both first evaluations
nonzero while leaving the third unchanged. This proves the claim
in the group and therefore on the exact words.

For each of three pairs of unit-norm matrices choose a nonzero
row from the left matrix and column from the right. By the claim
there is an exact triple making all three matrix sandwiches
nonzero. Continuity and compactness give finitely many choices and
a uniform positive lower bound on the largest product of sandwich
norms, squaring the third norm. Apply to the normalized word
matrices and use (1), absorbing the bounded lengths. This proves (3).

Prefix-correct words counted by E_n and E_m to exact words.
Join each pair by a choice from (3). For fixed resulting length
the two original words are recoverable, since the correction
lengths are fixed and the middle length is then known. All
resulting words are exact with length n+m+O(1), at least n+m.
Summing, using monotonicity and the bounded number of lengths,

    c E_n E_m ≤ E_(n+m) ≤ C E_n E_m.

Subadditivity of log(C E_n) gives the claimed limit, finite since
the all-zero triple has at least exponentially small probability
by positive transitions. Iterating the two inequalities at
multiples of n gives E_n ≍ 2^(−nD). The upper bound by C ρ^n
gives D≥−log₂ ρ=1−β.

## The two boundary carries

Write W(δ)=Prob(dist(q(U−V)−pX,ℤ)≤δ).
A congruence at depth n implies distance at most (p+q)2^(−n).
Conversely for δ=2^(−n) the prefix value must be congruent
to some integer in [−q,p+q]. Indeed the rescaled tail lies
strictly between −p−q and q almost surely. The interior residues
are covered by (2).

For an endpoint c, removing the last digit triple of value t
requires the previous residue to be (c−t)/2 if integral.
Since −p−q≤t≤q, the previous residue is interior or the same
endpoint. Remaining at −q forces 100, and remaining at p+q
forces 011. An initial string of r such removals thus imposes
one fixed length-r suffix. By (1), (2) and the single-word bound,

    W(2^(−n)) ≤ C [γ^n + Σ_{r=0}^{n−1} γ^r E_(n−r−1)].

The r=0 term also covers the interior by monotonicity. But
[the entropy and tent argument](resonance.md) gives
W(2^(−n)) ≥ c 2^(−nd) for some d<1. Hence D≤d, since otherwise
the convolution of the two exponentials on the right would
decay faster even allowing a factor n. Now γ 2^D<1, so the
upper bound is O(2^(−nD)). The congruence lower bound at depth
n plus a fixed number of extra digits gives the reverse estimate.
Monotonicity between radii yields W(δ) ≍ δ^D.

## Physical mass and annular mode counts

The finite [routing construction](resonance.md) bounds M of
a ball about x₀ of radius Cδ from below by c W(δ). For the upper
bound repeat the [physical measure comparison](energy_period.md)
with a=p/q. In the depth-L decomposition of M_L, writing i,j
for the prefix indices, the window requires

    |q(U−V)−pX + q(i−j)−p| ≤ 2q(log 2)δ.

There are boundedly many differences i−j. The conditional tails
and X are dominated by the stationary product up to a constant,
so each probability is at most C W(2q(log 2)δ). The squared
prefix sum cancels ρ^(−L) as before. Passing to the limit by
a smooth majorant gives the desired two-sided estimate for M.

Use the periodic measure ν and one-sided Fejér argument of
[the period proof](energy_period.md), now at t₀=log₂ x₀.
The mass within radius s there is comparable to s^D by the
smooth change of variable. For every nontrivial shift j/m the
other slope (p/q) 2^(−j/m) is irrational, so its mass is
O(s^(1−ε)) for any fixed 0<ε<1−D. Hence the projected kernel
sum at N has real part at least c N^(1−D).

Remove terms with 0≤k<K for K=⌈ηN⌉. Their kernel with weights
1−k/N is bounded by C min(K,1/dist(t,ℤ)) by partial summation.
Integration over the core of radius 1/K and successive dyadic
shells costs O(K^(1−D)) at t₀ and O(K^ε) at the other centers.
Choose η>0 sufficiently small and then N large. The remaining
sum still has magnitude at least c' N^(1−D). Each term is
uniformly bounded and vanishes unless the corresponding mode
of the normalized energy profile is nonzero. This proves the
claimed annular count, also for the compensated profile by
its nonvanishing mode multiplier. No estimate for arbitrary
short annuli or individual coefficients is asserted.

## An explicit length bound and finite checks

The joining words in (3) can be chosen of length at most
(p+2q−1)h³−1. Track the integer carry c starting at zero with
transition c ↦ 2c+q(i−j)−pk on digit triple i,j,k. Keep only
states −q<c<p+q and accept at zero. No exact word is lost,
because with s digits remaining its current carry equals
−T_s/2^s for that suffix.

For each digit triple form a block matrix with block
A_i ⊗ A_j ⊗ A_k on each allowed transition and zero elsewhere.
Start with the tensor of the three test rows in state zero
and use the tensor of the columns supported at state zero.
An evaluation is the product of the three tests on an exact
word, zero on any other word. The span of rows reachable by
words of length at most l stabilizes at the first plateau
since it is then invariant under all digit matrices. Starting
in dimension one, this happens by length (p+2q−1)h³−1.
The joint nonvanishing proved above therefore has a witness
within that length, which suffices in the compactness argument.

Run `node check_energy_carries.cjs`. For coprime 1≤p≤8 and
odd 1≤q≤9, the script checks 888 prefix and suffix corrections
of length seven and 2,048 integral transitions. It compares
triple enumeration with cyclic autocorrelation at depths 1
through 5 and h=2,4,6,8, checking 8,432 residues including 680
zero residues. These examples weight the first two indices by
absolute polynomial coefficients and the third by their squares.
They test the carry arithmetic and do not numerically determine D.

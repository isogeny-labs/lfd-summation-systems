# A bound independent of the rational denominator

Use the [endpoint notation](endpoint_limits.md) with q=2^m.
Here t is a **real** parameter. All arguments of C_m are
reduced modulo q. Define

    J_m(t)(x,y) = W_m(x) C_m(⌊tx⌋−⌊ty⌋) W_m(y),
    j(t) = lim_m ‖J_m(t)‖₂^(1/m).

**Theorem.** This limit exists and is invariant under
negation and doubling. It satisfies

    j(1) = Λ,    j(t) ≥ G/2,    j(t) = G/2 for irrational t.

If t_m→t then limsup ‖J_m(t_m)‖₂^(1/m) ≤ j(t). In particular
j is upper semicontinuous everywhere and continuous at every
irrational. Here G=λ²λ₂ is the normalization in the
[energy formula](energy_carries.md).

For rational w=a/b with b positive odd, a allowed to be
even, the actual rate satisfies

    R(1+q w)^m ≤ √((⌈|w|⌉+4) ‖K_m‖₂ ‖J_m(w)‖₂).                 (1)

Consequently if w_m→t in the real topology, with each w_m
rational of odd denominator, then

    limsup_m R(1+2^m w_m) ≤ √(Λ j(t)).                           (2)

No height condition on the rationals is needed. At a signed
power of two the upper bound is Λ. At any irrational t it is
√(Λ G/2). The same statements apply along subsequences of m.
They do not by themselves place either bound below R(31).

## The two Gram matrices

Let D be the nonperiodic correlation of W_m extended by zero
to the integers. Its periodization is C_m. Work with carries

    min(a,0)−b < s < max(a,0)+2b.

Starting at (x,s)=(0,0), take target ax+s in units of 1/b.
With next word y and correlation words I,J the transition is

    q u = ax+s+b(y−I+J),    next state (y,u).

The interval is invariant. The word terms lie between
q−1 times the endpoints, and adding s keeps the total
strictly within q times those endpoints. By splitting into
rows as in the [exact endpoint bound](endpoint_rows.md#an-upper-estimate-on-each-exact-sequence),
R(1+q w)^m is at most the norm of the transfer with entries

    W_m(x) W_m(y) D((ax+s+by−qu)/b).

Here D vanishes on nonintegers. Interior word weights are
v_m and the end factors do not affect the rate. Equivalently
use the [target comparison](neighborhoods.md#two-submultiplicative-bounds)
to start at zero. This transfer is F*H. Use the vector supported
at bi with value W_m(i). The columns of F and H translate
that vector by ax+s and qu−by, with weights W_m(x) and W_m(y)
respectively.

For H*H fix two word indices. The block in the carry indices
has every row and column sum at most the corresponding entry
of K_m. Indeed nonzero entries require the carry difference to
be divisible by b since q is a unit modulo b. The resulting
sum is part of the periodization of D. The block norm bound
applied to the vector of input block norms gives ‖H‖₂²≤‖K_m‖₂.

For F, partition the columns by r=(ax+s) mod b. Their output
spaces are orthogonal across residues. Within a residue write

    ax+s = r+b(⌊wx⌋+d),    bd = (ax mod b)+s−r.

For fixed r the right side lies between min(a,0)−b+1−r
and max(a,0)+3b−2−r. There are at most ⌈|w|⌉+4 possible
integers d. At fixed r,d there is at most one column per x.
Its family has Gram matrix dominated entrywise by the
corresponding principal submatrix of J_m(w), since D≤C_m.
Summing the positive output operators within each residue
and taking the maximum across residues proves (1).

## Combining widths

Each J_m(t) is the Gram matrix of cyclic translates of W_m
by ⌊tx⌋, weighted by W_m(x). For any partition of the columns
of a matrix Z, the norm of Z*Z lies between the largest and
the sum of the norms of its principal blocks for that partition.
This follows by summing the corresponding positive operators
in ZZ*.

Take an integer B≥1 and |t|≤B. Write N_m(t)=‖J_m(t)‖₂. We claim

    N_(m+n)(t) ≤ 2(2B+5) N_m(t) N_n(t).                          (3)

Fix high words X,Y and split each argument into low m and
high n bits. Use

    ⌊t(x+qX)⌋ = q⌊tX⌋+p_X(x),     p_X(x)=⌊tx+q{tX}⌋,

where braces denote the fractional part. Each low correlation
pair i,j satisfies

    δ = (p_X(x)−p_Y(y)−i+j)/q  integral,    |δ|≤B+2.

Bound the norms by products of the two shorter norms.
The high correlation is C_n(⌊tX⌋−⌊tY⌋+δ). Allowing the sum
over all these offsets independently bounds the full block
entrywise by the product of

* the low matrix W_m(x) C_m(p_X(x)−p_Y(y)) W_m(y), and
* the sum of the high correlations times W_n(X) W_n(Y).

The low matrix is a cross Gram. Each of the two families
splits in two according to the rounding bit in
p_X(x)−⌊tx⌋−⌊q{tX}⌋, or its Y counterpart. On each part
the extra shift is constant. The partition bound and
Cauchy–Schwarz give a low norm at most 2N_m(t).
For each fixed δ the high matrix is a cross Gram with a
common translation on one side, of norm at most N_n(t).
Entrywise domination of nonnegative matrices implies norm
domination. Applying the high sum to the vector of input
block norms proves (3).

Thus j(t)=inf_m (2(2B+5) N_m(t))^(1/m) by subadditivity.
For fixed d and t' close enough to t, the changes in
⌊t'x⌋ at width d are either all in {0,1} or all in {0,−1}.
Partitioning by that change gives N_d(t')≤2N_d(t).
Take B bounding the convergent sequence and split width m
into blocks of d and a remainder. The finitely many remainder
norms are uniformly bounded, for instance by the sum of their
diagonal entries. Equation (3) gives

    limsup_m N_m(t_m)^(1/m) ≤ (4(2B+5) N_d(t))^(1/d).

Let d grow. The same bound holds for limsup j(t_m). This
proves the two upper semicontinuity assertions and (2).

## Scaling and the irrational value

Negating t changes the shifts, after reflection, by at most
one rounding bit. Partitioning by this bit and reversing
the argument gives j(−t)=j(t). Clearly J_m(1)=K_m.

Appending a bit at either end multiplies W by a factor
between 1/√2 and √6 by the singular value bounds on A₀,A₁.
In the correlation each low index has two high lifts, giving

    C_m(s) ≤ C_(m+1)(s) ≤ 12 C_m(s)

for every integer s. Split the indices of J_(m+1)(t) into
2x and 2x+1. Split the odd indices again by the bit
⌊2tx+t⌋−⌊2tx⌋−⌊t⌋. In each part the extra shifts cancel
and the Gram block is at most 72 times the corresponding
block of J_m(2t) entrywise. The even block is at least half
J_m(2t). Thus

    N_m(2t)/2 ≤ N_(m+1)(t) ≤ 216 N_m(2t),

proving invariance under doubling.

For a lower bound, test the matrix of weighted translates
against the input vector W_m/‖W_m‖₂ and the constant output
unit vector. Squaring gives

    N_m(t) ≥ (Σ v_m)(Σ W_m)² / q.

Its m-th root tends to G/2 by the [word weight formula](energy_carries.md).
For the upper bound take t>0 by sign symmetry and use
the positive test vector W_m in J_m(t). Its image divided entrywise by W_m is

    Σ_x v_m(x) C_m(⌊tx⌋−⌊ty⌋).

For each summand with I−J=⌊tx⌋−⌊ty⌋+kq the point
((I+{tx})/q,J/q,x/q) lies in the three corresponding
dyadic boxes and on U−V−tX=k−⌊ty⌋/q. Only boundedly many
k occur at fixed t. Thus the sum is bounded by a constant
times the [real strip maximum](neighborhoods.md#two-submultiplicative-bounds).
For irrational t the strip rate is G/2, giving equality.
For nonzero rational t this also shows j(t)≤R(r), where
r is its ratio of absolute odd parts after dyadic scaling.

## Scope of the bound

For signed ratios r=1+2^c w, one may take any 1≤m≤c
in (1) with multiplier (r−1)/2^m. In particular if
|r−1|→∞ and |w|≤B, use m=min(c,⌊log₂|r−1|⌋).
The new multipliers have absolute values in [1,max(B,2)].
Subsequences therefore give the upper bound
√(Λ max j(t)) with t in that compact interval. The maximum
exists by upper semicontinuity.

A small real multiplier can still be problematic. If
0<w<1/q then all shifts vanish and N_m(w)=(Σ v_m)².
The fixed-width estimate is weak there. The argument also
does not give a uniform constant for unbounded |w|.

## Reproduction

Run `python3 -B check_real_rows.py`. The [checker](check_real_rows.py)
enumerates 430,560 branches with integer translations including
even numerators and negative signs. It checks both Gram estimates,
112,896 two-width comparisons with integer brackets, and 43,704
matching real and modular entries on residue classes as used in
the [twisted comparison](twisted_rows.md).

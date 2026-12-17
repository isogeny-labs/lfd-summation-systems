# How much register information defeats the restricted comparison?

Consider either exact endpoint sequence and the existing
[eight-change weights](exact_obstruction.md). The following
test decides exactly when a block comparison can reuse
representatives to sustain the high-growth restriction.
It applies to **arbitrary binary linear observations**, even
parities mixing digits across the register. The result gives
a necessary condition for the upper proof. Escaping this
restriction does not establish an upper bound.

## Setup and conclusion

Fix c, cutoff D>8 and block length M. Put n=c−D−1.
Take 1≤M≤n and 8≤E≤n. At each boundary allow the table
to see the carry, all digits through D, and Qx, where x
is the vector of the remaining n digits, lowest first.
The row space R of Q over the binary field contains the
top E coordinate forms. The table can use these observations
in any way. Retain the [block hypotheses](exact_obstruction.md#reachable-blocks-of-arbitrary-fixed-length),
including testing all input rays at each reachable starting
decomposition. The scalar weight product is still V(t).

Restrict the carry u to zero or one and fix all digits
through D to zero. A label is (u,Qx). Call a nonempty
set of labels **closed** if each has a reachable representative
such that the low digits through D stay zero for M steps and
every branch ends at a label in the set. A single starting
representative must work for all branches. A different
representative of the terminal label can be used for the
next block.

**Theorem.** With a closed set the comparison cannot certify
a rate at most 31029/1250. Write r=dim R. The smallest rank
that can avoid all such closed sets is

    r₊ = E + floor((n−E)/M),
    r₋ = max(E, min(r₊, n−M)).

Use r₊ for the positive sign and r₋ for the negative sign.
For example, at M=1 the positive sign requires all n digits
of linear information. The negative sign requires at least
n−1. These thresholds are sharp for the existence of a
closed set, with explicit coordinate observations attaining
them. For a particular Q, the following test is exact.

## Dual test

Let T shift right M bits, U be the space of arbitrary
insertions in the top M places and W₀ the span of the
bottom M coordinate forms. Write T* for the dual shift
left with truncation. Starting at W₀, iterate

    W_(j+1) = W₀ + T*(W_j ∩ R).

These spaces increase by inclusion and stabilize in at
most n strict increases. Denote the result by W and put
C=W∩R. A closed set exists exactly when

1. every form in C vanishes on U, and
2. for the negative sign, r<n−M.

Indeed, during the block the register has zero digits through
D, including at the end, exactly when the lowest M digits
of x vanish. The remaining vector at the end is Tx+z with
z in U. Each z occurs, since k xor ε is an arbitrary bit
at each step. The carry follows the [restricted operator](exact_obstruction.md#restriction-and-lower-bound).
The [prefix construction](exact_obstruction.md#reachable-blocks-of-arbitrary-fixed-length)
reaches both starting carries for every nonzero register.
For a zero register the positive sign reaches both carries.
The negative sign reaches u=1 after a suitable prefix, but cannot reach u=0. To see
reachability of u=1 here, take B=2^c, N=B² and K=N−1.
Then (1−B)K=N(1−B)+(B−1). Set I=B−1, J=0.
The terminal target is 1−B and the top c digits of K
complement to the zero register. Zero triples may be
prepended to align the prefix.

All representatives chosen in a closed set annihilate W₀.
If they annihilate W_j, then for each f in W_j∩R the
terminal value f(Tx+z) must be zero. It agrees with the
value at the next representative since f belongs to R.
Varying z shows f kills U and f(Tx)=0. This proves the
induction to W_(j+1) and the necessity of condition 1.

Now assume condition 1. Put X=W^⊥ and K=ker Q. Then

    TX+U ⊆ C^⊥ = X+K.

Indeed every f in C kills U and T*f belongs to W.
Thus for every x in X and every input z the terminal vector
has a representative in X with the same observation.
Furthermore T* is injective on C and its image is disjoint
from W₀. Hence

    dim W = M + dim C,    dim(W+R) = M+r,
    dim(X∩K) = n−M−r.

For the positive sign use all labels from X with both
carries. For the negative sign with n−M−r>0, every such
label has a nonzero representative, since adding a nonzero
element of X∩K preserves both membership and observation.
This proves sufficiency.

## The negative sign at equality

It remains to rule out any closed set when condition 1
holds and r=n−M. Here X+K is a direct sum. Let P project
this sum onto X along K. The representative in X is now
unique, and its evolution is

    x′ = A x + Pz,    A = PT on X.

This system is controllable. To prove it, let L be the
span in X of all A^j Pz for j≥0 and z in U. If L is
proper, its nonzero annihilator in the dual of X is
invariant under A*. Every functional on X can be lifted
to R, since X∩K=0. The different lifts differ by C.
Define the degree of a nonzero form as its greatest
occupied position, and give zero degree −∞. For each
functional choose a lift of minimum degree.

Among nonzero functionals annihilating L choose one whose
minimum degree is largest, say j, with lift f. As f kills
K, it agrees with fP on X+K. It kills U since PU lies in
L. The composition with A has a lift g of degree at most
j by invariance and maximality. On X this composition is
also represented by T*f. Thus

    T*f − g = w₀ + T*h,    w₀ in W₀, h in C.

But f−h is another lift of the chosen functional. It has
degree at least j and kills U. Therefore T*(f−h) has
degree at least j+M, whereas g+w₀ has degree at most
max(j,M−1). This contradiction proves L=X.

Some finite number b of powers, from 0 to b−1, already
span X on PU. From any x one can therefore choose b
successive inputs to cancel A^b x and reach zero.
First force carry zero in a preliminary block by using
i=1 and k=0 throughout. Then i=1 maintains carry zero
for every k in the steering sequence. Closure would require
a representative with x=0 and u=0, impossible for the
negative sign. This proves necessity of condition 2 even
for mixed parity observations.

## Sharp ranks

Write a=floor((n−E)/M), b=r−E. Suppose b<a. For j≤b,
W_j is supported on the first (j+1)M positions, which
avoid the top E. Thus C_j=W_j∩R has dimension at most b.
In the increasing chain from C_(−1)=0 through C_b some
C_j equals its predecessor. Then W_(j+1)=W_j, so C=C_j
is supported on the first jM positions, disjoint from U.
This proves condition 1 at all ranks below r₊.

At rank r₊ add the coordinate forms at positions M−1,
2M−1, …, aM−1 to the mandatory top E. Continue this
progression through the top E, including its first member
M−1 even if a=0. The dual iteration reaches every member
with index below n. The last is in the top M, violating
condition 1. This proves sharpness for the positive sign.
For the negative sign condition 2 supplies the additional
cutoff n−M. When that cutoff is smaller, any allowed
rank at least n−M suffices to avoid closure. This gives r₋.

For coordinate observations there is also a direct test.
Condition 1 holds just when every residue class of indices
modulo M contains an unobserved position. In the dual
iteration the first M positions are available, and each
observed position propagates availability M places farther.
Reaching an observed top-M position is equivalent to
observing a complete progression.

## Consequence and limit

For a closed set, project each label to the carry and
the top eight digits. The M-step branches and normalized
weights project to exactly the M-fold restricted operator.
The departing pattern is zero at both boundaries. Pull back
the lower functions to these labels and apply the [positive
interpolation argument](exact_obstruction.md#why-block-tests-still-fail)
on this finite set. The certified growth exceeds 31029/1250,
contradicting any upper comparison at or below that rate.

The rank bound does not extend to arbitrary nonlinear
labels. In addition to the top E bits, record the least
index of a set bit of x, using n for the zero vector.
This needs at most ceil(log₂(n+1)) extra bits. Every
nonzero allowed representative has least index at least
M. The least index drops by exactly M on every branch
until the low-zero requirement fails. From zero, a
nonzero insertion forces a nonzero vector. Resetting to
the same label cannot change that index. Thus no closed
set exists with this label, even though no upper bound
has been established with it.

For M=1 and 1≤m=n−E≤2^E even **one extra bit** can
defeat closure if its position depends on the top word.
Take a cyclic binary de Bruijn sequence of order E. Its
successive E-bit words v₀,…,v_(2^E−1) each occur once,
with the outgoing digit at the low end. Start with v₀=1.
At word v_j for 1≤j≤m (indices modulo 2^E) observe
position m−j of x. The positions requested at other
words can be arbitrary. This is a well-defined rule
since the m specified words are distinct.

From any label we can force the top word to v₀ in E steps.
Now follow the cycle. The low bit of v₀ is one. The next
label observes that bit at m−1. Each subsequent step observes
it one place lower, so any choice of representative must
retain it. At step m, bit zero is one, which is forbidden.
Thus a uniform linear rank requirement would be false for
these observations. The argument does not give an upper
certificate based on the switched bit.

## Reproduction

Run `python3 -B check_linear_observations.py`. The
[checker](check_linear_observations.py) builds the dual spaces
by elimination and independently deletes labels with no
witness whose children all survive. The direct calculation
uses all inserted words, all carry outcomes and both signs.

For each toy top length E=1,2, take every linear observation
space with zero through five additional digit positions
and every block length from 1 to n. There are 465 spaces
per E. All 5,326 and 6,256 comparisons agree, including
both minimum ranks in every case. Seven examples with E=8,
each at four block lengths and both signs, add 56 checks.
The switched-bit test checks the forced paths for all
m=1,…,256 with E=8 and runs the independent deletion
algorithm on the smaller orders E=2,3.

# Both exact endpoint sequences are separated at every remaining delay

**Theorem.** At h=2, for both choices of sign and every c≥20,

    R(1±2^c) ≤ 9929/400 < 3500/141 < R(31).

This closes the entire range 20 through 9030 that remained
after the [direct tests](signed_parent.md#direct-checks) and
the [earlier tail estimate](effective_delays.md). The proof
also works above 9030 without a change of constants. Together
with the [comparisons at smaller delays](thirteenth_slope.md#the-first-endpoint-deviations)
and [their extensions](folded_delay.md), both exact sequences
are now accounted for, including earlier ranked terms. In
particular R(1±2^c)≤9929/400 for every c≥7.

The proof uses the [positive signed parent](signed_parent.md)
and nine steps of the transfer. For every c≥16 the original
parent fails the difference comparison after six steps. We
make no assertion of minimality for nine.

There is also a [finite agreement bound](#other-multipliers)
for other odd multipliers. The [full-octave theorem](full_thirteenth.md)
combines this exact-sign result with two more tests for the
other multipliers.

## The table and the symmetry

Use the [queue](signed_queue.md#from-the-queue-to-local-matrices)
with sign bit ε, carry s and c-bit word w, oldest first.
Use the **unnormalized** ray transfer A of the parent proof.
Divide each form by its two positive ray gauges. Equivalently,
each interpolation coefficient is multiplied by the child
gauge divided by the parent gauge. Denote this conjugated
operator by L. In this section the parent has coefficients

    h(w) = tr(J^ε H F_w).

The ray and carry indices are implicit. The auxiliary J is
diagonal with signs, F₁=J F₀ J, and F_w is the ordered product.

Average H with the table obtained by negating s, reflecting
both ray indices by negation modulo 128, exchanging the two
quadratic diagonals and conjugating each auxiliary matrix
by J. This is exact in the [preparation](prepare_signed_difference.py),
which stores the sum with divisor 2·10¹². The new parent is
the average of the original test and its reflected version
on the complemented word. Indeed J F_w J complements every
bit, and J commutes with J^ε. The two positive tests have
the same bounds from the parent proof. The change of quadratic
coordinates there turns reflection into a sign on the second
coordinate. The top entry (F_w)₀₀ is unchanged.

This symmetry commutes with L. Complement i,j,k, the oldest
bit and the carry sign in the queue recurrence. The child
carry changes sign, the appended bit is complemented, and
the column maps are conjugated by coordinate exchange.
The reflected mesh and gauges agree by the preparation checks.
Thus for words P b W with |P|=9 it suffices to check b=0
and both ε. Complementation also changes P and W, both
of which range freely. Hereafter H,h mean the averaged test.

## Exact difference before rounding

Put λ=9929/400. For each bit b let B_b act as the queue step
on local coefficients, multiplying a child matrix on the left
by F_k. Specifically take both i,k, put

    j = (s+1+k−b−i) mod 2,  s' = (s+1+k−b−i−j)/2,

interpolate both linear images with digits i,j, and pull back
the quadratic form by digit k. The last operation on (a,b',c')
is (a+2b'+c',−2b'−2c',4c') at zero and
(4a,−2a−2b',a+2b'+c') at one. This step includes the gauge
ratios. By the trace identity in the queue proof,

    C₀ = (λ H F₀ − B₀ H)/25,
    C(P) = 25^(−9) B_P C₀,
    tr(J^ε C(P) F_W) = 25^(−10) ((λ−L)L⁹ h)(P 0 W).

The order of composition puts the oldest bit outermost.
The [grouping identity](signed_parent.md#grouping-the-remaining-prefixes)
combines P and s at depth d into x=s−value(P), with
−2^d≤x≤1. At d>0 use x in place of s−b in the update.
The two child groups for a fixed k depend only on x and i.
The verifier retains three groups per layer and verifies
their tags before use. There are 514 groups at depth nine,
each with 8,256 unordered ray pairs.

## Controlling all suffixes

For any real quadratic input change coordinates by the
matrix with columns (16,16)/17 and (10,−10)/17. Restrict
the new input to the unit circle. Its evaluations, up to a
common positive factor, are linear combinations K of the
three matrices a,b,c' in C(P), given by

    256 K = 64(1+u)(a+2b+c') + 80v(a−c') + 25(1−u)(a−2b+c').

Here u and v are the cosine and sine of twice the angle.
Checking the four corners (±1,±1) of the enclosing square
is sufficient by affinity.

For one corner it remains to check tr(J^ε K G)>0 where
G=F_W and |W|≥m, initially m=10. Write the blocks of G/G₀₀
as in the [product proof](signed_queue.md#uniform-control-of-the-remaining-word),
with off-diagonal vectors y,x and lower right block yxᵀ+E.
The [parent check](check_signed_parent.py) puts y in U times
the unit ball and x in V times that ball. These shapes are
symmetric, and V commutes with the lower signs of J. With
the same 1+11 split of K, a sufficient test is therefore

    K₀₀ > ‖V K₁₀‖ + ‖K₀₁ U‖ + ‖V K₁₁ U‖_F + e(m) ‖K₁₁‖_F.

This is Cauchy–Schwarz, unchanged by the twist. The bounds
on ‖E‖_F for lengths **at least** m, in thousandths for
m=0 through 10, are

    3317, 2276, 1559, 1064, 719, 463, 321, 214, 144, 99, 68.

The [bounds checker](check_difference_bounds.py) tests
all 16,383 products through length 13, including lengths
12 and 13 in the final bound. For longer words remove
four initial bits. The derivative factor at most .8 from
the product proof preserves the bound by induction.

If a test is inconclusive and m>0, split by the first bit t
of W and test K F_t at m−1 for both t. A failure at m=0
would reject the certificate. The longest split in this run
used seven bits. An exploratory variant starting at m=8
failed to certify some rows. Such a failure gives no reverse
inequality. The direct tests already handle c=18,19.

## Integer error budget

All quantities below refer to the [C++ checker](check_signed_difference.cpp)
with the supplied preparation. The auxiliary factors and
shapes use divisor 10⁷. The F matrices have absolute row
sums below 2.17 and column sums below 2.22. U,V have both
sums at most .5,.65 respectively.

**Transfer.** One tick is 2⁻⁵⁸. The initial H conversion
truncates toward zero. For each k there are at most eight
terms across the two i choices. The product of the two
interpolation weights, including gauges and division by 25,
is rounded down to ticks. Their integer sum is below .218
in real units. Thus the exact sum is below .219. The
maximum entry error is amplified by at most
2·.219·4·2.17 < 4 in the exact step, including both k.

Every stored input has magnitude at most four. Evaluating
on stored inputs, eight coefficient errors and one truncation
cost at most 33 ticks before each quadratic pullback. Applying
both pullbacks and auxiliary products costs at most
33·2·4·2.17+1 ticks, including the final truncation.
At depth zero also allow four ticks for propagation of the
initial conversion and 2.22+1 for the parent product and
its truncation. Thus 640 ticks suffice locally. Through the
initial difference and nine steps the bound is

    640(4¹⁰−1)/3 = 223,696,000 ticks per entry.

The weight construction uses Python integers. The C++
blend numerator is bounded by 4·.218·2¹¹⁶. The pullback
entries are below 4·.218·4·2⁵⁸. The auxiliary products,
even with the factor 9929 on the parent term, fit signed
128-bit accumulators. The checker tests the stored range
before narrowing.

**Corner evaluation.** The unit is now 2⁻³⁸. The absolute
coefficient sum in K is at most three, and conversion costs
one further unit. The entrywise absolute sum of G/G₀₀ is at
most (1+√11·.26)(1+√11·.25)+11e(m) < 4+11e(m). Thus at
m=10 the normalized trace error is below 4096 units. This
is the initial cost carried by the scalar tests.

Each multiplication by a shape or F_t truncates with error
at most one unit per entry. For the two single-sided blocks
allow √11 each in norm. For the double product allow
11(1+.5), using the column sums of U. The total is below
25. For a split, the ratio (F_t G')₀₀/G'₀₀ is below 1.023
for every remaining product G', by the first-row check and
‖y‖<.25. Hence a cost h can be replaced at the child by

    ceil(1.023 h) + 4 + ceil(11 e(m−1)).

The first term changes the normalization of the inherited
error. The others cover truncating K F_t. In particular
the recursive checks retain strict inequalities.

Before each step the matrix entries are bounded by 2³⁶
integer units. Each dot product before division is bounded
by 2³⁶·22,200,000 < 2⁶³. Including the leading identity
coordinate the two shape multiplications do not increase
the maximum absolute entry. For norms the checker floors
each entry after division by 256. The square sum is at most
121·2⁵⁶ < 2⁶³. It verifies an upper square root by integer
squaring, adds 4 or 11 for the norm of the discarded parts,
then rescales. The floating square root is only a proposal.

## Consequence for rates

The full run passed **4,243,584** rows and **51,273,108**
scalar nodes, counting both children of each split. Therefore
L¹⁰ h ≺ λ L⁹ h on every word at each c≥20. The positive
definite test L⁹ h bounds the exact column sums by induction
using [convexity on the exact sums](reverse.md#the-exact-recurrence).
Both axes occur, and the zero-target comparison suffices.
Taking growth rates proves the theorem.

## Other multipliers

For either σ=±1 and c≥16, put r=1+2^c w with w any odd
2-adic unit. If w≡σ modulo 2^n with

    n ≥ 3000c + 1,300,000,

then (1+10⁻⁸) R(r) < 11493/463 < R(31).
There is no height restriction. For c≥5000 the earlier
[three-window bound](three_windows.md) suffices already
at n=5000 when w differs from σ. Hence **16,300,000 bits
of agreement suffice uniformly** for all c≥16, including
exact equality.

To see this, max_T S_n(r,T) agrees with the same quantity
at r₀=1+2^c σ and bounds R(r)^n above. For c=16 through
19 the [two-bit guard](attainment.md#a-two-bit-inequality-for-rational-rates)
bounds this maximum by (36/121)(2¹⁹+3) λ^(n+2) < 2²⁷ λ^n.

For c≥20, each new bit on the left multiplies the auxiliary
top entry by a factor in (.977,1.023) by the first-row
estimate. In ordinary quadratic coordinates the averaged
parent after removal of the gauges lies between
.025·.977^c I and 3·1.023^c I. Indeed the squared singular
values of the coordinate change are 512/289 and 200/289.
At each k the sum of gauged ray weights before division by
25 is below 25·.219. The sum of the two digit pullbacks of
I has largest eigenvalue 10. Thus L I ≤ 54.75 I. Iterating
the difference inequality gives

    L^n h ≤ λ^(n−9) L⁹ h ≤ 3·1.023^c λ^(n−9) 54.75⁹ I.

At depth zero the two ray norms divided by the two gauges
cost at most 8·360², since each gauge is in [.5,1]. At
the start on unit axes the cost to restore the gauges and
scale down the rays is at most 1/360². Allow eight choices
of basis columns and twice the target-zero sum. This gives

    max_T S_n(r₀,T) ≤ 16·8·120 (54.75/λ)⁹ (1.023/.977)^c λ^n
                     < 2²⁵ (1023/977)^c λ^n.

For ρ=(11493/463)/(λ(1+10⁻⁸)) the first three binomial
terms give ρ³⁰⁰⁰>1023/977 and the first 21 give
ρ^1300000>2²⁸. This proves the assertion.

## Reproduction

Use 64-bit little-endian Linux, GCC, Python, NumPy and SciPy.
The candidate and its prepared form must correspond to the
same run. The first four Python commands verify the product
bounds and parent and prepare the integer comparison.

```sh
python3 -B check_queue_products.py
OPENBLAS_NUM_THREADS=1 python3 -B fit_signed_queue.py /tmp/signed.bin
python3 -B check_signed_parent.py /tmp/signed.bin
python3 -B prepare_signed_difference.py /tmp/signed.bin /tmp/diff.bin
g++ -std=c++17 -O3 -march=native -fopenmp check_signed_difference.cpp -o /tmp/diff
OMP_NUM_THREADS=4 /tmp/diff /tmp/diff.bin
OMP_NUM_THREADS=2 /tmp/diff /tmp/diff.bin --sample > /tmp/rows
python3 -B check_difference_bounds.py /tmp/rows /tmp/signed.bin
```

The final check includes the error constants, the products
through length 13, 27 short prefix rows expanded without
grouping or fixed-point truncation and nine depth-nine
rows with exact angular comparisons. The sample command
also passed a build with undefined-behavior sanitization.

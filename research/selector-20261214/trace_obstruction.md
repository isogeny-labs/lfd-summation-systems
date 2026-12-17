# The second trace exceeds the thirteenth-place cutoff

Use the [trace notation](endpoint_traces.md) and the
[comparison at 31](thirteenth_slope.md#exact-comparisons-at-31-and-33).
The second trace satisfies

    √t₂ > 24.82364 > 31029/1250 > R(31).

Thus a second-trace upper bound alone cannot certify the two
endpoint tails below R(31). The [collision bound](collision.md)
at either multiplier ±1 fails at **every** width, because its
limiting rate is √t₂ and the corresponding upper estimates
are bounded below by that limit. This gives no lower bound
of 24.82364 on Λ or on any individual slope.

More generally the [weighted moment test](holder_moments.md)
has the following necessary conditions for beating R(31).

| Test | Necessary orders |
|---|---|
| Trace upper estimate for Λ | integer order at least 3 |
| Hölder at ±1, arbitrary positive weights | 1.02 < k < 65 |
| Hölder at ±1, constant weight | 1.02 < k < 25 |

Here k is the parameter in the weighted test. Its k=1
case with constant weight gives the second trace rate at ±1.
The ranges are necessary only. Even within them the test
may fail.

## A dual lower bound

At width m write V=Σv_m and omit subscripts on v and C.
For d modulo 2^m read the m bits from low to high. Pad on
the low side with zeros. A change is the exclusive-or of
the current bit with the previous bit. Start with history
h=0 and at each bit with change e multiply by

    1 if e=0,    w_h/100 if e=1,    w=(85,96,90,94).

Then update h to (2h+e) modulo four. Thus the low bit of h
is the most recent prior change. Denote the product by f(d).
Define

    A_m = Σ_{x,y} v(x)v(y) C(x−y) f(x−y),
    B_m(r) = Σ_{x,y} v(x)v(y) f(x−y)^r.

The certificates below give

    liminf A_m^(1/m) > 122.15,
    limsup B_m(2)^(1/m) < 24.2134,
    limsup B_m(101/50)^(1/m) < 24.1946.

Cauchy–Schwarz gives A_m²≤tr(K_m²) B_m(2). Taking roots
proves the claimed bound since 122.15² > 24.82364²·24.2134.

## Numerator carry and symmetry

The numerator uses four words X,Y,I,J with X−Y≡I−J and
the product of squared Frobenius norms on the first pair
and Frobenius norms on the second. Complement Y and J.
This preserves their norms by coordinate exchange, and
the two differences become sums with initial carry one.
Impose a common output digit d. For bits x,y,i,j and
carries a,b the rules are

    a+x+y = d+2a',    b+i+j = d+2b'.

Both final carries are free. Use column variables in the
[four-word recurrence](collision.md#an-integer-upper-certificate-for-t).
Here the first two columns have degree two and the last
two have degree one. The terminal function is the product
of their Euclidean norms raised to those degrees.

Let J₀ exchange the two coordinates. Complementing every
input bit, both carries and the previous digit complements
the output digit, preserving every change and the history.
Conjugation by J₀ interchanges A₀ and A₁. We may therefore
keep the previous digit zero. When d=1, complement both
outgoing carries and apply J₀ to all four updated columns.
In these coordinates d itself is the new change. The state
index is a+2b+4h, initially 3. There are 16 states.

Independently exchanging the two inputs of either addition
preserves its carry. Use unordered ray pairs for the two
linear slots. For the two quadratic slots evaluate a form
on their tensor product in the order 00,01,10,11. Starting
from the identity, the following six-entry representation
is preserved by the paired pullbacks.

    Q = [ a b b c ]
        [ b d c e ]
        [ b c d e ]
        [ c e e f ]

These letters are local matrix entries. Pull back by the
tensor of the two selected digit matrices. Equal input
bits use separate pullbacks for 00 and 11. For unequal
bits the two choices have the same child and their
pullbacks are summed. The simultaneous J₀ action reverses
the entries to (f,e,c,d,b,a). These formulas are tested
against full tensor products on a basis in the
[fold checker](check_trace_fold.py).

## Integer verification on the whole column space

Use the [half-square mesh](reverse.md#the-exact-recurrence)
of radius m₀=144 on the last two columns, with antipodal
identification. On each cone interpolate the tensor entries
linearly in each column separately. Add to the 576 rays
all preimages under both digit matrices, taking one
representative of each direction. The preimages of (x,y)
can be represented by (2x,x−y) and (y−x,2y). J₀ permutes
the original ray directions. The resulting 1,406 rays cut
the fan into cones on which both the parent and the
one-step image are bilinear in the last two columns.
Thus a matrix inequality on all refined ray pairs extends
by nonnegative interpolation. No convexity assumption on
the proposed table is needed for this lower comparison.

The [C++ verifier](check_trace_lower.cpp) first proposes
a table using 60 ordinary floating-point iterations and
30 corrected ones. At the start of the corrected block it
compares the refined image to its interpolation, estimating
a relative deduction at each incident vertex. This step
only generates coefficients. The proof uses the rounded
integers at scale S=10¹⁰ and independently recomputes the
transfer. All 2,658,816 base tensors are positive definite.

At each refined pair let P be the parent and C₀,C₁ the
sums over branches for each output digit before its weight.
All three have the same extra denominator m₀² suppressed.
Test

    Z = 100 C₀ + w_h C₁ − 12215 P.

The verifier divides entries by 2²⁷ with truncation toward
zero and subtracts 4 from every diagonal entry. The discarded
matrix after division has absolute row sums below four.
Hence positive definiteness of the reduced matrix implies
positive definiteness of Z itself. For a matrix Q as above
the alternating line requires d>c. With g=d+c the other
three principal tests on the symmetric subspace are

    a>0,    ag>2b²,    (ag−2b²)f+4bce>gc²+2ae².

These follow by using the basis e₀₀, e₀₁+e₁₀, e₁₁.
All 16·1406·1407/2 = 15,825,936 strict comparisons passed.
On the compact product of four unit circles and the finite
state space the positive interpolated test therefore has
one-step growth uniformly above 122.15. Bound the test by
a constant times the terminal function and iterate. Starting
at the initial state and any four unit columns gives a lower
bound on A_m since Frobenius norms dominate these column
norms. This proves the numerator estimate.

### Arithmetic bounds

Each parent weight sum is at most 2m₀ and each image
weight sum is at most 4m₀. Each digit matrix has maximum
absolute column sum two, so a tensor congruence costs at
most 16 in entry size. For each fixed d there are four
branches. Hence

    |C_d| ≤ 4·16·(4m₀)² S < 2⁶³,
    |Z| ≤ (200·4·16·(4m₀)² + 12215·(2m₀)²) S.

The packed formulas have the same bounds by summing
absolute coefficients. The verifier forms Z in signed
128-bit arithmetic. Reduced entries have magnitude below
2³⁹, and 12·(2³⁹)³ < 2¹²⁷ bounds the cubic comparisons.

## Denominator certificate

For r=2 and 101/50 round each multiplier (w_h/100)^r
**up** to an integer multiple of 10^(−9), by an integer
power comparison. The numerators are respectively

    722500000, 921600000, 810000000, 883600000
    720155414, 920847877, 808294957, 882507215.

Use subtraction directly, with incoming borrow c in {−1,0}
and c+x−y=d+2c'. Keep both previous digits and all four
histories as state choices, starting at (0,0,0) for
(borrow, previous digit, history). Use the tensor product
of the two quadratic columns. The terminal table is the
identity in every state. Let U be the sum of pullbacks
using the integer weight numerators, including 10⁹ for
no change. For F=U^48 Id, the [integer checker](check_trace_denominator.py)
tests every leading principal minor of F and of

    24213400000 F − U F     or     24194600000 F − U F

in all 16 states, as appropriate. The strict upper
inequality iterates since the pullbacks preserve the
positive semidefinite order. The identity is bounded by
a fixed multiple of F, and summing the four basis tensor
evaluations recovers the two squared Frobenius norms.
Dividing by the weight scale proves both bounds.

## Implications for the weighted test

Allow an arbitrary strictly positive function H(x) at
each width. Put r=k+1 and p=r/k with k≥1. The quantity
before the width root in the [Hölder test](holder_moments.md)
is

    M = max_t Σ_x v(x) [Σ_y v(y) C(y−ux−t)^p H(y)/H(x)]^k.

For u=1 take t=0. By Jensen in x with probability v/V,
and then by averaging the ratio H(y)/H(x) with its
reciprocal under exchange of x,y,

    M ≥ V^(1−k) [Σ_{x,y} v(x)v(y) C(y−x)^p]^k.

For u=−1 use t=−1. The argument y+x+1 is symmetric,
so the same averaging removes H. Complementing x now
gives the identical bound. Hölder against f yields

    M^(1/r) ≥ A_m / (V^(1−2/r) B_m(r)^(1/r)).

The denominator is V times an L^r norm under probability
v(x)v(y)/V², hence increases with r. For 2≤r≤101/50
take the largest denominator. With τ=31029/1250 and
λ₂=1+√17 < 5.12311 the strict comparison is

    (122.15/τ)^101 > 5.12311 · 24.1946^50.

Thus even the liminf of M^(1/(mr)) exceeds τ uniformly
in the choice of positive weights in this order range.

### Large orders

For any u choose x maximizing v(x)^(1/k)/H(x), and set
t=−ux. Keeping only this x yields M^(1/r)≥‖g‖_p for
g(y)=v(y) C(y), with counting measure. Apply Hölder to W, C² and g^p with
weights 4, 1 and 3r−3 divided by 3r+2. This gives

    (Σg)^(3r+2) ≤ (ΣW)^4 (Σ C²) ‖g‖_p^(3r).

The rates of Σg and (Σv)(ΣC) are R(1)>25.07 and G<49.6
by the [unit comparison](unit_pruning.md), [lower certificate](minimizer.md)
and [normalization bound](neighborhoods.md#arbitrary-translates-and-rounding).
The rate of ΣW is λ with λ²=G/λ₂<49.6/5.123. Use the
[collision certificate](collision.md) for the rate T<46.485
of Σ C². Thus the lower rate is at least
R(1)(R(1)²/(λ⁴T))^(1/(3r)), exceeding τ for r≥66 since

    (25.07/τ)^198 · 25.07² > (49.6/5.123)² · 46.485.

For constant H choose x=0 and t=0. Jensen in y gives
M≥v(0)(Σg)^r/V. The all-zero weight has rate four, so the
lower rate is at least R(1)(4/λ₂)^(1/r). This exceeds τ
for every r≥26 since 4(25.07/τ)^26 > 5.12311.

## Reproduction

```sh
g++ -std=c++17 -O3 -march=native -ffp-contract=off -fopenmp check_trace_lower.cpp -o /tmp/trace_lower
OMP_NUM_THREADS=4 /tmp/trace_lower
python3 -B check_trace_denominator.py
python3 -B check_trace_fold.py
```

The fold test compares the addition formulation to direct
cyclic sums for two weight tables and every initial padding
through width five. It checks 64 physical digit branches,
1,050 tensor evaluations, 449,376 numerator paths using
both integer norm brackets and 16,368 denominator paths.
The denominator checker also compares its subtraction
recurrence with direct sums through width six.

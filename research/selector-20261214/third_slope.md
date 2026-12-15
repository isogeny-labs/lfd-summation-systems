# The third distinct minimum at h=2

**Theorem.** For every 1<a<2 outside {3/2,5/4},

    d(a) > d(5/4) + log₂(19925/19924).

Together with [the first comparison](reverse.md) and
[the second comparison](second_slope.md), this orders the first
three distinct minima on [1,2]. They occur at {1,2}, then 3/2,
then 5/4. The proof is computer-assisted.

## Reduction and row tests

Use G=λ²λ₂, R(r), F_n and the interpolation operators P_ijk of
[the reverse proof](reverse.md). We show

    797/32 < R(5) < 4983/200,
    R(r) ≤ 4981/200    for odd units r outside {±1,±3,±5}.     (1)

For positive rational slopes, dyadic scaling and the carry theorem
give R(p/q)=G 2^(−d(p/q)) on odd parts. For real irrational slopes
d(a)=1 and G/2<24.8. Thus the ratio (797/32)/(4981/200) yields
the gap in the theorem.

For the first line of (1), take p=5 and q=1. On all six interior
carries the [row checker](check_minimizer.cpp) checks the forms

    32 Lf − 797 f,          4983 f − 200 Lf

for strict positivity at every refined pair of rays. It uses the
same candidate from 48 iterations with mesh radius 160 and scale
10⁸. This proves the strict growth bounds by [cone interpolation](minimizer.md).
An independent Python calculation also verified the weaker
10Lf−249f test on primitive rays.

The checker retains the other lower bounds and also gives R<24.90
for all 210 remaining coprime positive odd pairs p,q≤31 outside
the three centers. It tests 249f−10Lf at scale 10¹¹ and mesh radius
8, trying 12 then 16 if needed. The separate upper test at 5 still
checks 499f−20Lf with the carry-zero condition. For the new high
resolution tests the largest absolute comparison entry is bounded
by (200·72+4983)(6·160)²·10⁸<2^61. The smaller upper meshes obey
the previous bound (20·72+499)(6·16)²·10¹¹<2^61.

## The complete partition

The other two programs use the positive table test (3) of
[the second comparison](second_slope.md#how-the-upper-tests-work)
with threshold 24.905. For the ordinary tests, at modulus M store
the target modulo M/2 and maximize over its two lifts modulo M
before bounding the four child contributions. Each listed
representative also covers its negative by swapping I,J.
The last column bounds the largest ratio within the group.

| M | Representatives up to sign | Mesh radius | Iterations | Upper bound |
|---:|---|---:|---:|---:|
| 32 | 13 | 9 | 26 | 24.885821 |
| 64 | 7, 9, 15, 17, 23, 25, 29, 31 | 9 | 24 | 24.902278 |
| 128 | 53, 61, 63 | 9 | 24 | 24.891179 |
| 128 | 11, 21 | 12 | 24 | 24.899994 |
| 256 | 43, 85 | 12 | 24 | 24.903495 |

Together with ±1 and ±3 modulo 128 and ±5 modulo 32 these
partition the odd residues modulo 256. The latter three families
are handled below, removing only the six exact signed units.
The ordinary upper tests make no assumption about higher bits.

## All three delayed tests

Change sign if necessary and write r=p+2^c w with w odd and
p=1,3 or 5. For p=5 we have c≥5. For p=1,3 we have c≥7.
Write T=s+t+2^c y with 0≤s≤p+1, 0≤t<2^c, y∈ℤ₂. As in the
[previous shift argument](second_slope.md#a-shift-of-c-bits),
the low bits i,j,k require

    T'=(T−i+j+rk)/2,                 j=(T+i+k) mod 2,
    s'=(s+t₀−i+j+pk)/2,             v=(y+wk) mod 2,
    t'=floor(t/2)+2^(c−1) v,        y'=(y+wk−v)/2.

The even numerator for s' gives 0≤s'≤p+1. Set δ_j=t_j xor t_(j−1),
g=(y mod 2) xor t_(c−1) and Δ=k xor g. Then δ'_(c−1)=Δ while
the earlier change bits shift down one place. Store u=s+(t mod 8)
in all three tests. Then j=(u+i+k) mod 2 and

    u'=(u−i+j+pk)/2+4t₃.

The following tests maximize over the additional low bit b and
the prediction g. Each choice applies to all four triples together.
The weight V described in each case multiplies a positive table H
on the stored state and the three column rays. The test bounds

    Σ_(i,k) (V(t')/V(t)) P_ijk H_(child) < 24.905 H_(parent).

Applying this inequality after interpolating the exact child
sums gives F_n≤C_r 24.905^n V H by induction. The depth-zero bound
is possible since for a fixed c the positive factors have positive
minimum. The constant may depend on c. Taking exponential rates
proves the remaining bounds in (1).

### Deviations from 5

Store a=t₃ in addition to u (28 states), and take b=t₄, so a'=b.
Take V=(99/100) raised to the sum of δ_j for 4≤j<c. Its ratio is
(99/100)^(Δ−δ₄) with δ₄=a xor b. This is exactly the delayed test
at 3 from the previous proof with the new coefficient, center and
state range. [check_second.cpp](check_second.cpp) uses mesh radius
12 and 24 iterations. Its largest ratio is below 24.882358.

### Deviations from 1 and 3

Set a=t₃+2t₄+4t₅, b=t₆ and h=δ_(c−1)+2δ_(c−2). The rest of the
child state is

    a'=floor(a/2)+4b,         h'=2(h mod 2)+Δ.

Since 0≤u≤p+8 this gives (p+9)·8·4 states. For each center use
the following positive weights indexed from zero.

    W₁ = (10000,9695,9861,9831,9920,9773,9900,9792)
    W₃ = (10000,9847,9930,9915,9960,9886,9950,9896)
    e_j = δ_j+2δ_(j−1)+4δ_(j−2)
    V = ∏_(6≤j<c) (W_p[e_j]/10000).

The ratio is W_p[2h+Δ]/W_p[e₆]. Here e₆ is determined by a and b.
Indeed the interior factors cancel upon shifting, and this formula
also holds for the single factor at c=7. For each b evaluate both
choices of g using their corresponding h' before maximizing. The
[delayed verifier](check_delayed.cpp) gives the following bounds.

| Center | States | Mesh radius | Iterations | Upper bound |
|---:|---:|---:|---:|---:|
| 1 | 320 | 15 | 42 | 24.901227 |
| 3 | 384 | 12 | 34 | 24.888036 |

All upper tables start at 10⁷ and use integer truncation at
rescaling. The acceptance tests are separate from the iterations.
For ordinary classes and deviations from 5 clear the denominators
as in the [second comparison](second_slope.md#verification-details).
For the two larger tables the division by W_p[e₆] is rounded up.
The maximum numerator including the ceiling adjustment is at most
4·45⁴·10⁷·10⁴+10⁴<2^61. Rescaling and the final comparison use signed
128-bit arithmetic.

## Reproduction

Run in this directory. Use Python 3.9 or later and a C++17 compiler
with signed 128-bit integers. OpenMP is optional. Allow about 1.2 GB
of memory for the largest two tables together.

```sh
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_second.cpp -o /tmp/check_second
g++ -std=c++17 -O3 -fopenmp check_delayed.cpp -o /tmp/check_delayed
OMP_NUM_THREADS=3 /tmp/check_minimizer
OMP_NUM_THREADS=3 /tmp/check_second --third
OMP_NUM_THREADS=3 /tmp/check_delayed --third
python3 check_third_states.py
python3 check_minimizer.py
```

The independent [state checks](check_third_states.py) test all 128
odd residues modulo 256 and 619,008 transitions at the first five
delays for each center, using positive and negative high parts. The
finite estimates at 5/4 from depths 12 and 16 are 0.986335946 in
the entrywise model and 0.987103142 in the column model. The
finite rankings do not enter the proof. No fourth minimum is
identified here.

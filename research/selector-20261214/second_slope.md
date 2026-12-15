# The second minimizing slope at h=2

**Theorem.** The unique minimizer of d on the open octave (1,2)
is 3/2. In fact, for 1<a<2 with a≠3/2,

    d(a) > d(3/2) + log₂(2496/2495).

Together with [the dyadic theorem](reverse.md) this determines
the two smallest distinct exponents. The proof is computer-assisted.
Three integer verifiers and a finite cross-check are listed below.

## Comparisons needed

Use the notation of [the reverse carry proof](reverse.md).
For odd units write R(r) for the growth rate of the maximum
translated cyclic sum S_n(r,T). For positive odd p,q,

    R(p/q) = G 2^(−d(p/q)),        G=λ²λ₂,

where d is extended by dyadic scaling. Interchanging I,J makes
the rate invariant under r ↦ −r. We prove

    25 > R(3) > 24.96 > 24.95 ≥ R(r)   for r outside {±1,±3}.  (1)

The only real slope in (1,2) reducing to unit 3 is 3/2, and
none reduces to unit 1. For irrational real a, the earlier
[projection bound](optimal_decay.md) gives d(a)=1, and G/2<24.8
by [the row estimate](neighborhoods.md#arbitrary-translates-and-rounding).
This yields the stated strict inequality.

**Lower and upper tests at 3.** Use the [cone comparison](minimizer.md)
for p=3, q=1 with interior carries 0 through 3. The updated
[verifier](check_minimizer.cpp) checks 25Lf−624f positive on
the entire row space using a mesh of radius 160 and scale 10⁸.
The existing upper test checks 25f−Lf positive at radius 16
with scale 10¹¹. These give the first two bounds in (1).
Independently of the uniform argument below, the upper tests at
the other 211 non-dyadic odd pairs through 31 were strengthened
to 499f−20Lf positive at (5,1) using radius 12, and now to
249f−10Lf positive elsewhere using radii 8, 12 or 16.
The mesh interpolation, carry-zero bounds and 48 candidate
iterations are unchanged. With integer factors cleared the
entries tested are bounded in magnitude by

    (100·72+2507)(6·160)² 10⁸ < 2^61   for lower tests,
    (20·72+499)(6·16)² 10¹¹ < 2^61     for upper tests.

Products for determinants and rescaling use signed 128-bit integers.

## How the upper tests work

Keep the exact F_n(T;x,y,z) and the positive ray interpolation
operators P_ijk from [the first proof](reverse.md#the-exact-recurrence).
In particular the recurrence reads the low bit first and uses

    T'=(T−i+j+rk)/2,     j=(T+i+k) mod 2.

For each state d and ray triple seek a positive table H and a
factor V(T)>0 depending on the chosen representation of T.
The desired bound on mesh rays is

    F_n(T) ≤ C_r 24.95^n V(T) H_d.                              (2)

For n=0 this holds since for each fixed r the factors range over
a finite positive set. At the inductive step first interpolate
the exact child sums by separate convexity, then apply (2). It
therefore suffices to check, entrywise on each state,

    Σ_(i,k) (V(T')/V(T)) P_ijk H_(d') < 24.95 H_d.             (3)

Each omitted bit may be maximized over, with a common choice for
the whole sum. This tests all targets and does not require convexity
of H. Basis columns are mesh rays up to scale. The resulting bound
on S_n gives (1) upon taking exponential rates.

## Covering the ordinary classes

For the following classes use V=1. With modulus M and representative
r up to sign keep d=T mod (M/2). Allow both lifts L=d or d+M/2
and set d'=((L−i+j+rk) mod M)/2. The higher bits of r and T can
be arbitrary. The [integer tests](check_second.cpp) give the
following strict upper bounds on the ratios in (3).

| M | ±r | Mesh radius | Upper bound |
|---:|---:|---:|---:|
| 16 | 7 | 9 | 24.935094 |
| 32 | 5 | 15 | 24.930134 |
| 32 | 13 | 9 | 24.885821 |
| 32 | 15 | 9 | 24.933003 |
| 64 | 11 | 9 | 24.920288 |
| 64 | 21 | 12 | 24.937817 |

These six classes and the four individual residues ±1,±3 modulo
32 partition the odd units, as can be checked modulo 64. The
program additionally checks ±29 and ±31 modulo 64, overlapping
the next argument at delay five.

## A shift of c bits

Outside the six ordinary classes and the four exact units, choose
the sign so that r=λ₀+2^c w with λ₀ equal to 1 or 3, w odd and
5≤c<∞. Decompose

    T=s+t+2^c y,   0≤s≤λ₀+1,    0≤t<2^c,    y∈ℤ₂.

One may start with s=0. For every such decomposition the next one
is given by

    s'=(s+t₀−i+j+λ₀ k)/2,        v=(y+wk) mod 2,
    t'=floor(t/2)+2^(c−1) v,     y'=(y+wk−v)/2.

Indeed these sum to T' and the even numerator places s' in the
same range. Write t_j for bit j, δ_j=t_j xor t_(j−1), and
b=t₄. At the top of the shifted word the new change bit is

    Δ=δ'_(c−1)=k xor g,          g=(y mod 2) xor t_(c−1).

All other changes shift down one place. Both b and g are fixed
before i,k are chosen. Taking the maximum over the four pairs
(b,g) allows even choices inconsistent with the stored state,
which is safe for the upper bound.

### Deviations from 3

Keep u=s+(t mod 8) between 0 and 11 and a=t₃. There are 24 states.
Then j=(u+i+k) mod 2 and

    u'=(u−i+j+3k)/2 + 4a,        a'=b.

Use V=(197/200) raised to the sum of δ_j for 4≤j<c.
The outgoing change is δ₄=a xor b, and the incoming change is Δ.
The ratio in (3) is therefore (197/200)^(Δ−δ₄). For each b
let L₀,L₁ be the respective k-subtotals before multiplying by
the ratio. Maximizing over g gives

    (197(L₀+L₁)+3 max(L₀,L₁)) · (197 if a=b else 200)/(197·200).

The resulting upper bound is **24.943162** at mesh radius 12.

### Deviations from 1

The [second delayed test](check_delayed.cpp) stores 128 states,

    u=s+t₀,       a=t₁+2t₂+4t₃,       h=δ_(c−1)+2δ_(c−2).

Here 0≤u≤3, 0≤a≤7, 0≤h≤3. Again j=(u+i+k) mod 2. The new state is

    u'=(u−i+j+k)/2+(a mod 2),
    a'=floor(a/2)+4b,       h'=2(h mod 2)+Δ.

Instead of a single count, use a product over four-bit windows.
With W indexed from zero choose

    W=(10000,9704,9861,9841,9930,9773,9910,9792),
    e_j=δ_j+2δ_(j−1)+4δ_(j−2),     V=∏_(4≤j<c) W[e_j]/10000.

After the shift all but the departing and incoming factors cancel.
The departing index e₄ is determined by a and b. The incoming index
is 2h+Δ. Thus the ratio in (3) is exactly W[2h+Δ]/W[e₄], including
when c=5 and the product has a single factor. The two predictions
g must each be evaluated with their own child h' before taking the
maximum. The verified upper bound is **24.938096** at radius 12.

Both factors V can have small minima at large c. The constant C_r
in (2) is allowed to depend on this fixed delay. This completes
the upper proof for arbitrary higher digits, establishing (1).

## Verification details

Each upper table starts at 10⁷ and is rescaled to that maximum by
truncating integer division after each iteration. The ordinary,
delayed 3 and delayed 1 cases use 26, 24 and 36 iterations,
respectively. The final separate test checks strict positivity
and (3). All displayed ratio bounds round strictly upwards.

The ordinary and delayed 3 checker locates the cones by determinants
on the full square and applies each tensor axis separately. After
clearing the fourth power of the mesh radius, intermediate entries
are bounded by 4·60⁴·10⁷<2^49 for ordinary classes and by
4·36⁴·10⁷·200²<2^62 including delay factors at 3. At 1 the checker
rounds the division by W[e₄] **up** before comparison. Its numerator
with the ceiling adjustment is at most 4·36⁴·10⁷·10⁴+10⁴<2^60.
The products for rescaling and checking ratios use signed 128-bit
integers.

The [Python check](check_second_states.py) tests the partition,
63,488 transitions with the full products at delays 5 through 9,
and the four-step finite estimates from depths 12 and 16. Among
the 212 tested interior slopes the first two estimates are
0.983172058 and 0.986335946 for 3/2 and 5/4 in the entrywise model,
and 0.984043976 and 0.987103142 for the column model. The [third comparison](third_slope.md)
settles the ordering at 5/4 separately.

```sh
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_second.cpp -o /tmp/check_second
g++ -std=c++17 -O3 -fopenmp check_delayed.cpp -o /tmp/check_delayed
OMP_NUM_THREADS=3 /tmp/check_minimizer
OMP_NUM_THREADS=3 /tmp/check_second
OMP_NUM_THREADS=3 /tmp/check_delayed
python3 check_second_states.py
```

OpenMP is optional. Use Python 3.9 or later and a compiler with
signed 128-bit integer support.

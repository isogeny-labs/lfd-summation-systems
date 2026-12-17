# Two more complete endpoint delays

After choosing sign, write the odd ratio as r=1+2^c w with
w odd. At h=2 the following rates are **below 9929/400**.

* Every w at c=14,15.
* Both w=±1 at c=16,17.

Thus the [restricted octave theorem](thirteenth_slope.md)
with its original gap applies to every reduced positive odd
pair p,q with p+q<65536. Indeed the remaining excluded pairs
require p≡±q modulo 65536, impossible in that range except at
the retained center p=q=1. The [partition check](check_thirteenth_partition.py)
verifies all lifts modulo 131072. It counts **435,156,651**
pairs below this sum cutoff, including all **217,585,349**
through 32767, by both totient sums and gcd recurrences.
These are infinite-depth comparisons. The two finite model
rankings through 2047 are unchanged.

## Finite deviations at the two lifts

Let n=2^c, p=n±1. Since w≡±1 modulo 4, after a possible
second sign change r is either p or p+2^j z with finite
j>c+1 and z odd. This section treats the latter case.
Use the [common delayed test](fourth_slope.md#a-common-delayed-test)
with q=1, D=c+1, L=1 and W=(10000000,9930000).

Specifically, for T=s+t+2^j y with 0≤s≤p+1 and 0≤t<2^j,
write x=t mod n, u=s+x, a=t_c, b=t_(c+1) and
g=t_(j−1) xor y₀. With S=n+p+1 there are S values 0≤u<S.
The digit h of the second linear slot and the two child indices are

    h=(u+i+k) mod 2,    v=(u−i+h+pk)/2 + na/2,    a'=b.

The product of W[t_l xor t_(l−1)]/10⁷ over c+1≤l<j
loses the factor for a xor b and gains the one for g xor k.
This includes j=c+2. Both b and g are chosen before summing
the four branches. Checking every choice covers overlaps.

Two symmetries reduce the memory needed for the comparison.

1. Complement s,t,y to p+1−s, 2^j−1−t, z−1−y and flip all
   three digits. This replaces T by r−T, reflects all three
   column directions by coordinate exchange J, sends u to
   S−1−u and complements a,b,g. Both changes in the weight
   ratio are preserved. Store a=0 only. When b=1 use S−1−v
   and reflect all three child rays.
2. In the coordinates X,JY,Z the digits are i,1−h,k.
   Exchanging the first two slots and replacing i,h by
   1−h,1−i preserves v and the weights. Store unordered
   pairs of linear rays.

The [integer calculation](check_folded_delay.cpp) uses 32 rays
per slot, with separate grids for the linear and squared slots.
Both contain the axes. Reflection is index negation modulo 32.
On each ray cone use the [upper interpolation](fourth_slope.md#integer-bounds-for-nonuniform-meshes)
at scale Q=2²⁵. For coefficients A,B≥0 the squared slot uses
(A+B)(A f₁+B f₂) by convexity and degree two. The linear
slots use the ordinary conic sum. These bounds use convexity
of the exact sums. The stored table needs no convexity.
Apply ceilings after each blend, squared slot first. The
symmetries concern the exact comparisons, so changing the
order of the two rounded linear blends under exchange is harmless.

For each b sum the two branches at each k to get U₀,U₁.
The largest numerator over g is exactly

    W[0] max(U₀,U₁) + W[1] min(U₀,U₁).

Divide by W[b], round up, then maximize over b. For each
positive integer parent f and resulting upper value G the
reported bound in millionths is the maximum of
floor(10⁶ G/f)+1. All entries are checked after 44 floating
sweeps that only propose f. This gives the common delayed
inequality at each finite j, with an initial comparison
constant allowed to depend on j.

| c | p | Stored entries | Strict upper bound |
|---:|---:|---:|---:|
| 14 | 16383 | 553,648,128 | 24.814789 |
| 14 | 16385 | 553,681,920 | 24.815074 |
| 15 | 32767 | 1,107,296,256 | 24.814896 |
| 15 | 32769 | 1,107,330,048 | 24.815154 |

There are S·528·32 entries. The largest two four-byte
arrays together use 8,858,640,384 bytes. Input entries are
between 1 and 10⁷. The checked stencil sums are at most
9Q for the squared slot and 3Q for the linear slots. Hence
each branch is at most 81·10⁷ and each U at most 162·10⁷.
The numerator with ceiling adjustment is below 2⁵⁵ and the
denominator at least 9930000, so G fits in 32 unsigned bits.
All blend numerators and the final scaled ratio fit in
64 unsigned bits.

## Exact centers

The earlier proof covers c=14. For c=15,16,17 use the
[direct test](tenth_slope.md#exact-centers-through-delay-16)
with 96 linear rays and 52 trial iterations. At each folded
target and unordered ray pair check positive definiteness of
the parent and of 248225 times the parent minus 10000 times
the upper child sum. With B=4·10⁷ the absolute entry bound is

    248225 B + 10000·16·(9B+8) = 67529001280000 < 2⁴⁶.

The signed 128-bit determinant tests therefore fit. The six
comparisons passed 4656·Σ_(c=15..17)(2^c+1) = 1,067,988,624
matrix inequalities. The [target check](check_center_states.py)
checked 1,835,032 unfolded branches.

## Reproduction

Run the large jobs one at a time. The reported bounds are
from GCC on 64-bit Linux. Floating candidate generation may
vary. The exact comparisons enforce the same common cutoff.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp check_folded_delay.cpp -o /tmp/folded
g++ -std=c++17 -O3 -march=native -fopenmp check_two_centers.cpp -o /tmp/centers
export OMP_NUM_THREADS=4
/tmp/folded 14
/tmp/folded 15
/tmp/centers --next
python3 -B check_folded_delay.py /tmp/folded
python3 -B check_center_states.py 15 17
python3 -B check_thirteenth_partition.py
```

The [independent check](check_folded_delay.py) verifies
8,389,312 branches, 15,360 actual target updates and
2,520 comparisons against the unrounded rational expansion.
It also checks 21 sampled outputs of the C++ kernel on a
synthetic table. These checks supplement the exhaustive
integer passes.

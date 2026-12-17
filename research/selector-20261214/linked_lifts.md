# Three integer tests for all nonexact multipliers

At h=2, take r=1+2^c w with c≥10 finite and w odd.
For every w other than exactly 1 and −1 we obtain

    R(r) ≤ 248212/10000.

This includes unrestricted higher digits. We separate the
two lifts of a normalized residue modulo 8 and keep the
earlier second shift for a finite deviation from either sign.

## Two lifts of 5

Suppose w≡3,5 modulo 8. This part works already for c≥9.
Use the [high register proof](tenth_slope.md#one-modular-addition)
at depth three, with M=8, L=5, D=8 and the 32 listed weights.
Write η=w₁ and let W be (−1)^η w modulo 16. Then

| W | Original w modulo 16 |
|---:|---|
| 5 | 5,11 |
| 13 | 3,13 |

Normalize the high coordinate to Y=y if η=0 and Y=−1−y
if η=1. The addition of wk to y adds Wk to Y modulo 16.
The digitwise complement commutes with dropping the low bit.
Thus with P=Y mod 8, μ the next bit of Y, and e=P mod 2,

    P′ = floor((P+8μ+Wk)/2) mod 8,    ℓ′ = e xor k.

The incoming change is ℓ xor e xor k, just as in the
earlier proof. All low updates, the departing pattern and
the telescoping product of weights are unchanged. Choose
the two predictions b=t₈ and μ before the branch sum.
Checking all four choices includes even overlapping windows.

The complement y↦w−1−y acts on Y by Y↦W−1−Y modulo 16
in both normalizations. In particular

    P ↦ (4−P) mod 8,    μ ↦ μ xor [W=13] xor [P>4].

The last term is the borrow into bit three. This accounts
for the modified reflection in the [verifier](check_high.cpp).
It still complements ℓ on the reflected lookup and uses
the exchange symmetry of the linear slots. The old choice
W=M+1 for the original commands retains the earlier reflection.

## Second shift

For w≡1,7 modulo 8, take W=(−1)^η w without truncation.
Because w≠±1 the integer m=v₂(W−1) is finite and at least
three. The [two shifts](tenth_slope.md#two-arbitrary-finite-delays)
apply unchanged with L=6, D=9, the 64 original weights and
second discount 995/1000. This uses c≥10. The [comparison](check_double_shift.cpp)
checks all eight predictions, rounding any discounted arriving
weight up and departing weight down. The initial constants may
depend on both finite delays, while the exponential bound
is uniform. At W=1, m would be infinite and this argument
would fail. The exact sequences need a separate proof.

## Final tests

Use the [matrix inequalities](tenth_slope.md#exact-upper-inequalities)
with common cap 248212/10000. For departing weight B after
any discount, the right multiplier is

    2583 floor(B·248212·104/(10000·2583)).

The numerator is at most 258140480000000<2⁴⁸. The floor is at
most 9993824 and at most B, so it only tightens the inequality.
Using the [earlier interpolation bounds](eighth_slope.md#exact-arithmetic)
gives absolute difference entries at most
7022962028800000000<2⁶³. Products in the determinant test
fit signed 128 bits. The [convexity induction](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
applies separately at each fixed pair of finite delays.

| Test | States | Rays | Positive matrices | Strict comparisons |
|---|---:|---:|---:|---:|
| W=5 | 40,960 | 96 | 190,709,760 | 762,839,040 |
| W=13 | 40,960 | 48 | 48,168,960 | 192,675,840 |
| Second shift | 122,880 | 64 | 255,590,400 | 2,044,723,200 |

All 494,469,120 positivity tests and 3,000,238,080 strict
comparisons passed. The two lift candidates used 56 sweeps each. For W=5 the
48- and 64-ray attempts failed the integer test. This gives
no lower bound on the rate. For the second shift use 64
sweeps on 16 rays and 16 on 64 rays, stopping at a sampled
peak below 24.82095. Only the full integer passes certify
the result.

The [lift sample](check_high_sample.cpp) expands the original
target recurrence at c=15. All 5,898,240 comparisons per
lift matched, with 29,606 and 29,816 positive cases respectively.
The [second shift sample](check_double_sample.cpp) matched
all 35,389,440 comparisons, with 178,901 positive cases.
Both outcomes are intentional in these synthetic tables.
The independent state checks cover 655,360 packed branches
and 444,096 raw transitions per lift. The second shift checks
1,966,080 packed branches and 15,872 and 346,752 transitions
in the second and first registers respectively.

## Reproduction

Run the production checks sequentially. GCC on 64-bit Linux
was used. The old default commands keep their original caps.

```sh
python3 -B check_fourteenth_bounds.py
python3 -B check_high_states.py
python3 -B check_double_states.py
for name in high high_sample; do
    g++ -O3 -std=c++17 -march=native -fopenmp check_$name.cpp -o /tmp/$name
    OMP_NUM_THREADS=2 /tmp/$name lift5
    OMP_NUM_THREADS=1 /tmp/$name lift13
done
for name in double_shift double_sample; do
    g++ -O3 -std=c++17 -march=native -fopenmp -DSELECTOR_FOURTEENTH check_$name.cpp -o /tmp/$name
    OMP_NUM_THREADS=2 /tmp/$name
done
```

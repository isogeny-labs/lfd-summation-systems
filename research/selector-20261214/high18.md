# High-register tests at the eighteenth comparison

Write r=1+2^c w after choosing sign, with c≥16 finite
and w an odd unit. At h=2 the following tests give

    R(r) ≤ 248169/10000    for every w other than 1 and −1.

This bound is uniform over all higher digits and both
signs of w. It does not require that w be rational.

## One more bit in the high register

Use the [two lifts](linked_lifts.md#two-lifts-of-5) at
depth three for the class with normalized multiplier 13.
For normalized multiplier 5 modulo 16, keep one more bit.
At depth d let M=2^d. If η is bit one of w, put
W=(−1)^η w modulo 2M. These are disjoint and exhaustive
within the indicated classes.

| d | W | Original w modulo 32 | Rays | Entries | Comparisons |
|---:|---:|---|---:|---:|---:|
| 3 | 13 | 3, 13, 19, 29 | 48 | 48,168,960 | 192,675,840 |
| 4 | 5 | 5, 27 | 36 | 54,558,720 | 218,234,880 |
| 4 | 21 | 11, 21 | 48 | 96,337,920 | 385,351,680 |

As before, complement the high coordinate y if η=1 and
call the result Y. Write Y=P+Mμ modulo 2M with 0≤P<M.
The update after branch k is

    P′ = floor((P+Mμ+Wk)/2) mod M,      ℓ′=(P mod 2) xor k.

The change entering the weight is ℓ xor ℓ′. Complementing
a target sends Y to W−1−Y modulo 2M. Since W−1≡4 modulo M,
reflection sends P to 4−P modulo M and changes μ by XOR
with [W≥M] xor [P>4]. The latter term is the borrow from
subtracting P. Reflection still complements ℓ, preserving
the change. This proves the [reflected lookup](check_high.cpp)
with the same low state, D=8, L=5 and 32 weights. Both
predictions b and μ precede the branch sum, so every
possible overlap is included.

Use 56 sweeps in each case. The verifier checks all four
choices at each positive matrix. All 796,262,400 strict
comparisons passed. The [eight-ray sample](check_high_sample.cpp)
matched 5,898,240 decisions at depth three and 11,796,480
at each depth-four lift. The respective positive counts
were 29,751, 59,161 and 59,179 on those synthetic tables.
The [state check](check_high_states.py) covers 3,276,800
packed branches and 1,332,288 raw transitions.

## The last nonexact family

For w≡±1 modulo 8 let W be w or −w, chosen to agree
with 1 modulo 8. The exclusion w≠±1 makes m=v₂(W−1)
finite, with m≥3. Apply the [two-shift proof](tenth_slope.md#two-arbitrary-finite-delays)
with D=9, L=6, the same 64 weights and second discount
995/1000. This includes m=3. The two products of weights
are positive for every fixed c,m. The constants used for
the initial comparison may depend on those delays, while
the final rate bound is uniform over both.

The [second test](check_double_shift.cpp) took 64 sweeps
at 16 rays followed by 36 at 64 rays, stopping the search
at a sampled peak below 24.81672. The full integer pass
checked 122,880 states and 255,590,400 positive matrices.
All **2,044,723,200** strict comparisons, eight per entry,
passed. The [independent expansion](check_double_sample.cpp)
matched 35,389,440 decisions with 178,488 positive cases.
The transitions are unchanged from the [earlier check](linked_lifts.md#final-tests).
At W=1 the second shift would be infinite, so neither
exact endpoint sequence is covered by this argument.

## Final arithmetic

Use the [integer comparison](linked_lifts.md#final-tests)
with the tighter right multiplier

    2583 floor(B·248169·104/(10000·2583)),

where B is the departing weight after any discount. The
numerator is at most 258095760000000 and the floor at
most 9992092. Both decrease from the earlier theorem, so
the signed 64-bit and 128-bit bounds apply. Only the full
integer checks establish the rate bound. In particular
24.8169·(1+10⁻⁸)<1762/71.

## Reproduction

Use the following commands alongside the [earlier checks](linked_lifts.md).
The compile flag selects the new cap and preserves the
earlier commands without that flag.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off -DSELECTOR_EIGHTEENTH check_high.cpp -o /tmp/high18
g++ -std=c++17 -O3 -march=native -DSELECTOR_EIGHTEENTH check_high_sample.cpp -o /tmp/highsample18
for arg in lift5mod32 lift13 lift21mod32
do
    OMP_NUM_THREADS=2 /tmp/high18 "$arg" || exit 1
    /tmp/highsample18 "$arg" || exit 1
done
python3 -B -c 'from check_high_states import check; check(4,5); check(4,21); check(3,13)'
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off -DSELECTOR_EIGHTEENTH check_double_shift.cpp -o /tmp/double18
OMP_NUM_THREADS=2 /tmp/double18
g++ -std=c++17 -O2 -DSELECTOR_EIGHTEENTH check_double_sample.cpp -o /tmp/doublesample18
/tmp/doublesample18
```

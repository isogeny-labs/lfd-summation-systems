# Unique rank 22 through odd height 32766

At h=2 keep all irrational slopes and restrict reduced odd
parts x,y of rationals to max(x,y)≤N. For every
4097≤N≤32766 the twenty-second distinct minimum occurs
only at **4097/4096**, with exponent gap greater than

    log₂(248152561/248152500) > log₂(1+2·10⁻⁷).

The largest box contains 217,558,349 coprime positive odd
pairs. On the full octave the two new comparisons exclude
both signs at c=13,14 from rank 22. The delay-14 bound is
too high to compare those signs against 511.

Indeed [the earlier comparison](delay12.md) gives
R(4097)>24.8152561 and bounds 511 and 4095 below
24.8152478. By the [residue proof](classes22.md)
the only additional possibilities in this box have odd
parts 8191, 8193, 16383 and 16385. The next exact center
has odd part 32767 and nonexact high competitors have
x+y≥65536. The table bounds all four new rates strictly
below the thresholds shown. It also leaves only 4097,
32767 and 32769 as rank-22 candidates on x+y<65536.

## Fixed centers

Use the [integer comparison](check_two_centers.cpp)
on the [endpoint grid](check_adaptive.cpp) with the
[same column convention](endpoint129.md#smaller-delays).
The number of comparisons for p=2^c±1 with m rays is
(p+1)m(m+1)/4. Each comparison checks the positive
definiteness of the scaled parent minus child sum.

| c | Rays | Sweeps | Minus sign | Plus sign | Rate cap |
|---:|---:|---:|---:|---:|---:|
| 13 | 288 | 64 | 170,459,136 | 170,500,752 | 24.8150 |
| 14 | 288 | 72 | 340,918,272 | 340,959,888 | 24.81525 |

The two blends have absolute entry bounds 3A+2 and
9A+8 with A=4·10⁷. The four terms after substitution
give at most 16(9A+8). With numerator at most 2481525
and denominator at most 100000 each absolute difference
entry is below 2⁵⁰. Thus signed 64-bit entries and signed
128-bit determinants suffice.

The [independent audit](check_delay13.py) checks 196,624
unfolded carry branches for these four centers, verifies
the two interpolation weights at each image and counts
the box by Möbius inversion. The [stencil check](check_delay13_stencils.cpp)
recomputes all 332,928 folded stencils at 288 rays and
compares signed blends on synthetic data. These audits
also check a 208-ray grid for later delays. They do not
certify rate inequalities on their own.

```sh
set -e
d=$(mktemp -d)
python3 -B check_delay13.py
g++ -O2 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined check_delay13_stencils.cpp -o "$d/stencils"
"$d/stencils"
g++ -O3 -std=c++17 -march=native -ffp-contract=off -fopenmp check_two_centers.cpp -o "$d/two"
export OMP_NUM_THREADS=4
"$d/two" --delay13
"$d/two" --delay14
```

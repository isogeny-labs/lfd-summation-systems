# Isolation of rank 22 on the full real octave

**Theorem.** At h=2 the twenty-second distinct minimum on
[1,2] exists. Its set of minimizers is finite, nonempty and
rational. The gap to all larger exponents is positive.
Both finite models [miss the entire winning set](saturated22.md)
for every N≥16385.

Write B for the remaining supremum of rates after removing
the [first 21 values](full_twenty_first.md). The decisive
comparison is

    κ(1) < 24.815198478 < 24.8152219 < R(511) ≤ B.

The lower bound is the [sparse test](isolation22.md#a-witness-after-rank-21).
Every other excluded Gram rate is at most 24.812434.
Apply the [isolation criterion](isolation22.md). The [comparison at 4097](delay12.md)
now rules out 511 and 4095. The
[finite reduction](cover22.md) gives a terminating search
for a finite superset of the winners, without a practical
bound on its cost. The [height theorem](height22.md) gives
an explicit cutoff and quantitative gap to accumulation.
The [residue reduction](classes22.md)
proves that 511/256 is the unique rank-22 slope for
every box of reduced odd parts of side 1025 through 4094.
For side 4097 through 8190 the [new theorem](delay12.md)
gives 4097/4096 uniquely.

## Two trace certificates

Either row suffices for isolation. Both use the same proof
as the [retuned comparison](retuned_cells.md). The two
meshes differ. Neither estimate assumes a convergence rate
as the mesh is refined. In the table n is the number of
rays, l the linear scale and α the fitted multiplier.

| n | l | α | Local states | Integer ratios |
|---:|---:|---:|---:|---:|
| 352 | 3.103989364184835 | 1.016513889 | 186384 | 6107430912 |
| 384 | 3.103988163184336 | 1.016514082 | 221760 | 7266631680 |

The [search](fit_third_trace.py) reflects the listed half
meshes. We selected ticks by exchanging reflected pairs
to reduce the linear transfer rate. Both axes are present.
Use the [third trace](third_trace.md#a-transfer-on-three-edges)
with 32 basis rows, S=2⁵¹, ρ=1.00001, q=5.123105626 and
base=l²q/2. The number of states is 3n(n+1)/2. All
tensor dimensions within a row stay fixed. The row indices
and file offsets in units of entries fit signed 32 bits.
The total ratio counts use 64 bits.

The [integer verifier](check_third_trace.cpp) checks the
gauges and fits at every row. Keep the local norm bound
24 and tail costs .0456 and .0208. The latter is a cost
independent of the number of rays. With lower pivot .700
the normalized parent is at least
.700−3·.0456−.0208−.0014=.541. The largest passing
thresholds among the four tested give these counts.

| n | .700 | .733 | .765 | .779 | Terminal floor in millionths |
|---:|---:|---:|---:|---:|---:|
| 352 | 482 | 11530 | 9811 | 164561 | 542628 |
| 384 | 525 | 12660 | 11348 | 197227 | 542398 |

Use the [joint angular comparison](affine_cells.md) at
λ=1200000 with the same eight arcs. Each row contributes
32³ integer ratios. The [sample check](check_affine_sample.py)
rebuilds the three terms of the raw cyclic maximum by direct
contraction before taking the Gram and by interpolation at
125 integer points. The [subdivision](check_affine_cells.py)
covers all 176 cyclic cells by midpoint splits.

| n | Raw maximum | Ceiling after subdivision | Nodes | Depth | Rate cap η |
|---:|---:|---:|---:|---:|---:|
| 352 | −1358136 | −1380447 | 612 | 33 | 24.81521712 |
| 384 | −1375269 | −1396151 | 640 | 27 | 24.815198478 |

Write −b for the subdivided ceiling. The
[rational check](check_trace22.py) uses A=1/(17⁶·2²⁶)
and the same rounding allowance of eight per placement.
The restoration error D from the retuned proof is below
.000000306164 in both cases. Its α term uses the value
for the given mesh. The resulting inequality is

    κ(1)³ ≤ base³ (α + √(A λ²/(4(b/3−8))) + D/.541) < η³.

## Uniform exclusions

Write δ=1+10⁻⁸ and T=24.8152219. Both rows certify

    δ R(1±2^c) < T                 for c≥C₁,
    δ R(p+2^c w) < B               for c≥C₂.

The second line allows any of the 21 excluded positive odd
parts p and **any odd 2-adic unit w**. Simultaneous negation
gives the corresponding assertion at −p. The cutoffs are
sufficient conditions. No change of ordering just below
them is asserted. For the special center p=1 the
[height restrictions](tail22.md) improve C₂ to 2,761,397,400.

| n | C₁ for the two signs | C₂ for arbitrary w |
|---:|---:|---:|
| 352 | 11303723 | 2³⁶ |
| 384 | 2210541 | 2³⁴ |

For the first line use the [frame check](check_trace_frame.py)
on the same file as the tensor test. The initial-to-terminal
ratio is below 275 and the 2,457,600 linked tests give the
adjacent bound 1.21. The [single-delay proof](fine_trace.md#from-the-trace-to-a-single-delay)
gives R(1±2^c)^c < 7.88 η^c for c≥6 because
275·1.21³ < 7.88³. The checker brackets log 7.88
strictly between (C₁−1) and C₁ times log(T/(δη)).

For the second line apply the [two window estimates](rational_limits.md#why-no-other-families-are-needed)
at each p≤1025 with M=16384 and H=165·6.655⁶. We have

    (η/24.8059)^(6M) > 2⁵² > 34 H (p+4)².

After the first test a remaining multiplier agrees with
a reduced odd rational u=a/b of height below 2^M/32
through m=8 floor(c/8) bits. The second test uses
N₂=b p+|a|+5b+1 < 2^(M+11). Since m≥C₂ and
52 C₂/M>24+2(M+11), either the rate is below η or
w=u exactly. In the former case δη<T.

In the exact case use the [two Gram factors](sixteenth_attainment.md#exact-rational-multipliers)
with J=|a|+(p+2)b−1 < 2^(M+11). The
[unwrapped joining lemma](effective_delays.md#exact-centers-via-the-unwrapped-correlation)
gives

    R(p+2^c u)^(2c) ≤ J·8·28⁴ κ(u)^(c+3) ‖K_c^p‖₂.

Use (1) of the [family theorem](rational_limits.md#a-finite-comparison-with-a-common-denominator)
for (p,−p), whose matrix is similar to the Gram matrix.
Here D=1 and a guard of at most 32 bits suffices since
4(2p+1)2¹³ < 2³². Hence ‖K_c^p‖₂≤56⁴ κ(p)^(c+32).
Use κ(p)≤η and κ(u)≤B≤24.8162. The latter follows by
taking the limit along u(1−2^j), which eventually avoids
all exclusions. Thus

    R(p+2^c u)^(2c) < 2^16605 (Bη)^c.

The rational check gives C₂ log(T/(δ²η))>16605 log 2.
Since B>T this proves the second line, even if u is
itself a rank-22 winner.

## Reproduction

Use the [third trace environment](third_trace.md#reproduce-the-certificate).
Keep assertions enabled. Pass the same candidate to the
integer test, the sample check and the frame check. The
floating-point fit proposes arrays. Its iteration errors
and printed trial values do not enter the proof. Both
certificate generators are included so the result can
be checked on two different meshes. The two runs share
the integer verifier.

```sh
set -e
d=$(mktemp -d)
for n in 352 384; do
    threads=1
    if test "$n" = 352; then threads=2; fi
    OPENBLAS_NUM_THREADS=$threads OMP_NUM_THREADS=$threads python3 -B fit_third_trace.py "$d/mesh$n" --isolation$n
    g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -DISOLATION_RAYS=$n check_third_trace.cpp -lgmpxx -lgmp -o "$d/test$n"
    OMP_NUM_THREADS=4 "$d/test$n" "$d/mesh$n" "$d/resid$n" "$d/cells$n"
    python3 -B check_trace22.py "$n" "$d/mesh$n" "$d/resid$n" "$d/cells$n"
    python3 -B check_trace_frame.py "$d/mesh$n" --isolation$n
done
python3 -B check_isolation22.py
python3 -B check_cover22.py
```

Use the [earlier reproduction](isolation22.md#other-direct-comparisons)
for the lower bound at 511, the other 20 Gram estimates
and their prerequisites. Here are the local SHA-256 digests.
A different numerical environment may change the fits.
The sample values in the checker refer to these files.

| n | File | SHA-256 |
|---:|---|---|
| 352 | Mesh | `291f6fdbfec5c6dcedb677b3da822def13736b4d8c1fbec685fc9dfbb4f24ea2` |
| 352 | Residual | `f96a5c5f76b4e47763a88f574cb32217b33423c899f876776f662a421f657687` |
| 352 | Cells | `bb9778c515988cc3f6b4e3cb62bb6973d576c1b48c27bf9f5e60002b55b25afe` |
| 384 | Mesh | `19a7dae76b1688b44f7d8dec34af4dad7a3a2dca6e42774ae56b0e5fa15e7e75` |
| 384 | Residual | `253fa571c75ba084ea3756335e1f82bc4ffc2a04b34e9e38aaf391aac5a544c2` |
| 384 | Cells | `67092f2db9592fb98431969b2553d40b68c9117b936280b8ec37405b58d88328` |

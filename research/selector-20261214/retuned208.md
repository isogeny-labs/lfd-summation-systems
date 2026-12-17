# The common limit lies strictly below the rate at 129

At h=2 put η=24.815759 and δ=1+10⁻⁸. Then

    Λ=κ(1) < η < 9703/391 < R(129),
    δ R(1±2^c) < 9703/391                       for c≥515381.

In particular **the nineteenth distinct minimum exists
on the real octave**. It has finitely many winners, all
rational, and a positive gap to every larger exponent.
Indeed the [remaining supremum](full_eighteenth.md#what-could-prevent-an-isolated-nineteenth-value)
is at least R(129), so it exceeds Λ strictly. The proof
does not determine the nineteenth value, its ties or
the size of that gap. For the comparison with 129 only
finitely many terms of each exact sequence remain.
The cutoff does not predict a failure at the previous
delay. The [stronger lower test](endpoint129.md) reduces
the cutoff to 142901. Keeping [three angular inputs and
the boundary columns](retuned_cells.md) reduces it to 52380.

## A new 208-ray test

Use the [third trace](third_trace.md) with the same
32 basis rows per edge and 65,208 local states as in
the [first 208-ray calculation](endpoint208.md). Change
the linear mesh, gauges and fitted arrays. The
[search](fit_third_trace.py) gives all ticks in the
new half mesh and reflects its interior. Mesh selection
used trial reductions of the linear transfer rate by
exchanging pairs of reflected rays. The check uses only
the resulting candidate. Use the exact constants

    S=2⁵¹,    l=3.104004580798059,    α=1.016511693,
    base=l²·5.123105626/2,    ρ=1.00001.

The [local checks](trace_modes.hpp) retain the original
row norm budget 24. The tighter budgets 18.5 and 11.9
used for the previous paired calculation failed on this
mesh. Use the [original full mode bounds](third_trace.md#integer-error-budget)
for error propagation. The normalization and integer
sizes are unchanged. All eight digit triples are checked
using four contractions and their cyclic placements.

In the [parent calculation](endpoint208.md#contracting-one-fitted-row-of-the-parent)
retain the two tail costs .0456 and .0208 and the same
mode and row errors. These cost less than .159 in total.
Use a lower pivot of .700, giving a parent above .541
after errors. The old .727 test failed. The upper
threshold 1.300 is unchanged. For lower thresholds
700, 733, 765 and 779 in thousandths, the largest
passing thresholds among these four occur respectively
162, 4,229, 3,456 and 57,361 times.

Use the [two-slot test](two_quadratics.md#two-quadratic-slots)
with the same null corrections and a common cap of 311
in ten-millionths. The single-slot test at .000043
failed. The paired verifier passed at every row.
The signed int coefficient bound is now

    288·311² + 100·289·(196+120) < 2³¹.

The squared residual contractions have the same signed
128-bit bounds and the final pivots use GMP integers.
Let E(t) be the original three successive mode costs
with norm bound 135 and input norm t. Write D(t) for
the three row replacements at norm bound 25. The
[arithmetic check](check_retuned208.py) gives

    (.0000311+.0003·12/2²¹)ρ²
    + (7600/S + α E(3) + 8 E(1.1))ρ³
    + α D(3) + 8 D(1.1) < .000033203,

    base³ (α + .000033203/.541) < η³.

Hence the third trace bounds Λ strictly below η.
The lower bound at 129 uses the [direct comparison](sixteenth_slope.md#other-integer-checks).

## Uniform finite-delay consequence

Recompute the [polygon and adjacent correlations](fine_trace.md#an-adjacent-correlation-bound).
The [frame check](check_trace_frame.py) verifies the
initial contraction below 275·.482·.97³ and all
2,457,600 linked cases with ratio below 1.21.
The new initial contraction exceeds the former
120.774018 threshold, so we use the factor 275 here.
With terminal lower bound .541·.97³ we have

    275·.482·1.21³ < .541·7.58³.

The [passage to a single delay](fine_trace.md#from-the-trace-to-a-single-delay)
therefore gives R(1±2^c)^c < 7.58 η^c for c≥6.
For T=9703/391 the rational logarithm bounds give

    515380 log(T/(δ η)) < log(7.58) < 515381 log(T/(δ η)).

## Reproduction

Use the [third-trace environment](third_trace.md#reproduce-the-certificate)
and the original candidate checks for 129. The candidate
search uses floating point. The proof requires a file
passing both verifiers and the separate rational checks.

```sh
set -e
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B fit_third_trace.py /tmp/retuned.bin --retuned208
g++ -std=c++17 -O3 -march=native -fopenmp -DTWO_QUADRATICS -DENDPOINT_208 -DRETUNED_208 check_third_trace.cpp -lgmpxx -lgmp -o /tmp/retuned
OMP_NUM_THREADS=1 /tmp/retuned /tmp/retuned.bin
python3 -B check_trace_frame.py /tmp/retuned.bin --retuned208
python3 -B check_retuned208.py
```

The two independently generated local files matched with SHA-256
`e437f700b362b00e84999e639227b21ffe5e552bd1fe760b56fdc2becbc77b67`.

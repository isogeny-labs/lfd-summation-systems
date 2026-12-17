# An upper bound on the second trace

For the ordinary [cyclic traces](endpoint_traces.md),

    24.82364 < √t₂ < 24.82916.

The [lower certificate](trace_obstruction.md) excludes the second
trace as a stand-alone upper test for thirteenth place. The new
upper bound is useful in the [conditional entropy inequality](history.md),
where the third trace carries most of the weight.

## Reproduction

Use the [fine trace setup](fine_trace.md#reproduction) including
both its verifiers and the file /tmp/fine.bin. Then run

```sh
OPENBLAS_NUM_THREADS=1 python3 -B fit_parallel_trace.py /tmp/parallel.bin
g++ -std=c++17 -O3 -fopenmp check_parallel_trace.cpp -lgmpxx -lgmp -o /tmp/parallel
OMP_NUM_THREADS=4 /tmp/parallel /tmp/parallel.bin
python3 -B check_history_constants.py /tmp/fine.bin /tmp/parallel.bin
python3 -B check_history_examples.py
```

Only the [integer verifier](check_parallel_trace.cpp), its
[shared operations](trace_modes.hpp) and the [fraction checks](check_history_constants.py)
are needed to validate this additional candidate. The [search](fit_parallel_trace.py)
can give different candidates on different machines. Use the same
environment to generate both files, with Python assertions enabled.
The fraction checks require identical mesh and gauge headers.
The new file is 38,060,040 bytes, with the array order from the
[third trace](third_trace.md#reproduce-the-certificate), except
that G has shape 32 by 32 by 9.

## Two copies of the same difference

Use the [fine mesh](fine_trace.md) and the notation for
[the local transfer](third_trace.md#a-transfer-on-three-edges).
For either the ordinary or the polygon weights, C is even. Thus

    tr(K²) = Σ_(x,y) v(x) v(y) C(x−y)².

Use two independent correlation pairs for the **same** difference,
complementing the second linear word in each pair. With x,y now
denoting individual vertex bits, both edges have δ=x−y.
The normalized transfer is

    B = Σ_(x,y) (M_δ ⊗ V_x/q) ⊗ (M_δ ⊗ V_y/q).

Here q=5.123105626 is the quadratic normalization, l is the
128-ray linear normalization and the omitted scalar is
base²=(l²q/2)² per step. Start both carries at zero. This
recurrence follows from the same two parity rules and column
substitutions as for the third trace.

The test G has two basis indices i,j and two separate quadratic
indices a,b. Before contraction set each entry to the minimum
under (i,j,a,b)↔(j,i,a,b). Only the linear edge labels are
interchanged. Store the result as a matrix indexed by (i,a)
and (j,b). The two mode operations then apply the appropriate
vertex pullbacks, even when x and y differ.

## Positive test and residual

Work in the [same signed coordinates](third_trace.md#a-signed-test-and-its-residual),
dividing by both f values. The integer checks for the linear
fits are unchanged, with 24768 local rows and 32 basis columns.
Use diag(1,L) ⊗ T twice. For every row the central term plus
twice the first unary term lies between .79 I and 1.30 I
by the exact four-dimensional pivot tests. Average the bounds
at the two rows, using symmetry of the exact basis indices.
The rounded block with both indices nonleading has Frobenius
norm at most .130. With the row radius ρ=1.00001 and all
errors, the normalized parent is between .658 I and 1.431 I.

For the residual use α=1.011948634. Form the four terms with
R_δ and the parent with P from the signed fit. Subtract α
times the parent. The rounded residual has Frobenius norm
at most .000200. Flatten the first basis index, leaving its
quadratic coordinate with all other coordinates. The Gram of
these 128 rows tests each row of Z truncated toward zero to
multiples of 2⁻¹⁴. The norm after that contraction is at most
.000044. Restoring the first row costs at most .000200·12/2¹⁴.
The remaining row costs a factor ρ. The Gram accumulation fits
in signed 128 bits by the checked bound
128²·2²⁸·(.000200 S)² with S=2^51.

For clarity the changes to the [integer error budget](third_trace.md#integer-error-budget)
are as follows. With t bounding the quadratic matrix norm, use
two row replacements at cost 2·25·4·t²·9600/S. For a basis
matrix norm at most b and the square roots of the two output
lengths at most u,v, the mode error is at most

    (1+t)(bt u + v)/S.

The parent test uses b=400 and u=v=96, multiplying the mode
error by (1+ρ)² before adding row error. For the residual use
b=135, u=192 and v=384. Multiply the mode errors plus the
last truncation 384/S by ρ². Add the row errors separately.
Both sums weight the parent by α and count four images.
The resulting residual is below .000045, so

    base² (α + .000045/.658) < 24.82916².

This proves the rate comparison by positive iteration. The proof
uses neither the candidate generator's eigenvalue estimate nor
a symmetry interchanging the two vertex bits.

## Finite boundary

For the polygon weights in the [fine trace](fine_trace.md#a-polygon-for-the-linear-slots),
put β=24.82916. At width m the same calculation gives

    tr(K_m²) ≤ 64 β^(2m).

Indeed the ratio of the parent bounds with f restored is at
most (1.431/.658)(1.02/.97)². The two quadratic slots cost
2² by evaluation on the columns of J and the four linear
slots together cost at most 1.6⁴ by the initial frame check.
The product is below 64. This uses the same polygon as the
fine trace, verified by the common file header.

# Transferring the joint comparison between two polygons

For h=2 and every c≥608602, both exact signs satisfy

    (1+10⁻⁸) R(1±2^c) < 24.8152561 < R(4097).

For the smaller witness that survives exclusion of **every**
rank-22 winner, both signs also satisfy

    (1+10⁻⁸) R(1±2^c) < 24.8152219 < R(511)   for c≥1506775.

Here we use the [strict separation](delay12.md) of the two
witnesses. This strengthens the [single-mesh cutoff](tail22.md). Use the
[retuned joint comparison](retuned_cells.md#retuned-boundary-estimates)
on the 208-ray polygon and the [third trace estimate](trace22.md)
on 384 rays. Write b and d for the respective polygon norms,
W_b and W_d for the [edge weights](fine_trace.md#a-polygon-for-the-linear-slots),
and K_b and K_d for their Gram matrices at the same width c.
The quadratic weight V uses the same J in both cases.
Use c≥6 for the joint comparison. The [frame verifier](check_trace_frame.py)
checks convexity of both polygons on the respective candidates.

Put u=max d(X) over b-unit vertices and v=max b(Y) over
d-unit vertices. Then d≤u b and b≤v d by convexity. For
any matrix A,

    W_b(A) = ½ Σ_i b(A e_i) ≤ v · ½ Σ_i d(A e_i)
           = v Σ_j a_j b*(z_j A)
           ≤ uv Σ_j a_j d*(z_j A) = uv W_d(A),

where e_i are the half-perimeter edge vectors of the b unit
ball. Indeed d(X)=Σ_j a_j |z_j X| with positive weights from
its polar polygon. For each row z, half the total variation
of z on the b half-perimeter is b*(z). Finally d≤u b gives
b*≤u d*. Thus the distortion is paid only once per whole
word. Since each correlation has two W factors, entrywise
comparison and nonnegativity give ‖K_b‖₂≤(uv)² ‖K_d‖₂.

In the [checker](check_mixed22.py), for a b tick t bracketed
by d ticks l,r, write g_b,g_d for the symmetrized gauges.
The d norm of this b vertex is

    [(r−t)g_d(l)+(t−l)g_d(r)] / [(r−l)g_b(t)].

Both lists contain the corner at 720 and end at 1440 with
the opposite of the starting vertex. Thus the square ray is
affine on [l,r] and the polygon norm is linear on the
corresponding cone. The reverse comparison is identical.
The two exact maxima give uv<1.000156.

The [frame check](check_trace_frame.py) at 384 rays bounds
the initial contraction by 275·.482·.97³. Keep this numerator
and use the sharper terminal floor .542 checked by the
[integer verifier](check_third_trace.cpp) using the
[rowwise argument](rowwise_grid.md). With η=24.815198478,

    ‖K_d‖₂³ < (275·.482·.97³/.542) η^(3c),
    R(1±2^c)^c ≤ 1.185·.568·‖K_b‖₂ < 4.084141 η^c.

The exact log bounds check each cutoff and the preceding
integer for this last sufficient inequality. No converse is
claimed. Use the same two binary candidates as in the linked
proofs and run

```sh
python3 -B check_mixed22.py /tmp/retuned.bin "$d/mesh384"
```

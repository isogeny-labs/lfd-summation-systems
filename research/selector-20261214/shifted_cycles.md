# Removing independent shifts from the limiting calculation

Use the [endpoint notation](endpoint_limits.md). For an odd
2-adic unit u, with all entries read modulo q=2^m, define

    P_m(θ)(y,x)=v_m(x) C_m(x+uy+θ),     r_m(u)=ρ(P_m(0)).

**Theorem.** The limit L(u)=lim_m r_m(u)^(1/m) exists.
For fixed odd rational u it is exactly the common limit
Λ(u) of the two endpoint sequences. For every odd 2-adic u,

    L(−u)=L(u),    L(u)≤(2r_m(u))^(1/m),
    L(u)≤√(Λ κ(u)).

Here κ is the [twisted Gram rate](twisted_rows.md).
For each integer k≥1 put

    z_k(u)=lim_m tr(P_m(0)^k)^(1/m),    A=(1+√17)/4.

These limits exist and give a uniform error estimate

    A^(−1/k) z_k(u)^(1/k) ≤ L(u) ≤ A^(1/k) z_k(u)^(1/k).        (1)

This order approximation is uniform in u. Identifying L(u)
with an actual limit of R(1±2^m u) below uses rationality,
with a separate upper bound for certain moving sequences.

## The zero shift controls all cycles

Write Z_m(k) for the maximum of tr(P_m(θ₁)⋯P_m(θ_k)) over
all k independent shifts. Then

    tr(P_m(0)^k) ≤ Z_m(k) ≤ 2^k tr(P_m(0)^k).                   (2)

Use the [binary section identity](neighborhoods.md#two-submultiplicative-bounds)
v_m(x)=b(x)+b(x+1), where b(x)=‖A_x e₂‖² is nonnegative
and has nonnegative Fourier transform. The autocorrelation
C_m also has nonnegative transform. Replace v by b on every
edge of an indexed cycle. This gives

    Σ_{x₁,…,x_k} ∏_i b(x_i) C_m(x_i+u x_(i−1)+θ_i),    x₀=x_k.

It is maximized at the all-zero shift. Indeed expanding
the C factors in characters, the independent x sums give
Fourier coefficients of b. Each coefficient multiplying a
character of the shift vector is therefore nonnegative.
For the original v cycle, each of the 2^k terms after
expansion becomes such a b cycle by translating each x_i
by zero or one. The zero-shift b cycle itself occurs in
the zero-shift v cycle. This proves (2).

## Splitting the width and the order

For fixed k, Z_(m+n)(k)≤Z_m(k)Z_n(k). Fix arbitrary shifts
at the larger width and split each word using the product
bound for its norm. Fix the low x words and both low
correlation words i,j on each edge. The high correlation
has the same multiplier u and shift

    (x+uy+θ−i+j)/q,

using fixed integer representatives of u and θ at width m+n.
These shifts are independent of the high words. The high
sum is therefore at most Z_n(k). The remaining low sum is
at most Z_m(k). It follows that Z_m(k)^(1/m) has a limit
and by (2) this is z_k(u).

For fixed m set c_m=max C_m/min C_m. In any product M of
k shifted matrices the entries of each column are within
a factor c_m by the first matrix. Thus every row sum lies
between tr(M)/c_m and c_m tr(M). The maximum of the
induced infinity norms over k factors is submultiplicative
in k and lies in this interval with Z_m(k) replacing the
trace. It follows that

    D_m(u)=lim_k Z_m(k)^(1/k)

exists. By (2) and the Perron theorem on the strictly positive
matrix P_m(0),

    r_m(u) ≤ D_m(u) ≤ 2r_m(u).

The width split implies D_(m+n)≤D_m D_n. Hence the infimum
of D_m^(1/m) exists as a limit and equals L(u). This proves
the claimed finite upper estimate. At even k, replacing
every other x by its complement changes u to −u up to
arbitrary shifts, since v is complement symmetric and C
is even. It gives a bijection of shift vectors. Thus Z_m(k)
agrees for both signs at even k, which proves sign symmetry
of D_m and L.

Apply the row sum comparison to P_m(0)^k to obtain

    r_m(u)^k/c_m ≤ tr(P_m(0)^k) ≤ c_m r_m(u)^k.

The maximum correlation equals Σv_m and its m-th root tends
to 1+√17 by the [first trace calculation](endpoint_traces.md#varying-the-trace-order).
The determinant bound v_m(x)≥2·2^m gives min C_m≥2·4^m.
Taking m-th roots and then k-th roots gives (1).

Finally conjugate P_m(0) by diag(W_m). The result is a
cross Gram of weighted translates at −uy and x, so its
norm is at most √(‖K_m^u‖₂ ‖K_m‖₂). This proves the last
upper bound on L.

## Rational multipliers and moving sequences

For u=a/b odd in lowest terms with b positive, put
S={−|a|−2b,…,|a|+2b}. The [carry sum](endpoint_limits.md#an-auxiliary-matrix-and-finite-bounds)
H_m is the sum of P_m(τ/b) over τ in S, with Perron root h_m.
Expanding the trace of its k-th power gives

    r_m(u) ≤ h_m ≤ |S| D_m(u) ≤ 2|S| r_m(u).

The lower bound uses the zero summand. The upper bound
follows by bounding each of the |S|^k terms by Z_m(k),
taking k-th roots and passing to the limit. The endpoint
theorem now gives L(u)=Λ(u) for every fixed rational u.
In particular its lower estimate there still holds with
h_m replaced by r_m(u), while (2r_m(u))^(1/m) is an upper
estimate independent of |S|.

If u_m=a_m/b_m tends to u 2-adically and log |S_m|=o(m),
the individual upper estimate R(1+2^m u_m)^m≤h_m gives

    limsup_m R(1+2^m u_m) ≤ L(u).

Indeed for fixed d, D_d(u_m)=D_d(u) eventually. Split the
width into blocks of d and a remainder as before and take
the infimum over d. This estimate does not control arbitrary
height growth. Also the shifts here are common to entire
matrices. A choice depending on the current row would
require a different argument, as in the [affine test](affine_perron.md).

## Reproduction

Run `python3 -B check_shifted_cycles.py`. The [checker](check_shifted_cycles.py)
forms the autocorrelations of the lower and upper integer
brackets for W, keeping b and v exact. Both rounded
autocorrelations still have nonnegative Fourier transforms.
The checker enumerates 6,348 shift vectors for each weight
family, checks both zero-shift inequalities and 36 even-order
sign comparisons, and verifies 70 width splits with the
upper bracket on the long side and lower brackets on the
short sides.

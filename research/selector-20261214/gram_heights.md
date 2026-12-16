# An explicit height bound for large twisted Gram rates

At h=2 write α=24.8059. For any odd 2-adic unit u use the
[twisted Gram rate](twisted_rows.md) κ(u). The height of a
reduced rational is the maximum of the absolute numerator
and denominator. Irrationals have infinite height.

**Theorem.** If κ(u)≥T>α and M is a positive multiple of
eight satisfying

    4M log(T/α) > 20 log 2,

then u is rational of height strictly below 2^(M−5).
This applies even when the bound κ(u)≤R(u) alone leaves
arbitrarily late deviations unclassified.

| T | M | Strict height bound |
|---:|---:|---:|
| 24.812 | 14104 | 2^14099 |
| 24.8138 | 10888 | 2^10883 |
| 24.8166 | 8040 | 2^8035 |
| 24.8175 | 7416 | 2^7411 |

The [accumulation theorem](rational_limits.md) uses these
bounds at both ends of a limiting family. They are far
too large for direct enumeration.

## Two windows for the second trace

Fix m divisible by eight, q=2^m. Use the Frobenius weights
v_n and cyclic correlations C_n of the [endpoint proof](endpoint_limits.md).
The second trace is

    Z_n = tr((K_n^u)²) = Σ_(X,Y) v_n(X) v_n(Y) C_n(u(X−Y))².

Give the pair of n-bit words (X,Y) the law proportional
to these summands. For each full window starting at digit j
write [X]_j for the next m bits, starting from the low end.
Let h_j be the conditional entropy of the pair of symbols
given both lower prefixes. Put

    d_j = h_j + E log(v_m([X]_j) v_m([Y]_j)),
    L_j = log max_(e=0,1) C_m([u(X−Y)]_j+e).

The [sliding entropy inequality](three_windows.md#a-sliding-entropy-inequality)
applied to this pair gives

    m log Z_n ≤ Σ_j (d_j + 2 E L_j) + O_m(1).

Indeed split both words at the same offset and bound the two
correlations separately by allowing both incoming borrows.
The entropy chain rule uses one joint law at every offset.
Sum over the m offsets, absorbing the short ends in the error.

For j≥m condition on the bits of X,Y below l=j−m. Let A,B
be their symbols at l and P,Q at j. For X choose the
representative D modulo q² of

    (u(X mod 2^l) − (uX mod 2^l))/2^l.

Define E₀ for Y in the same way. These offsets are fixed by
the conditioning. With g_D(a)=floor((ua+D)/q) modulo q,
using any integer representative of u modulo q², the
correlation argument at j is

    u(P−Q) + g_D(A) − g_E₀(B) + i     modulo q,   i∈{−1,0,1}.

One borrow comes from subtracting uY from uX and the
other from expanding the correlation. The signs are opposite.

Write v=v_m, C=C_m. Let f be the convolution of four
pushforwards of v by the maps uP, −uQ, g_D(A), −g_E₀(B).
Conditional log-sum for the four symbols with weights
v(A)v(B)v(P)v(Q) times the sum of the three fourth powers
of C gives

    d_l + d_j + 4 E L_j ≤ log(3 max_(D,E₀,t) Σ_h f(h) C(h+t)⁴).

The joint conditional entropy is h_l+h_j since the windows
are adjacent. The maximization makes the estimate independent
of the conditioned prefixes. Sum over j. Each interior d_j
occurs twice. Boundary terms cost O_m(1). Since
‖K_n^u‖₂²≤Z_n, division by n and passage to the limit give

    κ(u)^(4m) ≤ 3 max_(D,E₀,t) Σ_h f(h) C(h+t)⁴.                (1)

## Counting the possible displacements

Consider the lattice of (x,y) with ux≡y modulo q². Assume
its minimum nonzero sup norm h is at least q/32. Also h≤q
by placing the q+1 residues ux for 0≤x≤q in q bins of length q.
Write z for a shortest vector, t=h/q. There are at most
192 lattice points in the open square (−3q,3q)².

Indeed det(z,w)/q² is an integer of magnitude less than
6t for any such point w. On each level the points lie on
a line parallel to z. Projecting to a largest coordinate
of z, consecutive points have separation at least h. If
t≤1/6 only the zero level occurs and the count is at most
ceil(6/t)≤192. Otherwise the count is at most

    (1+12t)(1+6/t) = 73+12t+6/t ≤ 121

by convexity on [1/6,1].

For an unnormalized Fourier transform put E(v)=Σ |v̂|⁶.
Each pushed weight g_D∗v (here ∗ denotes pushforward)
has sixth energy at most 192 E(v). To see this, use the
[sextuple argument](effective_delays.md#recovering-the-third-energy-by-lattice-separation).
In a collision of two triple sums of g_D, the corresponding
differences of input sums and of sums of (ua+D) mod q
form a lattice point in the square. For each possible input
difference the count weighted by v is bounded by the zero
count E(v)/q by Fourier positivity of |v̂|⁶. There are at
most 192 choices. Multiplication by q proves the assertion.

## A Fourier estimate with four factors

Use uniform probability on the spatial group and counting
measure on the frequency group. Fourier inversion gives
q f as the unnormalized inverse sum of f̂. Its norm from
ℓ¹ to L∞ and from ℓ² to L² is one, so Hausdorff–Young gives

    ‖q f‖₃ ≤ ‖f̂‖_(3/2) ≤ ∏_(i=1…4) ‖f̂_i‖₆
                     ≤ 192^(1/3) E(v)^(2/3),

where f_i are the four factors of f. Two are permutations
by units, the other two obey the preceding energy estimate.
Hölder in (1) now gives

    κ(u)^(4m) ≤ 3·192^(1/3) [E(v) q^(−1) Σ C⁶]^(2/3)
               ≤ 3·192^(1/3) (165·6.655⁶)^(2/3) α^(4m)
               < 2²⁰ α^(4m).

The second line uses the [two sixth moments](three_windows.md#correlation-check).
All constants are checked by [rational arithmetic](check_accumulation.py).

If κ(u)≥T, separation is therefore impossible at every
multiple of eight m≥M. Choose a nonzero vector of norm
less than q/32 at each width. The determinant for adjacent
widths is divisible by q² and has magnitude less than
2·256 q²/32². All vectors have one primitive direction
(b,a), with b positive. Both coordinates are nonzero and
have the same 2-adic valuation before reduction, hence
are odd after reduction. The first vector bounds the
height by 2^M/32. At every width the common scalar has
magnitude below q/32, so cancellation leaves agreement
of u and a/b to at least m bits. This proves equality.

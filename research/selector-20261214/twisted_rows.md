# Cyclic Gram matrices for odd multipliers

Use the [word weights and correlations](endpoint_limits.md).
For a 2-adic unit u define

    K_m^u(y,x)=W_m(y) C_m(u(x−y)) W_m(x),
    κ(u)=lim_m ‖K_m^u‖₂^(1/m).

**Theorem.** The limit is the infimum over m. For a fixed
odd rational u=a/b in lowest terms with b positive,

    κ(u)=j(u),    Λ(u) ≤ √(Λ κ(u)),    κ(u) ≤ R(u).

Here j is the [real dilation rate](real_rows.md), and Λ(u)
is the common limit of R(1±2^m u) for this fixed multiplier.
The arithmetic and real estimates give two distinct ways
to allow a multiplier to vary.

## Width splitting

K_m^u is a Gram matrix of translates by ux, weighted by W_m(x).
In a split of width m+n, choose an integer representative of u
modulo 2^(m+n). Fix low words x,y and the low correlation pair
i,j with i−j≡u(x−y) mod q, q=2^m. After splitting norms
the high correlation has argument

    u(X−Y) + (u(x−y)−i+j)/q.

The high weighted matrix is a cross Gram of the family at
width n with a common translation on one side. Its norm
is at most ‖K_n^u‖₂. As in the [untwisted split](endpoint_limits.md#sign-symmetry-and-the-exact-sequences)
the norm of the entire block is thus at most K_m^u(y,x)‖K_n^u‖₂.
Applying the low matrix to the vector of input block norms
proves submultiplicativity, hence the infimum formula.

Testing with the positive vector W_m gives the upper bound
max_T S_m(u,T) on the norm, proving κ(u)≤R(u).
For u=a/b, partition the columns by x modulo b. Within each
part the difference of the floors equals a(x−y)/b as an
integer. Thus the corresponding principal blocks of J_m(u)
and K_m^u coincide. The [Gram partition estimate](real_rows.md#combining-widths)
bounds the ratio of their norms between 1/b and b. This gives
κ(u)=j(u). The [real estimate](real_rows.md) now bounds Λ(u).

## When rational heights grow slowly

For odd coprime a,b with b>0 put L=|a|+2b. A second estimate is

    R(1+2^m a/b)^m ≤ √((2L+1) ‖K_m‖₂ ‖K_m^(a/b)‖₂).

Use the [same transfer and Gram factors](real_rows.md#the-two-gram-matrices).
For the first factor group columns by the incoming carry s.
At fixed s, overlap of two translated vectors requires
b dividing x−y. The unwrapped correlation then equals
D(a(x−y)/b), bounded above by C_m(u(x−y)). For each s
the squared norm is at most ‖K_m^u‖₂. There are at most
2L+1 such s. The second factor has squared norm at most
‖K_m‖₂ as before.

If u_m=a_m/b_m tends 2-adically to u and log L_m=o(m),
then limsup R(1+2^m u_m)≤√(Λ κ(u)). For fixed d, eventually
K_d^(u_m)=K_d^u. Split the long width into d-blocks and
a remainder, uniformly bounded at fixed d. Take roots,
then the infimum over d. This includes some sequences
unbounded in real magnitude. In contrast the real convergence
bound has no restriction on the rational heights.

The [shifted cycle reduction](shifted_cycles.md) improves
this asymptotic upper bound to L(u), given by one unshifted
matrix per width. It also supplies a uniform estimate of
the error from using a fixed trace order.

## Exact finite comparisons

For m=3 through 10 and u≠±1 modulo 2^m,

    ‖K_m^u‖₂ < (9997/10000) ‖K_m‖₂.

Run `python3 -B check_twisted_norm.py`. The [checker](check_twisted_norm.py)
tests all 502 such twists up to sign. Use the similar positive
matrix v_m(x) C_m(u(x−y)). For each tested correlation table
start at the ones vector, multiply three times, rescaling
the largest entry to 2²⁵ and rounding entries down each time.
The final comparison uses only positivity and the minimum
or maximum ratio of the fourth image to its input. The
untwisted calculation uses a lower bracket for C and the
twisted upper calculations use upper brackets.

The cyclic convolutions use packed integer multiplication.
The digit base exceeds max(C)·Σv·2²⁵ in the integer scaling,
so all coefficients and their folded sums fit. Direct sums
check every row through width six and three rows per product
thereafter. At each width the largest **computed upper bound**
occurs at u=2^(m−1)−1 among representatives 1<u<2^(m−1).
These checks do not prove the comparison at unbounded widths.

### A counterexample for general weights

Complement symmetry, a maximum at zero and adjacent ratios
at most two do not imply the ordering. Replace W by

    (6,3,4,4,4,4,3,6),    C=(154,144,140,145,144,145,140,144)

with C its cyclic autocorrelation and v=W². Two applications
to the ones vector followed by an exact ratio test give

    ‖K^1‖₂ ≤ 2799864804107/125412249 < 22326
           < 5520401964584/247260719 ≤ ‖K^3‖₂.

These synthetic weights do not come from the digit matrices.

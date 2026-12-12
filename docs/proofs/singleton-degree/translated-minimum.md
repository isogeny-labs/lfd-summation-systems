# One phase translation and the two active ties

One random translation suffices to put every fixed quantile of the minimum gap on the scale $\Lambda^{-1/2}$. The lower tail at a small fraction $t$ of this scale has order $t^2$ down to $t=\Lambda^{-1/2}$. The proof counts phase crossings and controls their overlap using only curvature.

Use *Shrinking lower tail* with $b=2,4$, $\Lambda=\lambda_0 b^N$ on the prescribed progression, and active levels $i=8,5$ respectively and $j=i-1$. Let $\xi$ be uniform on $\mathbb R/\mathbb Z$, chosen once for all $N$. Give coordinate $j$ the additive shift $\xi$ and all other phase coordinates arbitrary deterministic constant shifts, allowed to depend on $N$. Write $\boldsymbol\xi_N$ for this vector. We study
$$
 G_N=\min_{1\le u\le b}P(u,\boldsymbol\phi(u)+\boldsymbol\xi_N)-L_b .
$$
This minimum is nonnegative because $L_b$ minimizes over all scale and phase choices. It exists by the continuous clipped model of *Distribution*. The probability below samples only $\xi$. There is no random sampling of $u$.

Use the moving minimizing phases $\psi_i,\psi_j$ and real lifts from *Shrinking lower tail*. Near the minimizing scale $u_b$ write
$$
 f=\phi_i-\psi_i+\xi_{N,i},\qquad g=\phi_j-\psi_j .
$$
Both derivatives are comparable to $\Lambda$ and positive on a fixed neighborhood. Put $u_k=f^{-1}(k)$ for integer crossings there, and write $\|x\|$ for distance to the nearest integer.

**Lemma.** For some constants $0<c<C$ and $\epsilon_0>0$, for $0<\epsilon\le\epsilon_0$ and all sufficiently large $\Lambda$,
$$
 \bigcup_{|u_k-u_b|\le c\epsilon}\{\xi:\|g(u_k)+\xi\|\le c\epsilon\}
 \ \subseteq\ \{G_N\le\epsilon\}
 \ \subseteq\
 \bigcup_{|u_k-u_b|\le C\epsilon}\{\xi:\|g(u_k)+\xi\|\le C\epsilon\}.
$$
In particular
$$
 \Pr(G_N\le\epsilon)\ll\Lambda\epsilon^2+\epsilon. \tag{1}
$$

**Proof.** At a minimizing scale with $G_N\le\epsilon$, the two transverse level minima and the opposite nonzero slopes at the unique phase ties give
$$
 |u-u_b|+\|f(u)\|+\|g(u)+\xi\|\ll\epsilon
$$
by the phase-model localization in *Shrinking lower tail*. That argument uses only the local linear bounds and compactness here, so it holds down to arbitrary positive $\epsilon$. Choose the nearest integer $k$ to $f(u)$. Since $u_b$ is interior and $f'\asymp\Lambda$, the crossing exists and $|u-u_k|\ll\epsilon/\Lambda$. The second phase changes by $O(\epsilon)$ on the way to the crossing. This gives the right inclusion.

For the left one, the first phase at $u_k$ is exactly at its tie. All other levels except $j$ are either this tied level or strictly below $L_b$ uniformly in their phases. Both active values differ from $L_b$ by $O(c\epsilon)$ by local Lipschitz continuity in scale and offset. Choose $c$ sufficiently small. Finally there are $O(1+\Lambda\epsilon)$ crossings in the larger interval and each arc has length $O(\epsilon)$, proving (1). $\square$

The smaller interval contains $\asymp\Lambda\epsilon$ crossings once $\Lambda\epsilon$ exceeds a sufficiently large constant. The remaining issue is the overlap of their arcs in the shift coordinate.

# A second moment without a logarithm

Here and below constants are uniform in the prescribed deterministic translations, including translations depending on $N$.

**Lemma.** Suppose $I$ is a real interval of length comparable to $\Lambda\epsilon$, and $Y$ is twice continuously differentiable there with
$$
 0<c_1/\Lambda\le Y''\le c_2/\Lambda .
$$
Take $A/\Lambda\le\epsilon\le\epsilon_0$ with $A$ sufficiently large and $\epsilon_0$ sufficiently small. Fix $a>0$, set $r=a\epsilon<1/2$ and put
$$
 W_r(x)=(1-\|x\|/r)_+ .
$$
There exists a subinterval $I'$ containing $M\asymp\Lambda\epsilon$ successive integers, independent of $\xi$, for which
$$
 Z(\xi)=\sum_{k\in I'\cap\mathbb Z}W_r(Y(k)+\xi),\qquad
 \mathbb E Z=Mr,\qquad \operatorname{Var} Z\ll M\epsilon. \tag{2}
$$
The constants may depend on $a,c_1,c_2$ and the length comparison constants for $I$.

**Proof.** Write $J=Y'(I)$. Its length is comparable to $\epsilon$, say $l\epsilon\le |J|\le L\epsilon$. Enlarge $J$ by $\epsilon$ on each side to $J^+$. Put $Q_0=\delta/\sqrt\epsilon$ with $\delta>0$ small enough that $\delta^{-2}>L+2$. There is at most one reduced rational in $J^+$ with denominator below $Q_0$, since distinct ones have separation greater than $1/Q_0^2$. Of the first and last quarters of $J$ take one farther from that rational, or either one if absent. The resulting interval $J'$ has distance at least $l\epsilon/4$ from that rational if present. Take $I'$ to be its inverse image under $Y'$. The curvature bounds give $|I'|\asymp\Lambda\epsilon$, so increasing $A$ ensures the required comparison for $M$.

Write $e(x)=\exp(2\pi\mathrm i x)$ and $S_h=\sum_{k\in I'\cap\mathbb Z}e(hY(k))$. The Fourier coefficients of the tent are $r$ at zero and
$r(\sin(\pi hr)/(\pi hr))^2$ for $h\ne0$, by convolution of two intervals of length $r$ centered at zero and division by $r$. Thus Parseval gives the asserted mean and
$$
 \operatorname{Var} Z
 \ll\epsilon^2\sum_{h\ge1}(1+h\epsilon)^{-4}|S_h|^2 . \tag{3}
$$
The second derivative estimate proved in *Shrinking lower tail* gives
$$
 |S_h|^2\ll M^2 h/\Lambda+\Lambda/h. \tag{4}
$$
Its proof applies whenever $h/\Lambda$ is sufficiently small, and beyond that range the first term dominates the trivial bound up to a fixed factor. Summing the first term of (4) throughout (3) costs $O(M^2/\Lambda)=O(M\epsilon)$. For $h>1/\epsilon$ the second term costs $O(\Lambda\epsilon^2)$ since the weight decays as $(h\epsilon)^{-4}$.

For $1\le h\le1/\epsilon$, say that $h$ is close if some $p/h$, $p\in\mathbb Z$, has distance at most $\eta\epsilon$ from $J'$, with $\eta=\min(1/4,l/8)$. For all other $h$, the monotone derivative $hY'$ stays in one integer gap at distance at least $\eta h\epsilon$ from both ends. The first derivative estimate gives
$$
 |S_h|\ll\min(M,1/(h\epsilon)).
$$
Indeed the successive increments stay in the same gap and are monotone. Summation by parts with the reciprocal of the exponential increment minus one, as in *Shrinking lower tail*, bounds the sum by a constant times the reciprocal distance. These frequencies cost at most
$$
 C\sum_{h\ge1}\min\{(M\epsilon)^2,h^{-2}\}\ll M\epsilon, \tag{5}
$$
by comparison with the integral on $[0,\infty)$. Keeping the trivial bound here is important when $M\epsilon$ is small.

For close $h$ the reduced fraction has denominator $q\ge Q_0$ by construction. We claim
$$
 \sum_{\substack{h\le1/\epsilon\\ h\ {\rm close}}}\frac1h\ll1. \tag{6}
$$
In a dyadic range $Q\le q<2Q$ with $Q=2^jQ_0$, $j\ge0$, the reduced fractions in $J^+$ are separated by at least $1/(4Q^2)$. There are $O(1+\epsilon Q^2)=O(\epsilon Q^2)$ of them since $\epsilon Q^2\ge\delta^2$. For each fraction the sum over all multiples of its denominator up to $1/\epsilon$ is bounded by $(1+\ln(1/(\epsilon Q)))/Q$ with weight $1/h$. The total over that range is
$$
 O\left(\epsilon Q(1+\ln(1/(\epsilon Q)))\right).
$$
Summing for $Q\le1/\epsilon$ proves (6), since the terms counted backwards from the last range are $O((1+j)2^{-j})$ at distance $j$ from the end. The contribution of $\Lambda/h$ for close frequencies is now $O(\Lambda\epsilon^2)$. This proves (2). $\square$

The interval choice removes the one possible rational that could contribute an uncontrolled sum over multiples of a small denominator. It uses the actual derivative range for this block, with no arithmetic hypothesis on its limiting slope.

# The inverse square-root scale

**Theorem.** For either ratio, uniformly for all sufficiently large admissible $\Lambda$ and all deterministic translations of the other phases, there is a constant $C_0$ such that
$$
 \begin{aligned}
 \Pr(G_N\le\epsilon)&\le C_0(\Lambda\epsilon^2+\epsilon), &&\epsilon>0,\\
 \Pr(G_N>\epsilon)&\le\frac{C_0}{C_0+\Lambda\epsilon^2},
                 &&1/\Lambda\le\epsilon\le\epsilon_0 .
 \end{aligned} \tag{7}
$$
Here $\epsilon_0>0$ is a sufficiently small fixed constant. Consequently, for $\Lambda^{-1}\le\epsilon\le\epsilon_0$,
$$
 \Pr(G_N\le\epsilon)\asymp\min(1,\Lambda\epsilon^2). \tag{8}
$$
In particular $\Pr(G_N\le t/\sqrt\Lambda)\asymp t^2$ for $\Lambda^{-1/2}\le t\le1$, including every fixed $0<t<1$ eventually.

**Proof.** The first line follows from (1), increasing the constant outside its range. In the smaller interval of the first lemma take $c=100$, justified below. Use
$$
 I=f([u_b-c\epsilon,u_b+c\epsilon]),\qquad
 Y(v)=g(f^{-1}(v)).
$$
By the crossing lemma in *Shrinking lower tail* the curvature is positive and comparable to $1/\Lambda$. Indeed with $h_l=b^l\rho_l$ for $I_{\rm rate}(\rho_l)=u b^{-l}$, $I_{\rm rate}(r)=1-r+r\ln r$, one has
$$
 Y''=\frac{g''f'-g'f''}{(f')^3}
 =\frac{h_j''h_i'-h_j'h_i''}{\Lambda(h_i')^3}
   +O(\ln\Lambda/\Lambda^2).
$$
The derivatives on the right are evaluated at $f^{-1}(v)$. Only derivatives enter these bounds, so they are unchanged by translations. The numerical margins below ensure $M\asymp\Lambda\epsilon$ even at $\epsilon=1/\Lambda$.

Apply (2) with $a=c$. If $Z>0$, the smaller union contains $\xi$, so $G_N\le\epsilon$. By Cauchy–Schwarz,
$$
 \Pr(G_N\le\epsilon)\ge
 \frac{(\mathbb E Z)^2}{(\mathbb E Z)^2+\operatorname{Var}Z}
 \ge\frac{\Lambda\epsilon^2}{\Lambda\epsilon^2+C_0}
$$
for a suitable fixed $C_0$. Taking complements proves (7) and the first line gives the matching bound in (8). $\square$

For $0<\epsilon<1/\Lambda$, the upper bound for the probability of missing is trivially $O(1/(\Lambda\epsilon^2))$. For $\epsilon\ge\epsilon_0$ the miss probability is eventually zero uniformly by the shifted minimum bound in *Shrinking lower tail*. Thus the order bound for misses holds throughout. We assert no matching lower bound for misses at large $t=\sqrt\Lambda\epsilon$. In fact the deterministic bound already makes misses impossible for sufficiently large constant multiples of $\Lambda^{-1/3}$.

## Why the small-scale restriction matters

If the first phase shift puts $f(u_b)$ at an integer, the single crossing $u_b$ gives probability at least $2c\epsilon$ for all sufficiently small $\epsilon$. On $0<\epsilon\le1/\Lambda$ the first line of (7) makes this order sharp for that choice. Conversely, a first shift putting $f(u_b)$ at a half-integer leaves no crossing in the larger interval if $14C\Lambda\epsilon<1/2$, since $f'<14\Lambda$ locally. Then the probability is zero. Both choices are allowed for every $N$. Thus the $\epsilon$ term in (7) cannot be omitted uniformly, and a uniform positive lower bound cannot extend to arbitrary gaps $o(1/\Lambda)$.

## Quantiles and one shift across the entire orbit

For each fixed $0<p<1$ the $p$-quantile (the infimum of thresholds with cumulative probability at least $p$) is comparable to $1/\sqrt\Lambda$, uniformly in the deterministic choices. Indeed take $\epsilon=t/\sqrt\Lambda$ in (7), first with $t$ small enough to make the cumulative probability less than $p$ for large $\Lambda$, then with $t$ large enough to make it greater than $p$. This identifies the typical scale without assuming convergence to a rescaled limiting law. Also for every $0<q<2$,
$$
 \mathbb E G_N^q\asymp_q\Lambda^{-q/2}.
$$
The median gives the lower bound. The upper follows by integrating $qt^{q-1}\Pr(\sqrt\Lambda G_N>t)$ using the bound $\min(1,C/t^2)$ for that probability.

Fix any deterministic sequence of translations in the remaining coordinates. For any sequence $r_N\ge1$ with $\sum_N r_N^{-2}<\infty$, almost every **single** shift $\xi$ satisfies eventually
$$
 \frac1{r_N\sqrt\Lambda}<G_N\le\frac{r_N}{\sqrt\Lambda}.
$$
The exceptional probabilities are $O(r_N^{-2}+\Lambda^{-1/2}/r_N)$ by (7) and the extended miss bound. They are summable since the progression grows geometrically, so the first Borel–Cantelli lemma applies without independence across blocks. Taking $r_N=N$ for $N\ge1$ gives
$$
 \lim_{N\to\infty}\frac{\ln G_N}{\ln\Lambda}=-\frac12
 \quad\text{almost surely}.
$$
The exceptional set may depend on the prescribed deterministic sequence. In particular this argument does not identify whether $\xi=0$ satisfies the limit.

# Numerical margins and reproduction

Use Python 3.10 or newer, with assertions enabled, from the directory containing the earlier checkers.

    python3 verify_minima.py | diff - minima-checks.txt
    python3 verify_distribution.py | diff - distribution-checks.txt
    python3 verify_shrinking_lower_tail.py | diff - shrinking-lower-tail-checks.txt
    python3 verify_translated_minimum.py | diff - translated-minimum-checks.txt

At the minimizing point the last checker verifies the following open bounds for both ratios.

* The two scale slopes of the moving minimum have opposite signs and absolute values in $(0.0002,0.0005)$.
* The two signed phase slopes on each level at its tie have absolute values in $(0.0005,0.0018)$ and opposite signs.
* The limiting velocities $1/\ln\rho_i,1/\ln\rho_j$ lie in $(10,14),(6,8)$ respectively. The coefficient of $1/\Lambda$ in $Y''$ lies in $(0.0001,0.0004)$.

These tests use the $10^{-14}$ root and anchor boxes and $10^{-13}$ scale box from *Minima*. The checker uses the directed price derivatives at the strictly partial groups, the tie slope of *Distribution*, the curvature formula of *Shrinking lower tail* and the logarithm bounds of *Switches*, with integer endpoints in units of $2^{-240}$. By continuity the strict derivative bounds hold locally on the respective branches, and the velocity and curvature bounds hold for $f'/\Lambda,g'/\Lambda,\Lambda Y''$ there for all sufficiently large $\Lambda$. This last assertion uses the uniform logarithmic error in the phase lifts with two derivatives.

Thus in the first lemma we may use $c=100$ since $100(0.0005+0.0018)<1$. For the outer inclusion the scale distance is at most $5000\epsilon$ from the crossing of the two minimum values. Each level lies at most $(1+5000\cdot0.0005)\epsilon$ above its moving minimum, so both offsets have absolute value at most $7000\epsilon$. Passing to the integer crossing changes the scale by at most $7000\epsilon/(10\Lambda)$ and the second offset by at most $8\cdot7000\epsilon/10$ in circular distance. This permits $C=20000$ for all sufficiently large $\Lambda$. The initial localization to the charts uses the strict exclusions in the preceding checkers.

The interval $I$ consequently has length between $2000\Lambda\epsilon$ and $2800\Lambda\epsilon$. Take $l=0.2$, $L=1.12$ in the second moment proof by integrating the curvature bounds. Then $\delta=1/2$ works and $|I'|\ge 0.2\Lambda\epsilon/(4\cdot0.0004)=125\Lambda\epsilon$. This justifies $\epsilon\ge1/\Lambda$ in (7) after rounding the endpoints. The argument does not specify an effective first block or numerical value of $\epsilon_0$.

# Scope

The random shift changes a phase of the deterministic model. The minimum searches the whole block for each such shift. Logarithmic sampling of the scale $U$ with density $1/(u\ln b)$, as in *Distribution*, is a different experiment. In the original recursion all shifts vanish. The uniform approximation of *Quantitative outer-scale convergence* differs from the original by $O((\ln\Lambda)^2/\Lambda)$ at zero shift, which is $o(\Lambda^{-1/2})$. The metric result alone supplies no bound at that specified shift. The deterministic conclusions of *Finite lower edge* and *Recurrence* still apply there.

Write $t=\ln(\beta A/p_0)$ and $F_b(t)=\beta M_\tau/p_0$ as in *Recursion*, with $p_0$ the Gaussian tail. The field limit at each fixed multiplier precedes growth of the outer scale. No simultaneous limit in the field degree and multiplier follows. The adjustable version of *Attainable* permits continuous means and has a different outer limit concentrated at $C_*$.

For each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets has vanishing mean absolute scaled error for each prescribed profile by *Critical*. A proportion tending to one of ordered tuples have distinct members and vanishing error. The shift law describes neither these selections nor exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and can become the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For arbitrary offsets and nonzero $b_*,c'$, the conclusions of *Conditioned* apply to each sibling. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Independent mathematical review is pending.

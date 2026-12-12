# Where a logarithm can enter

Use the single uniform translation $\xi$ and the notation of *Translated tail*, with $b=2,4$, $\Lambda=\lambda_0 b^N$, $\epsilon$ sufficiently small and $\mu=\Lambda\epsilon^2\ge1$. For fixed translation let
$$
 a_\xi=\epsilon^{-3}\Pr_U(X_\xi(U)\le L_b+\epsilon),
 \qquad \Pr(U\in du)=\frac{du}{u\ln b},\quad 1\le u\le b .
$$
Only the second active phase receives the uniform shift $\xi$. Theorem 1 isolates the entire possibly unbounded part of the scaled variance. Theorem 2 gives a necessary and sufficient arithmetic condition for boundedness.

We first work with the straight segments $H_P$ of (4) there for $P=R\mathcal K$, $1/2\le R\le2$. The actual normalized lower mass $a_\xi=A_\xi(\mathbb R^3)$ lies between $(1\pm C\epsilon)H_{(1\pm C\epsilon)\mathcal K}$ using the respective signs.

Put $M=\Lambda\epsilon$, $e(t)=\exp(2\pi\mathrm i t)$, $x=f(u)$, $Y(x)=g(u(x))$ and $z(x)=(u(x)-u_b)/\epsilon$. Here $D_0=\omega(u_b)/V_i$ and $\sigma=V_j/V_i$ with velocities as in Section 2. Use the chart $|z|\le20000$, where $Y''\asymp1/\Lambda$. Write $H=\lfloor1/(1024\epsilon)\rfloor$. Let $p/q$ be the reduced fraction in the range of $Y'$ enlarged by $\epsilon$ at each end with $1\le q<1/(16\sqrt\epsilon)$, if one exists. There is at most one by the separation bound in *Translated tail*. Let $P_z$ denote the rectangular section and put
$$
 B_{R,h}(z)=\int_{P_z}e(h\epsilon(\sigma v-w))\,dv\,dw,\qquad
 J_{R,h}=\int_{|z(x)|\le20000}
 e\big(h(Y(x)-px/q)\big) B_{R,h}(z(x))\,dx .
$$

**Reduction.** Uniformly in $R$,
$$
 \mu\operatorname{Var}_\xi H_P=
 \frac{2D_0^2}{\Lambda}\sum_{\substack{1\le h\le H\\q\mid h}}
 |J_{R,h}|^2+O(1), \tag{1}
$$
with zero sum when the fraction is absent. In particular the left side is $O(1+q^{-1}\ln(1/\epsilon))$ if it is present.

**Proof.** By (6) of *Translated tail*, the coefficient at $h$ is $D_0/M$ times the sum of $e(hY(k))B_{R,h}(z(k))$ over the integers in the chart. The sum of squares of these sums for $h>H$ is $O(\Lambda)$ by the high-frequency integral estimate there. The same holds for $1\le h\le H$ apart from multiples of $q$ by the nonexceptional estimate. For a remaining $h$ apply the sum-integral formula (8) there at each fixed $v,w$, then integrate over this bounded projection. This gives $J_{R,h}+O(1)$ for the sum before normalization. At fixed $v,w$ the phase derivative is increasing with second derivative comparable to $h/\Lambda$ for the phase itself. The integral is $O(\sqrt{\Lambda/h})$ by removing the region where the magnitude of the derivative is below $\sqrt{h/\Lambda}$ and integrating by parts on either side. Thus $|J_{R,h}|\ll\sqrt{\Lambda/h}$. Squaring with the replacement error costs $O(\sqrt{\Lambda H}+H)=O(\Lambda)$ in total. Parseval, conjugacy and $\mu/M^2=1/\Lambda$ give (1). The last bound follows by harmonic summation. $\square$

# A variance formula for the actual translated mass

We will obtain a bounded additive error after multiplying the variance by $\mu$, throughout $\mu\ge1$. In particular there is no need for an upper restriction $\mu\le\epsilon^{-2}$. The pointwise comparison alone could lose precision after centering. Instead we repeat the reduction with the exact moving phase intervals.

At $u_b$ write $V_l=1/\ln\rho_l$ for the two velocities, $l=i,j$ with $i=8,5$ for $b=2,4$ respectively and $j=i-1$. Put $\sigma=V_j/V_i$, $h_l(u)=b^l\rho_l(u)$ and $\omega(u)=1/(u\ln b)$. Define
$$
 K=h_j''(u_b)-\sigma h_i''(u_b)>0,\qquad
 W_l=1/A_l+1/B_l .
$$
Here $A_l,B_l$ are the magnitudes of the two phase slopes of *Distribution*. The scale slopes at the crossing are $\alpha>0$ and $-\gamma<0$. The area of the limiting section, extended by zero, is
$$
 S(z)=W_iW_j[1-\alpha z]_+[1+\gamma z]_+ .
$$
Positivity of $K$ follows from the crossing curvature in *Translated minimum*, whose leading coefficient is $K/V_i^2$.

**Theorem 1.** Take $\epsilon\to0$, $\mu=\Lambda\epsilon^2\ge1$ and the exceptional fraction of Section 1. If it exists put
$$
 z_0=\frac{V_i}{K}\frac{p/q-\sigma}{\epsilon}.
$$
Then for the normalized lower probability $a_\xi$,
$$
 \boxed{\displaystyle
 \mu\operatorname{Var}_\xi a_\xi
  =\frac{2\omega(u_b)^2}{K}\,S(z_0)^2
      \frac{\ln(1/(q\epsilon))}{q}+O(1).} \tag{2}
$$
Use zero leading term if the fraction is absent. The error is uniform in the other deterministic shifts and in the position of $z_0$, including at the ends of the support. The leading term also applies to $H_{\mathcal K}$.

## Exact intervals

Use $f,g$ for the offsets from the moving ties, including the first shift in $f$ and excluding $\xi$ from $g$. Their local lifts have the form $\Lambda h_i,\Lambda h_j$ plus additive constants and $O(\ln\Lambda)$ in any fixed derivative order by the explicit lift formula of *Shrinking lower tail* and the smooth ties of *Minima*. Constants from the shifts do not enter derivatives. The lower event at $L_b+\epsilon$ localizes to $|z|=|(u-u_b)/\epsilon|\le20000$ and only these levels matter, by *Translated tail*.

On this chart, level $l$ accepts precisely the signed offsets in
$$
 [a_l(u),b_l(u)]=[\epsilon L_l(z),\epsilon R_l(z)]
$$
with reversed intervals taken as empty. The symbols $a_l,b_l$ here denote unscaled endpoints, with dependence on $\epsilon$ suppressed. Put $s_i=\alpha$, $s_j=-\gamma$. Uniformly on the chart,
$$
 L_l(z)=-\frac{1-s_l z}{B_l}+O_{C^2}(\epsilon),\qquad
 R_l(z)= \frac{1-s_l z}{A_l}+O_{C^2}(\epsilon). \tag{3}
$$
Indeed the two threshold equalities on the decreasing and increasing branches determine smooth functions of $(u,\epsilon)$ near $(u_b,0)$ by strict partial groups and nonzero slopes. At zero offset both branches have the same moving minimum. Taylor expansion after substitution $u=u_b+\epsilon z$ proves (3), with smooth continuation even for a negative available excess. In particular the unscaled endpoints have uniformly bounded derivatives in $u$ through every fixed order. The accepted scale range is an interval strictly inside the chart, by the opposite signs of the two scale slopes. The scaled rectangle
$$
 P_\epsilon(z)=[L_i(z),R_i(z)]\times[L_j(z),R_j(z)]
$$
has uniformly bounded sides, and its area has uniform error $O(\epsilon)$ from $S(z)$. For fixed $v,w$ the condition $(v,w)\in P_\epsilon(z)$ selects an interval of $z$ since each endpoint in (3) is strictly monotone for small $\epsilon$.

## Exact high frequencies

Let $\widehat a(h)$ be the coefficient of $e(h\xi)$ and $C_h=M\widehat a(h)$. We show
$$
 \sum_{h>H}|C_h|^2\ll\Lambda . \tag{4}
$$
First integrate in $\xi$. The two endpoints of the second arc give, up to signs, the expressions
$$
 \frac{M}{2\pi\mathrm i h\epsilon^3}
 \sum_k\int_{I_k}\omega(u)e(h(g(u)-d(u)))\,du,\qquad
 d=a_j\ \text{or}\ b_j ,
$$
where $I_k$ lies in the accepted scale range and is cut out by $a_i(u)\le f(u)-k\le b_i(u)$. We can take that scale range to be where both phase intervals are nonempty. On it $f-a_i$ and $f-b_i$ are strictly increasing with derivatives comparable to $\Lambda$. Hence the pieces $I_k$ are intervals for consecutive indices. Except for at most two truncated intervals their ends are the roots of $f(u)-d_1(u)=k$ with $d_1=a_i,b_i$. There are $O(M)$ pieces, disjoint since the first arc has length less than one. Their total length is at most $O(\epsilon)$.

Integrate by parts once with phase $h(g-d)$. The weight $\Lambda\omega/(g'-d')$ has bounded sup norm and first derivative. After taking out $O((h\epsilon)^{-2})$ using $M=\Lambda\epsilon$, the integrated remainder is $O(\epsilon)$ and the truncated endpoint contributions are $O(1)$. The other endpoint sums have phase $h(g-d)\circ(f-d_1)^{-1}$ at consecutive integers. The second derivative of the composition before multiplying by $h$ is positive and comparable to $1/\Lambda$, by the same quotient formula as for $Y''$ since the subtracted functions have bounded derivatives. Partial summation with the bounded variation weights and the second derivative bound give
$$
 |C_h|\ll(h\epsilon)^{-2}
 \left(1+M\sqrt{h/\Lambda}+\sqrt{\Lambda/h}\right).
$$
Here the trivial bound suffices when $h$ is comparable to or larger than $\Lambda$. Squaring and summing from $H+1$ proves (4).

## Exact low frequencies

For $1\le h\le H$ split at $f(u)=k+\epsilon v$ and use $w$ for the second scaled offset. Set $x=k+\epsilon v$, $U(x)=f^{-1}(x)$ locally and $D(x)=\Lambda\omega(U(x))/f'(U(x))$. Direct substitution gives
$$
 C_h=\iint e(-h\epsilon w)
       \sum_{k:\ (v,w)\in P_\epsilon(z(x))}
       D(x)e(hY(x))\,dv\,dw . \tag{5}
$$
Indeed integration in the shifted second coordinate contributes $\epsilon\,dw$, and $du=\epsilon\,dv/f'(u)$ on each translate of the first chart. The projected region is bounded. For fixed $v,w$ the sum is over an interval in the chart, and $D$ has bounded sup norm and variation.

For the low frequencies other than multiples of the exceptional denominator, the sum of $|C_h|^2$ is $O(\Lambda)$. Here are the estimates for clarity. Use the enlarged derivative range of Section 1. If no fraction with denominator $h$ lies there, the monotone derivative stays at distance at least $h\epsilon$ from integers after multiplication by $h$. The first derivative bound and partial summation cost $O(1/(h\epsilon))$, whose squares sum to $O(\epsilon^{-2})=O(\Lambda)$. For the other nonexceptional frequencies the squared bound is $O(M^2h/\Lambda+\Lambda/h)$. The first terms sum to $O(\Lambda)$. The second terms do also, since the relevant reciprocal sum is bounded. For reduced denominators $Q\le q'<2Q$ starting at $Q=1/(16\sqrt\epsilon)$ there are $O(1+\epsilon Q^2)=O(\epsilon Q^2)$ fractions by separation. Each contributes at most $(1+\ln(H/Q))/Q$ from multiples. The dyadic sum is bounded as in *Translated tail*. All estimates apply on translates of the integer lattice and on partial intervals. Integration in $v,w$ preserves the order of the $\ell^2$ bound.

For $q\mid h$, set $\theta=p/q$. Subtract $h\theta x$ in the phase in (5), restoring the factor $e(h\theta\epsilon v)$ since $h\theta k$ is integral. Now $|h(Y'-\theta)|\le226H\epsilon<1/2$. The uniform sum-integral comparison of *Translated tail*, (8), applies to a shifted lattice and costs $O(1)$ with the weight $D$ by partial summation. Substitute $x=f(u)$ in the integral, so $D(x)\,dx=\Lambda\omega(u)\,du$. We obtain
$$
 \begin{aligned}
 C_h&=M\int e(h\mu\Psi(z))\,F_h(z)\,dz+O(1),\\
 \Psi(z)&=\frac{g(u_b+\epsilon z)-\theta f(u_b+\epsilon z)}{\mu},\\
 F_h(z)&=\omega(u_b+\epsilon z)
          \int_{P_\epsilon(z)}e(h\epsilon(\theta v-w))\,dv\,dw .
 \end{aligned} \tag{6}
$$
All amplitudes are extended by zero off the accepted scales. They have uniformly bounded sup norm and Lipschitz constant. This follows by bounding the symmetric difference of two rectangular sections by a constant times the separation of their scale arguments using (3), also at collapsing sections. In particular
$$
 F_h(z)=\omega(u_b) S(z)+O(\epsilon+h\epsilon) \tag{7}
$$
uniformly. The restriction $h\epsilon\le1/1024$ need not make the last error negligible at each frequency. We will sum it with weight $1/h$.

## A stationary point through the boundary

The chart gives $\theta=\sigma+O(\epsilon)$, hence $z_0$ is bounded. Extend the smooth phase to a fixed larger interval in $z$ containing the support, the origin and every possible $z_0$ with a fixed margin. This is possible for all sufficiently small $\epsilon$ since $u_b$ is interior. There we have
$$
 \begin{aligned}
 \Psi'(z)&=K(z-z_0)+O(\epsilon\ln(2/\epsilon)),\\
 \Psi''(z)&=K+O(\epsilon),\qquad
 \Psi^{(r)}(z)=O(\epsilon^{r-2})\quad(r=3,4).
 \end{aligned} \tag{8}
$$
Indeed $\Psi'=(g'-\theta f')/(\Lambda\epsilon)$. Its leading constant term is $V_i(\sigma-\theta)/\epsilon$, and the log correction is $O(\ln\Lambda/(\Lambda\epsilon))=O(\epsilon\ln(2/\epsilon))$ uniformly since $\Lambda\ge\epsilon^{-2}$. Taylor expansion gives the remaining terms. There is a unique stationary point $z_s=z_0+O(\epsilon\ln(2/\epsilon))$ in the extended chart.

For $t\ge1$, uniformly in $h$ and these phases,
$$
 \int e(t\Psi(z))F_h(z)\,dz=
 e(t\Psi(z_s)+1/8)\frac{F_h(z_s)}{\sqrt{t\Psi''(z_s)}}
 +O\left(\frac{\ln(2+t)}{t}\right). \tag{9}
$$
For a proof, use $y=\operatorname{sgn}(z-z_s)\sqrt{2(\Psi(z)-\Psi(z_s))}$. Taylor's integral remainder and (8) give a uniformly bounded second derivative and a positive first derivative bounded above and away from zero, with value $\sqrt{\Psi''(z_s)}$ at $z_s$. The transformed amplitude including the Jacobian is uniformly Lipschitz with bounded support after zero extension. Subtract its value at zero times a fixed smooth compactly supported cutoff equal to one near zero. The cutoff integral has main term $e(1/8)/\sqrt t$ by the Fresnel integral with $e(y)=\exp(2\pi\mathrm i y)$, and error $O(1/t)$ by integration by parts on the tails. The difference amplitude vanishes linearly at zero, so its integral over $|y|\le t^{-1/2}$ is $O(1/t)$. On the complement integrate by parts with derivative $2\pi\mathrm i t y$ of the quadratic exponent. The absolute integral of the derivative of the difference amplitude divided by $y$, including differentiation of $1/y$, is $O(\ln(2+t))$ by Lipschitz continuity. This proves (9). Zero extension is essential here. At either endpoint the section vanishes, so even a stationary point on the boundary needs no half-weight term.

## Summation and coefficient

Since $M/\sqrt\mu=\sqrt\Lambda$, equations (6) and (9) give
$$
 C_h=\sqrt{\frac{\Lambda}{h}}\left[
 e(h\mu\Psi(z_s)+1/8)\frac{F_h(z_s)}{\sqrt{\Psi''(z_s)}}
 +O\left(\frac{\ln(2+h\mu)}{\sqrt{h\mu}}\right)\right]+O(1).
$$
After squaring, summing and dividing by $\Lambda$, the outside $O(1)$ costs $O((\sqrt{\Lambda H}+H)/\Lambda)=O(1)$. The inside error also costs $O(1)$, since
$$
 \sum_{h\ge1}\frac{\ln(2+h\mu)}{h\sqrt{h\mu}}\ll 1
 \qquad(\mu\ge1).
$$
Replacing $|F_h(z_s)|^2/\Psi''(z_s)$ by $\omega(u_b)^2 S(z_0)^2/K$ costs $O(\epsilon\ln(2/\epsilon)+h\epsilon)$ per term before the weight $1/h$, by (7), (8) and the Lipschitz bound on $S$. The weighted cost is bounded. Finally
$$
 \sum_{\substack{1\le h\le H\\q\mid h}}\frac1h
 =\frac1q\left(\ln\frac1{q\epsilon}+O(1)\right)
$$
since $q<1/(16\sqrt\epsilon)$ and $\epsilon$ is sufficiently small. Parseval for the centered mass uses the two conjugate signs and $\mu/M^2=1/\Lambda$. Together with (4) and the nonexceptional estimates this proves (2).

For the straight segments in (1) with $R=1$, substituting $x=f(u_b+\epsilon z)$ gives the same phase in (6) and replaces $F_h$ by $D_0(f'/\Lambda)B_{1,h}(z)$. This satisfies the same Lipschitz bound and (7), since $D_0 V_i=\omega(u_b)$. Thus the coefficients agree to the claimed bounded additive error for the two scaled variances. $\square$

# When is the scaled variance bounded?

Write $\|v\|=\operatorname{dist}(v,\mathbb Z)$. For an irrational number $\sigma$ define
$$
 \mathcal E(\sigma)=\limsup_{q\to\infty}
            \frac{\ln(1/\|q\sigma\|)}{q}.
$$

**Theorem 2.** A uniform strong bound $\operatorname{Var}_\xi a_\xi=O(1/\mu)$ throughout $\epsilon\to0$, $\mu\ge1$ holds exactly when $\sigma$ is irrational and $\mathcal E(\sigma)<\infty$. The same criterion already holds on $1\le\mu\le\epsilon^{-2}$ or even on the single path $\epsilon=\Lambda^{-a}$ for any fixed $0<a\le1/2$. More precisely:

* If $\sigma=P/Q$ in lowest terms, then
$$
 \mu\operatorname{Var}_\xi a_\xi=
 \frac{2\omega(u_b)^2 S(0)^2}{KQ}\ln(1/\epsilon)+O(1).
$$
* For every irrational $\sigma$ the scaled variance is $o(\ln(1/\epsilon))$. It stays bounded if $\mathcal E(\sigma)$ is finite. This includes any lower bound $\|q\sigma\|\ge c q^{-A}$ for some positive $c,A$, and even bounds of the form $\|q\sigma\|\ge c\exp(-Aq)$.
* For irrational $\sigma$ with $\mathcal E(\sigma)=\infty$ the scaled variance has infinite limsup but has bounded subsequences. Both statements hold on every fixed power path above. The arithmetic conditions concern the limiting ratio, with no requirement on the phases of the integer crossings.

**Proof.** All fractions in the enlarged derivative range satisfy $|p/q-\sigma|\le C\epsilon$ for some fixed $C$, by (3) of *Translated tail*. At the chart center the actual derivative is $\sigma+O(\ln\Lambda/\Lambda)=\sigma+o(\epsilon)$, so every fraction within $\epsilon/2$ of $\sigma$ with denominator below $1/(16\sqrt\epsilon)$ qualifies eventually. These facts give the rational case since the qualifying fraction is unique, $z_0=0$ and $S(0)>0$.

If $\sigma$ is irrational then qualifying denominators tend to infinity whenever they occur, giving the little-oh statement. The bound $\|q\sigma\|\le C q\epsilon$ yields
$$
 \frac{\ln(1/(q\epsilon))}{q}\le
 \frac{\ln(C/\|q\sigma\|)}q .
$$
This proves sufficiency of finite $\mathcal E$.

Conversely take a sequence with $\ln(1/\|q\sigma\|)/q\to\infty$. Reduce the fractions given by the nearest numerators to lowest terms. The reduced denominators still tend to infinity since the errors vanish and $\sigma$ is irrational. Writing $p/q$ now for the reduced fractions, their errors $d=|p/q-\sigma|$ satisfy $\ln(1/d)/q\to\infty$. Along $\epsilon=\Lambda^{-a}$ on the prescribed orbit, choose the smallest available gap at least $\sqrt d$. Then $\sqrt d\le\epsilon\le b^a\sqrt d$ by geometric spacing. We have $q\sqrt\epsilon\to0$, $d/\epsilon\to0$, and $\ln(1/(q\epsilon))/q\to\infty$. Thus this fraction qualifies with $z_0\to0$, proving divergence along a subsequence by (2).

Finally take infinitely many reduced $p/q$ with $|\sigma-p/q|<1/q^2$, for instance the continued fraction convergents. For a different reduced fraction $r/s$ with $s<q/2$,
$$
 |\sigma-r/s|\ge1/(qs)-1/q^2>1/q^2.
$$
Choose the largest available gap on the power path at most $1/(2Cq^2)$, increasing $C$ to at least one. This gap is comparable to $q^{-2}$. Any qualifying denominator is at least $q/2$, so its contribution in (2) is $O(\ln(q)/q)$. This gives bounded subsequences without any upper bound on the quality of the good approximants. $\square$

In fact for any admissible gap sequence the scaled variance tends to infinity exactly when the nonnegative expression in (2) does. The factor $S(z_0)^2$ matters for sequences approaching the boundary, where an exceptionally good denominator alone need not produce a large variance. The bounded remainder gives no general limit for the scaled variance in the bounded case.

# Reproduction and arithmetic limitations

Run with Python 3.10 or newer and assertions enabled in the proof directory.

    python3 verify_minima.py | diff - minima-checks.txt
    python3 verify_translated_minimum.py | diff - translated-minimum-checks.txt
    python3 verify_translated_tail.py | diff - translated-tail-checks.txt
    python3 verify_translated_variance.py | diff - translated-variance-checks.txt

The last checker starts from the rational root and anchor boxes of radius $10^{-14}$ and the scale boxes of radius $10^{-13}$ from *Minima*. It uses the outward integer intervals of *Maximizer*, the logarithm enclosures of *Switches* and the derivatives of *Distribution*. The curvature calculation from *Shrinking lower tail* gives $K/V_i^2$. The first three checkers supply the branch exclusions and the derivative and frequency margins used in the reduction.

| $b$ | $\sigma$ | $K$ |
|---:|:---:|:---:|
| 2 | $(0.71609489407,0.71609489410)$ | $(0.0365760673,0.0365760677)$ |
| 4 | $(0.51245852299,0.51245852302)$ | $(0.0241034358,0.0241034361)$ |

| $b$ | $V_i/K$ | $2\omega(u_b)^2 S(0)^2/(K\cdot10^{15})$ |
|---:|:---:|:---:|
| 2 | $(288.736793,288.736796)$ | $(1.560254,1.560257)$ |
| 4 | $(539.592966,539.592969)$ | $(0.081628,0.081631)$ |

For both ratios the tighter internal intervals give $\|q\sigma\|>3\cdot10^{-6}$ for every $1\le q\le100000$. The checker multiplies both endpoints by each integer $q$ and tests the distances to the enclosing integers before decimal rounding. This excludes rationality with these denominators only. It does not establish irrationality, a bound on $\mathcal E$, or which asymptotic case actually occurs for either optimizer.

# Scope

In $a_\xi=\epsilon^{-3}\Pr_U(X_\xi(U)\le L_b+\epsilon)$ the scale $U$ has density $1/(u\ln b)$ on $[1,b]$. The variance instead samples one uniform translation $\xi$ of the second active phase, held fixed across blocks. Other translations are deterministic and may vary with $N$. This calculation of marginal variances does not assume independence between blocks. It does not identify behavior at zero shift, where the unshifted phase model approximates the original recursion.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The variance over translations gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.

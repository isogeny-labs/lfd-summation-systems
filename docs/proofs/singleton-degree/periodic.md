# Periodic correction to entropy loss on selected spaces

The first correction in *Skewness* leaves an error of order $a/\sqrt k$ in the reference calculation. Two effects can contribute on that scale. The central part of the Fourier integral gives the fourth cumulant and the square of the third. Peaks away from zero give a periodic function of the information threshold. We determine both terms and show that the periodic term can have either sign on attainable sequences.

## Setting

Use the sparse tower of *Geometric* and *Entropy*, with $F=\mathbb F_{2^n}$, $n=2m$ and $\sigma(c)=c^{2^f}$ for fixed $f\mid n$. The curve $Y^2+cY=c^3+A_2c^2+b_0$ is defined over $\mathbb F_{2^f}$, $b_0\ne0$. Prescribe the input and target lists $H,T_{\rm lab}$ of binary trace forms, of lengths $a+1,d+1$ with first coefficient one and independent coefficients within each list. Assume
$$
 a\to\infty,\qquad a\le n^{0.03},\qquad d=o(a),\qquad k\sim n/a .
$$
A setting specifies $k$ distinct shifts $I$ modulo $n/f$ and an attainable pattern $\mathbf z$ of $(T_{\rm lab}(\sigma^ic))_{i\in I}$. Choose a start uniformly among the $L=2^{n-o(n)}$ nonzero rational target coordinates with this pattern. At each $c'=\sigma^ic$ count the unordered pairs of distinct inputs $x,y$ in the same binary $m$-space $U$ satisfying
$$
 x^2y^2+c'xy+(c')^2(x+y)^2+b_0=0
$$
by their unordered marks $[H(x),H(y)]$. Let $P_U$ be the law of the full vector over the shifts.

In the reference law $Q$ the entries are independent Poisson counts. Write $s=2^{a+1}$. The means at marks $[u,v]$ are $2/s^2$ for unequal labels and $1/s^2$ for equal labels, subject to $u_0+v_0=\tau=(z_i)_0+\operatorname{Tr}A_2$. Other entries always vanish under both laws. Invariance of absolute trace makes $\tau$ common to all shifts. Thus the one-shift information variables under $Q$ are independent and identically distributed.

For $J=-\log_2 Q$ on its support put
$$
 \begin{aligned}
 \mathcal H&=\mathbb E_Q J,\qquad \sigma_J^2=\mathcal V=\operatorname{Var}_Q J,\\
 \kappa_3&=\mathbb E_Q(J-\mathcal H)^3,\qquad
 \kappa_4=\mathbb E_Q(J-\mathcal H)^4-3\sigma_J^4,\qquad
 \lambda_j=\kappa_j/\sigma_J^j\quad(j=3,4).
 \end{aligned}
$$
Use the **exact** cumulants throughout, including the skewness term. With $\varphi,\Phi$ the standard normal density and distribution function, put
$$
 b=2a+1,\qquad \ell=\log_2 L,\qquad w=(\ell-\mathcal H)/\sigma_J,\qquad
 G(w)=\varphi(w)-w(1-\Phi(w)).
$$
Let $\{x\}$ denote fractional part and $B_2(x)=x^2-x+1/6$. Define
$$
 \begin{aligned}
 P_{\rm per}&=\mathbb E_Q B_2(\{(J-\ell)/b\}),\\
 F(w)&=\sigma_J G(w)+\sigma_J\varphi(w)\left[
 \frac{\lambda_3 w}{6}+\frac{\lambda_4(w^2-1)}{24}
 +\frac{\lambda_3^2(w^4-6w^2+3)}{72}\right]
 -\frac{b^2}{2\sigma_J}\varphi(w)P_{\rm per}.
 \end{aligned}
$$

**Theorem.** Fix a nonempty family of $D=o(a)$ settings with common masks before completing $U$, with $k\sim n/a$ uniformly. At each sufficiently large step at least $2^{n^2/4-O(n^{1.96})}$ choices of $U$ extending the preceding space retain the earlier geometric conclusions and satisfy simultaneously
$$
 \mathcal H-H(P_U)=F(w)+o(a/\sqrt k),\qquad
 D_{\rm KL}(P_U\Vert Q)=F(w)+o(a/\sqrt k).
$$
The errors are absolute in bits and uniform in $w$. For the reference law alone we prove
$\mathbb E_Q(J-\ell)_+=F(w)+o(1/\sqrt k)$
for every real $\ell$. The smaller family range compared with *Skewness* is used to transfer the finer estimate.

## Notation for the Fourier calculation

Let $Z=(J-\mathcal H)/\sigma_J$, $\psi(t)=\mathbb E_Q e^{itZ}$ and $T=2\pi\sigma_J/b\asymp\sqrt k$. The one-shift information is $Y=c_0+bN+R$, with $c_0=(\log_2 e)/2$, total count $N\sim\operatorname{Pois}(1/2)$ and $R$ the number of occurrences at equal marks plus the sum of log-factorials. As in *Skewness*, $0\le R\le N+\log_2(N!)$ and $\Pr(R\ne0)=O(1/s)$. In particular $\sigma_J\sim b\sqrt{k/2}$ and $\mathbb E|Y-\mathbb E Y|^p=O_p(b^p)$ for every fixed positive integer $p$.

# Shape near each Fourier peak

For fixed real $u$ and integer $j$ we have
$$
 \psi(jT+u)=\psi(jT)e^{-u^2/2}+o(1). \tag{1}
$$
The estimate is uniform in $j$ and on compact $u$-intervals. Write the one-shift information as $Y=(\log_2 e)/2+bN+R$ as in *Skewness*. Put
$$
 A=e^{2\pi i j R/b},\qquad B=e^{iu(Y-\mathbb E Y)/\sigma_J},\qquad
 d_A=\sqrt{1-|\mathbb E A|^2}.
$$
Here $A$ differs from the one-shift factor at $jT$ by a deterministic unit phase because $N$ is integer. Let $E=\{R\ne0\}$. We have $\Pr(E)=O(1/s)=o(1)$, with $s=2^{a+1}$. Since $A-1$ vanishes off $E$, Cauchy–Schwarz gives
$$
 d_A^2=\mathbb E|A-1|^2-|\mathbb E(A-1)|^2
 \ge (1-\Pr(E))\mathbb E|A-1|^2 .
$$
Also $\|B-1\|_4=O(k^{-1/2})$ for bounded $u$, by the fourth moment in *Skewness*. Thus
$$
 \begin{aligned}
 |\mathbb E(AB)-\mathbb E A\,\mathbb E B|
 &\le \|A-1\|_2\,\|1_E(B-\mathbb E B)\|_2\\
 &\le O(d_A)\Pr(E)^{1/4}\|B-\mathbb E B\|_4
 =o(d_A/\sqrt k),
 \end{aligned}
$$
where the bound is zero when $d_A=0$.

More precisely the covariance is bounded by $C d_A s^{-1/4}|u|/\sqrt k$ for all real $u$, using $|e^{ix}-1|\le|x|$. For $|u|\le T/2$ both $|\mathbb E AB|$ and $|\mathbb E A\,\mathbb E B|$ are at most $\exp(-c u^2/k)$. Indeed the events of zero counts and of one count at an unequal mark have probabilities bounded below, and the phase difference on them is $bu/\sigma_J$ modulo $2\pi$. The independent-copy bound of *Skewness*, Section 2, gives this estimate for $AB$ and $B$.

If $d_A\ge2|u|/\sqrt k$, the distance in $L^2$ from $AB$ to the constants is at least $d_A-\|B-1\|_2\ge d_A/2$, using $\operatorname{Var}Y=\sigma_J^2/k$. Thus both moduli are also at most $\exp(-d_A^2/8)$. Combining the two bounds by their geometric mean, or using $kd_A^2<4u^2$ in the other case, bounds their maximum by $\exp(-c'(u^2/k+d_A^2))$. Telescoping the $k$th powers, restoring the deterministic phases and using boundedness of $x e^{-c''x^2}$ for $x=\sqrt k\,d_A$ gives
$$
 |\psi(jT+u)-\psi(jT)\psi(u)|\le C s^{-1/4}|u|e^{-c''u^2}
 \qquad (|u|\le T/2). \tag{2}
$$
Here and below positive absolute constants may change. Since $\psi(u)\to e^{-u^2/2}$ uniformly on compact intervals by *Skewness*, this proves (1).

# Smooth terms from the central interval

Let $H_j$ be the probabilists' Hermite polynomials, defined by $H_j\varphi=(-1)^j\varphi^{(j)}$. Use the signed comparison
$$
 d\nu(x)=\varphi(x)\left(1+\frac{\lambda_3 H_3(x)}6+
 \frac{\lambda_4 H_4(x)}{24}+\frac{\lambda_3^2 H_6(x)}{72}\right)\,dx.
$$
It has mass one and mean zero. Its Fourier transform $\widehat\nu(t)$ is $e^{-t^2/2}$ times the same polynomial with $H_j$ replaced by $(it)^j$, by integration by parts. Cumulant additivity and the one-shift bounds give $\lambda_3=O(k^{-1/2})$ and $\lambda_4=O(k^{-1})$.

We claim
$$
 \int_0^{T/2}\frac{|\psi(t)-\widehat\nu(t)|}{t^2}\,dt=O(k^{-3/2}),
 \qquad
 \int_{-T/2}^{T/2}|\psi(t)-e^{-t^2/2}|\,dt=O(k^{-1/2}). \tag{3}
$$
For $|t|\le k^{1/12}$ expand the natural logarithm of each one-shift characteristic function about one. Write $X=(Y-\mathbb EY)/\sigma_J$, so $\mathbb E|X|^p=O_p(k^{-p/2})$. If $z=\mathbb E e^{itX}-1$, then $|z|\le t^2/(2k)$. Taylor expansion to degree four in $t$ followed by $z-z^2/2+O(|z|^3)$ for the logarithm gives after summing
$$
 \log\psi(t)=-t^2/2+A_3+A_4+O(k^{-3/2}|t|^5),
 \qquad A_j=\lambda_j(it)^j/j!.
$$
The logarithm denotes the sum of the local branches at one. The fourth coefficient includes the subtraction of three times the squared variance from $-z^2/2$. The fifth absolute moment bounds the first Taylor remainder and $|t|/\sqrt k\le1$ absorbs higher powers.

On this range the $A_j$ and the remainder are bounded. Exponentiating and retaining $1+A_3+A_4+A_3^2/2$ leaves an absolute error at most
$$
 C k^{-3/2}e^{-t^2/2}(|t|^5+|t|^7+|t|^8+|t|^9).
$$
Indeed the additional terms are bounded by a constant times $|A_3A_4|+|A_4|^2+|A_3|^3$ and the logarithmic remainder, all multiplied by the Gaussian. On the rest of $[-T/2,T/2]$, the two-event estimate gives $|\psi(t)|\le e^{-ct^2}$. Integrating proves (3), since the extra polynomial terms in $\widehat\nu$ have absolute integrals $O(k^{-1/2})$.

# Summing the peaks

Using $x_+=(|x|+x)/2$ and the integral representation of $|x|$ from *Skewness*, Section 3, the difference
$\mathbb E(Z-w)_+-\int(x-w)_+\,d\nu(x)$ equals
$$
 -\frac1\pi\operatorname{Re}\int_0^\infty e^{-itw}
 \frac{\psi(t)-\widehat\nu(t)}{t^2}\,dt. \tag{4}
$$
The finite first absolute moments justify the formula, with equal masses and means canceling the constant and linear terms. On the central interval apply (3). For $t\ge T/2$ the weighted integral of $|\widehat\nu|$ is exponentially small in $k$.

For $j\ge1$ write $t=jT+u$ with $|u|\le T/2$. The integral of $|\psi(jT+u)-\psi(jT)e^{-u^2/2}|$ over this interval is $O(s^{-1/4}+k^{-1/2})$ by (2) and (3), uniformly in $j$. Since $t\ge jT/2$, the weighted cost summed over $j$ is $O((s^{-1/4}+k^{-1/2})/T^2)$. In the remaining Gaussian integrals replace $t^{-2}$ by $(jT)^{-2}$ at total cost $O(T^{-3})$ using
$$
 |t^{-2}-(jT)^{-2}|\le C|u|/(jT)^3 .
$$
Extending each Gaussian integral to the whole line then costs $O(e^{-ck})$ in total. These estimates are independent of $w$.

The Fourier integral of $e^{-u^2/2}$ at $w$ is $2\pi\varphi(w)$. Thus (4) equals
$$
 -\frac{2\varphi(w)}{T^2}
 \sum_{j\ge1}\frac{\operatorname{Re}(e^{-ijTw}\psi(jT))}{j^2}
 +O(k^{-3/2}+s^{-1/4}/k).
$$
The phase in the sum is determined by $T(Z-w)=2\pi(J-\ell)/b$. The absolutely convergent series
$$
 B_2(\{x\})=\frac1{\pi^2}\sum_{j\ge1}\frac{\cos(2\pi jx)}{j^2}
$$
follows from two integrations by parts for the Fourier coefficients and continuity at the endpoints. We may average it term by term. Multiplication by $\sigma_J$ now gives the periodic contribution $-b^2\varphi(w)P_{\rm per}/(2\sigma_J)$, including its sign.

For $j\ge2$, two integrations by parts give
$\int_w^\infty(x-w)H_j(x)\varphi(x)\,dx=H_{j-2}(w)\varphi(w)$.
The constant density term integrates against the positive part to $G(w)$. Adding these terms proves
$$
 \mathbb E_Q(J-\ell)_+=F(w)+
 O\left(\frac a k+\frac{a}{\sqrt k\,s^{1/4}}\right). \tag{5}
$$
This is $F(w)+o(1/\sqrt k)$ since $a=o(\sqrt k)$ and $s=2^{a+1}$.

# When the periodic term survives

Write $v_R=\operatorname{Var}R$ and define the dimensionless variance and phase
$$
 \rho=\frac{k v_R}{b^2},\qquad
 \theta=\frac{k(c_0+\mathbb E R)-\ell}{b}.
$$
Then
$$
 \begin{aligned}
 v_R&\sim
 \begin{cases}
 1/s &(\tau=0),\\
 1/(2s^2)&(\tau=1),
 \end{cases}\\
 P_{\rm per}
 &=\frac1{\pi^2}\sum_{j\ge1}
 \frac{e^{-2\pi^2 j^2\rho}\cos(2\pi j\theta)}{j^2}+o(1).
 \end{aligned} \tag{6}
$$
The $o(1)$ here is sufficient for the theorem's scale $a/\sqrt k$. For the sharper reference bound (5) use the exact expectation defining $P_{\rm per}$.

Indeed $R$ is a sum of independent contributions from positive means $x$. An unequal mark contributes $\log_2(V!)$ with $V\sim\operatorname{Pois}(x)$, and an equal mark contributes $V+\log_2(V!)$. For each of the first three raw moments the unequal contribution gives $x^2/2+O(x^3)$ and the equal one gives $x+O(x^2)$. These follow by isolating the first nonzero count and bounding the tail with the convergent series at $x=1$. The variances have the same leading terms. There are $s^2/4$ unequal marks of rate $2/s^2$ in class one. In class zero there are $s^2/4-s/2$ such marks and $s$ equal marks of rate $1/s^2$. Summing proves the claim about $v_R$. The sums of the first, second and third raw component moments are each $O(v_R)$, so expansion of the cube using independence gives $\mathbb E R^3=O(v_R)$ and $\mathbb E|R-\mathbb ER|^3=O(v_R)$.

For each fixed $j\ge1$ use $t_j=2\pi j/b$. Since $N$ is integer, the harmonic of $(J-\ell)/b$ equals
$$
 e^{2\pi i j\theta}
 \left(\mathbb E e^{it_j(R-\mathbb E R)}\right)^k.
$$
The logarithm of the second factor, taken as $k$ times a local logarithm, is $-2\pi^2j^2\rho+O_j(\rho/b)$ by the third absolute moment bound. For bounded $\rho$ this gives an additive $o(1)$ error in the harmonic. For $\rho\to\infty$ the real part tends to $-\infty$ and both amplitudes vanish. This covers arbitrary sequences by subsequences. The summable bound $1/j^2$ gives (6) uniformly in the phase.

Thus for $\rho\to0$ we have $P_{\rm per}=B_2(\{\theta\})+o(1)$. For $\rho\to\rho_0\in(0,\infty)$ the limiting periodic function of the phase has nonzero first Fourier coefficient, though it can vanish at individual phases. For $\rho\to\infty$ the entire correction is $o(a/\sqrt k)$.

# Transfer to one common space

For each setting and a random completion of the common seed let $A_U$ be the sum of the three nonnegative errors
$$
 \begin{aligned}
 &\mathbb E_{P_U}|-\log_2 P_U-\min(J,\ell)|,\\
 &|\mathbb E_{P_U}\min(J,\ell)-\mathbb E_Q\min(J,\ell)|,\\
 &|\mathbb E_{P_U}(J-\ell)_+-\mathbb E_Q(J-\ell)_+|.
 \end{aligned}
$$
By *Entropy*, (3) and (4), $\mathbb E_U A_U=O(k^{-1/2})$ uniformly. These are bounds before selection, including starts in short orbits and targets with solutions in the seed. Trace compatibility gives $P_U\ll Q$. Since $J-\min(J,\ell)=(J-\ell)_+$, the discrepancies of $\mathcal H-H(P_U)$ and $D_{\rm KL}(P_U\Vert Q)$ from $\mathbb E_Q(J-\ell)_+$ are each at most $A_U$.

Sum $\sqrt k\, A_U/a$ over the prescribed settings. Its expectation is $O(D/a)=o(1)$, so it is at most $\sqrt{D/a}$ with probability $1-o(1)$ by Markov's inequality. Thus (5) transfers to all settings with the claimed error. These settings also meet the family hypotheses of *Skewness*, *Entropy* and *Geometric*. Intersecting the earlier selections, including preservation of the prescribed orbit, leaves a fraction $e^{-1/2}+o(1)$ of completions. There are at least $2^{m(m-r)}$ completions before selection by counting graphs in the quotient by a seed of dimension $r=O(n^{0.96})$. This proves the abundance, and each selected space can serve at the next step.

The degree dichotomy of *Conditioned* is unchanged. For arbitrary offsets and nonzero coefficients $b_*,c$, specialize the target and restrict the allowed input labels to $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives a unit through degree $2(a+1)+1$. Otherwise the earlier description of affine consequences through the cap and the iterative Boolean degree lower bound $\Omega((n/\log n)^{1/3})$ for obtaining a reduced basis hold for every binary basis and monomial order. The distributional comparison uses zero offsets and the fixed curve. $\square$

# Attainable examples with opposite signs

Take $d=0$, $a=\lfloor n^{0.03}\rfloor$ and either trace class. Then $\rho\to0$ and $k\mathbb E R=o(1)$ by the component estimates above. A repeated trace pattern has rank one and is attainable for every choice of distinct shifts. By *Window*, (1), $\ell=n-2+o(1)$, independent of the shift set. Write $H_*,V_*$ for the single-shift mean and variance, with $H_*\sim a$ and $V_*\sim 2a^2$. Fix $w_0\in\mathbb R$ and put
$$
 k_*=(n-2)/H_*,\qquad
 k_0=\left\lfloor k_*-w_0\sqrt{k_*V_*}/H_*+\tfrac12\right\rfloor .
$$
At $k_0$ the normalized threshold tends to $w_0$, and this holds for $k=k_0+O(b)$ since $b=o(\sqrt{k_*})$. All these $k$ are eventually at most $n/f$ and asymptotic to $n/a$.

For any desired phase $\alpha$ modulo one choose an integer $0\le h\le\lceil b/c_0\rceil$ so that $((k_0+h)c_0-(n-2))/b$ is within $c_0/b$ of $\alpha$ on the circle. The arithmetic progression advances by $c_0/b$ and covers at least one period. Use the first $k=k_0+h$ shifts. Then $\theta\to\alpha$ modulo one. Choose $\alpha=0$ and $\alpha=1/2$ as a family of two settings, so both conclusions hold on a common space.

Let $F_{\rm sm}$ denote $F$ with its last, periodic term deleted. Since $b^2\sqrt k/(2\sigma_J a)\to\sqrt2$, for either loss $L_{\rm loss}$ we obtain
$$
 \frac{\sqrt k}{a}\big(L_{\rm loss}-F_{\rm sm}(w)\big)
 \ \longrightarrow\ -\sqrt2\,\varphi(w_0) B_2(\alpha).
$$
The values of $B_2$ are $1/6$ and $-1/12$ respectively. The smooth terms alone therefore miss the target accuracy even when evaluated at the actual threshold in each setting.

This establishes necessity for the stated sequences. The result gives no uniform assertion over all shift subsets, and the expected clipping bound does not identify the geometric contribution at order $1/\sqrt k$. The preceding geometric and degree results await independent review.

# Reproducible checks

Run `python3 verify_periodic.py | diff - periodic-checks.txt` in the manuscript directory using Python 3.10 or newer and assertions enabled.

- At 129 grid points, including integers, the script compares the polynomial with 8,192 Fourier harmonics using the absolute tail bound $1/(\pi^2\cdot8192)$ plus $10^{-13}$.
- For both trace classes and $a=4,8,16$ it computes the component variances and first harmonic moduli from Poisson series through count 24. The ratio to the predicted variance differs from one by less than $1/s$. At three choices of $k$ per case, chosen for $\rho$ near $0.001,0.05,1$, the first harmonic modulus differs from the prediction by less than $0.03$.
- For trace class one, $a=16$, $k=512,2048,8192$, test three thresholds at each of phases zero and one half for the information with log-factorials removed. This simpler information equals $kc_0+bN_{\rm tot}$ with $N_{\rm tot}\sim\operatorname{Pois}(k/2)$. Sum relative Poisson weights from zero to $k$ and check the geometric tail. Removing the log-factorials changes the expected positive part by at most $k/(2s^2)$ since $\log_2(j!)\le\binom j2$. The periodic extension of $B_2$ is 1-Lipschitz, so its expectation changes by at most $k/(2bs^2)$. The smooth terms use the original cumulants computed from the scalar series. With these allowances and $10^{-8}$ for numerics, the residual after adding the periodic term is below one tenth of its calculated magnitude in all 18 tests.

The floating-point tests are diagnostics for the reference law. They do not certify asymptotic convergence or measure finite geometric errors.

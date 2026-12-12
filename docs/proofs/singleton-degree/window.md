# Second-order bounds for marked solution counts

The leading threshold of *Sharp* is $k\sim n/a$. We ask how the approximation changes near that threshold. There are two distinct questions. How accurately could **any** empirical distribution with $L$ equally weighted samples approximate the reference law? How accurately can the **geometric** samples coming from a common binary space do so? We give the limiting profile for the first question and one-sided estimates for the second.

## The laws

Fix an ordinary curve $E:Y^2+xY=x^3+A_2x^2+b_0$ over $\mathbb F_{2^f}$, with $b_0\ne0$ and $f$ fixed. In a field $F=\mathbb F_q$ on the tower of *Conditioned*, write $q=2^n=M^2$, $n=2m$, $N=n/f$ and $\sigma(c)=c^{2^f}$. For absolute trace $\operatorname{Tr}$, use
$$
 H(x)=(\operatorname{Tr}(\lambda_jx))_{j=0}^a,\qquad
 T(c)=(\operatorname{Tr}(\mu_jc))_{j=0}^d ,
$$
with $\lambda_0=\mu_0=1$ and each coefficient list binary independent. Prescribe the lists before choosing a binary $m$-space $U$. Assume $a\to\infty$, $a\le n^{0.03}$ and $d=o(a)$.

For a nonzero rational target coordinate $c$ count the unordered pairs of distinct inputs in $U$ satisfying
$$
 x^2y^2+cxy+c^2(x+y)^2+b_0=0 .
$$
Let $Z_c$ classify these solutions by the multiset $[H(x),H(y)]$, called a mark. Write $s=2^{a+1}$ for the number of labels and $p=s(s+1)/2$ for the number of marks.

Consider $I\subseteq\mathbb Z/N\mathbb Z$ of size $k\sim n/a$. Let $h$ be the binary rank on $F$ of $T_I(c)=(T(\sigma^ic))_{i\in I}$, and take a pattern $\mathbf z$ in its image. For a uniform start among the $L$ nonzero rational target coordinates with $T_I(c)=\mathbf z$, let $P_U$ denote the law of $(Z_{\sigma^ic})_{i\in I}$. By *Frobenius*, Section 2,
$$
 h\le1+kd=o(n),\qquad L=2^{n-h-1}+O(2^{n/2}),\qquad
 \log_2 L=n-h-1+o(1). \tag{1}
$$
These are counts of starts, including those in short orbits.

The reference $Q$ is the product of independent Poisson counts at all shifts and marks. At position $i$ let $\tau_i=(z_i)_0+\operatorname{Tr}A_2$. A mark $[u,v]$ has mean zero unless $u_0+v_0=\tau_i$. The positive means are
$$
 \ell=2/s^2\quad(u\ne v),\qquad \ell'=1/s^2\quad(u=v).
$$
All $\tau_i$ are equal for actual patterns by trace invariance. We allow mixed classes in the calculations for the abstract product.

## Results

Write $\mathcal H$ and $\mathcal V$ for the mean and variance of $-\log_2 Q(X)$ under $X\sim Q$, and let $\Phi$ be the standard normal distribution function. Put
$$
 c_*=\frac{1+\log_2 e}{2},\qquad
 w_L=\frac{\log_2 L-\mathcal H}{\sqrt{\mathcal V}}.
$$

**Theorem 1 (sample-size limit).** Uniformly in the trace classes, $\mathcal H=k(a+c_*+o(1))$ and $\mathcal V\sim 2ka^2$. Section 2 gives exact formulas. Among all empirical distributions $P$ of $L$ equally weighted observations, allowing repetitions,
$$
 \inf_P d_{\rm TV}(P,Q)=1-\Phi(w_L)
 +O\left(\frac{1+(\log_2 k)/a}{\sqrt k}\right). \tag{2}
$$
This holds uniformly in positive integers $L$. It gives a lower bound, up to the stated error, for every geometric $P_U$.

**Theorem 2 (selected spaces).** Along the same nested construction, there is an absolute $C$ such that the error $d_{\rm TV}(P_U,Q)$ tends to zero simultaneously in all cells and shift sets with
$$
 n-ak\ge C k(\log_2 a+d). \tag{3}
$$
For a prescribed sequence of individual shift sets and patterns the sufficient condition improves to
$$
 n-ak\ge h+C k. \tag{4}
$$
In particular the margin in (4) is $O(k)$ for $h=O(k)$. The same spaces can satisfy both conclusions while retaining the abundance, degree dichotomy and prescribed orbit of *Sharp*. Neither claim identifies a Gaussian profile for those spaces.

# Information content of the product

Let $k_0$ be the number of shifts with $\tau_i=0$. At a shift with $\tau_i=1$ there are $s^2/4$ unordered compatible unequal pairs and no equal pairs. At $\tau_i=0$ there are $2\binom{s/2}2=s^2/4-s/2$ compatible unequal pairs and $s$ equal ones. Thus the multiplicities of the two positive means are
$$
 m_1=ks^2/4-k_0s/2,\qquad m_2=k_0s,\qquad
 m_1\ell+m_2\ell'=k/2 .
$$

For $V\sim\operatorname{Pois}(x)$ let $b_x=\log_2(1/x)$, $g(j)=\log_2(j!)$, and define
$$
 A_x=\mathbb E g(V),\qquad B_x=\mathbb E g(V)^2,\qquad
 D_x=\mathbb E\log_2(V+1).
$$
These are absolutely convergent series with weights $e^{-x}x^j/j!$. The information of a single count is $x\log_2 e+b_x V+g(V)$. Using $\mathbb E[Vg(V)]=x\mathbb E g(V+1)$ gives
$$
 \begin{aligned}
 H_x &= x(\log_2 e+b_x)+A_x,\\
 V_x &= xb_x^2+2b_x xD_x+B_x-A_x^2,\\
 \mathcal H &= m_1H_\ell+m_2H_{\ell'}
   =k(a+c_*)+k_0/s+m_1 A_\ell+m_2 A_{\ell'},\\
 \mathcal V &= m_1V_\ell+m_2V_{\ell'} .
 \end{aligned} \tag{5}
$$
Here $\mathbb E g(V)^2$ denotes the second moment. The correction $k_0/s$ arises from the extra bit per occurrence of a repeated mark. Each positive mean contributes the factorial term, even for unequal labels.

For $0<x\le1/2$ the first nonzero term of $A_x$ occurs at two, giving $A_x=x^2/2+O(x^3)$. Also $B_x=O(x^2)$ and $D_x=O(x)$, by bounding the remaining factorial series at $1/2$. Consequently
$$
 \begin{aligned}
 \mathcal H&=k(a+c_*)+k_0/s+
 \frac{k}{2s^2}-\frac{k_0}{2s^3}+O(k/s^4),\\
 \mathcal V&=\frac{k}{2}(2a+1)^2+\frac{k_0}{s}(4a+3)+O(ka/s^2).
 \end{aligned} \tag{6}
$$
In the first line, the quadratic contribution is $(m_1\ell^2+m_2{\ell'}^2)/2$. The leading variance is $2ka^2(1+o(1))$. For centering the transition one should use (5) if the residual in a truncated expansion is comparable to $a\sqrt k$. For example when $k_0=k$, dropping the $k/s$ term alone moves the center by many standard deviations if $\sqrt k/(as)\to\infty$.

## A uniform central limit estimate

Group the information by shift. Within one shift the sum $Y$ of all counts is Poisson of mean $1/2$. The sum of their log-factorials is at most $\log_2(Y!)$ by the multinomial coefficient. Hence the entire information at a shift is nonnegative and bounded by
$$
 \tfrac12\log_2 e+(2a+2)Y+\log_2(Y!).
$$
Its centered third absolute moment is $O((a+1)^3)$ uniformly in the trace class, by finiteness of all moments of $Y$. The $k$ shift contributions are independent. The Berry–Esseen inequality for independent summands and (5) now give
$$
 \sup_{u\in\mathbb R}
 \left|\Pr\left\{\frac{-\log_2 Q(X)-\mathcal H}{\sqrt{\mathcal V}}
 \le u\right\}-\Phi(u)\right|=O(k^{-1/2}). \tag{7}
$$
No independence of the actual conjugate targets is used in this calculation.

# The best law with a finite number of samples

For any countable law $Q$ put $J=-\log_2 Q(X)$ for $X\sim Q$. Write $E_L(Q)$ for the infimum in (2). For every $b>0$,
$$
 \Pr(J>\log_2 L+b)-2^{-b}
 \le E_L(Q)\le
 \Pr(J>\log_2 L-b)+2^{-b}. \tag{8}
$$
Indeed, a set of at most $L$ atoms can capture at most $2^{-b}$ mass from the event on the left. Test the complement of the empirical support in total variation. For the upper bound retain atoms with $Q(x)\ge 2^b/L$. There are at most $L2^{-b}$ such atoms. Assign $\lfloor LQ(x)\rfloor$ observations to each and allocate the rest arbitrarily. The lost overlap $\sum_x(Q(x)-P(x))_+$ is at most the discarded mass plus $2^{-b}$. This is total variation.

Take $b=(\log_2 k)/2$ for $k>1$. Using (7) in (8) and the bounded normal density costs at most $O(k^{-1/2}+b/\sqrt{\mathcal V})$. This proves (2) and Theorem 1. In particular if $w_L\to w$ in the extended real line, the best empirical error tends to $1-\Phi(w)$.

## Consequences for the geometric sample

By (1), every space has distance at least $1-\Phi((n-h-1-\mathcal H)/\sqrt{\mathcal V})-o(1)$. If $n-ak-h\le(c_*-\epsilon)k$ for any fixed $\epsilon>0$, this distance tends to one since $\sqrt k/a\to\infty$ under the mask growth assumption. More generally, vanishing distance requires $(n-h-1-\mathcal H)/\sqrt{\mathcal V}\to+\infty$. If that ratio tends to $+\infty$, (2) guarantees an accurate **unrestricted empirical law**, with no assertion that it comes from a subspace.

The window in sample-size bits has scale $\sqrt{\mathcal V}\sim a\sqrt{2k}$. To express this in shifts, consider a family with $h$ constant across the sizes under comparison and the same trace class throughout. With $H_*=\mathcal H/k$ and $V_*=\mathcal V/k$ fixed at that step put $k_*=(n-h-1)/H_*$. If
$$
 k=k_*+u\sqrt{k_* V_*}/H_*+o(\sqrt{k_*})
$$
for fixed $u$, then $w_L\to-u$ and $E_L(Q)\to\Phi(u)$. The shift scale here is asymptotic to $\sqrt{2k_*}$. Trace-only target masks give $h=1$ for every nonempty set. When ranks change with $I$, the formula in bits accounts for that variation directly.

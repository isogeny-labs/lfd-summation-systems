# Covering all slow scales by one interval of roots

For the original recursion use $b=2$ or $4$ and $I(\rho)=1-\rho+\rho\ln\rho$ as in *Recursion*. Its endpoint formula is
$$
 L_b=\min_{1\le u\le b}\max\left\{C_{\rm mid},
    \sup_{i,\rho:\ I(\rho)=ub^{-i},\ 0<\rho<2} h(\rho)\right\},
 \qquad
 h(\rho)=\min_{v\bmod1}\max_{l\in\mathbb Z}G(\rho/2,\rho^{v-l}).
$$
Here $C_{\rm mid}=\max_{x>0}G(1/2,x)$ and $i$ ranges over integers. The limit function $G$ is the initial loss less the optimal replacement value defined in *Large Pool*.

**Lemma.** For each ratio take the following closed interval $[r,s]$.
$$
 \begin{array}{c|cc}
 b&r&s\\\hline
 2&1.0995&1.142\\
 4&1.0800&1.1622
 \end{array}
$$
Then $L_b\ge\min_{r\le\rho\le s} h(\rho)$.

**Proof.** In both rows $I(s)>bI(r)>0$. The checker bounds $I(1+y)$ from below and above by partial sums through degrees 15 and 16 of
$$
 \sum_{n\ge2}\frac{(-1)^n y^n}{n(n-1)} ,
$$
obtained by integrating the alternating series for $\ln(1+y)$. The comparisons use rational arithmetic. For each $u$ take the largest integer $i$ with $ub^{-i}\ge I(r)$. Then $ub^{-i}<bI(r)<I(s)$. Since $I$ is strictly increasing on $(1,2)$ there is an eligible root in this interval. This proves the claim. $\square$

To cover the phase circle for fixed $\rho>1$, take any $a_0>0$. Every grid contains a representative $y$ in $[a_0,\rho a_0]$ and contains all $y\rho^j$ with $j\in\mathbb Z$. A lower certificate may therefore cover $(\rho,y)$ in this compact region by boxes, exhibiting on each box just one integer $j$ and a valid lower estimate for $G(\rho/2,y\rho^j)$. No consistency of the chosen integer between boxes is required.

# Separate certificates for the two trace classes

**Theorem.** In the original *Masks* recursion, the lower endpoints of the two cluster intervals in *Recursion* satisfy
$$
 \boxed{0.21688<L_4<0.21692<0.21713<L_2<0.21717.} \tag{1}
$$
In particular $0.00021<L_2-L_4<0.00029$. Recall that the ratio is $b=2^{1+\tau}$ in trace class $\tau$. The upper endpoint $C_*$ is common to the two classes.

## Price bounds including ties

For $q=\rho/2$, let $w_i=(1-q)q^i$ for $i\ge0$ and use
$$
 \begin{aligned}
 L&=\sum_{i\ge0}w_i x2^i e^{-x2^i},&
 D&=\sum_{i\ge0}w_i e^{-x2^i},\\
 C_l&=(1-q)q^{-l}(1-e^{-x2^{-l}}),&
 R(D,C)&=\max\left\{\sum_{l\ge1}2^{-l}z_l:
       0\le z_l\le C_l,\ \sum_l z_l\le D\right\}.
 \end{aligned}
$$
Thus $G=L-xR(D,C)$. For any positive integer $k$ the price bound is
$$
 \begin{aligned}
 F_k(q,x)&=L-x\left(2^{-k}D+\sum_{1\le l<k}(2^{-l}-2^{-k})C_l\right)\\
 &=(1-q)\sum_{i\ge1-k} q^i x(2^i-2^{-k})
                 (e^{-x2^i}-\mathbf1_{i<0})\ \le G(q,x).
 \end{aligned} \tag{2}
$$
Indeed every replacement unit can be priced at $2^{-k}$ with the excess for each more valuable group bounded by its capacity times its excess price. The inequality requires no information about the last group used. It holds when the budget ends in a partial group, at exact equality and when the budget is slack. This permits using different prices on neighboring boxes without checking the exact transition locations.

## Uniform lower bounds

For each $k=4,\ldots,9$ the two pure second derivatives of $F_k$ are strictly negative on
$$
 \mathcal B=[0.540,0.582]\times[0.260,0.380].
$$
This certificate uses four closed subrectangles, split at $q=0.561$ and $x=0.320$. We detail the arithmetic below. Thus on every closed rectangle contained in $\mathcal B$, $F_k$ is bounded below by the least of its four corner values. Apply concavity first in $q$, then in $x$ to the two endpoint functions. Joint concavity is unnecessary.

Use $a_0=0.30$ in Section 1. For each row of the lemma cover the rectangle $[r,s]\times[a_0,a_0s]$ in $(\rho,y)$. For a subrectangle $[r',s']\times[a,d]$ test the three possible ranges of $x$ given by
$$
 [a,d],\qquad [a/s',d/r'],\qquad [ar',ds'].
$$
They correspond respectively to $y$, $y/\rho$ and $y\rho$. For each range use $q\in[r'/2,s'/2]$. Skip rectangles outside the domain of the concavity test. Accept the subrectangle if for **one common range and price** the four corner lower bounds exceed the required threshold in (1). Otherwise bisect both coordinates and check all four children. For $b=2,4$ the entire covers take 41 and 53 boxes, respectively, including parents, with maximum depth six in each. Finiteness makes the strict margins uniform. Every slow scale and every phase at the root supplied by the lemma are covered. This proves both lower bounds.

### Arithmetic for the lower certificate

The checker imports the interval operations of *Maximizer*, with integer endpoints in units of $2^{-240}$ and outward rounding. For $t=2^i$ the $x$ factor in a term of (2) is $x(t-2^{-k})(e^{-xt}-\mathbf1_{i<0})$. Its second derivative is $(t-2^{-k})t e^{-xt}(xt-2)$. Differentiate $(1-q)q^i$ twice for the other pure derivative. The exponential ladder starts from $z=x2^{-120}$ and $1-z\le e^{-z}\le1-z+z^2$. Repeated squaring gives all exponents from index $-8$ through nine.

The larger domain here needs a new tail check. At $i\ge10$, each term or derivative through order two is bounded in absolute value on $\mathcal B$ by
$$
 4(i+1)^2\,2^{3i}\,2^{-0.26\cdot2^i}.
$$
Indeed the first two derivatives of $(1-q)q^i$ are bounded by $(i+1)^2$ there, and the exponential derivatives add at most the displayed powers of two. The majorant starts below $2^{-225}$ and decreases by a factor exceeding two. Hence the imported additive interval $[-10^{-45},10^{-45}]$ still covers the tail.

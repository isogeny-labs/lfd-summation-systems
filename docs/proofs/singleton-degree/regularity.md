# Analyticity and singularities of the two upper tails

Write $p_b(z)=\Pr(Y_b>z)$ for the limiting laws of *Distribution*, $T=0.217388$, and $I(r)=1-r+r\ln r$. Throughout take $T<z<C_*$. We use (3) and (4) of *Comparison*. All contributing points lie inside $\mathcal R=[0.553,0.579]\times[0.29,0.33]$ in coordinates $(q,x)$, where $G$ is the maximum of prices five through eight, each with Hessian bounded above by $-\mathrm{Id}$.

## Weighted area and the overlap correction

**Lemma.** At a given level and phase at most one grid point can exceed $z$.

**Proof.** For $j=5,6,7,8$ take $q_j=0.55875,0.56527,0.56900,0.57113$, respectively. At both $y=0.296$ and $0.326$ the directed checks give
$$
 F_j(q_j,y)+\tfrac12 F_{j,q}(q_j,y)^2<T.
$$
The vertical derivative is positive at the lower edge and negative at the upper. Strong concavity gives the same upper bound on the price anywhere in $\mathcal R$ beyond the corresponding edge, by dropping the nonpositive linear term in $x-y$ and maximizing the quadratic in $q-q_j$. Thus every contributing point lies in $(0.296,0.326)$. Two distinct points on one grid have larger-to-smaller ratio at least $2q>1.106>0.326/0.296$. $\square$

For $t$ in the rate interval $(I(1.106),I(1.158))$ let $r=I^{-1}(t)>1$ and set
$$
 W(t,z)=\int_{\{x:G(r/2,x)>z\}}\frac{dx}{x\ln r}.
$$
Set $W=0$ outside that interval. This is exactly the conditional probability of a level exceedance. Indeed the logarithmic grid maps a uniform phase onto one period, and by the lemma the sum of indicators over grid points equals the indicator of the union. Integration unfolds the periods and gives $W$.

**Proposition.** The tail formulas on the whole stated range are
$$
 \begin{aligned}
 p_4(z)&=\frac{2}{\ln4}\iint_{G(q,x)>z}\frac{dq\,dx}{xI(2q)},\\
 p_2(z)&=2p_4(z)-\frac1{\ln2}\int_0^\infty W(t,z)W(2t,z)\,\frac{dt}{t}.
 \end{aligned}
 \tag{1}
$$

**Proof.** Since $I(1.158)<4I(1.106)$, ratio four has at most one contributing level. Summing its probabilities and setting $t=ub^{-i}$ unfolds the scale intervals to $(0,\infty)$ up to endpoints of measure zero. The sum is $\int W(t,z)\,dt/(t\ln b)$. With $t=I(2q)$ the Jacobian cancels $\ln(2q)$, giving the first formula. For ratio two the sum is twice as large. There can be at most two contributing levels and these must be adjacent. Each unordered pair has a unique smaller rate $t$ and larger rate $2t$. Conditional independence and the same unfolding for the smaller rate give the correction in (1). $\square$

# Quantitative cancellation away from a single line

Use *Deterministic cube-root lower tail* with a changed gap. Set
$$
 \tau=1/1000,\quad \epsilon=\Lambda^{-500/1499},\quad
 R=1/\epsilon,\quad \Lambda=R^{3-2\tau}.
$$
Use the same smooth compactly supported real test $P$, exact action $L$, weight $W$ and lattice $\mathcal L_R$ as there. Write
$$
 x=h/R,\quad y=p-\sigma h,\qquad
 \Phi(x,y)=RxL(\sigma+y/(Rx)).
$$
Choose a primitive lattice vector $(d/R,m-\sigma d)=\lambda(u,v)$ with $1\le d\le\sqrt R$, $u^2+v^2=1$ and $\lambda\le 3/\sqrt R$. Dirichlet approximation and division by the common factor suffice, whether or not $\sigma$ is rational. In this section $u,v$ denote direction components. Put $Z_0=vx-uy$. The single line $Z_0=0$ consists of multiples of the primitive vector.

**Lemma.** Uniformly in both translations, the sum
$$
 R^{\tau-1}\!\!\!
 \sum_{\substack{R^{-1/100}<x\le R^{1/100}\\
                  |y|\le Cx,\ Z_0\ne0}}
 W(x,y)e(\Phi(x,y)+h\xi-p\eta+1/8)
$$
over the lattice is $O_{P,C}(R^{-3/1000})$ for fixed $C>0$.

**Proof.** Take a dyadic piece $t<x\le2t$ truncated to the indicated range, starting at $t=R^{-1/100}$. On a line parallel to the primitive step the interval length in step units is $O_C(N_0)$ with $N_0=t/\lambda$. Along such a segment the supremum plus total variation of $W$ is
$$
 \ll_{P,C} t^{-1/2}(1+t)^{-4}.
$$
Indeed $y/x$ has bounded variation by monotonicity, and the section transform and its first derivatives decay rapidly in $x$, uniformly in the section. The nonzero line parameters are nonzero integer multiples of $1/(R\lambda)$ by primitivity and the lattice area. Thus there are $O_C(t R\lambda)$ noncentral lines meeting the piece, and at most $2\kappa tR\lambda$ with $0<|Z_0|<\kappa t$, where $\kappa=R^{-1/100}$. In particular no additive constant is needed for these counts. Discarding the latter lines costs at most
$$
 O_{P,C}(R^\tau \kappa t^{3/2}(1+t)^{-4}).
$$

On every remaining noncentral line the exact fifth derivative formula of *Deterministic cube-root lower tail* gives a fifth derivative in step units comparable in absolute value to
$$
 B=(\Lambda/R)\lambda^5 u^3(Z_0/t)^2 t^{-4}.
$$
Indeed the terms after the leading one have relative size $O_C(1/(Ru))=O_C(\lambda/d)$ since $|Z_0|/x$ stays bounded. Translations do not contribute. Hence
$$
 \begin{aligned}
 B&\ll_C R^{2-2\tau-5/2+4/100},\\
 N_0^5 B&\gg R^{2-2\tau} (R\lambda)^{-3}\kappa^2 t
      \gg R^{1/2-2\tau-3/100},\\
 N_0&\gg R^{1/2-1/100}.
 \end{aligned}
$$
Use the differencing lemma in *One-shift covariance beyond polynomial growth* with derivative order five, scale $B$ and logarithmic parameter $M_0=(3/10)\ln R$. The bounds give $N_0^{-5}e^{M_0}\le B\le e^{-M_0}$ and $M_0\le\ln N_0$ for large $R$. The comparison constants lie within the allowed factors $\exp(\pm M_0/16)$. The final induction in that proof gives the explicit saving $\exp(-M_0/64)=R^{-3/640}$ for three differences. Thus every partial sum on a line is $O_C(N_0 R^{-3/640})$.

Partial summation and the line count bound the remaining piece by
$$
 O_{P,C}\big(R^{\tau-3/640} t^{3/2}(1+t)^{-4}\big).
$$
The dyadic weights are summable in both directions, and $3/640-\tau>3/1000$. Adding the discarded contribution proves the lemma. $\square$

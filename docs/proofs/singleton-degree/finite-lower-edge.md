# The common logarithmic displacement

Use the original recursion for $b=2,4$, $\Lambda=\lambda_0 b^N$ with fixed admissible $\lambda_0$, and $t=\Lambda u$, $1\le u\le b$. Write $i=8,5$ respectively and $j=i-1$ for the two levels of *Minima*. For $l=i,j$ put $B_l=b^l$, $\lambda_l=B_l\Lambda$, and let $\rho_l>1$ and $y_l$ be the root and lower anchor at the minimizing scale $u_b$. Thus $B_l I(\rho_l)=u_b$, where $I(r)=1-r+r\ln r$. Put
$$
 t_0=\Lambda u_b+\tfrac12\ln\Lambda,\qquad
 d_l=\ln\rho_l,\qquad
 p_l=\ln y_l+\tfrac12\ln(2\pi B_l\rho_l)+\ln(1-\rho_l/2).
$$
At mean $\lambda_l$ write $\pi_m$ for the Poisson probability, $s_m=\sum_{n=0}^m2^n\pi_n$ and $x_m=e^t s_m/2^m$.

**Localization.** For every fixed $S>0$, uniformly on $F_b(t)\le L_b+S/\Lambda$ for all sufficiently large $\Lambda$, we have
$$
 t=t_0+O_S(1).
$$
At each level there is an integer $m_l$ with
$$
 n_l=m_l-\lambda_l\rho_l=O_S(1),\qquad
 x_{m_l}=y_l+O_S(1/\Lambda),\qquad
 t-t_0=p_l+d_l n_l+O_S(1/\Lambda).
 \tag{1}
$$
The only competing cutoffs there are $m_l,m_l-1$.

**Proof.** Put $e_\Lambda=(\ln\Lambda)^2/\Lambda$. By uniform Poisson approximation and the localization argument of *Shrinking lower tail*, both signed offsets from the moving minimizing phases and $u-u_b$ are $O_S(e_\Lambda)$. This step uses only the uniform approximation and the two nonzero slopes on each tie. For either level take the integer $m=m_l$ corresponding to the smaller anchor in this local chart. Thus $m=\phi_l(u)+O(1)$, with $\phi_l$ the deterministic lift in *Quantitative outer-scale convergence*. Its single-cutoff approximation gives $x_m=y_l+O_S(e_\Lambda)$ and $m-\lambda_l\rho_l=O_S((\ln\Lambda)^2)$. The larger anchor corresponds to $m-1$. The strict gaps to all other grid points and levels persist for the finite problem. Indeed the compactness reduction above any threshold strictly between $0.21688$ and $L_b$ in *Quantitative outer-scale convergence* leaves bounded offsets from the lifts with uniform approximation, and the other levels are excluded uniformly by *Distribution*.

Suppress $l$ and put $r=m/\lambda$, $q=r/2$. The exact relation $x_{m-1}/x_m=2(1-2^m\pi_m/s_m)$ and the normalizing series of *Maximizer* yield $x_{m-1}/x_m=r+O(1/\Lambda)$. Hence the two losses are
$$
 G(q,x_m)+O(1/\Lambda),\qquad G(q,r x_m)+O(1/\Lambda).
$$
Here the second horizontal argument changes by $1/(2\lambda)$ at the preceding cutoff, absorbed by smoothness. The two limiting branches cross at the smooth anchor $y(r)$ from *Minima* with common value $h(r)$ and have opposite slopes bounded away from zero. Thus for a fixed $c>0$,
$$
 F_b(t)\ge h(r)+c|x_m-y(r)|-O(1/\Lambda).
$$
Writing $n=m-\lambda\rho$, Taylor expansion gives $h(r)=L_b+h'(\rho)n/\lambda+O(n^2/\lambda^2)$. The preliminary bound on $n$ makes the quadratic term $o(1/\Lambda)$. Therefore $n_i$ is bounded above and $n_j$ is bounded below by the opposite derivative signs.

Finally Stirling and the normalization give
$$
 t=\lambda I(r)+\tfrac12\ln(2\pi m)+\ln(1-q)+\ln x_m+O(1/\Lambda).
$$
Consequently $t-t_0=p_l+d_l n_l+o(1)$ at each level, since $n_l^2/\lambda_l=o(1)$. Both $d_l$ are positive, so the one-sided bounds together force $t-t_0=O_S(1)$ and both $n_l=O_S(1)$. The preceding lower bound on $F_b$ now forces $|x_m-y(r)|=O_S(1/\Lambda)$. Using smoothness of $y$ and returning to Stirling proves (1). $\square$

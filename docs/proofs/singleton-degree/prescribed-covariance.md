# Which frequencies can depend on the first shift?

Use *Critical covariance* on the prescribed $\Lambda=\lambda_0 b^N$ with $b=2,4$, $\epsilon\to0$, $0<\mu_0\le\mu=\Lambda\epsilon^2\le\mu_1<\infty$. The shifts $\eta,\xi$ enter the two active phases in that order. Fix $\eta$ arbitrarily, allowing dependence on the block. Only $\xi$ is uniform. Take the same masses $a_s$ with thresholds in a fixed compact subset of $(0,\infty)$ and write $c_{p,h}(s)$ for the joint coefficient at $e(-p\eta+h\xi)$, where $e(x)=\exp(2\pi\mathrm i x)$. Set $M=\Lambda\epsilon$.

**Lemma.** Fix $T\ge1$. For $1\le h\le T/\epsilon$ put
$$
 \mathcal P_h=\{p\in\mathbb Z: |p-\sigma h|\le C\epsilon h+1/4\},
$$
with $C$ sufficiently large for the common chart. Uniformly in all shifts and thresholds,
$$
 \widehat a_s(h;\eta)=
    \sum_{p\in\mathcal P_h} e(-p\eta)c_{p,h}(s)+O_T(M^{-2}),
$$
where the left side takes the Fourier coefficient in $\xi$ alone. In particular the scaled conditional covariance minus the scaled joint covariance equals
$$
 2\mu\operatorname{Re}
 \sum_{\delta/\epsilon<h\le T/\epsilon}
 \ \sum_{\substack{p,q\in\mathcal P_h\\p\ne q}}
 e((q-p)\eta)c_{p,h}(s)\overline{c_{q,h}(t)}
 +O(T^{-2})+o_T(1) \tag{1}
$$
for any fixed $0<\delta<1/(4C)$ and sufficiently large $T$.

**Proof.** Use the exact moving rectangle in (1) of *Finite part* at threshold $s$. On its scale interval of nonempty sections parametrize each coordinate by linear interpolation between its scaled endpoints, using two parameters in $[0,1]$. For fixed parameters denote the coordinates by $v(z),w(z)$ and the widths by $l_1(z),l_2(z)$. The amplitude in $z$ is now $\omega(u_b+\epsilon z)l_1(z)l_2(z)$, vanishing at the two ends. All these functions have bounded derivatives through order three on the closed interval. Indeed the endpoint branches before scaling are smooth near the tie by the transverse implicit equations of *Translated variance*. Each positive-order $z$ derivative of order $j$ introduces $\epsilon^j$ before division by $\epsilon$. The two widths have opposite strict slopes in the limit, giving a single interval.

For $p$ outside $\mathcal P_h$, put $d=|p-\sigma h|>1/4$. The phase
$$
 h g(u_b+\epsilon z)-p f(u_b+\epsilon z)+\epsilon(pv(z)-hw(z))
$$
has derivative of magnitude $\gg Md$. This follows from $g'/f'=\sigma+O(\epsilon)$, $f'\asymp\Lambda$ and $\epsilon(|p|+h)\ll\epsilon d+\epsilon h$. Its second and third derivatives are $O(Md)$ by the lift bounds and $h\epsilon\ll d$. Two integrations by parts, keeping the second boundary term, thus give $|c_{p,h}(s)|\ll(Md)^{-2}$. Integration over the unit square preserves this bound. The tail sums absolutely to $O(M^{-2})$. The coefficient in $\xi$ is continuous in $\eta$ by dominated convergence since the first-phase endpoints give only finitely many crossing locations in the scale chart per block. Hence Fourier inversion holds for every $\eta$.

The retained sums are uniformly bounded for fixed $T$ since $|\mathcal P_h|=O_T(1)$ and each coefficient is bounded by the mean. Replacing both factors in each product therefore costs $O_T(1/(\epsilon M^2))=o_T(1)$ in total. For $\epsilon h\le\delta$ there is at most one retained integer, so the squared or mixed product has no dependence on $\eta$. Subtract the average conditional covariance to remove all diagonal products and use the high frequency bounds of *Critical covariance* for the two tails. The scaled covariance of the conditional means is $O(1/\Lambda)$ by that paper. This proves (1). $\square$

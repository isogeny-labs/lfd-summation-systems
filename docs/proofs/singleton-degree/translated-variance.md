# Where a logarithm can enter

Use the single uniform translation $\xi$ and the notation of *Translated tail*, with $b=2,4$, $\Lambda=\lambda_0 b^N$, $\epsilon$ sufficiently small and $\mu=\Lambda\epsilon^2\ge1$. We first work with the straight segments $H_P$ of (4) there for $P=R\mathcal K$, $1/2\le R\le2$. The actual normalized lower mass $a_\xi=A_\xi(\mathbb R^3)$ lies between $(1\pm C\epsilon)H_{(1\pm C\epsilon)\mathcal K}$ using the respective signs.

Put $M=\Lambda\epsilon$, $e(t)=\exp(2\pi\mathrm i t)$, $x=f(u)$, $Y(x)=g(u(x))$ and $z(x)=(u(x)-u_b)/\epsilon$. Use the chart $|z|\le20000$, where $Y''\asymp1/\Lambda$. Write $H=\lfloor1/(1024\epsilon)\rfloor$. Let $p/q$ be the reduced fraction in the range of $Y'$ enlarged by $\epsilon$ at each end with $1\le q<1/(16\sqrt\epsilon)$, if one exists. There is at most one by the separation bound in *Translated tail*. Let $P_z$ denote the rectangular section and put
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

The adaptive normalization in *Adaptive scaling of collapsing phase gaps* isolates a single possible position of coalescence, $h=9/16$. To measure much smaller gaps we center at the inflection of a smooth continuation for the current exponent. The following local argument uses the exact slope at the boundary, so it does not require a comparison between the gap and a predetermined error scale.

# A local tie near an inflection

Consider a sequence of $C^1$ objectives $\Psi$ on a fixed neighborhood of $h$ with a boundary $b\to h$. Let $F$ be a $C^3$ function on the neighborhood, varying with the sequence, such that

* $\Psi=F$ for $u\ge b$ and $\Psi$ is strictly concave for $u\le b$ there.
* $F''$ vanishes at $a\to h$, and $F'''$ is strictly negative with $F'''(u)\to-c$ whenever $u\to h$, for a constant $c>0$.
* There is a finite nonempty collection of locations $\gamma_i\le b$ of maximum $b$ and positive weights $\lambda_i$. Choose any weight $\Lambda\to\infty$ at $b$. Whenever $u<b$ tends to $h$,
$$
 \Psi'(u)-F'(u)=(1+o(1))\tfrac32
 \sum_i \lambda_i\sqrt{(\gamma_i-u)_+}.
 \tag{1}
$$

**Lemma.** Suppose there are at least two distinct global maximizers and all global maximizers lie arbitrarily close to $h$ eventually. Then eventually there are exactly two, say $l<t$, and
$$
 \begin{aligned}
 l&<b<a<t,\qquad \delta=a-b>0,\qquad t-b\sim 3\delta/2,\\
 -F'(b)&\sim 3c\delta^2/8,\qquad
 \sum_i \lambda_i\sqrt{(\gamma_i-l)_+}\sim c\delta^2/4,\\
 b-l&=O(\delta^4/\Lambda^2).
 \end{aligned}\tag{2}
$$
If only the chosen term contributes at $l$, then $b-l\sim c^2\delta^4/(16\Lambda^2)$.

**Proof.** If $b\ge a$, the two pieces are strictly concave and their first derivatives match, precluding a tie. Otherwise $F$ is strictly convex on $[b,a]$. No point of $[b,a)$ can maximize since an interior maximum of $\Psi$ is stationary and $F$ would increase immediately to the right. At $a$ a stationary point would have strictly negative derivative just to its left. Strict concavity on either outer interval leaves at most one maximizer in each. Hence the two positions and their ordering are forced. In particular $m=-F'(b)>0$ by strict concavity on the left and stationarity at $l$.

Write $w=t-b$ and $e=b-l$. We have $0<\delta<w\to0$. Uniformly on $[l,t]$,
$$
 F''(v)=(c+o(1))(a-v)
$$
by integration of $F'''$. Consequently $m=\int_b^t F''(v)\,dv=O(w^2)$. At $l$, stationarity and (1) give
$$
 \Lambda\sqrt e\le -F'(l)=m+O(e)
$$
eventually. The error is absorbed into the left side since $\sqrt e/\Lambda\to0$. Thus $e=O(m^2/\Lambda^2)$ and $-F'(l)\sim m$. This estimate uses no separation between the locations.

Concavity bounds the value gain $\Psi(l)-\Psi(b)$ between zero and $me$. Since $\Psi(l)=F(t)$, the exact tangent remainder gives
$$
 -me\le F(b)-F(t)=\int_b^t (v-b)F''(v)\,dv
 =c\left(\frac{\delta w^2}{2}-\frac{w^3}{3}\right)+o(w^3)\le0.
$$
Here $me=O(w^6/\Lambda^2)=o(w^3)$. Dividing by $w^3$ yields $\delta/w\to2/3$. In turn $m=c(\delta w-w^2/2)+o(w^2)\sim3c\delta^2/8$. Equation (1) at $l$ proves the remaining claims. $\square$

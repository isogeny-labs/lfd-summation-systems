# Separating two sequences of thresholds

Use the base-two rectangle notation of *A gauge test for full-spectrum aspects*, now on $1<r<r_0$. In this range $0<Z_2<Z_1<Y$ since $f(r)>1>f(1+r)$ and the peak lies above $f(r)$. We use the two coordinates
$$
 x(r)=1-Z_2/Y,\qquad y(r)=1-Z_1/Y.
$$
Thus $0<y<x<1$. Here $y$ denotes a ratio, separate from the offset in the scalar objective.

**Lemma.** In every nonempty open subinterval of $(1,r_0)$ one can choose a nondegenerate compact interval with a slightly larger neighborhood on which both first derivatives are bounded away from zero and $y=H(x)$ with $|H''|$ bounded away from zero.

**Proof.** Both ratios are real analytic on $(1,\infty)$ by *Generic law of the base-two switches*, Section 5. There $x\to1$ and $y\to-\infty$ as $r\to\infty$, and $x$ is nonconstant since $Z_2>0$. Consequently no identity $y=A x+B$ holds on any open interval, by analytic continuation. In particular $x'y''-y'x''$ cannot vanish identically, since otherwise $y'/x'$ would be constant on an interval with $x'\ne0$. Remove the discrete zero sets of this expression and of the two first derivatives. The claim follows from $H''=(x'y''-y'x'')/(x')^3$. $\square$

## A count on a curved grid

On such a neighborhood let $V$ be a fixed nondegenerate closed interval of the $x$ coordinate. For $J=j+q_0$ with fixed $q_0$ and integers $j\to\infty$, and for each fixed $0<\delta<1/2$, we have
$$
 \#\{k\in\mathbb Z:k/J\in V,\ \|JH(k/J)\|_{\mathbb R/\mathbb Z}<\delta\}
       =2\delta J|V|+o(J).
 \tag{1}
$$

**Proof.** Fix an integer frequency $h\ne0$ and put $F(t)=hJH(t/J)$. The derivative is bounded and monotone, with $|F''|\asymp_h J^{-1}$ on $JV$. Divide the consecutive integers in $JV$ into blocks of length $B=\lfloor J^{1/3}\rfloor$, allowing a short final block. At any block start $a$, replacing $F(k)$ by its affine Taylor polynomial costs $O_h(B^2/J)$ per exponential $e^{2\pi i F(k)}$.

Take $\xi=J^{-1/6}$. The set of real arguments where $F'$ lies within $\xi$ of an integer consists of $O_h(1)$ intervals of total length $O_h(J\xi)$ by the derivative bounds. Blocks starting there contain $O_h(J\xi+B)$ indices. For each other block the affine sum has absolute value $O(1/\xi)$ by the geometric series formula. Thus the whole sum is
$$
 O_h(J\xi+B+(J/B+1)/\xi+B^2)=O_h(J^{5/6}).
$$
Dividing by the number of indices and using the Fourier criterion for uniform distribution of these finite arrays proves (1), by approximating the arc indicator from above and below by continuous functions and then by trigonometric polynomials. This argument averages over grid labels at each fixed $j$. It makes no distribution assumption on any admissible orbit of arithmetic blocks. $\square$

# Two probability spaces

Take $b=2,4$ and $\Lambda=\lambda_0 b^N$ as in *Translated minimum*. Shift the second active phase $j=i-1$ by a single uniform circle variable $\xi$ reused across all blocks, with $i=8,5$ respectively. The remaining shifts may depend deterministically on the block. For fixed $\xi$ sample $U$ independently with density $\omega(u)=1/(u\ln b)$ on $[1,b]$. Write $X_\xi(u)$ for the resulting translated phase maximum. Use $f,g$ of *Translated minimum*, the offsets from the moving ties before adding $\xi$ to the second coordinate. With signed representatives in $[-1/2,1/2)$, put
$$
 Z_{\epsilon,\xi}(u)=\epsilon^{-1}
   (u-u_b,\langle f(u)\rangle,\langle g(u)+\xi\rangle).
$$
These coordinates are only needed in the local chart of *Shrinking lower tail*. For an axis-parallel box $B$ define
$$
 A_\xi(B)=\epsilon^{-3}\Pr_U(X_\xi(U)\le L_b+\epsilon,\
                                      Z_{\epsilon,\xi}(U)\in B),\qquad
 \nu(B)=\omega(u_b)\operatorname{vol}(B\cap\mathcal K)
$$
with $\mathcal K$ the tetrahedron of that paper. In particular $\nu(\mathbb R^3)=c_b>0$. Put $\mu=\Lambda\epsilon^2$.

**Mean formula.** For sufficiently small positive $\epsilon$ and large $\Lambda$, uniformly over boxes and deterministic shifts,
$$
 \mathbb E_\xi A_\xi(B)=\nu(B)+O\big(\epsilon+1/(\Lambda\epsilon)\big).
 \tag{1}
$$

**Proof.** By the local linear bounds in *Shrinking lower tail*, the event lies between the two conditions $Z_{\epsilon,\xi}\in B\cap R\mathcal K$ in the local chart for $R=1\pm C\epsilon$. This phase-model reduction holds for all small gaps. Fix the scaled first offset $v$ in the bounded projection of the larger tetrahedron. At $u_k=f^{-1}(k+\epsilon v)$, the second offset after translation is uniform on the phase circle before scaling. Thus the probability of the allowed section is $\epsilon W(z_k,v)$, where $z_k=(u_k-u_b)/\epsilon$ and $W(z,v)$ is the section length in the last coordinate of $B\cap R\mathcal K$. Split into the integer translates of the first phase chart and use $du_k/dv=\epsilon/f'(u_k)$. After normalization the average is
$$
 \frac1\epsilon\int\sum_k\frac{\omega(u_k)}{f'(u_k)}W(z_k,v)\,dv.
$$
The sum ranges over crossings in the chart. For fixed $v$, $W$ is bounded with bounded variation uniformly over boxes, by affine slicing and clipping. The other weight has size and variation $O(1/\Lambda)$ since $f'\asymp\Lambda$ and $f''=O(\Lambda)$. Thus replacing the sum by integration in $f(u)-\epsilon v$ costs $O(1/(\Lambda\epsilon))$ after normalization by comparison on unit intervals. Changing to $z=(u-u_b)/\epsilon$ gives the volume weighted by $\omega(u_b+\epsilon z)$. Replacing the density at cost $O(\epsilon)$ and using the $O(\epsilon)$ volume of the difference between the two dilations proves (1). $\square$

The mean need not describe a typical shift. If $\Lambda\epsilon\to\infty$ while $\mu\to0$, the left side of (1) tends to $c_b$ for the whole space. Yet $A_\xi(\mathbb R^3)=0$ with probability tending to one by the first bound in *Translated minimum*. In particular convergence to $c_b$ in probability fails in this regime.

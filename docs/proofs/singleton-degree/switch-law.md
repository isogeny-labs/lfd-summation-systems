# The limiting two-maxima problem

Use *Switching of the maximizing phase in base two* and the notation there. The expected scale for the offset from $z_j(p)=Y/p-j\ell_p$ is $\varepsilon_p^2$, where $\varepsilon_p=p\exp(-Y/p)$. We first determine the maximizers of the proposed local model, independently of its validity for a given rectangle.

**Lemma.** For $\kappa,A>0$ the function
$$
 \Phi_a(x)=a x-\frac{\kappa}{2}x^2+A(x_+)^{3/2}
$$
has exactly one global maximum for every real $a$ except
$$
 a_*=-\frac{27 A^2}{64\kappa}.
$$
At $a_*$ there are exactly two maximizing points
$$
 x_-=-\frac{27 A^2}{64\kappa^2},\qquad
 x_+=\frac{81 A^2}{64\kappa^2},\qquad
 x_+-x_-=\frac{27 A^2}{16\kappa^2}.
 \tag{1}
$$
All global maximizers for all $a$ are nonzero, with strictly negative second derivative.

**Proof.** The function tends to minus infinity at both ends. Zero is not a maximum since the derivative there is $a$, and at $a=0$ small positive arguments improve the value. For $a\ge0$ there is just one positive critical point, a strict maximum. For $a<0$ the negative maximizer is $a/\kappa$. On the positive axis the stationary equation is
$$
 a=\kappa r^2-\tfrac32 A r,\qquad r=\sqrt x>0.
$$
Only the larger root, strictly above $3A/(4\kappa)$, can be a local maximum, since the derivative does not change sign at a double root. At such a point comparison with the negative maximum gives
$$
 \Phi_a(r^2)-\Phi_a(a/\kappa)
   =-\frac{\kappa}{2}(r^2-a/\kappa)^2+A r^3
   =A r^2\left(r-\frac{9A}{8\kappa}\right).
$$
The unique equality occurs at $r=9A/(8\kappa)$ and gives (1). The negative curvature at a positive maximizing point follows from $-\kappa+3A/(4r)<0$, while on the negative side the second derivative is $-\kappa$. $\square$

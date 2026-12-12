# Geometry of the two profile edges

Use *Exact positive heights of the normalized excess* with $b=2,4$, $0\le\beta<\tau\le1/54$, $p=\tau-\beta$ and fixed $s>0$. For a block with selected convergent $m/Q$ put
$$
 l_Q=Q^{-1/p},\quad T=R l_Q,\quad U=|\sigma-m/Q|^{-1} l_Q,\quad
 z=DR(m/Q-\sigma).
$$
In a cell centered at $m\eta_N/Q-\mathcal A_N(m/Q)+j/Q$ modulo one the profile in the scaled coordinate $y$ (signed distance from the center divided by $l_Q$) is
$$
 T^p J(z,Ty),\qquad |z|=DT/U .
$$
Here $\mathcal A_N$ is the exact action. All component intervals below refer to a single copy of this profile on the real line. For a positive fixed lower threshold all relevant copies fit strictly inside their cells for large $Q$: the scaled cell length is $1/(Q l_Q)\to\infty$, while the decay estimate of *Exact positive heights* confines superlevels to $|y|\ll T^{-1+2p}$ and requires $T$ bounded below.

**Profile lemma.** For every nondegenerate section the function $J(z,t)$ on its positive support strictly increases up to a single maximum and then strictly decreases. For $z$ in a compact set of nondegenerate sections, put $A(z)=\omega(u_b)\sqrt{2/K}$ times the section area. Let $[a_T(z,w),b_T(z,w)]$ be the closed superlevel interval of $T^p J(z,Ty)$ at height $w>0$. Uniformly for $w$ in a compact positive range, as $T\to\infty$,
$$
 a_T(z,w)=-\frac{A(z)^2}{w^2}T^{-1+2p}+O(T^{-1}),\qquad
 b_T(z,w)=O(T^{-1}).
 \tag{1}
$$
For all bounded sections including degeneracies, the superlevel length, zero if empty, satisfies
$$
 b_T-a_T\ll_w T^{-1}+A(z)^2 T^{-1+2p}.
 \tag{2}
$$

**Proof.** On the rectangle $[v_-,v_+]\times[w_-,w_+]$ let $a,b'$ be the two lengths $\sigma(v_+-v_-)$ and $w_+-w_-$ in increasing order. Set $x=w_+-\sigma v_- -t$. The rectangle integral from *Exact positive heights* is a positive constant times
$$
 x_+^{3/2}-(x-a)_+^{3/2}-(x-b')_+^{3/2}+(x-a-b')_+^{3/2}.
$$
Its derivative in $x$ is positive for $0<x\le b'$. On $(b',a+b')$ the derivative divided by $3/2$ equals $\sqrt x-\sqrt{x-a}-\sqrt{x-b'}$, strictly decreasing and negative at the right endpoint. Beyond $a+b'$ the derivative is negative by strict concavity of the square root. Reversing the coordinate proves the assertion in $t$. Both endpoints vary continuously when the level is strictly between zero and the maximum, by strict monotonicity and joint continuity. As a level approaches the maximum the interval collapses to the unique maximizer.

Choose a common $M>0$ bounding $|w'-\sigma v|$ throughout the sections, where $w'$ is the second section coordinate. For $t<-M$ the kernel bounds give
$$
 \frac{A(z)}{\sqrt{-t+M}}\le J(z,t)\le\frac{A(z)}{\sqrt{-t-M}} .
$$
There is no support for $t\ge M$. Thus every superlevel lies in
$[-M/T-A(z)^2T^{-1+2p}/w^2,M/T]$, proving (2). When $A(z)$ stays bounded below the level is exceeded at $t=-2M$ for large $T$. At the left endpoint the same kernel bounds give $-Ta_T=A(z)^2 T^{2p}/w^2+O(M)$, proving (1). $\square$

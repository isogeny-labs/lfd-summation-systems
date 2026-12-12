# A reduction retaining the exact phase

Use *Critical covariance with one prescribed translation* with $\epsilon\to0$, $\Lambda=\lambda_0 b^N$ for $b=2,4$ and $\mu=\Lambda\epsilon^2\ge\mu_0>0$. In this section there is no upper restriction on $\mu$. For thresholds $s,t$ in a compact subset of $(0,\infty)$ write
$$
 \Delta_{st}=\mu\left(\operatorname{Cov}_\xi(a_s,a_t\mid\eta)
 -\operatorname{Cov}_{\eta,\xi}(a_s,a_t)\right).
$$
The first term prescribes $\eta$ and the second averages over both translations. Recall $Y=g\circ f^{-1}$ with unshifted lifts, $Y'(w(a))=a$, $w_*=w(\sigma)$ and $L(a)=Y(w(a))-aw(a)$.

**Lemma.** Fix small $\delta>0$ as in (1) of the preceding paper and sufficiently large $T$. Set $x=\epsilon h$, $y=p-\sigma h$ and
$$
 \begin{aligned}
 \Phi_k(x,y)&=\frac{x}{\epsilon}
 \left[L\left(\sigma+\frac{\epsilon y}{x}\right)
       -L\left(\sigma+\frac{\epsilon(y+k)}{x}\right)\right]-k w_*\\
 &=k\int_0^1\left[w\left(\sigma+\frac{\epsilon(y+vk)}{x}\right)-w_*\right]\,dv,\\
 W_{st,k}(x,y)&=\frac{B_0}{x}H_s(x,Dy/x)
                    \overline{H_t(x,D(y+k)/x)} .
 \end{aligned}
$$
Then uniformly in all prescribed first shifts,
$$
 \Delta_{st}=
 \operatorname{Re}\sum_{0<|k|\le C_T} e(k(\eta+w_*))
 \epsilon\sum_{\substack{(x,y)\in\mathcal L_\epsilon\\
                 \delta<x\le T,\ |y|\le C_T}}
 W_{st,k}(x,y)e(\Phi_k(x,y))
 +O(T^{-2})+o_{\delta,T}(1). \tag{1}
$$
Here $\mathcal L_\epsilon$ is the lattice above with integer $h,p$, and $C_T$ is large enough to contain every contributing detuning and difference on this strip. The weights are uniformly bounded and equicontinuous for each fixed strip.

**Proof.** The off-band integrations by parts of Section 1 of the preceding paper use $M=\Lambda\epsilon$, the derivative ratio $\sigma+O(\epsilon)$ and bounded scaled endpoints with three derivatives. All remain valid for $\mu\ge\mu_0$ since $\ln\Lambda/\Lambda=o(\epsilon)$ uniformly. The discarded coefficient tail is $O_T(M^{-2})$ per $h$. The retained sums are bounded by a constant times the two-shift mean, so the total replacement error after scaling is $O_T(\mu/(\epsilon M^2))=O_T(\epsilon/\mu)$. The scaled conditional mean covariance averaged over the first shift is $O(1/\Lambda)$, and the scaled high frequency tail is $O(T^{-2})$ by *Critical covariance*. Below the strip there is at most one retained integer per $h$, hence no off-diagonal product.

On the strip apply stationary phase as in *Critical covariance* before taking products. At $p/h=\sigma+O_{\delta,T}(\epsilon)$ the exact phase is $hL(p/h)+1/8$. After extracting $e(hL(p/h)+1/8)\omega_b/\sqrt{Kh\mu}$ the absolute error in the amplitude relative to the approximation $H_s(x,Dy/x)$ is bounded additively by
$$
 O_{\delta,T}\left(\epsilon\ln(2/\epsilon)
                   +\frac{\ln(2+h\mu)}{\sqrt{h\mu}}\right)=o_{\delta,T}(1).
$$
The estimate only needs $h\mu\to\infty$ and the normalized lift bounds, uniformly valid here. The errors in the scaled products are summable with weight $1/h$ on this strip. Subtracting the diagonal and writing the other index as $p+k$ gives (1). The integral identity uses $L'=-w$. The support and continuity assertions follow from the rectangular sections and their Lipschitz zero extensions. $\square$

# Periodic correction to entropy loss on selected spaces

Use the reference law of *Skewness*. Put $\sigma_J=\sqrt{\mathcal V}$, $Z=(J-\mathcal H)/\sigma_J$, $\psi(t)=\mathbb E e^{itZ}$, $b=2a+1$ and $T=2\pi\sigma_J/b$. We examine the noncentral frequencies whose total contribution in *Skewness* was bounded by $O(a/\sqrt k)$ bits. Actual attainable patterns have a common trace class by invariance under Frobenius, so the $k$ one-shift information variables are identically distributed and independent under $Q$.

# Shape near each Fourier peak

For fixed real $u$ and integer $j$ we have
$$
 \psi(jT+u)=\psi(jT)e^{-u^2/2}+o(1). \tag{1}
$$
The estimate is uniform in $j$ and on compact $u$-intervals. Write the one-shift information as $Y=(\log_2 e)/2+bN+R$ as in *Skewness*. Put
$$
 A=e^{2\pi i j R/b},\qquad B=e^{iu(Y-\mathbb E Y)/\sigma_J},\qquad
 d_A=\sqrt{1-|\mathbb E A|^2}.
$$
Here $A$ differs from the one-shift factor at $jT$ by a deterministic unit phase because $N$ is integer. Let $E=\{R\ne0\}$. We have $\Pr(E)=O(1/s)=o(1)$, with $s=2^{a+1}$. Since $A-1$ vanishes off $E$, Cauchy–Schwarz gives
$$
 d_A^2=\mathbb E|A-1|^2-|\mathbb E(A-1)|^2
 \ge (1-\Pr(E))\mathbb E|A-1|^2 .
$$
Also $\|B-1\|_4=O(k^{-1/2})$ for bounded $u$, by the fourth moment in *Skewness*. Thus
$$
 \begin{aligned}
 |\mathbb E(AB)-\mathbb E A\,\mathbb E B|
 &\le \|A-1\|_2\,\|1_E(B-\mathbb E B)\|_2\\
 &\le O(d_A)\Pr(E)^{1/4}\|B-\mathbb E B\|_4
 =o(d_A/\sqrt k),
 \end{aligned}
$$
where the bound is zero when $d_A=0$.

If $\sqrt k\,d_A$ remains bounded, telescoping the $k$th powers makes the discrepancy $o(1)$. If $\sqrt k\,d_A\to\infty$, the distance in $L^2$ from $AB$ to the constant functions is at least $d_A-\|B-1\|_2\ge d_A/2$ eventually. Hence $|\mathbb E(AB)|^k\le e^{-kd_A^2/8}$ and $|\mathbb E A|^k\le e^{-kd_A^2/2}$ both vanish. Every sequence admits a subsequence in one of these cases, including sequences with varying $j$ and bounded $u$. Restoring the deterministic phases proves $\psi(jT+u)-\psi(jT)\psi(u)=o(1)$ uniformly. The compact-frequency estimate of *Skewness*, Section 3, now proves (1).

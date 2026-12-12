# Selecting scales for a general gauge

The exponential covers and switch intervals in *Logarithmic Hausdorff measure of full-spectrum aspects* involve different constants in the exponent. To compare the resulting series, let $g$ be continuous and nondecreasing near zero with $g(0)=0$ and $g(t)>0$ for small positive $t$. Consider
$$
 \sum_{j\ge1}j\,g(e^{-j}).
 \tag{1}
$$
All series tests ignore finitely many initial terms.

**Lemma.** For any $C>0$, (1) converges if and only if
$$
 \sum_{k\ge1}4^k f_k<\infty,\qquad f_k=g(e^{-C2^k}).
 \tag{2}
$$
In the divergent case there is an infinite set $\mathcal K$ of indices such that
$$
 \sum_{k\in\mathcal K}4^k f_k=\infty,\qquad
 \sum_{\substack{k\in\mathcal K\\ k\ge l}} f_k\le4 f_l
 \quad(l\in\mathcal K).
 \tag{3}
$$

**Proof.** Group (1) into $2^k\le j<2^{k+1}$. The sum in each block is between $4^k g(e^{-2^{k+1}})$ and $2\cdot4^k g(e^{-2^k})$. This proves the equivalence for $C=1$. Bounding $C$ between two consecutive integer powers of two reduces the other cases to shifts of the series indices.

Partition the sufficiently large indices into bins $2^{-h-1}<f_k\le2^{-h}$, $h$ integral. Each occupied bin is finite since $f_k\to0$. Keep its last index $k_h$. The total contribution of that bin in (2) is at most
$$
 2^{-h}\sum_{k\le k_h}4^k\le \tfrac83\,4^{k_h}f_{k_h}.
$$
Thus the retained series still diverges. Since the occupied bin numbers increase strictly on the retained indices, the remaining unweighted tail from $l=k_h$ is at most $\sum_{i\ge h}2^{-i}=2^{1-h}<4f_l$. This proves (3). $\square$

This selection permits arbitrarily long runs of comparable gauge values. In particular no bound on $g(e^{-x})/g(e^{-2x})$ is required.

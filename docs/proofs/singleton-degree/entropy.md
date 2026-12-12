# Entropy and relative entropy in the marked Gaussian window

Use the setup and notation of *Geometric*. Write $J=-\log_2 Q$ and $\ell=\log_2 L$. The question is whether the entropy of the selected sample agrees with $\mathbb E_Q\min(J,\ell)$ up to $o(1)$ bits, and whether its forward relative entropy agrees with $\mathbb E_Q(J-\ell)_+$ to the same accuracy.

# Local collision estimates

Let $P'$ count only good starts, still dividing by $L$. For any set $B$ of vectors of total at least $\lceil0.45k\rceil$, put $p_v=P'(v)$ and $q_v=Q(v)$. Uniformly in $B$,
$$
 \begin{aligned}
 \mathbb E_U\sum_{v\in B}p_v(Lp_v-1)&\le L\sum_{v\in B}q_v^2+e^{-\Omega(k)},\\
 L\mathbb E_U\sum_{v\in B}(p_v-q_v)^2&\le Q(B)+e^{-\Omega(k)}.
 \end{aligned} \tag{1}
$$

To prove the first inequality, the left side counts ordered collisions of **different** good starts with common value in $B$, divided by $L$. The contribution from disjoint lists is at most $L\sum_{v\in B}q_v^2+L2^{-1.01n}$ by *Geometric*, (3). There are at most $Lk^2$ ordered pairs with overlapping lists.

For a pair of distinct regular starts with overlap, write the second as $\sigma^b c$ for the first start $c$, with $b\ne0$ modulo $N=n/f$. Since $c$ has full orbit, the indices in $I\cup (I+b)$ name distinct targets. Put an edge from $i$ to $i+b$ for every $i\in I$. In this loopless directed graph every vertex has at most one incoming and one outgoing edge. Greedily selecting an edge and removing every incident edge removes at most three edges at each step, even for a pair of opposite edges. Hence at least $k/3$ selected edges have mutually disjoint endpoints.

Equality of the two vectors implies equality of the total counts at the two endpoints of each selected edge. Apply *Frobenius*, (3), to the union of at most $2k=o(n)$ distinct targets. Its explicit bound is $2^{-n/2+o(n)}$ here, and regularity excludes seed solutions. Under the comparison law the totals are independent Poisson variables of mean $1/2$. For two such variables the equality probability is at most the largest atom $e^{-1/2}$. The probability of a collision, even without requiring goodness, is at most
$$
 e^{-k/6}+2^{-n/2+o(n)} .
$$
After multiplication by $k^2$ the overlap contribution is still $e^{-\Omega(k)}$.

For the second inequality restore the identical starts, adding $\mathbb E_U P'(B)=Q(B)+O(2^{-n/2+o(n)})$. Replacing $\mathbb E_U p_v$ by $q_v$ in the mixed term costs at most
$$
 2L\sup_{v\in B} q_v\,\|\mathbb E_U P'-Q\|_1
 \le 2^{n-0.9n-n/2+o(n)}
$$
by *Geometric*, (2). This proves (1).

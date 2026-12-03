# Independent check of valuation and carry pruning

I checked the deductions in `math-review.md` against the carry convention and the source of `valuation_preflight.rs`, SHA-256 `a56c4668e14a5ce2e36b22fb716ac4212d51ba4228c2adfbfd58dbe85e1004fd`. Under the hypotheses below, the proposed deletion preserves each diagonal entry of each positive matrix power modulo $2^k$, and hence preserves all the stated traces. The shortest-path length bound also holds, including when the path starts at residue zero.

## Divisibility and noncore walks

Put $K=k-1$, $q=2^K$, and assume $k\ge2$. For any integral polynomial $H$ and $0\le j\le K$, Frobenius over $\mathbb F_2$ gives $H(x)^{2^j}\equiv H(x^{2^j})\pmod 2$, with the substitution in every coordinate. Each squaring raises the precision of this congruence by at least one bit since the sum of the two congruent elements is divisible by 2. After $K-j$ further squarings, the right side has only exponents in $2^j\mathbb Z^r$, at precision $2^{K-j+1}$. Apply this to $H=\prod_j f_j$. At an exponent whose reduced coefficient has valuation $v\le K$, take $j=K-v$. Its coefficient survives modulo $2^{v+1}$, so each coordinate of the exponent is divisible by $2^{K-v}$. This uses the coefficient after polynomial multiplication. If the resulting polynomial is zero there are no edges.

Write $s(c)=K-\min(K,\min_i v_2(c_i))$, taking $v_2(0)=\infty$. Consider one edge $c+e=2d$ of cost $v$. If $v<s(c)$, some coordinate of $c$ has valuation $K-s(c)$ and all coordinates of $e$ are divisible by $2^{K-s(c)+1}$. Thus $c+e$ has minimum coordinate valuation $K-s(c)$. The case $s(c)=K$ would leave an odd coordinate in $2d$, which is impossible. For the other cases $s(d)=s(c)+1$. If $v\ge s(c)$, the inequality below follows from $s(d)\ge \mathbf 1_{s(d)>0}$. The two cases give

$$
v\ \ge\ \mathbf 1_{s(d)>0}+s(c)-s(d).
$$

For a length-$L$ walk of cost $W$, summing bounds the number of noncore destinations, counted with multiplicity, by $W-s(\mathrm{start})+s(\mathrm{end})$. On a closed walk this is $W$. Every nonzero walk product has $W\le K$. In the noncore block $N$, both endpoint deficiencies lie in $[1,K]$. An internal walk therefore has $W\ge L+1-K$, reaching $k$ when $L=2K$. This proves $N^{2k-2}=0$. For a closed internal walk $W\ge L$, giving zero diagonal entries in $N^m$ for $m\ge k$. These deductions apply to products term by term.

For a boundary check, take $k=2$ and $G=(1+x)^2$. The unique noncore state gives $N=[2]$ over $\mathbb Z/4$. It contributes 2 to the first trace, while $N^2=0$ and $\det(I-TN)=1-2T$. Thus blanket deletion of noncore states changes a trace, and nilpotence can coexist with a nonconstant determinant. Other paths to the same endpoint can cancel an individually nonzero path product in the matrix entry.

## Residue distances and exact class counts

For a residue edge $a\to b$ of minimum cost $v$, pick a digit $e$ attaining that cost and an integer representative of $b$. The integer vector $c^*=2b-e$ represents $a$, so the exact edge identity applies with $c^*+e=2b$. Its proof permits negative integer coordinates. Since deficiency depends only on the residue, the same inequality holds even when the edge has no representative inside the state box. Suppressing a fixed box axis also respects the projection. At such an axis the source, destination and every digit have the same coordinate.

Every actual return projects to a residue walk whose summed minimum costs are bounded above by its actual cost. Thus a removed edge of actual cost $v$ with saturated reverse distance $D$ satisfying $v+D\ge k$ cannot occur in any closed walk of total cost below $k$. Any term lost from a diagonal matrix-power expansion contains at least one such edge, hence is zero before deletion. This proves simultaneous pruning for every positive walk length. Saturation treats distances of at least $k$ and unreachable pairs identically, which suffices here. The empty path is needed for a return to the same residue. Retained edges can still owe their retention to unrealizable residue paths.

The optional length bound has a small endpoint detail. Remove repeated-vertex subwalks from a minimum-cost residue path below the threshold. This leaves a simple path of the same cost $W\le K$, or the empty path for coincident endpoints. Let $z$ count zero-residue destinations. If the start is zero, then $z=0$. If the start is nonzero, then $z\le1\le s(\mathrm{start})$. Consequently

$$
L\le W+z-s(\mathrm{start})+s(\mathrm{end})\le 2K.
$$

This argument uses the single zero vertex in the residue quotient. Distinct actual core vertices can project to that same vertex.

For a fixed digit and a coordinate that varies in the box, there are $q$ parity-compatible source classes modulo $2q$. At $q=2$ and digit zero, sources 0 and 2 both project to zero modulo $q$, yet their destinations are 0 and 1. This explains why halving one representative of a source modulo $q$ misses a possible destination. Within a source class modulo $2q$, changing a representative by $2q$ changes its destination by $q$, so every member receives the same filter decision. Products of interval counts then count all integer sources in a retained class. The destination, the midpoint of the source and the digit, is in their common coordinate box. For any given source and destination the digit is uniquely $2d-c$, so distinct contributions to this count are distinct actual matrix entries.

This is a mathematical review of the bounded preflight. I made no formal-verification or novelty claim and ran no trace computation or performance panel.

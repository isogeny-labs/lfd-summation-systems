# Frobenius shifts on one binary space

Fix an ordinary curve over $\mathbb F_{2^f}$, with $f$ fixed, and use its summation polynomial
$$
 E:\ Y^2+xY=x^3+A_2x^2+b_0,\qquad
 F_{b,c}(x,y)=x^2y^2+cxy+c^2(x+y)^2+b
$$
with $b_0,b,c\ne0$. In a field $F=\mathbb F_q$ of the tower of *Conditioned*, write $q=2^n=M^2$, $n=2m$, $N=n/f$ and $\sigma(c)=c^{2^f}$. The starting field contains the base field. Thus $\sigma$ has order $N$ and permutes the set $\mathcal T$ of nonzero rational target coordinates on $E(F)$. We count **starting coordinates**, keeping all their conjugates in the sampling population even when these give overlapping lists.

Before choosing the binary $m$-space $U\subset F$, prescribe the input and target labels
$$
 H(x)=(\operatorname{Tr}(\lambda_jx))_{j=0}^a\in K,\qquad
 T(c)=(\operatorname{Tr}(\mu_jc))_{j=0}^d\in B .
$$
Here $\operatorname{Tr}$ denotes absolute trace, $\lambda_0=\mu_0=1$, each coefficient list is binary independent and $0\le a,d\le\lfloor n^{0.03}\rfloor$. The lists can overlap and can change between steps. Put $K=\mathbb F_2^{a+1}$, $B=\mathbb F_2^{d+1}$, $s=|K|$ and $p=s(s+1)/2$.

For $c\in\mathcal T$, let $Z_c$ count the unordered solution orbits under exchange for $F_{b_0,c}=0$ in $U^2$ with $x\ne y$, classified by the unordered multiset $[H(x),H(y)]$. This gives a vector of $p$ counts. For a target label $z\in B$ put
$$
 C_z=\{(u,v)\in K^2:u_0+v_0=z_0+\operatorname{Tr}A_2\}.
$$
Let $\Pi_z$ be the product of independent Poisson laws on these marks, with means zero off $C_z$, $2/s^2$ on compatible unequal labels and $1/s^2$ on compatible repeated labels. Its total mean is $1/2$.

For $I\subseteq\mathbb Z/N\mathbb Z$ put $k=|I|$ and $T_I(c)=(T(\sigma^ic))_{i\in I}$. Call $\mathbf z=(z_i)_{i\in I}$ attainable if it lies in the image of this linear map on $F$. Put
$$
 \mathcal T_{I,\mathbf z}=\{c\in\mathcal T:T_I(c)=\mathbf z\}.
$$

**Theorem.** At each sufficiently large step at least $2^{n^2/4-O(n^{1.96})}$ choices of $U$ extend the previous space and satisfy the following simultaneously for every $1\le k\le\lfloor n^{0.92}\rfloor$, every such $I$ and every attainable $\mathbf z$. All these cells are nonempty. For $c$ uniform on $\mathcal T_{I,\mathbf z}$,
$$
 d_{\rm TV}\left(\mathcal L_c((Z_{\sigma^i c})_{i\in I}),
                  \bigotimes_{i\in I}\Pi_{z_i}\right)
 \le \eta_n,\qquad \eta_n=2^{-n^{0.96}} . \tag{1}
$$
The same bound holds for the joint array of ordered counts with arbitrary Boolean rules on the labels, including diagonal solutions, using the weights of Section 5. Simultaneous singleton probabilities have uniform relative error $o(1)$ whenever each predicted probability is positive. The empty shift set has the trivial point-mass law.

The selected spaces retain the degree dichotomy and prescribed unrestricted orbit of *Conditioned*. Each conjugate is tested on the **same** space $U$. The estimate concerns empirical distributions conditional on labels. It asserts no independence of the target coordinates themselves.

# How many starts give a pattern?

Trace invariance gives
$$
 \operatorname{Tr}(\mu_j\sigma^i c)=
 \operatorname{Tr}((\sigma^{-i}\mu_j)c).
$$
By nondegeneracy of the trace pairing, the rank of $T_I$ is
$$
 h_I=\dim_{\mathbb F_2}\langle\sigma^{-i}\mu_j:
               i\in I,\ 0\le j\le d\rangle\le 1+kd .
$$
All dependencies, including equality of the trace bits, must hold for an attainable pattern. Conversely they suffice by linear algebra. Thus there are $2^{h_I}$ attainable patterns.

Choose a basis of this coefficient span. For each nonzero field coefficient $\nu$, *Conditioned*, Section 2, gives
$$
 \left|\sum_{c\in\mathcal T}(-1)^{\operatorname{Tr}(\nu c)}\right|=O(M)
$$
with an absolute constant. This includes $\nu=1$, whose sum is $-(1+(-1)^{\operatorname{Tr} A_2})/2$. The estimate is for a single coefficient, so the larger number of basis elements creates no restriction. Expanding the indicator of the prescribed basis values by character orthogonality gives
$$
 L_{I,\mathbf z}:=|\mathcal T_{I,\mathbf z}|
 =|\mathcal T|2^{-h_I}+O(M)
 =q/2^{h_I+1}+O(M). \tag{2}
$$
Indeed all $2^{h_I}$ Fourier coefficients have absolute value $2^{-h_I}$ and $|\mathcal T|=q/2+O(M)$. Since $h_I=O(n^{0.95})$ this is $2^{n-o(n)}$ uniformly. The number of pairs $(I,\mathbf z)$ is at most
$$
 \sum_{1\le k\le n^{0.92}}\binom Nk 2^{1+kd}
 \le 2^{O(n^{0.95}+n^{0.92}\log n)} .
$$

# A comparison for many distinct targets

Take the seed $W$ from *Masks*, with $r=\dim W=O(n^{24/25})$, $R=2^r$ and $\varepsilon=R/M$. Draw a uniform $m$-space $U$ containing $W$. For any $j$ distinct coordinates $c_1,\ldots,c_j\in\mathcal T$, let $Y_i$ count the marked off-diagonal orbits in $U^2$ outside $W^2$. We claim the total variation error against $\bigotimes_{i=1}^j\Pi_{T(c_i)}$ is at most
$$
 O\left(j\varepsilon+j^2\varepsilon^2+jp/M+
 \varepsilon e^{16j}+j\varepsilon e^{24j}
 +j\varepsilon^2 e^{96j}\right). \tag{3}
$$
In particular it is at most $2^{-n/2+o(n)}$ for $j\le 2n^{0.92}$. We track the number of targets explicitly because the fixed-target estimate of *Marked* alone would not justify (1).

## Deletions and collisions

Call the target the color and keep one deterministic order per orbit before sampling $U$. By *Conditioned*, Section 2, the numbers of representatives per mark divided by $q$ differ from the required Poisson means by $O(1/M)$ each. For equal labels this uses removal of at most four diagonal inputs before halving. The total change in means costs $O(jp/M)$ by Poisson coupling.

Map a representative to the span of its two classes modulo $W$. A fixed $h$-space in $F/W$ lies in $U/W$ with probability $p_h$ satisfying
$$
 0\le M^{-h}-p_h\le 2^h\varepsilon M^{-h}.
$$
For $h\le m-r$ this follows by counting independent lists and bounding the numerator deficits in $\prod_{i<h}(1-2^iR/M)/(1-2^iR/q)$. Above the cutoff $p_h=0$ and the inequality is automatic.

Delete rank zero and rank one. There are at most $jR^2$ points of rank zero, excluded from $Y_i$ already. At most $12jR$ representatives have rank one since a coordinate or their sum belongs to $W$ and each line meets a quartic in at most four points. For rank two retain only one representative per plane across all colors. Equal planes require an invertible binary two-by-two matrix and a shift in $W^2$. As in *Masks*, Section 5, the leading form forces any affine identification of the quartics to permute the axes, the mixed coefficient forces the same target and the linear terms force zero shift. The identity repeats a point and the swap has already been excluded. Thus every collision between different representatives comes from a proper quartic intersection. Bézout over at most $6j^2R^2$ maps and ordered color pairs bounds the points participating by $96j^2R^2$.

The discarded representatives outside $W^2$ are present with probability at most $O(jR/M+j^2R^2/q)$ in total. Dividing the deletion counts including rank zero by $q$ bounds the total loss of Poisson means by the same order. Each deleted point belongs to just one mark.

## Direct lists and refined moments

For retained plane counts $N_{i,d'}$ of color $i$ and mark $d'$, put $\rho_{i,d'}=N_{i,d'}/q$ and $\mu_i=\sum_{d'}\rho_{i,d'}$. Each color contains at most $2q$ points by the quadratic fibers. A subset is direct when the sum of the planes is direct. For multiplicities $\nu$ by color and mark, let $J_\nu$ count direct contained subsets with these multiplicities. Put $l=|\nu|$, $\bar\nu_i=\sum_{d'}\nu_{i,d'}$ and $I_\gamma=\sum_{\bar\nu=\gamma}J_\nu$.

For any prescribed sequence of $l\ge1$ colors, at most $4R4^l(2q)^{l-1}$ lists fail directness. At a first failure after $b$ planes, a coordinate or sum must lie in the preimage of their span, giving at most $12R4^b$ choices by the line bound. Sum over $b<l$. Every direct list is contained with probability $p_{2l}$. Dividing by $\gamma!=\prod_i\gamma_i!$ to pass to subsets gives
$$
 0\le\frac{\mu^\gamma}{\gamma!}-\mathbb E I_\gamma
 \le\frac{3\cdot8^l\varepsilon}{\gamma!}.
$$
Indeed after multiplying by $\gamma!$ the containment deficit costs at most $2^l4^l\varepsilon$ and the deficient lists cost at most $2\cdot8^lR/q$.

The refined deficits $\rho^\nu/\nu!-\mathbb E J_\nu$ are nonnegative since $p_{2l}\le q^{-l}$ and the subset count is at most $\prod_{i,d'} N_{i,d'}^{\nu_{i,d'}}/\nu_{i,d'}!$. Grouping by $\bar\nu$ and using the multinomial formula therefore gives
$$
 \sum_\nu 2^{|\nu|}\left|\rho^\nu/\nu!-\mathbb E J_\nu\right|
 \le 3\varepsilon\sum_{l\ge1}\frac{(16j)^l}{l!}
 \le 3\varepsilon e^{16j}. \tag{4}
$$
Only $j$ enters this exponential, even if the number of marks is much larger.

## Contained families that fail directness

Let $B_l$ count unordered direct contained $l$-sets with an additional distinct contained plane meeting their sum nontrivially. For ordered prefixes and a fixed color sequence of length $l+1$, an increase of one dimension gives at most $(2q)^l12R4^l$ lists. For zero increase the new point is
$$
 w+\sum_{b=1}^l D_b P_b,\qquad
 w\in W^2,\quad D_b\in\operatorname{Mat}_{2\times2}(\mathbb F_2)
$$
for prefix representatives $P_b$. There are at most $R^2 16^l$ patterns. Zero matrices alone cannot give a plane and a sole nonzero invertible matrix repeats a plane.

For every remaining pattern at most $17(2q)^{l-1}$ prefixes work. With a rank-one matrix, fixing all other points puts the output on a line and each of at most four outputs confines the corresponding input to a line. Otherwise fix all but two inputs with invertible matrices. For each second input, the first is on two quartics with at most 16 intersections unless they coincide. At most one second input gives coincidence since two would give a nonzero translation symmetry. It allows at most $2q$ first inputs. This proves the bound for any prescribed colors.

Apply containment bounds $M^{-2l-1}$ and $M^{-2l}$ respectively. Sum over $j^{l+1}$ sequences and divide by $l!$ for the unordered prefix. This yields
$$
 \begin{aligned}
 \mathbb E B_l&\le\frac{j^{l+1}}{l!}
 (12\cdot8^l\varepsilon+17\cdot32^l\varepsilon^2),\\
 \sum_{l\ge1}3^l\mathbb E B_l
 &\le 12j\varepsilon e^{24j}+17j\varepsilon^2e^{96j}.
 \end{aligned} \tag{5}
$$

Let $G$ be the event that the contained family is direct. On $G^c$ each direct subset extends to a maximal direct subset with a witness counted above. Summing the weights of the subsets of each witnessed prefix gives
$$
 1_{G^c}\sum_\nu 2^{|\nu|}J_\nu\le\sum_{l\ge1}3^l B_l .
$$
This includes the empty subset and bounds the discarded probability. On $G$ the counts $J_\nu$ are the products of the binomial coefficients of the realized counts. Invert these binomial moments on the subprobability restricted to $G$. The absolute column sum at $\nu$ is $2^{|\nu|}$ by the product binomial formula. The weighted errors in (4) and (5) then bound the sum of absolute mass errors against independent Poisson variables with means $\rho$. The reference inversion converges absolutely since $\exp(2\sum\rho_{i,d'})\le e^{4j}$ is finite at each step. Restoring the discarded event and the deletions outside $W^2$, and coupling the means, proves (3).

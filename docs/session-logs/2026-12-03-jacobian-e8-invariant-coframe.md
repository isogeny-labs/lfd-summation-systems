# LFD-ECC2K130-JACOBIAN — invariant coframe on the E8 control

2026-12-03. Bounded written certificate conditional on the archived E8 theta descent; no claim for the genus-130 target.

## Preflight and scope
Main head 4e0fb980e4c40ed50973347a0b693352c9e2dfaf at preflight; #165/#168/#173/#378 live merged, no open Jacobian PR found, main ACTIVE last same-lead entry explicitly bounded writer released. Root AGENTS and tools/goal_brief.py read; docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. Dedicated successor #380 opened draft following ACTIVE-only commit 936a10e1c021d0024f5d1fa1bf96561915719a8f; PR number linked in 8eabda702c77891f27df8b582a7118a16cc986f3. Source notes read in full: theta descent blob 8a531945005138528803ff811247a21d7fc922e9, first torus component d38030f329c628f9cc4e8c2fbfd7b0c30b4216c9, second branch 079f1d95a2c53fe0e30d8c5cb7b587f5e4a834d2. Canonical report and workspace AGENTS read. Research-kb README available (catalog snapshots are release assets); live catalog MCP not exposed; workspace code search returned earlier Jacobian recovery note, exact lead ID search in crypto-autoresearcher returned no results, not an exhaustive atlas. Workspace #330 confirmed merged. Choose invariant differential transport, a parallel unresolved mathematical prerequisite of both component rank gates; do not repeat open-chart reducedness or claim geometric factorization. No frozen experimental contract changed.

## 1. Product coordinates for the intermediate connected quotient

Work over F2 or its algebraic closure. On E: y^2+xy=x^3+x^2+1, let P_l be the eight covering points and F_E the relative Frobenius. Write C for the self-dual binary [8,4,4] kernel code and L={m in Z^8: m mod 2 in C}. Pick any information set I of four coordinates for C; J is its complement. In these coordinates C has rows (e_i,a_i), i in I, with a_ij in {0,1}, j in J. Self-duality means the four columns m_j=e_j+sum_(i in I) a_ij e_i form a basis of C modulo two: they are independent by their J entries and orthogonal to all four generator rows. Thus the eight vectors 2e_i (i in I), m_j (j in J) form an integral basis of L (subtract the J exponents, then the remaining I exponents are even). This is an alternate basis to the archived theta chart, not a change to its equations.

Put Q_j=P_j-sum_i a_ij P_i using the group law, with coefficients lifted to integers. The map
  q(P)=(F_E(P_i) for i in I, Q_j for j in J)
is an isogeny onto (E^(2))^4 x E^4: the triangular integral group-coordinate change P -> (P_I,Q_J) is an automorphism, followed by Frobenius in exactly four factors. Its scheme kernel consists precisely of P_i in mu_2 and P_j=sum a_ij P_i, i.e. the connected code subgroup C tensor mu_2. Hence q identifies the intermediate connected quotient B_c with this product, over F2. No assumption about splitting the AS cover restricted to a theta component enters this assertion. The remaining C quotient B_c -> B is finite etale as in the archived construction.

## 2. Exact rational triangular coframe transport

Use X_l=x(P_l)^2, Y_l=y(P_l)^2, z_j=x^{m_j}. The coordinate coframe on the etale AS chart of B_c is (dlog X_i for i in I, dlog z_j for j in J), since these monomials form the stated lattice basis. The translation-invariant coframe on B_c is instead
  alpha_i = dlog x(F_E P_i) = dlog X_i,
  beta_j = dlog x(Q_j).
Here dx/x is the regular invariant differential on E (including across its coordinate poles/zeros), and similarly on E^(2). The beta expressions are rational formulas for global regular forms; they do not assert x(Q_j) is a unit everywhere.

There is an exact correction using only Frobenius coordinates. On the original covering function field, translation by the full connected E[2]^0 in each factor gives the weight-one character on x (archived theta descent). Since Q_j is an integer group combination, x(Q_j) has the same character m_j mod 2 as z_j; minus signs on the order-two connected group are immaterial. Consequently x(Q_j)/z_j is invariant under the *full* mu_2^8, not just the connected code subgroup. The full connected quotient is relative Frobenius E^8 -> (E^(2))^8. Therefore there exists a unique rational function h_j on that product with
  x(Q_j)/z_j = h_j(X,Y).
Equivalently the following exact square-root identity characterizes it over the Frobenius product function field:
  h_j^2 = x(F_E(P_j) - sum_i a_ij F_E(P_i)) / (X_j prod_i X_i^(a_ij)).
Existence here follows from the scheme-invariant argument, not from assuming every rational function has a square root; uniqueness follows from the field being a domain in characteristic two. The h_j can be constructed with the elliptic group law and exact square-root extraction in this field. No explicit symbolic extraction was executed.

The full Frobenius map factors through B_c via
  (R_i,Q_j) -> (R_i, F_E(Q_j)+sum_i a_ij R_i),
where R_i=F_E(P_i). Let D_l denote the invariant vector field on the l-th Frobenius elliptic factor dual to dX_l/X_l, so D_l X_l=X_l and D_l Y_l=X_l^2+Y_l by differentiating its Weierstrass equation. The differential of the factored map in direction alpha_i's dual is D_i+sum_j a_ij D_j, by the differential of addition and dF_E=0. Its differential on beta directions is zero. Thus
  beta_j = dlog z_j + sum_(i in I) lambda_ij alpha_i,
  lambda_ij = ((D_i + sum_(l in J) a_il D_l) h_j)/h_j.
This is an exact rational identity on B_c, wherever the formulas are defined, with regular extension on the abelian variety for beta_j. In chart coordinates Y_l=X_l w_l^2+X_l^2 from the archived AS variable w_l=y_l/x_l+x_l. Therefore every correction uses functions on the existing AS chart. In particular the change-of-coframe matrix has determinant one; there is no residual four-direction rank loss after connected descent. For a conormal expressed as sum_i p_i dlog X_i + sum_j t_j dlog z_j, its invariant coordinates are
  (p_i + sum_j lambda_ij t_j, t_j)
in characteristic two. Transport at each point must precede cross-point span tests. Finally the pullback on invariant forms from B to B_c is an isomorphism because their intervening isogeny is etale; using the above fixed coframe gives a single common linear identification for every point. No explicit matrix for the final etale map is needed to compare ranks.

## 3. Negative control: the chart coframe really need not be invariant

The distinction is not just a possible issue. For any code basis monomial z_j choose i in I with a_ij=1 (exists for each column, since the code has no word of weight one). At the generic divisor P_i=T=(0,1) on the covering E^8 the other coordinates are generic; x_i has vanishing order two and z_j has order two. Under q its image is the divisor R_i=F_E(T) in the product B_c, and the ramification index is two: the target function X_i has order two there and pulls back to x_i^2 of order four. The valuation of z_j downstairs is thus one. A logarithmic differential of a rational function of odd order along a smooth divisor has a genuine simple pole (write the function as a uniformizer times a unit); therefore dlog z_j is not a global regular invariant differential. This also proves that simply assigning the eight chart coordinates to a common abelian cotangent basis at varying points is invalid. Individual point ranks are still invariant under an invertible local change of basis; it is the multi-point span that requires the correction.

Matched degenerate controls:
- C=0: q is the identity and z_j=x_j, h_j=1, all corrections vanish, consistent with the product case.
- Two-factor diagonal connected mu_2: I={1}, J={2}, a=1, q=(F_E(P1),P2-P1), z=x1 x2. The same valuation computation along P1=T shows dlog z has a pole whereas dlog x(P2-P1) is regular. On the open where both formulas are defined the missing correction has only the one pivot direction. This checks the mechanism with the minimal nontrivial kernel rather than relying on a numerical rank coincidence.
- Frozen E8 orbit support, nonzero shift and both reduced open torus branches are unchanged. No component rank is inferred merely from an invertible coframe matrix.

## 4. Actual verification and next gate

Written checks by coordinator: systematic generator/dual basis, scheme kernel via triangular group automorphism, invariant-function descent and exact square-root existence, differential of factored Frobenius, matrix determinant and sign in characteristic two, valuation/pole counterexample and matched identity/diagonal controls. This is a transport formula and falsification of naive across-point comparison, not independent review of the earlier proofs, nor an actual normal evaluation. No random experiment, seeds, timing or paid compute. No Rust executable found by command -v rustc; no compilation or scientific execution. Proof remains conditional on the prior connected theta chart. No explicit h_j extraction, no guarantee the rational formulas are defined on a dense open of *each* restricted component, no AS splitting, no second-branch geometric factor count, no global boundary coverage and no target evaluation.

Next: derive exact h_j (or directly evaluate x(Q_j) in the product coordinates) and prove a usable chart on the relevant component, then evaluate matched invariant-normal witnesses. Resolve the still-open geometric factorization and joint AS splitting separately before any global component rank assertion. General genus-130 realization remains open; preserve the standing. Independent scientific review pending; no merge requested.

## Run report
Model GPT-6.2, exact build/version and effort unknown (not exposed), run hash rh1-ff81d94ea8f923bf (SHA256 of frozen run-hash/v1 text checked), provider session ID unknown, worker cap unknown, peak one coordinator, zero delegates (no delegation or effort control exposed). Connected isolated branch, no local clone or worktree needed. Tracking first, no shared lease imported. No CI or independent reviewer. Written proof only; keep draft and release bounded writer on checkpoint.

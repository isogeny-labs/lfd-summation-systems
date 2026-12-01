# LFD-ECC2K130-JACOBIAN — intrinsic theta section control
2026-12-01. Bounded written mathematical preparation, not an admitted experiment, a curve construction, or a Torelli-locus verdict. Intended dedicated successor branch `research/ecc2k130-jacobian-hermitian-gluing`; no shared ownership verified and no remote changes.

## 1. Source reconciliation and gates
Live default main `f1e92db5cac58765cf688dbe9ebbd38111a3e4a7`. Canonical note `docs/ecc2k130-weil-factor-A.md` blob `acaeb99e68f2c4e87ebbbd6eecaba857206a4a72`; `docs/ecc2k130-explicit-ppav.md` `16616e3bf70a845d61181a3d767974508a556741`; `AGENTS.md` `16dce767a08cc83c1157f1f9f2465051ba118615`; `CLAUDE.md` `1f4bf62001e214f4724c2d87df2058e98f4c2685`; docs/AGENTS.md 404. Active queue `55c1d6be15ec206c42a29c3b025c82c06b8966f2`. Latest listed session log `docs/session-logs/2026-11-28.md` `be9ac2050694067e1efa57bf9b6704c9ca39bb8f`; round2/jacobian-obstructions/REPORT.md `34315f553356a9ea3586488a7e1404bf031fe30b`. PRs #57, #72, #73, #74 confirmed closed/merged. Search for open ECC2K-130 Jacobian PRs returned none (not exhaustive). The older shared branch is a predecessor, not a concurrent writer branch. General existence is still open. Prior local hermitian-extension checkpoint: all four SHA256 entries verified; this work advances its dimension-two control, not a second copy of its experiment.

Workspace AGENTS.md `3b25afb19de9e68ba40ad16b9ccd93595f1e91d0`, ACTIVE `fe9a3b9096a2c3792364a41f7a34038c9f0fe21f`, results index `418a8fe17f13640d3d12c931894d37ce306b51b5` read; no matching exact lead in inspected index lines. Lease search returned planning and policy references, not an acquired lease. Research-kb `sources.toml` `c35589d6b4295774af0b2ff3b7eae32c135da9c1` read; live research-kb MCP not available; atlas connector search for ECC2K-130 Jacobian returned no results, not exhaustive. Git ls-remote failed DNS; no local checkout/worktree, Rust toolchain, or admission receipt. No remote mutation or workspace index write. This is local isolated analysis, not an exception to tracking-first or Conductor requirements. No paid compute.

## 2. Freeze the control and acceptance conditions
Use the exact n=3 negative ambient-extension control from the preceding checkpoint, not a different positive form. Over the splitting field F8 the trace kernel of Res_(F8/F2) E is E^2, where E: y²+xy=x³+1. Use consecutive differences v0,v1 and v2=-v0-v1, with cyclic shift S(x,y)=(-y,x-y). Set alpha=Frobenius, beta=Verschiebung, alpha+beta=-1, alpha*beta=2, c=alpha-1=beta². Then

    H = [[3,c],[bar(c),3]], c*bar(c)=4, det(H)=5.

The prior extension obstruction is unchanged. This iteration asks whether a *line bundle*, not just its numerical class, can be described intrinsically and whether an explicit small pullback section space exists. Acceptance: exact rational cyclic descent class, exact pullback line bundle including any Pic^0 correction, explicit linearly independent section basis of correct dimension, and a discriminating control for incorrectly dropping a correction. No random seeds or timing because this is a fixed symbolic proof. Do not claim a computed deck-action matrix or theta evaluation.

## 3. A two-torsion correction is essential
Write O for the elliptic identity, L=O_E(O), P=(0,1), Q=(1,0), -Q=(1,1), delta=O_E(P-O). E(F2) consists of precisely O,P,Q,-Q, and has one nontrivial 2-torsion point, so it is cyclic of order four. The involution is (x,y)->(x,y+x). V∘F=[2], and F fixes all these rational points, so V² kills all four. V² is separable of degree four since E is ordinary; hence ker(c) is exactly E(F2). This verifies the divisor identity directly, not only up to degree:

    c^*L = O_E(O+P+Q+(-Q)) ≅ L^4 ⊗ delta.

Indeed div(x+1)=Q+(-Q)-2O and div(x)=2P-2O. Thus delta is nontrivial and has order two. By contrast alpha^*L=L² (F is purely inseparable). Also c^*delta=delta, since the dual of c is alpha², fixing P. These claims can be checked independently by the degree-zero divisor sum in the elliptic Picard group; the explicit divisors of x and x+1 give the same correction.

Let a(x,y)=x+c y. Define the actual symmetric bundle on split E² by

    N0 = pr1^*L³ ⊗ pr2^*L³ ⊗ a^*L ⊗ pr1^*L^-1 ⊗ pr2^*(c^*L)^-1.

The normalized cross-effect has Hermitian off-diagonal c and zero diagonal, so the class is H. Both axis restrictions of N0 are L³. The cyclic change of basis is S as above; direct multiplication gives S* H S=H (where * is conjugate transpose). But S^*N0 has second axis restriction along (-y,-y), hence (using symmetry)

    (diagonal)^*N0 = L^5 ⊗ (1+c)^*L ⊗ (c^*L)^-1 = L³ ⊗ delta,

since 1+c=alpha. First axis restriction is L³. Thus N0 itself is NOT invariant in Pic, despite its invariant NS class. This is the negative control for conflating a matrix with a line bundle.

Correct the bundle:

    N = N0 ⊗ pr1^*delta ⊗ pr2^*delta.

The first axis restriction of S^*N is L³ delta. On the second, the two delta factors cancel (both -1 pullbacks preserve delta), so the restriction is L³ delta as well. S^*N and N have the same NS class and identical axis restrictions. The difference lies in Pic^0(E²)=Pic^0(E)×Pic^0(E), where axis restrictions determine it, so S^*N≅N. All formulas are defined over F2 in split coordinates, so the class is invariant under the semilinear cyclic descent action over F8/F2. It descends as a line bundle on the actual trace kernel over F2 by finite-field Picard descent (Brauer group zero). This establishes existence of the descended bundle, not explicit descent cocycle coefficients. The other possible symmetric twists by delta on the axes fail invariance: if exponents are a,b in F2, the first axis requires a=b and second requires b=1+a+b, giving a=b=1. Positivity follows from diagonal 3>0 and determinant 5>0. Thus h^0(N)=5.

## 4. Exact isogeny pullback and explicit 45-element section basis
Over the splitting field use T(x,y)=(x-c y,[3]y). Then T^* H T=diag(3,15), and T is separable of degree 9 with kernel {(cU,U): U in E[3]}. Its kernel is finite etale, and char 2 does not divide 9. The source of T is the split product; no assertion that T itself descends under the cyclic twist.

The diagonal Hermitian form does not determine the line bundle. Compute axis restrictions instead. On the first axis T^*N=L³ delta. On the second axis, let M=c^*L=L^4 delta. For N0 the formula is

    M² ⊗ ([3]^*L)³ ⊗ [2]^*M ⊗ ([3]^*M)^-1
      = L^27 ⊗ M^-3 = L^15 delta.

Here a(-c y,3y)=2c y; the symmetric-bundle theorem [n]^*M=M^(n²) applies also to negative n and in char 2. The two additional delta pullbacks in N cancel: (-c)^*delta=delta and [3]^*delta=delta. Thus the second axis stays L^15 delta. Diagonal NS plus equality of axis restrictions yields the exact Pic identity

    T^*N ≅ O_E(2O+P) ⊠ O_E(14O+P).

Without the correction the first factor would be L³, and even then the second would not be L^15. Merely applying numerical diagonalization would miss both twists for N. The standard theorem of cube and Pic^0 product rule justify the line bundle identities; no characteristic-zero theta formulas invoked.

Set z=(y+1)/x. At P, y+1 is a uniformizer (partial derivative with respect to x is 1 there), and x has a double zero. At O, x and y have poles of order 2 and 3, respectively, so z has a pole of order 1. These are its only poles. Consequently bases are:

    H^0(O(2O+P)): 1,x,z
    H^0(O(14O+P)): 1,x,...,x^7, y,xy,...,x^5 y, z.

The first has dimension 3, the second 15. For the second, the first fourteen elements have distinct pole orders at O (0,2,4,6,8,10,12,14,3,5,7,9,11,13), and z has a pole at P where all fourteen are regular. The first basis follows by the same argument. Riemann-Roch on E shows these independent sets are complete. Kunneth for global sections gives the 45 products as a basis of H^0(T^*N). These are explicit functions in a chosen divisor-model isomorphism, not explicit evaluation of a section of N: that isomorphism's rational trivialization still has to be supplied to compare functions under translations.

## 5. Deck-action target, verification, and limits
Because T is a finite etale quotient by E[3], the canonical pullback linearization gives a representation on the 45-dimensional space. Over a field splitting the kernel, the average (1/9) sum over its nine translations is an idempotent projector. Its rank is exactly h^0(N)=5 by descent; base change preserves this rank. This is a predicted exact rank from a theorem, not an executed matrix. Untwisted comparison spaces H^0(L³) and H^0(L^15) have identical dimensions but are not the same line bundles; using unweighted translation of rational functions without the correct linearization is invalid. No new genus-130 conclusion is implied.

Written cross-checks: (i) determinant/diagonal multiplication and degree/dimension product 5*9=45, (ii) rational-point kernel and explicit principal divisors, (iii) cyclic invariance by axis restrictions, (iv) section basis independence by valuations and Riemann-Roch. No compiled Rust or independent reviewer. Proposed next bounded iteration: after lease/admission and pinned Rust, construct the explicit rational trivialization of T^*N relative to the displayed divisor product, derive canonical deck-action multipliers for all nine U in E[3], and check the group law, idempotence, rank 5 and direct divisor evaluation. Keep all negative controls. Do not substitute a dense high-genus construction or claim this one toy model solves the 130-dimensional case. Remaining genus-130 question remains active. No transfer cost or acceleration measured.

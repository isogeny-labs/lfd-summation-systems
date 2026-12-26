# Normalized trigonal local geometry: exact branch and maximality certificate

LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Written conditional geometry result, not a target construction or general Jacobian exclusion.

## Custody and acceptance

Research #523 open draft, branch research/jacobian-signature-receipt-20261210, predecessor 13636e6076a270242b94470703a2131c2c22f2a7, main c480975d7b83d30c0636dcdfb4b0f159aafed122, ACTIVE-only claim d528f88a4041636b8779639aa19a304aa033ed70. #165/#168/#173 merged; exact-lead search found #523 sole open successor. Historical Dec 6 in-progress line has no corresponding live open exact-lead PR. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/session-logs AGENTS 404; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Read normalization proof 31c2f5a73773cfead664a1401531df2492ff5b49, Frobenius proof df248ead5ee97f1b20791316ea46e5ce5100cd6a, executed receipt ace591d44aad2231c85a4bec8c57afc685ed0bc2, canonical checkpoint 26b906c111b47fdaa53277ca10f2d31223e8d382. Workspace #432 open draft predecessor c13e2e3e26ef4ac29f361773434e56a5ff17f979, claim 955cf72adb674326463fb187cd5e17803566d231; root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, scoped docs/results AGENTS 404. Knowledge and research-kb READMEs read; exact lead search there returned no hits; workspace recovery/history search returned hits. Dedicated KB/atlas interface unavailable, no completeness claim. No experiment dispatch.

Question: replace the assumed geometric normalization in the now-tested coefficient Frobenius instrument by an explicit sufficient local certificate, including infinity. Accept only exact smoothness and ramification conditions with a matched discriminant-only negative.

## 1. Construct the algebra before assuming a curve

Let n,m positive, n+m=132, and take B,V,D,E in F2[t] with degrees at most n,2n-m,2m-n,m respectively. Let P=BE+VD be monic irreducible of degree 131. On the finite chart define a free algebra of rank three with basis 1,x,z and multiplication
    x^2=Bx+Vz, xz=P+Ex+Bz, z^2=Dx+Ez.
Associativity follows by checking the two mixed triples: (x^2)z=x(xz)=BP+Px+(B^2+VE)z and (z^2)x=z(zx)=EP+(E^2+DB)x+Pz. The other triples are automatic by commutativity and the unit. Trace Gram matrix in this basis is diag(1,[[0,P],[P,0]]), by direct multiplication traces, so the discriminant is P^2. Away from P this is finite etale, without a plane equation or a norm-witness hypothesis.

At infinity set s=1/t, X=s^n x, Z=s^m z. The scaled coefficients are
    b=s^n B(1/s), v=s^(2n-m)V(1/s),
    d=s^(2m-n)D(1/s), e=s^m E(1/s),
    h=s^(n+m)P(1/s)=be+vd.
All are polynomials in s by the degree bounds, and h has a simple zero at s=0. The same table glues along the overlap. The underlying sheaf of algebras on P1 is O+O(-n)+O(-m). This establishes a finite projective rank-three scheme, not yet smooth.

## 2. A local monogenic chart always exists at a simple determinant root

Use generic notation b,v,d,e,h for either chart. At a root of h of multiplicity one, not all four coefficients can vanish. For w=x,z,x+z the determinants of the trace-zero change from the old basis to (w,w^2) are respectively v,d,b+v+d+e (signs irrelevant in characteristic two). If all three vanish at the root, v=d=0 and b=e, then h=0 implies b=e=0, contradiction. Thus one of the three w has unit change determinant in the local DVR, and generates the entire local algebra. This is valid over the actual residue field, not just after algebraic closure.

For each w, its cubic is w^3+u w+h q=0, with the following explicit coefficient pairs:
    x:   q=v,             u=b^2+ve;
    z:   q=d,             u=e^2+db;
    x+z: q=b+v+d+e,      u=(b+d)^2+q(d+e).
For the third row use the basis (x+z,z), whose new square coefficients are b+d,q,d,d+e. These identities follow from the table by multiplying once. Choose any row with q nonzero in the residue field.

## 3. Exact local gate at the two branch values

Let a be the simple determinant root and let prime denote derivative in the local chart coordinate. Since q(a) !=0 and h'(a) !=0, the special fiber cubic is w(w^2+u(a)).

If u(a)=0 the fiber is triple, and the base derivative at the triple point is h'(a)q(a) !=0. The curve is smooth there but totally ramified of degree three, excluded by the inherited (2,1) profile.

If u(a)!=0 the fiber consists of a simple point w=0 and a double point w=sqrt(u(a)). At the double point the partial derivative in w vanishes. The other partial derivative equals u'(a)sqrt(u(a))+h'(a)q(a); smoothness is equivalent to
    u(a)*(u'(a))^2 + (h'(a)q(a))^2 != 0.
Squaring is injective in the residue field. This is the usual plane hypersurface Jacobian criterion in the monogenic local chart; the simple point is automatically smooth. Both fiber points have residue field k(a) since it is perfect. With both tests passing, the ramification indices are (2,1), and the wild different exponent is exactly two: the local discriminant has valuation two and the algebra is already regular/maximal, with residue degree one relative to the base. If the second test fails the order is singular, so determinant alone cannot certify normalization. These tests are intrinsic to the algebra: a different allowed generating row gives the same smoothness and fiber-type verdict.

Apply at the finite irreducible P via reduction modulo P with h=P, and at s=0 with the scaled coefficients above. These are two residue-field checks, no root factorization of the original singular plane model required. In the inherited norm tuple where V is a unit modulo p, the x row gives exactly U !=0 and U(U')^2+(p'V)^2 !=0 modulo p, since B^2+VE=U.

## 4. Consequence: sufficient geometric tuple certificate

If both gates pass, every fiber of the glued finite scheme is smooth over the perfect constant field in the sense that its total curve is smooth at all points (not that the ramified morphism is smooth). Indeed away from determinant roots it is etale over the smooth base, and at those roots the above hypersurface checks establish regularity. After base extension to algebraic closure the same argument applies. Global H^0 is the constant field, even after that extension, since n,m>0 and the underlying vector bundle is explicitly split. Thus the smooth proper curve is geometrically connected, hence geometrically integral. Its genus is (n-1)+(m-1)=130 by H^1 of the split bundle. The branch divisor and different are exactly the required (1,131) profile, and the normalized Frobenius coefficient matrix applies without assuming a separate geometric normalization theorem. Conversely any inherited certified two-chart table with that profile must pass the gates. The proof works for each of the five conditional scroll configurations with the corresponding n,m; it does not assert that arbitrary such tables arise from a particular reduced norm witness of degree d. Nor does passing these tests plus the cyclotomic test imply the integer Weil polynomial.

## 5. Matched hand controls (local, not target curves)

Set h=t, b=0, v=1, d=t, e=u, so be+vd=t regardless of u and the monogenic polynomial is w^3+u w+t.
- u=1: at t=0 u=1 and squared derivative gate 1; smooth wild (2,1).
- u=t: at t=0 u=0, derivative 1; smooth totally ramified, rejected for the profile.
- u=1+t+t^2: at t=0 u=1, u'=1, derivative gate 0; singular, rejected despite identical determinant. Indeed at w=1+y the polynomial is y^3+y^2+(t+t^2)y+t^2. Substitution y=t r and division by t^2 gives t r^3+r^2+(1+t)r+1, reduction r^2+r+1 separable. This illustrates a nonmaximal repeated-root chart with an unramified quadratic normalization, not a wild ramification certificate. The generic cubic is irreducible: a rational root must be polynomial dividing t, hence 1 or t, and both evaluations equal t^2.
- Generator-fallback control b=1,v=d=0,e=t gives h=t; at zero x and z fail as monogenic choices while x+z has q=1, u=1. The gate fails since u=(1)^2+(1+t)t=1+t+t^2 and h'q=1. This explicitly exercises the third row.
These are written exact algebra and derivative controls, not executed scientific computations.

## Open threads

Same-coordinator written associativity, gluing, local monogenicity, Jacobian criterion, genus and matched controls. No new Rust execution, independent reviewer, actual target tuple, full integer Weil polynomial, aggregate CI or frozen change. Prior hosted three-test receipt remains intact. Exact model build, thinking level, provider session ID and worker cap unknown, no delegate/effort controls exposed, peak one coordinator. Next add a separate pinned Rust local gate checker (not alter the frozen Frobenius instrument), reproduce the four local controls and then bind it and the existing Frobenius checker to a certified geometric tuple; do not infer a target from a passing mod-2 test. General realization and coprime incidence <131 open; standing unchanged. Keep draft.

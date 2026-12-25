# Normalized theta axis properness and ramified smoothness certificate

Lead LFD-ECC2K130-JACOBIAN; 2026-12-12 UTC. Conditional written geometry, not a target construction or Jacobian verdict. Preflight: live #523 open draft head 9e55a6d42dbbe0d08bb8fdd0b295b1ddf370262d; ownership claim 38dbc34d47ed8d548322fbc7731da5087c2212f1. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; #165/#168/#173 merged, #474/#436 closed and exact-lead open search only #523. Read root AGENTS (16dce767a08cc83c1157f1f9f2465051ba118615), goal_brief and ACTIVE; scoped docs/session-logs AGENTS paths 404. Workspace/knowledge exact lead search returned recovery pointer only; dedicated research-KB/atlas interface not exposed. Sources: 2026-12-11-jacobian-universal-ordinary-torsion-theta.md, 2026-12-04-jacobian-target-odd-frame.md (7e3127d939f481f688cab42c81c596bedef26347), 2026-12-12-jacobian-symmetric-axis-quotient.md (4e89bc4c7d8243a301076240fc93d26d6672ac53).

## Properness is forced, not an additional geometric existence obligation

Let (B,L) be an ordinary ppav with its normalized symmetric theta divisor Theta, which by the inherited scheme-theoretic torsion theorem omits 0 and contains every nonzero geometric etale 2-torsion point. Let i:E->B be any homomorphism with i^*L = O_E(dT), d>0 odd, T the nonzero geometric 2-torsion point of ordinary E. This applies conditionally to the accepted first axis of the archived odd frame. Since i(O)=0 and s(0) != 0, i^*s is nonzero, and its divisor D avoids O. No separate search for a proper axis is necessary once the normalization is certified. A zero restriction is an inconsistent representation under these assumptions, not a possible outcome of an otherwise valid normalized target axis. This deduction uses the existing universal torsion theorem, not an independent reproduction of its theta-group basis argument.

By the preceding symmetric-axis theorem, D=T+x^*A with deg A=n=(d-1)/2, and A avoids infinity. In homogeneous coordinates F(X,Z), F(1,0) != 0. Consequently after scaling there is a unique monic affine polynomial f(X)=F(X,1) of degree exactly n. No leading-degree drop is compatible with the normalized origin. This does not compute its coefficients or establish a nonfixed simple root. Normalization is essential: O(3T) also admits the abstract divisor T+2O, but that divisor cannot be the restriction of an origin-omitting theta via a group homomorphism. For a translated axis or non-normalized theta the properness inference need not hold.

## Exact ramified smoothness equivalence

The point P=i(T) is nonzero: if i(T)=0, functoriality of the group-scheme Weil pairing for i^*lambda would force its character on T against E[2] to be trivial, whereas the odd d pairing on E[2] is perfect. Hence P is on Theta. If P is smooth, the inherited normalized torsion normal formula says its conormal is proportional to d(e_L(P,-)). Pulling back by i gives the differential of the character e_(i^*L)(T,-)=e_E(T,-)^d=e_E(T,-) on E[2]^0. The differential is nonzero: on mu_2 the nontrivial character is 1+z, with differential dz. The connected 2-torsion has full elliptic tangent space by ordinarity. Thus the restricted zero at T is simple whenever P is smooth. Conversely a simple restricted zero forces nonzero ambient first jet by the chain rule. From the ramification identity mult_T D=1+2 ord_0 f:

    P smooth on Theta  iff  f(0) != 0;
    P singular on Theta iff  f(0) = 0.

The latter forces mult_T D >=3; it does not measure ambient multiplicity or assert any rational Gauss normal. This is an exact consistency check on actual section data, not a Jacobian discriminator.

## Matched actual ordinary product controls (written)

Take E:y^2+xy=x^3+1, product ppav B=E x E with normalized product theta (T x E) union (E x T), and let F_E and V_E be Frobenius and Verschiebung. Both have degree 2; F_E is purely inseparable, V_E is separable with kernel {O,T}, and F_E(T)=T. Consider two homomorphisms i_F=(id,F_E), i_V=(id,V_E). Both pull back the product bundle to O(3T) by the inherited functorial elliptic bundle formula. Both avoid theta at origin.

- i_F(T)=(T,T) is a singular crossing; divisor D_F=T+2T=3T, polynomial f_F=X (monic, constant zero).
- i_V(T)=(T,O) is smooth. The V_E fiber over T consists of two distinct nonfixed points Q and -Q (since V_E(-Q)=T and neither O nor T maps to T). D_V=T+Q+(-Q), f_V=X-x(Q), x(Q)!=0. The constant is nonzero. Both controls have the same d=3, ordinary source and product polarization, and preserve the line-bundle class. No target realization is asserted. The abstract T+2O negative has polynomial F=Z, fails origin normalization and demonstrates why the exact degree gate matters.

Checks: written divisor, chain-rule, group-scheme pairing functoriality, degree parity, matched Frobenius/Verschiebung product controls. No new Rust, random seeds, timing, target dispatch, accepted K0/Z/Theta, independent reviewer or aggregate CI pass. Model GPT-6.2; exact build, effort, provider session and worker cap not exposed; peak one coordinator, no delegated workers or effort override. This run does not change the frozen direct/PLU arms or admission/replay conditions.

## Open threads

Bind the identity-specific accepted K0/Z/Theta and certify the origin normalization from actual section data. Then the actual proper restriction is guaranteed; extract its exact-degree monic form and check the ramified smoothness equivalence as a consistency test. Actual nonfixed simple-zero existence, rational Gauss normal, second-jet evaluation and independent scientific review remain open. No conclusion about the general genus-130 Jacobian realization or standing. Keep draft; no merge requested.

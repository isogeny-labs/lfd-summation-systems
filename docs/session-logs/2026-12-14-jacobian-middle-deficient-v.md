# Middle scroll: exact deficient-V count and completed aggregate reduction

LFD-ECC2K130-JACOBIAN. Written conditional theorem, no target construction or general obstruction.

## Custody and scope
Live #523 draft, prior head 4ff17a58ef279e573058761059c1a64e901ddd72, ACTIVE claim 5b54ccf7b4d3a31e73b137956bec90dac10fe1d4, base c480975d7b83d30c0636dcdfb4b0f159aafed122. #165/#168/#173 merged; stale same-lead flags #474/#436/#463 map to merged PRs. Workspace #432 prior head 3cf5ae682adef3d4e9165bace53af0181f3bdad9, claim ba6b0612f3a98cc6c6309fd6a2094c5c66b00e85. Research AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, scoped docs/session-logs AGENTS 404; workspace root AGENTS f424667ae419767404f759858daeb9c525eabc59. Canonical branch blob 1359dfcac0c874d3c8170d26852f28a1e70d2ad5. Read live main and branch checkpoint, prior aggregate proof 27d09644445d6c0d28651dc0ffece8524a2ce455, infinity proof 8926467562cf4d9e5d1554536f59cbdc18dbb1cc, middle character proof 3bfc0b6f52912f793744c94d91d55b0428af4628. Live knowledge and research-kb README read; workspace docs/lead-atlas.md 404; no dedicated KB/atlas interface or comprehensive novelty claim. Isolated connected branches; no frozen edits.

## 1. Exact conditional count even though H=4
Use n=65,m=67,r=63,s=69,k=4; fixed monic irreducible P of degree 131 and the inherited normalized determinant and finite inert gates. In delta=0,v=0, B is monic of degree 65 and deg V<=62. For a fixed coprime B,V all second columns are W=W_base+U(z) z^4 h(1/z) in the reversed infinity coordinates, deg h<=4. Write U=e1+z(u,v1)^T+O(z^2); W_base=lambda0 e1+z(d,e)^T+O(z^2); det[U,W_base]=z+O(z^2) implies e+lambda0*v1=1. Let a=h4,b=h3. Then W0=lambda e1 where lambda=lambda0+a, and W1=(d+b+a*u,e+a*v1)^T. The trace-one condition holds automatically. In the inherited first-jet criterion M0 M1(I+M0)!=0, the kernel is spanned by (lambda,1)^T and M0 sends (x,y) to (x+lambda*y)e1. Thus the smooth wild bit equals
    lambda*u + d+b+a*u + lambda*(lambda*v1+e+a*v1)
    = d+b+lambda0*u+lambda
    = d+lambda0*(u+1)+a+b.
Passing requires a+b=1+d+lambda0*(u+1).

Set L=t^4+t. The inherited finite-place gate is empty if V is not coprime to L; otherwise precisely N(V) residues h mod L survive (N=3 if P/V^2=1 at q=t^2+t+1, else 1). For every residue rho of degree<4 the two lifts are rho+cL, c in F2. Since a=c and b=rho3, the displayed bit toggles with c: exactly one lift survives, for every rho. Hence precisely N(V) passing second columns per fixed first column. This is a special conditional count, not surjectivity of the joint CRT/top-bit map; the full-degree V case still needs its character correction.

## 2. Complete middle aggregate identity (not numerical evaluation)
Use W_j=sum over monic V of degree j coprime to L of N(V)*phi(V)/2^j, with phi(1)=1, as in the aggregate note. For each such V, the number of monic B of degree 65 coprime to V is 2^(65-j)*phi(V), including V=1. Thus the missing contribution is 2^65 sum_{j=0}^{62} W_j. Combining the other strata exactly as in the preceding middle character note gives
    T_middle(P) = 2^65 (sum_{j=0}^{63} W_j + 2 W_62)
                  + 4 sum_{deg V=63, gcd(V,L)=1} sigma(V) K_V(P).
Here V is monic, sigma=-1 for N=3 and +1 otherwise. The first term is a rational generating-function coefficient already supplied by the aggregate note. The signed sum is retained without independence or cancellation assumptions. The delta=1,v=0 stratum contributes zero. This completes the conditional count reduction across the middle scroll, not evaluation of the correction or a count of distinct curves.

## 3. Written matched controls
At the local jet level U=e1, W_base=z e2, the determinant is z and the gate is a+b=1. For rho=0, lifts 0,L have bits (0,0),(1,0); only L passes. For rho=t^3, lifts t^3,t^3+L have bits (0,1),(1,1); only t^3 passes. For a translated jet U=(1+z)e1+z e2, W_base=e1+z e1 (mod z^2), determinant z and lambda0=u=d=1, e=0, the gate is a+b=0; the same residue pairs give the opposite winning lift. These are matched local linear-algebra controls, not global polynomial tables or assertions that either rho passes the finite gate for a target. Direct evaluation of M0 M1(I+M0) in each pair confirms the toggles. No scientific computation, random experiment or independent reviewer.

## Open threads
Next qualify the deficient-V identity with pinned Rust direct small-box enumeration against the new formula, then bound/evaluate the signed character correction or resolve balanced H=0,1. Higher-degree profiles, finite branch smoothness, mod-2 Frobenius, full integer Weil polynomial, independent geometric review and general realization remain open. No new target dispatch or aggregate CI acceptance. GPT-6.2, exact build/effort/session and worker cap unknown, no exposed delegation or effort override; peak one coordinator. Keep draft.

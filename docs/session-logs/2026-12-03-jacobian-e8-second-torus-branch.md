# LFD-ECC2K130-JACOBIAN — second torus branch and reduced intersection

2026-12-03. Written certificate for the explicit E8 negative control only, conditional on the theta descent in 8aafc3e6b2af8ca05c4a658155ca64ef328181f7 and the first-component proof in 2144fd6b04ab90f61c5b53f9018d16e104a11a84. No target evaluation.

## Preflight
Live main default, base d47a95e54850b5c2c04ee7b7427d73faf231fd30 at initial #378 read; AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs and session-logs AGENTS returned 404. Main canonical blob 58ac42ab1eadd052da8b4ea000256764352b553d; branch canonical 06a3e1df7f33f367af3733538fe7b2c5401273cb. Prior chart 8a531945005138528803ff811247a21d7fc922e9 and first-component note d38030f329c628f9cc4e8c2fbfd7b0c30b4216c9 read. #165/#168/#173 merged, latest same-lead #378 open draft at 8fdeba5b0ca238f2226d31ba1e7aa3370989022f; ACTIVE bounded writer released, claimed by 8d6daa0944fe1df719754118cf878001f17f6b78. Workspace #330 open draft at 6cf10b2aba3c39b2fc6939a4400baca87394bdfa. Research-KB backup README d49407ff63d4738f83831757ce5f9ffc255be1a6 accessible; live catalog/atlas interface unavailable. Choose exact reducedness of the remaining branch before rank evaluation. No paid compute, randomness or timing.

## 1. Eliminate the second branch on the covering torus
Over k=algebraic closure of F2 use the pair variables u_i=x_(2i-1), v_i=x_(2i), i=1..4, and the same code C, lattice L and R=k[L]. The prior intersection ideal is (F,z S) with F=A+S, S=x1 B and z=x1^2-1. In the full ordinary Laurent torus (which is finite faithfully flat over R), the second branch (F,S) becomes (A,B) since x1 is a unit. For i=2,3,4 put r_i=u_i v_i, s_i=u_i/v_i, and V=v_2 v_3 v_4. For a triple t define
  a(t)=1+sum_{i<j} t_i t_j,    c(t)=sum_i t_i + product_i t_i.
Write a=a(r), c=c(r), b=a(s), d=c(s). The archived parity rule gives exactly
  A=a+x2 V b,     B=x2 c+V d.
Indeed equal first pair 00 requires an even number of remaining equal 11 pairs, equal first pair 11 an odd number; opposite pairs choose an even or odd number of remaining u_i respectively. Thus the eliminated equation is ac+V^2 bd=0. On b nonzero, x2=a/(V b), and since x2 is invertible this also requires a nonzero. This is an isomorphism of coordinate rings on that open, not just a point-set projection.

Divide the resultant by the unit product r_i. With f(t)=a(t)a(t^-1), use c(t)=product(t_i) a(t^-1) and V^2=product(r_i)/product(s_i). The eliminated Laurent polynomial is
  D=f(r)+f(s).
Expanding in characteristic 2 gives f(t)=sum_{i<j}(t_i+t_i^-1)(t_j+t_j^-1); four constant terms cancel, and each remaining exponent occurs once.

## 2. Squarefreeness of D in the six independent ordinary torus coordinates
Let R_j=r_j+r_j^-1, S_j=s_j+s_j^-1 (capital S_j here is unrelated to x1 B). Use U=u2, W=v2 and set P=R_3+R_4, Q=S_3+S_4, K=R_3 R_4+S_3 S_4. Then
  U D = (W P+W^-1 Q) U^2 + K U + (W^-1 P+W Q).
The coefficient K is nonzero, since the monomial u3 v3 u4 v4 occurs in the R product and not in the S product. Over the fraction field of the other five variables the derivative in U is K, a nonzero constant. Thus there are no repeated nonconstant factors in U.

No repeated coefficient-content factor is hidden by passing to that fraction field: in k[u3^±1,v3^±1,u4^±1,v4^±1], P and Q are coprime. Indeed P=(r3+r4)(1+(r3 r4)^-1), and Q has the same factorization in s. The four binomials, up to Laurent units, have primitive exponent differences (1,1,-1,-1), (1,1,1,1), (1,-1,-1,1), (1,-1,1,-1), which are pairwise nonproportional. A primitive binomial 1+x^m is prime in a Laurent torus by extending m to an integral basis. Any common irreducible divisor of K and W P+W^-1 Q in the five-variable Laurent ring must come from a factor of K in the four-variable ring (prime factors stay prime after adjoining W and W^-1), hence divide both P and Q by coefficient comparison. Impossible. Therefore U D is primitive in U and squarefree over the fraction field, hence D is squarefree in the full six-variable Laurent UFD by Gauss's lemma. This proves the second-branch open b!=0 reduced, including all its nonempty components. No claim that D is irreducible.

## 3. The excluded denominator locus contributes no component
The map from the six-variable torus to independent r_i,s_i is finite surjective, induced by three determinant-minus-two lattice inclusions. Thus dimensions of inverse images of closed loci are preserved (even though the map is inseparable). On b=0, A=0 forces a=0. In the independent r,s torus these two nonzero nonunit equations cut dimension four. Also a(t),c(t) have no common irreducible factor: their sum is product_i(1+t_i), while specializing t_i=1 in a gives the nonzero polynomial (1+t_j)(1+t_k). Hence simultaneous a=c=0 has dimension at most one in the three-variable torus, as does b=d=0. It follows that a=b=c=d=0 has dimension at most two in the six-variable base.

On a=b=0 but (c,d) not both zero the equation x2 c+V d=0 has at most one solution in the one-dimensional invertible x2 fiber; over a=b=c=d=0 its fiber dimension is at most one. Consequently the excluded b=0 part of V(A,B) has dimension at most max(4,2+1)=4 in the seven-variable torus x2,u2,v2,u3,v3,u4,v4. Every component of the ideal generated by A,B has dimension at least five by the height theorem. Thus none is supported on b=0. On b!=0 the nonzero eliminated D gives dimension at most five. If nonempty, all components have dimension five. The ideal (A,B) is therefore a height-two complete intersection in a regular Laurent ring, with no embedded associated primes. Generic reducedness on b!=0 implies reducedness everywhere. If the locus were empty the reducedness assertion is vacuous. In fact it is nonempty: at all variables equal to 1 the four polynomials vanish. The free x1 Laurent coordinate does not change reducedness.

By faithful flatness R/(F,S) embeds into the reduced covering ring quotient just proved; hence R/(F,S) is reduced. Moreover no second-branch component can lie in z=0: the full covering second branch is a product with the free x1 torus, and a finite faithfully flat cover takes components onto components. In characteristic 2 z=(x1+1)^2 upstairs but this has no effect on that generic separation.

## 4. Whole intersection reduced on the open quotient chart
The first branch (F,z) is prime, and S is not in that prime, by the preceding archived proof. The second branch (F,S) is reduced, and z lies in none of its minimal primes by section 3. Thus both branches are generically reduced in (F,zS): at each first-branch generic point S is a unit and at each second-branch generic point z is a unit. All minimal primes have height two; in the regular Laurent ring R, (F,zS) is a complete intersection and has no embedded primes. Consequently the whole torus intersection is reduced. Its finite etale AS pullback and etale descent to the specified open of the abelian variety are reduced. This is an open-chart certificate; components lying entirely in the omitted boundary are not covered. No global reducedness, component count, or rank conclusion follows.

Partial AS observation on the first branch: there x1^2=1, so w1^2+w1=1 splits into two distinct constant roots over k. The code has a word with first bit 1, whose etale action interchanges the two w1 values (and acts on the other coordinates). Thus the two w1 slices cannot by themselves distinguish downstairs components. The other seven AS equations, their joint splitting, the second branch splitting, and the boundary remain open.

## Controls and checks
Written coefficient expansion, primitive binomial directions, Gauss/content check, dimension and complete-intersection argument, faithful-flat/etale reducedness reviewed by the same coordinator. Matched derivative-loss mutation K=0 gives p U^2+q, which over an algebraically closed coefficient field is a square, so the K nonzero test matters. Matched denominator control: all variables 1 lies in the excluded locus, demonstrating why elimination alone misses actual points; the dimension bound, not deletion of those points, removes the component risk. Product/zero shift scope unchanged. No Rust program, numerical experiment, independent reviewer, timing, CI or new target claim.

## Next
Determine irreducible factors of D over k (squarefree does not mean irreducible), AS splitting and boundary coverage; then invariant differential transport for componentwise normal ranks. General genus-130 realization remains open.

## Run report
GPT-6.2; exact version, effort, provider session ID and worker cap not exposed, peak one coordinator, zero delegates. Written proof only, no execution claim. Reuse #378 draft and release writer after checkpoint. Independent review pending; do not promote standing.

# Modified quintic: explicit sign quotient and exact Hasse-Witt instrument

Lead LFD-ECC2K130-NONGALOIS-COVER only. Results PR #246; initial tracker #243. Predecessor #236 merged; report explicitly released writer despite stale ACTIVE. No open same-lead PR at startup. Pinned main at initial tracker 45d296b6a7befe72e084b166dfc0e486567e6753. #84,#159,#162,#176,#178,#236 verified merged. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 read; research/, lead/ and predecessor scoped AGENTS returned 404. #232/#236 reports, matched source and #219 sign replay read live. Research-KB sources.toml accessible; live lead-atlas service unavailable; workspace #260 read. No novelty claim.

## Explicit sign equation (written proof)

Put t=xy+1, h=u^3+u^2+1, C': t=u^5+u^4+u^2=u^2 h. Preserve #232 geometry and conductor budget (independent review pending). Over F2(t) the universal map has finite branch zero with transposition, jump three (different four); infinity has tame index five and even inertia. The sign quotient has reduced AS representative c+a/t+1/t^3. At infinity residue Frobenius conjugates the 5-cycle to its square, an odd permutation, hence c=1. At t=1, the polynomial factors as (u+1)(u^4+u+1), with irreducible quartic (no linear divisor or the sole irreducible quadratic divisor). Frobenius odd implies a=1. Pullback to E retains the nontrivial sign by #232 geometric monodromy. Thus

    D': z^2+z=1+t^(-1)+t^(-3).

At the double root u=0 set z'=z+u^(-3)+u^(-2). The negative part of f=1+u^(-2)h^(-1)+u^(-6)h^(-3) is u^(-6)+u^(-4)+u^(-3)+u^(-2), exactly this AS coboundary. Regular value after reduction is zero: h^(-3)=1+u^2+u^3 mod u^7, h^(-1)=1+u^2+O(u^3). The double-root fiber splits. At the 15 geometric simple sheets h=0 (divisor R), f' has pole three. At infinity z' is regular with AS value 1. Hence Y'/C' ramifies precisely at R. This global reduced presentation avoids spurious singular fibers.

Hand checks (E,C',D',Y') over extensions m=1,2,3: (4,4,1,2), (8,8,11,12), (4,7,1,5). At zero C' contributes 1+3*[3|m], D' one, Y' 2+3*[3|m]. Infinity C' contributes gcd(5,2^m-1), D' and Y' split only for even m. At t=1 sign odd for odd m, split for even m. At m=2 there are four finite t=1 points, two finite t in F4\\F2 (nonsplit), one branch and infinity. These counts are analytical, not executed.

## Integral bases: exact Hasse-Witt computation

All curves are smooth projective normalizations. Write O for infinity on E and O_C for its pullback; C' unramified there, u pole one on every sheet. On E minus O the monic u equation defines a regular finite algebra (at u=0 the base function t has simple zeros, elsewhere derivative u^4 nonzero). At O scale u by s=x/y; residue equation w^5+1 separable. Thus pushforward O_C is the direct sum of O_E(-iO)u^i, i=0,...,4. H^1 dimensions sum to 1+1+2+3+4=11.

For a quadratic AS equation with odd jump-three poles at S, the integral pushforward is O_base direct sum O_base(-2S) times the generator: at a ramified place with uniformizer v, basis 1,v^2 z has valuations 0,1 upstairs and is integral; elsewhere the generator defines an etale algebra. The opposite parity valuations prove the basis assertion.

On E, div(t)=B-5O. D' basis 1,q=t^2 z has weights 0,10, equation q^2=t^2 q+t^4+t^3+t. On C', div(h)=R-3 O_C; hence O_C(-2R)=h^2 O_C(-6 O_C). Set H=h^2 z'. Then Y' pushforward to E has basis u^i and u^i H with weights 0..4 and 6..10, respectively. Direct expansion:

    H^2=h^2 H+Q(u),
    Q=u^12+u^10+u^9+u^7+u^6+u^4+u.

Check by multiplying by u^6: Q*u^6=h^4*u^6+h+u^4*h^3+h^4*(1+u^2+u^3+u^4). Dimensions of H^1 for D',Y' are 11 and 51. Y'->D' is degree five, etale non-Galois, not a quotient of C'.

## Rational fixed-space gate (not characteristic-polynomial inference)

For O_E(-kO), H^1=F2((s))/(F2[E\\O]+s^k F2[[s]]). Basis s^-1,s^1,...,s^(k-1) for k>=1, s^-1 for k=0. The affine ring has basis 1,x^a(a>=1),x^a y(a>=0) with distinct nongap pole orders 0,2,3,4,... . Subtract leading monomials to eliminate all negative poles except one, remove the constant and truncate powers >=k. This principal-parts description follows from the affine-cover Cech sequence.

Square each s^e times integral generator, reduce u^n by u^5=t+u^4+u^2, and reduce coefficient Laurent series into the destination weight. This yields actual absolute Frobenius on H^1(O_X). Series: w=1/x, s=x/y, w(1+s)=s^2(1+w^3), x=s^-2 A, y=s^-3 A, A=(1+s)/(1+w^3), t=s^-5(A^2+s^5). Max u exponent 20, t degree <=4, minimum exponent -22, maximum retained 9. 128-bit unit series with Laurent offset 32 suffice. No random search.

Artin-Schreier exact sequence over F2 identifies dim ker(F-I on H^1(O_X)) with geometric etale H^1 Frobenius-fixed dimension (constant-field arithmetic H^1 contributes one dimension which cancels). Stable F rank is p-rank. Odd-degree five pullback for Y'->D' splits by trace mod two; relative fixed dimension is therefore fixed(Y')-fixed(D'). Conditional on prior branch-primary identities the relative polynomial is (1+T)^2 Phi3^7; fixed dimension 1 indicates a nonsplit rational-primary block, 2 split. Expected p-ranks E,C',D',Y'=1,4,6,22: C' from #236, D' and Y' from Deuring-Shafarevich with 5 and 15 branch points. No extension type assumed; discrepancy is a failed gate.

## Validation and next action

New dependency-free Rust source, two deterministic tests (integral equations/series; exact four matrices and stable/fixed ranks). Local rustc absent; git ls-remote failed DNS. Source uncompiled/unexecuted in this environment; independent review pending. Pinned Rust 1.90.0 CI step proposed, 90s test cap, warnings and overflow checks enabled. No paid compute. GPT-6.2 exact serving build, effort and concurrency cap not exposed; no delegation interface found, peak one coordinator. Written proof not kernel certified. Recover exact source-bound CI receipt and independently review integral bases; classify extension only on success. Separate primitive-positive geometric search remains open. Preserve #84/#159 and prior negative controls. Full S131 existence, Weil data, target action, evaluatable transfer, relation yield and complete cost remain unmeasured. Bounded writer released after publication.

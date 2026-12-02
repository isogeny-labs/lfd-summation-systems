# S5 sign quotient equation and normalized fiber replay
Lead LFD-ECC2K130-NONGALOIS-COVER. PR #219. Fixed source main d3ed32d51dcc5b6a9574eef87aef41e4920585ad; predecessor #214 merged and explicitly released its bounded writer. #211 stale ACTIVE ownership record superseded. Preserve #84/#159 and #176. Written proof and hand controls; compiled receipt and independent review pending. No target curve, map, or speedup claim.

## New exact sign equation

Put t=xy+1 on the frozen E/F2. For the universal separable degree-five map P1_u -> P1_t, t=u^5+u^2, geometric monodromy S5 follows from prime-degree transitivity and the transposition inertia at t=0 (as in #214). Arithmetic monodromy is also S5. The only branch points are t=0 and infinity; the latter is totally tamely ramified of index five, with even inertia. At zero the quadratic component has different four and jump three. The sign quotient is therefore AS over F2(t), ramified only at zero with exact jump three. Reduction by partial fractions over the perfect field gives unique polar terms t^-3+a*t^-1 and constant c, with a,c in F2. At infinity the sign is odd: residue Frobenius conjugates tame inertia's 5-cycle to its square, and every such conjugator has the sign of multiplication by two on Z/5 (a four-cycle). Thus c=1. At t=1 the quintic u^5+u^2+1 is irreducible over F2: no roots in F2 or F4, and a reducible quintic would have a factor of degree <=2. Its Frobenius is even, so 1+a+c=0, hence a=0.

Pull back via t=xy+1. Since #214 proves the pulled-back geometric group is S5, the sign character remains nontrivial. The actual sign quotient is
    D: z^2+z=1+(xy+1)^(-3).
This realizes the correct jump-three branch at the five simple zeros of t, and no other ramification. In particular, this identifies D as an explicit curve rather than only a ramification profile. Standard AS normal form: see #176 references and Booher-Cais arXiv:1807.10313.

## Exact normalized Y fibers

Y is the degree-two base change of C by D, normalized. For a rational base point over F_(2^m) with t nonzero finite, let k count the distinct roots of u^5+u^2=t. D splits iff Tr(1+t^-3)=0. Then Y has 2k rational lifts, otherwise zero. At infinity t has pole five, the scaled quintic roots are fifth roots of unity; C contributes gcd(5,2^m-1). D splits exactly when m even; Y contributes twice that C count then, zero otherwise.

At a branch t=0, local geometric inertia I=(12) acts on pairs (letter,sign bit) for Y. The simple sheets give three I-orbits; the ramified two-letter orbit in C gives two I-orbits in Y. Residual Frobenius on the three simple roots of u^3=1 has sign odd for m odd and even for m even. It acts on the two latter orbits by that sign (the transposition factor in a lift cancels its own sign action). Thus D contributes one, C contributes 2 or 4, Y contributes 1 or 5 for m odd or even respectively. This corrects the tempting but invalid rule of multiplying the branch C fiber by the branch D fiber; normalization matters.

Hand controls (E,C,D,Y):
m=1: (4,3,5,1)
m=2: (8,5,15,7)
m=3: (4,3,5,1).
At m=2 all nonzero t have t^3=1; the six finite nonbranch E points contribute twelve D points; the branch and infinity contribute one and two. At odd m=1,3 E has only its four rational points, so the same fiber calculation applies. These are hand-derived counts, not executed scientific tests.

## Bounded replay

Unchanged #214 controls.rs blob 3cd13faa0ec2270863981a1b6df5b8b764fa6e31 is frozen and must execute first. New controls.rs derives finite-field routines from that source, independently checks sign using squarefree factor counts via gcd(u^(q^j)-u,p), j=1..5 over all nonzero t for m=1..8 (502 cases), then enumerates E,C,D,Y normalized counts for m=1..11. Newton identities recover L coefficients through degree 11, enough for p-rank of genus-11 C,D but not full L_Y of genus 51. Verify p-rank(D)=6 and the truncated modulo-two identity
    L_Y L_E^2 b_B = L_D L_C^2 b_BC
with B degrees [1,4] and B_C [1,2,4,4,4]. Deuring-Shafarevich predicts p-rank(Y)=2*p-rank(C)+14; relative W dimension 2*p-rank(C)+8 and rank N=p-rank(C)-1. These are predicted from the geometry, not independent measured Y p-rank.

A bounded step in existing CI pins Rust 1.90.0, verifies the frozen source Git blob, prints both file hashes and exact outputs, and uses timeouts. No separate benchmark or paid resource launch. CI execution is pending at publication; do not treat a PR merge or general predecessor CI as a receipt for these exact controls. No independent reviewer available. Local command -v rustc returned nothing, git ls-remote failed DNS, curl static.rust-lang.org failed code 6. No local scientific computation executed. Model GPT-6.2; effort/build and concurrency cap not exposed; peak one coordinator.

## Next
Obtain the exact CI step receipt for both source hashes and exit statuses. If p-rank and mod-2 spectrum known, determine whether a primitive degree-five analogue is even present, and then distinguish split vs nonsplit Frobenius using actual equivariant 2-torsion (not just characteristic polynomial). Keep all target Weil, map-degree, target-action, relation-yield and total-cost obligations open. No reopening prior closures. No generalization of the quintic control to S131 asserted.

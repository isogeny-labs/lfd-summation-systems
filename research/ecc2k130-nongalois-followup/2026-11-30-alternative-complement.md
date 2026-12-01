# Genus-131 alternative elliptic complements: a point-count and cover obstruction

Status: written deduction with exact arithmetic cross-check; independent mathematical review and Rust compilation outstanding. No new curve, map, relation, cost improvement, or scientific trial. This is a distinct continuation of PR #84, not a reopening of its degree-131 affine closure.

## Source and boundary

Default-branch checkpoint 414763b2fd7400dc5138dc55823f0aaec699a625; PR #84 merged as 336b22e2562c4064d8f78c0d7dd7018fba6cf24c. Its SCREEN.md blob is 959d2d1d589c102028fa32c2ca01dcb3fece5328. The round-2 cover-of-E report (blob 7471fd576617a0dc7ad7e170c10bad5a779f4277) assumes J(C) ~ E x A; its alternative elliptic complement is not the subject of that proof. The extension-and-factor-routes report (blob bd0406fb1d5732c62c552ab7fbbf08a0bfe7c7cc) lists the no-map-to-E route as open. The Nov 28 session log is accessible; dated Nov 29 and 30 session-log paths returned 404. Current default-branch ACTIVE.md and open PR search were checked. Dedicated draft PR #159 tracks the work. KB/lead-atlas and Conductor services not exposed in this environment; no novelty claim or experiment admission inferred. No paid work.

## Claim

Suppose C/F2 is a smooth projective geometrically connected genus-131 curve and J(C) contains the simple dimension-130 factor A of Res(E), with E of trace -1 and restriction degree 131. If C has no nonconstant F2-map to E, then:

1. Its remaining elliptic factor B has trace t in {0, 1, 2}. The t=-2 class is impossible, and t=-1 would imply a map to E.
2. Every nonconstant F2-map to an elliptic curve has degree at least 14149. In particular, no such map can be geometrically Galois.

This does not establish existence of any of the remaining classes. It is not a statement about maps over extension fields, genus >131, arbitrary correspondences, or general Jacobian realization of A alone.

## Proof

By Poincare reducibility J(C) is isogenous over F2 to A x B for an elliptic B. The predecessor identifies A as simple. Hasse gives t in {-2,-1,0,1,2}. A quotient onto B induces a nonconstant map from C to B: a rational degree-one divisor class exists over a finite field (Lang's theorem for Pic^1 and vanishing Brauer group), and the Abel-Jacobi image generates J(C). For t=-1 compose with an F2-isogeny B -> E; thus t=-1 is incompatible with the no-map assumption. Since Hom(A,E')=0 for any elliptic E' and nonzero morphisms between elliptic curves are isogenies, every elliptic target is in B's isogeny class.

Define S_0(T)=2, S_1(T)=T, S_k(T)=T S_(k-1)(T)-2 S_(k-2)(T). This is the kth power sum of the roots of x^2-Tx+2. The characteristic polynomial of Res(E) is x^262-S_131(-1)x^131+2^131. Its real Weil polynomial is S_131(T)-S_131(-1), since x^k S_k(x+2/x)=x^(2k)+2^k. Removing the real factor T+1 gives

    h_A(T) = (S_131(T)-S_131(-1))/(T+1).

For k=1,2 the trace on the restriction is zero, hence the trace on A is -S_k(-1). The forced counts on C are N1=2-t and N2=6-t^2. Its number of closed degree-two places is (N2-N1)/2. For t=-2 this is -1, impossible. For t=0,1,2 the respective (N1,N2,a2) are (2,6,2),(1,5,2),(0,2,1); passing this necessary check does not give a curve.

For any elliptic quotient take its optimal factor f:C -> B0 (connected kernel on Jacobians), of degree n, followed by an isogeny B0 -> B. The standard polarization gluing argument used in the earlier cover review gives the common finite subgroup scheme between the elliptic subvariety and its complementary A-isotypic subvariety as B0[n]. The endomorphism F+V acts as t on B0 and satisfies h_A(F+V)=0 on the complementary variety (faithfulness on a rational Tate module). It therefore kills the common subgroup by multiplication by h_A(t). The exponent of B0[n] as a group scheme is n, so n divides h_A(t). This is also the usual real-Weil resultant degree constraint (Howe and Lauter, New methods for bounding the number of points on curves over finite fields, 2012, https://arxiv.org/abs/1202.6308; overview https://arxiv.org/abs/2110.04221). The argument uses the principal polarization of J(C), not principal polarizability of the A factor.

Exact integer arithmetic gives S_131(-1)=-22283658519494248867 and:

| t | h_A(t) | abs(h_A(t)) gcd 14148! |
|---|---:|---:|
| 0 | 22283658519494248867 | 1 |
| 1 | 22283658519494248867 | 1 |
| 2 | -17167772591781319199 | 1 |

Consequently n is odd and cannot have a prime divisor <=14148. Since n=1 would identify a genus-131 curve with an elliptic curve, n>=14149. The degree of any subsequent elliptic isogeny is positive, so the same lower bound applies to any nonconstant elliptic map.

If an original map were geometrically Galois then its optimal factor would be geometrically Galois as well: the extension of geometric function fields remains Galois over each intermediate field. The optimal factor has odd degree, hence tame inertia in characteristic 2. Riemann-Hurwitz gives different degree 260, so there is some geometric ramification. A single branch point with nontrivial inertia order e (odd, >=3) contributes n(1-1/e)>=2n/3 to the different. Thus n<=390, contradicting n>=14149. This proves the claimed exclusion without a monodromy classification and does not use the earlier affine argument.

## Arithmetic replay and controls

Two independent arithmetic formulations were evaluated: Python arbitrary-precision scalar recurrence and JavaScript BigInt exponentiation of the companion matrix [[t,-2],[1,0]], whose kth trace is S_k(t). Both agree on the three surviving h_A values. Factorial residues modulo the absolute h_A values are respectively 4539959131542898236, 4539959131542898236, 13777985963460660637. Each gcd is 1. This verifies the lower bound without assuming any factorization or primality certificate. The matched original E-complement control has gcd(131*263*146505763881528721,390!)=34453, so this argument does not exclude that case. The small restriction-degree-3, t=0 control has h_A(0)=-5, with gcd against 390! equal to 5. These controls prevent applying the large-degree obstruction indiscriminately. No statistical experiment or random seed is involved.

The following standalone Rust replay is supplied for subsequent compilation. rustc/cargo are not available in the present environment; it has not been compiled or executed.

```rust
fn trace(t: i128, k: usize) -> i128 {
    if k == 0 { return 2; }
    let (mut a, mut b) = (2, t);
    for _ in 1..k { (a,b) = (b,t*b-2*a); }
    b
}
fn gcd(mut a: i128, mut b: i128) -> i128 {
    while b != 0 { (a,b) = (b,a%b); }
    a.abs()
}
fn factorial_residue(m: i128, k: i128) -> i128 {
    (2..=k).fold(1, |a,i| (a*i)%m)
}
fn main() {
    let s = trace(-1,131);
    assert_eq!(s,-22283658519494248867);
    assert_eq!((6-(-2i128).pow(2)-(2-(-2)))/2,-1);
    for (t,want,residue) in [
        (0,22283658519494248867,4539959131542898236),
        (1,22283658519494248867,4539959131542898236),
        (2,-17167772591781319199,13777985963460660637),
    ] {
        let numerator=trace(t,131)-s;
        assert_eq!(numerator%(t+1),0);
        let h=numerator/(t+1);
        assert_eq!(h,want);
        let r=factorial_residue(h.abs(),14148);
        assert_eq!(r,residue);
        assert_eq!(gcd(h.abs(),r),1);
        println!("{t} {h} {r}");
    }
    let m=131*263*146505763881528721i128;
    assert_eq!(gcd(m,factorial_residue(m,390)),34453);
    let small=(trace(0,3)-trace(-1,3)).abs();
    assert_eq!(gcd(small,factorial_residue(small,390)),5);
}
```

## Next exact action

Review the optimal quotient and group-scheme exponent argument independently, and compile the above arithmetic replay under the existing authorized toolchain. Then decide whether to pursue a finite obstruction for the t=0,1,2 non-Galois residual classes. Do not repeat the affine closure or general A-alone Jacobian task. The original A_131/S_131 monodromy cases (t=-1), higher-genus no-elliptic-factor cases, and non-Galois large-degree maps are untouched. No map has been exhibited, so map evaluation, target action, relation yield and complete transfer cost remain unmeasured and cannot be inferred. Workspace result-index publication is pending review; this is an unmerged draft proof, not a landed result.

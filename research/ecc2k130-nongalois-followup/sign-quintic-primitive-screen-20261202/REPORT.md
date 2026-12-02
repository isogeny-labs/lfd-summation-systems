# Distinct matched quintic primitive-spectrum qualification

Lead LFD-ECC2K130-NONGALOIS-COVER only. PR #232. Main pinned 54f134ed211ad59431bfc5a341930072bb22b4e5; predecessors #84,#159,#176,#178,#186,#191,#206,#214,#219,#224 verified merged, no open same-lead PR, #224 writer handed off. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; complete pinned tree lists no additional AGENTS. Latest session and #224 checkpoint, #176 report/checkpoint and #214 report read. Research-KB repository and sources.toml blob c35589d6b4295774af0b2ff3b7eae32c135da9c1 accessible; live search/lead-atlas service not exposed, crypto-autoresearcher/contents/lead-atlas 404. Workspace PR #260 read live. Preserve all existing closures and fixtures.

## Recovered successful corrected replay

The actual corrected scientific workflow is [run 46810827197](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46810827197), not the separate CodeQL run 46810821408. On 2026-12-02 UTC all three ci jobs concluded success. Python self-tests job 143220444388 step 11 succeeded. Logs show original and corrected SHA256 values, two tests each passed, eleven normalized count rows. See ci-receipt.txt. No inference that the full Y Weil polynomial was computed: the corrected test counts only through extension degree 11 and Y has genus 51. The prior p-rank(Y)=22 is a prediction from the geometric formulas, not an independent full zeta computation. The original E0631 failure is retained in #224. Existing #214 C/E relative mod-two polynomial (1+T)^3 has no Phi5. Do not redo its primitive extension experiment.

## New matched genuine non-Galois control (written proof, not independently reviewed)

Keep the exact elliptic base E/F2: y^2+xy=x^3+1 and f=xy+1. Instead of the frozen quintic u^5+u^2=f, use

    C': u^5+u^4+u^2=f.

All statements refer to smooth projective normalizations. Over an algebraic closure, the sole pole of f is O of order five. Every root has base-normalized valuation -1 at O (u^5 uniquely dominates for a negative valuation); roots are integral elsewhere. A monic linear factor would give a root in L(O)=kbar, impossible. A monic quadratic factor u^2+a*u+b has a in L(O)=kbar and b in L(2O)=span(1,x). The constant coefficient after reducing the polynomial modulo this factor is xy plus an element of kbar(x), impossible because y has degree two over kbar(x). A reducible quintic must have a factor of degree <=2. This proves geometric irreducibility. The derivative is u^4, and f is nonzero, so separable.

At each of the same five simple zeros of f, the residual polynomial is u^2(u^3+u^2+1); the cubic has three distinct nonzero roots. The repeated root defines a ramified quadratic local component since f=u^2+u^4+u^5, of valuation two in u. Its different is four from df/du=u^4, so inertia is exactly a transposition and jump three. Other finite places are unramified by separable reduction. At O set t=x/y and w=tu; the integral polynomial w^5+t*w^4+t^3*w^2+t^5*f reduces to w^5+1, separable, so O is unramified. The geometric group is transitive of prime degree, hence primitive; conjugates of the transposition form a connected graph (components would otherwise be blocks), whose edge transpositions generate S5. Arithmetic monodromy is therefore S5 too.

As before, the sign quotient D'=M/A5 and Y'=M/A4 are defined over F2 for Galois closure M; Y'/D' is etale, degree five, non-Galois (A4 is not normal in A5). Both C' and D' have genus 11 and total different 20; Y' has genus 51. No construction of D' equation or full Weil polynomial is claimed. Conductor slack is zero; the old fixture and this control have identical base, degree, branch support, inertia and genus.

## Exact distinct branch module and clean spectrum gate

The cubic u^3+u^2+1 has no roots over F2, hence is irreducible. At the rational branch its roots form a Frobenius 3-cycle; at the degree-four branch, F^4 is still a 3-cycle since gcd(4,3)=1. Thus the 15 unramified sheets have cycles 3,12 instead of the old 1,2,4,4,4. This also proves that C' and the old C are not isomorphic as covers over the fixed E. The base cycles are 1,4. By the endpoint branch-module description in #206 (review pending), the fiber-sum kernel K' has dimension 10 and

    char_K'(T)=(1+T+T^2)^5.

Indeed the fiber sum splits (three sheets), and the quotient of permutation characteristic polynomials is (1+T^3)(1+T^12)/((1+T)(1+T^4)). In particular Phi5 is absent from K'. Thus if the new relative C'/E spectrum is Phi5-positive, the corresponding Phi5-primary part in W is not contaminated by the branch quotient. This is a clean matched design for a later primitive split/nonsplit test, not evidence that its primitive component exists. The new candidate's spectrum remains unmeasured at publication.

## Hand checks and frozen proposed Rust replay

C'(F2)=4: the polynomial map on F2 is the identity, so each of the three affine base points has one root; infinity contributes one. C'(F4)=8: u^5=u^2, u^4=u, so the map is again the identity and infinity contributes one. C'(F8)=7: E has its same three affine points; two have f=1 and one f=0. The polynomial for f=1 factors as (u+1)(u^4+u+1), with irreducible quartic, so one root; for f=0 there are four distinct roots (zero and the irreducible cubic's three roots). Infinity contributes one. These are hand controls, not executed new counts.

The new controls.rs is a separate deterministic matched panel, reusing the frozen field routines. Exact point counts for both variants over m=1..11, first irreducible binary moduli, Newton identities through g=11, functional-equation parity for upper coefficients, exact GF(2)[T] division by 1+T and Phi5. The old 11 counts and old relative polynomial are asserted from the executed receipt; the new first three counts from the hand derivation. A negative result is valid: print the exact multiplicity without asserting it is positive. Each Phi5 has degree four, so the relative polynomial of degree at most ten has multiplicity at most two. Branch-module fixed dimensions and Phi5 absence are separate checks. No randomness, no timing claim. CI uses the same pinned Rust 1.90.0, warnings/overflow checks, 90-second bounded test invocation. The old source and workflow step are unchanged.

## Disposition and next action

Local rustc absent, git ls-remote failed DNS and static.rust-lang.org resolution failed. No local execution; new source uncompiled and unexecuted at publication, independent mathematical review pending. Existing repository CI is the authorized replay path. GPT-6.2, exact effort and concurrency cap unavailable, one coordinator, no delegation control, no paid compute. Recover the exact new CI job receipt, classify the new relative Phi5 multiplicity. If positive, calculate actual equivariant torsion, distinguishing branch primary part from the primitive part; if zero, retain negative and select another matched geometry. No target existence, map degree for the target, target action, relation yield or full transfer-cost measurement. Keep draft until required gates. Bounded writer released after publication; retain #84/#159 exclusions and 2(131-gD) conductor accounting.
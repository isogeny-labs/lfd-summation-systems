# LFD-ECC2K130-JACOBIAN — proper degree and connectedness control

2026-12-05 Pacific. Focused successor to merged #445; bounded written qualification on the archived dimension-two control. No genus-130 verdict, target execution, or new independent review.

## Frozen evidence and scope

Default base be3649a7533b3323cffbb8f5a8538c9503ce7fc6. #445 and #442 merged; #438, #436, #165, #168, #173 also closed/merged. Current main ACTIVE line for #445 releases writer, #436 stale active line is superseded by merged successors; open Jacobian PR searches returned none before #446. Root AGENTS fetched, docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. No Conductor requirement imported. Relevant source:
- #337 global geometry review, docs/session-logs/2026-12-02-jacobian-global-geometry-review.md, blob 35627041cd7d69128b980f7daad377563ed430a8.
- #337 Rust model execution receipt, docs/session-logs/2026-12-02-jacobian-rust-model-execution-receipt.md, blob b0895b0063dedc2a495202cc55640c93fe03a2bc.
- #445 proof docs/session-logs/2026-12-05-jacobian-cycle-degree-pullback.md, blob 7edcf1bede7dbadee804de620b07f84e0e27bee4.

Use their reviewed geometric hypotheses without claiming a fresh replay of the finite inputs. E/F2 has y²+xy=x³+1; T:E²->B is the geometric degree-nine etale isogeny (X,Y)->(X-cY,[3]Y). N is the archived nonprincipal polarization on B, T^*N=M3 external tensor M15 with degrees 3,15. Each of the three preferred divisors D is geometrically integral, belongs to |N|, and has normalization C of genus 3, one ordinary cusp and two conjugate nodes over the algebraic closure, each delta 1. N²=10. Do not equate deg T=9 with the product 45: the latter equality is special to principal quotients.

## 1. Exact geometric component/stabilizer certificate

Work over an algebraic closure. Put W=T^{-1}D scheme-theoretically. Since T is etale and D is reduced, W is reduced. The nine-element translation kernel acts transitively on geometric prime components: over the generic point of integral D the finite etale K-torsor is a finite product of separable fields, and K acts transitively on these connected components. Taking closures gives the assertion. Let n=9/h be the number of components, h the stabilizer order. Their numerical divisor classes coincide by translation invariance. Therefore n divides BOTH coordinate-axis intersection numbers 3 and 15, so n divides 3 as well as 9.

If n=3, each component has numerical class of an exterior product of degrees 1 and 5. On a product of elliptic curves a line bundle numerically equivalent to an exterior product differs by Pic^0 (the associated polarization homomorphism is determined by numerical class); Pic^0 itself is the product of the dual elliptic curves. Thus the component's actual line bundle is an exterior product of degree-one and degree-five bundles. The first factor has exactly one independent section, by elliptic Riemann–Roch. Kunneth for H^0 implies every section is decomposable. Its zero divisor contains a vertical fiber and a nonempty horizontal divisor, so is not geometrically integral. This contradicts the definition of a prime component. The n=9 branch already fails divisibility.

Hence n=1, h=9 for ALL THREE archived preferred divisors, conditional on the archived geometric-integrality and bundle certificates. This proves connectedness of the normalization pullback, not merely connectedness of the singular ample divisor. No explicit equation for the normalization map C->D is needed.

## 2. Proper degree and genus certificates

W is geometrically integral, and its proper normalization B_W is C x_B E² because the latter is etale over smooth C, is normal, and is finite birational to W. Thus B_W->C is degree nine etale.

The total coordinate projection degrees e_X and e_Y are the intersections with the corresponding fibers on the smooth surface, and hence e_X=15, e_Y=3. These are degrees of function-field extensions on the proper normalization, not affine support counts. Both are odd, so both coordinate maps are separable in characteristic two. The #445 pullback formula (valid also for nonprincipal N when actual degree and actual stabilizer are used) gives

    N.D = (3*15 + 15*3)/9 = 10.

This agrees with N² exactly. Arithmetic genus of W is 1+(2*3*15)/2=46 by adjunction on E². Riemann–Hurwitz for B_W->C gives 1+9*(3-1)=19. Thus total delta is 46-19=27. Independently, finite etale pullback preserves completed local singularity types at geometric points; each of the three delta-one singularities of D has nine preimages. This gives 27, with nine cusps and eighteen nodes, no other singularities. This is a consistency certificate for all three divisors, not a new finite-field point enumeration.

## 3. Matched negative controls / scope

- Hypothetical n=9 fails the fiber-degree divisibility test (3 not divisible by 9).
- Hypothetical n=3 passes divisibility but fails geometric integrality by the degree-one factor argument above. This distinguishes connectedness from mere numerical divisibility.
- Using product 45 as the quotient degree in the nonprincipal control gives the wrong genus 91 and, if also substituted for h, the wrong weighted degree 2. The true degree 10 agrees with self-intersection; this is a deliberate nonprincipal scope negative. Do not infer a principal Jacobian from genus or degree in this toy.
- Using distinct affine fiber points instead of full proper degree is not a valid general certificate; in this control odd degrees establish separability but do not remove boundary contributions or ramification.
- For the earlier split product quotient [3]x[5] and axis curve in #445, stabilizer 9 and 25 components are valid; the degree-one factor argument above assumes an integral effective divisor of positive degrees on BOTH axes, so does not incorrectly exclude the axis control.

No new Rust, random seeds, timing, target arithmetic, independent review or aggregate CI. All calculations here are hand derivations from immutable archived control hypotheses. Prior independent reviews are only those attached to #337, not a review of this iteration. No resource ceilings, frozen arithmetic or scientific standings changed. The live KB/atlas dedicated interfaces were not exposed; GitHub org search returned archival lead material and workspace recovery note, not a verified live atlas entry. GPT-6.2 exact build, reasoning effort, session ID and worker cap unknown; peak one coordinator, zero delegates, no control exposed.

## Next gate

Keep independent corrected-harness review and authorized paired target execution under unchanged 120s/512 MiB per invocation and 900s job cap open. This control now supplies exact expected proper degree, component number, normalization genus and delta for any explicit map/normalization instrument (one component, h=9, e=(15,3), degree 10, genus 19, delta 27). Next qualify an explicit normalization-map or scheme-level component/degree certificate against these expectations without replacing the archived #337 controls. Do not treat this nonprincipal toy as a target construction. General genus-130 Jacobian realization open.

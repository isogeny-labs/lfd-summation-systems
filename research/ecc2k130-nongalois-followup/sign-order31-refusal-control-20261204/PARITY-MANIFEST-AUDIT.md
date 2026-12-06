# Source-pinned parity manifests and free-coordinate cancellation

Lead LFD-ECC2K130-NONGALOIS-COVER only. Predecessor #447 merged 46cf768302ade79ddf704545e4c179c7b51dec3c; latest report blob 54cc2d37441fd542e0c53bf627b22cc7c3fc7ec9, checkpoint 4eee89c5efda56e9fabbab0d7b4f20008fa426ea, session 65cdef936a4317ef4c7b8974bf3304697dd8b949. #84/#159/#162/#176/#178 verified merged. At start exact open lead search empty, bounded writers released. #449 and #450 tracking drafts externally marked ready before evidence; #450 head changed and its changed-file count became zero. Neither is evidence; no writes after freeze. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, three scoped research paths 404. KB repo accessible, exact lead search empty, live KB catalog unavailable and atlas repo 404; no novelty claim.

## Normalized manifests

Pin #290 report d6c314cc54aa142d94ae8144a444b3a308f970c8 and controls 2d539d8068d6de70dd92332997337af384b111c0; #320 report 96732e6a298c389ae3d6e06f7ee40c83dee7bd47; actual_carry.rs df32250cdd61f35ebabcba9c7a8e55bdcb90f512 lines 45–73. Conditional on prior normalization, t=xy+x+y and equations over F2:
- e=y^2+xy+x^3+1;
- c=u^5+u^4+u^2+t;
- d=q^2+t^2 q+t^4+t^3+t, q=t^2 z;
- h=H^2+(u^6+u^4+1)H+u^12+u^10+u^9+u^7+u^6+u^4+u.

E:(x,y);(e); epsilon=+1. C:(x,y,u);(e,c); epsilon=-1. D:(x,y,q);(e,d); epsilon=-1. Y:(x,y,u,H);(e,c,h); epsilon=+1. These are the normalized integral affine models, not denominator-cleared singular models. Expand F2 polynomials by toggling duplicate monomials; restrict zero coordinates before product. Mask order is displayed variable/equation order. Y matches all 21 source tuples (4+6+11); D equation from #290, not an implemented builder. For selected restricted product P use D_(X,z,J)=det(I-T A_P), with D=1 for zero polynomial, D=1+T for empty product.

## Exact cancellation before graph construction

For fixed X,J, suppose coordinate v occurs in none of the selected unrestricted equations. Pair zero masks z and z xor (1<<v). Their restricted products coincide upon dropping v; its support hull has just carry state 0, so the determinants coincide including zero and constant products. Their exponents -epsilon_X*(-1)^(|J|+r) are opposite because r changes by one. The pair contributes exactly 1 as a formal-unit product; neither parity traces nor individual determinant equality to 1 is assumed. Select least-index missing coordinate for each J: fixed-point-free involution, no double-counting.

E retains J={e}; C retains {c},{e,c}; D retains {d},{e,d}; Y retains {e,h},{c,h},{e,c,h}. Other subsets omit a coordinate. Each retained J has half positive and half negative exponent masks, by toggling any coordinate.

|Model|Original|Retained|Positive retained|Negative retained|
|---|---:|---:|---:|---:|
|E|8|4|2|2|
|C|32|16|8|8|
|D|32|16|8|8|
|Y|128|48|24|24|
|Total|200|84|42|42|

Exactly 116 symbolic row descriptors (58%) cancel under this rule; positive provenance obligations fall from 100 to at most 42 before any additional specialization-dependent cancellation. The infinity factor (1-T^4)^(-1) has only linear factors mod2. Every nonlinear positive factor of Q must occur in a retained positive row. This is not a target exclusion, measured SCC dimension, runtime speedup, or credit to the frozen weighted meter. Degree-five primitive factor remains unresolved.

## Hand controls and bounded next step

For f=x+1 with free v, A=I_2 and D=1+T^2; toggling v leaves D unchanged and reverses exponent. At x=0 both partners have constant P=1, D=1+T; for f=x restricted x=0 both have P=0, D=1. Negative: f=x+v has four states with two self-loops, D=1+T^2; fixing v=0 leaves f=x, D=1+T. Pairing a dependent coordinate is unsound.

Next implement small Rust 1.90.0 matched controls: supports {0 polynomial,1,1+x,1+x+x^2,x^2+x^3,1+x+x^3}; compare dense determinant, SCC product and scaled supports b=1,2,4 (max hull 13 states). Independent toy signed counts for E:x^2+x=0,C:x^2+x+1=0,D:x=0,Y:x^3+x+1=0 at m=1..4 are 1,-1,4,-1. Euler exponents 1,-1,1,0 imply Qtoy=(1-T)^(-1)(1-T^2)(1-T^3)^(-1), parity prefix 1+T+T^3+T^4. These toy signed sets are not a geometric fiber square. Verify with exhaustive GF(2^m) counts using pinned moduli, dependent negative, zero and constant cases. Explicit deterministic seed_manifest=[]; price separate diagnostic meter, bounds, checked arithmetic and refusal before any frozen admission.

## Run report

GPT-6.2; exact build, effort, runtime session/run hash and agent cap not exposed; no delegation, peak one coordinator. Isolated connected branch; local git DNS failed, rustc/rustup/gh unavailable. Source pin and exact mask-pair proof, hand controls only, zero new executable tests. No independent review, paid or frozen computation, timing or standing upgrade. Preserve cap 20M and all seven negative keys, #84/#159/#176. Full mod4 lift, Weil match, nonabelian lift, target action, evaluatable transfer, relation yield and total cost remain open. Live KB/atlas and official index validation outstanding. Keep draft; release bounded writer upon publication.

# Uniform matching-slope minima by a seven-point difference certificate

2026-12-16 UTC; LFD-ECC2K130-JACOBIAN only. Written conditional refinement of the widest (64,68) marked-table envelope. No target construction or exclusion.

## Custody and scope

Research draft #523 predecessor aac48588012a2fa69188f9c51df13b98f5db6f0d; tracking claim 3a0d63e380f36f01fa036632e2e54ae11053dfb4. Workspace draft #432 predecessor 58062207171e553f50bda1d8f8149342ff5341d9; tracking claim fde19efb5447061e93a7d259c60bf9521c4cbb0b. Both prior markers released; #165/#168/#173 merged; open exact-lead search only #523. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, draft ACTIVE and workspace main/draft AGENTS inspected. Scoped docs, session-logs and results AGENTS returned 404. Connected KB/atlas search returned older repository records, not authoritative dedicated atlas; novelty not comprehensively established. Local git ls-remote exit 128 DNS, rustc/cargo not on PATH. Connected lead-specific branches used; no local worktree. Choose written proof of the stronger observed minima, independently of the prior executable table; archive byte custody remains pending.

Inherit [matching-slope proof](2026-12-16-jacobian-quartic-matching-slope-intersection.md) blob 4dd4bee59f75ee260892c2a907560aa5bc34a141 and [execution receipt](2026-12-16-jacobian-quartic-matching-slope-receipt.md) blob 2a5451e0d74e4f0de1c9fe6895e71eb3f226a236. Keep all determinant, residue, cubic-product and offset premises, no change to frozen experiment. The earlier 84/225 and 62/225 local minima were observed; here prove uniform lower bounds without assuming archive fidelity or independent splitting.

## 1. C: exact excluded-plane mass

Let H=F2[t]_{<5}, W=Q_j^perp, and a,b the two zero places. On W the combined slope multiplicity is m(s)=8-[s(Q_a)=0]-[s(Q_b)=0]+[s=0], with total 113. For three distinct inert quotient residues, the slopes constant on all three form a two-dimensional subspace K of W (annihilator of the span of two independent differences). The restriction to K of evaluation at Q_a or Q_b has kernel of cardinality k_a or k_b in {2,4}. Thus sum_{s in K} m(s)=33-k_a-k_b <=29. All nonconstant slopes still give cap 4/32, and their mass is exactly 80+k_a+k_b >=84 out of 225. This uses all zero-pair multiplicities, including m(0)=7. No orientation or translation assumption. A hypothetical k_a=k_b=4 gives mass 88, not needed or asserted realizable.

## 2. N: one finite field model suffices

In the normalized depressed cubic X^3+aX+c, c!=0 is noncube in the N category. The inert set I(c) of coefficient a is the complement of the image r -> r^2+c/r for r in F16*. Under r -> u r the pair (a,c) maps to (u^2 a,u^3 c); Frobenius squares both. Since F16* has order 15, the two noncube cosets are interchanged by squaring and each is transitive under cube multiplication. Hence all N inert sets are related by invertible F2-linear maps. The inherited factor L_j and arbitrary affine offset also preserve the unordered multiset of nonzero difference-intersection sizes. In particular one may check a single c and one presentation, regardless of Q_j.

Use F16=F2[z]/(z^4+z+1) and hexadecimal polynomial coordinates. The modulus has no roots in F2 and its remainder modulo z^2+z+1 is 1, so is irreducible. z has order 15 since z^3=8 and z^5=6 are not 1. Its powers 0..14 are

    1 2 4 8 3 6 c b 5 a 7 e f d 9

Take c=z=2 (noncube). The hand table of r^2+2/r for r=z^i, i=0..14, from XOR of powers 2i and 1-i modulo 15, is

    3 5 a 1 a 9 8 3 7 3 a d 9 6 9

Thus I={0,2,4,b,c,e,f}. Its 21 unordered pair XORs, in successive triangular rows, are

    2 4 b c e f
    6 9 e c d
    f 8 a b
    7 5 4
    2 3
    1

Each nonzero difference occurs once or twice; the twice-occurring differences are 2,4,b,c,e,f. Therefore t(x)=|I intersect (I+x)| equals 4 on six nonzero x, 2 on nine nonzero x, and 7 at x=0. These exact pair counts are a handwritten finite certificate; not a newly executed enumeration. Check sum_x t(x)=7+24+18=49. Invertible linear maps carry differences bijectively; translations preserve them. The crucial lower bound t(x)>=2 holds for every nonzero quotient direction, not merely selected slopes.

## 3. Restricted Parseval implies the weighted minimum

Let F(s)=sum_{y in I}(-1)^s(y), using all sixteen characters of H/<Q_j>. Parseval gives sum F^2=112. Also F(s)^2 is the Fourier transform of t, hence sum F^4=16 sum t^2=16*(49+6*16+9*4)=2896. Removing the trivial coefficient F(0)=7, the remaining fourth-power sum is 495. The fifteen coefficients are odd; any magnitude >=5 alone would exceed 495. The second-moment identity then forces exactly six magnitude-three and nine magnitude-one nontrivial coefficients. This derives the selected slope cardinality exactly, not only its lower bound.

For any nonzero quotient direction x, restricted character orthogonality gives
    sum_{s(x)=0} F(s)^2 = 8*(7+t(x)).
If h(x) is the number of magnitude-three slopes in this hyperplane, the left side is 49+7+8*h(x), hence h(x)=t(x). The number of selected magnitude-one slopes in that hyperplane is 7-t(x). Apply this for the nonzero directions x_a=Q_a mod <Q_j> and x_b=Q_b mod <Q_j> (nonzero since the monic quartics differ). Counting slope pairs with multiplicity yields exactly
    sum_{|F(s)|=1} m(s) = 72-(7-t(x_a))-(7-t(x_b))
                        = 58+t(x_a)+t(x_b) >=62.
The possible masses are 62,64,66. Every selected slope retains cap 8/32, for both affine signs. No independence of signs, offsets or splitting; only the inherited exact CRT distribution of the two unit slopes and disjoint cubic unit events. The fourth-moment argument and difference table explain why the generic seven-point Parseval argument alone was weaker.

## 4. Conditional aggregate bound

Let E_match=3960808568928/11372223290400, p_ZZC=16/4913, p_ZZN=32/4913 as in the inherited residue model. Retain the old opposing-event decrement and all other caps. Increase guaranteed matching-event mass from 72 to 84 (C) and 54 to 62 (N) per 225. The additional decrement is
    D_min = (1/3)*[(12/225)*(2/32)*p_ZZC
                  +(8/225)*(1155/63504)*p_ZZN]
          = p_ZZC/900 + 77*p_ZZN/357210 > 0.
The lower envelope uses constants independent of offsets and the same bounded degree-22 residue variables. By the inherited uniform residue-error argument,
    T34/T_low < E_match - D_min + 2^-28.
No extrapolation from the stratified synthetic population. This is a strict conditional count restriction, not a contradiction to realization.

## 5. Written checks, limitations, open threads

The C excluded plane includes zero, and a nonzero evaluation on a two-dimensional plane has kernel size two; a zero evaluation has kernel size four. For N the pair table has 6+9 nonzero differences with 6*2+9=21 unordered pairs. Its fourth-moment upper bound on nontrivial magnitudes and second-moment count agree with the preceding reported finite observations without reading those observations as proof. Negative control: an arbitrary seven-point set inside a three-dimensional hyperplane has a disjoint translate along a direction outside it, so the uniform t>=2 assertion must not be applied to arbitrary seven-sets. The quotient zero direction has t=7, so cannot substitute for a distinct quartic kernel direction. The decrement is disjoint from the previous opposing event and is positive for both category probabilities.

Same-coordinator written algebraic and hand field checks only. No Rust execution, no independent scientific reviewer, no fresh target tuple or full Weil match; raw archive custody and aggregate CI outstanding. No standing change. Next independently qualify the short difference table and rational decrement with pinned Rust or equivalent reviewer, bind prior raw ZIP/source custody, then seek a qualitatively stronger geometric condition rather than repeat closed families. Model GPT-6.2, exact served build, reasoning effort, session ID and agent cap not exposed; no delegation or effort override, peak one coordinator. No target dispatch. General genus-130 realization remains open; keep draft.

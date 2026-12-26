# Matching-slope quartic intersection via dual-space convolution

2026-12-16 UTC; LFD-ECC2K130-JACOBIAN only. New conditional written refinement of the widest (64,68) fixed-determinant marked-table model. Not a general Jacobian nonexistence result.

## Custody and scope

Research #523 predecessor 713c09913d910d82c0f3c7d99036791eef0cbd7a, ACTIVE-only claim 5967fd28226790f216593c5d63f59e89d3bd7fe8; workspace #432 predecessor 57c4c6586a0c7e4a24b0fd30cc72d554b5a6c7f8, claim 7cf5a03bd54e3c8e1e4ca1a40972d0e32645488b. #165/#168/#173 merged, exact-lead open PR search returned #523 only. Main canonical source and ACTIVE, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, current draft canonical/ACTIVE and workspace main/draft AGENTS inspected. Scoped research docs/session-logs and workspace results instructions returned 404. Research-KB and knowledge READMEs retrieved; dedicated KB/atlas unavailable, knowledge docs/lead-atlas.md and workspace .agents/skills/lead-distillery/LEADS.md returned 404. No comprehensive novelty claim. Both current bounded writer markers were released before claims. Connected isolated draft branches used, no local clone or worktree, no frozen inputs changed.

Inherit [mixed capacities](2026-12-15-jacobian-mixed-quartic-capacity.md) blob ed0d1f44de69f585a08f0c4342b7ed2fb1530c74, [local classifier](2026-12-15-jacobian-quartic-projective-classifier.md) blob d7391d5437aecc37951f9a5ec3019166e2af2f0a, [zero-cubic Walsh](2026-12-15-jacobian-zero-cubic-walsh-refinement.md) blob cef3101121bff8908394683bc300f76aed780858 and [kernel-pair theorem](2026-12-15-jacobian-quartic-kernel-pair-correlation.md) blob 71d85f9032cefcd3a975e93cb790e8c1096e033f. The latter was executed in the pinned replay and its custody certificate has been published. Choose the previously untreated matching-derivative event, not a new synthetic experiment.

## 1. Full dual distribution of the opposite-splitting bit

Fix V in the deficient stratum and exactly two zero quartic places Q_a,Q_b; let Q_j be the remaining nonzero quartic. H = {k in F2[t]: deg k < 5}, h=h0+Lk, L=t^4+t. Each reduction H -> F16 has kernel the line spanned by the corresponding monic quartic Q_i. Let ell_i(k)=Tr((B_i^4/P_i^2)*L_i*k_i) at a zero place. The two zero-place splitting bits differ by an affine bit with linear part ell=ell_a+ell_b. Conditional on fixed V, uniform units B modulo V give independent uniform nonzero ell_a in Q_a^perp and ell_b in Q_b^perp. Indeed the trace pairing is nondegenerate, B_i^4 permutes F16*, and reduction of H is onto. CRT holds also for repeated factors, as before.

For any ell in H*, the number of ordered pairs of nonzero slopes giving ell is exactly

    m(ell)=8 - [ell(Q_a)=0] - [ell(Q_b)=0] + [ell=0].

To see this, before deleting zero slopes, solve ell_a(Q_a)=0 and ell_a(Q_b)=ell(Q_b): two independent equations on a five-dimensional dual, hence eight solutions. Delete ell_a=0 when ell(Q_b)=0 and ell_b=0 when ell(Q_a)=0; add back the doubly deleted solution for ell=0. In particular every slope has at least six pairs. The sum of multiplicities is 8*32-16-16+1=225. On W=Q_j^perp, a 16-element subspace, each of the Q_a and Q_b conditions holds on eight elements because Q_a,Q_b differ from Q_j. Hence sum over W is 128-8-8+1=113; complement is 112, independently recovering the prior 112/225 opposition probability. Do not change its cap on the complement.

## 2. Exploit the previously untreated matching event, with actual offsets

For ell in W the opposition bit is constant on each Q_j-pair, and descends to an affine bit on H/<Q_j>. This quotient identifies with F16. At Q_j the normalized depressed cubic is x^3+a x+c, c=P_j/V_j^2, a=B_j^2/V_j^2+E_j/V_j. Under E -> E+V L k, the linear coefficient varies as a=a0+L_j*k_j. Thus for fixed V the inert set of quotient coordinates is a translate of a fixed set (scaled by the fixed nonzero L_j). Its translation may depend arbitrarily on B and the jet, but absolute Walsh coefficients, and the property that a slope is constant on a set, are invariant under translation. This is essential: no uniform or independent distribution of offsets is assumed.

C case: the inert set has exactly three points. Their two independent differences span a two-dimensional subspace of the four-dimensional quotient. Exactly four of its sixteen linear forms are constant on the set. For each of the other twelve matching slopes the two affine bit classes partition the three points as 1+2. At most two inert residues can satisfy opposition, giving at most four of the 32 lifts. By section 1 each such slope has at least six realizations, so a conditional unit-B mass at least 72/225 enjoys cap 4/32 rather than 6/32. This event is entirely within the old matching event.

N case: the inert set I has seven points. Write W_I(s)=sum_{x in I}(-1)^{s(x)} for linear forms on the four-dimensional quotient. Direct character orthogonality gives sum_s W_I(s)^2=16*7=112: expand the square, sum characters of x+y, and retain only x=y. At s=0 the square is 49, so the other fifteen odd integer coefficients have squares summing to 63. At most six can have magnitude >=3 (each such coefficient increases the baseline of fifteen ones by at least eight), hence at least nine have magnitude one. For any of these slopes the two affine classes partition the seven inert points as 3+4; at most four residues meet opposition, yielding a cap of 8/32 rather than 14/32. The event lies in W and has conditional mass at least 54/225 by section 1. This uses neither independence of actual splitting nor any fixed choice of jet or sign.

## 3. Strict extra aggregate decrement

Let E_pair=3961163247840/11372223290400 be the preceding exact main-law envelope. Write p_ZZC=3 z^2 c and p_ZZN=3 z^2 n, z=1/17,c=16/51,n=32/51. For all other categories and nondeficient groups retain the existing caps. Conditional on V, the events above depend only on the two zero-quartic unit residues, because the translation does not affect the selected slope properties. They are therefore independent of the zero-cubic unit matching indicators under the exact CRT unit count, not of actual cubic or quartic splitting. Use the inherited cubic upper envelope u=(1+A1*A2)/4.

In ZZC the old matching-event cap 6/32 is below u; the new cap 4/32 decreases it by 2/32. In ZZN the old matching-event cap is min(7/16,u); the new cap 1/4 is at most u. The exact cubic magnitude-product main-law masses at 1,1/2,1/4 are 1,64,1024 divided by 3969; the remaining mass is at zero. Hence the mean loss on the selected N event is

    E[min(7/16,u)-1/4]=(3+128+1024)/(16*3969)=1155/63504.

The deficient main weight is 1/3. Subtract only the guaranteed masses (not the potentially larger actual event masses) so the additional decrement is at least

    D_match = (1/3) * [(72/225)*(2/32)*p_ZZC
                       +(54/225)*(1155/63504)*p_ZZN]
            = p_ZZC/150 + 77*p_ZZN/52920 > 0.

This is disjoint from the earlier opposing-derivative decrement. The per-V bounded envelope can use precisely the constant conservative event masses above, depending only on the same degree-22 residue variables and retaining values in [0,1]. Thus the inherited residue-error and low-denominator bounds apply unchanged:

    T34/T_low < E_pair - D_match + 2^-28.

No extrapolation from stratified 4.12% synthetic survival. No elimination of the entire trigonal family or genus-130 Jacobian class. The exact rational expression, not a rounded percentage, is authoritative.

## 4. Written checks and next gate

Same-coordinator checks: ell=0 has seven pairs and is never selected by either new criterion; the sum on W reproduces 113, leaving 112 for the complementary prior event. C event nonconstant slopes count 16-4=12, with all three inert points distinct; if a slope is constant, do not claim a new cap. N Parseval proof uses all 16 characters including zero; all 15 nontrivial coefficients odd, so seven coefficients of magnitude >=3 would already force a square sum at least 71>63. The sign and offset cannot affect the maximal affine half size. For the N loss, when u=1/4 the decrement is zero; the capped losses for u=1/2,3/8,5/16 are 3/16,2/16,1/16. All quantities subtracted from the prior envelope are nonnegative. The C and N events are disjoint from the earlier opposing event by definition. These are written algebraic checks, not a new Rust execution, not independent scientific review.

Next freeze a Rust 1.85.1 replay using the unchanged degree-45 determinants and existing quartic classifiers: all three choices of nonzero quartic, all 15 nonzero local c values per presentation, all 225 pairs of zero-place unit slopes (including repeated-factor CRT controls), all 16 translations and both affine signs. Compare actual splitting counts to the pullback formula and multiplicity table, with equal/opposing, zero-slope, constant-on-set and nonconstant controls; preserve exact Walsh histograms and censors. Qualify the new rational decrement independently; include actual synthetic matching-derivative groups under a separately frozen deterministic selection. No execution, no fresh target tuple, full Weil match, aggregate CI or independent review in this iteration. General realization remains open. Model GPT-6.2, exact served build, reasoning effort, provider session ID and agent cap not exposed, no delegate or effort override, peak one coordinator. Run hash not recomputed. Keep draft; no merge requested.

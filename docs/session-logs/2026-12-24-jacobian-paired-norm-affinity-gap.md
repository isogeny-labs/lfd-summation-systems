# LFD-ECC2K130-JACOBIAN — strict paired-norm affinity gap

2026-12-24 UTC. New written conditional obstruction for the inherited d=3,e=7 Gram problem. No new panel computation, branch exclusion or general Jacobian verdict.

## Custody and tracking

Main b071f987cd338c90c9c701252dc6d975cdb9532a, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, docs and session-logs scoped AGENTS 404. #165/#168/#173 merged; #700 open non-draft, head 4ba4634c743e6ac58c045a732679829e62bcd0cc, left untouched; #709 matching open draft preflight 13fc027974736c39e6e32fe301bad02d4f5823e8, released owner and ACTIVE-only claim 489f9e73e7409f7e6229da5245052fd83252ca77. Workspace #876 open draft 6fed37b74ee536049b5a1f31d870e80fe2886b26, authoritative record 4d6ff2004f05174f73496bb5e5882693fa2a64b0, 315 entries. Dedicated research-kb/lead-atlas tools unavailable; exact lead search in research-kb/crypto-autoresearcher/knowledge returned no matches, stale historical atlas input f333372088d5594863730105a074b84431d4ebb9 read from live workspace main. Canonical checked for earlier affinity/AM-GM-gap arguments; no matching certificate found in this check, not a priority claim. Public searches identified Howe's principal-polarization criterion (https://ewhowe.com/papers/paper03.html) and recent generalized Deligne modules (https://arxiv.org/abs/2608.16668), no applicable new general Jacobian obstruction in retrieved results. The elementary affinity inequality below is self-contained, not asserted to be a new general inequality. Local git ls-remote exited 128 (could not resolve github.com), rustc/cargo/gh absent on PATH. Existing isolated remote branch used, no local worktree.

V3 run 51576308242 job 159407061196 queued, zero artifacts. All seven workflow-pinned blobs checked, plus unchanged panel d3a96d9501a912e03956893d4886054c53c12729 and overlay 45908a9f966584fd08cc2a84d70aa7cfe2ceb186. Original CSV 4ce349341310fc08bf00005c9bec0467d08f6307, fourth-moment proof 611e90cf838f697cf917d8360922ddce54adf450, cutoff refinement 6748c5e3aa9f011da703d4ee2a73584a9192cddf and sixth overlay proof bd711c6fc594b5a64f7551b190c83cbf13ad30e9. No frozen input change or new dispatch.

## A strict norm bound using the nonuniform odd spectrum

Use the inherited notation m=65, T=393/2, c_i=|b_i|, L=sum c_i, Q2=sum c_i^2=6419/4, 0<=c_i<=C=7 sqrt(7). Assume positive pairs x_i=a_i+c_i, y_i=a_i-c_i and sum a_i=T. Then U=sum x_i=T+L, V=sum y_i=T-L>0. Set B=UV/m^2, N=prod x_i y_i. The prior paired AM-GM bound N<=B^m drops all variation in c. Define
    D=sum |c_i-L/m|,
    d_x=sum |x_i/U-1/m|, d_y=sum |y_i/V-1/m|.

For any positive vector z_i summing to W, put p_i=z_i/W, A=sum sqrt(p_i/m), d=sum |p_i-1/m|. Cauchy on (sqrt(p_i)-1/sqrt(m)) and (sqrt(p_i)+1/sqrt(m)) gives d^2<=4(1-A^2). AM-GM on sqrt(p_i) gives
    prod z_i <= (W/m)^m A^(2m) <= (W/m)^m (1-d^2/4)^m.
In particular the two factors are nonnegative. The triangle inequality applied to x_i-U/m minus y_i-V/m gives U*d_x+V*d_y>=2D. Cauchy then yields d_x^2+d_y^2>=4D^2/(U^2+V^2). Applying the scalar AM-GM to the two affinity bounds proves
    N <= B^m [1-(d_x^2+d_y^2)/8]^(2m)
      <= B^m [1-D^2/(4(T^2+L^2))]^(2m).
Both bracket bounds are nonnegative for actual positive inputs. No use of a negative upper bound raised to an even power.

Let mu=L/m. The positive and negative deviations c_i-mu have equal total absolute mass D/2; for the positive side z_i^2 <= (C-mu) z_i and for the negative side z_i^2 <= mu |z_i|. Summing proves Q2-L^2/m <= CD/2. Thus the decrement in the last bracket is at least
    G=(Q2-L^2/m)^2/[C^2(T^2+L^2)].
This applies even with zeros among c_i. No assumption about the ordering, phase or distribution of c beyond the cap and fixed Q2.

## Bootstrap from the inherited norm lower bound

For the inherited (3,7) branch assume N>=ell*131^7>2^106, ell=146505763881528721. Since N<=B^65 and 3^65<2^104, B>3, whence
    L^2<T^2-3*4225=103749/4.
Consequently Q2-L^2/m>1200 (6419/4 - 103749/260 = 313486/260 >1200), T^2+L^2 < (154449+103749)/4 = 64549.5 <65000, C^2=343<350. Therefore
    G > 1200^2/(350*65000) > 1/16
because 16*1440000=23040000>22750000. We obtain the strict conditional bound
    N < [B*(15/16)^2]^65.
The lower norm hypothesis is used to obtain this uniform factor; this is not a refinement of the integrality-only cutoff without that hypothesis.

With K=41203561, the inherited Holder bound L^2>=K/(2M) now excludes M<=866. Indeed for M<=866 and positive B,
    B <= (154449/4 - K/1732)/4225 = 25672856/7317700,
    B*225/256 < 99/32,
since 225*25672856=5776392600 <792*7317700=5795618400.
Furthermore
    (99/32)^5 = 9509900499/33554432 <284 =256*(71/64),
    (71/64)^3 =357911/262144 <11/8,
    (71/64)^13 <(11/8)^4*(71/64)=1039511/262144<4.
It follows that N < (99/32)^65 <2^106, a contradiction. The previous sufficient cutoff was M<=802. In the seven-root residue domain M=2 mod8, 810,818,826,834,842,850,858,866 are eight newly covered moment values, not eight measured supports. Integrality-only cutoff unchanged.

More generally the proof rejects any lower bound L^2>=K/(2*866), regardless of how obtained. Thus on M>866 the prior certified 1/8 minorant yields a strictly stronger sufficient conditional predicate
    866*(7*M^2+14*S)^2 >= 64*M^5,
where S=-[X^0]F^6. This follows by positive cross multiplication, not by assuming an actual support has the boundary moment values. On M>866 its domain M>=810 is preserved. This is a separate proposed overlay, not a change to either frozen Rust source. All bounds are invariant under simultaneous scale lifts because these permute the paired magnitudes.

## Written validation / matched controls

Same-coordinator exact algebra: normalized affinity/Cauchy inequality, product exponent 2m, weighted triangle and Cauchy, bounded-deviation variance, bootstrap and integer cross-products, and rational exponent comparison above. Equality control: constant c and a give D=d_x=d_y=0, exact original paired AM-GM; cannot use the uniform decrement without the branch norm and Q2 assumptions. Nonconstant control: m=2, a=(3,3), c=(0,1); U=7,V=5,T=6,L=1,D=1, d_x=1/7,d_y=1/5 and N=72; B=35/4 and general bound (35/4)^2*(1-1/148)^4 is above 72 (Bernoulli lower bound (147/148)^4>=36/37, so >=1225*36/(16*37)>72) and strictly below B^2. The target cutoff is monotone in the supplied lower bound on L^2. M=874 is not claimed excluded by the new fourth-moment cutoff; the separate sixth-moment predicate may still cut. No actual panel rows evaluated; no random experiment or new Rust computation, no independent reviewer or CI. Existing frozen original panel and overlay remain byte-identical.

## Open threads / Run report

New conditional sufficient fourth-moment cutoff 802->866 and sixth-moment overlay constant 802->866, with eight newly covered admissible moment values. Actual occurrence and gain on the 317-row panel unmeasured; 3/317 written cuts,390/41210 lifts,426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Model GPT-6.2; served build, actual effort, provider session ID and concurrency cap not exposed, one coordinator, zero delegates or new jobs, no effort override exposed. Prior run hash not recomputed. Next check terminal V3; qualify original frozen panel then existing overlay with unchanged self-hosted Rust 1.85.1/512 MiB/90s and one test thread. Independently review the new proof, then add a separately versioned affinity-gap overlay and measure actual incremental cuts with exact counts/censors. Do not start overlapping job, silently alter frozen contract, or promote a general ppav claim. Aggregate CI, labeled-lift/ICU/exact-reader/root/VIPR, geometry and official workspace index regeneration/main integration remain open. Keep draft, release writer, no merge requested.

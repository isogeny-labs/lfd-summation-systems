# LFD-ECC2K130-JACOBIAN — tight-cap coupled tangent certificate

2026-12-26 UTC. Written conditional obstruction only, for the inherited (d,e)=(3,7) Gram model.

## Custody and selection

Main 0002a4a47eae4558e3044dd03a4c3c40015ce661, canonical main blob b5955a0ad954aa779c1f8ed5f5e22b08d1887f40; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-logs AGENTS 404. #165/#168/#173 merged; matching draft #722 released head 1938052031742bae0c110dfa94264e0d232d7bbb; ACTIVE-only ownership claim 61ea8bc6af64e1a60a94560a982a989acc15574c. Prior coupled proof blob 29e53af0ab7cc092af327faa24ee22f7d06b0fb4 and inherited paired affinity proof blob 5a48e3e1f0817f719c2ee65a3e4a24e68f0dd157 read. Workspace #936 open draft 8adf101fde76a653c3981748fa1a0e7dc65f9a5b. Research-kb README 26c5d3324bb74cab6fbbeededd67dc01d6363104 read; exact lead file search in research-kb/knowledge/crypto-autoresearcher returned no matches, lead-atlas repository 404 and no dedicated interface exposed. Public search returned lab educational pages, no relevant new certificate. Local git ls-remote failed DNS; rustc and gh absent. Use isolated remote branch; no local worktree. Frozen original panel 51890774316 job 160431446906 queued, zero artifacts at two checks. No duplicate dispatch.

## Proof

Retain m=65,T=393/2,c_i=|b_i|,Q=sum c_i^2=6419/4,L=sum c_i, x_i=a_i+c_i>0,y_i=a_i-c_i>0,sum a_i=T, N=prod x_i y_i>=ell*131^7, ell=146505763881528721. Inherited c_i<=7 sqrt(7). Sharpen the rational cap to D=93/5 since 343*25<93^2. For weights w_i=c_i/D in [0,1], weighted differences sum w_i(x_i-y_i)=2Q/D and sum (1-w_i)(x_i-y_i)=2(L-Q/D). Use log z<=log z0+z/z0-1 with high reference (24,24/35) and low reference (11/4,22/25). Both reciprocal sums equal 3/2, so rewriting x_i=y_i+2c_i cancels the unknown weighted y split. Summing gives

    log N <= F(L)
    F(L)=(L/D)log(576/35)+(65-L/D)log(121/50)
         +(3/2)(T-L)+2Q/(24D)+(8/11)(L-Q/D)-130.

F decreases strictly: the product ratio (576/35)/(121/50)<7<exp(2), and F'<10/93+8/11-3/2<0. At L=139, W=695/93 and 65-W=5350/93; the nonlogarithmic term E=7963/4464<9/5.

For z=9/5, let t_k=z^k/k!. Then exp(z)<=sum_{k=0}^8 t_k + t_8*(1/5)*(50/41)=434062399259/71750000000<61/10: t_9=t_8/5 and successive ratios from term 9 onward are at most 9/50. This gives

    N^93 < (576/35)^695*(121/50)^5350*(61/10)^93
           < (621/200)^6045,

where the last inequality is the exact integer comparison

    576^695*121^5350*61^93*200^6045
      < 621^6045*35^695*50^5350*10^93.

Since 621^65 < ell*131^7*200^65, every L>=139 is incompatible with the inherited norm bound. Inherited Holder L^2>=41203561/(2M) forces L>139 for M<=1066, since 41203561>2*1066*139^2. Thus the conditional fourth-moment cutoff increases from 1034 to 1066, covering four new admissible residue values (1042,1050,1058,1066), whose actual occurrence in the frozen panel is unmeasured. 1074 is not covered by this endpoint alone: 41203561<2*1074*139^2. Inherited sixth-moment reduction gives sufficient predicate 1066*(7M^2+14S)^2>=64*M^5 when M>1066. No frozen classifier changed. This is a refinement of the existing tangent family, not a new general inequality.

## Validation and controls

Same-coordinator exact BigInt rational arithmetic checks 11/11: cap, two reciprocal identities, ratio bound, slope, E bound, Taylor tail enclosure, Holder endpoint and next-residue nonreach, integer-power certificate and norm comparison. Reference selection used exploratory floating-point evaluation of the written bound only, not target computation, and all claimed inequalities use exact cross-products. Matched symbolic equality control: in the general tangent formula c_i=0 and x_i=y_i=z, choose low references (z,z) and equal reciprocal sum, so the inequality is exact; no decrement asserted for arbitrary Q. The 1074 control checks nonreach, not feasibility. No Rust target execution, random experiment, independent review or frozen changes. No target performance measurements.

## Open threads / Run report

28/317 written conditional supports,3640/41210 signed lifts,426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified full branches unchanged. Next verify terminal original panel against all 28 predictions and separately qualify the versioned coupled overlay (1066 cutoff) under unchanged self-hosted Rust 1.85.1/512 MiB/90s caps, then independently review inherited Gram/Holder and exact inequalities before changing any standing. Aggregate CI, official workspace regeneration, independent review and general realization open. GPT-6.2, exact served build/effort/session/cap unknown, one coordinator zero delegates, no exposed overrides; run hash rh1-d45a57b7e2894da2 (frozen gpt/6.2/unknown). Keep draft, release writer.

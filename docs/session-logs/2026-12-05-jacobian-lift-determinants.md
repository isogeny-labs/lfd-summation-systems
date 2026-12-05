# LFD-ECC2K130-JACOBIAN — independent exact lift determinant certificate

2026-12-05 UTC. Continuation of the released #422 draft, not a new lead. Exact determinant qualification of the two actual preprocessing lifts, not target H determinant, principal minors, theta evaluation, or a Jacobian verdict.

## What was done

Independent of the qualified Bareiss/Bezout engine and the earlier PLU factor proof, reconstruct det B in R=Z[alpha], alpha^2+alpha+2=0, by Gaussian elimination over distinct inert prime residue fields and certified signed CRT. The direct lift is formed from the archived binary C as T0=(-1-alpha)I+alpha C. The PLU lift is parsed from the archived U pairs. Validate dimensions, H0=H1^t, H1 C=I over F2, and both lift CRT identities. The shell checks the two immutable archive SHA256s. This is not independent verification of the exact H matrix's determinant.

For each lift B define P=product_i sum_j N(B_ij). Complex Hadamard gives N(det B)<=P. Write det B=a+b alpha. Then |b|<=2 sqrt(P)/sqrt(7) and |a|<=sqrt(P)+|b|/2<2 sqrt(P). Thus if the product M of distinct primes satisfies M^2>16P, both coordinates lie strictly inside the signed CRT interval (-M/2,M/2). The finite-field determinants are exact because each p is deterministically trial-division certified prime and Euler's criterion verifies -7 is a nonsquare, making R/p a field. The determinant reduction commutes with integer reduction, including singular residues and row-swap signs. Incremental CRT followed by the signed representative and final checks against every recorded residue therefore reconstructs the unique true integer determinant; no probabilistic extrapolation or floating-point bound. Zero-row case has determinant zero directly. All field products fit u64 for p<2^31. The bound is computed from actual row norms, not assumed from a worst-case coefficient estimate.

## Executed qualification

Source-bound head fa482aae6e86d39b13c51f693c69acd0a4b9248e; source blob 541f1af8f7bef64cc76e51915d55fdda1ad8593b, workflow blob 73aaf3ff4f2e9566876961a6902c0d104d1f6164. Pinned Rust 1.85.1, unchanged locked dependency set and original lib blob e021b5b0a0560bfe4c15afb2a447c35f95810e1e. New push-only workflow separate from prior controls. No random seeds. [Hosted run 47484153617 job 145561799114](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47484153617/job/145561799114) completed success. Command from crate: cargo +1.85.1 test --release --locked --test target_input_certificate --no-run; then unique test executable --exact <test-name> --test-threads=1 --nocapture, separately under ulimit -v 524288 and timeout 120s /usr/bin/time -v. Archive hash checks, build and all three test invocations exit 0. Deterministic matched controls: identity, row swap (negative determinant), singular equal rows, direct CRT swap norm seven, multi-prime signed reconstruction (-476)^5, full nonrational fixture's determinant seven (not its full frame comparison). The target direct arm used 15 primes, elapsed 0.21 s, peak RSS 4080 kB. PLU arm used 34 primes, elapsed 0.34 s, peak RSS 4132 kB. These are isolated determinant preflight timings, not frame timings or speedup evidence.

The actual direct determinant has a 205-digit odd norm, approximately 2.920245e204; the actual PLU determinant is independently reconstructed as exactly (1,0) with norm one. Therefore on the archived det H=a premise, Delta_130 for the direct lift is a*N(det T0) and for U is a, where a=38531015900842053623. The exact coefficients, norm, row-bound product, CRT modulus and all prime residues are below. This independently closes the missing exact det B input on both arms. It does NOT select the smaller original-lattice primitive frame: saturation can remove preprocessing content, and intermediate minors and content norms remain unknown.

## Durable residue output

The following exact lines are extracted from the authenticated hosted job log (timestamps stripped). First 15 residues are the direct arm, next 34 are PLU.

```
residue 1 p=2147483579 a=258541422 b=1567113887
residue 2 p=2147483497 a=192987393 b=532394314
residue 3 p=2147483477 a=849341828 b=1835801837
residue 4 p=2147483399 a=1953777895 b=1226545320
residue 5 p=2147483323 a=1212628339 b=1083471509
residue 6 p=2147483077 a=182641861 b=2011543952
residue 7 p=2147483033 a=37176922 b=536542600
residue 8 p=2147483029 a=818122643 b=536280731
residue 9 p=2147482951 a=1821761602 b=759177896
residue 10 p=2147482949 a=548876479 b=21868442
residue 11 p=2147482937 a=684101978 b=601164808
residue 12 p=2147482921 a=801920104 b=426070058
residue 13 p=2147482867 a=309399164 b=425479602
residue 14 p=2147482819 a=126011061 b=1583678143
residue 15 p=2147482811 a=1732895224 b=1667121314
hadamard_norm_bound=16402281237792710141316651315378635929091435861168143408598840109459885024742038107430967937178037892255787133254876572534845334333659503550378263522065001261820298386349023250224763057838060077654564533035161213328162816000000000000000000000000000000000000000000000000000000
crt_modulus=95267848107269048628455739201707149723398871421485311459628517926134179153872711993112341231016944629211106427805084503874143197388585436907
det_a=1826810132817146320283646397473940843417905818580108376198717025313460983975843229792688945194161664341 det_b=447632519998707651612495212668709692403621222072085821978415754625652504215533269829739796613431340362 norm=2920245383972073559019557230577022090162608611592944685441534038916470347740298232149643240849491847139171290934607139996453097634763857628614529482969612870705300306458122485726964531091013144690562114927
residue 1 p=2147483579 a=1 b=0
residue 2 p=2147483497 a=1 b=0
residue 3 p=2147483477 a=1 b=0
residue 4 p=2147483399 a=1 b=0
residue 5 p=2147483323 a=1 b=0
residue 6 p=2147483077 a=1 b=0
residue 7 p=2147483033 a=1 b=0
residue 8 p=2147483029 a=1 b=0
residue 9 p=2147482951 a=1 b=0
residue 10 p=2147482949 a=1 b=0
residue 11 p=2147482937 a=1 b=0
residue 12 p=2147482921 a=1 b=0
residue 13 p=2147482867 a=1 b=0
residue 14 p=2147482819 a=1 b=0
residue 15 p=2147482811 a=1 b=0
residue 16 p=2147482763 a=1 b=0
residue 17 p=2147482739 a=1 b=0
residue 18 p=2147482697 a=1 b=0
residue 19 p=2147482693 a=1 b=0
residue 20 p=2147482501 a=1 b=0
residue 21 p=2147482417 a=1 b=0
residue 22 p=2147482361 a=1 b=0
residue 23 p=2147482349 a=1 b=0
residue 24 p=2147482343 a=1 b=0
residue 25 p=2147482291 a=1 b=0
residue 26 p=2147482273 a=1 b=0
residue 27 p=2147482237 a=1 b=0
residue 28 p=2147482231 a=1 b=0
residue 29 p=2147482223 a=1 b=0
residue 30 p=2147482091 a=1 b=0
residue 31 p=2147482081 a=1 b=0
residue 32 p=2147482063 a=1 b=0
residue 33 p=2147482021 a=1 b=0
residue 34 p=2147481997 a=1 b=0
hadamard_norm_bound=24788345675178768645566459226290510093057176018728790284700504338570949083526815774344445902086949631697480771299295239328950407414230744456347964405871438864183482815412756511473624377238847426778633621265268227729184340360255747174036455774586367405771253940981369810577877560188187910517060286282610744712746512531057351383750908649624125890620095716584045162879070899358150870779114015208709004093089171233689096548027535359391316380955687214783222618815831061217916641599928077935751655451252524135988466965753243448756135733983387622889928939289010050049686241856161749979375337317106728933785600000000000000000000000000000000
crt_modulus=193022865109298881681750521167175286899121528466067262632916725787022665833133796626587955481030640208113732538021183731156005324281748304732224072287663148639413923909787943425458475258920555739961632070710751827179987100715878836539053693060326423174680227441580242442622072066009051629607330168832279785554601262763
det_a=1 det_b=0 norm=1
```

## Custody and reproducibility

Artifact 15916609922 downloaded through GitHub connector; local sha256sum bc0a864f06c6099d230dfc3e2d40d22de92ec38ccd1617eea0fc9d26e012ab5b equals runner/API digest, unzip -t passed (13 files). head.txt matches source-bound head, build and all 3 test status files 0. Artifact expires 2027-03-05. Log SHA256: controls b822e5ae2f7d379d395169598da2c666475a7bb26deabd480ca1418555e19d91; direct d0deab7f7dea40cfbde67a98bd71c03ee26dea43f364627422bdbdc41f6f0b15; PLU 8486115e828e0c5a049d20e9a26834d71b13332880c9acfc2563b6ced92f3ebb. Input test source SHA256 58339ad9ee24f173db5a7a30cdfe4f15bf0d2b619c536d5a86e1a39c99e47361; executable digest f7f258b5cf64af8afcdeb4d5e06022d4c22f7fa54057a7d1cd18f68930d5351a (binary bytes not downloaded). Prior H and ring-control ZIP hashes and CRCs rechecked locally; H matrix SHA256 e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452 and principal digest 4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4 rechecked. Target H remains in expiring verified archive, not permanent raw Git storage.

## Decisions made and limitations

Chose the exact lift determinant input obligation first because it can be certified independently and cheaply without the much larger H entries. No full H determinant qualification or full target driver/per-column prefix evidence, no raw or primitive target frame products, no independent human/agent scientific review, no aggregate CI pass or Jacobian verdict. The six matched determinant fixtures and two target lifts are actual Rust executions; prior full nonrational frame fixture remains unfinished. No change to prior tests, frozen arithmetic limits or scientific standing; no paid external compute. Local git ls-remote returned 128 (DNS), rustc/cargo/gh not present, so authenticated connector and bounded hosted job used.

## Open threads

Next, use this exact det T0 and det U in the source-bound frame driver, qualify independent exact det H or explicitly retain the inherited lattice-index premise, hash-bind H and both lifts, emit exact per-column minors/content certificates and completed-prefix censor records, add full nonrational frame fixture and run both frame arms sequentially under unchanged 120s/512 MiB and separate bit caps. No selection before all three degree outcomes or censored prefixes. Independent review, quotient theta linearization and genus-130 realization remain open.

## Run report

GPT-6.2; exact build, effort, provider session and concurrency cap unavailable; no delegate or effort controls exposed; peak one coordinator, zero delegates; run hash unavailable. Main 8b448e2ac28d107d493368ea6d14c03324c021af, AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, main ACTIVE ed4555442b078b28c15d09bbb28dfc77bad8ab13, canonical 036e23712c8cf488ed504dd3edf94651a24e6bb3. Scoped docs/session-logs/crate/tests-parent source instructions not found in fetched applicable paths (docs, session-logs, crate and src returned 404; tests directory newly created). #168/#173 merged; #422 open draft at c1fb4f3dc5bacf36edef2a6167a3dc7c3bc91220, released writer verified and matching search found only #422 open; tracking-only ownership commit fb38bde821b98511c208b08ce4442feb199c20b2 before work. Source and current checkpoint read. Research-kb exact lead search returned no matches; workspace recovery note found; live KB/atlas service unavailable, no novelty claim. Workspace #356 open draft checked; existing results record only, no standings change planned. Hosted determinant test 3/3 passed; original ring controls unchanged. Keep draft and release writer on checkpoint; no merge requested.

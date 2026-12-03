# Independent manuscript and status review: canonical E₀ growth

Reviewer: `/root/interchange_review`. Text author: `/root/runtime_restore`.
**Disposition: pass for the six frozen text sources below.** This is an independent AI mathematical/source-scope and textual-status review. It is not an outside human endorsement, a new Lean run, a PDF/layout review or a hosted-CI adoption.

## Exact reviewed text

The six files were frozen by their author before this review. I read their complete changes relative to commit `d171620cfb1b30aecc3145cf54f1a17b67cde313` and the relevant surrounding statements. `reviewed-text-diff.patch` preserves that comparison. I changed none of these files.

| Text source | SHA256 |
| --- | --- |
| `paper/curve-lfd-bounds.tex` | `7d7ae4632a4ca575289391d8963db7caabc9caa529fc8f952351ef40d0f58f3e` |
| `paper/proof-status.json` | `6e79c6b55dc66db3abb4641438e3394c6749917615d28e9f20b2903b3e22a214` |
| `paper/README.md` | `d734f0cf90657516aa8b13c630558fecddd43f2ac638405c32d37271e14fef86` |
| `paper/eprint-curve-lfd-bounds/EPRINT.md` | `2aad2e651fba0290a77b70ad5e577de2065545122bba743ec672a75b69bd0340` |
| `paper/eprint-curve-lfd-bounds/eprint-abstract.txt` | `ea051cdd2141c242c17c4761b69071f63c0e465aaf749e8b390f4ecb58e6f124` |
| `docs/proofs/N8-higher-summand-growth.md` | `ec5096997f1c13e128136cf9c06d6f6af9bdc8a1ba9da45a61f492e7f5872908` |

## Exact theorem and quantifiers

The new `prop:e0highergrowth` matches `HigherSummandGrowth.exists_prime_lfd_window`, with the reindexing `m=j+2`. The canonical recursion represents `S_(j+3)=S_(m+1)`, has exactly `m` raw summand variables in their original order, and pins the original target `t` last. The formal-degree resultant recursion printed in the earlier manuscript section has the same operand order and degrees as N12's source-form successor theorem. The normalized source is exactly N23's `rawEmbed` followed by the chain normal form, adjoined to the actual chain inputs.

For every `m≥2`, `k≥max(24,m)` and requested prime threshold `L`, the endpoint constructs a prime and target. It returns `p>L`, `2·2^k<p`, `2^k | p−1`, `p mod 3=2`, and `(2·2^k)^m+5<p`; the shorter displayed proposition omits only the redundant `2·2^k<p`, which follows from its stronger size bound. It returns `Y²=t³−1`, `Y≠0`, and `t≠0,1,−2`, the unit ideal of the literal source, and an actual `IsLastFallDegree` witness. No FEI, unit, grid nonvanishing, height, source identity or abstract curve-model premise remains in that existence theorem.

The paper's floor is exact. Since `k≥24`, the natural-number subtraction/division `(k−10)/14` in Lean equals the displayed ordinary floor, is at least one, and satisfies `14D+10≤k`. The strict formal lower bound `D<d` is precisely the displayed `floor((k−10)/14)+1≤d`. The upper bound is `m·k+1`. The finite upper bound and `Nat.find` prove the existence of the least degree; the manuscript does not assume that minimum beforehand. Its more general positive-`D` clause matches `exists_prime_growth` plus the checked least-degree adapter.

The prime and target may depend on depth, summand count and requested threshold. The text explicitly avoids a single fixed-prime all-depth assertion, an every-target assertion, and a correctness claim for the native interpolation/DFT producer. The endpoint is the specific `E₀: y²=x³−1` prime family; it does not acquire the broader arbitrary-curve/Hasse target scope from the adjoining written corollary.

## Source fidelity and zero preprocessing

I checked the manuscript's odd-parity distinction against N49's actual call to N23. The auxiliary kernel uses `t'=(t+2)/(t−1)` and `Y'=−3Y/(t−1)²`, with the proved E₀ curve equation and nonzero guards. The input polynomial and its unit witness remain at the original `t`. The manuscript's exact parity formulas, their prescribed scalar factors and its target transport agree with the frozen sources.

The claim `C_m=0` is supported by direct membership, not a hidden claim that powers can be derived at zero degree. N23's `normalized_slice_mem_idealSpace` and `inputs_slice` take an available source input of degree at most `D` to the invariant space at that same budget. The specialization identity retains the outer two-chain normal form. Only the two surviving coordinate degrees, at most `2^(m−1)<2^k`, are needed to recover the raw slice. N49 does not assume a bound for every original raw coordinate. The older `4(m−2)` power-derivation budget remains correctly identified as a separate route and is not imposed on this endpoint.

The target-count description agrees with the proved construction: final-variable nonvanishing for every prefix includes actual-degree drops; the complete root grid contributes `N^m` prefixes; degree at most `2^(m−1)` gives the strict ordinate-count bound `5+2N^m2^(m−1)=(2N)^m+5`. The root and grid argument supplies the unit witness without invoking Hasse or assuming the general geometric zero property of summation polynomials.

## Analytic scope and retained written result

The actual N48 statements are over `ZMod p`, with `p` prime and `p>2`, a nonsingular short curve, and a rational target with `tY≠0`. `actual_fei_linear` requires `D≥1`, `p≥2·2^k+1` and `k≥14D+10`, and concludes FEI at weight `D−1` for the literal evaluation kernel. The revised manuscript and status files give this scope and distinguish it from the characteristic-zero genus-one statement and arbitrary coefficient-field extensions.

The analytic description uses the actual standard curve field, its derivation and Frobenius coefficient field, and the actual place/product/support results. It correctly describes transporting an already nonzero Wronskian through an injective base-change map, without asserting that linear independence over an enlarged coefficient field is preserved. The circuit bound and subsequent FEI threshold agree with the selected formal endpoints.

The complete broader `cor:growthm` statement and proof are byte-identical to the baseline. Their combined SHA256 is `ee0cf4a364e326006fa537232c9a73e2b9f809f7d9bbe61086e2042ffb848399`. Their arbitrary-field, arbitrary-fixed-point geometric and all-curve/Hasse scope remains labeled as written proof. This review checks preservation and scope labeling; it does not newly certify those broader written arguments.

## Qualification and registration bindings

I bound the text to the exact N49 local inventory `7e074e1fc05513d819be72bd8b695796a10d943cca7046e664f7244019d3caac` and rehashed all 265 recorded file bindings. It retains 38 modules and 391 unique selected local audit answers. The separate aggregate review includes the final directory-layout replay and the preserved no-overwrite evidence. The text does not represent those individual local qualifications as a new default or all-module build.

I independently enumerated the current default source: 689 unique registered names, preserving the prior 679 names in order, with exactly three N48 endpoints and all seven N49 declarations appended. `registered-default-audits.json` saves all 689 names, their exact source hash, the sequence/set digests and the separately qualified answers for the ten additions. N48's final source/log contain 14 selected permitted-axiom answers; N49's contain seven. The manuscript's component mappings match those sources.

The final-registration evidence records a focused root command that exited 1 at the missing pre-existing `LowerBounds.olean` cache artifact. The full root was not locally qualified and the full default audit was not elaborated. All six text sources keep expanded hosted qualification/adoption pending and describe the saved N11 receipt and preceding PDF as historical snapshots. They do not claim that registration alone supplies a hosted success.

## Text checks and excluded publication steps

The TeX abstract and ePrint abstract agree after only whitespace, the TeX spelling of the ö in Gröbner, and nonbreaking-space normalization. The ePrint abstract has 2,101 characters excluding its final newline; the original abstract remains its unchanged prefix. The new proposition is the only new label; all 120 manuscript labels are unique. Both newly referenced labels resolve. EPRINT's current source/abstract digest rows match these files.

The unrelated top-level JSON sections remain structurally identical to the baseline. The historical N8 body from its old preprocessing-status heading onward is byte-identical and is placed beneath an explicit historical heading. Current and historical status are kept separate.

This review performs no Lean/Lake execution, scientific-control rerun, TeX/PDF build, page rendering, PDF metadata check or hosted artifact adoption. In particular, it makes no assertion that the new source already has a successful canonical PDF. Any later layout/source or hosted-status revision requires a successor hash binding; this review remains attached to the six exact text files above.

## Final layout-only source correction

The initial semantic-review draft and its comparison patch are preserved under `pre-layout-review-draft/`. Before final binding, the author made the parent-authorized layout repair: discretionary breaks at hyphen separators inside one evidence-directory token and a table-local `abovecaptionskip` setting of 4 pt. EPRINT's TeX digest was synchronized. The other four reviewed files are unchanged.

I read the exact initial-to-final `successor-paper-preview/attempt-3-layout-only.patch` (SHA256 `c1c2dd893985fb91401c88a78e1fed1f81e0e02cf1ad5ad09642142b3eddac69`). Reversing only those two TeX edits reconstructs the original frozen source hash `cbde47db6a20c986fa1534116a57f4d3288eb940a1420ee3e600c70c165ee2b2`; reversing only EPRINT's digest synchronization reconstructs its original hash `452fe2a1394d46e5d1cb992f5e46e48bc8ea3c21942619e22056f3dc9da1320b`. Thus all mathematical and status wording is unchanged across the repair. The final six-file table above and this review's receipt bind the corrected snapshot. The author's separate preview/visual evidence remains outside this textual verdict and is not adopted here as a canonical PDF or hosted result.

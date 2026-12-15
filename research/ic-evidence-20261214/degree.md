# PKM and Semaev degree audit

**Decision.** Keep the negative result on the tested direct systems. Withdraw the inference that their measured slope settles the deep-tower case. Every high-arity prime cell in the merged evidence has depth k smaller than arity m. In this range full input degree alone can force saturation. No observation at m ≥ 5 crosses the k = m transition. The evidence does not decide either asymptotic boundedness or the cost of another presentation.

## What reproduced

I checked the two raw Git blobs against their recorded IDs and reconciled every direct S4 record by ID, LFD (last fall degree), solution count and multiplicity. The measurements come from the lab. I did not rerun the original Gröbner computations.

* Of 5,818 merged rows, 5,813 have exact LFD and solving degree. Six exact rows repeat identically, leaving 5,807 distinct settled IDs. Both orders agree on solving degree. It exceeds LFD on eight binary two-summand rows.
* All 459 exact prime m ≥ 5 rows (455 distinct IDs, 14 cells) reach mk+1. Of these, 447 come from the direct S4 table. Its full parent sweep has **460** high-arity rows. Of the 13 excluded rows, ten k = 1 inputs are nonzero constants, forcing LFD zero. The other three give LFD 5, 14 and 16 by the argument below, with the input hypotheses verified separately.
* In the paper's primary range 2 ≤ k < m, including m = 3 and 4, 409 of 412 direct rows attain the cap. The paper explicitly warns that the generators already have full degree. The other three rows are resolved below.
* Prime m = 4, k = 4 gives 13 on all six merged rows, below the cap 17. Binary m = 4 maxima are 8, 12, 13 and 9 for k = 2 through 5, based respectively on 8, 8, 3 and **one** rows. These are maxima from differing samples. They cannot establish a binary plateau. At m = 3 the binary maximum is 7 at k = 3 through 7, with just two and three rows at depths 6 and 7. The separate prime growth study reports LFD 8 at k = 6. This is a finite contrast only.
* Caminata–Gorla solving degree, F4 step degree and first fall are separate quantities. A dense count of unrestricted monomials overstates the number of distinct reduced monomials on a squarefree chain basis. Neither count gives a universal runtime lower bound.

## A lemma resolving the missing unit cases

This is a written derivation for review. I have not formalized it or established novelty. It uses only the chain bridge in the [paper](https://github.com/isogeny-labs/lfd-summation-systems/blob/c480975d7b83d30c0636dcdfb4b0f159aafed122/paper/curve-lfd-bounds.tex#L1097), finite-dimensional linear algebra and the metadata in the public [direct sweep](https://github.com/isogeny-labs/lfd-summation-systems/tree/c480975d7b83d30c0636dcdfb4b0f159aafed122/experiments/ic-bounds-msum).

**Claim.** Let n = mk ≥ 3. Work over an odd prime field with 2^k dividing p−1. In the direct normalized chain presentation take a single reduced generator g of degree n−1, nonzero everywhere on the grid. Suppose some coordinate times g has reduced degree n. Then LFD equals n.

**Proof.** The chain quotient is the full function algebra A on the split grid. Write x₁,…,xₙ for all chain coordinates, including successive squares. The squarefree basis has just one monomial of degree n. Let ℓ be its coefficient functional and put aᵢ = ℓ(xᵢg), with a nonzero by hypothesis. All products below are in A.

Let W be the reduced degree-n closure. It contains g and every xᵢg. For w in W with ℓ(w) = 0 the closure rule allows multiplication by xᵢ. Therefore the map from W to A/W given by w ↦ xᵢw mod W vanishes on the kernel of ℓ restricted to W. It has the form ℓ(w)bᵢ for some bᵢ in A/W. Applying these maps to xⱼg and using commutativity gives aⱼbᵢ = aᵢbⱼ. Choose j with aⱼ nonzero. Consequently bᵢ = aᵢb for a fixed b. Thus W is invariant under multiplication by every linear form c·x with c·a = 0.

The common fibers of these forms lie on affine lines parallel to a. Each such line meets the grid at most twice. Indeed, if a coordinate varies along the line, its square equals the next coordinate or the constant 1. This gives a genuine quadratic in the line parameter. Polynomials in the invariant forms produce the indicator of any fiber by interpolation on their finite joint image. Multiplying g and xᵢg by each indicator now spans all functions on that fiber. For a singleton use g, and for two points choose a coordinate separating them. The two values of g are both nonzero. Hence W = A, so 1 enters at budget n. At budget n−1 the reduced closure is only the span of nonconstant g because no multiplication is allowed. The chain bridge and the unit-ideal criterion give LFD n. ∎

| m | k | p | a,b,t in source row | deg g | deg shift | zeros | derived LFD |
|---|---|---|---|---|---|---|---|
| 4 | 3 | 193 | 1,0,133 | 11 | 12 | 0 | 12 |
| 7 | 2 | 97 | 1,0,46 | 13 | 14 | 0 | 14 |
| 8 | 2 | 193 | 1,0,154 | 15 | 16 | 0 | 16 |
| 5 | 1 | 193 | 0,1,48 | 4 | 5 | 0 | 5 |

Only the first three are in the paper's 412-row range. The last is a depth-one control. An independent computation using balanced Sylvester determinants and inverse transforms verified the degree histograms and zero counts of all 14 exceptional rows. For n = 12, 14 and 16 the shifted top coefficients were 71, 34 and 16, respectively. See [recomputed inputs](recomputed-inputs.csv). This argument uses the direct normalized generator and does not transfer to a split system automatically.

## Reproduction

Run `python3 check_degree.py`, then `python3 verify_inputs.py`, then `python3 check_lemma.py` from this directory, with no external packages. The first generates [cell statistics](degree-cells.csv) and [exceptions](degree-exceptions.csv). The second independently checks the exceptional input hypotheses. The third computes reduced closures in evaluation coordinates independently of the proof's interpolation argument. All 78 eligible among the 256 units on the three-coordinate sign cube over F₃ passed, as did 94 and 102 eligible units in seeded samples on the F₁₇ and F₅ chain grids. The small closure tests and the input verification are separate checks.

Sources include the [merged table and experiment conventions](https://github.com/isogeny-labs/lfd-summation-systems/tree/c480975d7b83d30c0636dcdfb4b0f159aafed122/experiments/ic-solving-degree), [depth study](https://github.com/isogeny-labs/lfd-summation-systems/tree/c480975d7b83d30c0636dcdfb4b0f159aafed122/experiments/msum-growth) and [B1 assessment](https://github.com/isogeny-labs/cryptanalysis/blob/aced5e1c21a3dbe84f45dd3827d3248af22f852b/docs/prime-field-ecdlp-lead-assessment-20261122/FINDING_B1_solving_degree.md).

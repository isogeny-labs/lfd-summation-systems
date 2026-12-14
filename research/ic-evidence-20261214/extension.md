# A proposed one-degree improvement on split square chains

**Result for review.** The direct normalized system with one generator of degree strictly below n = mk has last fall degree at most n. This would exclude exact saturation at mk+1 for the direct five-summand system from k = 5 onward. It gives no asymptotic improvement in the order of the upper bound. This is a written mathematical argument with finite checks. It has not been verified in Lean or independently refereed. No priority claim is made.

## Setup

Use the chain, normal form and closure rule in the [paper, chain bridge](https://github.com/isogeny-labs/lfd-summation-systems/blob/c480975d7b83d30c0636dcdfb4b0f159aafed122/paper/curve-lfd-bounds.tex#L1097). Let n ≥ 2. Work over an odd prime field with 2^k dividing p−1. A block consists of successive squares ending in a variable whose square is 1. On the resulting split grid X the quotient A is the algebra of all field-valued functions on X. The squarefree basis has a single monomial of degree n. Denote its coefficient by ℓ. Write x₁,…,xₙ for all coordinates. Assume the direct input is the chain equations together with a reduced g of degree < n.

## Proof

Let W be the smallest linear subspace of A containing g and closed under multiplication by each xᵢ on vectors of degree < n. Then W is contained in the ideal (g). If ℓ vanishes on W, every coordinate preserves W, so W already equals (g).

Otherwise let U = W ∩ ker ℓ. It contains g. If all coordinate products of elements of U lay in U, minimality would give W ⊆ U. Thus there exists w in U for which the vector a with entries aᵢ = ℓ(xᵢw) is nonzero. Every xᵢw belongs to W.

Each linear map W → A/W given by multiplication by xᵢ followed by projection kills U. It therefore has the form v ↦ ℓ(v)bᵢ for some bᵢ in the vector space A/W. Commutativity on w gives aⱼbᵢ = aᵢbⱼ. As a is nonzero there is one b with bᵢ = aᵢb. In particular W is invariant under multiplication by each linear form c·x with c·a = 0.

The joint fibers of those forms are intersections of X with affine lines parallel to a. On such a line a varying coordinate has a square equal to the next coordinate or to 1. Its nonzero quadratic coefficient limits the intersection to two points. Interpolation on the finite joint image expresses each fiber indicator as a polynomial in the invariant forms. Multiplication by each indicator therefore preserves W.

On any fiber the restrictions of g and all xᵢg span every function supported on the points where g is nonzero. This is immediate for zero or one such point. For two, choose a separating coordinate. The two columns g and xᵢg have nonzero determinant there. All these functions can be isolated using the indicators because g and every xᵢg belong to W. Summing over fibers proves W = (g), including when g has zeros.

The reduced closures at all larger budgets then also equal (g). By the chain bridge the ordinary closure equals the ideal intersected with the degree budget at every D ≥ n. This is the asserted last fall degree bound. For a nowhere-zero generator of degree n−1 with n ≥ 3 the budget n−1 permits only its span, proving the matching lower bound in [the exceptions audit](degree.md).

## Five summands beyond the measured range

For k ≥ 5 the individual exponents of S₆ are at most 16, so their binary weights are at most four. The reduced g has degree at most 20 < 5k. The only way to reach 20 is exponent 15 in all five variables. With depth four the same coefficient is the top one since no exponent up to 16 other than 15 is congruent to 15 modulo 16.

I independently computed the coefficient of ∏ xᵢ¹⁵ by interpolation on 17 consecutive nodes per coordinate, using symmetry to reduce each case to 20,349 multisets. The computation uses balanced Sylvester determinants. All eight depth-four source coefficients matched and are nonzero. The paper's carry bound then gives LFD ≥ 21, since multiplying by the first coordinate has reduced degree at most 20 and cannot give a constant multiple of g. No exponent exceeds 17 after this multiplication, so no wraparound occurs.

| Depth | Supported parameter sets | Lower | Published upper | Proposed upper |
|---:|---:|---:|---:|---:|
| 5 | 8 | 21 | 26 | 25 |
| 6 | 5 | 21 | 31 | 30 |

The [36 depth rows](depth-bounds.csv) extend through each prime's admissible depths. They reuse eight parameter sets and are analytic bounds, not measured depths or independent samples. Neither a constant LFD nor a growth slope follows. A finding of LFD above 21 would separate further growth from the initial degree effect.

## Checks

Run `python3 extension.py` after `python3 verify_inputs.py`. The extended section of `python3 check_lemma.py` checks that closure dimension equals support size for all 2,187 degree-below-three functions on the three-coordinate sign cube over F₃ and 288 qualifying functions in the seeded F₅ sample. These include inputs vanishing at some points and cases where a single shift cannot reach the top degree. This test overlaps the earlier unit test. It does not certify the general proof.

# Closing the depth-five interval by linear relations

**Proposed result for review.** For the eight direct normalized five-summand inputs of [#624](README.md), at every k ≥ 5 with 2^k dividing p−1,

    21 ≤ LFD ≤ 5k−4.

This gives **LFD = 21 at k = 5** on all eight examples. See the [36 intervals](square-bounds.csv). The lower bound uses the checked nonzero top coefficient and the onset theorem cited in #624. The upper bound uses the [previous descent](three.md) to 5k−3. The last step below is a written proof using finite modular calculations. Lean checks abstract closure lemmas in #624. The specialization, the ranks, and this last step have not been formally verified. This result makes no claim about runtime or about other inputs.

The [degree-17 screen](screen.md) tested whether a restricted method can isolate certain individual degree-20 terms. Here we relax the degree requirement and use linear relations among products. We never require isolated rows of shape 4+1.

## 1. Work at budget D = 5k−4

Let W be the reduced closure at budget D, as in #624. Each of five blocks has five low bits of values 1 through 16 and k−5 higher bits. A hole is a missing variable in a squarefree monomial. A pure row has one leading monomial, with coefficient one. Lower terms are unrestricted. We use the five-block symmetry checked in the coefficient calculation. A shift by an exponent 0 through 14 is legal by multiplying by its bits, since all intermediate exponents are at most 30 and the degree stays at most 20.

First construct the following pure degree-20 rows on the low bits.

* **Five singletons.** Use the triangular argument in #624. All steps fit even at D = 21.
* **2+1+1+1.** Shift four blocks and leave the fifth untouched. Project onto fifth exponent 15 and total weight 15 or 16 in the four shifted blocks. The [four-block test](four.csv) gives full row rank 5,625. Set all weight-16 terms to zero and select the desired weight-15 term. Every degree-20 term has been killed, since 15 is the only untouched exponent of weight four. Fill the fifth block by its bit of value 16. Any other degree-19 term reaching degree 20 had weight three in the fifth block and weight four everywhere else. It gives five singletons, already available.
* **3+1+1 and 2+2+1 with a singleton missing bit 16.** Shift X,Y,Z and leave U,V untouched. Require V to be the block with this singleton. Kill all degree 19 and 20 terms. Also prescribe the degree-18 terms with Z=U=15. For these, X,Y,V have total weight ten. There are 750 constraints, of which 200 have V=15. The [anchor test](square.csv) solves all 200 unit responses with every other constraint zero. Fill Z,U by their bits of value 16. This realizes the desired row up to terms with a weight deficit in Z or U. Indeed at degree 18 the five deficits from weight four sum to two. X,Y,V each already have one hole before accounting for deficits. If a deficit occurs in Z or U, the resulting shape has holes in at least four blocks. The first two constructions remove all such terms. Lower degrees cannot interfere.

For k > 5 multiply these rows by all higher bits to obtain pure rows of degree D−1. We also need five-hole sets having some high holes and at most three low holes in any single block. Extend their low holes to five low holes by adding singletons missing bit 16 in unused blocks. This gives one of the available shapes. Fill the added holes, then introduce exactly the desired higher bits. All intermediate degrees are at most D−1.

## 2. Products already controlled

Call a four-set S exceptional if all four holes are low and in a single block. For every other S, add a bit of value 16 in an unused block to obtain an available five-set. Filling that bit produces a pure degree-D lift b_S in W. Two lifts with the same leading term differ by a row of W of degree below D. Every coordinate can legally multiply that difference.

For a triple R, consider the vertices i outside R for which R ∪ {i} is nonexceptional. The edges ij given by available five-sets R ∪ {i,j} connect these vertices. Take two bits of value 16 in distinct blocks unused by R as adjacent anchors. Every other vertex can use the anchor whose block is still unused after adding the vertex. This also works when some holes are higher bits.

Write X_i for reduced multiplication by coordinate i. As in #624, the products X_i b_(R ∪ {i}) agree modulo W along an edge by commutation on the common degree-(D−1) row. Choose one such product z_R for each R and put

    U* = W + span{z_R}.

The distinct leading degree-(D+1) monomials imply that U* intersects degree ≤ D in exactly W. For nonexceptional S, every X_i b_S belongs to U*. When i is a hole this follows from connectivity. Otherwise commute the two multipliers on the five-hole row defining b_S. Multiplying first by i repeats a coordinate, keeping the degree below D, or the two multipliers coincide and the square rule applies.

## 3. A larger source of degree-(D−1) rows

Shift X,Y,Z as above. Kill every coefficient of degree ≥ 19, and at degree 18 kill exactly the group with Z exponent below 16 (additional zeros are harmless). Untouched U,V can be sorted by symmetry. They cannot have exponent 16 in degree 18 because its weight is one. This gives 1,375 plus 1,950 constraints on 3,375 shifts. The kernel dimension is 980 in all eight cases.

For each resulting row multiply by bit 16 in Z,U,V and by every higher bit in every block. The initial degree is at most 18, so even the unreduced degree budget for these successive products is at most D. Every surviving degree-18 term already contains bit 16 in Z. At depth five the repeated bit squares to one. At greater depths the carry runs through all higher bits of Z and out of the block, since each is included in the multiplier. Either way at least two degrees are lost relative to the unreduced product. Thus the final row h lies in W and has degree at most D−1.

Only degree-17 terms with no repeated bit can reach degree D−1. In particular X and Y each have at least one low hole, since neither had exponent 31. A five-hole set capable of giving an exceptional four-set upon filling one hole must therefore have four holes in X and one in Y or the reverse. Its Z,U,V exponents before filling must all equal 15. **Every other contribution after one further multiplication is of lower degree or has a nonexceptional four-set.**

## 4. Solve for the exceptional products

[Explicit witnesses](witnesses.md) now give a direct alternative to this section on all eight inputs.

Index low coordinates within each block by 0 through 4. Write S(X,a) for all low bits of X except a. For each h let A_h(a,j) be the coefficient with holes S(X,a) and bit j of Y. Let B_h(b,i) be the reversed coefficient with holes S(Y,b) and bit i of X. These 50 coefficients are exactly the weight pairs (1,4) and (4,1) in the preceding projection.

In Y_j h, the exceptional leading coefficients are A_h(·,j) in block X. They span all five coordinates as h and j vary, by the span rank in square.csv. Subtracting nonexceptional lifts and taking linear combinations provides b_S for every exceptional S as well. Symmetry lets us use any ordered pair of distinct blocks.

For any S let E(i,S) be the class of X_i b_S in the vector-space quotient by U*. This is independent of the chosen pure lift, and already zero for nonexceptional S. For a row w in W, the class of X_i w is the linear combination of E(i,S) weighted by its degree-D coefficients, since the remainder has degree below D.

Apply that observation on both sides of X_i(Y_j h) = Y_j(X_i h), with i in X and j in Y. Suppressing block names on the indices gives

    sum_a A_h(a,j) E(X_i,S(X,a)) − sum_b B_h(b,i) E(Y_j,S(Y,b)) = 0.

The coefficient matrix over h,i,j has **rank 50** on 50 unknown classes. Hence every class with a low multiplier in the exceptional block vanishes. For a low multiplier in a third block T, instead commute T_l and Y_j. The row T_l h has no exceptional leading coefficients because X and Y still each have a hole. Thus the same span rank five forces all E(T_l,S(X,a)) to vanish. Choose Y different from X and T to cover every outside low multiplier.

For any higher bit H, including one in X, every degree-(D−1) term of h already contains H. Hence Hh has degree below D. Commuting H with Y_j now gives zero on the Y_j(Hh) side modulo W. The same span rank five gives E(H,S(X,a)) = 0.

All coordinate products of W now lie in U*. Induction on a budget-(D+1) derivation keeps every row in U*, because each multiplication starts at degree ≤ D, where U* agrees with W. This proves the intersection needed to descend one budget. The chain bridge and the preceding upper bound give the stated result.

## 5. Finite checks and replay

Run after the earlier checks, with the dependencies from [three.md](three.md) and assertions enabled.

```sh
OPENBLAS_NUM_THREADS=1 python3 four.py
OPENBLAS_NUM_THREADS=1 python3 square.py
python3 square_checks.py
git diff --exit-code -- four.csv square.csv square-bounds.csv
```

* [four.py](four.py) splits by the signs under two disjoint swaps. In odd characteristic the four simultaneous eigenspaces sum directly. For each sign pair the program sums the four images of each selected shift with those signs and retains sorted output pairs, strictly sorted for a minus sign. Stabilizer factors of two or four are invertible. The selected shifts form a swap-stable subset. The mixed spaces are equivalent by exchanging pairs. Full ranks 1,725, 1,400, 1,400 and 1,100 sum to 5,625.
* [square.py](square.py) checks explicit solutions to the anchor system and verifies the relaxed kernel by separate matrix products. Binary64 dot products of nonnegative representatives are exact here since 3,375 × 65,536² is below 2⁵³. FLINT and a separate modular elimination agree on the 50-coefficient response rank 30, span rank 5 and product-equation rank 50. The argument uses the latter two ranks, without requiring surjectivity of the response.
* [square_checks.py](square_checks.py) enumerates local link configurations and checks the last multiplication by explicit exponent addition modulo 2^k at each depth. At most five high holes appear in a local test. They are interchangeable because the construction of a five-set with high holes uses only its low subset. It also checks the tables against the earlier input list.

**Next question.** Can the product-equation argument be formalized over the quotient by U* and the finite ranks certified independently in Lean? At k = 6 the current interval is 21–26. A further descent there would need a separate argument.

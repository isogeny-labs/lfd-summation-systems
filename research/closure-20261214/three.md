# Three shifted blocks give one further descent

This follow-up uses the [budget criterion and notation in #624](README.md). The proposed interval on its eight examples is **21 ≤ LFD ≤ 5k−3** when k ≥ 5 and 2^k divides p−1. At k = 5 only 21 and 22 remain. [All 36 intervals](three-bounds.csv) are conditional on the written specialization of the abstract lemmas. The computations here establish finite matrix facts, not the full last fall degrees.

## The new rows needed

At budget D = n−3, n = 5k, the criterion requires rows of degree n−4. For the first 25 bits we will isolate every leading hole pattern of shapes 1+1+1+1, 2+1+1 and 3+1. Numbers in a shape count missing variables per affected block. The fourth possibility 2+2 and the single-block pattern 4 are unnecessary. At k = 5 the budget is 22, so the initial shifted degree-20 rows and all products leading to degree 21 are legal.

Call the first three summand variables X,Y,Z and leave the final two U,V unshifted. All permutations of the five blocks are allowed by symmetry, checked by the full coefficient transform. Work with the 15³ possible shifts on X,Y,Z, each exponent from 0 through 14. The initial shifted rows still have degree at most 20 as in #624. The weight of an exponent is its binary digit sum.

| Constraint rows | Count | Rank after appending |
|---|---:|---:|
| Weight 11 or 12 in X,Y,Z and U=V=15 | 875 | 875 |
| Weight 12 in X,Y,Z and U of weight three, V=15 | 500 | 1,179 |
| Weight 10 in X,Y,Z with Z=15 and U=V=15 | 200 | 1,379 |

Here U=15 denotes an exponent. The middle constraints also cover V of weight three by symmetry. The only unshifted exponents of weight three are 7, 11, 13 and 14. These two top groups thus cover all terms of total weight 19 or 20. The [rank table](three.csv) is identical across the eight parameter sets.

## Construct the leading rows in increasing order of difficulty

1. **Four separate blocks.** Use the triangular degree-20 construction in #624, then fill a single hole.
2. **Two plus one plus one.** Use the first 875 constraints to select one weight-11 term with weights 3,4,4 and U=V=15, killing all other terms in this first group. The resulting row has degree at most 19. Multiply by the bit of value 16 in U and in V. The selected term now has degree 21 and the prescribed three-block shape. Other terms of degree 19 must belong to the middle group, including its symmetric copies. Any reaching degree 21 has a single hole in each of four blocks. Subtract rows from step 1 to remove them.
3. **Three plus one.** Set the first two groups to zero. In the last group select a term of weights 2,4,4 with Z=15. The rank increment of 200 permits any such unit response. The resulting row has degree at most 18. Multiply by the bit of value 16 in Z, U and V. The selected term reaches degree 21. The X and Y exponents realize arbitrary patterns of three and one holes.

To check contamination in step 3, any other term reaching degree 21 must have started at degree 18 and must lack bit 16 in all three filled blocks. Its five starting weights are each at most four, with total deficit two from 20. If the entire deficit was in X and Y then Z,U,V all had exponent 15, and the term was already excluded by the last group. Otherwise at least one unit of deficit is in Z,U,V. After filling these blocks the hole counts are exactly the two X,Y deficits plus one each in X and Y, together with the three other deficits. Only 2+1+1 and 1+1+1+1 remain. Steps 1 and 2 eliminate these terms without increasing the degree. No term of lower initial degree can contribute.

## Links and depth

Any three holes have an extension in an unused block with one of the three available shapes. For a fixed pair R choose vertices in two different unused blocks. They are adjacent in the link of R. Every other vertex outside R can connect to at least one of them because at least one anchor's block is unused by the three vertices. This proves connectivity. For k > 5 a four-hole set involving higher bits requires at most three low holes. Extend them to an available low pattern, fill the surplus holes, then introduce precisely the required higher bits. The final degree n−4 now exceeds 25, so these extra steps respect the budget. Applying the criterion at s = 3 to the bound in #624 gives the proposed interval.

## Replay and scope

Run from this directory after the checks in README.md, with Python 3.12, NumPy and python-flint 0.9.0 installed. Leave assertions enabled.

```sh
python3 three.py
python3 links.py
git diff --exit-code -- three.csv three-bounds.csv
```

The first script solves two augmented systems with FLINT. For each case it constructs 875 unit responses for the high rows and 200 for the last group with all higher constraints zero. It checks every response by a separate NumPy matrix multiplication. The operands are nonnegative integer representatives. Even 3375 × 65536² is below 2⁵³ so binary64 represents every term and partial sum exactly under ordinary multiply-add accumulation. Independent index checks sample shifts including both endpoints. The second script verifies extension and two-anchor connectivity at each supported depth.

**Next test.** At s = 4, a four-hole set in one block needs an extension of type 4+1 or 5. Before claiming a further descent, test which of those patterns can be isolated with all unwanted higher terms removed. The argument above does not decide that question.

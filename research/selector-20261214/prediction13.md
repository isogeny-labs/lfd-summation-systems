# A lower bound beyond every column prediction at ranks 22–25

In the [saturated column table](saturated22.md) at h=2, every
lift of the keys for ranks 22–25 other than previously ranked
centers has rate at most 24.813341. For its **last three**
keys the stronger upper bound is 24.812264.

The witness below clears this last threshold. A single
witness alone does not determine its rank. In particular its
lower bound falls short of the entry cap 24.812457 at 3.

## A witness for the saturated column comparison

The folded comparison at 13 gives

    24.812264 < 191377/7713 < R(13) < 248140/10000 = 24.814.

Use the [adaptive mesh](eighth_slope.md#integer-interpolation)
at m=768 with 1,066 base rays and 2,490 refined directions.
Use S=5·10⁹ and 60 ordinary steps for the upper comparison,
then [matrix corrections](tenth_slope.md#matrix-corrections-at-9)
for 24 steps followed by six blocks of two, each with a fresh
correction. With P the homogeneous parent and C the child sum,
the [integer check](check_close.cpp) tests positive definiteness
of 248140 P−10000 C before correction and 7713 C−191377 P
after correction. Each side uses 7·2490·2491/2=21,709,065
comparisons. Before narrowing, the differences have magnitude
at most (4·248140+256·10000)m²S < 2⁷⁴. The pilot and checked
narrowing bounds are unchanged. The [independent check](check_prediction13.py)
reconstructs the mesh and checks 2,744 expanded comparisons
on eight rays and 56 direct carry examples through depth four.

```sh
g++ -O3 -march=native -std=c++17 check_close.cpp -o /tmp/close13
/tmp/close13 --prediction13
python3 -B check_prediction13.py
```

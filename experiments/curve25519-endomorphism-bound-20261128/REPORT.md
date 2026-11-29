# Curve25519 non-scalar endomorphism degree bound

## Exact result

Using the [RFC 7748](https://datatracker.ietf.org/doc/html/rfc7748#section-4.1)
group order `8*l`, Curve25519 has trace
`t = p+1-8*l = -221938542218978828286815502327069187962`.
Its Frobenius discriminant `Delta=t^2-4*p` is `-16*n`, where

`n = 16451 * 8312956054562778877481 * 83326725728999296701078628838522133333655224556987`

is squarefree, 253 bits, and congruent to 1 modulo 4. The checker
verifies the three factors as prime using PARI/GP `isprime`. Because
`-n` is 3 modulo 4, the imaginary quadratic field `K=Q(sqrt(-n))`
has maximal order `O_K=Z[sqrt(-n)]`, with fundamental discriminant
`-4*n`. The Frobenius order `Z[pi]` has index two in `O_K`:
`pi=t/2+2*sqrt(-n)`.

Curve25519 is ordinary (`t` is nonzero modulo `p`). By the standard
endomorphism-order theorem, its endomorphism ring lies between
`Z[pi]` and `O_K`; the exact choice is unnecessary here.
Every non-integer element of `O_K` is `a+b*sqrt(-n)` with nonzero
integer `b`, so its norm and endomorphism degree are
`a^2+n*b^2 >= n`. Therefore **every non-scalar Curve25519
endomorphism has algebraic degree at least `n`**, about `2^252`.
This excludes a low-degree GLV-style self-map as the source of a
new, cheaply described symmetry for the proposed five-summand
construction. It does not prove an evaluation-time lower bound:
Frobenius itself has degree `p` but acts trivially on rational points.

The ring inclusion follows from
[Sutherland, Theorem 13.8](https://math.mit.edu/classes/18.783/2021/LectureNotes13.pdf),
and the equality of norm and degree is part of the standard
endomorphism characteristic-polynomial theorem; see
[Sutherland, Lecture 16](https://math.mit.edu/classes/18.783/2021/LectureNotes16.pdf).

## Reproduction

The [protocol](PROTOCOL.md) was frozen before executing the
[checker](check.py). The [raw JSON](endomorphism-bound.json) records
the exact parameters, factors, and SHA-256 hashes. Replay with
`PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-endomorphism-bound-20261128/check.py`
on a host with PARI/GP.

SHA-256: `PROTOCOL.md` `77f7d9d6f307fc968547760c67362ae478f8971a893f9a15816db37990bb317a`;
`check.py` `70281d3880eb6bf049da4941f5f8a7c9e11d0d600340272e8ac3a29e75840ac7`;
`endomorphism-bound.json` `6898a2c1ae82a708c516ea8b0782afcef5f6177ab5ae66bdcbb88aebae3bbfb2`.

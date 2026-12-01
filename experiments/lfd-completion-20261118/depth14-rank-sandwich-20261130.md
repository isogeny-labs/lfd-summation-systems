# Depth-14 input certificates: rank-sandwich and bounded-pair audit

2026-11-30 Pacific / 2026-12-01 UTC. Dedicated lane LFD-DEPTH14-INPUT-CERTIFICATE; PR #158, predecessor #35. Scope: only the original p=65537 and p=163841, k=14, D=6 inputs. No paid compute. Standing: written proof for review; historical receipt reconciliation, not a fresh computation or machine-checked theorem.

## Frozen source and evidence boundary

Default branch snapshot: 414763b2fd7400dc5138dc55823f0aaec699a625. Requirements blob 54c43bed76dd00a1d49d2c35ae0073d1a9d60438. Both input-complete flags remain false. Both identity records and original engine records match the ordered requirements hashes:

| p | symmetric SHA-256 | antisymmetric SHA-256 |
|---|---|---|
| 65537 | eeac52ef422214ffe21d411fa9b6da488de2b63e20871875dbd94e81cb3d8c38 | a58c6c7d982c6f3e1144d8a79223e23aeba34bd965f940ffe8a9182defd0fb24 |
| 163841 | e0c4afd72517d56c3b0f78369ce9aaee4a7872b087cdaf383b4c682e5676c170 | 44a89923b4cee5ef2a831892a83a24f0df98a325fbcbafbc70ec0bb77efde905 |

At the pinned commit, the original text input blobs are c79d3976aa836ccece58c594203937ff5ef7ef92 and adef3d639b3c5c44ca42fa4ec2d1115c2259c474 respectively. Both specify two length-14 chains, no auxiliary variables, D=6, and a single nine-term normalized generator. For b=0 the ordinary S3 polynomial at target abscissa t is

    (x-y)^2 t^2 - 2t(x+y)(xy+a) + (xy-a)^2.

With x^2 and y^2 replaced by their next chain variables, the coefficients in ascending encoded-mask order (0,1,2,16384,16385,16386,32768,32769,32770) are

    (a^2, -2at, t^2, -2at, -2t^2-2a, -2t, t^2, -2t, 1).

These expressions agree with the recorded inputs (a,t)=(1,4271) and (3,73730) modulo their respective primes. The original identity JSONs record the target ordinates 11720 and 28291. This is a symbolic identity/readback check, not an execution of the historical generator.

Under experiments/ic-bounds-k14-independent/, the certcheck-unit-p{p}-k14-D6.json files in pod/ and pod-p163841/ (blobs e83e0a11d53bd6cb07f255a77aeffb8f40259977 and 39677ef8f36af460c6fef3b37d9c3cfc3fb0daf5) each record all_true, rank 448922, all 28 shifts, 73587 low rows, 4120872 checked triples, zero closure failures, and the corresponding two canonical hashes. This establishes the *recorded* upper containment V_6 subset W, not W subset V_6. The independent lift receipts (blobs 8935a78433a7e5da266d0f3c8674e670dbc736ec and 48e2905ceed8c8e992cfd961050c3d28ed61d2c7) also record exactly those ordered hashes in basis.canonical_sha256, files_verified=true and status=done. Both report 1 in the lift. The p=65537 original and replication instance file digests differ; their recorded mathematical parameters and target agree. Do not equate file digests or reconstruct old bytes.

The historical RESULT-unit-p*.md records explicitly state that the stored bases were not archived. No new access to those bytes or fresh replay is claimed. A metadata match is not authentication of past execution. The p=65537 priority prefix and both pruned compact prefixes are separately capped; their original_input_sha256 fields match the corresponding identity records, but the run-input digests differ from the originals because of adjusted budgets. Retain both identities; any future replay must verify the budget-only transformation from actual bytes.

## A smaller sufficient certificate: leading-rank sandwich

Let R be the quotient by the fixed chain relations x_(b,j)^2=x_(b,j+1), x_(b,13)^2=1. Normal monomials are squarefree masks. Order them by (total degree, numeric encoded mask), with larger leading. This is the restriction of graded lex on ordinary monomials with high-index variables first. Let V_D be the least linear subspace containing the normalized input and closed under multiplication by variables on elements of degree strictly below D, followed by chain normalization. Every replayed row in V_D of degree at most D may be multiplied by an ordinary monomial h satisfying deg(h)+deg(row)<=D: successive variable multiplications stay within the degree bound since normalization never increases degree.

**Lemma.** Suppose a row f in V_D has leading mask L. For any squarefree mask M containing L, of weight <=D, h=M xor L gives a row h*f in V_D with leading mask M and the same leading coefficient.

Proof. The leading product has no overlap in the masks, so no carry and no wrap, and has weight |M|. Every other term u in f has either smaller weight or equal weight and smaller encoded mask. If multiplication by h has overlap in any chain, replacing a doubled bit by the next bit (or by 1 at the end) strictly decreases ordinary degree; further carries cannot increase it. Such a term has weight < |M|. In the carry-free case the integer mask adds the same h and retains the weight and lex comparison. Thus no other term can cancel or exceed M. This argument applies to both frozen chain-only inputs, including the high-bit cyclic wrap. It does not assume a Groebner basis.

Let C_j be the number of distinct masks of weight <=j that contain at least one leading mask of an independently replayed row. Choose one such product for each mask. In any nonzero linear combination, the largest leading mask with nonzero coefficient survives. The products are linearly independent. Hence C_j <= dim(V_D intersect M_<=j). No S-pair completeness, explicit RREF of the product family, or full closure of the replayed list is needed for this *lower* certificate.

If an independently validated containing space W for the exact same input has rank r, then C_D=r implies V_D=W by the dimension sandwich. Equality of an independently computed rank with an unrelated or merely reported rank does not suffice. For the historical lifts this argument is conditional on the independently checked containing-space receipt and its binding to the exact basis hashes above; it does not dispense with the requested provenance/replay or replacement-and-lift gate. A full constructive replacement can instead use a certified lower span with an independently certified upper space, then produce a basis and bind the new lift to that basis. The current records do not meet either completion route.

The archived containing-space cumulative profile is (0,0,2,154,4451,73587,448922). Historical coverage counts (not recomputed here):

| p / path | coverage | gap to 448922 |
|---|---:|---:|
| 65537 priority | 302313 | 146609 |
| 65537 pruned compact | 256042 | 192880 |
| 163841 pruned compact | 256020 | 192902 |

The priority count uses the first term in basis.txt.gz; source replay_indexed.rs (blob 10d4fe00381efbb2852df0c9ece189532495e1e3) explicitly sorts its reconstructed row in reverse (degree, mask). However, the old receipt is bound to a verifier source SHA different from the current blob; do not treat inspecting the current source as verification of the historical binary. The replay receipt links the compressed basis hash c36890b1957712255bc1ddcf74bff79ee57475f4240e9c3997bb97bc8882143f to the coverage receipt. A fresh checker must compute every lead from the independently replayed polynomial, not trust serialized order. The pruned counts also require proof-to-output identity verification. These are progress diagnostics, not newly certified lower bounds.

The priority profile's exact-degree counts are (0,0,2,152,4169,43526,254464). At weight <=3 its cumulative coverage is 154, matching the historical upper profile; at higher weights it does not saturate. This suggests scoring the *increment in distinct covered masks* rather than the number of retained compact rows. It does not certify the low-degree slices from the historical counting receipt alone.

## Bounded critical-pair proof audit (separate optional upper certificate)

This resolves the proposed algebraic step in compact-criterion-draft.md as a written argument, subject to independent review. Let H consist of the ordinary chain rules and the monic chain-normal candidate list G. All rules have leading term of maximal total degree. Use a graded lex order extending the normal mask order; the chain rules strictly decrease degree. Let U_D be the ordinary span of all monomial multiples of H whose unreduced total degree is <=D.

For every pair whose leading lcm L has degree <=D, require a standard representation of its S-polynomial using multiples of H with leading monomials strictly below L. Each such multiple automatically has degree <=deg L. Why the finite tests suffice:

* G/G: the ordinary S-polynomial cancels L. Chain normalization only decreases degree, and any subsequent quotient reduction subtracts a multiple with the current leading monomial. If the quotient remainder is zero, lifting these steps and the chain-normalization steps to ordinary polynomials yields the required standard representation.
* G/chain rule, overlapping variable x: because the G leading mask is squarefree, L=x lm(g). The ordinary S-polynomial is xg minus the chain rule multiplied by lm(g)/x. Its chain normal form equals NF_chain(xg). Checking this carry product when deg(g)+1<=D gives the same standard representation. Its terms start strictly below L after cancellation.
* Coprime leading terms (including chain/chain): for monic f,g with leads A,B, the identity S=Bf-Ag=(B-g)f+(f-A)g gives a standard representation strictly below AB=L without any degree increase. This justifies skipping such pairs in a future checker, provided coprimality is on the actual ordinary exponent vectors.

Now let nonzero F in U_D have a representation by admissible multiples. If its largest product leading monomial M exceeds lm(F), the coefficients of all terms with lead M sum to zero. Pick one of these multiples as reference and express the cancelling sum as a sum of differences of pairs with the same lead M. Each difference is (M/L) times an S-polynomial of the corresponding pair (or zero for identical rules). Replace it by its checked standard representation. All new product leading monomials are strictly below M, because the ordinary order is multiplicative. All degrees are <=deg M<=D. This eliminates every term with largest product lead M, not merely one pair. Repeating terminates in the finite bounded monomial set. The final representation has every product degree <=deg(F). Thus F has a degree-bounded standard representation and ordinary division can reduce it to zero without exceeding its own degree.

For a chain-normal element of the quotient image T_D of U_D, its ordinary normal representative also lies in U_D: normalization of each bounded multiple changes it by degree-bounded chain multiples. If its degree is <D, the representation just obtained can be multiplied by any variable, still inside U_D, and chain-normalized. Therefore T_D is closed under the required admissible variable multiplications. If every input has a zero reduction, V_D subset T_D. If additionally each g in G has a verified derivation in V_D, then T_D subset V_D because the chain-rule multiples vanish in the quotient and the remaining multiples are admissible. This proves the proposed equality criterion under these finite conditions without extrapolating an unbounded Groebner basis.

Read against compact_conditions_independent.py (blob 04e2029744f904067f86e243efa5a3b77eb04764): its ordering, explicit carry products and lcm budget match these proof obligations for the chain-only depth14 inputs; its reduction checks the expected leading monomial. It currently intentionally reports closed_check=false even on a finite-condition pass. Both depth14 condition receipts capped with zero pairs checked. No status promotion is justified. An independent mathematical reviewer and code-level custody audit remain required before accepting the criterion in the large-instance pipeline.

## Next bounded iteration

Implement the rank-only check in Rust in an environment with a local compiler. Fuse it with independent replay so each accepted row updates a 499178-bit coverage set using its recomputed lead. Enumerate only supersets of that lead up to weight 6; use separate cumulative per-degree counts and check them against the frozen containing-space profile. Check complete proof/input/basis bindings before reporting counts. Refuse duplicate/invalid mask entries, altered row order or coefficient data that changes the true lead, budget changes other than the declared resource fields, and malformed or truncated evidence. Verify small direct-closure controls including deliberate carry/wrap collisions, forged leading terms, wrong input, and insufficient coverage; a cap must remain a lower diagnostic. Prioritize future derivations by measured new verified coverage (not compact-row count), and retain exact input hashes and existing resource guards. First check whether the historical proof bytes are actually accessible on the authorized local machine; otherwise use a distinct fresh bounded prefix, not a fabricated replay.

No local scientific program ran in this session: container git ls-remote failed DNS resolution of github.com, and rustc, gh and Conductor were absent on PATH. GitHub connector reads and the isolated draft branch were available; the research-KB/lead-atlas service was not exposed and no absence/novelty claim is made. Scope instructions were read from AGENTS.md and CLAUDE.md; no experiment-specific AGENTS.md was returned (404). No paid work, new workflow dispatch, threshold change, or merge was performed. No tests, Rust build, independent review, fresh lift, or completed certificate are claimed. The workspace results index was checked for a matching depth14 result; no new settled result is being registered. Keep the lead open and this note as its checkpoint.

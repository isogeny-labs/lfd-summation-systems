# Sparse carry preflight: exact parity edge counts and cycle support

Lead LFD-ECC2K130-NONGALOIS-COVER only. #320 verified merged; #84/#159/#162/#176/#178 verified merged; exact open lead search empty before tracking #323; main ACTIVE had a released writer. Base 896bd4e6f5ad357061735425d26c119b2196b7ee. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, research/lead/docs/session scoped instructions returned 404. #320 report 96732e6a298c389ae3d6e06f7ee40c83dee7bd47 and checkpoint 07a0f1c97dcce8b5228289e4f848a3bf77f5d0ec; #320 session ae05c87a4cf895f00683954526df9542a1609c4f; #316 checkpoint 1c2d4bd6d7a8849fe4a1e30b4555e4ac7c700f6c; #290 geometry report d6c314cc54aa142d94ae8144a444b3a308f970c8; #176 report and checkpoint read. Research-KB README b4b845e3151e764c7542c0b82c29b13f653b236c and knowledge README 5a3f02c076361882fbf7e94bdd4f0fc264898586 accessible; lead-atlas README returned 404, live catalog query unavailable. Workspace index #260 open draft at admission. No novelty claim.

## Written result: exact support edge census before graph allocation

For a nonzero digit polynomial G reduced modulo 2^k, let a_i and b_i be its minimum and maximum exponent in each coordinate. A closed carry path has c_i in [a_i,b_i], since each cyclic carry is a weighted average of the cyclic digit exponents with positive weights summing to one. Thus trimming the original [0,b_i] box to the coordinate hull preserves every trace, including singleton nonzero monomials. A zero polynomial has zero trace. For c and e in this box, d=(c+e)/2 belongs to the box whenever integral. It follows that the exact count of nonzero matrix entries in the trimmed box is

    E = sum_{e in supp G} product_i #{c_i in [a_i,b_i]: c_i = e_i mod 2}.

Distinct (c,e) cannot lead to the same (c,d), so the formula counts entries, not multiplicities. It must use support *after* coefficient cancellation modulo 2^k. This costs O(r |supp G|), without allocating a matrix or enumerating all pairs of states. The nonzero support graph can be reduced again to edges whose endpoints share a strongly connected component (SCC), preserving every closed walk and hence every trace. Singleton SCCs without a self-loop contribute zero. SCC pruning is exact for support, not a guarantee of nonzero weighted trace: cancellation remains possible. Cross-SCC edges cannot occur in any closed walk.

For a 64-bit CSR representation with u32 destinations, forward+reverse array payload is 16(n+1)+8E bytes. This is an array-payload count, not RSS or a bound on allocator overhead, polynomial construction, DFS scratch, weights or high powers. Graph allocation is withheld if n>200000, E>2000000, or n|supp G|>20000000. Thus the admitted CSR payload is at most 19,200,016 bytes. Polynomial multiplication also has a 20 million input-pair cap per multiplication. These are conservative local preflight choices, not authorization for high-degree evaluation or a replacement for repository resource policy. No random treatments, no timing, no paid compute.

## Frozen implementation

The dependency-free Rust source enumerates the 16 zero-coordinate strata and 8 inclusion-exclusion subsets of the three integral Y equations from #290/#320, for k=2,3 only (256 rows; no high-degree traces). It lifts the binary coefficients to 1, restricts zero coordinates before powering, and reduces coefficients after each multiplication. E/C/D full count and precision k>=4 are not implemented here. Reports support size, trimmed box size, exact edges, CSR payload, cyclic vertices and cyclic edges. Censored graph or polynomial cases remain explicit; zero polynomial is distinct. It builds the graph only inside the caps. SCC is iterative, not recursion-depth dependent.

Hand controls: for G=(1+x)^2 mod4, the trimmed box has 3 vertices, 5 nonzero edges, 3 singleton SCCs, and exactly 3 cyclic edges; for a monomial x^3, the only necessary state is 3 and the only edge a self-loop. For the directed support graph 0->1,1->0,1->2, exactly two vertices and two edges survive. These verify the parity and SCC interpretation by inspection; Rust has five tests including all 31 nonempty subsets of a frozen five-monomial toy panel. No test is claimed executed.

## Reproduction and limitations

Pinned Rust 1.90.0, no dependencies. From repository root:
```sh
d=research/ecc2k130-nongalois-followup/sign-order31-carry-preflight-20261202
RUSTUP_TOOLCHAIN=1.90.0 rustc --edition=2021 --test "$d/preflight.rs" -o /tmp/order31-carry-tests
/tmp/order31-carry-tests
RUSTUP_TOOLCHAIN=1.90.0 rustc --edition=2021 -O "$d/preflight.rs" -o /tmp/order31-carry
/tmp/order31-carry > /tmp/order31-carry-preflight.csv
```
Local rustc/cargo absent (PATH and filesystem search), git ls-remote failed DNS (Could not resolve host github.com). Connector publication path available. No compiled or executed Rust and no actual Y support census yet. No independent review. No new repository CI success claimed. Do not admit high-degree counts solely from support or CSR payload: power fill-in and modular trace algorithms require separate analysis. Independent negative factor remains unresolved.

Run report: GPT-6.2 family; exact serving build, thinking effort, run hash and session ID unavailable, concurrency cap unknown, peak one coordinator; delegation controls unavailable. No paid computation, no seed manifest (deterministic). Bounded writer released upon publication. Prior #84 affine closure, #159 alternative complement constraints, #176 transposition-only endpoint and slack 2(131-gD) unchanged. No target match, transfer, relation yield or performance claim. Next: execute pinned preflight, recover all censored rows, review parity/SCC proof, and choose a bounded trace arm only if resource and review gates permit; otherwise record negative feasibility and choose an independent point-counting method.

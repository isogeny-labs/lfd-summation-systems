# Main integration and hosted CI trigger

The first N12–N40 source batch was published at
`792a3f76437fe9e171d5d90954d606649c12da84`, tree
`c57ad2aa21b067ee48349fb906fb5339538ba8a5`, in PR #370. Its initial base
was the N11 dependency branch. No workflow run was returned for that
source head: the existing CI workflow restricts pull-request events to
`main`. The workflow itself supports manual dispatch, but no dispatch
operation is exposed by the connected GitHub tools.

PR #370 was therefore retargeted to main, retaining the separately
reviewed N11 dependency in its ancestry. PR #365 remains open and ready;
no merge of it is asserted. Latest main was fetched as
`dc4f2feaa050c0180cddd3b52269fb8466cf6ac8`. A depth-limited fetch of 32
commits recovered the common ancestor
`9b313d677011c002027ab7dc9acff8a330581976`; the initial shallow comparison
had correctly reported no available merge base.

The existing Git three-way merge completed without conflicts. It adds the
already merged parity-meter session note, checkpoint and report, and
preserves every other session's ACTIVE line. The complete main delta has
four paths and changes no Lean source, dependency manifest or build
configuration. The read-only N12–N40 exact-source verifier passed again
after this integration, with all 29 modules and 249 answers unchanged.
The imported parity-meter report retains three pre-existing trailing-space
lines from main. Its bytes were not edited; excluding that exact imported
report, the integration patch passes the whitespace check.

The published merge is to retain both the first source head and this exact
main commit as parents. Its ref update triggers the existing main-targeted
PR workflow. Full hosted qualification and canonical receipt adoption are
still pending at this checkpoint; local evidence is not presented as a
hosted result.

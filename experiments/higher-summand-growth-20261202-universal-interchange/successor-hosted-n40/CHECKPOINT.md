# N12–N40 hosted Lean qualification

The original hosted artifact for workflow `47082211687` validates against the
immutable checkout `9a91ddea29e0b8c7d61a8e98463d37492b7a084c` and published head
`d171620cfb1b30aecc3145cf54f1a17b67cde313`. Both have tree
`72e7f57356a200e219f8fb70d056bf465bc4cfa9`. The read-only verification completed
with exit 0 in 6.677 seconds. No canonical output was adopted.

## Actual hosted result

| Check | Observed result |
| --- | --- |
| Lean job `144168805256` | Success; every step passed |
| Default audit | 679 exact declaration/axiom answers |
| Complete module build | 257 targets, 321 Lean source files |
| Every printed axiom audit | 130 source files; 1,421 answers; 1,334 unique declarations |
| N12–N40 component binding | All 29 modules and 249 exact answers match the frozen local inventory |
| Foundational axioms | Subsets of `propext`, `Classical.choice`, `Quot.sound` |
| Jacobian controls | Success |
| Python job `144168805796` | Failed at the saved publication consistency check |
| Aggregate check | Failed because the Python job failed |

The Python consistency report has exactly one failure:
`ic-lean:source_sha256:formal/lakefile.toml`. Its other 458 checks passed.
The failure list exactly matches the old canonical report's stale source hash.
The native higher-summand source-custody and Rust controls passed earlier in the
same job. Later Python steps were skipped after the publication check failed;
this checkpoint does not claim an overall successful workflow.

## Immutable evidence

- Original GitHub artifact ID: `15709099313`, name `lean-audit`.
- Original ZIP: 107,579 bytes; SHA256
  `edab9c2754a683ac2a8ee0bf6ef9b19571505313d7efc394584fd1ed5793421a`.
- ZIP CRC passed, with precisely the six expected canonical/all-module members.
- Original decoded Lean job log: 164,681 UTF-8 bytes; SHA256
  `65d470a19f0dbd08bba123b3eabbd2d9cc827e6e89189f5f942aa7178f08b82b`.
- Original decoded Python job log: 195,984 UTF-8 bytes; SHA256
  `986b9cd4b19aee46f14b0f35325adbae43ca3f5f480577347e357df1e1b14f2a`.
- Authenticated job/artifact metadata: `hosted-metadata.json`, SHA256
  `8b29ee28f00845dff7220bf83886c311347c2620dfe9be527724492c593d2c2b`.
- Full validation receipt: `verified/validation-receipt.json`, SHA256
  `3bb6f23d49d58b5ee7310d908a9443c3831ae021350ac75c2e549cf3a8055cfd`.
- Frozen validator SHA256:
  `6df8a6d08f1ab991aa9f05b2560c1aa9504ee97b349725de16216545b3fc517a`.

The first temporary download URL had expired and returned HTTP 403 without
saving bytes. A fresh authenticated artifact download succeeded with the
original size and SHA256. Temporary capability URLs are not included in this
evidence. The raw job logs preserve the connector's decoded text exactly,
including its original line endings/BOM when present.

The verifier reads the exact tested Git sources, verifies both source inventories,
all ordered build/audit commands and exits, the old canonical axiom answers,
every frozen component source/import/evidence binding, and exact per-file hosted
answers. Current N41–N49 working-tree additions are outside this earlier snapshot.
They are not covered by this checkpoint and require their own final hosted run.

## Reproduction

The exact invocation and exit are recorded in `validation-attempt-1.json`; its
stdout is `validation-attempt-1.log`. The `verified/` directory contains the
original ZIP, metadata, local inventory and raw logs, the six exact ZIP member
bytes, and the complete validation receipt. Validation was read-only with respect
to repository sources and canonical publication outputs.

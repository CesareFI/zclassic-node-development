# ML-KEM768 harness successor qualification

Status: exact one-file successor test passed; lint remains blocked by the hash-PQ ratchet. Independent exact-candidate review, native attestation/submission, maintainer acceptance, and landing are not recorded.

This supplement extends the unchanged published draft and its failure receipt:

- Original draft: [immutable package](https://github.com/CesareFI/zclassic-node-development/tree/e1849f6d51928507400afaa326af5fdd86d58e2f/review-artifacts/worldstream-mlkem768-harness-draft-20261207)
- Original build/lint receipt: [supplement 1](https://github.com/CesareFI/zclassic-node-development/tree/4e86602904ebb87909f2fa7bc7859d045b6b53e1/review-artifacts/worldstream-mlkem768-harness-draft-20261207/supplement-1)
- Separate tcId 564 evidence remains at [its immutable packet](https://github.com/CesareFI/zclassic-node-development/tree/73b380c812284d3dd149c41204bdcf27d4d539cf/review-artifacts/worldstream-slhdsa-tc564-20261207).

## Source identities

| Role | Commit identity | Tree | Changed path |
|---|---|---|---|
| Original ML-KEM base | `450fce031b9af85369f4d22add95b2a2e0b83398` | `cacc8b1714446005c8b1d1e24f6c993a8086b458` | — |
| Separate compiler prerequisite (local commit) | `5616e5144614704d696ef87a74f696e0880ad42a` | `54144847fa4672ec78d6d7aa261f70e163dd755b` | `tests/harness/src/test_fleet_board.c` |
| ML-KEM successor candidate (local commit) | `09ada0e4abfa99b50b9f457522c916dd8a51b706` | `e4fbb7dc3ca2e21a965a2d8bb3819fb8cfa0d38d` | `tests/harness/src/test_mlkem.c` only, relative to its immediate base |

The successor preserves the published test file blob `a24bb6475c4b4143c28a4207ad20c371eeaf2791`. Its patch is 9,579 bytes, SHA-256 `6c99d7a23857059777ed44ec86090f0128a022c8ac9369939e4ca6024b6d6ccf`. Apply `precheck-build-prerequisite.patch`, then `mlkem-contract.patch`, to public base `450fce031b9af85369f4d22add95b2a2e0b83398` to reproduce tree `e4fbb7dc3ca2e21a965a2d8bb3819fb8cfa0d38d`; the base is available at [z23c/z23](https://github.com/z23c/z23/commit/450fce031b9af85369f4d22add95b2a2e0b83398).

The source commit objects are local evidence only and are not included in this publication. The two patches are provided separately for tree reproduction. No Git bundle is published because the local commit metadata did not match the account's verified noreply identity exactly; no commit metadata is silently rewritten here.

The prerequisite patch is a separate 620-byte change, SHA-256 `dfb092372d2da281de266fe4604458570ebc5c7722ddc5252c34e05ff7d0f0d7`.

Public artifact attribution is CesareFI. The package and patches contain no personal email, credentials or private wallet material. No `Signed-off-by` or DCO/Apache receipt is claimed.

## Qualification summary

The separate initializer repair clears GCC 14's `-Werror=missing-braces` failure on unchanged `tests/harness/src/test_fleet_board.c:3711`. On the successor, the registered `test_mlkem` group ran and passed, including the preserved `mlkem_module_main()` test and the six new public-API assertion families. The group count remains one; the six families are not separate registered groups.

`lint-fast` remains red on the exact candidate because `check-hash-pq-only` treats new ML-KEM identifiers as increased named-lattice findings. Its enforcement was not weakened and no baseline was edited. Additional reported `core/noise.c` findings were not attributable to the one-file diff and remain unassigned.

Full commands, exits, counts, previous failures, and limitations are in `qualification.md`. Artifact sizes and SHA-256 values are in `manifest.sha256`.

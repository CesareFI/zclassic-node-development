# ML-KEM768 harness contract — review draft

Status: `OWNER_DIRECTED_DRAFT`; source candidate commit does not exist. This immutable package contains a one-file patch for review, not a native contribution submission or a qualification claim.

## Source identity

- Native card supplied for this work: `05ce1b81611ead136428bb1c92a451b36fd614e32c18631655d17ebd72f08fae`.
- Coordination reference: `98bc92fe352182390990e6704a8e7bf1e529155f3c19d92f3406519d34771ce5`.
- Base commit: `450fce031b9af85369f4d22add95b2a2e0b83398`.
- Base tree: `cacc8b1714446005c8b1d1e24f6c993a8086b458`.
- Changed source path: `tests/harness/src/test_mlkem.c` only.
- Resulting file blob: `a24bb6475c4b4143c28a4207ad20c371eeaf2791`.
- File SHA-256: `6caf43223b00f5d950f2a4776ec0292952bd218fc66eeb1c794b02cf55da5d33`.
- Source candidate commit/tree: **not created**. The base worktree plus this one-file diff is the review object.

The original `mlkem_module_main()` assertion and existing tests are preserved. Public repository attribution uses `CesareFI`; the source was not committed. The native card payload and issuer were not authenticated because native work lookup returned `NODE_UNAVAILABLE`. An earlier local one-file claim was accepted; its lease was not verified as live for these later read-only qualifications.

## Patch

`test_mlkem.patch` is the exact patch from the stated base. It is 9,579 bytes with SHA-256 `6c99d7a23857059777ed44ec86090f0128a022c8ac9369939e4ca6024b6d6ccf`.

## Assertion-family map

1. `harness_mlkem_key_checks`: null, wrong-length, valid, and noncanonical encapsulation keys; null, wrong-length, and valid decapsulation keys.
2. `harness_mlkem_dk_checks`: embedded encapsulation-key tampering and stored `H(ek)` tampering tested independently.
3. `harness_mlkem_keygen_errors`: required-null arguments and failing RNG; each supplied output is prefilled with `0xA5` and checked fully zeroed.
4. `harness_mlkem_encaps_errors`: required-null arguments, wrong/invalid key and failing RNG; each supplied output is checked fully zeroed.
5. `harness_mlkem_decaps_errors`: required-null arguments, wrong lengths and invalid key; supplied shared-secret output is checked fully zeroed.
6. `harness_mlkem_implicit_rejection`: valid round-trip equality and two separately modified ciphertexts; each rejection is repeatable and differs from the valid and other selected secrets.

All material is synthetic and deterministic. The draft uses six helpers in the existing harness group; these are assertion families, not six registered test groups.

## Current qualification and review

- Build: **failed before the ML-KEM group ran**; 0 groups executed. See `qualification.md`.
- Registered tests: **not executed**; no test verdict was produced.
- Lint: **failed**; one of 57 gates failed. The relevant finding includes this draft's `ZCL_MLKEM_ERR_ARGUMENT` identifier. No suppression was applied.
- Independent review: **pending**. The maintainer stated they will bind review and qualification to this exact patch; no review result has been received yet.
- DCO 1.1 / Apache-2.0 contributor attestation: **not verified**. No attestation receipt was present in the checked standard profile and the contribution CLI was unavailable in the admitted worktree. This package does not claim DCO completion and is not submitted as a native contribution. Complete the documented `fleet contrib agree`, `status`, and `verify` procedure before native submission.
- Native card issuer: **unverified**. The supplied card/reference are retained as owner-provided task context, not authenticated board records.
- Tor: the lint command used `ZCL_TOR=stub`; this exercises an offline stub only and provides no evidence of real Tor operation.

## Package contents

- `README.md`: identity, scope, family map, status and limits.
- `qualification.md`: literal commands, outcomes, historical attempts and exact failure accounting.
- `test_mlkem.patch`: exact one-file draft patch.
- `manifest.sha256`: byte counts and SHA-256 values for the three files above.

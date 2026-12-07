# SLH-DSA tcId 564 — separate exact-candidate review packet

Status: review packet for independent review; no independent tcId 564 review or native handoff had been received when this packet was prepared. This packet is separate from the ML-KEM draft.

## Candidate and import identities

- Candidate: `bc4db5966dafe45a572ca14bbc3ee982a028a3fd`.
- Candidate parent / review base: `ff79de90f85de36cc0ba17f961290218d79ebc11`.
- Candidate tree: `c0762260d127daab18690674578a5688ef28bdb9`.
- Bundle prerequisite: `62bd6a603155b3997ef4f925d2fae1a168340c50`.
- Source bundle also carries the stated review base and candidate; `bundle-heads.txt` and `bundle-verify.txt` retain the original bundle evidence.
- At packet preparation, `origin/main` was `5201e9cafaae5ebcff12a0a4e5d072d761dd9d6e`. This candidate is not rebased onto that tip and is offered for exact-source review, not current-main acceptance.
- Changed source paths: `platform/modules/slhdsa/tests/slhdsa_vectors.h` and `platform/modules/slhdsa/tests/test_slhdsa.c`.

## Vector and patch

The vector comes from `usnistgov/ACVP-Server` revision `975de31eb83d87039ec88934fdc47d8c312b892d`, `gen-val/json-files/SLH-DSA-sigGen-FIPS205/internalProjection.json`, tgId 65 / tcId 564, SHAKE-256s external pure hedged mode. `tc564-candidate.patch` is 24,939 bytes, SHA-256 `5f18e97b2f4d4081dd9cfabd08652d9729a7db50dc5a9c7d122fa84f8dbf9fb4`. `tc564-chain.bundle` is 12,674 bytes, SHA-256 `f43b55491d6c6eb4df39b89665cf12ec7456aed45c1fb2c327adb43f99e77578`.

The candidate and base commits retain their original authorship (`CesareFI`); the import prerequisite retains its original author (`Rhett`). Carried commit metadata uses GitHub noreply identities. No commit contains a `Signed-off-by` trailer, and no native DCO/Apache-2.0 attestation receipt is attached. This is a review artifact, not a native contribution submission or DCO claim.

## Result summary

In the final impact run, `test_slhdsa` and `test_slhdsa_envelope` passed. The aggregate command exited 2 with 1,772 selected, 1,757 run, 0 cached, 15 gated, 11 failed, 33 self-skips, 10 environment-unobserved and 1 load-flaky. The receipt emitted no separate passed-group count. Exact command and failed-group list are in `qualification.md`.

The earlier tcId 571 failure was a vector/mode mismatch (`preHash` requested by a pure-only API); it is preserved as trial history. The corrected tcId 564 vector is synthetic public ACVP material. This single-vector result is not FIPS validation, certification, full SLH-DSA qualification, wallet integration or Ironwood network acceptance.

## Files

- `tc564-candidate.patch`: exact candidate diff.
- `tc564-chain.bundle`: supported Git import bundle with its prerequisite.
- `bundle-heads.txt`, `bundle-verify.txt`: retained bundle evidence.
- `qualification.md`: actual command, counts, failures, retries and limits.
- `manifest.sha256`: file sizes and SHA-256 values for the package artifacts.

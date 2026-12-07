# SLH-DSA SHAKE-256s verifier-vector qualification (test-only)

Status: local exact-candidate test and lint passed; the changed-file impact gate failed on build prerequisites. Independent review, native submission, maintainer acceptance and landing are pending.

## Source candidate

- Base: `f228b9641542c377226ab5208c8c3a3501b4d524`
- Candidate: `418ea95aaacbc7b25aee6136b6e61e7dac2d938d`
- Tree: `77f7dbef107d0703a58e3f2fe8119cadf14a33f2`
- Patch: 145,847 bytes, SHA-256 `f1dbb124d7bc0afdb6fc254dd3c4a01a4dd5ebf067a1940796b4b7e0f6035ce0`
- Changed files: `platform/modules/slhdsa/tests/slhdsa_verify_vectors.h`, `platform/modules/slhdsa/tests/test_slhdsa.c`
- The change adds SHAKE-256s to the verifier-vector parser and supplies two test vectors: a valid signature and a modified-signature refusal. It changes no production code.

## Results

1. `make t-list ONLY=slhdsa` — exit 0; registry listed `test_slhdsa` and `test_slhdsa_envelope`.
2. Clean-base run, `make -j4 t-fast-exact ONLY=test_slhdsa T_FAST_EXACT_ARGS="--no-cache --verbose"` — exit 0; 1,793 registered groups total, 1 executed, 0 cached, 1,792 gated, 0 failed, 0 self-skipped, 0 environment-unobserved, 0 load-flaky. The output showed 28 verify vectors for each of SHAKE-128s and SHAKE-192s and no SHAKE-256s verify-vector count.
3. Exact successor tree, same no-cache command — exit 0; same one-group accounting; output showed `acvp verify SHAKE-256s: 2 vectors passed`, in addition to the prior vectors. Test body time was 64.498 s.
4. `make -j4 lint-fast` on the exact candidate — exit 0; all 57 gates passed; precheck reported 0 new failures of 155 gates.
5. `make -j4 agent-verify ONLY=@changed AGENT_VERIFY_BASE=f228b9641542c377226ab5208c8c3a3501b4d524` — exit 2 after 1,349 s. Impact selection was universal (1,777 groups) because the coverage plan reported `unmapped-code-change`. Its t-fast phase exited 2 after 811 s before any `test_parallel` or suite-verdict accounting was written. Do not treat 1,777 selected groups as executed. Executed/cache/failure/skip counts for that phase are NOT OBSERVED.

The impact log listed five failed `test_need_unbuildable_*` labels: `z23kernel`, `z23kernel-identity`, `app-launch-fixture`, `zclassic23`, and `z23`. It also showed an LTO `-Werror=stringop-overread` diagnostic in Sapling key derivation; these are not changed paths and remain unassigned absent further evidence. `proof-lint-prebuild` exited 2 on the same app-launch fixture compiler error. `lint-fast` inside the impact job passed in 70 s.

One bounded base comparison established the app-launch failure: on clean base `f228b964…`, `make -j4 app-launch-fixture` exited 2 with `-Werror=unused-result` at `tests/fixtures/app_launch/fixture_app.c:79` for `(void)read(fd, &byte, 1)`. This source file is byte-identical between base and candidate. The separate kernel/LTO failures have not been independently classified.

## Vector provenance

The candidate header attributes the two SHAKE-256s records to NIST ACVP-Server revision `975de31eb83d87039ec88934fdc47d8c312b892d`, file `gen-val/json-files/SLH-DSA-sigVer-FIPS205/internalProjection.json`, tgId 29 tcIds 399 (valid) and 393 (modified signature). The header reports source-file SHA-256 `a013fc2104f4ed4799d96d51141f65b965969b2cf10646626a021b6d456ce792`. The exact JSON bytes were not independently retrieved in this turn, so treat that file digest and record mapping as reported provenance pending source-byte verification. [Pinned public ACVP file](https://github.com/usnistgov/ACVP-Server/blob/975de31eb83d87039ec88934fdc47d8c312b892d/gen-val/json-files/SLH-DSA-sigVer-FIPS205/internalProjection.json)

## Review and scope limits

- Exact-candidate independent non-author review: pending. Earlier reviews of other SLH-DSA candidates do not approve this diff.
- Native task/contribution submission: pending; no contribution-scoped DCO/Apache receipt is claimed.
- Maintainer acceptance and upstream landing: not established.
- This is two ACVP verification test cases only. It is not a production SLH-DSA implementation audit, certification, wallet-spend result, quantum-resistant money claim, or Ironwood network qualification.

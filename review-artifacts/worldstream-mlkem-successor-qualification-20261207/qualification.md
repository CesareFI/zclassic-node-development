# Exact successor qualification record

## Preserved initial failure

On the original base and unchanged draft, `make -j4 t-fast-exact ONLY=mlkem` exited 2 before the harness ran. One group was selected, zero executed; cache, failed-group, and skipped-group counts were not emitted. GCC 14.2.0 reported `tests/harness/src/test_fleet_board.c:3711:62`, `-Werror=missing-braces` for `{{0}}`. The original retained wrapper did not contain the full compiler argv. A later clean-base run reproduced the same error; its observed compiler was GCC 14.2.0. No ML-KEM assertions ran in either failing attempt.

## Separate compiler prerequisite

The claimed one-line change in `tests/harness/src/test_fleet_board.c` changed `= {{0}};` to `= {0};`. It is a distinct local prerequisite commit `5616e5144614704d696ef87a74f696e0880ad42a`, parent `450fce031b9af85369f4d22add95b2a2e0b83398`, tree `54144847fa4672ec78d6d7aa261f70e163dd755b`.

Commands and results on the prerequisite tree:

```text
make -j4 t-fast-exact ONLY=mlkem -> exit 0
  selected 1; executed 1; cached 0; gated 1771; failed 0;
  self-skipped 0; environment-unobserved 0; load-flaky 0
make -j4 lint-fast -> exit 0
  57 gates passed; precheck 0 new failures of 155
```

The focused group output included the unchanged module suite (key generation 12/12, encapsulation 12/12, valid decapsulation 5/5, implicit-rejection 5/5, key checks 10/10 each, 1,000 round trips, 64 ciphertext flips, failure-path clearing). The command's successful compiler version was not separately captured.

## ML-KEM successor candidate

Candidate `09ada0e4abfa99b50b9f457522c916dd8a51b706`, immediate base `5616e5144614704d696ef87a74f696e0880ad42a`, tree `e4fbb7dc3ca2e21a965a2d8bb3819fb8cfa0d38d`. This is a local commit identity; the candidate commit changes only `tests/harness/src/test_mlkem.c`, and the tested tree was identical before commit.

Literal command and result:

```text
make -j4 t-fast-exact ONLY=mlkem -> exit 0
  1772 total; selected/executed 1; cached 0; gated 1771;
  failed 0; self-skipped 0; environment-unobserved 0; load-flaky 0
```

The registered `test_mlkem` group passed in 0.323 seconds after the admitted full object rebuild. The body executed the existing `mlkem_module_main()` assertions plus checks for key validation, independent embedded-key/hash tampering, output clearing on keygen/encapsulation/decapsulation errors, RNG errors, and deterministic implicit rejection for two altered ciphertexts. The harness reports one registered group, not six.

Required lint command on the exact candidate:

```text
env ZCL_TOR=stub make -j4 lint-fast -> exit 2
  57 gates; 56 passed; 1 failed (`check-hash-pq-only`);
  precheck skipped after fast-subset failure; cache count not emitted
```

The checker self-test passed. Its source pattern matches the complete token `ZCL_MLKEM_ERR_ARGUMENT` as a named ML-KEM occurrence, then compares per-path counts to the merge-base ratchet. This new test necessarily adds such API identifiers, so the finding is expected under the current literal ratchet; it is not evidence that the enum or cryptographic policy is wrong, and it is not a scanner parser defect. The gate remains mandatory. Any baseline/policy adjustment needs a separate reviewed scope; none was made.

The same failure output listed `core/noise.c` findings for `mlkem_keygen` and `mlkem_encaps`. They are outside the candidate diff and were not assigned to this change. The tested checkout did not contain that reported path under that name; their source mapping remains unresolved.

`ZCL_TOR=stub` applied only to lint and supplies no evidence of real Tor behavior. No Tor network operation was tested.

## Other evidence and limits

- The earlier lint result on the original draft remains separate: exit 2, 56/57 gates passed, `check-hash-pq-only` failed and precheck was skipped.
- The published original draft and failure supplements remain unchanged.
- No independent exact-candidate review or maintainer review response was observed. The maintainer's earlier statement accepted the draft before qualification; it is not an exact-candidate review.
- The installed `z23` executable needed for `fleet contrib status/verify` was absent. The available `z23-dev` command registry did not expose those contribution leaves. No contribution-scoped DCO/Apache receipt was verified. The documented contributor action is `build/bin/z23 fleet contrib agree --name="Your Name" --accept_apache_2_0=true`, followed by `build/bin/z23 fleet contrib status` and `build/bin/z23 fleet contrib verify --file="$RECEIPT_PATH"`. It records the contributor's DCO authorship/right-to-submit statement and perpetual Apache-2.0 copyright/patent grant. This action must be performed by the contributor; no attestation is claimed here.
- The local source commit objects are not included in this evidence publication. Their commit metadata did not match the account's previously verified noreply identity exactly, so no Git bundle containing them is exposed. The separately published patches reproduce the source tree; no commit metadata is silently rewritten. The public artifact commit itself is authored under CesareFI and its metadata was checked against the previously verified account identity.
- No exact Kimi private experiment package, expected receipts, or recipient-worker acknowledgement was present in the retained intake or latest public correspondence. No older fixture was substituted; independent replay and physical two-host behavior remain NOT RUN.
- This harness result does not verify production ML-KEM correctness, a wallet payment, SLH-DSA wallet authorization, a shielded proof, quantum-safe ownership, or Ironwood network acceptance.

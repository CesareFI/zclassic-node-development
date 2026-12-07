# Qualification record

Source base: `450fce031b9af85369f4d22add95b2a2e0b83398` (tree `cacc8b1714446005c8b1d1e24f6c993a8086b458`). Draft file blob: `a24bb6475c4b4143c28a4207ad20c371eeaf2791`. No source commit was created. Commands ran through the admitted non-root worker using four allocated CPUs. No source was changed after the recorded runs.

## Maintainer-specified offline recipes

### Exact registered test selection

Command:

```sh
make -j4 t-fast-exact ONLY=mlkem
```

Exit: **2** (worker elapsed 46 s). The selector resolved to the exact registered set `test_mlkem`. The harness runner did not start: compilation stopped in unchanged, out-of-scope `tests/harness/src/test_fleet_board.c:3711`, where `-Werror=missing-braces` rejects `struct fb_pull_thread_case tests[FB_PULL_TEST_THREADS] = {{0}};`.

Accounting: 1 registered group selected; 0 executed; cached, failed-group and skipped-group counts were not emitted. This is a build/pre-run failure, not a failed ML-KEM assertion and not a test pass.

### Lint

Command:

```sh
env ZCL_TOR=stub make -j4 lint-fast
```

Exit: **2** (worker elapsed 34 s). Lint reported 57 gates: 56 passed, 1 failed, 0 cached reported. Failed gate: `check-hash-pq-only`. It reported findings for `core/noise.c` (`mlkem_keygen`, `mlkem_encaps`) and a finding in this card's `tests/harness/src/test_mlkem.c` (`ZCL_MLKEM_ERR_ARGUMENT`). The gate's own adversarial self-test passed. The downstream precheck was skipped after the fast subset failed; no separate precheck verdict was produced. No allowed-scope fix or suppression was made.

`ZCL_TOR=stub` was scoped to this lint invocation. The build output states that this is an offline Tor stub; it cannot reach onion services and does not qualify real Tor behavior.

## Preserved earlier attempts

- `make t-fast ONLY=mlkem`: exit **2** before the registered runner; selected `test_mlkem`, 0 groups executed. The same unrelated `test_fleet_board.c:3711` missing-braces compilation error occurred. The worker receipt was 199 s and no `build/test-verdict.json` was produced. The recipe also printed `/bin/sh: 2: @set: not found` before continuing to the compiler failure. Cache, failed-group and skipped-group counts were not emitted.
- `make lint-fast` without `ZCL_TOR=stub`: exit **2**; 57 gates, 56 passed and 1 failed in 26.854 s, with 8 lint jobs. `check-hash-pq-only` reported `core/noise.c` findings and the new `tests/harness/src/test_mlkem.c` `ZCL_MLKEM_ERR_ARGUMENT` finding. The gate's internal self-test passed; the downstream precheck was skipped. No lint cache count was emitted.

These are separate attempts on the same unchanged source draft. Neither ran the ML-KEM registered assertions. The later exact commands retain the same out-of-scope compile and hash-PQ lint blockers.

## Review and provenance status

- Independent non-author review: pending; no exact-patch review receipt has been received.
- Maintainer qualification: offered for this exact draft, not yet returned.
- Native card/issuer authentication: unverified (`NODE_UNAVAILABLE` from the native work lookup). This does not imply a daemon is required for the offline recipes.
- Local file claim: a previous one-file `dev.agent.claim` was accepted for `tests/harness/src/test_mlkem.c`; the current lease was not verified live during these read-only runs.
- DCO 1.1 / Apache-2.0: no verified contributor-attestation receipt. No new agreement or signing key was created. This package is therefore a review draft, not a native contribution submission.
- Manual complexity estimate and ASCII observations are separate from lint. They do not change the failed lint verdict.

## Limits

The ML-KEM contract assertions have not executed. Build and lint have not passed. No source candidate commit/tree or native submission exists. The package does not establish ML-KEM implementation correctness, independent review, real Tor operation, or maintainer acceptance.

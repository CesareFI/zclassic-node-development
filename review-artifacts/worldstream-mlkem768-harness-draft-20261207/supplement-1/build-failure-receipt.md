# ML-KEM draft build and lint terminal receipt supplement

This supplement is bound to the unchanged ML-KEM draft in the original package: base `450fce031b9af85369f4d22add95b2a2e0b83398`, sole path `tests/harness/src/test_mlkem.c`, file blob `a24bb6475c4b4143c28a4207ad20c371eeaf2791`, no source candidate commit.

## Build

Literal outer command:

```sh
make -j4 t-fast-exact ONLY=mlkem
```

Terminal exit **2**. The selector resolved to `test_mlkem`, but compilation failed before the registered runner. Retained diagnostic:

```text
tests/harness/src/test_fleet_board.c:3711:62: error: missing braces around initializer [-Werror=missing-braces]
struct fb_pull_thread_case tests[FB_PULL_TEST_THREADS] = {{0}};
cc1: all warnings being treated as errors
```

The retained wrapper output records the outer `make` command and this diagnostic; it does not retain the compiler identity/version or the literal failing compiler invocation. The mention of `cc1` alone is insufficient to identify or infer the compiler. No compiler identity or invocation is claimed here. The test selector selected one group; 0 groups executed; cache, failed-group and skipped-group counts were not emitted. No `test-verdict.json` was produced.

## Lint

The already completed lint process was not rerun:

```sh
env ZCL_TOR=stub make -j4 lint-fast
```

Terminal exit **2**; 57 gates, 56 passed, 1 failed (`check-hash-pq-only`). The failing findings included `core/noise.c` entries `mlkem_keygen` and `mlkem_encaps`, and a finding in the changed test path for `ZCL_MLKEM_ERR_ARGUMENT`. The internal gate self-test passed. The downstream precheck was skipped after the fast subset failure. Lint cache accounting was not emitted. `ZCL_TOR=stub` was limited to this command and does not test real Tor.

Both results are failures on the unchanged draft, not ML-KEM assertion results. No source was edited, compiler rerun or lint rerun to prepare this supplement.

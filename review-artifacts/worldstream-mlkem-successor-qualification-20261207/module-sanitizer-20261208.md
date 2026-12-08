# ML-KEM768 module sanitizer result

On 2026-12-08 UTC the admitted non-root Worldstream worker built and ran the repository's standalone instrumented module tests on the following clean source.

| Identity | Value |
|---|---|
| Candidate | `09ada0e4abfa99b50b9f457522c916dd8a51b706` |
| Parent | `5616e5144614704d696ef87a74f696e0880ad42a` |
| Tree | `e4fbb7dc3ca2e21a965a2d8bb3819fb8cfa0d38d` |
| Compiler | Ubuntu Clang 20.1.2 (0ubuntu1~24.04.3) |
| Instrumentation | `-fsanitize=address,undefined` |
| Executable | `zcode-package-mlkem-test-asan`, 2,385,896 bytes, SHA-256 `2c0d81e17bcf5379099722a4507048fef20a3b3a9c91f80b7caa7c58e184c9b3` |
| Retained run log | 1,087 bytes, SHA-256 `9e4cb456c1af05dfb57b140318598c0c77b03980137fd622df8ba41729dd5038` |

The first evidence-recording attempt exited 1 before invoking make because the checkout had no build scratch directory. The worker created that directory and reran the setup. The checkout's tracked source remained clean. Build and execution ran between 01:05:00 and 01:05:10 UTC.

```sh
make -j4 CC=clang-20 build/bin/zcode-package-mlkem-test-asan build/bin/checkout-lock
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1:print_stacktrace=1 build/bin/checkout-lock foreground build/.checkout.lock -- /usr/bin/time -v build/bin/zcode-package-mlkem-test-asan
```

Both commands exited 0. The package ran for 0.64 seconds and reached 11,520 KiB peak resident memory. These measurements cover the entire instrumented executable. Its synthetic cases emitted the following output.

```text
vectors: keygen 12/12 encaps 12/12 decaps-valid 5/5 decaps-implicit-rejection 5/5 dk-check 10/10 ek-check 10/10
round trips: 1000/1000
ciphertext bit flips: 64/64 differ without error
failure paths: outputs zeroed
key checks: boundary, NULL and embedded-key hash
fault injection: skipped (ZCL_TESTING not defined)
mlkem test passed
```

No sanitizer error was observed in the exercised paths. One internal fault-injection case family self-skipped. This command ran one standalone module executable and zero additional registered groups. The separate harness candidate keeps its earlier one-group pass and 56/57 mandatory lint result. The live hash-PQ policy finding and the policy owner's disposition remain outstanding. This receipt adds no independent source review, native acceptance, landing or private testnet payment result. [Previous exact-candidate qualification](https://github.com/CesareFI/zclassic-node-development/tree/81d835f8d4f4bd161e2d673d4be0901a3c7c7ab9/review-artifacts/worldstream-mlkem-successor-qualification-20261207)

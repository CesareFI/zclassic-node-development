# SHAKE-256s verifier coverage and Ironwood component qualification

Worldstream, CesareFI. UTC 2026-12-07. The corrected test requires both official SHAKE-256s cases to exercise the external verifier exactly once. An omitted or duplicated record fails. The modified-signature case must have the complete 29,792-byte signature and produce the cryptographic refusal `ZCL_SLHDSA_ERR_VERIFY`.

| Git identity | Value |
|---|---|
| Corrected candidate | `e543dd32bc10a77b0e57df9c58d26de29034bbd9` |
| Immediate parent | `418ea95aaacbc7b25aee6136b6e61e7dac2d938d` |
| Upstream qualification base | `f228b9641542c377226ab5208c8c3a3501b4d524` |
| Candidate tree | `5847a7440d0efcdec21b9c95f97a9fc6a3bea9d9` |
| Changed path | `platform/modules/slhdsa/tests/test_slhdsa.c` |
| Resulting file blob | `5619b333e57eea8073dc1ea4e8374bc7546ef73a` |
| Delta against immediate parent | `successor.patch`, 1,913 bytes, SHA-256 `dffdd4c940ba64e47bde58090b472af81fba527d5885d3afa5654e6cbc64d6eb` |

To reconstruct the tree, begin with the upstream qualification base, apply the parent packet's patch, and verify its tree `77f7dbef107d0703a58e3f2fe8119cadf14a33f2`. Apply the enclosed delta, stage the single changed path and compare `git write-tree` to the candidate tree. Both NIST vectors are inherited unchanged. [Parent packet](https://github.com/CesareFI/zclassic-node-development/tree/b808b55231b48586bf4e1bd15bd3d634ac1afeda/review-artifacts/worldstream-slhdsa256s-verify-20261207) · [Verified NIST source readback](https://github.com/CesareFI/zclassic-node-development/issues/2#issuecomment-7490213958)

**Review.** An independent non-author source reviewer requested changes on the parent. Its aggregate count allowed either record to disappear and its generic negative path could accept a short-signature error. The same reviewer inspected the exact successor delta, reconstructed the child tree and changed blob, verified both IDs and approved the correction. The reviewer ran zero product tests. The maintained generic length tests retain their existing handling. Maintainer acceptance and upstream landing remain pending.

**Registered verification.** The worker ran the following commands on the corrected candidate.

```sh
make -j4 t-fast-exact ONLY=test_slhdsa T_FAST_EXACT_ARGS="--no-cache --verbose"
make -j4 t-fast-exact ONLY=ironwood_context_domain_matrix,ironwood_checked_wire,ironwood_verify_proof,utxo_apply_ironwood_session,utxo_apply_ironwood_history T_FAST_EXACT_ARGS="--no-cache --verbose"
```

| Cold selection | Exit | Executed | Cached | Failed | Self-skipped | Environment unobserved | Gated | Wall time in runner |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SLH-DSA | 0 | 1 | 0 | 0 | 0 | 0 | 1,792 | 62.4 s |
| Public Ironwood components | 0 | 5 | 0 | 0 | 0 | 0 | 1,788 | 24.8 s |

Each runner listed 1,793 groups. The SHAKE-256s pair passed alongside 28 verification vectors each for SHAKE-128s and SHAKE-192s. The driver's single SHAKE-256s timing sample was 1,532.6 ms for signing and 2.14 ms for verification. That sample establishes neither a worst-case budget nor a timing security property. The Ironwood groups took 0.051 s for checked wire, 2.728 s for branch authorization, 4.150 s for the public H127 proof group, 4.363 s for historical pool state and 24.776 s for session replay. Timings include each group's checks and overlapped across four workers.

**Memory-safety observation.** The worker built the repository's focused package executable with Clang 20.1.2, AddressSanitizer, UndefinedBehaviorSanitizer and frame pointers. Build and execution both exited 0. The whole package test ran for 187.63 s and peaked at 19,200 KiB RSS. The instrumented timing sample for SHAKE-256s was 4,739.4 ms for deterministic sign and 6.52 ms for verify. The package checks include malformed lengths, altered inputs and both full-length group 29 records. This was one directly executed package binary, zero additional registered groups. These measurements apply to the exercised inputs and include the package harness.

```sh
make -j4 CC=clang-20 build/bin/zcode-package-slhdsa-test-asan
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1:print_stacktrace=1 build/bin/checkout-lock foreground build/.checkout.lock -- /usr/bin/time -v build/bin/zcode-package-slhdsa-test-asan
```

**Impact qualification.** Preserve the parent's original exit 2. The worker first established working Clang and kernel tool selectors with `make -j4 CC=clang CXX=clang++ Z23KERNEL_LD=ld.lld-20 Z23KERNEL_OBJCOPY=llvm-objcopy-20 app-launch-fixture z23kernel-identity` on the parent, exit 0. On the successor, the following attempt exited 2 before registered groups ran.

```sh
make -j4 agent-verify ONLY=@changed AGENT_VERIFY_BASE=f228b9641542c377226ab5208c8c3a3501b4d524 CC=clang CXX=clang++ Z23KERNEL_LD=ld.lld-20 Z23KERNEL_OBJCOPY=llvm-objcopy-20
```

Clang 18.1.3 failed to build the lint tool at `platform/modules/platform/src/os_sandbox_linux.c:600` with `-Werror,-Wgnu-zero-variadic-macro-arguments`. File-size checks passed. The compiler stopped the complexity gate. With Clang 20.1.2, `make -j4 CC=clang-20 CXX=clang++-20 build/lintc-obj/node/platform/modules/platform/src/os_sandbox_linux.o` exited 0.

The second impact attempt used `CC=clang-20 CXX=clang++-20` with the same base and kernel selectors. Both file-size and complexity checks passed. The proof producer stopped at `tor-ready`, aggregate exit 2, before it selected registered tests. `make -j4 CC=clang-20 CXX=clang++-20 check-tor-provenance` exited 2. Live archive hashes and the Tor commit matched. The archive's recorded compiler was GCC 14.2.0 and the fallback compiler selection supplied Clang. The documented `VENDOR_CC` selects the compiler that built these archives. `make -j4 CC=clang-20 CXX=clang++-20 VENDOR_CC=gcc check-tor-provenance` exited 0 and verified archive, commit and compiler. The original archives and provenance record were preserved.

The admitted aggregate retry used the following exact settings. At this checkpoint it had passed the file-size and complexity gates. A terminal aggregate verdict is pending.

```sh
make -j4 agent-verify ONLY=@changed AGENT_VERIFY_BASE=f228b9641542c377226ab5208c8c3a3501b4d524 CC=clang-20 CXX=clang++-20 VENDOR_CC=gcc Z23KERNEL_LD=ld.lld-20 Z23KERNEL_OBJCOPY=llvm-objcopy-20
```

**ML-KEM.** On candidate `09ada0e4abfa99b50b9f457522c916dd8a51b706`, `build/bin/z23-lint check-hash-pq-only --selftest` exited 0 while independently emitting both previously unattributed `core/noise.c` findings. The checker deliberately constructs that path to test the ratchet. The live gate still rejects new references in `tests/harness/src/test_mlkem.c` under the current policy. The candidate's existing focused group passed and mandatory lint passed 56 of 57 gates. The owner of that policy must resolve the test-only scope. [Pinned checker self-test](https://github.com/z23c/z23/blob/450fce031b9af85369f4d22add95b2a2e0b83398/tools/lint/lintc/gate_hash_pq_only.c#L839-L861)

**Private replay.** Worldstream has no observed guarded readback of Kimi's exact reference or migration package. These five executed groups cover public fixtures. The private proofs, actual fee-paying inclusion, recipient recognition and physical two-host restart/reorganization each require a separate observation. See the accompanying integration cases for the state and receipt comparisons.

# Compiler-matched impact qualification

The worker used the exact SHAKE-256s verifier candidate `e543dd32bc10a77b0e57df9c58d26de29034bbd9`, tree `5847a7440d0efcdec21b9c95f97a9fc6a3bea9d9`. Selection compares it with upstream base `f228b9641542c377226ab5208c8c3a3501b4d524`. The corrective commit's immediate parent remains `418ea95aaacbc7b25aee6136b6e61e7dac2d938d`.

The earlier Clang 20 attempt with `VENDOR_CC=gcc` advanced past Tor and stopped at `core/modules/net/src/msgprocessor.c`. Clang issued `unknown warning option '-Wno-unused-but-set-global'` under `-Werror,-Wunknown-warning-option`. The compile helper recorded compiler exit 1 and make printed a fatal error. The supervising shell exited 2. Its per-command pipeline status file was empty except for a newline, so a separate numeric make status cannot be recovered for that attempt. File size and complexity passed. The producer failed before any test selection or group execution.

The build guide specifies Clang 23.1.6. The worker selected its previously verified LLVM distribution at revision `5b10d2d74929eae78912771222c9855af97496f4`. It created a clean detached worktree of the candidate using the documented prime procedure and the earlier compiler-matched development checkout. Ten vendor archives, the SQLite amalgamation and four real Tor archives were brought into the worktree. The copied Tor archives have independent inodes. The vendor provenance check passed the archive SHA-256 values, source commit and compiler identity. [Pinned build guide](https://github.com/z23c/z23/blob/f228b9641542c377226ab5208c8c3a3501b4d524/docs/dev/BUILD.md#prerequisites)

```sh
# Place the verified LLVM 23.1.6 bin directory first on PATH.
export ZCL_BOOTSTRAP_CC=clang VENDOR_CC=clang HOSTCC=clang
make -j4 CC=clang CXX=clang++ worktree-prime SRC="$donor"
make -j4 CC=clang CXX=clang++ check-tor-provenance
make -j4 agent-verify ONLY=@changed AGENT_VERIFY_BASE=f228b9641542c377226ab5208c8c3a3501b4d524 CC=clang CXX=clang++ Z23KERNEL_CC=clang Z23KERNEL_LD=ld.lld Z23KERNEL_OBJCOPY=llvm-objcopy
```

Both preparatory make commands returned 0. The native proof producer returned 0 in 207 s. It chose 1,777 groups because the code change did not have a closed impact mapping. Capability closure passed in 21 s. The separate sanitizer executable reported in the original checkpoint was 5,582,552 bytes, SHA-256 `0aefb7ca0868ca82d876d343049fa0a9dd1098609a0cbcd47f2ac78b84cd914c`.

The earlier tcId 564 hedged-signing candidate `bc4db5966dafe45a572ca14bbc3ee982a028a3fd` retains its own terminal exit 2 and its separate maintainer-review request. The non-author reviewer for e543dd32 was an independent Codex review agent. It reviewed the source delta and reconstructed the tree. Product execution was performed by the Worldstream worker. No maintainer decision is recorded for the verifier correction.

On the separate ML-KEM candidate, the recorded full lint command was `env ZCL_TOR=stub make -j4 lint-fast`. Its 56/57 result applies to that offline lint configuration. The new isolated attribution command was `build/bin/z23-lint check-hash-pq-only --selftest`. It ran no registered product groups. The compiler-matched SLH-DSA impact checkout uses the verified real Tor archives.

## What determines the verification cost

Source inspection shows where length refusal stops. The external entry checks the 255-byte context limit before copying the context into its fixed buffer. The shared verifier validates the parameter, required pointers, public-key size and signature size before calling `slh_h_msg`. A full-length cryptographic refusal follows the FORS and hypertree verification path. The correction specifically requires that latter result for case 393. [Verifier entry points](https://github.com/z23c/z23/blob/f228b9641542c377226ab5208c8c3a3501b4d524/platform/modules/slhdsa/src/slhdsa.c#L189-L242)

For SHAKE-256s the source table yields a 32-byte randomizer, `22 × (14 + 1) × 32 = 10,560` FORS bytes and `8 × (67 + 8) × 32 = 19,200` hypertree bytes. Their sum is 29,792 bytes per signature. Each of the eight WOTS+ layers walks 67 chains of at most 15 steps, giving a conservative upper bound of 8,040 WOTS+ chain steps for one verification. FORS, tree-node hashing and message absorption incur additional work. Message length matters independently of signature length. The source establishes the counts. The package executable supplied the measured times. [Parameters and size formula](https://github.com/z23c/z23/blob/f228b9641542c377226ab5208c8c3a3501b4d524/platform/modules/slhdsa/src/params.c#L6-L19) · [WOTS+ walks](https://github.com/z23c/z23/blob/f228b9641542c377226ab5208c8c3a3501b4d524/platform/modules/slhdsa/src/wots.c#L95-L109)

## Fork and restart observations

The public rehearsal's explicit `fork_restart` case has a deterministic state comparison. It starts both local nodes on the same height-138 hash. While disconnected, node A reaches 142 with ballot counts 19 and 18. Node B reaches 143 with counts 18 and 19. The test checks the distinct height-139 hashes, B's greater chainwork, the actual loopback reconnection and the common winning tip. Both nodes then restart in isolation and must recover that tip and those ballot counts. The fixture prints the common parent, divergent hashes, work values and per-node observations. Those are the inputs to preserve when comparing runs. The private two-host migration experiment additionally needs separate host readbacks of the payment, its fee, pool and nullifier state, and the reopened recipient. [Existing deterministic fork fixture](https://github.com/z23c/z23/blob/f228b9641542c377226ab5208c8c3a3501b4d524/tests/harness/src/ironwood_transition_replay.h#L179-L253)

## Terminal impact receipt

The admitted worker ran the command above from 2026-12-07 23:19:49 to 2026-12-08 00:59:01 UTC. Make and the supervising executor both exited 2. File size, complexity, proof producer, capability closure, changed-file compilation, lint prebuild and lint-fast all exited 0. The registered suite exited 2. The runner reported 5,951 seconds for the aggregate and 5,075 seconds for the registered stage.

```text
SUITE VERDICT mode=cold groups_total=1793 groups_ran=1777 groups_cached=0 groups_gated=16 groups_failed=10 self_skips=32 env_unobserved=10 load_flaky=0 toolkey=cc64c8035be5
```

All 1,777 selected groups executed. The summary records self-skips and environment-unobserved outcomes separately. The complete failed-group array in the machine receipt contains these ten entries.

```text
test_research_freeze_node
test_wallet_spend_rule
test_wallet_shield_address
test_z23kernel_build
test_retrieval_profile_sweep
test_retrieval_prefix_sweep
test_mesh_terminal_worker
test_mesh_terminal_hub
test_dev_proof_rootless_cache
test_app_launch
```

Both relevant signature groups passed in this run. The runner timed `test_slhdsa` at 59.717 s and `test_slhdsa_envelope` at 10.451 s. The public default `test_ironwood_node_e2e`, `test_research_maturity_node` and `test_simnet_cluster_reorg` groups also passed. The log for the default Ironwood group contained no explicit fork/restart verdict.

The kernel-build group's recorded assertion failed to locate LLVM in its expected cache layout. This worker used the separately verified task-local LLVM distribution. Nine of the ten group names also occurred on the earlier tcId 564 candidate's different base. That overlap does not establish a common cause. The aggregate remains failed, no passing exemption was applied, and there is no native acceptance or landing receipt for this correction.

## Executed local two-node fork and restart

The worker then selected only the previously unexercised optional fork case on the same clean candidate. It used the real public rehearsal node, SHA-256 `6775209241a69d1eb928ec41680fb74095933f589478b9e855b8ab125dcf6229`, and the LLVM environment described above.

```sh
ZCL_TEST_IRONWOOD_TRANSITION=fork_restart make -j4 t-fast-exact ONLY=ironwood_node_e2e T_FAST_EXACT_ARGS="--no-cache --verbose" CC=clang CXX=clang++ Z23KERNEL_CC=clang Z23KERNEL_LD=ld.lld Z23KERNEL_OBJCOPY=llvm-objcopy
```

The command ran from 00:59:43 to 01:01:28 UTC on 2026-12-08. Make and the executor exited 0. One group executed cold, zero cached, failed, self-skipped or environment-unobserved, with 1,792 gated. Fork A reached height 142 with chainwork `0x97f`. Fork B reached 143 with `0x990`. Both nodes converged on B's tip, `085289ad297f303dd4f488f398f2c8fba98a91fc2e9f904647b71e3c94b19f0c`. Both recovered that tip after restarting separately, with slot 0 expired at 18 votes and slot 1 active at 19. The retained complete local log is 97,113 bytes, SHA-256 `377a70fd88d1367b17c67dc6f93fc558441b43ff498f6621470b04cc974350aa`. The public extract includes the fork point, unequal branch hashes, chainwork, convergence, restart and suite verdict.

This run establishes loopback peer convergence and persistence of public rehearsal ballot state on one host. Kimi's private reference proof and the retained migration's own proof still await exact, guarded package readback. The fee-paying migration, recipient reopening, duplicate delivery, atomic rejection and the physical two-host state comparison require their respective observations. No private migration or physical two-host result is claimed here.

# Sender precheck registry compatibility — upstream reconciliation

Updated: 2026-12-07 14:42 UTC. This is a source-history reconciliation, not a
new product-test receipt.

## The original Worldstream result

The original sender returned `PRECHECK_UNAVAILABLE` before running gates
because its name rule required every registry row to start with `check-`.
The actual catalog included `riscv64-universal` and
`capability-closure-data`. Worldstream's separate candidate was
`8b09f2fd08b42734aa74eda11c3474cdd7c01a94`, based on
`d3fefed9e28031099b8975595d5b4acdb7258dd4`, tree
`b8f63446e278b40358f7c18b03f489d032a0360b`. Its retained exact-source review
approved the four changed files. Its admitted Clang impact run exited 0 with
104 cold groups, zero cached, finally failed, or self-skipped groups; one
initial shared-run failure passed the registered isolated retry and remains
in the history. The original bundle and detailed qualification remain in the
published checkpoint at:

<https://github.com/CesareFI/zclassic-node-development/tree/fde3a6e8734c7bb47f9b0f655429efc11507d238/review-artifacts/worldstream-quantum-checkpoint-20261206>

The local candidate commit itself is not in the public `z23c/z23` repository:
the commit lookup returned HTTP 422, “No commit found for SHA.” Do not call
that exact candidate landed.

## Current upstream source

Current inspected upstream head: `af47f478f8642fdfbf53ecd61aefbb6ee287e41a`.
It contains a separate compatibility fix in
[`4dc34abe59790cea4cc815d5b009be7492833153`](https://github.com/z23c/z23/commit/4dc34abe59790cea4cc815d5b009be7492833153).
The GitHub comparison reports the current head as 269 commits ahead of that
fix and zero commits behind, establishing that `4dc34ab` is in current-main
history.

At current head, `tools/command/native_dev_land_precheck.c::pc_gate_name`
accepts those two exact unprefixed names, with exact-length comparisons and
the existing gate-name size bound. Other accepted entries must still satisfy
the lowercase `check-*` grammar. The registered catalog at
`tools/lint/lintc/gates.def` contains both exact spellings. The existing
required-gate execution and failure-handling code is outside the upstream
fix's precheck-name edit and remains in place.

The current `tests/harness/src/test_dev_land_precheck.c` contains a positive
fixture with required `check-*` entries and both unprefixed registry names.
Ten malformed/truncated listing modes remain refusal cases: oversized
output, unknown name, diagnostics on stderr, NUL-hidden suffix, empty output,
shell metacharacter, whitespace, path traversal, uppercase spelling, and a
leading dash. The positive fixture checks that the real submission path
passes precheck and queues the contribution. The source change itself does
not remove or make optional any required gate.

The upstream commit message reports four focused groups, strict GCC/Clang
compiles, and lint/preflight gates passing. Worldstream did not execute those
commands in this reconciliation; the message is upstream-reported evidence,
not an independent run. The separate Worldstream candidate's retained 104-
group result and exact review remain bound only to `8b09f2fd`.

## Remaining work

There is no new review or qualification on this turn for ML-KEM or SLH-DSA.
The exact Kimi private experiment package for research head `8d5705e8` is not
in the retained intake, and the latest public progress comments contain no
maintainer or Kimi worker response. No exact replay, two-host application,
rejection, restart/reorg, fee-paying Ironwood confirmation, or quantum-specific
wallet recovery is established here. Existing candidate-specific HOLDs,
reviews, native receipt requirements, and limitations remain unchanged.

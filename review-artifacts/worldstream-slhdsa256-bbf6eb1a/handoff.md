# Review and native handoff

The format-patch `worldstream-slhdsa256-bbf6eb1a.patch` contains 274,154 bytes. Its SHA-256 is `0d03b0243a0f68f543275215fb2a09f84a7d1c45c2c159f2d52adef5d7d20410`. Applying it in a temporary Git index at base `555a156238c32acdde3ef82339c0dea43621bb95` reproduced reviewed tree `988525f3929590250f3a2b57f0ab2868ff597fb3`. The reviewed commit is `bbf6eb1aea94ff30f57880fb487204e7b267bc51`.

```sh
git format-patch -1 --stdout bbf6eb1aea94ff30f57880fb487204e7b267bc51 > worldstream-slhdsa256-bbf6eb1a.patch
# With GIT_INDEX_FILE set to a new disposable index path
git read-tree 555a156238c32acdde3ef82339c0dea43621bb95
git apply --cached worldstream-slhdsa256-bbf6eb1a.patch
git write-tree
make -j2 build/bin/zcode-package-slhdsa-test-asan
env ASAN_OPTIONS=detect_leaks=1 UBSAN_OPTIONS=halt_on_error=1 build/bin/zcode-package-slhdsa-test-asan
```

Both sanitizer commands exited 0. The instrumented run exercised the same 105 embedded vectors and existing ancillary checks. The patch can be applied for review.

Kimi's established private intake recorded the 1,421-byte result at 12:14:46 UTC on 5 December 2026. SHA-256 `e26829469ed09b0904731b64061c3a0a459e4aa3ccafc1d259926284fbeacb04`. The intake owner verified the stored bytes. Kimi worker acknowledgement remains unobserved.

The native candidate sender exited 1 with `PRECHECK_UNAVAILABLE`, `mutated=false`. Its lint helper was built with `make -j4 check-capability-inventory-generated` (exit 0). The complete gate list had 218 lines, 5,586 bytes, zero stderr bytes and no truncation. Source `tools/command/native_dev_land_precheck.c` requires the `check-` prefix for every entry. Its own registry also emits `riscv64-universal` and `capability-closure-data`. This blocks an offer before any native precheck gates run. Native READY, receiver verification, acceptance and upstream landing remain outstanding.

Separately, the first `make -j4 lint-fast-preflight` exited 2 with 61 of 62 gates passing. Its hash-policy gate could not resolve the upstream merge base in the original shared checkout. The targeted `make -j2 check-hash-pq-only` retry passed on the same candidate in a checkout with the observed upstream history. No source was changed for the retry. Full retry and wallet-policy receipts are tracked separately.

The full retry completed at 12:45:07 UTC. `make -j4 lint-fast-preflight` exited 0 on the exact candidate. All 62 union gates passed and the differential precheck reported zero new failures across 152 gates. The original failure and targeted retry remain in `receipts/preflight.txt`. This local result does not change the sender’s earlier gate-list refusal.

The intake owner separately read back the exact review patch at 12:46:44 UTC. Native note 9 has a matching local readback under this candidate. The native broker reported `delivery=local` with no recipient roster binding on this lane. No remote native receipt or acceptance was observed. See `receipts/intake.json`.

# Worldstream reached the public tip and found a header projection defect

The fresh, isolated Z23 node reached height **3,346,560** at **11:11:08 UTC on December 8, 2026**. Applied height equalled header height, IBD was false, the wallet reported ready with a complete scan through that height, and three public peers had completed handshakes. Zelcore showed the identical full hash at the same tip at 11:12:07 UTC. The final observed height 3,346,563 survived another restart. [Independent tip block](https://explorer.zcl.zelcore.io/block/3346560) · [Final block](https://explorer.zcl.zelcore.io/block/3346563)

An independent walk over the public block files matched **all 36,663 parent links** from the final tip back to the installed checkpoint. The auxiliary SQLite header projection had a reproducible defect. **27,830 rows differed from the hash-matched wire header solely in their all-zero Sapling root.** This matters to a volunteer who relies on the projected headers during restart or uses SQLite for parity work. The native loader reported a quarantine, and the separate background-validation status was incomplete. A synchronized tip is established for this run. Full historical block validation remains open.

## Startup and costs

Tested Z23 was `8112019ee18b5404b4e837552518fc1e73e6e063`, tree `4033adb461430ffd142347578837258f48e05ce5`, executable SHA-256 `aebefcef2d6e1102fc6fe7c4e58835ee4f013e538f3ca6c83cce02af07d16c6e`. Four CPUs, 24 GiB memory and zero swap. The normal mainnet `start` entry used a separate datadir, private listeners and isolated ports. Automatic peer and file-service discovery used the shipped defaults. A literal default-account, default-port launch was outside this shared-host trial. [Build, exact command and initial receipts](../README.md)

| Milestone | First observed UTC | Elapsed from 09:16:43 UTC |
|---|---:|---:|
| First peer connected | 09:16:43 | Same logged second. Two handshakes by the 10.310 s poll. |
| State snapshot verified, 519,831,552 bytes | 09:17:10 | 27 s |
| Header-seed transfer began | 09:17:11 | 28 s |
| Full 576,135,251-byte verified seed landed across restart | 09:19:16 | 2 m 33 s |
| Snapshot installed at 3,309,900 | 09:43:27 | 26 m 44 s |
| Wallet cutover completed and requested its partial-index restart | 09:43:31 | 26 m 48 s |
| Publicly confirmed active tip, 3,346,560 | 11:11:08 | 1 h 54 m 25 s |
| Qualifying idle window finished at 3,346,563 | 11:15:20 | 1 h 58 m 37 s |

Elapsed time includes admission, operator restarts and the intervening registered qualification. Before the tip there were four outer launches, comprising the original plus three operator relaunches. The install process additionally reported two internal restart decisions. Two listener reservations refused before spawning any process. Four RPC connections in TIME_WAIT were observed at the second refusal. No competing service was stopped. One additional short post-tip restart checked the persisted final hash and ran the typed audits. It returned the prior tip after 2.082 s and exited 0 after 12.297 s.

The first live process exited 1 after the frontend shutdown deadline with 49/69 header chunks verified. The first restart retained those chunks and finished the seed, then made no observed frontier progress for ten minutes. The subsequent restart loaded the staged index, installed the snapshot and completed wallet cutover. The durability restart served both the prior active hash at 3,318,733 and the checkpoint hash at 3,309,900. It confirmed the independent explorer's 3,346,496 to 3,346,497 parent link. Early historical header RPCs at heights 1 and 3,126,937 returned “Block not found” or “Block height out of range”. Seed survival was demonstrated for the checkpoint and progressing active chain. Complete historical header service was unavailable.

The first trial-at-tip window failed the declared idle criterion, averaging 0.4072 CPU cores over 121.282 s and growing allocated data by 523,317,248 bytes. The next 121.337 s averaged **0.1840 CPU cores**, below the 0.25-core limit, while allocated data fell by 2,142,208 bytes. Blocks and headers stayed aligned at the sample points and advanced to 3,346,563. The highest sampled node RSS across the measured processes was **957,368 KiB**. Peak sampled datadir allocation was **2,766,032,896 bytes**, with **2,752,434,176 bytes** after the synced-idle shutdown. The largest observed node-run cgroup peak was 1,598,525,440 bytes. At the final long run the connected-peer counters reached 35,402,218 bytes received and 1,205,235 sent. P2P counters lose disconnected sockets and exclude file-service transfers. The two verified file payloads totalled 1,095,966,803 bytes. Whole-run wire traffic was unavailable.

Four early gap-fill warnings at 09:17:13–09:17:28 said “corrupt pprev walk detected, skipping pass”. The guarded gap walker skips a pass when it cannot obtain a walk start or its bounded parent traversal fails. The log does not distinguish those branches. No further such warnings were seen in the three measured restart logs, and no active contradiction freeze was observed at the blocker samples. The later quarantine is a separate condition. [Gap walker](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/engine/services/src/gap_fill_service.c#L588-L609) · [Native observations](observations.json)

## Header integrity and the projection finding

The range reader scanned 34,662,484 public block-file bytes, identified the actual headers by double SHA-256, and followed the parent field backwards from the explorer-pinned tip. In 0.589 s it traversed every height down to the explorer-pinned checkpoint. It did not use SQLite to choose an ancestor. There were 36,693 framed records, zero duplicate headers and 36,663 members of the selected chain above the checkpoint. The 30 remaining frames were outside that selected walk. This check covers header bytes and ancestry. It performs no independent Equihash, transaction-signature or shielded-proof verification. [Range output](range-result.json) · [Legacy hash and wire order](https://github.com/ZclassicCommunity/zclassic/blob/a174b1bf6e7eca2b7f56455f625106b94871a5b0/src/primitives/block.h#L40-L52)

| Comparison with canonical-status SQLite rows in that range | Count |
|---|---:|
| Matching height/hash rows available | 28,427 |
| Matching height/hash rows unavailable | 8,236 |
| Sole difference was a zero projected Sapling root | 27,830 |
| Other or incomplete projection | 597 |
| Rows reproducing all canonical header bytes | 0 |

All 36,663 hashed wire headers contained a nonzero Sapling root. The first independent SQLite-only range check exited 1 at 3,309,910 because that row had a zero-length solution while the disk header carried 400 bytes. The corrected measurement used the block files as authority and classified incomplete rows separately. It changed no node data. Four individual public examples reproduce the root-only discrepancy. Their complete 543-byte wire headers match the explorer-pinned block identifiers. At 3,346,560 the committed root is `4eb9a79b06052bb913b784f6dba6ed647e6eaa4bb87c892722274cc2d8b6c4fc`, equal to Worldstream's same-block `getsupplyinfo` value. This comparison authenticates the header commitment. A separate tree reconstruction is required to verify the entire retained tree. [Four replayable headers](header-examples.json)

The tested `sync_block_lean` zero-initializes its row, copies the version, parent, Merkle root, time, bits, nonce and solution, and saves the canonical row without copying `hashFinalSaplingRoot`. That omission is also visible at separately inspected upstream head `4dd18af81da84039f80a6581b9a209eb450a30f8`; that newer revision was source-inspected only. The block reader correctly verifies the reconstructed header's hash. Its raw-header RPC can fall back to the block file when verification fails. The source accounts for the observed root-only shape; the range evidence does not establish writer provenance for every row or explain the 597 other cases. [Tested writer](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/engine/services/src/node_db_catchup_service.c#L276-L329) · [Strict reader](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/engine/models/src/block.c#L627-L688) · [Raw-header fallback](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/engine/controllers/src/blockchain_controller_blocks.c#L377-L408) · [Successor writer](https://github.com/z23c/z23/blob/4dd18af81da84039f80a6581b9a209eb450a30f8/engine/services/src/node_db_catchup_service.c)

On the final restart the native blocker service reported `block_index.blocks_hydrate_quarantine` and `shielded_spend_unavailable`. Its quarantine diagnostic reported more than 4,096 suspect rows. No repair, purge or verification override was performed. `core sync validation` returned `state=paused`, `verified_height=-1`, `verification_incomplete=true`. The corrective scope for the storage owner is a nonzero-root writer/strict-reader round trip in the existing catch-up fixture, followed by separate handling of already-persisted rows under the native reconciliation policy. The 597 other cases require separate diagnosis. [Existing catch-up fixture](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/tests/harness/src/test_node_db_catchup_service.c#L2666-L2690)

## Monetary parity and reproducibility

At 3,309,900 the full hash and cumulative scheduled subsidy of 1,051,049,609,375,000 zatoshis matched the independent references. At 3,346,560 the committed root, native supply root and independently published block identity agree. Between 3,346,560 and 3,346,563 an independent byte-level reader verified three 138-byte v4 coinbases, their Merkle roots, heights, parent links, single standard outputs and absence of shielded transfers. The native returns matched the changes of **three UTXOs and 117,187,500 transparent zatoshis**, with zero Sprout and Sapling changes. Independent absolute transparent holdings and cumulative Sprout/Sapling balances at this tip still require a matching legacy state. [Native readings and independent coinbases](coinbase-deltas.json) · [Second-node commands](../followup/same-block-readback.md)

The earlier positional `getsupplyinfo true 1 1` attempt exited 1 because the adapter passed a string where the RPC required a boolean. The following registered, typed commands both exited 0. The first audited two of two block bodies and counted 78,125,000 minted zatoshis in 0.464 s. The second explicitly returned zero audited and one missing. Both reported `exact_provenance_complete=false`. The baseline balance sheet remained bound to 3,346,563 in both replies.

```sh
build/bin/z23 core chain supply --audit_blocks=true --start_height=3346559 --end_height=3346560 --json
build/bin/z23 core chain supply --audit_blocks=true --start_height=1 --end_height=1 --json
build/bin/z23 core sync validation --json
build/bin/z23 core sync blockers --json
python3 check-disk-chain.py "$stopped_case_datadir"
python3 check-tip-delta.py "$stopped_case_datadir"
```

The native calls targeted the same isolated instance. The two offline readers exited 0 in the admitted worker. They use standard-library hashing and read-only SQLite on a stopped datadir. For the four public header examples alone, run `python3 replay-examples.py` from this packet. Reproducing the entire range needs the named public block records and corresponding local projection. The full node database and private logs are omitted.

The integrated registered run remains **13 cold passes, 0 cached, 0 failed, 0 self-skipped, 1,799 gated**. Within the Linux snapshot recovery group the ordinary path includes guarded kill/restart, staging replacement, and populated projection-stop fixtures. Its separate opt-in real checkpoint fixture was outside that invocation. No new source commit, upstream acceptance, private native delivery, physical Kimi latency or two-host wallet result is claimed. [Registered receipt](../registered.md) · [Independent cache review](../cache-review.md) · [Volunteer before/after results](../followup/receiver-results.md) · [Native transport dependency](../coordination.md)

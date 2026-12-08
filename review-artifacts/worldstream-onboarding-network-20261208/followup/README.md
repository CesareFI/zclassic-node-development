# Wallet cutover and same-block supply

On December 8, 2026 the independent Worldstream node installed the verified consensus snapshot at 09:43:27 UTC. This was 26 minutes 44 seconds after the original launch, including the operator restart intervals and the intervening registered qualification. The install marker and Sapling cache installation refer to height 3,309,900. The log recorded a pending wallet cutover at that height. At 09:43:31 the wallet reported successful completion on the partial projection index and requested the additional restart to load the full index. The subsequent active-chain RPC reached 3,318,733. The measurements used the same binary and disposable datadir throughout. No wallet address, balance query on a real wallet, peer override or assumed-state exception was involved.

| Measurement | Worldstream observation |
|---|---|
| Source / binary | `8112019ee18b5404b4e837552518fc1e73e6e063` / SHA-256 `aebefcef2d6e1102fc6fe7c4e58835ee4f013e538f3ca6c83cce02af07d16c6e` |
| Start / finish of measured process | 09:42:46 / 10:12:54 UTC, wall time 1,807.628 s |
| Applied checkpoint RPC | 09:43:43 UTC, 56.983 s after this launch. The poll had begun at 50.31 s. |
| Last sampled applied / headers | 3,318,733 / 3,327,900. Applied hash `000005544daa3ba34ea33ba9bb1027d1719caf2fae13667d2c48b453f2a2f6a4`. |
| End condition | Planned thirty-minute observation limit, orderly SIGTERM. Node and admitted job each exited 0. |
| Node RSS | Sampled high-water 957,368 KiB. Terminal wait4 returned 956,316 KiB. |
| Job memory / allocated data | Cgroup peak 1,598,525,440 bytes. Sampled datadir maximum 2,333,843,456 bytes and orderly shutdown size 2,083,430,400 bytes. |
| Network observations | Up to three handshaken peers. Sampled maxima for connected P2P counters were 22,845,729 bytes received and 65,599 sent. Whole-host or whole-transfer on-wire totals were unavailable. |
| Private raw node log | 1,367,483 bytes, SHA-256 `fe0a03915557f475cc5a42a83632a674a3d606086b250ad21c5d41a835b3e7d7`. Public evidence contains selected observations. |

The two native blocker reads at applied heights 3,309,900 and 3,310,038 returned no contradiction freeze. The first recorded unavailable shielded proving parameters. The second also recorded partial OP_RETURN-index coverage and catalog integrity-view lag. These were point-in-time observations. At the checkpoint RPC, `verificationprogress` was 1 while `initialblockdownload` was true. The active height subsequently advanced by 8,833 blocks. The single progress fraction would have reported completion prematurely.

## Independent accounting

Worldstream called `getsupplyinfo` at height 3,309,900. Its coins-tip hash matched the independent explorer. The legacy C++ schedule gave the same cumulative subsidy, 1,051,049,609,375,000 zatoshis. The component balances below are Worldstream observations. Their sum and the remainder reconcile exactly. An independent pool-by-pool state export and its Sapling root at this hash are still needed. [Explorer block](https://explorer.zcl.zelcore.io/block/00000bba7bfe991c575002333e8839f67e86bd1ee96d033e5741bb62bda887df) · [Independent integer derivation and source](../parity.md)

| Coins-tip field | Exact native value |
|---|---:|
| Transactions carrying UTXOs / outputs | 499,729 / 1,341,045 |
| Transparent | 1,046,480,137,187,853 zat |
| Sprout | 1,316,412,375,709 zat |
| Sapling | 3,212,475,963,678 zat |
| Circulating | 1,051,009,025,527,240 zat |
| Unclaimed and burned / overclaimed | 40,583,847,760 / 0 zat |
| Sprout monitored / Sapling monitored / conservation OK | true / true / true |

The coins-tip block was `00000bba7bfe991c575002333e8839f67e86bd1ee96d033e5741bb62bda887df`, Sapling root `3b5483f4acd6dd3eee75a6e5d574c75606e10db95941347f88621c5f921243ca`. The two early historical `getblockhash`/`getblockheader` queries at heights 1 and 3,126,937, and the block-1 body audit, each exited 1. Independent historical UTXO counts must wait for an available same-height local state. No older balance was inferred from the current balance sheet.

At 10:00:53 UTC the public explorer reported a synced tip of 3,346,497, hash `00000f85c26fcb5122ade002de85e975acafebbab2ee11ba62a60a91ea3e605d`. Its block at 09:59:27 UTC names height 3,346,496 parent `000003952ba27b614a1741554c22f6ca9f5231ad375f8ded2dc6f691cdb192b6`. The third process stopped short of that independent target. The following same-datadir durability run checks the prior active hash, both explorer anchors, peer heights and sampled idle. Before that run, one listener-slot reservation returned EADDRINUSE before launching anything. Scoped inspection observed four RPC connections in TIME_WAIT and zero listeners on the two reserved ports. The subsequent reservation waited for normal release. [Hash-pinned explorer target](https://explorer.zcl.zelcore.io/block/00000f85c26fcb5122ade002de85e975acafebbab2ee11ba62a60a91ea3e605d)

Two later upstream changes are outside this measured revision. One supplies a read-only directory descriptor for existing install-verification receipts on POSIX. The other pre-arms a missing 28-header rung window and prevents a single-header repair from resetting the same in-progress window. The measurements above do not establish the performance of either successor. [Receipt change](https://github.com/z23c/z23/commit/67ba222f4c1f9cb577e49aaa9d575c8d5a2e64ff) · [Window change](https://github.com/z23c/z23/commit/e54fecc942b7682be33f210daa7a428e348cb565)

[Original qualification, initial restarts and 13 registered groups](../README.md) · [Reproducible first-time volunteer scenarios](benchmark-instructions.md)

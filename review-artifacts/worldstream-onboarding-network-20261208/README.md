# Independent fresh-node and volunteer qualification

Worldstream tested public upstream `8112019ee18b5404b4e837552518fc1e73e6e063`, tree `4033adb461430ffd142347578837258f48e05ce5`, in a separate clean checkout. It contains all three requested fixes: partial-projection cutover `2b769161bba4cdd0fc187631c8154223b3bf6d79`, walletless P2P bootstrap `6aed308142bef7b124aa7f010b73a80b146ef9e6`, and integer supply accounting `aab9c40e925755e6dee4cef39d22d1d71c7b8c3e`. It also contains subsequent work on duplicate seed downloads, range auditing and Sapling-root reporting. Results here belong to the combined pinned head. [Tested revision](https://github.com/z23c/z23/commit/8112019ee18b5404b4e837552518fc1e73e6e063)

The worker had four CPUs, 24 GiB memory and zero swap. It used the documented Clang 23.1.6, LLVM revision `5b10d2d74929eae78912771222c9855af97496f4`. Worktree priming reused independently copied, provenance-checked vendor archives. The following three commands exited 0. Together they took 615 seconds. The headless node SHA-256 was `aebefcef2d6e1102fc6fe7c4e58835ee4f013e538f3ca6c83cce02af07d16c6e`.

```sh
export ZCL_BOOTSTRAP_CC=clang VENDOR_CC=clang HOSTCC=clang
make -j4 CC=clang CXX=clang++ worktree-prime SRC="$donor"
make -j4 CC=clang CXX=clang++ check-tor-provenance
make -j4 CC=clang CXX=clang++ SKYCOMBAT=0 z23
```

## What the public-node trial ran

```sh
build/bin/z23 start -datadir="$case_dir" -rpcport="$rpc" -port="$p2p" -fsport="$fs" -httpsport="$https" -private-listeners -nolegacyimport
```

The original datadir was empty. No file-service peer, P2P peer, seed, snapshot, wallet, network override, assumed state or verification exception was supplied. The isolation options separated the case from existing processes, kept listeners private and prevented legacy import. The ordinary `start` entry enabled automatic mainnet sync. A bare default-account/default-listener run remains outside this shared-host trial. The native source consumes `ZCL_DATADIR` for CLI targeting; relying on that variable alone to isolate daemon startup would be unsafe here. [Documented startup and shared-host isolation](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/docs/node/GETTING_STARTED.md) · [Start-mode dispatch](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/engine/entry/main.c)

| First observations, UTC 2026-12-08 | Evidence |
|---|---|
| 09:16:43, same logged second as start | First peer connected. Two completed handshakes were independently visible by the 10.310 s RPC poll. |
| 09:17:10, about 27 s after start | State bundle fetch completed, 519,831,552 bytes and 62 chunks, per-chunk and whole-file verified. The node began looking for the header-index file. |
| 09:17:11 | Began header-seed transfer, 69 chunks and 576,135,251 advertised bytes. |
| 09:17:13 | Reported headers reached baked height 3,309,900 and installation was armed. Applied coins remained at genesis. |
| 09:17:29 | Header fetch had verified 49/69 chunks or 411,041,792 bytes. The node's frontend shutdown watchdog forced exit 1 during its requested restart. Monitoring finished at 50.675 s. |
| 09:18:43 | Operator restarted the same disposable datadir with its original P2P and RPC listener choices. |
| 09:18:48–09:18:53 | On-disk bundle matched the compiled transparent and shielded keystone, 645,895 anchors and 1,510,229 nullifiers. A content-verification receipt was persisted. The installer deferred because the local validated header frontier was 0. |
| 09:19:02 | Transfer resumed using the 49 verified chunks in the journal. |
| 09:19:16 | Verified header seed landed, advertised height 3,346,424, about 153 s after original start including the operator's restart interval. |
| 09:19:20 | History manifest probe failed. The walletless path armed the baked snapshot. |
| 09:29:29 | After ten minutes without observed frontier progress, the monitor had requested a controlled stop. The second process exited 0. A 576,135,251-byte staged header file was present. |

Two facts matter when interpreting timing: a verified download precedes installation, and a high header count can coexist with an applied genesis tip. The peers were ordinary discovered public peers. They provide no authenticated Kimi delivery measurement.

Initial and first-restart processes had sampled node high-water RSS of 208,312 and 203,120 KiB. The initial cgroup peak including cache and ancillary processes was 1,175,355,392 bytes. Allocated datadir size after their shutdowns was respectively 955,441,152 and 1,109,688,320 bytes; the second run sampled 1,123,356,672 bytes before cleanup. Maxima across connected-peer counters were 1,831,409/12,677 received/sent bytes on the first run and 11,869,955/386,089 on the second. Counters for currently connected P2P sockets exclude file-service transfers and can lose disconnected peers. Full on-wire byte totals were unavailable; the attempted `getnettotals` command exited 2. The two verified payload sizes are application bytes, separate from P2P counters.

All raw node records remain private. Public evidence here omits addresses, datadir contents, wallet or identity material, RPC cookies and correspondence. The command recipes and public chain identities are provided for independent review.

## Checkpoint after consuming the staged index

The next port reservation first returned `EADDRINUSE` before launching a node. A later scoped inspection found zero listeners and zero TIME_WAIT entries on the two ports. No service was displaced. The worker used the intervening slot to run the thirteen registered tests. After the ports were free, it booted the same binary and datadir again. The first applied checkpoint observation was height **3,309,900** about **50 seconds** into that process. The applied cursor subsequently exceeded **3,311,500**. Wall-clock time from the first launch includes operator restart delay and the separate registered qualification. At this checkpoint, synced-tip, independent full-pool parity, final restart durability and stable synced-idle evidence remained open.

[Registered commands and all thirteen group verdicts](registered.md) · [Independent monetary references and scope](parity.md) · [Fresh-agent trials](benchmark.md) · [Exact Kimi-coauthored cache review](cache-review.md) · [Physical cross-host status](coordination.md) · [Block-1 reference calculation](check-block1.py)

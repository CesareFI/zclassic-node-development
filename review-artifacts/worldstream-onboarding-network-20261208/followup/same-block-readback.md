# A read-only second-node comparison

A volunteer with a retained legacy C++ node can settle two of the outstanding comparisons with a single historical block read. Use the existing configured local client for that node. The exact observed Worldstream checkpoint is mainnet height 3,309,900, hash `00000bba7bfe991c575002333e8839f67e86bd1ee96d033e5741bb62bda887df`.

```sh
zclassic-cli getblockhash 3309900
zclassic-cli getblock 00000bba7bfe991c575002333e8839f67e86bd1ee96d033e5741bb62bda887df 1
```

Record UTC, implementation revision, active hash, returned hash, height, parent, `finalsaplingroot` and both `valuePools` entries. For each of `sprout` and `sapling`, a usable pool observation has `monitored=true` and an integer `chainValueZat`. The per-block `valueDeltaZat` is a different quantity. A pruned node can refuse the body. The hash-addressed `getblockheader` supplies the root if that header is retained. The legacy block formatter obtains cumulative values from its block index, so an archived block can settle these fields even after its tip advances. [Legacy serializer and pool monitoring](https://github.com/ZclassicCommunity/zclassic/blob/a174b1bf6e7eca2b7f56455f625106b94871a5b0/src/rpc/blockchain.cpp#L88-L177)

For historical transparent UTXO parity, use an existing matching-height snapshot or retained node. The legacy `gettxoutsetinfo` accepts no historical height and calls `FlushStateToDisk()` before gathering its tip stats. Reserve its scan for an appropriate budget. Check `height` and `bestblock` in the same response, then compare `txouts`, `transactions` and `total_amount`. Convert decimal coins to integer zatoshis with exact decimal arithmetic. Comparing current transparent sums to this older checkpoint would mix states. [Legacy UTXO stats](https://github.com/ZclassicCommunity/zclassic/blob/a174b1bf6e7eca2b7f56455f625106b94871a5b0/src/rpc/blockchain.cpp#L540-L577)

The Worldstream observations and the independent expectations obtained so far are in [supply.json](supply.json). Wallet files, peer addresses, RPC configuration and authentication material are unnecessary for this comparison. Return just the requested public chain fields using the existing authorized handoff. This procedure was checked against the pinned legacy source. A legacy operator's actual receipt for the two cumulative pools remains outstanding.

## Volunteer onboarding guidance supported by this run

The first verified 519,831,552-byte snapshot, the 576,135,251-byte header seed, the wallet cutover and the tip catch-up were four observable milestones with different times. At the installed checkpoint, the node returned `blocks=headers=3309900`, `verificationprogress=1`, and `initialblockdownload=true`. The explorer later reported more than 36,000 additional blocks. For the getting-started guide, the concrete improvement is to show a volunteer which height is active, which block that height names and whether it agrees with a current independent peer or explorer. One progress number had already reached 1 while the node was still catching up. Retain the observation time for both sides.

For a volunteer running the ordinary node, these native reads provide those observations without using any wallet command:

```sh
build/bin/z23 getblockchaininfo
build/bin/z23 getpeerinfo
build/bin/z23 getsupplyinfo
```

On a shared host, target the intended isolated instance. Share the height, hash and monetary fields needed for comparison. Peer network addresses and operator paths can stay private. A peer's `startingheight` records its handshake and can grow stale. A hash-pinned explorer read or contemporaneous second-node response provides a durable comparison target. [Documented startup](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/docs/node/GETTING_STARTED.md)

The tested Z23 `getsupplyinfo` formats `tip->hashFinalSaplingRoot`. Matching this string with the independently pinned header authenticates a header commitment. A separate tree reconstruction or verified frontier binding is needed to show that a stored tree produces that root. Legacy block IDs hash the full serialized header with double SHA-256. In that serialization the root is the 32 bytes following version, parent and Merkle root. Anyone holding the exact header can independently hash all its bytes, compare the displayed block ID and decode the root. [Z23 field source](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/engine/controllers/src/blockchain_controller_chain.c#L668-L687) · [Legacy hash](https://github.com/ZclassicCommunity/zclassic/blob/a174b1bf6e7eca2b7f56455f625106b94871a5b0/src/primitives/block.cpp#L13-L16) · [Legacy header order](https://github.com/ZclassicCommunity/zclassic/blob/a174b1bf6e7eca2b7f56455f625106b94871a5b0/src/primitives/block.h#L40-L52)

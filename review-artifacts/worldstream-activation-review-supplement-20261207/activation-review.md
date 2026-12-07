# Versioned review supplement — Zclassic Ironwood lab activation proposal

Status: scoped independent review supplement. The original activation packet remains immutable and unchanged.

## Exact source and evidence reviewed

- Packet commit: `da1484a1d9a1bf29f71faf54f0ebcb1f573d9e2b`.
- Source candidate: `71198e2aa4ecfc45c70a609a490ca5c2b73411b3`.
- Candidate base: `ddd29074e8b95c9f8c1534997348501f977b2e79`.
- Candidate tree: `553fb1f6b8b8625978669d7b4109e813aabd7b16`.
- Source bundle: 1,918 bytes; SHA-256 `1f5fe49f734399e85f931530236920a47e7800fb3424d08e11487f25a27b5a0f`.
- Sole source path: `tests/harness/src/test_simnet_sapling_activation.c`.
- Reviewed packet files: `activation-boundary.patch`, `qualification.txt`, `proposed-profile.json`, `network-and-integration.md`, and `independent-review.txt`. The artifact directory contains no README; the tree listing is the authoritative file inventory.

## Versioned protocol-reference correction

The original `network-and-integration.md` cites ZIP 229 through a moving `blob/main` URL and calls it a draft. At the pinned revision below, the document header says **Status: Final**, Category Consensus:

- ZIP 229, Version 6 Transaction Format, revision `a389d2a7e6054b366d31db9362c8f04ca525daa5`: <https://github.com/zcash/zips/blob/a389d2a7e6054b366d31db9362c8f04ca525daa5/zips/zip-0229.md>

This supplement supersedes that status/link statement only. It does not change or rewrite the published original packet. ZIP 229 defines transaction v6 encoding and associated digests; its Zcash NU6.3 schedule and network constants are not a Zclassic activation specification and must not be copied into this experiment.

## Runtime and source-review result

The independent Worldstream run used:

```text
make -s t-list ONLY=simnet_sapling_activation
make -j4 t-fast-exact ONLY=simnet_sapling_activation 'T_FAST_EXACT_ARGS=--no-cache --jobs=1'
```

The selection resolved to `test_simnet_sapling_activation`. Base and candidate each exited 0 with one cold group passed, zero cached/failed/self-skipped/unobserved groups, and 1,641 other groups outside the selection. On the candidate, synthetic transparent coinbase-only blocks connected at heights 100, 101 and 102. The accepted header root matched the expected pre/post-activation values. Zero-root siblings at post-activation heights were refused with `bad-sapling-root-zeroed` against independently reconstructed disposable parent views. The test compared the complete mainnet parameter object bytes before and after the simulator exercise.

The packet's independent static review is by `activation_review` (`gpt-6.1-terra`), independent of the author. It approved the one-file diff and examined accepted captures, disposable parent views, the specific `connect_block` refusal, parameter value-copying and cleanup. It did **not** run the test or independently verify the execution receipt. Worldstream's registered runtime above is separate evidence. Neither result is maintainer acceptance or landing.

## Sapling H=101 and proposed Ironwood H=200 are separate

The tested code exercises a Sapling empty-root activation boundary at H=101. It is not an Ironwood H=200 test. The `zcl-iw-exp1` JSON proposes an Ironwood height of 200, but this contribution adds no runtime profile selector and starts no node or wallet. Its genesis solution, serialized genesis block, final chain identifier and interoperability checks are still pending. Proof verification, populated shielded-tree state, fees, spends, persistence, peers and reorgs are not covered by this test.

The existing selected miner ballot for a Sapling net-deposit freeze belongs to a different experimental manifest: genesis `e7788cffdd6cf6b0065d7a215345acb895173f319b1a5dd0b877b3420baaad0e`, catalog digest `bb447e1ae3827c976f4ff08a5b5ac7379fa486ce1bc13480f3e9db7e0dc733af`, with the freeze scheduled at H=144. It is not bound to `zcl-iw-exp1` and is not an Ironwood activation vote. Do not silently transfer that ballot or schedule to the proposed profile.

The Zclassic Sapling rule remains unresolved for `zcl-iw-exp1`. A net-deposit freeze would prohibit a positive Sapling value-pool delta while potentially permitting transactions that create Sapling change if they withdraw at least as much. A ban on every new Sapling output would additionally block such change and can obstruct legacy-note spends or migration. Before choosing either rule, specify conservation and fee accounting across pools, block connect/disconnect and reorg behavior, allowed migration paths, and recovery/scanning behavior for existing notes. This packet does not choose or implement either policy.

## Scope limits and delivery

The original qualification itself states that checkpointed inputs bypass expensive PoW/Equihash and script execution. It does not establish full contextual block admission, a populated shielded-tree comparison, storage persistence, P2P, spend, reorg or a functioning Ironwood network. No production consensus change is made or implied.

Existing native references remain: offer root `abfd17b201d2dd252b1571f3a1dc01830287dc567c1e2c1300b6fed52e1d89c1`; public contrib need/readback `4b5a59cc3e8f4b7dfb0ab78b635af6d029235d1e044d015e57374e7a5607590b`. This is a versioned public review supplement, not a new native contribution, acceptance or landing record.

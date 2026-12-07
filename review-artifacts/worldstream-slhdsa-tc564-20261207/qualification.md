# SLH-DSA tcId 564 qualification history

## Final candidate impact operation

Exact command:

```sh
make -j4 agent-verify ONLY=@changed AGENT_VERIFY_BASE=ff79de90f85de36cc0ba17f961290218d79ebc11 Z23KERNEL_LD=ld.lld-20 Z23KERNEL_OBJCOPY=llvm-objcopy-20
```

Terminal exit: **2**. Final counts: 1,772 total/selected; 1,757 run; 0 cached; 15 gated; 11 failed; 33 self-skips; 10 environment-unobserved; 1 load-flaky. The receipt contains no separate passed-group count. In this exact final run, `test_slhdsa` passed in 66.577 s and `test_slhdsa_envelope` passed in 11.377 s.

Failed groups: `test_research_freeze_node`, `test_wallet_spend_rule`, `test_wallet_shield_address`, `test_z23kernel_build`, `test_retrieval_profile_sweep`, `test_retrieval_prefix_sweep`, `test_mesh_terminal_worker`, `test_mesh_terminal_hub`, `test_dev_land_shard_01`, `test_dev_proof_rootless_cache`, and `test_dev_proof_rootless_vmmr_skip`. `proof-lint-prebuild` separately exited 2 while linking `z23-wiki-runtime` because of unresolved stream symbols from `fleet_board_proto_pq.c`; the cause is unassigned and is not attributed to this candidate. `lint-fast` exited 0.

The saved terminal receipt belongs to this exact operation; it was recovered, not rerun. Earlier precommit `@changed` qualification failed before gates because the candidate paths were uncommitted. The first committed impact attempt selected the universal suite and first failed because required linker tools were unavailable. The final retry used `ld.lld-20` and `llvm-objcopy-20`; no source changed between these attempts.

## Vector trial history

Original tcId 571 requested unsupported `preHash` for a pure-only API. `test_slhdsa` failed while the envelope group passed. It remains a failed trial, not a product defect. The corrected published ACVP vector is revision `975de31eb83d87039ec88934fdc47d8c312b892d`, `internalProjection.json`, tgId 65 / tcId 564, SHAKE-256s external pure hedged mode. The expected generated-signature digest was independently derived with OpenSSL 3.0.13: `409851cadc8592af62df1e10ee1e2f82edb199955ffdd492de537bae9fe78452`.

## Limits and review state

- Independent exact-candidate review: not received.
- Native task/candidate handoff, recipient acknowledgement, maintainer acceptance and landing: not recorded.
- `proof-lint-prebuild` remains failed for an unassigned unresolved-symbol issue; its cause has not been attributed to this source change.
- The candidate is not rebased onto the recorded `origin/main` tip.
- No FIPS validation/certification, complete SLH-DSA suite qualification, wallet integration or network acceptance is claimed.
- No source patch or qualification was modified or rerun to prepare this handoff.

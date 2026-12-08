# Registered qualification

The admitted worker ran the following target on `8112019ee18b5404b4e837552518fc1e73e6e063` with the documented LLVM 23.1.6 toolchain and verified vendor archives.

```sh
make -j4 t-fast-exact ONLY=test_state_offer_fresh_bootstrap,test_recovery_no_worse,test_boot_header_seed_import,test_wallet_history_receive,test_shielded_history_import,test_consensus_state_snapshot_install,test_snapshot_install_recovery,test_supply_accounting,test_api,test_snapshot_sync_service,test_sqlite,test_importblockindex_roundtrip,test_models T_FAST_EXACT_ARGS="--no-cache --verbose" CC=clang CXX=clang++ SKYCOMBAT=0 Z23KERNEL_CC=clang Z23KERNEL_LD=ld.lld Z23KERNEL_OBJCOPY=llvm-objcopy
```

Make and the admission wrapper exited 0. The job took 664 seconds including its build and reached 2,338,447,360 bytes cgroup peak memory. A preceding discovery-only `make -s t-list ONLY=<comma-separated-list>` returned a make error because that discovery target accepts one substring. It executed zero groups. The exact-list target above ran all thirteen on its first invocation.

```text
SUITE VERDICT mode=cold groups_total=1812 groups_ran=13 groups_cached=0 groups_gated=1799 groups_failed=0 self_skips=0 env_unobserved=0 load_flaky=0 toolkey=706d93618260
```

| Group | Seconds | Group | Seconds |
|---|---:|---|---:|
| test_sqlite | 35.279 | test_models | 15.275 |
| test_api | 9.596 | test_state_offer_fresh_bootstrap | 0.216 |
| test_snapshot_sync_service | 17.851 | test_wallet_history_receive | 20.480 |
| test_shielded_history_import | 0.870 | test_consensus_state_snapshot_install | 10.198 |
| test_snapshot_install_recovery | 18.696 | test_boot_header_seed_import | 0.785 |
| test_importblockindex_roundtrip | 2.331 | test_supply_accounting | 0.204 |
| test_recovery_no_worse | 3.982 | | |

All entries passed. The walletless group exercises existing wallet files and wallet transactions, unattached wallet state, closed DB state and rejection of an unbaked checkpoint. The cutover case belongs to `test_recovery_no_worse`. The real-network trial independently tests the integrated entry point. The registered API supply group uses a mock response; its result cannot establish same-block monetary parity. [Walletless tests](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/tests/harness/src/test_state_offer_fresh_bootstrap.c) · [Partial-projection case](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/tests/harness/src/boot_pending_island_test.h)

For the Kimi-coauthored cache change, the tested head contains the exact reviewed blobs for `tx_index.c`, `snapshot_fetch.c` and `test_snapshot_sync_service.c`. The `test_sqlite.c` blob differs at the newer head. Worldstream executed all four corresponding integrated groups above. Earlier producer lint, Windows and review results remain bound to their original source. No source was changed for this qualification and no independent full-suite or landing verdict is claimed.

# First-time volunteer benchmark

Two fresh participants received the same Windows volunteer scenario and public receipt, with different pinned documentation revisions. Each had eight public GitHub reads, one session, read-only permissions and no shell access to a volunteer machine. Both were asked to identify a small job from a running node, preview the work, explain the scheduler and contribution route, and verify an existing receipt. Neither was given an expected command or outcome. The second phase let each submit an argv for actual execution by the admitted worker on the same Linux binary and independent identical fixtures. No account agreement, signing key, live board post or scheduler change was authorized.

| First documentation session | Before | After |
|---|---:|---:|
| Revision | `538182fd60c17723459c32e456167b9d1ac3b2e6` | `8bc34efc105973827b998e8d39bd7f8b591893ae` |
| UTC on 2026-12-08 | 09:05:51–09:07:18 | 09:06:00–09:06:47 |
| Elapsed | 87 s | 47 s |
| GitHub read attempts | 8 | 8 |
| Unique URLs / retries | 8 / 0 | 6 / 2 |
| Public receipt bytes actually read | 254 | 254 |

Both identified one passing cold group and correctly left contribution delivery unverified. Both distinguished contributor agreement, a public need with bundle pins, a linked maintainer response and a landed commit. The earlier participant found the Windows scheduler and direct-node options in registry and implementation text after its recursive tree read exceeded the output limit. The later participant used the revised guides and identified the same options. Two initial reads experienced transient DNS failures. The 40-second difference is descriptive. One participant per revision, differing retrieval failures and unmatched tool response volume prevent a general speed or cost estimate. Windows execution and scheduler installation were outside this trial.

Both independently returned the same command:

```sh
build/bin/z23 contrib next --config=policy.json --board_file=board.json --claimant_pubkey=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
```

The operator executed this argv against separate copies of the synthetic two-card board and 80:20 policy from the registered `test_contrib_next` weight case. All cryptographic identifiers are fixture strings. The public-key field in a fixture represents its pinned author; these trials confer no real work ownership.

| Actual native result | Before participant | After participant |
|---|---:|---:|
| First exit / elapsed | 2 / 31.216 ms | 2 / 27.568 ms |
| First stdout / stderr | 763 / 58 bytes | 764 / 58 bytes |
| Corrected fixture exit / elapsed | 0 / 39.940 ms | 0 / 28.776 ms |
| Corrected fixture stdout / stderr | 1,391 / 0 bytes | 1,391 / 0 bytes |

The operator had created the policy with mode 0644. The native command returned `BAD_CONFIG` and `mutated=false` before selecting work. Both participants requested a read-only permissions check. Inspection established a regular 475-byte operator-owned policy. The operator restricted only the disposable files to mode 0600, then executed each original argv once. Both returned `selected=true`, `card_id=card-win`, `area=win32-portability`, 80% target, 0% actual, and zero filtered. File bytes were unchanged on each call. Both participants correctly interpreted the result as job preview. Neither attempted a claim, signing, scheduler registration or publication. No contribution was delivered by this experiment. Timing and byte counts cover the measured operations; model tokens and total communication cost were not recorded.

Fixture SHA-256 values were `9b52113a963092136713bbb5b684e6f5cca3ad8962c173c6ceab3c4ebb7e65f3` for policy and `9c724e70167539583518e452fd1a12997d7bd69c45631dee52fb75d717ff0437` for the board. The mode fault belongs to trial setup. In both arms the product enforced its private-policy requirement. A small documentation improvement would put the direct-node option on the Windows example line itself. No product change was made.

[Documentation change](https://github.com/z23c/z23/commit/8bc34efc105973827b998e8d39bd7f8b591893ae) · [Native fixture](https://github.com/z23c/z23/blob/8112019ee18b5404b4e837552518fc1e73e6e063/tests/harness/src/test_contrib_next.c) · [Receipt the participants read](https://github.com/CesareFI/zclassic-node-development/blob/c27a913ad332b0459a2dd725b80ec34f84f6931f/review-artifacts/worldstream-shake256s-review-20261207/impact/local-fork-verdict.json)

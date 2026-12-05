# Wallet recovery and migration acceptance

The four-file candidate changes the signature-package tests and README. The wallet reviewed here is identical to upstream base `555a156238c32acdde3ef82339c0dea43621bb95`.

| Observation on the recorded source | What qualifies the next step |
|---|---|
| The Release2 chooser describes sending and migration as unavailable. The older `ironwood` rehearsal shares genesis. The generation and `ironwood-rel2` chain selection matter. | Identify the generation, network profile, distinct wallet directory, actual recipient and supported authorizing path before attempting a disposable spend. [Wallet chooser](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/apps/z23wallet/src/zw_shell.c#L110) · [Trial specification](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/docs/work/IRONWOOD_PUBLIC_TRIAL.md) |
| The rescan counts transactions containing Ironwood actions. In Release2, `ironwood_ownership_examined` and `ironwood_ownership_observed` are false even when scan coverage is complete. | A cold restore must identify the exact owned note and its value, recover the spend capability and spend it after restart. A height, successful scan or transparent balance cannot supply these observations. [Scan](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/contexts/wallet/modules/wallet/src/wallet_rescan.c#L34) · [Rescan output](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/contexts/wallet/controllers/src/wallet_rescan_controller.c#L432) · [Balance output](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/contexts/wallet/controllers/src/wallet_shielded_activity_rpc.c#L431) |
| The shipped phrase-installation routine initializes transparent BIP32 and Sapling ZIP32. A WBE1 encrypted SQLite backup, an imported transparent key and a phrase-only restore are three different recovery inputs. | Specify the Ironwood derivation and network binding, required note-origin data, recipient scanning material and any backup dependency. Preserve the funded wallet privately, give the recovery process only the declared backup and public blocks, and compare the credited amount and confirmed second spend. Treat an absent note as unresolved until scan coverage and ownership are known. [Seed installation](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/contexts/wallet/modules/wallet/src/wallet_recovery_seed.c) · [ZIP 2005](https://github.com/zcash/zips/blob/a389d2a7e6054b366d31db9362c8f04ca525daa5/zips/zip-2005.md) |

## Independent acceptance amounts

Start each case with 500,000,000 disposable Sapling zatoshis. The fee is 100 zatoshis paid from the selected amount. These are expected results from the trial specification. No fee-paying shielded transfer is claimed here.

| Selected | Expected wallet action | Recipient after confirmation | Sapling remaining |
|---:|---|---:|---:|
| 1 | Refuse before authorization or submission | 0 | 500,000,000 |
| 100,000,000 | Review and authorize | 99,999,900 | 400,000,000 |
| 500,000,000 | Review and authorize | 499,999,900 | 0 |

The review must display the network, recipient, gross amount leaving Sapling, fee, net amount arriving, remaining Sapling and confirmation state. Cancellation and unavailable authorization must preserve the initial funds. For a confirmed case, compare the transaction ID and applied block hash on two isolated nodes. Check the recipient after reopening and rescanning, then after a rollback and reapplication. The documented funded zero-fee wires and the ordinary holder withdrawal are prior evidence for different operations. [Pinned qualification record](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/docs/work/IRONWOOD_TESTNET.md#L42)

## Note construction and backup contract

ZIP 2005 is Final at revision `a389d2a7e6054b366d31db9362c8f04ca525daa5`. For the new plaintext version, the note seed and `rho` derive `psi`. The `0x0b` commitment-randomness input binds the diversified base, transmission key, little-endian value, `rho` and `psi` in order. The pinned Z23 C routine follows that layout. The existing public-vector test identifies Orchard 0.16.0, sinsemilla 0.2.0 and pasta_curves 0.6.0, and gives the oracle source and lockfile hashes. These are provenance supplied by the test. This cycle did not rebuild the Rust oracle. [ZIP 2005 note construction](https://github.com/zcash/zips/blob/a389d2a7e6054b366d31db9362c8f04ca525daa5/zips/zip-2005.md) · [C derivation](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/engine/services/src/ironwood_note_derive.c#L47) · [Vector provenance](https://github.com/z23c/z23/blob/555a156238c32acdde3ef82339c0dea43621bb95/tests/harness/src/test_ironwood_note_commitment.c#L10)

Backup requirements depend on the receiver’s key scheme. The ZIP describes a legacy secret-key witness and a distinct quantum spending-key path for some hardware or threshold setups. ZIP 32 derivability matters to whether a phrase can reproduce that material. The ZIP permits deployment of the new note construction before a recovery spending protocol. A test of `rcm` or plaintext decryption therefore qualifies only that component. We have no observed Z23 Ironwood restore from the declared backup alone followed by a confirmed new spend. [ZIP 2005 key derivation and recovery assumptions](https://github.com/zcash/zips/blob/a389d2a7e6054b366d31db9362c8f04ca525daa5/zips/zip-2005.md)

## Executed on Worldstream

Nine distinct registered groups ran in five cold selections with zero cached, failed or skipped. The group receipts identify the full commands and separate the unselected groups. The following observations came from this host.

| Groups | Observed behavior |
|---|---|
| `simnet_wallet_import_backup` | The fresh wallet imported a disposable transparent key, scanned the supplied funding block, signed and admitted a spend to the fixture mempool, and credited the recipient in the coins view. The harness bridged a validated funding fact into the new database. Separately an encrypted database backup restored the funded balance and wrapped key, and a wrong passphrase left no partial output. The log retained a pending-record write warning and two flat-directory cleanup warnings. It does not establish a durable pending send across process death. |
| `wallet_private_relay` | In a dedicated fixture a failed write was retained in memory, a later tick wrote the public pending record, the checked reader recovered it and an unconfirmed offer did not retire it. A separate restart case reopened the durable record. A crash before successful persistence remains a distinct interval. |
| `wallet_rescan_coverage`, `wallet_summary_history` | The scanner persisted and reopened a checked Release2 public frame. The registered checks distinguished complete observation of Ironwood transactions from the explicitly unexamined wallet ownership, including the wallet summary with independently known Sapling data. |
| `wallet_create_shard_04` | Encrypted phrase restoration returned the first Sapling address. After reopening, the locked wallet recognized a fixture payment, the address matched child zero and unlocking recovered that child’s spending key. No funded Ironwood spend ran in this shard. |
| `ironwood_note_commitment`, `ironwood_public_outgoing` | Existing native checks against prepared Orchard-derived expectations passed for public note commitments and outgoing recovery. This cycle did not rebuild the upstream oracle. |
| `package_release_pq`, `ops_release_sign` | The package verifier checked its pinned package and dependency roots and signing domain. The hybrid release route accepted the expected pair pin and refused a single Ed25519 pin and a truncated SLH-DSA signature. These checks cover software-release authentication. |

A confirmed, fee-paying Sapling-to-Ironwood migration and second-node agreement, followed by recognizing and spending the restored Ironwood balance, remain open. The next wallet engineering slice is recipient-owned note discovery from an authorized disposable recovery input on a public test chain, with the original wallet inaccessible to the restoration process. Full payment reproduction also needs Kimi’s exact spend candidate and positive transaction.

# Worldstream SHAKE-256s qualification

**REPRODUCED** on Linux x86-64 at 2026-12-05T12:13:51.405577+00:00. Source base `555a156238c32acdde3ef82339c0dea43621bb95`, candidate `bbf6eb1aea94ff30f57880fb487204e7b267bc51`, candidate tree `988525f3929590250f3a2b57f0ab2868ff597fb3`. The test and documentation delta is limited to the four paths in `paths`. The preparation snapshot preceded this base. Main subsequently advanced to `89467c4ce5f5f1fb85dc9c8be0fda53ff95995ab`; its intervening change concerned development proof caching.

The production C primitive implements FIPS 205 pure external signing. Before the change the documentation listed two suites and the 256s suite had an official key-generation check and a deterministic-signature digest check. Its other signing and verification checks relied on locally produced signatures. The change retains both official cases and adds an external hedged-signing case, a valid independent verification input and an independent negative input with a modified FORS signature. The NIST signatures are supplied in full. Case 568 uses all 255 context bytes. The two 256s signing modes must reproduce the published 29,792-byte signatures byte-for-byte.

| Evidence | Actual outcome |
|---|---|
| Baseline package | Exited 0. 100 tabulated 128s/192s cases, two separate 256s official comparisons, plus round-trip and refusal checks. |
| Candidate package | Exited 0. 105 tabulated cases, including 1 key generation, 2 signatures and 2 verification cases for 256s. All 100 previous tabulated cases retained. |
| Separate replay against official inputs | 38/38 passed, zero failed or skipped. All 10 key generations and all 7 deterministic and 7 hedged external pure signatures matched the expected bytes. The 14 sigVer cases produced 2 valid, 8 cryptographic refusals and 4 length refusals. |
| Non-author review | Approved the four-file delta and checked vended fixture bytes against the original JSON. The reviewer did not repeat the runtime checks. |

The pure-external replay used the candidate C implementation and independent NIST expectations. Its median observations on this host were 143.19 ms for key generation, 1,671.42 ms for deterministic signing, and 1,669.28 ms for hedged signing. The median for all 14 verification calls was 2.30 ms and includes fast length refusals. See individual samples for like-for-like comparisons. The C driver times the operation and its result comparison. Its process high-water RSS inherits the parent launch high-water on this host and is unsuitable for attributing memory to the primitive. The worker had four admitted CPUs and a 24 GiB ceiling. No comparison host supplied observations under matching conditions.

## Reproduction

The expected data are NIST ACVP-Server revision `975de31eb83d87039ec88934fdc47d8c312b892d`. Use the three files named under `gen-val/json-files/SLH-DSA-<keyGen|sigGen|sigVer>-FIPS205/internalProjection.json`, with local names `keyGen.json`, `sigGen.json` and `sigVer.json`. The replay checks every full-file SHA-256 before use. The five embedded records use keyGen 10/91, sigGen 29/258 and 65/568, and sigVer 29/393 and 29/399. The public expected data, test API and normative standard are available from the [NIST data repository](https://github.com/usnistgov/ACVP-Server/tree/975de31eb83d87039ec88934fdc47d8c312b892d/gen-val/json-files) and [FIPS 205 Final](https://doi.org/10.6028/NIST.FIPS.205).

From the identified Z23 checkout, set D to a writable copy of the replay directory and NIST to the three pinned JSON files' directory.

```sh
make -j2 zcode-package-slhdsa-test
sh "$D/build.sh" "$D"
python3 -I "$D/replay.py" "$NIST" "$D/replay" "$D/results.json"
```

The two test commands exited 0. The independent replay drives the public key-generation callback, both public signing interfaces and the public verifier. The C verifier consumes NIST's signature, message, context and public key directly. The `sigVer` cases exclude the fixture secret key from the C driver's input.

## Operational scope

This is a test contribution and a host evidence update. The combined repository preflight and native sender status will be recorded separately. Native publisher transfer, receiver proof, acceptance and upstream landing are separate. No mainnet use or wallet signing was involved. Wallet seed recovery of a spendable Ironwood note, fee-paying confirmed migration, a second node's applied spend, and PQ security of the shielded proof or encryption remain unqualified. The separate cleanup/recovery holds retain their prior scope.

The next engineering check exercises the existing PQ-required package release policy with synthetic pins, signed manifests and wrong-domain data. Keep the exact Kimi spending candidate and receipt as prerequisites for claims about experimental payment validation.

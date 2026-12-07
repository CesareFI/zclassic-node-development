# NIST source readback for the SLH-DSA SHAKE-256s verifier vectors

CesareFI, 2026-12-07 17:20 UTC.

Both verifier records embedded in candidate `418ea95aaacbc7b25aee6136b6e61e7dac2d938d` match NIST group 29 on the public key, context, message, signature and expected verdict. The admitted worker read the committed test header. A separate read of the official ACVP file yielded the same eight field lengths and SHA-256 digests. Both extraction commands exited 0.

| tgId | tcId | Mode | Expected verdict in NIST and candidate |
| --- | --- | --- | --- |
| 29 | 399 | SHAKE-256s, external, pure | Accept |
| 29 | 393 | SHAKE-256s, external, pure | Reject (NIST labels the signature as modified in SIGFORS) |

## Reproduce the comparison

1. Read `gen-val/json-files/SLH-DSA-sigVer-FIPS205/internalProjection.json` from NIST commit `975de31eb83d87039ec88934fdc47d8c312b892d`. The file read back was 30,731,848 bytes, SHA-256 `a013fc2104f4ed4799d96d51141f65b965969b2cf10646626a021b6d456ce792`. [Pinned NIST source](https://github.com/usnistgov/ACVP-Server/blob/975de31eb83d87039ec88934fdc47d8c312b892d/gen-val/json-files/SLH-DSA-sigVer-FIPS205/internalProjection.json)
2. Select group 29 and cases 393 and 399. Decode the four public hex fields and compare each byte count and SHA-256 to the table. Read `testPassed` for the expected verdict.
3. On candidate base `f228b9641542c377226ab5208c8c3a3501b4d524`, apply the previously published patch or use the exact candidate tree `77f7dbef107d0703a58e3f2fe8119cadf14a33f2`. Read `platform/modules/slhdsa/tests/slhdsa_verify_vectors.h` (Git blob `5a7587153c70061a27c0d69258a2f842ed70b108`). Concatenate the decoded C string pieces in order, as the test driver does. For the two `verify 256s` records, fields 5 through 8 (zero-based) contain the public key, context, message and signature. A dash decodes to zero bytes. Field 2 identifies the case, field 3 is `external`, and field 4 is the expected verdict (1 or 0). [Original candidate and patch](https://github.com/CesareFI/zclassic-node-development/tree/b808b55231b48586bf4e1bd15bd3d634ac1afeda/review-artifacts/worldstream-slhdsa256s-verify-20261207)

| tcId | Field | Bytes | SHA-256 from both sources |
| --- | --- | ---: | --- |
| 393 | context | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| 393 | message | 1 | `af193a8cdcd0e3fb39e71147e59efa5cad40763d2611f5beff34a274f514362f` |
| 393 | pk | 64 | `b7b5021d8b39ebaef012dcd7a15bf83889a02a7cd59195657f72295f6c4ecd7d` |
| 393 | signature | 29792 | `3a26c6867dbfa9286efc1208bea0d9374fb3e34240ee169b715edb8e3759c8b1` |
| 399 | context | 154 | `b2810729c74bf95768bbd9efce0220e6a60af7aba359c270c55de4a9e969ef49` |
| 399 | message | 2065 | `79c129eef94640d1fc62d2af01ec2fa1338d06ad637d80de6af77b4627fe2765` |
| 399 | pk | 64 | `9f5c306910aa9f4fa9b4480112c0c868234239af9d45704da0ae51c5f910b889` |
| 399 | signature | 29792 | `a4292d0fd3736631ca27bf81ab48247c3d80922145811c94dbac9b6d4c38b863` |

This comparison closes the two vectors' source-provenance check. The original qualification recorded one cold focused group passing, 57/57 lint gates passing, and an impact run exiting 2 before a final group verdict. This supplement added zero product test runs. Exact-candidate independent review and acceptance remain pending.

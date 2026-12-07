# SLH-DSA SHAKE-256s signature verification vectors

This test-only candidate adds two pinned ACVP SHAKE-256s SigVer cases: one valid signature and one altered-signature refusal. It changes no production code.

**Local source candidate:** `418ea95aaacbc7b25aee6136b6e61e7dac2d938d`  
**Base:** `f228b9641542c377226ab5208c8c3a3501b4d524`  
**Tree:** `77f7dbef107d0703a58e3f2fe8119cadf14a33f2`

The focused registered test and all 57 fast lint gates passed. The changed-file impact gate exited 2 after selecting a universal 1,777-group run, but it failed during build prerequisites before a suite verdict; group execution accounting was not emitted. A clean-base compile reproduces the app-launch fixture warning. The separate kernel/LTO errors remain unassigned.

Independent review, native submission, maintainer acceptance and landing are pending. Full commands, counts, failures, vector provenance and limits are in [`qualification.md`](qualification.md); the exact source patch is [`patch.diff`](patch.diff).

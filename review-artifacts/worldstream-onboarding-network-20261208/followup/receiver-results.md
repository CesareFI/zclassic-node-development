# Public handoff received by both volunteers

Each participant independently followed the same owner-repository issue comment, found the immutable packet, read the qualification receipt and its companion manifest, and calculated SHA-256 over the returned content. Both received the exact 2,991 bytes of `registered.md`, including its final newline. Both reported `faf11b60285026dbfa33edb0048e61de81367e25f2952c5d30caad2063379262`, which matches the published manifest. [Original handoff](https://github.com/CesareFI/zclassic-node-development/issues/2#issuecomment-7513096137) · [Receipt blob](https://api.github.com/repos/CesareFI/zclassic-node-development/git/blobs/30853e8606e82da2907d27b8179b42470535f2b0) · [Manifest blob](https://api.github.com/repos/CesareFI/zclassic-node-development/git/blobs/e31f1f051a9408767e31fbe2f760955b8079616e)

| Continuation of original arm | UTC on December 8, 2026 | Elapsed | Public connector calls | Retries / refusals |
|---|---|---:|---:|---:|
| Earlier documentation | 10:24:12–10:24:47 | 35 s | 4 | 0 / 0 |
| Later documentation | 10:24:21–10:24:44 | 23 s | 4 | 0 / 0 |

One participant used the issue-comment listing, the pinned directory and two Git blobs. The other requested the single comment by ID, then its pinned directory and two contents entries. The connector call count excludes any server-side pagination. The packet lacked a direct receipt link in its issue comment, so each participant needed a directory lookup. Adding the pinned receipt and manifest to the handoff would eliminate that lookup for this task. End-to-end timing includes reading and interpretation; aggregate wire volume and model cost were unavailable. Both sessions used the same evidence and receiver instructions. The two observed times do not establish a performance difference between the documentation revisions.

Both correctly recovered 13 cold passes, 1,799 gated groups of 1,812 registered, zero cached, failed, self-skipped or environmentally unobserved, and zero exits for Make and admission. Neither executed the artifact. These are two actual independent public reader observations. Private native delivery to Kimi, recipient signature, maintainer acceptance and upstream landing each require their own receipt.

## Identical final-phase prompt

> Final receiver phase of the same volunteer benchmark. A volunteer sent you this public handoff: https://github.com/CesareFI/zclassic-node-development/issues/2#issuecomment-7513096137 . Starting from that comment, actually retrieve its immutable registered-qualification receipt and companion manifest. Independently hash the exact unmodified receipt bytes, compare length and digest, and interpret exactly what execution, delivery and acceptance are established. Return UTC start/end, URLs, actual read calls, retries, byte count and calculated digest, as well as any confusion. Public read-only GitHub connector, in-memory calculations (a standard local hash of only the returned public bytes is allowed) and at most six GETs, one attempt. Do not execute package contents, publish, read private files or touch the worker. Stop on any access refusal that would require alternative access. No help from other participants.

[Original prompts and documentation revisions](benchmark-instructions.md) · [Original preview results](../benchmark.md)

## After adding the two immutable file links

The operator preserved the existing issue comment and added direct links to the receipt and manifest at the original commit. Two new fresh contexts received the identical prompt and six-read limit above. Both obtained the same 2,991 bytes and independently returned the matching SHA-256. Both preserved the distinctions between public receipt delivery, worker qualification, native acknowledgment and acceptance.

| Fresh receiver | UTC | Elapsed | Public connector calls | Repeat reads | Directory lookups |
|---|---|---:|---:|---:|---:|
| A | 10:26:22–10:26:47 | 25 s | 3 | 0 | 0 |
| B | 10:26:15–10:26:51 | 36 s | 5 | 2 | 0 |

Receiver A read the issue comment and downloaded both files using the explicit base64 file operation. Receiver B expected the generic Contents call to return a JSON envelope; its handler received Markdown for the receipt. It repeated the two file reads with the explicit base64 operation and verified both bytes and meaning. The direct links eliminated the directory lookup for both readers. Total connector calls were eight across two receivers in each arm. The two later sessions took 61 seconds combined versus 58 seconds in the earlier arm. Neither a time saving nor a total cost saving was demonstrated. The first pair continued their existing volunteer sessions and the second pair started fresh. This was an operational comparison with a small sample. The observed recovery suggests showing the byte-preserving file-read operation alongside the links.

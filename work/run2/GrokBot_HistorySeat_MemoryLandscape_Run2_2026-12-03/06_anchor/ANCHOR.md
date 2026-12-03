# Public anchor of PREDICTION.md (run 2)
- sha256(PREDICTION.md) = 71526d7b0893b24dc62524eb976d6b0079258360df44bdc470cd8ab45526fabd
- Written 2026-12-03 08:56:37 CST. Only the 32-byte hash went to the public OpenTimestamps calendars a.pool and b.pool.opentimestamps.org, at 08:56:49 CST, with HTTP 200 from both. No file content was sent, no account was used, and nothing was posted.
- `PREDICTION.md.a-pool.ots` and `PREDICTION.md.b-pool.ots` are detached OpenTimestamps proofs, built as header + sha256 op + digest + calendar response. They are *pending*: the calendars commit the hash into a Bitcoin transaction within hours. After that, `ots upgrade PREDICTION.md.a-pool.ots` and then `ots verify -f PREDICTION.md PREDICTION.md.a-pool.ots` (opentimestamps-client) prove that the hash existed before the Bitcoin block time.
- Until it is upgraded, the calendar's own receipt attests the submission time. The variant runs started after 08:56:49 CST.

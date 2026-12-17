Correction to the evidence comment above: it says U2 has no PASS. That holds for the committed record, docs/designs/issue-watcher-live-test.md, but a normal-launch U2 live run did pass and was not yet written into that file.

U2, normal launch, 2026-12-02 19:28 to 19:30 UTC, disposable issue 1098, no shim: PASS. The watcher launched issue 1098 in one normal cycle (audit reason launched, entry state launched, sessions 6 to 7) and stored the operation id of the real success reply, format 13 digits, a dash, 32 hex digits, read at result.operationId. No retry was made. Source: the live-test notes of that run (UNVERIFIED by a second reader).

What follows from it: U1 and U2 now each have a PASS, and U9 is still NOT RUN, so the retry gate `AUTO_RETRY_ALLOWED` stays False (it needs a recorded PASS for U1, U2 and U9). A docs pull request is being prepared to record the U2 PASS in the committed live-test file. U5, U9 and U11 still wait for the Orca restart at the end of all work.

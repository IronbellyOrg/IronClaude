U2: FAIL (path differs) on the first run; fixed by pull request 1092 (OPERATION_ID_PATHS reads result.operationId) and re-checked in Part B: the watcher read the id of a real first launch. Reply: live-test-replies/U2-launch.json
U1: PASS sessions 2 -> 2, prompts 1 -> 1 (replay with the full original argv plus --retry-launch returned the same operation id and the same terminal; reply shape result.operationId, ok matches RETRY_REPLY_PATHS). Reply: live-test-replies/U1-retry.json
U4: ADMITTED-AS-NEW sessions 2 -> 3 (a well-formed unseen id started a new session; a malformed id is refused locally with invalid_argument "Malformed --retry-launch operation ID"). Replies: live-test-replies/U4b.json, live-test-replies/U4.json
U7: PASS (full form accepted, short form refused): the short form (--retry-launch only) is refused locally, invalid_argument "Missing required --agent". Reply: live-test-replies/U7-short.json
U12: PASS sessions 2 -> 2 (replay with a different prompt refused: error.code agent_session_operation_conflict). Reply: live-test-replies/U12.json
U10: NOT OBSERVED: the launch client finished before a 3 s and a 0.4 s kill, exit 0, full reply with the id printed, a session started each time (sessions 3 -> 4, 4 -> 5). A cut launch could not be produced.
U8: PASS (same host; the state folder is on an overlay file system, not nfs, cifs, sshfs or 9p; the code is on ext4)
U5: NOT RUN (needs the Orca restart)
U9: NOT RUN (needs the Orca restart)
U11: NOT RUN (needs the Orca restart)
U3: NOT OBSERVED
U6: NOT RUN
Part B: RUN 2026-12-02 19:15 to 19:18 UTC on disposable issue 1096, with the lost-reply shim (the real first launch ran, its reply was lost). See the lines below.
B1: PASS dry run printed would_launch 1096 (after GitHub's issue search listed the new labelled issue about 9 minutes after creation; until then the watcher saw discovery_count 0).
B3: PASS cycle 1 exit 7, reason launch_unknown, entry state unknown with the operation id of the real launch, launch_prompt "/sc:issue --claim 1096 --pipeline none --stage research", retry_at null; sessions 5 -> 6.
U1 (watcher): PASS cycle 2 audit reason retry_launched, entry state launched with retry_at set, sessions 6 -> 6, one claim session titled for issue 1096 (no second one).
B5: PASS cycle 3 audit reason already_dispatched, no retry line, no new session, exit 0, status healthy with launched 1.
Note: the audit has no separate retry_started line; the replay shows as one retry_launched decision.
Note: the shim fakes the lost reply (U3 stays NOT OBSERVED); a real Orca lost reply with an id was not produced.
Still NOT RUN: U5, U9, U11 (need the Orca restart; owner said wait). The gate stays False.
U2 (normal launch, 2026-12-02 19:28 to 19:30 UTC, disposable issue 1098, no shim): PASS the watcher launched issue 1098 in one normal cycle (audit reason launched, entry state launched, sessions 6 -> 7) and stored the operation id of the real success reply, format <13 digits>-<32 hex>, read at result.operationId; no retry was made.

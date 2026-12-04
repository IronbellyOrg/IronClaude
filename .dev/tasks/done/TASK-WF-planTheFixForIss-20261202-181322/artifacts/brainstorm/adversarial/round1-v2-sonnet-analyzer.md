# Round 1 statement, Variant 2 (sonnet:analyzer)

Source: message from the advocate teammate adv-v2-sonnet-analyzer, received by the parent session at 19:43Z and saved verbatim. Read-only advocate, no file written by it.

POSITION. The polling floor must work with zero worker cooperation, so ids come from transcript structure and the text hash is only a join key. Selections and Bash `ask` results need strict settlement rules. V2's strong parts: root cause (U-004), backward read with "could not determine" (U-005), gateway-alias risk (U-006). V2's weak parts: the precheck claim and the settlement rule for marker asks.

STEELMAN V1. One source of truth (the transcript). Only complete extension design: detector tuple, a pending_ask rule right after waiting_signal, an ask1: version prefix. Only concrete Dispatch-to-transcript join (worker-show, tab map, Bash ask text, unjoined fallback plus S5 suppression, so a failed join cannot double-relay). Human-prompt-only settlement is the safest rule for marker asks. It reads the precheck help correctly.

STEELMAN V3. Receipt store persists before ack, so a crash leaves delivery "uncertain", not "answered". A worker self-answer cannot settle an ask. Delivery means owner-visible, not mailbox acceptance. A stale-scan indicator survives a deleted job. The 94-minute answer is tested with a fixture, not a paid wait. Error or cancel results are not approval.

STRENGTHS (V2).
1. Root cause traced to rules: waiting_signal needs orca.agent_wait (classify.py:227-249); with no Dispatch row, idle and person_active file a waiting worker as a person's session; _tail_from_bytes keeps only ids and times (probes.py:873-903). So the fix is a new read, not a rule tweak.
2. Backward read has a stated failure mode: "could not determine", never "no ask". V3 asks for the same but gives no cap; V1 only does it when tail_complete is false.
3. The text hash works for any session; it needs nothing from the worker.
4. Gateway-alias risk and pilot (U-006): the "no opus" stop rule can pass falsely. This session's model id is claude-gw-tier1b.
5. Per-case call caps (470 plus 130 spare) make the retry rule mechanical.

WEAKNESSES in V1 and V3.
1. X-001/C-001, V3: the id is written into the marker line by a helper. A person-started session never runs it (WC-16, WORKER-CONTRACT.md:324), so the floor depends on the worker memory decision 4 forbids.
2. X-001, V1: collapse needs the tab map plus byte-equal question text. Its own fallback (ask1:dispatch:<message_id>) gives two ids when the join fails.
3. X-008/A-009, V1: says a tool_result with the same id settles a Bash `orca orchestration ask`. I checked `ask --help` (you also did): "Timeout leaves the question pending; resume with the original message ID" (default 10 min, max 30). A tool_result can appear while the question is open, so V1 marks it answered too early. V3's error/cancel rule is closer.
4. C-007, V1: marker rule requires stop_reason: end_turn. transcript-evidence.md:9 shows only stop_reason: tool_use, so end_turn for a text turn is UNVERIFIED.
5. X-004/C-006, V3: "correlated owner response" has no mechanism for a no-Dispatch session; the owner types in the terminal and no id travels with the reply. It would stay open forever.
6. C-008/X-005, V3: no precheck means a paid Sonnet start every 5 minutes (288 per day) when nothing is pending. The help gives a cheap skip.
7. X-006, V1: any assistant record with no result as candidate, plus superseded, orphaned and a 30-minute rule, widens the state space with untested states.
8. C-009, V3: four-state receipt store with payload-hash quarantine is more than a 600-call suite can pin.
9. X-012, V3: uses orca-ide; the repo says orca.

CONCESSIONS.
1. X-005: confirmed. `orca automations create --help` says a non-zero precheck exit, error or timeout skips the run (skipped_precheck). V2's claim that --help does not state this is wrong; V1 is right. My pilot test for it is unneeded; a pilot for the precheck's PATH and cwd is still useful (V1 risk 1).
2. Stop-guard line: I cited the ORCA_TERMINAL_HANDLE exit at :31; the real line is 29.
3. X-004: V2's "or any later assistant record" can mark an ask answered too early (a hook or wake prompt can produce one with no human reply). V1's human-prompt-only rule is safer.
4. A-002: V2 does not say how a human prompt is told apart from injected type:user records. Open for all three.
5. C-009: V2 has no dedupe store; the report row alone cannot stop a double relay when runs overlap (A-008). V1's or V3's store is needed.
6. The 5-minute coordinator turn is an assumption (labeled so). The report row placement is undesigned in V2; V1 designed it.
7. C-004: V2 said claimed sessions are launched by `worktree create --agent`, not worker-start. You report refs/claim.md:125 says that since issue 949 they use worker-start. I did not check that file; if you are right, V2 is wrong and V1/V3 are right, and Dispatch push covers claimed sessions.

SHARED ASSUMPTIONS.
A-001 QUALIFY: turn end is a transcript fact only if the final record shows it; evidence does not show end_turn, so measure from the last assistant record timestamp; a hung turn has no end.
A-002 QUALIFY: real need, not a given; settlement must test "not a tool_result and not meta"; meta fields need a live capture.
A-003 QUALIFY: WC-3 guards a bound worker's --to; the automation agent is not a bound worker, but acceptance is unproved; test in the pilot.
A-004 ACCEPT: with no dashboard (issue 718), "delivered" means chat or Run output the owner reads; say so in the suite.
A-005 ACCEPT: record at 17:09:12Z, answer at 18:43:55Z (transcript-evidence.md:11).
A-006 ACCEPT: a column-0 line in a text block of an assistant record reduces quote risk but does not remove it.
A-007 ACCEPT: a locked file ledger works on one host and user; ledger.locked exists (ledger.py:437).
A-008 QUALIFY: overlap is possible; dedupe by id makes it harmless; --precheck-timeout defaults to 60 s.
A-009 REJECT: ask --help says timeout leaves the question pending, so a Bash tool_result does not prove an answer.

PER-POINT WINNERS.
X-001: hybrid. Selection: V1 tool_use.id. Marker: V1 rec:<uuid>#n. Cross-channel fallback key when V1's join fails: V2 hash of session plus marker text. Avoids V1's double id and V3's worker-memory dependence.
X-002: V2. Idle 2 min (check --wait wakes on the message, WORKER-CONTRACT.md:120); mid-turn 10 (batch replays until acked).
X-003: V3 (15 on each channel), plus V2's 20-minute safety-net bound.
X-004: V1, plus V3's rule that a worker self-answer never settles.
X-005: V1 (verified in the help text).
X-006: V1 (superseded reported once), with V2's backward read supplying the evidence.
X-007: V1 and V2 (selection is poll-only); V3's id copied into question text depends on worker memory.
X-008: V3 for selections; for Bash ask, a new rule: not settled by a tool_result while the question is still open. V1 is wrong here.
X-009: V1 (idempotent install-net, owner's go in chat).
C-005: hybrid: V2 chunked backward read to 2 MiB, V3 persistence across scans and restarts, V1 superseded state.
C-008: hybrid: V1 command and --check precheck, plus V3 stale-scan indicator.
C-011: hybrid: V2 per-case caps and gateway-id pilot, V3 in-flight reserve and "six passes required", V1 stop on unknown cost.

NOT VERIFIED BY ME: seed-brief.md, src/superclaude/cli/sweep/*.py and refs/claim.md were not read; sweep-code citations come from the variants. Verified directly: ask --help, automations create --help, worker-stop-guard.sh lines 29/239/245, transcript-evidence.md lines 9-11, WORKER-CONTRACT.md lines 140-142.

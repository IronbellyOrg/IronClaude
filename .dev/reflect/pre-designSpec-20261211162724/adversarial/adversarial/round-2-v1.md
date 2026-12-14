### Round 2, Variant 1 Advocate (sonnet:analyzer) rebuttal (condensed by the orchestrator)

Short names: P is the plan, S is `source.md`, H is `settle.sh`.

**Headline.** Only the O9 backtick pin is newly conceded as blocking. The "no send", `make lint` and gate 6 findings are Medium. The pre-push recheck and the constraint wording are Notes.

**Response to V2's points.**
- C-005 (no send, S:329): conceded that it is not only a restatement of OI-1, because S:329 says "adds the acceptance requirement". Still not blocking: the design's section 9.4 table (S:379-387) has no row or test for it, it is not one of the five issue criteria (S:430-434), the code being built cannot send (P:21 bans a message to a worker; the `NEVER_IN_A_SCRIPT` test keeps "send" banned, P:162), and S:329, S:410 and S:408 leave the OI-1 tension to the owner and say "none blocks the build". The gap is that Task 14's OI-1 write-up (P:220) does not carry it; one sentence fixes it and changes no task, check or decision. MEDIUM.
- C-006 (`make lint`): a real omission (S:423 lists it; `grep lint` over the plan finds nothing), but no task or decision rests on it and CI catches a ruff failure; one line in Task 13's criteria fixes it. MEDIUM. V2's table says MEDIUM while its block says blocking (X-003), which V1's advocate accepts as an inconsistency.
- C-008 (recheck of 869 and 881): P:20 already covers the edit-time read; S:426 is an advisory trailing paragraph after the numbered build steps 1 to 7 (S:418-424). NOTE.
- C-007 (O9 backtick pin): accepted, blocking (P:109, P:189, S:310-312; the checker is a plain `in bullet` test).
- C-002: accepted V2's addition that Task 10 depends on Task 9 (P:158); keeps the two named tests (`test_settle_script_source_scan` at test line 1438 and `NEVER_IN_A_SCRIPT` at lines 4137-4158).
- C-001: V2's advocate conceded it; same root cause as V1-F1.

**Updated assessment of V2.** Finds one defect V1 missed (the O9 backtick pin) and three real gaps (no send, lint, pre-push recheck); V1's advocate credits all four but rejects "blocking" for the three gaps. V2 still lacks the plugin root cause, the two failing tests by name, and the missing SKILL.md sentence.

**New evidence.**
- Gate 6 (C-004): the design contradicts itself: DD-5 (S:54) says "Only `completed` passes; any other value gives `dispatch_not_completed`"; the gate table (S:124) says "other than `completed` (or none)", which can be read as "none passes". The plan (P:49) says the token applies "for a `dispatch=` value other than `completed`", so a TASK line with no `dispatch=` passes gate 6 on a literal reading. `dispatch=` is absent only when the worker-list row has no `dispatchStatus` (H:1142 prints it only when `DISPATCH_STATE` is non-empty; `cmd_task` sets it from `.dispatchStatus // ""`, H:1210). Neither S:352 nor Task 8 (P:136) tests a missing value. A release still needs gates 10, 11 and 12 (S:128-130): one row, `reclaimable`, `nextAction.kind` `release`, repeated right before the call. So it is a wording gap, not an open door.
- P:19 against Task 14 (P:220): the sentence "Edit only under `src/superclaude/`, `tests/` and `docs/`" is followed by a list of forbidden paths (`.claude/`, `.dev/issues/`, `plugins/` by hand); the package folder is not on it, the package's own progress ledger would also be outside the "edit only" list, and Task 14 says "in this package".

**Final grades proposed.** (a) no send, C-005: MEDIUM. (b) `make lint`, C-006: MEDIUM. (b) pre-push recheck, C-008: NOTE. (c) gate 6 with no `dispatch=`, C-004: MEDIUM (fix is a few words in Task 2 plus one test case in Task 8; DD-5 unchanged). (d) constraint against Task 14, C-010: NOTE. Still blocking: C-001/X-001, C-002, C-003, C-007.

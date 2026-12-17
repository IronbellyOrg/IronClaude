# Round 2.5 invariant probe (independent fault-finder)

Files Read this round: the plan (PLAN), source.md (SRC), handoff.py (HO), approval_record.py (AR), cli.py lines 43-160 and 290-420 (CLI), swarm/atomic.py `write_prepared_bytes` (AT), WORKER-CONTRACT.md lines 405-454 (WC), tests/issue_pipeline/test_handoff_crash.py (CRASH), test_handoff_cli.py 235-285, the diff analysis, and the three Round 2 rebuttals. Grep results cited for tests and for `by-dispatch` in `src/superclaude`. No Stage 1 branch-trace.md exists. No command or test was run; no repo file was edited. Every trace below is a reading of the code, not a run.

Trace result for A-001 (not a finding): the plan's `_fields()` shape validates on reading. `_new_record` accepts every key (HO:357-361); the worktree path is absolute (HO:169); the 64-hex input hash matches `_HASH`; the handoff id is recomputed from repo, issue, stage, worktree_key and claim.started_at (HO:207-210). The reservation sets pass `_check_move` (HO:487-490), the nonce is 32 hex (HO:99), the cleanup closure satisfies HO:619-622, and the first mark moves the record to revision 2 and creates the intent (HO:639-641). Task 2: `uncertain` to `started` is allowed (AR:287-291), the forward move needs `dispatch_id` (HO:633-634), and the pointer body is `<hid>\n` (HO:568). The third-wake refusals are `already-started` (AR:249-253) and `bad-move` (AR:287-292). So each call in the plan does what the plan says. The findings below are about what that proves.

---

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: "No second start happens" is shown by the two tests alone. A "start" is the Orca `worker-start` call. The tests never call it. They exercise the primitives (`adopt_create`, `create_start_intent`, `mark`) that the coordinator is told to consult first.
STATUS: UNADDRESSED. PLAN:21 says the reply and the read-back are simulated, but the Goal sentence (PLAN:15) still reads "starts no second worker".
SEVERITY: MEDIUM
EVIDENCE: Falsifying condition: a coordinator that calls `worker-start` after an `uncertain-launch` refusal, or that skips `adopt-create`. Nothing in code gates `worker-start`; the only gate is prose in WC:422 ("only a `created` result may start a worker") and WC:431 and WC:434 ("never retried for an `uncertain` adoption row"). Enumeration of gates between the tests and the claim:
- G1, test to helpers: shown, by the trace above.
- G2, helpers to CLI verbs: NOT shown. The coordinator uses the CLI. See INV-003.
- G3, CLI output to the coordinator's behaviour (H4 recovery skip of H5-H8, "only `created` starts"): NOT shown and not mechanically enforced. It is prose followed by an agent.
- G4, `worker-list` read-back: simulated by a literal; NOT shown. WC:434 says the id is "read from Orca and never from a file".
- G5, two concurrent wakes: not exercised; only sequential wakes. Concurrency is covered elsewhere (`test_approval_concurrency.py:76`, `test_handoff_concurrency.py:181`).
A defensible claim is "every helper the coordinator must pass through refuses a second start". It is not "the coordinator starts none". Word the result and the Goal that way.

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: Task 2 shows that recovery "finds the Dispatch through the adoption row and the pointer".
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `src/superclaude` has no reader of `by-dispatch/`. Grep finds only `write_dispatch_pointer` (HO:548-578), the `DISPATCH_DIR` constant (HO:531, 563), a docstring (HO:280), and the prose at WC:434. So the "recovery lookup" in Task 2 is code written inside the test. The test writes the literal `ctx_788` to the adoption row (`adopt_mark`) and to the handoff (`mark`, which writes the pointer), then reads the same literal back. It is a round trip, so it proves the writes are mutually consistent and that the pointer holds `<hid>`. It does not prove that any shipped recovery routine locates a Dispatch. Falsifying condition: the real recovery starts from `worker-list` (WC:429, 434) and writes "only what is missing". The partial states are never entered: row `started` with handoff still `start-reserved` and no pointer, or handoff `coordinator-agent-started` with the row `uncertain`. Cheap hardening within the plan's scope: after the writes, do the lookup from a cold read (a fresh `ar.adopt_show`, a fresh `read_all`, and a fresh read of the pointer file) so that it does not reuse variables held from the writes. State in the result that the lookup is test-side.

ID: INV-003
CATEGORY: sufficiency_challenge
ASSUMPTION: The library calls stand for the CLI verbs (`adopt-create`, `adopt-mark`, `handoff-mark`) that the coordinator actually runs.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The CLI adds behaviour the tests skip. `_check_issue_dir` requires the issue folder's basename to equal the issue number, so it must be named `788` (CLI:147-150). `handoff-mark` passes every `--set` value as a string (CLI:360-366). `_run_record` maps `ApprovalError` to `refused:<reason>` with exit 1, but a `blocked` or `conflict` result (for example `intent-exists`) is printed as JSON with exit 0 (CLI:43-53). The plan's second mark raises, so it maps to `refused:`. The `blocked` path does not raise. Existing CLI tests (`test_handoff_cli.py:255-275`) cover the reservation but not this fault sequence. Low because the helper-level scope is what SRC:11 asks for.

ID: INV-004
CATEGORY: state_variables
ASSUMPTION: The adoption row key (issue, stage) is the same on the first and the second wake. The test hard-codes `"implement"` for both.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The row path is `adoption-<issue>-<stage>.json` (AR:126-129), so a different stage string gives a different row, and `adopt_create` returns `created` on it (AR:247-265): a second start. The CLI default for `--stage` is `plan` (CLI:58). WC:431 says only "run `adopt-create`" and does not say where the stage string comes from. For level `none` WC:420 derives it from the live Status. A live Status that moves between wakes (Ready to In progress, WC:454) or an omitted `--stage` would change the key. The test cannot show that the coordinator derives the key from the handoff record's `stage`. It shows only that the row blocks a second start when the key is the same. Falsifying condition: two wakes that derive different stage strings. Suggest one sentence in the result naming this as untested, or one extra assertion that `ar.adopt_create(approvals, 788, <another stage>, T)` returns `created`. That assertion would document the key boundary but start nothing.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: The second `ho.mark(..., 2, "start-reserved", <same sets>)` leaves the record at revision 2 for a reason that is stable. Note 1 of the consensus pins the reason `execution-key-misplaced`.
STATUS: ADDRESSED in part (Note 1 pins the reason; it does not say the refusal depends on the sets).
SEVERITY: LOW
EVIDENCE: The refusal comes from the same-state branch (HO:479-481), which rejects any `execution.*` key. Nothing else stops a same-state mark: a second mark at revision 2 with only `cleanup.*` or `coordinator_id` sets passes `_check_move`, skips the intent branch (guarded by `doc["state"] != target` at HO:625 and HO:639), and is written as revision 3 (HO:646-650). So "revision still 2" holds only because the sets include `execution.nonce` or `execution.start_intent_id`. If the implementer builds the second call's sets by hand and drops the execution keys, the test fails loudly (revision 3), not silently. Reuse one module-level constant for both marks, and pin the reason on that.

ID: INV-006
CATEGORY: state_variables
ASSUMPTION: A "lost reply" always leaves the adoption row `uncertain`.
STATUS: UNADDRESSED, harmless
SEVERITY: LOW
EVIDENCE: If the coordinator dies between `worker-start` and `adopt-mark --state uncertain`, the row stays `reserved`. The code treats `reserved` and `uncertain` the same: any non-`started` row gives `uncertain-launch` (AR:248-253), and `reserved` to `started` is allowed (AR:287-291). The enumeration shows no divergence, so the claim holds for both. Only the test's setup models one of the two states.

ID: INV-007
CATEGORY: count_divergence
ASSUMPTION: "Revision 2" and "exactly one start-intent file" describe the state the coordinator would see.
STATUS: UNADDRESSED, harmless
SEVERITY: LOW
EVIDENCE: The plan folds the H3 write (`approval_event_id`) and the H5 write (`cleanup.claim`) into the single `start-reserved` mark. The real coordinator makes those two same-state marks first (WC:428, 430), so it reaches `start-reserved` at revision 4 and `coordinator-agent-started` at revision 5. The numbers in the plan are right for the plan's own path (create is revision 1, first mark is revision 2; HO:615), and the cleanup precondition (HO:619-622) is met by the same mark. The plan text says "walks duties H6 to H8"; it also quietly performs H3 and H5. Intent file count: one file is correct (the intent publishes through HO:322-329, whose temp file `.<name>.<hex>` is unlinked in `finally` and does not match `*.start-intent`). Adoption file count: `write_prepared_bytes` uses a `*.tmp` temp file that is replaced or unlinked (AT:22-38), so the `adoption-*.json` glob sees one file.

ID: INV-008
CATEGORY: collection_boundaries
ASSUMPTION: Finding the record through the pointer in `ho.read_all(issue_dir)` tests the pointer.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `read_all` holds one record here, so any lookup by id succeeds on a one-element list. The test still compares the pointer body to `<hid>` and checks `execution.dispatch_id == "ctx_788"` on the found record, which does discriminate. The boundary not exercised is two attempts for one issue (an earlier `settled` record plus a new one; `create` allows that, HO:434) with the same adoption key, where WC:431 says a new attempt "gets `already-started`". The empty cases are fine: the `by-dispatch/` folder does not exist before the pointer write (HO:563-566 creates it only inside `write_dispatch_pointer`), so Task 1's "does not exist" assertion is true, and `read_all` skips the folder (HO:293).

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: Notes 1, 2 and 7 of the consensus (pin the reason, share a helper, share a directory) do not interact badly.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Checked three pairings. (a) The shared helper must stop at the lost reply and must not contain the second-wake calls; otherwise Task 2 would re-run them against the same directory. That is a placement choice, not a defect. (b) One directory for approvals and issue folder: `ar.init_dir` puts `lock` in the directory (AR:90-95) and `ho.create` puts the records under `<dir>/handoff` (HO:429-430), so the `adoption-*.json` glob counts one in either layout. A whole-directory listing would fail loudly on the extra `handoff/` entry. The two locks are different files (`<dir>/lock` and `<dir>/handoff/lock`), so no nested lock arises (AR:101-105; `mark` holds only the handoff lock and `adopt_*` only the other). (c) Pinning `execution-key-misplaced` together with the `create_start_intent(...) is False` check: they cover different things (HO:479-481 versus HO:534-545) and neither hides the other.

---

Per-category summary of what was checked:
- state_variables: INV-004, INV-006. The `hid`, the revision carried between steps and the per-test `tmp_path` isolation hold.
- guard_conditions: INV-005. All other guards used by the plan (`cleanup-missing`, `execution-missing`, `dispatch-missing`, `outcome-not-ready`) pass by trace.
- count_divergence: INV-007.
- collection_boundaries: INV-008.
- interaction_effects: INV-009.
- sufficiency_challenge: INV-001 to INV-003. The plan's claim should be worded as a helper-level claim; the 12-of-12 consensus verdict (PASS, no Blocking finding) is not contradicted by any finding here, because SRC:11 itself scopes the test to the helpers. A-002 stays QUALIFY.

Count: HIGH 0, MEDIUM 3 (INV-001, INV-002, INV-004), LOW 6 (INV-003, INV-005 to INV-009).

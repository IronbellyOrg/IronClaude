# Invariant probe (Round 2.5), fault-finder

Scope: the emerging consensus of the Round 2 debate on the plan TASK-WF-revision5EngineM-20261216-010713. Paths are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1399/. Read-only probe; nothing was run except read-only searches.

## State variables

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: The working-tree draft is part of every task's start snapshot, so Task 5 (which runs before Task 7) can rely on `LEGACY_NET_CREATE`, and Task 6 can rely on `retire_net`, although their `Depends on:` lines leave out Tasks 7 and 1.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: plan:20 (the draft is the start snapshot), plan:83, plan:96; tests/asks/test_sentinel_pins.py:56 reads harness.LEGACY_NET_CREATE, which the draft defines at tests/paid/harness.py:66; round2-advocate-1.md:113-116 and round2-advocate-2.md:99 (A-001 QUALIFY, R1-F3 kept at Medium). This holds only while no task rewrites the draft harness before Task 7, and both advocates already say so.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: The `last_scan_at` that the tick's asks module writes is the same one that `asks net-status` and the sweep report read, so "lapsed false" means the module is relaying.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The worker gives the module empty params (src/superclaude/cli/engine/worker.py:156 `params={}`), so module.py:107 uses `run_ledger.ledger_path(None)`. That path comes from SUPERCLAUDE_RUN_LEDGER, else XDG_STATE_HOME, else HOME (src/superclaude/cli/sweep/ledger.py:414-420), read in the cron environment (docs/developer-guide/sweep-engine-runbook.md:21 records that the cron process had only HOME, LOGNAME, PATH, PWD and SHELL). `record_scan` never creates a ledger and returns False when it finds none it can read (ledger.py:514-519). relay.send keeps that result only as `summary["last_scan_recorded"]` (src/superclaude/cli/asks/relay.py:438), and the module never checks it (module.py:121-139). So a tick that cannot record the scan ends `success`, while net-status reports a lapse forever. The old automation ran in a session in the coordinator's own worktree, so the writer and the reader shared one environment; the new writer is a cron process. Task 4's test (plan:77, "a complete scan records last_scan_at in the Run ledger file") covers only an existing ledger. [INFERRED] Whether the coordinator's session sets SUPERCLAUDE_RUN_LEDGER or XDG_STATE_HOME on this host was not checked.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: The G08 `cli: asks` step runs net-status against an empty throwaway state, so its exit code is predictable.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: docs/testing/release/G08-coordination.md:45 uses `env HOME="$T/home"` without `-i`, so the runner's SUPERCLAUDE_RUN_LEDGER or XDG_STATE_HOME still reach the command (ledger.py:414-420). With neither set there is no scan, and commands.py:159-162 exits 1. round2-advocate-2.md:56 (New evidence 4) raised this, and the consensus G08 fix carries both the exit meaning and the optional `problem` key.

## Guard conditions

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: Once this branch merges, "the relay is the asks module of the tick", so removing the old Orca job with `retire-net` (which the rewritten contract tells the coordinator to do) leaves relaying intact.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The host tick runs a frozen engine build (a fixed install that does not follow the repository) in /home/coder/.aidev/engine-venv, and a person replaces it by hand (docs/developer-guide/sweep-engine-runbook.md:22 and :24, "The engine build is a frozen build of `integration` at `0d1727401`"). Until that build is replaced with one that holds this branch, the tick runs the old asks SPEC, whose trigger is `orca-automation` (HEAD src/superclaude/cli/asks/module.py:101), so the tick does not relay. If `retire-net` runs in that window, nothing relays at all. The plan says only that this branch does not install the cron line (plan:128; source.md:49), and Task 10 says cutover step 2 is "done by this branch for the ask side" (plan:155). Neither card nor the debate states the order "replace the engine build first, then remove the job". The plan names the live send check X-006 as a precondition (plan:155) but not the build swap.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: After Task 9, the longer needle "cannot be combined with --reuse-session" is gone, and banning it (the R1-F1 fix) leaves line 38 intact.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The phrase occurs only at docs/developer-guide/coordinator-standing-interface.md:38 (the `--worktree-missing` row, which is correct) and :163 (inside "The ask-net job", which Task 9 rewrites, plan:139-141). The test at tests/cli/test_coordinator_standing_interface_doc.py:124-126 asserts that the needles are present, and Task 9 replaces them. Note: the plan's ban on `--reuse-session` (plan:145) already rules out the longer string, so the consensus fix amounts to dropping "cannot be combined" from the list. It is sufficient either way.

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: Apart from the unreadable-list case (R1-F5), the draft's net-status meets the plan's rule "exits 0 only when no enabled old job is listed" (plan:33, source.md:39).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `net_status` calls `find_net`, which returns only the FIRST row with the job's name (src/superclaude/cli/asks/net.py:42-43, 105, 110). With two jobs of that name, a disabled one listed first and an enabled one second, `enabled` is False and commands.py:159-162 exits 0 while an enabled old job is listed. The plan itself expects two jobs of the name (plan:90 tests `retire_net` on "two jobs of the name"; tests/asks/test_asks.py:579-583). The retired `--migrate` path also created the new job before it removed the old one (coordinator-standing-interface.md:163). Neither the exit-code table (test_asks.py:656-665) nor the plan's rows (plan:90) has a two-job row, so nothing catches this. It is separate from R1-F5. A row with no `enabled` key is read as switched on (it fails closed), which is defensible, but it is also not pinned by any test.

## Count divergence

ID: INV-007
CATEGORY: count_divergence
ASSUMPTION: The only stale expected result in G08 is the `cli: asks` step (line 49); the `cli: engine` step's counts still hold.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: docs/testing/release/G08-coordination.md:90 says "`status` prints one line per module (`sweep`, `asks`)". The registry holds three modules (src/superclaude/cli/engine/registry.py:13-17: sweep, asks, coord_watch), and `engine status` prints one line per module (src/superclaude/cli/engine/cli.py:125-137), so the runner sees three lines. "2 leaves on 14 Dec: `status` and `tick`" still holds. The mismatch predates this branch: HEAD's registry already lists coord_watch, and the working-tree diff of registry.py is empty. But this branch also changes the asks line (trigger `engine-tick`, plus a health and a status field, cli.py:126-136). Under the consensus's own A-003 reading (an "Expected result" line is an acceptance check: round2-advocate-1.md:121, round2-advocate-2.md:101), this is the same kind of defect as the blocking G08:49 finding: a runner who follows it records FAIL against correct code. Neither card found it. Task 12's search (plan:183) would not catch it. The merged card should either list it or state that it is a pre-existing defect outside the scope.

ID: INV-008
CATEGORY: count_divergence
ASSUMPTION: The 45 s module timeout (100 + 45 + 60 + 30 = 235 s) leaves room to relay, so an ask skipped for time is retried on the next tick (the premise that grades R1-F10 as a Note).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Before any send, `process` runs the coordinator lookup: a git read with a 10 s timeout and the Orca `run-list` read, which needs 30 s left (src/superclaude/cli/coord_watch/target.py:31, 39-42, 68-76). Each send needs 30 s left (`ready`, src/superclaude/cli/asks/module.py:108, 117; ORCA_TIMEOUT_SECONDS = 30 at src/superclaude/cli/engine/orca.py:12). The module deadline is start + timeout_s (worker.py:150). So any lookup that takes more than 15 s skips every send in that tick. coord_watch gets 60 s for the same lookup plus one send (coord_watch/module.py:150). A skip sets no reason (module.py:121-128, ok=True). relay.send records `last_scan_at` before the sends (relay.py:437-438), so net-status reads healthy and the record ends `success`. If Orca is slow over and over (the runbook records sweeps of 28 to 32 s and earlier 77 to 89 s, sweep-engine-runbook.md:24), asks can sit pending past the 10-minute limit with no signal. The "next tick retries" premise (round2-advocate-1.md:19, round2-advocate-2.md:28) holds only when the slowness passes. [INFERRED] The one measured lookup took 0.18 s (runbook:24), so the risk is under load only.

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: The 235 s budget is stated the same way everywhere once Task 10 updates sweep-engine.md.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: tests/engine/test_registry_modules.py:62-66 pins 235. docs/developer-guide/sweep-engine.md:51 still says "100 + 60 + 30 = 190", which Task 10 covers (plan:153). The code comment at src/superclaude/cli/coord_watch/module.py:150, "100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick", becomes stale too, and no task names that file.

ID: INV-010
CATEGORY: count_divergence
ASSUMPTION: The asks group has 3 leaves, and net-status prints 5 keys.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: tests/asks/test_asks.py:637-638 pins exactly {relay, retire-net, net-status}, which matches G08:49 "(3 leaves on 12 Dec)". net.py:97-107 adds a sixth key, `problem`, when the list cannot be read; round2-advocate-2.md:55 raised it, and the consensus fix lists it as optional.

## Collection boundaries

ID: INV-011
CATEGORY: collection_boundaries
ASSUMPTION: The net-status cases "unreadable list" and "no scan ever" are settled.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Unreadable list: exit 0 with a recent scan (commands.py:159-162, net.py:104-107); this is R1-F5, Medium. No scan ever: exit 1, pinned at tests/asks/test_asks.py:663. The two-job case is not settled (INV-006).

ID: INV-012
CATEGORY: collection_boundaries
ASSUMPTION: With zero asks there is nothing to report, and the two status reads the contract tells the coordinator to run (`asks net-status` and `engine status`) agree.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: module.py:121-124 sets `run_mismatch` whenever no Run was found and the scan has no single Run, even with zero asks, so the module ends `degraded` every tick. A degraded attempt does not move `last_complete_scan_at` (src/superclaude/cli/engine/state.py:253-278), so after 600 s `engine status` shows asks UNHEALTHY (cli.py:72-83). relay.send has still recorded `last_scan_at` (relay.py:437-438), so `asks net-status` reads healthy. The contract has the coordinator read both (tests/skills/test_worker_contract.py:385). This matches plan:60 word for word, so it is a design consequence, not a plan deviation.

ID: INV-013
CATEGORY: collection_boundaries
ASSUMPTION: `scan_failed` reports a failed sweep hand-off (plan:60, plan:77).
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The worker does not run a module at all when one of its needs did not end success or degraded (worker.py:226-227, "this module's record stays as it was"). So when the sweep fails, the asks record does not change and `scan_failed` is never written. The reason is reachable only when the sweep succeeds without a `sweep` payload. A failing sweep still shows, through the stale health and the net-status lapse after 600 s. Task 4's test builds the context by hand (plan:74), so it passes either way.

## Interaction effects

ID: INV-014
CATEGORY: interaction_effects
ASSUMPTION: Task 8's catch-alls cover every contract sentence and test pin of the old ask-net meaning, so only the `_RESTART_RULES` tuple is unflagged (the consensus narrowing of R1-F4).
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: src/superclaude/core/WORKER-CONTRACT.md:165 says: "when `superclaude asks net-status` reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`". The RULE_PHRASES entry "net-status-reads" pins that clause word for word (tests/skills/test_worker_contract.py:389-398, phrase at :397). test_the_old_exception_and_status_pins_are_gone_and_the_receiver_rule_is_pinned requires the key "net-status-reads" to stay (test_worker_contract.py:2258-2268), so the entry must be rewritten, not deleted. Under the new rule a missing job is the healthy state (commands.py:159-162; plan:33). Task 8 names only `ask-net-reuse-session`, `ask-net-no-model-loud` and one test (plan:126), and its search terms (`ask-net`, `install-net`, `reuse-session`, `session_model`) find line 165 only through "install-net". An implementer who swaps `install-net` for `retire-net` and keeps the pinned phrase passes Task 8's whole check (plan:131-133). The contract would then tell the coordinator to report a lapse whenever the old job is absent, which is the normal state after this branch. It would also offer `retire-net` as the cure for a stale scan, which it cannot fix. Neither card, neither advocate and the consensus did not find this pin. By the agreed reading (a check that "would pass a wrong result", round2-advocate-2.md:100), it could be blocking. At the least, R1-F4 must name it, and the claim "only the tuple is unflagged" (round2-advocate-1.md:85, round2-advocate-2.md:71) is false.

ID: INV-015
CATEGORY: interaction_effects
ASSUMPTION: After the consensus G08 fix, the documents "all say the same" about net-status (plan:15).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The consensus G08 fix says: keys `engine_module`, `legacy_job`, `enabled`, `last_scan_at`, `lapsed`, plus an optional `problem`, and exit 1 for an enabled old job or a lapse or no scan. Task 10 dictates the internals doc text with the five keys and no `problem` (plan:155). Task 11 dictates the user-guide text "exits 1 when an enabled old job is listed or the last scan is older than 10 minutes" (plan:167), which leaves out the no-scan case that the code exits 1 on (commands.py:159-162, `lapsed is False` fails for None; test_asks.py:663). Task 11's own check is a search for old words only (plan:170). So once each fix is applied as written, three documents give three different statements of keys and exit codes. Fixing G08 alone does not meet the plan's goal.

ID: INV-016
CATEGORY: interaction_effects
ASSUMPTION: The stale "installed" wording sits only in the documents the cards named (G08:49, internals :39/:41/:49, cli-groups :22/:115).
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Product text that no task names: src/superclaude/cli/sweep/report.py:106-109 NO_SCAN_LINE "Safety net: no complete ask scan is recorded (it is not installed, or no run ledger exists to hold the time)." This line is printed in every /sc:sweep report that has no scan, and the coordinator reads it. docs/user-guide/orchestrator-mode.md:15 "keeps that job installed" is covered by Task 11's table row (plan:165). docs/designs/peer-coordinator-checks.md:105 quotes the old status sentence but is a design record. A search of src/, plugins/ and docs/ (master-51f0c9a1 excluded) for install-net, ask-net, net-status, reuse-session and session_model found nothing else outside the plan's files.

ID: INV-017
CATEGORY: interaction_effects
ASSUMPTION: A `_RESTART_RULES` KeyError (R1-F4) "fails loudly" only in its own file, which Task 8's check runs.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: tests/engine/test_runbook.py:28 runs `from tests.skills.test_worker_contract import _ORCA_NAME_RE, WRITE_VERB_RE`. The parametrize list at test_worker_contract.py:7165-7168 runs at import, so a KeyError there also stops collection of tests/engine/test_runbook.py, which Task 10's check (plan:159) and Task 12's check (plan:184, tests/engine) run. Tasks run in source order and Task 8 comes first, so the error is still seen first in Task 8. R1-F9 does not spread this way: `net` is imported inside the test function (test_worker_contract.py:2082). This widens R1-F4's reach but does not change its Medium grade.

ID: INV-018
CATEGORY: interaction_effects
ASSUMPTION: Editing docs/user-guide/orchestrator-mode.md (Task 11) and WORKER-CONTRACT.md (Task 8) cannot fail an unrelated guard test.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: tests/skills/test_implement_unattended.py:830-834 lists orchestrator-mode.md under `_NO_REMOVAL`, and :805-814 lists the only lines of WORKER-CONTRACT.md that may be removed. Both checks (:937-948) would fail on these tasks' removals, which Task 8's check (plan:133, tests/skills) and Task 12's check (plan:182) run. However, the `base` fixture skips them when the merge base already has src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py (:866-877), and it does: the file exists at HEAD and on origin/integration (checked with a read-only `git cat-file -e`). So the checks are inert, and this is recorded as a falsifier that was ruled out.

## Sufficiency challenges

ID: INV-019
CATEGORY: sufficiency_challenge
ASSUMPTION: The R1-F1 fix (ban the longer "cannot be combined with --reuse-session") on its own makes Task 9's check passable against correct work.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: List of occurrences: coordinator-standing-interface.md:38 (kept, and no longer banned) and :163 (rewritten by Task 9), and nothing else. Every needle of test_the_follow_ups_and_open_choices_are_stated (test_coordinator_standing_interface_doc.py:113-128) except the three about the model (:124-126) is outside the ask-net section. Of those three, Task 9's Files line names only "session_model and --reuse-session" (plan:139), but the third, "not on a tier-3, tier-4 or haiku model" (:126), is in text Task 9 removes, and Task 9's check runs this test (plan:144), so it is caught. Line 176's "no idle check before the close" (needle :118) shares a paragraph with the model sentence Task 9 removes, and the same test run protects it. No condition was found that defeats the fix.

ID: INV-020
CATEGORY: sufficiency_challenge
ASSUMPTION: The merged G08 fix (keys, the optional `problem`, the exit meaning) is enough for a release run of G08 to pass against correct work.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: (a) It is true for the `cli: asks` step (G08:34-53). (b) It is false for the document: the `cli: engine` step (G08:90) still names two module lines where three print (INV-007). (c) G08:51 names `install-net` as a command that is never run; Task 12's search (plan:183) only forces its removal and does not make the step name `retire-net`, the new command that writes to Orca (it removes jobs, commands.py:135-148), as never run here. The step only runs `--help` on each leaf (G08:42-43), so nothing is written live, which is why (c) is low risk. So "the G08 fix makes the release step pass" holds per step, not per document.

ID: INV-021
CATEGORY: sufficiency_challenge
ASSUMPTION: The R1-F2 fix is only to add tests/asks/test_asks.py to Task 2's `Files:` line.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Task 2's named command is `uv run pytest tests/asks/test_asks.py -q -k "send or relay"` (plan:48), and the two required tests are stated separately (plan:49). The new tests run under that command only if their names contain "send" or "relay". source.md:47 also makes them conditional ("if the module tests do not reach them"), while plan:49 makes them required at Task 2. The `Files:` fix is enough only if the test names match the `-k` filter. The store state "open" in plan:49 exists (src/superclaude/cli/asks/store.py:153, 83).

ID: INV-022
CATEGORY: sufficiency_challenge
ASSUMPTION: The R1-F4 fix is to edit the `_RESTART_RULES` tuple (consensus: "only `_RESTART_RULES` is unflagged").
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Editing the tuple (test_worker_contract.py:7153-7162) clears the collection KeyError, but Task 8's check can still pass a wrong contract: the "net-status-reads" phrase at :397 keeps the reversed meaning of net-status (INV-014), and :2258-2268 forbids deleting that key. The `ask-safety-net` phrases at :375, :377 and :378 ("recurring Orca automation ...", "so running it again after the job was deleted defines a new job", "Orca runs the job on its own schedule") must also be rewritten; the consensus counts them as covered by the catch-all (plan:126, 128). test_rule_check_fails_when_rule_removed (:1882-1889) and the `_check_rule` ident rule (:1428-1439) then apply to any rewritten entry: the ident "**Ask safety net (issue 980, decision 4).**" must stay on the line that carries the entry's first phrase. A correct fix names the tuple, the "net-status-reads" phrase and the ident condition.

ID: INV-023
CATEGORY: sufficiency_challenge
ASSUMPTION: The R1-F8 fix (stub `worker.run_tick` as tests/engine/test_cli.py:195 does) is enough for Task 3's tick check.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Task 3's check also says "(it also runs `sweep`, its need)" (plan:64). With `run_tick` stubbed, the CLI only passes `only="asks"` (cli.py:57), so a CLI test cannot show that sweep runs. That needs an assertion on the worker's need closure (`_with_needs`, worker.py:368-380, called from plan_tick at :343) or on the arguments the stub receives. The stub removes the live-Orca risk but does not prove the whole check.

ID: INV-024
CATEGORY: sufficiency_challenge
ASSUMPTION: The test runs named in Task 10 and Task 11 exercise the edited guide text ("the tests that read these guides", plan:159; plan:171), so R1-F7's gaps are only in the word searches.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: No Python test reads docs/developer-guide/sweep-engine.md, orchestration-cli-internals.md, docs/user-guide/cli-groups.md or orchestrator-mode.md. A search of tests/ for those names finds only tests/skills/test_worker_contract.py:2184 (docs/designs/orchestrator-mode.md, another file) and the inert guard of INV-018. tests/engine/test_runbook.py:26 reads sweep-engine-runbook.md, a different file. tests/docs/ holds no guide reader for these files. So the guide edits are checked only by the word searches (plan:158, 170) and the hand check of the 235 s figure (plan:159). This is the same kind of false premise as R1-F6(b), and it confirms that no automated check backs R1-F7.


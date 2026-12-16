<!-- Provenance: produced by /sc:adversarial (Mode A, merge of two reviewer cards) -->
<!-- Base: Variant 1 (reviewer card 1, analyzer), adversarial/variant-1-original.md -->
<!-- Merged from: Variant 2 (reviewer card 2, qa), adversarial/variant-2-original.md; debate-transcript.md; invariant-probe.md; round-probe-advocate-1.md; round-probe-advocate-2.md -->
<!-- Refactoring plan: adversarial/refactor-plan.md (12 changes) -->
<!-- Merge executor: merge-executor agent; merge date 2026-12-16 -->

# Merged reviewer card: plan TASK-WF-revision5EngineM-20261216-010713 (pre-execution review)

<!-- Source: refactor-plan.md Change 12 (card header, verdict line); counts from debate-transcript.md "Per-finding verdict tracking" -->

**Verdict: FAIL: 3 blocking, 10 Medium, 5 Note.**

Plan: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/TASK-WF-revision5EngineM-20261216-010713.md` (cited below as `plan:N`); source: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/source.md` (cited as `source.md:N`). Repository paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1399/`.

**Blocking rule (the caller's, applied to every flag):** a finding is blocking only if correcting it would change a required behaviour, an acceptance check (agreed reading: the check as written cannot pass against correct work, or would pass a wrong result) or a named decision, or it is a safety or data-loss risk. A real but non-blocking weakness is Medium; wording only is Note.

Every finding below was verified against the files by both debate advocates; the items raised by the invariant probe were verified by the fault-finder and then by both advocates in the post-probe round.

**Label note.** This is a pre-execution review, so it is a gap registry, not a deviation audit. The "where the gap starts" label on each finding only says where the defect starts: in the plan itself (plan drift), in a gap the plan copied faithfully from `source.md` (inherited from source), in a stated check that cannot pass against correct work (unpassable check), or nowhere in the plan (not a plan defect). These labels are not the four-category post-execution taxonomy.

## Findings from the two cards

<!-- Source: Base modified (Variant 1 F1), refactor-plan.md Change 1: fix re-worded per INV-005 and INV-019 (the plan's ban of `--reuse-session` already excludes the longer string) -->
### R1-F1: Task 9's check bans a phrase that correct text keeps

- **Plan task:** Task 9
- **Verdict:** confirmed
- **Blocking:** yes
- **Severity:** Blocking
- **Where the gap starts:** unpassable check
- **Claim:** Task 9's acceptance says the interface document must no longer contain "cannot be combined". But the document's `--worktree-missing` row correctly says it "cannot be combined with `--worktree-id`", and that row is not part of the ask-net change. The check cannot pass without deleting correct text.
- **Evidence:** plan:145 bans "cannot be combined"; `docs/developer-guide/coordinator-standing-interface.md:38` (the correct `--worktree-missing` row) and `:163` (the ask-net section Task 9 rewrites); `tests/cli/test_coordinator_standing_interface_doc.py:125` pins the longer string "cannot be combined with --reuse-session".
- **Fix:** Drop the bare "cannot be combined" from Task 9's check. The plan's existing ban of `--reuse-session` (plan:145) already rules out the longer string, so nothing else is needed (the probe found no other occurrence, INV-019).

<!-- Source: Variant 2 F1 merged with Base F6 part (a), refactor-plan.md Change 2: blocking grade, source.md:39 tie and plan:155 asymmetry from Variant 2; G08:49-51 locus and exit parenthetical from Variant 1; optional `problem` key and empty-HOME exit 1 from round2-advocate-2.md New evidence 4; per-step scope from INV-020 -->
### R2-F1 + R1-F6(a): merged from the overlapping findings of both cards (R2-F1 and R1-F6 part a): the release test G08 still expects the removed `installed` key and the old exit meaning

- **Plan task:** Task 12
- **Verdict:** confirmed (both cards found this gap; card 2 graded it blocking, card 1 graded it non-blocking; the debate settled on blocking)
- **Blocking:** yes
- **Severity:** Blocking
- **Where the gap starts:** inherited from source (`source.md:49` lists only the leaves for the `cli: asks` step); the plan owns the fix, because its own goal (plan:15) adds "release-testing documents" to the documents that must "all say the same", and `source.md:49` opens with "Update to the new behaviour".
- **Claim:** The `cli: asks` step of the release test G08 says, as its expected result, that `net-status` prints one JSON object with the keys `installed`, `enabled`, `last_scan_at` and `lapsed`, and that exit 1 "means no automation or a lapse". The specified `net_status` never prints `installed`, and under the new rule no old job with a recent scan is healthy (exit 0). A release runner who follows the line records FAIL against correct code. Task 12 only updates the command names, and its text search catches line 51 but not line 49. Task 10 carries the new keys into the developer guide (plan:155); Task 12 does not carry them into the release test. No test under `tests/` pins G08's keys, so only a human release run would see the stale line. The exit parenthetical alone would not fail the step ("0 or 1" still passes), but it is wrong and sits in the same sentence, so it rides in the same fix. The fix makes this step pass; it does not make the whole G08 document pass (see INV-007).
- **Evidence:** `docs/testing/release/G08-coordination.md:45` (the step runs `env HOME="$T/home" ... superclaude asks net-status`), `:49` (the expected result quoted above), `:51`; `src/superclaude/cli/asks/net.py:97-103` (keys `engine_module`, `legacy_job`, `enabled`, `last_scan_at`, `lapsed`), `:104-107` (optional `problem` when the Orca list cannot be read); `src/superclaude/cli/asks/commands.py:155`, `:159-162`; `src/superclaude/cli/sweep/ledger.py:414-420`; `source.md:22`, `:39`, `:49`; plan:15, :155, :177-179, :183; `variant-2-original.md:12` (card 2 asks for "the new meaning of its exit status").
- **Fix:** Task 12 must rewrite G08:49 to the new keys (`engine_module`, `legacy_job`, `enabled`, `last_scan_at`, `lapsed`, plus `problem` when the Orca list cannot be read) and the new exit meaning: exit 1 means an enabled old job is listed, the last complete scan is older than 10 minutes, or no complete scan is recorded (the likely result under the step's empty `HOME`). Its check must look for the new keys, not only for the old command names.

<!-- Source: Base modified (Variant 1 F4, which named WORKER-CONTRACT.md line 165), refactor-plan.md Change 5: split out as part (b) and re-graded Blocking after INV-014 and INV-022 and the post-probe round (both advocates Blocking) -->
### R1-F4(b): Task 8 does not state the new lapse meaning, so the contract's old lapse sentence passes every Task 8 check

- **Plan task:** Task 8
- **Verdict:** confirmed (re-widened after the invariant probe; the Round 2 claim that "only the `_RESTART_RULES` tuple is unflagged" was withdrawn by both advocates)
- **Blocking:** yes
- **Severity:** Blocking
- **Where the gap starts:** plan drift (plan:128 gives no lapse meaning, and the checks at plan:131-133 would pass a wrong result)
- **Claim:** The worker contract tells the coordinator to report a lapse "when `superclaude asks net-status` reports the job missing, disabled or the last scan older than 10 minutes" and then to run `install-net`. After this branch a missing old job is the normal, healthy state. A contract test pins that clause word for word, and another test forbids deleting the pin's key, so the pin must be rewritten. Task 8 reaches the sentence only through the token `install-net`, and plan:128 says "the delivery limit of 10 minutes and `superclaude asks net-status` stay", which reads as "keep the sentence". Swapping `install-net` for `retire-net` and keeping the pinned clause passes every Task 8 check. The installed rule would then report a false lapse on every coordinator start, wake and wait timeout, and offer `retire-net` as the cure for a stale scan, which it cannot fix.
- **Evidence:** `src/superclaude/core/WORKER-CONTRACT.md:165`; `tests/skills/test_worker_contract.py:389-398` (`RULE_PHRASES["net-status-reads"]`, phrase at `:397`), `:2258-2268` (the key must stay); `src/superclaude/cli/asks/commands.py:159-162` (an absent job counts as healthy); plan:33, :126, :128, :131-133; `variant-1-original.md:18` (card 1 already named line 165).
- **Fix:** Task 8 must state the new lapse (an enabled old job is listed, the last complete scan is older than 10 minutes, or no complete scan is recorded) and the response to each case (`retire-net` for a leftover job; a check of the engine tick and `engine status` for a stale or missing scan), name the `net-status-reads` phrase in its file list, and make its check pin the new meaning.

<!-- Source: Base modified (Variant 1 F2), refactor-plan.md Change 4: down from blocking to Medium (both advocates); fix widened with INV-021 -->
### R1-F2: Task 2 requires two relay tests but does not name their file

- **Plan task:** Task 2
- **Verdict:** confirmed with narrower scope (the check is passable; only Task 2's `Files:` line omits the test file)
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** plan drift (`source.md:47` names `tests/asks/test_asks.py` as the home; the plan dropped it while making the tests mandatory)
- **Claim:** Task 2's acceptance requires a test of `relay.send(..., run_id=<id>)` against a two-Run scan and one of `ready=lambda: False`. No test in `tests/asks` uses either keyword yet, and Task 2's `Files:` line does not list the test file. Task 2's named test command also filters with `-k "send or relay"`, so the new tests run under it only if their names match.
- **Evidence:** plan:43 (`Files:` line), :48 (`-k "send or relay"`), :49 (the two required tests); `source.md:47`; `tests/asks` has no `relay.send(` with `run_id=` or `ready=`.
- **Fix:** Add `tests/asks/test_asks.py` to Task 2's `Files:` line and name the two tests so the `-k "send or relay"` filter of plan:48 selects them.

<!-- Source: Base original (Variant 1 F3); evidence copied from round2-advocate-1.md and round2-advocate-2.md final tables -->
### R1-F3: Tasks 5 and 6 leave out dependencies they need

- **Plan task:** Tasks 5 and 6
- **Verdict:** confirmed
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** plan drift (the plan's own `Depends on:` lines)
- **Claim:** Task 5 needs Task 7's `LEGACY_NET_CREATE`, and Task 6 needs Task 1 (`net.retire_net`, `retire_net_command`) and Task 7, but Task 6 depends only on Task 3. The checks pass only because the draft is already in the tree and `/sc:implement` ignores `depends-on` and runs tasks in source order; order masks the gap, it does not remove it.
- **Evidence:** plan:83, :96; `tests/asks/test_sentinel_pins.py:56` reads `harness.LEGACY_NET_CREATE` (defined at `tests/paid/harness.py:66`, Task 7); `tests/engine/test_callsite_inventory.py:338-339`, `:349` (Task 1 names); `src/superclaude/skills/sc-implement-protocol/SKILL.md:100` (ignores `depends-on`; installed copy line 97), `:118` (runs in source order).
- **Fix:** Add Task 7 to Task 5's `Depends on:` line, and Tasks 1 and 7 to Task 6's.

<!-- Source: Base modified (Variant 1 F4), refactor-plan.md Change 5: split as part (a), Medium; widened with INV-017 and INV-022 (ask-safety-net phrases, ident rule) -->
### R1-F4(a): Task 8 does not name the `_RESTART_RULES` tuple, the `ask-safety-net` phrases or the ident rule

- **Plan task:** Task 8
- **Verdict:** confirmed (scope re-widened after the invariant probe)
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** plan drift (`source.md:48` tells the work to find old-wording tests by a search that would hit the tuple; plan:126 replaced that search over tests with two named entries plus a catch-all)
- **Claim:** The tuple `_RESTART_RULES` indexes `ask-net-reuse-session` and `ask-net-no-model-loud`, so deleting those `RULE_PHRASES` entries without editing the tuple raises `KeyError` while pytest collects the file. Because `tests/engine/test_runbook.py` imports from that file, the error also stops its collection. The `ask-safety-net` phrases pin the old wording ("recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes", "so running it again after the job was deleted defines a new job", "Orca runs the job on its own schedule"), and any rewritten entry must keep the ident `**Ask safety net (issue 980, decision 4).**` on the line that carries its first phrase. All of these fail loudly under Task 8's own test run, which is why this part is Medium and not blocking.
- **Evidence:** `tests/skills/test_worker_contract.py:7153-7162` (the tuple), `:7160-7161`, `:7167` (indexed at collection); `:372-387`, `:375`, `:377`, `:378` (`ask-safety-net` phrases); `:1428-1439` (ident rule of `_check_rule`), `:1882-1889`; `tests/engine/test_runbook.py:28` (imports from the contract test); `source.md:48`; plan:126, :128, :131.
- **Fix:** Name in Task 8 the `_RESTART_RULES` tuple, the three `ask-safety-net` phrases and the ident condition, so the executor edits them together.

<!-- Source: Base modified (Variant 1 F5), refactor-plan.md Change 8: narrowed (the draft follows plan and source; the unreadable-list case is unpinned, inherited from source.md:39); INV-006 placed beside it as its own entry -->
### R1-F5: the `net-status` exit rule does not settle an unreadable Orca list

- **Plan task:** Tasks 1 and 5
- **Verdict:** confirmed with narrower scope (the draft follows the plan and the source; the unreadable-list case is unpinned)
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** inherited from source (`source.md:39`, "exits 0 only when no enabled old job is listed", is met by a list that cannot be read)
- **Claim:** When the Orca list cannot be read, the draft leaves `legacy_job` null and sets a `problem`; with a recent scan it then exits 0, so an unseen leftover paid job reads healthy. Task 5's table of exit cases has no row for this case. See INV-006 for a second, separate case in the same function.
- **Evidence:** `src/superclaude/cli/asks/net.py:104-110`; `src/superclaude/cli/asks/commands.py:143` (calls a leftover job a paid session every 5 minutes), `:159-162` (`healthy = (legacy_job != "present" or enabled is False) and lapsed is False`); plan:33, :90.
- **Fix:** Decide the exit code for an unreadable list in Task 1 and add an unreadable-list row to the exit-code rows of plan:90.

<!-- Source: Base modified (Variant 1 F7), refactor-plan.md Change 9: widened with INV-016 (sweep/report.py) and INV-024 (no test reads the edited guides) -->
### R1-F7: stale text outside the sections Tasks 10 and 11 name

- **Plan task:** Tasks 10 and 11
- **Verdict:** confirmed
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** inherited from source (`source.md:49` names only the internals section near lines 63-68 and the cli-groups rows near 120-123)
- **Claim:** Stale statements sit outside the sections the tasks name: the internals guide still says it "installs a timer that keeps doing that", gives the send argv without `--from ask-relay`, and calls `--check` "the precheck of the timer"; the user guide still says "keep the ask safety net installed" and "keeps the recurring job that does the relaying in place". One product string has the same problem: the sweep report's no-scan line says "it is not installed". The acceptance searches would not catch them. Plan:159 calls the named test runs "the tests that read these guides", but no test reads the four edited guides, so only the word searches back these tasks (a false premise of the same kind as R1-F6(b)).
- **Evidence:** `docs/developer-guide/orchestration-cli-internals.md:39`, `:41`, `:49`; `docs/user-guide/cli-groups.md:22`, `:115`; `src/superclaude/cli/sweep/report.py:106-109` (`NO_SCAN_LINE`); plan:15, :153, :158, :159, :165, :170; a search of `tests/` for the four guide names finds no reader of them (invariant probe INV-024).
- **Fix:** Extend Tasks 10 and 11 to those lines and to `sweep/report.py:106-109` (edits under `src/superclaude/` are allowed by plan:21), and add those stale phrases to the tasks' acceptance searches, since no test reads the guides.

<!-- Source: Base modified (Variant 1 F8), refactor-plan.md Change 10: widened with INV-023 -->
### R1-F8: Task 3's tick check needs a stub and an assertion it does not ask for

- **Plan task:** Task 3
- **Verdict:** confirmed
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** plan drift (plan:64 adds the tick check with no stub condition, while plan:22 forbids a live Orca call)
- **Claim:** The check that `engine tick --module asks` is no longer a usage error needs a test, and a tick that gets past the usage check starts a real worker, which would run a real sweep against Orca. The check does not say `worker.run_tick` must be stubbed. The stub removes the live-Orca risk but cannot show the check's clause "(it also runs `sweep`, its need)", because with `run_tick` stubbed the CLI only passes `only="asks"`.
- **Evidence:** plan:22, :64; `src/superclaude/cli/engine/worker.py:562-579` (`subprocess.Popen`), `:343`, `:368-380` (`plan_tick`, `_with_needs`); `src/superclaude/cli/engine/cli.py:57`; `tests/engine/test_cli.py:189-201`, `:195` (the existing stub of `worker.run_tick`).
- **Fix:** Require the test to stub `worker.run_tick` as `tests/engine/test_cli.py:195` does, and to prove "it also runs `sweep`" with an assertion on the need closure or on the arguments the stub receives.

<!-- Source: Base modified (Variant 1 F9), refactor-plan.md Change 6: up from minor to Medium (both advocates, Round 2) -->
### R1-F9: a contract test fails under Task 1's own dependents check until Task 8

- **Plan task:** Task 1 (the test is rewritten in Task 8)
- **Verdict:** confirmed
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** plan drift (plan:36 has the "passes once Task N has updated them" clause; plan:39 lacks it)
- **Claim:** The contract test at `test_worker_contract.py:2080-2091` reads `net.NET_NAME` and `net.STALE_AFTER_S`, so it falls under Task 1's acceptance "the callers of `net.STALE_AFTER_S` and `net.NET_NAME` still import and run". It also reads `net.TRIGGER` and `net.PRECHECK`, which Task 1 removes, so it fails with `AttributeError` from Task 1 until Task 8 rewrites it. A per-task reviewer collecting dependents by search and grading each line met or unmet can mark plan:39 unmet. It is passable (move the one rewrite forward, or add an interim clause) and certifies nothing wrong.
- **Evidence:** `tests/skills/test_worker_contract.py:2085-2090` (reads `net.NET_NAME`, `net.TRIGGER`, `net.PRECHECK`, `net.STALE_AFTER_S`); plan:36, :39; `src/superclaude/skills/sc-implement-protocol/SKILL.md:148` (dependents step), `:150` (met or unmet), `:154` (installed copy lines 145 and 147 for the first two).
- **Fix:** Add to plan:39 the clause "this test passes once Task 8 has updated it", or move Task 8's rewrite of this one test into Task 1.

<!-- Source: Base modified (Variant 1 F6 part b), refactor-plan.md Change 3: split from part (a) and kept as a separate Note (both advocates, Round 2) -->
### R1-F6(b): Task 12 rests on two false references (G11 and a catalogue `cli: asks` step)

- **Plan task:** Task 12
- **Verdict:** confirmed
- **Blocking:** no
- **Severity:** Note
- **Where the gap starts:** inherited from source (`source.md:49` lists G11 and the catalogue for "the `cli: asks` step"); wording only
- **Claim:** Task 12 says "G11 names the same leaves" and points at "the `cli: asks` step" of the catalogue. G11 has no text for `asks`, `install-net`, `net-status` or `retire-net`, and the catalogue's only `asks` text is a coverage key and a path glob. Correcting these references changes no acceptance check: Task 12's search already passes on both files. The worst outcome is a wasted search, or an executor adding leaf names to G11 because plan:179 reads like an order.
- **Evidence:** plan:177-179, :183; `docs/testing/release/G11-code-quality-audit.md` (0 matches for `asks`, `install-net`, `net-status`, `retire-net`); `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:12` (coverage key `cli:asks` and a path glob).
- **Fix:** Correct the two references in Task 12 (plan:177-179) so they match the files: G11 needs no asks edit, and the catalogue holds only the coverage-key row.

<!-- Source: Base modified (Variant 1 F10), refactor-plan.md Change 7: verdict to "rejected as a plan defect", Note; owner note widened with INV-008; post-probe split recorded -->
### R1-F10: an ask skipped for lack of time ends the module `success` with no reason

- **Plan task:** Task 3 (reason list at plan:60)
- **Verdict:** rejected as a plan defect (true of the code, but it is the spec's named design)
- **Blocking:** no
- **Severity:** Note
- **Where the gap starts:** not a plan defect
- **Claim:** A skipped ask leaves `reason` empty, so the module ends `success` with the ask pending; the plan's reason list has no token for it. This matches `source.md:34` ("an ask skipped for time stays pending") and named decision 3 (`source.md:36`), so the plan cannot add a token on its own; the skip still shows in the payload's `skipped` count. Note for the owner, widened by the invariant probe (INV-008): the lookup needs 30 s left before its git read and before `run-list`, and each send needs 30 s left inside the 45 s budget, so a lookup slower than about 15 s skips every send in that tick while `last_scan_at` is already recorded. "The next tick retries" holds only while Orca slowness passes; repeated slow lookups could hold asks past the 10-minute limit with no signal. The one measured lookup took 0.18 s, so no case is shown.
- **Post-probe split (unresolved):** Advocate 1 raised R1-F10 to Medium ("confirmed with narrower scope: a design risk the plan inherits; the remedy is the owner's call"); Advocate 2 kept it a Note ("rejected as a plan defect", because the 45 s timeout and the reason set are named decisions). There is no majority, so this card keeps the last converged grade, Note.
- **Evidence:** `src/superclaude/cli/asks/module.py:108`, `:117`, `:121-139` (a skip sets no reason, `ok=True`); `src/superclaude/cli/coord_watch/target.py:31`, `:39-42`, `:68-76`; `src/superclaude/cli/asks/relay.py:437-438`; `source.md:34`, `:36`; plan:60; `docs/developer-guide/sweep-engine-runbook.md:23` (lookup measured at 0.18 s).
- **Fix:** No plan change. Owner follow-up: decide whether a `skipped` count above 0 should map to `degraded`, which needs a change to decision 3.

<!-- Source: Base modified (Variant 1 F11), refactor-plan.md Change 7: verdict to "rejected as a plan defect", Note; follow-up for the PR -->
### R1-F11: no CHANGELOG entry for the removed `asks install-net`

- **Plan task:** none (outside the plan's edit scope)
- **Verdict:** rejected as a plan defect (the fact is true; the source's edit scope forbids the change)
- **Blocking:** no
- **Severity:** Note
- **Where the gap starts:** not a plan defect
- **Claim:** `CHANGELOG.md` has an empty `[Unreleased]` section, and the branch removes `asks install-net`, listed in the 6.4.0 entry. No task adds an entry, but `source.md:27` limits edits to `src/superclaude/`, `tests/` and the named documents, and plan:21 repeats the rule, so a plan that added the entry would break its own source.
- **Evidence:** `CHANGELOG.md:5` (empty `[Unreleased]`), `:65` (`asks install-net`); `source.md:27`; plan:21.
- **Fix:** No plan change. Follow-up for whoever opens the PR: add an `[Unreleased]` entry for the removal.

## Findings raised by the invariant probe (in neither card)

Raised by the fault-finder in Round 2.5 (`adversarial/invariant-probe.md`, `adversarial/invariant-probe-raw.md`) and graded by both advocates in the post-probe round. Grades are the agreed post-probe grades.

<!-- Source: invariant probe INV-006, refactor-plan.md Change 8 (placed beside R1-F5 as its own entry) -->
### INV-006: `net-status` reads only the first old job of the name

- **Plan task:** Tasks 1 and 5
- **Verdict:** confirmed
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** plan drift in the draft code (the draft breaks a rule that the plan and the source state correctly); unlike R1-F5, not inherited from the source
- **Claim:** `find_net` returns the first row with the job's name, and `net_status` reads `enabled` from that row only. With a disabled job listed before an enabled one, `enabled` is False and `net-status` exits 0 while an enabled old job is listed. That breaks plan:33 ("exits 0 only when no enabled old job is listed"). The plan itself expects two jobs of the name (it tests `retire_net` on them), but the `net-status` exit rows have no two-job row, so nothing catches it.
- **Evidence:** `src/superclaude/cli/asks/net.py:42-43` (`next(...)`), `:105`, `:110`; `src/superclaude/cli/asks/commands.py:159-162`; plan:33, :90; `source.md:39`; `tests/asks/test_asks.py:579-583` (two jobs, disabled first, retire only), `:656-665` (no two-job status row).
- **Fix:** Compute `enabled` over every listed job of the name (any enabled job counts), and add to plan:90 the row "a disabled and an enabled job of the name: 1".

<!-- Source: invariant probe INV-015, refactor-plan.md Change 11 -->
### INV-015: the documents give different statements of the `net-status` keys and exit rule

- **Plan task:** Tasks 10, 11 and 12
- **Verdict:** confirmed with narrower scope (the statements are incomplete, not contradictory)
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** plan drift (the plan's goal at plan:15, "all say the same", is not carried into the dictated texts)
- **Claim:** Once the R2-F1 + R1-F6(a) fix is applied, G08 lists five keys plus the optional `problem` and gives exit 1 for an enabled old job, a lapse or no scan. Task 10 dictates the five keys and "its exit rule" with no wording and no `problem`. Task 11 dictates "exits 1 when an enabled old job is listed or the last scan is older than 10 minutes", which leaves out the no-scan case the code exits 1 on. No check catches this: Tasks 10 and 11 check only by word searches, and no test reads the guides.
- **Evidence:** plan:15, :155, :158, :167, :170; `src/superclaude/cli/asks/commands.py:159-162` (`lapsed is False` fails for None); `src/superclaude/cli/asks/net.py:104-107` (`problem`), `:111-113`; `tests/asks/test_asks.py:663` (no scan ever exits 1).
- **Fix:** Write one statement of the keys and exit rule once (in the R2-F1 + R1-F6(a) fix) and have Tasks 8, 10 and 11 copy it: keys `engine_module`, `legacy_job`, `enabled`, `last_scan_at`, `lapsed`, plus `problem` when the Orca list cannot be read; exit 1 when an enabled old job is listed, the last complete scan is older than 10 minutes, or none is recorded; and whatever R1-F5 settles for an unreadable list.

<!-- Source: invariant probe INV-004, refactor-plan.md Change 11 -->
### INV-004: no order between removing the old job and replacing the frozen engine build

- **Plan task:** Tasks 8 and 10
- **Verdict:** confirmed with narrower scope (the window is real; the result is a visible lapse with asks held pending, not loss)
- **Blocking:** no
- **Severity:** Medium
- **Where the gap starts:** plan drift (plan:128 and plan:155 state no order)
- **Claim:** The host tick runs a frozen engine build that a person replaces by hand. At that build the asks spec has trigger `orca-automation`, so the tick does not relay asks. If the rewritten contract is installed and someone runs `retire-net` before the build is replaced, nothing relays. Plan:155 calls cutover step 2 "done by this branch for the ask side" and names the live send check X-006 as a precondition, but not the build swap. The gap shows within 10 minutes as a lapse (provided R1-F4(b) is fixed), and asks stay pending and are relayed later.
- **Evidence:** `docs/developer-guide/sweep-engine-runbook.md:22-23` (frozen build of `integration` at `0d1727401` in `/home/coder/.aidev/engine-venv`, replaced by hand); `git show 0d1727401:src/superclaude/cli/asks/module.py` line 101 (`trigger="orca-automation"`); plan:128, :155; `source.md:49`.
- **Fix:** Add one sentence to Task 8's contract text and Task 10's cutover step 2: remove the old job only after the engine build that holds this branch is installed and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan.

<!-- Source: invariant probe INV-007, refactor-plan.md Change 11 (Note, pre-existing) -->
### INV-007: G08's `cli: engine` step expects two module lines where three print (pre-existing)

- **Plan task:** Task 12 (optional fold-in; otherwise a follow-up)
- **Verdict:** confirmed; pre-existing (the line and the third module both predate this branch)
- **Blocking:** no
- **Severity:** Note
- **Where the gap starts:** not a plan defect (pre-existing release-document defect outside the plan's scope)
- **Claim:** G08 says `engine status` "prints one line per module (`sweep`, `asks`)", but the registry holds three modules and `engine status` prints one line per module, so a strict runner sees three lines. This branch neither causes nor changes the mismatch, so correcting it changes no check the plan owns. It is why the R2-F1 + R1-F6(a) fix makes the `cli: asks` step pass but not the whole G08 document (INV-020).
- **Evidence:** `docs/testing/release/G08-coordination.md:90` (blame `69c712054`, 2026-12-14, untouched by the working-tree diff); `src/superclaude/cli/engine/registry.py:13-17` (`sweep`, `asks`, `coord_watch`; already at HEAD); `src/superclaude/cli/engine/cli.py:125-137`; plan:177-179; `source.md:49`.
- **Fix:** Either fold one line into Task 12 ("one line per module: `sweep`, `asks`, `coord_watch`") or log a follow-up.

<!-- Source: invariant probe INV-002, refactor-plan.md Change 11 (Note, deployment) -->
### INV-002: the cron writer and the coordinator reader of `last_scan_at` may resolve different ledgers

- **Plan task:** none directly (deployment note; nearest is Task 4's scan-recording test, plan:77)
- **Verdict:** confirmed with narrower scope (the failure is visible, not silent)
- **Blocking:** no
- **Severity:** Note
- **Where the gap starts:** not a plan defect (deployment)
- **Claim:** The tick gives the module empty params, so the module resolves the Run ledger from `SUPERCLAUDE_RUN_LEDGER`, else `XDG_STATE_HOME`, else `HOME`, in the cron environment. `record_scan` never creates a ledger and returns False when none exists, and the module never checks that result. If the coordinator's session sets one of those variables and cron does not, `net-status` reports a permanent lapse. On this host the cron ledger already uses the same `HOME`-based path, and whether the coordinator's session sets either variable is not checked [INFERRED]. A mismatch is a false alarm, not a silence. Checking the result in the module would need a new reason token, which is decision 3.
- **Evidence:** `src/superclaude/cli/engine/worker.py:156` (`params={}`); `src/superclaude/cli/asks/module.py:107`; `src/superclaude/cli/sweep/ledger.py:414-420`, `:514-519`; `src/superclaude/cli/asks/relay.py:438` (`last_scan_recorded` kept, never checked); `docs/developer-guide/sweep-engine-runbook.md:21-23`, `:26`.
- **Fix:** No plan change. Deployment check: confirm the coordinator's session and the cron tick resolve the same Run ledger.

## What the cards got right that the merge keeps

<!-- Source: Base original (Variant 1 "What matches" paragraph) -->
**What matches (card 1).** The draft agrees with the plan on the `net.py` surface, the `ASK_CONTROL` templates and id pattern, `ASK_FROM`, `ASK_SEND`, `ASK_ROOT_GIT`, the `relay.send` signature (`run_id`, `ready`), the `AsksRelayModule` stages, reason tokens and `SPEC`, the registry rules (100 + 45 + 60 + 30 = 235 of 240) and the `engine/cli.py` handling of `--module`. Neither advocate disputed this list.

<!-- Source: Variant 2 Adherence summary (locus), as corrected in round2-advocate-2.md New evidence 5 and refactor-plan.md "Changes NOT Being Made" S-001 / S-003; extended to R1-F4(b) by the post-probe round -->
**Where the blocking defects sit (agreed locus).** Every blocking defect sits in text group D of `source.md:49` (the worker contract and its test, the interface document and its test, the guides and the release-testing documents): R1-F1 in Task 9, R2-F1 + R1-F6(a) in Task 12, and R1-F4(b) in Task 8. Groups A, B and C (source code, module tests, replacement tests) carry Medium findings only, and group E (final checks, `source.md:50`) carries none: Task 12's acceptance (plan:182-184) names the test folders, ruff, `make lint-architecture` and `make verify-sync`. Card 2's "4 of 5 work groups fully adherent" count is not kept; its own advocate withdrew it.

## Summary table

<!-- Source: refactor-plan.md Change 12 (closing table); grades from debate-transcript.md "Per-finding verdict tracking" -->

| id | blocking (yes/no) | severity | one-line claim | plan task |
|---|---|---|---|---|
| R1-F1 | yes | Blocking | Task 9's check bans "cannot be combined", which the correct `--worktree-missing` row keeps | Task 9 |
| R2-F1 + R1-F6(a) | yes | Blocking | G08:49 still expects the removed `installed` key and the old exit meaning; Task 12 does not update it | Task 12 |
| R1-F4(b) | yes | Blocking | Task 8 states no new lapse meaning, so the contract's pinned old lapse sentence passes every Task 8 check | Task 8 |
| R1-F2 | no | Medium | Task 2 requires two relay tests but its `Files:` line omits `tests/asks/test_asks.py`, and the `-k` filter must select them | Task 2 |
| R1-F3 | no | Medium | Task 5 lacks a dependency on Task 7, and Task 6 on Tasks 1 and 7 | Tasks 5, 6 |
| R1-F4(a) | no | Medium | Task 8 does not name the `_RESTART_RULES` tuple, the `ask-safety-net` phrases or the ident rule | Task 8 |
| R1-F5 | no | Medium | An unreadable Orca list with a recent scan exits 0, and no exit row pins the case | Tasks 1, 5 |
| R1-F7 | no | Medium | Stale guide lines and one report string sit outside the named sections, and no test reads the guides | Tasks 10, 11 |
| R1-F8 | no | Medium | Task 3's tick check needs a `run_tick` stub and an assertion that sweep runs | Task 3 |
| R1-F9 | no | Medium | A contract test reading removed names fails under Task 1's own dependents check until Task 8 | Task 1 (Task 8) |
| R1-F6(b) | no | Note | Task 12 refers to G11 asks text and a catalogue `cli: asks` step that do not exist | Task 12 |
| R1-F10 | no | Note | A time-skipped ask ends `success` with no reason; named design, owner note (post-probe split: Advocate 1 Medium, Advocate 2 Note) | Task 3 |
| R1-F11 | no | Note | No CHANGELOG entry for the removed `asks install-net`; outside the edit scope, follow-up for the PR | none |
| INV-006 | no | Medium | `net-status` reads only the first old job of the name, so a disabled-then-enabled pair exits 0 | Tasks 1, 5 |
| INV-015 | no | Medium | G08, Task 10 and Task 11 give different statements of the `net-status` keys and exit rule | Tasks 10, 11, 12 |
| INV-004 | no | Medium | No order between `retire-net` and replacing the frozen engine build, so relaying can stop | Tasks 8, 10 |
| INV-007 | no | Note | G08:90 expects two module lines where three print; pre-existing | Task 12 (optional) |
| INV-002 | no | Note | The cron writer and the coordinator reader of `last_scan_at` may resolve different ledgers | none (deployment) |

Totals: 3 Blocking (R1-F1; R2-F1 + R1-F6(a); R1-F4(b)), 10 Medium (R1-F2, R1-F3, R1-F4(a), R1-F5, R1-F7, R1-F8, R1-F9, INV-006, INV-015, INV-004), 5 Note (R1-F6(b), R1-F10, R1-F11, INV-007, INV-002).

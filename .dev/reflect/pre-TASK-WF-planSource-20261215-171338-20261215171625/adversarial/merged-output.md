<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer 1, analyzer persona, sonnet class) -->
<!-- Merge date: 2026-12-15T17:40:56Z -->

# Unified reviewer card: pre-execution review of the plan for issue 1399

<!-- Source: Variant 1 header and layout, kept as base (Change 1); counts line (Change 9) -->

Plan reviewed: `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md`. Spec reviewed: `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md`.

Finding counts: blocking 2, medium 7, note 6, label_high 0.

Plan line numbers below are the real line numbers of the plan file, read again for this merge. Severity scheme: MAJOR with blocking true for B1 and B2, MAJOR with blocking false for M1 to M7, MINOR for N1 to N6. Reviewer 2's label CRITICAL is lowered to MAJOR because it is above the spec's own grade of Medium for the same failure (source.md:349).

## What the merged card checked

<!-- Source: Variant 1 "What the reviewer checked" (base) with Variant 2 "Sources" and "Notes" folded in; disclosure rewritten per Change 1 -->

This card merges two reviewer cards. Reviewer 1 (analyzer, sonnet class) is the base. Reviewer 2 (qa, haiku pin) is merged in where the debate kept its points. Reviewer 2 reported itself as GPT-5.5 against the pinned claude-haiku-5-5 (see N6).

Checked by reviewer 1 (read, then compared with the plan's citations): the full spec (`source.md`); `src/superclaude/cli/asks/net.py`; `tests/asks/test_sentinel_pins.py`; `tests/engine/test_callsite_inventory.py` (:484-502, :62-73); `tests/engine/test_allowlist_isolation.py`; `tests/paid/harness.py` (:561-628); `tests/engine/callsites.py` (`shape_ok`, :183-197); `src/superclaude/core/WORKER-CONTRACT.md` (:150-161); `tests/skills/test_worker_contract.py` (:2010); `src/superclaude/cli/install_commands.py` (:163); a search for `bind_run`, `discover_project_run`, `private_umask` and `orca_runner`.

Citations that held (reviewer 1): `net.py` :31 :44 :52; `state.py` :33 :65; `main.py` :593-595; `test_asks.py` pins :563-566 :573 :596; `test_routing_refresh.py` set at :37 and assertion at :662; `test_worker_contract.py` :25 :1514 :1812 :2010; `WORKER-CONTRACT.md` ask-net bullets :154-159 and Run rule :97; the G11 "five commands" line and the `#### cmd: explain` heading at line 41.

Checked by reviewer 2: the brief, the plan, the spec and the coverage matrix (`.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/artifacts/coverage-matrix.json`); all 16 task bodies. It found no checkbox or numbered task lines (REQ ids appear only on Covers lines inside task bodies). Its notes that stand: the no-Coder-edit prohibition is carried by the plan constraints; the spec allows dropping the simulated scheduled-run test and the plan does so. It ran no command and no test and checked no live Orca state.

Checked again by the merge, to confirm the lines the findings cite: plan lines 26-135 and 145-260; `source.md` lines 72, 85, 183 and 347-350; `net.py` 25-100; `tests/asks/test_asks.py` 540-600; `tests/engine/callsites.py` 183-200; `tests/engine/test_callsite_inventory.py` 60-75, 112-120 and 484-503; `tests/engine/test_allowlist_asks.py` 104-125; `tests/asks/test_sentinel_pins.py` 90-102; `tests/paid/harness.py` 580-587 and 616-619; `src/superclaude/cli/sweep/probes.py:482`; `src/superclaude/cli/asks/relay.py:244`; `src/superclaude/cli/asks/policy.py` 18-31; `src/superclaude/cli/asks/commands.py` 135-162; `src/superclaude/core/WORKER-CONTRACT.md` 152-160; `src/superclaude/skills/sc-implement-protocol/SKILL.md:100`. The merge ran no test and no command that changes anything.

Not checked, kept as [INFERRED] or [UNVERIFIED]:

- [INFERRED] from the brief's hunks only, never read by reviewer 1: `tests/cli/test_cli_registration.py` :34 and the count 20; the `catalogue.md` line-15 paths cell; `ledger.py:75`; `orca_worktree.py:718`; `ccsession` :791 and :824.
- [UNVERIFIED] the real reply shape of `orca automations list` (whether it carries `reuseSession` and `enabled`, and whether `reuseSession` is omitted when false); whether Orca allows two jobs with one name; the argv shape of `orca automations remove`; whether `orca automations create` has an option that creates a job switched off. Reviewer 2 searched `.dev` for an automation-help capture, found none, and did not claim the option is missing. These facts are named in B1, B2 and M1 as conditions, not decided.
- [UNVERIFIED] reviewer 2's coverage-matrix claim (N4): the matrix was not re-read by the merge. Reviewer 2's count "44 of 48 adherent" is not used (its advocate dropped it).
- The plan has no checkbox or numbered lines, so no gate-rule violation was found by either reviewer.

## Blocking findings

### B1. Task 12 removes the old job before the new one exists, and a failed recovery can bring the job back switched on

<!-- Source: Variant 1 F2 + Variant 2 F1 (Change 2); repair conditions from Variant 2 F1 failure details, INV-003, INV-009 (Change 3) -->

Claim. Task 12 recreates the job by remove, then create, and accepts that a failed create leaves no job. The spec's repair F4 says the recreate "must not lose the job when the create step fails: create or verify the new job before the old one is removed, or stop with the old job intact" (`.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:349`). The plan does neither.

Evidence.

- Plan line 196 ends "The recreate is not atomic: when the create step fails after the removal, the command reports `failed` with the exact create argv to run by hand, and the next `install-net` run defines the job again". Plan line 203 makes that an acceptance check: "A failed create after a successful removal gives `failed` with the create argv, and a following `install_net` call creates the job".
- `src/superclaude/cli/asks/net.py:87-89` returns `exists` on any listed job; when none is listed, `net.py:89` builds the argv with `create_args(workspace)`, whose argument list ends with `--enabled` (`net.py:52`). Task 11 keeps that default (plan lines 180 and 186).
- The spec says the job "is `enabled: false` here today; it stays as it is, and the migration never switches a job on" (`source.md:183`).

Consequence. After a failed migration no job exists. The next `install-net` run creates one through the default argv, which carries `--enabled`, so a job that was switched off comes back switched on. The printed create argv does not preserve the deleted job or its `enabled` value. If this is corrected, the plan line 196 sentence and the acceptance check at plan line 203 change: the migration either keeps the old job until the new one exists or stops with the old job intact.

Repair conditions (from the invariant probe; they constrain the repair and decide nothing):

- The old job's id is captured before any create. `find_net` returns the first listed row with the name (`net.py:73-74`) and `install_net` returns `exists` on any match (`net.py:87-88`). With create-first, two rows share the name, so a later `install_net` may see the old row first, report `needs-migration` again, and a second `--migrate` adds a third job. The repair is not idempotent unless the old id is held. The paid harness removes by id (`tests/paid/harness.py:618`, id taken from the create reply at :583-586); removal by name would delete both jobs.
- Plan line 194 reads the field names `reuseSession` and `enabled` only, never the row `id`. A listed row with no `id` has no stated guard (compare the missing-`enabled` rule at plan line 202).
- Which of the three options of `source.md:349` is viable (create first, verify first, stop with the old job intact) depends on facts the plan marks unread: whether Orca allows two jobs with one name and what the remove argv is (plan line 194: "First read `orca automations --help`"). The repair must name the choice or gate it on that read. This card does not decide it.
- If the old `enabled` value is not kept by the order of steps, the failure report or the recovery path must carry it, so that a recovery never switches a job on (`source.md:183`).

### B2. Task 12 returns `exists` for a job listed without `reuseSession`; the spec says it counts as not reused

<!-- Source: Variant 1 F1 + Variant 2 F2 (Change 2); repair conditions from INV-001, INV-002, INV-007 (Change 4) -->

Claim. Task 12 says "A listed row without the key is not treated as false: unknown is not false, it returns `exists` exactly as today" and keeps the `exists` dict unchanged (plan line 194). Its acceptance check requires `exists` "for a row with no `reuseSession` key" (plan line 201). The spec's repair F2 says "a missing `reuseSession` counts as not reused" and that the whole-dict `exists` assertions in `tests/asks/test_asks.py` "must be updated for the new key" (`.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:347`).

Evidence. Plan lines 194 and 201 against `source.md:347`. The same plan paragraph says `install_net` should "report the existing job's `reuseSession` value", but the `exists` reply never carries it.

Consequence. If real Orca omits `reuseSession` when it is false [UNVERIFIED], an old fresh-session job never reaches `needs-migration`, so the migration the task exists for never offers itself. If this is corrected, plan line 194 (the rule and the whole-reply guard), plan line 201 (the acceptance check) and plan line 204 change, and so does an existing test.

Repair conditions (from the invariant probe; they constrain the repair and decide nothing):

- The existing test `test_a_disabled_job_is_reported_not_switched_on` (`tests/asks/test_asks.py:594-597`) builds a row `{"name": net.NET_NAME, "enabled": False}` with no `reuseSession` key and asserts `{"status": "exists", "enabled": False}`. Plan line 204 requires it to "still pass". Under the spec's rule that row is `needs-migration`, so plan line 204 and that test must be rewritten. The same holds for the whole-dict assertion at `tests/asks/test_asks.py:563-566` once the fake stores the new key; the fake's create path stores only `name` and `enabled` (`tests/asks/test_asks.py:552`).
- Plan line 194 has a second guard: "if the real reply carries no `reuseSession` field at all ... `install_net` keeps returning `exists` and the command output says so". The repaired rule must say how a field absent from every row is told apart from a field absent from one row. Otherwise, if Orca never lists the field, every job, including one just recreated by `--migrate`, is `needs-migration` and the migration repeats on each run; the plan's acceptance (lines 202-203) passes only because the fake stores the key.
- Non-boolean values must be named: a row may carry `reuseSession: null`, a string, or `enabled: null`. `net.py:88` already copies `existing.get("enabled")` unchanged. "Missing counts as not reused", "explicitly false" (plan line 194) and "unknown is not false" disagree on `null` unless the rule says which value counts.

## Medium findings

### M1. Task 11 gives no outcome when `orca automations create` has no create-disabled option

<!-- Source: Variant 1 F4 (C-004) (Change 6) -->

Claim. Plan line 180 says to read `orca automations create --help` once to find the option that creates a job switched off, to "use exactly that; do not invent one", and gives no outcome when no such option exists. Its acceptance (plan line 186) requires `create_args("path:/x", enabled=False)` to carry "the disabled option found in the help". Task 12's rule that a disabled job stays disabled (plan lines 194 and 202) rests on it.

Evidence. Plan lines 180 and 186. Task 12 has a stop clause for a missing remove verb at plan line 194 ("stop at the `needs-migration` report"); Task 11 has none for a missing option. Whether the option exists is [UNVERIFIED] (reviewer 2 found no help capture).

Consequence. If the option does not exist, the acceptance check at plan line 186 and Task 12's disabled-stays-disabled check cannot be met. If corrected, the plan states what the migration does in that case.

### M2. Task 10 says its own policy covers every Orca call, but two of its calls run under other policies

<!-- Source: Variant 1 F11 and F5 Task 10 side (C-006), Variant 1 F11 folded in (Change 6) -->

Claim. Plan line 165 says "Every Orca call goes through a checked runner built with `checked_runner` ... and its own `Policy` listing exactly the argv it uses", and plan line 173 tests that "The command issues only the Orca argv listed in its policy". The two calls Task 10 uses to find the Run are already checked by other policies, and neither has the signature the task assumes.

Evidence. `bind_run(budget: Budget)` (`src/superclaude/cli/sweep/probes.py:482`) takes a `Budget` argument. `discover_project_run()` (`src/superclaude/cli/asks/relay.py:244`) takes no runner. The comment at `src/superclaude/cli/asks/policy.py:21-24` says `orchestration run-current` is reached through `probes.bind_run`, "which the sweep's `ALLOWED_ORCA` checks", and `ASK_READ_ORCA` covers the project Run lookup of `relay`.

Consequence. The "own Policy lists exactly the argv" claim is false for the Run lookup, and a fake-Orca test needs a monkeypatch the task does not state. If corrected, the plan says which calls run under the new policy and which under the existing ones, and how the test injects the fake.

### M3. State-file failures are handled inconsistently, and the first-seen record can be written before a corrupt state file is found

<!-- Source: Variant 1 F6 + Variant 2 F3 merged (C-007, C-012), graded Medium, not blocking (Change 6; Variant 2's blocking grade not adopted) -->

Claim. Three seams in the state-file behaviour, none with a stated rule:

- An unreadable state directory is `unknown` with exit 0 (Task 1, plan line 32; Task 7, plan line 123 for the exit code). An unwritable one "exits 3 with no answer" (plan lines 123 and 128). A mode-000 directory is both.
- Task 6 does not say what happens when the waiting-state write fails, or whether a `keep` answer that needs no write still exits 3 on a read-only directory (plan lines 106 and 123).
- Task 4 writes the first-seen record (plan line 73) and says "unreadable input gives `unknown` first and writes nothing". The alert step is "the only reader and writer of the state file" (plan line 115), so a corrupt state file is found after the record is written. One connected matched terminal that passes the identity check, no record, and a corrupt state file is such a case, and no acceptance test combines them. Returning `unknown` afterwards cannot undo the write.

Evidence. Plan lines 32, 73, 106, 115, 123 and 128; `source.md:85` ("`unknown`: any unreadable input (Orca reply, tab records, state files)") and `source.md:350` (the answer function is write-free except the first-seen record, and the waiting state is written by a separate step).

Consequence. Graded Medium, not blocking: the plan follows `source.md:350` and the answer fails closed through the typed error of Task 1. If corrected, the plan states the exit code and answer for each combination and adds one acceptance test for the corrupt-state-file case.

### M4. Task 9 and Task 10 omit the Task 8 dependency their `--help` checks need

<!-- Source: Variant 1 F5, Task 16 half dropped (C-005, X-003) (Change 6, Change 8) -->

Claim. Task 9 declares only "Depends on: Task 7" (plan line 150) but its acceptance expects `--help` to list `decide`, `begin-create`, `record` and `clear` (plan line 155); `record` and `clear` come from Task 8. Task 10 depends on Task 7 and Task 9 (plan line 163) and its acceptance repeats the check (plan line 174).

Evidence. Plan lines 150, 155, 163 and 174. The executor ignores MDTM dependency fields (`src/superclaude/skills/sc-implement-protocol/SKILL.md:100`), so the plan's own wording is what carries the order. Task 16 is not affected: plan line 250 lists Task 8 (see "Dropped claims").

Consequence. A check that names commands a declared prerequisite does not provide. If corrected, the two Depends lines name Task 8.

### M5. A terminal list without a handle field is not pinned to `unknown` in Task 4

<!-- Source: Variant 1 F7 (C-004 to C-007 set) (Change 6) -->

Claim. The spec says that if no handle field exists, "the match falls back to `unknown` (never `keep`)" (`source.md:72`). Task 2 reports a missing-field result (plan lines 46 and 51) and Task 3 flags a handle-less terminal as `unmatched` "so the answer layer can return `unknown`" (plan line 66). Task 4 does not consume that flag, and its acceptance (plan lines 84-85) never pins `unknown` for a handle-less list. With a record, the Task 4 rules give `wait` (`unmatched-terminals`, plan line 75), not `unknown`.

Evidence. Plan lines 46, 66, 75, 77 and 84-85; `source.md:72`.

Consequence. A handle-less reply would be answered `wait` or `unknown` depending on whether a record exists, against the spec. If corrected, Task 4 and its acceptance state the answer for a handle-less list with and without a record.

### M6. The `CALLS` table cannot take a second row for a second runner call in the same function

<!-- Source: Round 2 new evidence, INV-004 (Change 6) -->

Claim. Plan line 196 says to "add a row for each new runner call site to the `CALLS` table of `tests/engine/test_callsite_inventory.py` (:62)". Rows are keyed by file, function, callee and count (`tests/engine/test_callsite_inventory.py:62-73`; `("asks/net.py", "install_net", "runner", 1)` at :64), but the comparison builds its expected counts with `{k[:3]: k[3] for k in CALLS}` (:115). Two rows that differ only in count collapse to the last one, and the check at :116-118 then reports a mismatch.

Evidence. `tests/engine/test_callsite_inventory.py:62-73` and :115-118; plan line 196.

Consequence. Adding the remove call (and a second create call) inside `install_net` means editing the existing row's count, not adding a row; a new function means a new row. The plan does not say where the migration code lives. If corrected, the plan says which of the two it does.

### M7. `--migrate --dry-run` is not specified

<!-- Source: INV-006 (Change 6) -->

Claim. Plan line 194 adds `--migrate` to `install_net_command` and says nothing about `--migrate --dry-run`.

Evidence. In `net.py:87-91` the dry-run guard sits after the early return for an existing job, and `install_net_command` only passes `dry_run` through (`src/superclaude/cli/asks/commands.py:135-146`). No acceptance check in plan lines 201-205 covers a dry run of a migration.

Consequence. A dry run could create or remove a job, or return `exists`, with nothing to say which is right. The probe proposes that a dry run neither creates nor removes and reports both argvs under a `would-migrate` status; the plan must state a rule and add a check.

## Notes

### N1. The removal template's id pattern and the refused-list entry

<!-- Source: Variant 1 F3, reduced to a note (Change 7); INV-005; mechanism claim dropped (Change 8) -->

The harness argv is built with the literal `"<arg>"` for any non-string word (`tests/asks/test_sentinel_pins.py:94-100`) while the real removal call is positional (`tests/paid/harness.py:618`). The placeholder pattern the policy uses for the workspace is `[^-].*` (`src/superclaude/cli/asks/policy.py:31`), which would admit `<arg>` if copied. The removal template's id pattern must reject the literal `<arg>` without refusing a real id (id format unread); a refusal at run time is an `ArgvRejected` error after a successful create, which leaves two jobs (B1). The refused entry at `tests/engine/test_allowlist_asks.py:123` is the flag form `["automations", "remove", "--id", "x", "--json"]`; if Orca's remove takes only the positional form, plan line 196 ("the refused list no longer treats the now-allowed removal argv as refused") describes an argv that was never in the refused list.

### N2. Scope the no-write assertion of Task 5

<!-- Source: Variant 1 F8; Variant 2 note on Task 5 (Change 7) -->

Plan line 100 asserts that "The function is asserted to perform no file write and no Orca call", while Task 4 says the same answer function writes the first-seen record (plan line 73) and Task 5 itself says it "writes nothing" for its own branch (plan line 92). Scope the assertion to the no-terminal branch. Reviewer 2 read it that way and did not treat it as blocking.

### N3. Task 14 gives no baseline method

<!-- Source: Variant 1 F10 (Change 7) -->

Plan line 229 says each remaining failure is "shown to exist before this change (compare with a run on the branch point)" and gives no way to obtain that run.

### N4. The coverage matrix has no rows for four items

<!-- Source: Variant 2 F4, kept as a note, about the review artifact and not the plan (C-013) (Change 7) -->

Reviewer 2 reports that the coverage matrix has no individual rows for the missing-field migration rule, the preservation of the old job on a replacement failure, the release-catalogue update or the routing-list update, so broad requirement matches hide the two plan contradictions B1 and B2. The last two are covered by the plan (Task 14, plan line 225). The matrix was not re-read by the merge [UNVERIFIED].

### N5. `net-status` and Task 15's wording after the migration repair

<!-- Source: INV-008, INV-011 (Change 7) -->

`install_net_command` exits 0 for any status except `failed` (`src/superclaude/cli/asks/commands.py:146`), and `net-status` calls the job healthy when it is installed, not disabled and not lapsed (`commands.py:156-160`). A job that still starts fresh sessions therefore raises no lapse for the coordinator checks of `WORKER-CONTRACT.md` (ask-net bullets :154-159). This is a gap in visibility, not a contradiction of the spec. Plan line 238 says `install-net --migrate` "replaces an old job" and plan lines 196 and 203 describe remove-then-create; after B1 is repaired, that wording and the `RULE_PHRASES` entries Task 15 adds (`tests/skills/test_worker_contract.py:25`) must follow the repaired order.

### N6. Provenance of reviewer 2

<!-- Source: Variant 2 header, X-005 kept as a provenance note only (Change 7) -->

Reviewer 2 reported itself as GPT-5.5 while its card names the pinned model claude-haiku-5-5 (`identity_mismatch_suspected: true` in the saved card). The mismatch is a note about the review artifact, not a plan finding. Reviewer 2's items that no other source supports stay [UNVERIFIED] (N4).

## Dropped claims

<!-- Source: Variant 1 F3 mechanism, F5 Task 16 half, F9 (Change 8) -->

1. Variant 1 F3, the mechanism (X-002): "any removal template with an id placeholder admits the harness argv, so the test at `test_callsite_inventory.py:496-502` fails and the plan cannot be done as written". The repository contradicts it. In `tests/engine/callsites.py:183-200`, `shape_ok` matches a placeholder with `re.fullmatch` of the policy's own pattern; only an unknown word (`None`) matches any placeholder. The plan also already names the trap and offers two ways out (plan line 196: "use a different argv shape or update that test's expectation"). What is true and kept is the loose-pattern trap, as N1.
2. Variant 1 F5, the Task 16 claim (X-003): "Task 10 and Task 16 inherit the hole". Plan line 250 lists Task 8 as a dependency of Task 16 ("Depends on: Task 7, Task 8, Task 10, Task 15"). The Task 10 half is kept in M4.
3. Variant 1 F9 (C-009): "Task 16's last bullet bans any absolute path other than the verb install path while the task requires quoting `${HOME}/.aidev/...` and `~/.claude/projects`". `${HOME}` and `~` are not absolute paths, so the bullet (plan line 260) does not contradict the task text.

## Invariant probe resolution

<!-- Source: invariant-probe.md; Change 5 (the three HIGH items are folded in, so `unaddressed_invariants` is empty after the merge) -->

- INV-001 (HIGH): folded into B2 (existing test at `tests/asks/test_asks.py:594-597` and plan line 204 must change).
- INV-002 (HIGH): folded into B2 (the whole-reply guard of plan line 194 against the repaired missing-key rule).
- INV-003 (HIGH): folded into B1 (old job id captured first; create-first is not idempotent otherwise; the choice among the three options is left open or gated).
- INV-004 (MEDIUM): Medium item M6 (`CALLS` rows are keyed by file, function and callee).
- INV-005 (MEDIUM): Note item N1 (removal template id pattern and the flag-form refused entry).
- INV-006 (MEDIUM): Medium item M7 (`--migrate --dry-run`).
- INV-007 (LOW): folded into B2 (non-boolean `reuseSession` and `enabled` values).
- INV-008 (LOW): Note item N5 (`net-status` reports a fresh-session job as healthy).
- INV-009 (LOW): folded into B1 (the recovery path that brings a job back switched on; marked ADDRESSED in the probe, its remaining dependency is INV-003).
- INV-010 (LOW): Medium item M3 (first-seen record before a corrupt state file; marked ADDRESSED in the probe).
- INV-011 (LOW): Note item N5 (Task 15 wording must follow the repaired migration).

No probe item is dropped. Reviewer 2's items that are not probe items are in N4 and N6.

## Findings block

<!-- Source: Variant 1 findings-v2 block (base), re-graded and re-numbered per Change 9 -->

```findings-v2
{"id":"B1","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 12 recreates the job by remove then create and accepts that a failed create leaves no job; spec repair F4 requires create or verify first, or stop with the old job intact. Recovery through install-net recreates the job enabled.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":196,"line_end":196,"quote":"The recreate is not atomic"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":203,"line_end":203},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":180,"line_end":186},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":349,"line_end":349},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":183,"line_end":183},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":87,"line_end":89},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":73,"line_end":74},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":52,"line_end":52}]}
{"id":"B2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 12 returns exists for a listed row with no reuseSession key and keeps the exists dict unchanged; spec repair F2 says a missing key counts as not reused and the exists assertions must be updated for the new key.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":194,"line_end":194,"quote":"A listed row without the key is not treated as false"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":201,"line_end":201},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":204,"line_end":204},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":347,"line_end":347},{"role":"plan","path":"tests/asks/test_asks.py","line_start":594,"line_end":597},{"role":"plan","path":"tests/asks/test_asks.py","line_start":552,"line_end":552},{"role":"plan","path":"tests/asks/test_asks.py","line_start":563,"line_end":566}]}
{"id":"M1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 11 gives no outcome when orca automations create has no create-disabled option; its enabled=False acceptance and Task 12's disabled-stays-disabled rule then cannot be met.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":180,"line_end":186},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":194,"line_end":194}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 10 says its own Policy lists every Orca argv it uses, but bind_run (Budget argument) and discover_project_run (no runner) run under other policies, so the policy test and fake-Orca test are stated wrongly or not at all.","refs":["REQ-1399002","REQ-1399003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":165,"line_end":165},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":173,"line_end":173},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":482,"line_end":482},{"role":"plan","path":"src/superclaude/cli/asks/relay.py","line_start":244,"line_end":244},{"role":"plan","path":"src/superclaude/cli/asks/policy.py","line_start":21,"line_end":24}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"State-file failures are inconsistent: unreadable gives unknown with exit 0 (Task 1), unwritable exits 3 (Task 7); Task 6 is silent on a failed state write; the first-seen record can be written before the alert step finds a corrupt state file.","refs":["REQ-1399002","REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":32,"line_end":32},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":73,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":106,"line_end":106},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":115,"line_end":115},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":123,"line_end":123},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":128,"line_end":128},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":85,"line_end":85},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":350,"line_end":350}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 9 and Task 10 omit the Task 8 dependency: their --help acceptance expects record and clear, which Task 8 adds, and the executor ignores the depends-on field.","refs":["REQ-1399003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":150,"line_end":155},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":163,"line_end":163},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":174,"line_end":174},{"role":"plan","path":"src/superclaude/skills/sc-implement-protocol/SKILL.md","line_start":100,"line_end":100}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec says a missing terminal handle field falls back to unknown; Task 4 does not consume the unmatched flag of Task 3 and its acceptance never pins unknown for a handle-less terminal list (with a record the rules give wait).","refs":["REQ-1399001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":66,"line_end":66},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":75,"line_end":77},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":84,"line_end":85},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":72,"line_end":72}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 says to add a CALLS row per new runner call site, but rows are keyed by file, function and callee; a second runner call inside install_net edits the existing row's count, and duplicate keys collapse so the inventory test would mismatch.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":196,"line_end":196},{"role":"plan","path":"tests/engine/test_callsite_inventory.py","line_start":62,"line_end":73},{"role":"plan","path":"tests/engine/test_callsite_inventory.py","line_start":115,"line_end":118}]}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The plan does not say what install-net --migrate --dry-run does; the dry-run guard sits after the early return for an existing job, so a dry run of a migration has no stated behaviour and no acceptance check.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":194,"line_end":194},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":87,"line_end":91},{"role":"plan","path":"src/superclaude/cli/asks/commands.py","line_start":135,"line_end":146}]}
{"id":"N1","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"The removal template's id pattern must reject the harness helper's literal <arg> without refusing real ids, and the refused entry at test_allowlist_asks.py:123 is the flag form --id, not the positional form the harness uses.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":196,"line_end":196},{"role":"plan","path":"src/superclaude/cli/asks/policy.py","line_start":31,"line_end":31},{"role":"plan","path":"tests/asks/test_sentinel_pins.py","line_start":94,"line_end":100},{"role":"plan","path":"tests/engine/test_allowlist_asks.py","line_start":123,"line_end":123},{"role":"plan","path":"tests/paid/harness.py","line_start":618,"line_end":618}]}
{"id":"N2","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 asserts that the function writes no file while Task 4 says the same function writes the first-seen record; scope the assertion to the no-terminal branch.","refs":["REQ-1399002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":73,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":92,"line_end":92},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":100,"line_end":100}]}
{"id":"N3","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 14 acceptance compares failures with a run on the branch point but gives no method to obtain that baseline.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":229,"line_end":229}]}
{"id":"N4","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The coverage matrix has no rows for the migration repairs, the release-catalogue update or the routing-list update (reported by reviewer 2; the matrix was not re-read by the merge).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":225,"line_end":225},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":347,"line_end":349}]}
{"id":"N5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"net-status reports a job that still starts fresh sessions as healthy, and Task 15's wording that install-net --migrate replaces an old job must follow the repaired migration order.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":238,"line_end":238},{"role":"plan","path":"src/superclaude/cli/asks/commands.py","line_start":146,"line_end":146},{"role":"plan","path":"src/superclaude/cli/asks/commands.py","line_start":156,"line_end":160},{"role":"plan","path":"src/superclaude/core/WORKER-CONTRACT.md","line_start":154,"line_end":159}]}
{"id":"N6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Reviewer 2 reported itself as GPT-5.5 against the pinned claude-haiku-5-5; its card is kept as evidence with unverified items marked, and the mismatch is provenance only.","refs":[],"citations":[{"role":"plan","path":".dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/adversarial/adversarial/variant-2-original.md","line_start":2,"line_end":7}]}
```

reviewer_model_self_report: merged by merge-executor (sonnet class) from reviewers 1 and 2

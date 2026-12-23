# Reflect Report: pre-execution review of the regenerated issue 1626 plan

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 97
citations_revalidated: 97
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the second review of the plan for issue 1626 (adopt-create cannot start a second round of the same stage). The plan was rewritten after the first review found two blocking and thirteen medium problems. Two reviewers read the new 14-task plan against its source and the real code, two advocates debated their findings, and a fault-finder probed the result.
What each answer does: No answer needed from a person. The workflow repairs the plan on a copy for the one blocking finding, then repairs the medium findings in one separate pass, then runs a final review.
Risks: All 15 earlier blocking and medium findings are fixed in the plan text. One fix is wrong: the Task 12 sentence about a worker terminal that is still open says the retry is blocked as a foreign agent, but the contract says that worker is the row's own and a person decides. Built as written, the plan would put contract text that contradicts the H4 rule into the contract and pin it with a test.

## Summary

- Verdict: FAIL. 1 blocking, 6 medium and 12 note findings (merged card `adversarial/merged-review-card.md`).
- Blocking: V1-1 (Task 12's H4 and H6 sentence about an old worker terminal that is still open contradicts the contract and the pinned H4 sentence). The earlier finding M-8 is therefore reopened as V1-1; the other 15 earlier findings are resolved.
- Medium: V1-2 (the combined test run is never executed whole), V2-1 (no check for an explicit round naming a settled round), V2-2 (no check of the round returned by `adopt_mark`), M2-1 (the H10 settle waits for a `worker-list` read, against contract line 458), P2-1 (no source for the row's Dispatch id after a restart) and P2-2 (no test with 10 or more rounds).
- Tier 2 ran because the source has no labelled requirement IDs (0 parsed, 35 inferred): `coverage_degraded: parsed-sparse` forbids a Tier-1 stop. Union coverage of the inferred rows is 35 of 35.
- The two reviewers (opus and haiku aliases) and two advocates converged on 19 of 19 diff points (100%); the invariant probe added 2 medium and 9 low items the debate had not raised. Base variant: reviewer 1 (score 0.9226 against 0.8095).

## Inferred requirements (Pass 2)

Parsed requirement IDs: 0. Each row below is a verbatim quote of the source file `.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md` with its line.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The matched set must be exactly 2 to max, checked by count and minimum (requirement m5). | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:24 | Task 2 |
| INF-002 | no revoke-on-settle, no `round` field on the `adopted` row of discover, no `record_create` guard, no `handoff.py` edit, no round cap. | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:25 | Constraints |
| INF-003 | a `settled` latest row creates latest+1 | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:26 | Task 4 |
| INF-004 | round-1 file has no `round` key | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:27 | Tasks 1, 3 |
| INF-005 | H10 runs `adopt-mark --state settled` before `handoff-mark --to settled`. | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:28 | Task 13 |
| INF-006 | Do not use `claimed_at`. | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:29 | Task 10 |
| INF-007 | add `settled` to `VOCAB` in `tests/issue_pipeline/test_stage_status.py` | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:30 | Task 6 |
| INF-008 | H4 counts only a not-yet-`settled` adoption row | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:31 | Task 12 (see V1-1) |
| INF-009 | the same one sentence at the end of the coordinator-handoff paragraph | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:32 | Task 14 |
| INF-010 | with the new tests written first and shown failing before the change and passing after it | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:36 | Constraints (green-only list) and the red-log tasks |
| INF-011 | a second start of the same round is still refused `already-started` | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:37 | Tasks 1, 4 |
| INF-012 | six forked default creators after r1 is `settled` give exactly one `created` | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:38 | Tasks 7, 8, 9, 11 |
| INF-013 | `make sync-dev` then `make verify-sync` pass | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:39 | Task 14 |
| INF-014 | shows no new hit inside installed primitives | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:40 | Tasks 12, 13, 14 |
| INF-015 | The change is limited to the files listed under Files. | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:41 | Constraints |
| INF-016 | No new lint or type errors are introduced (`make lint`). | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:42 | Task 14 |
| INF-017 | Plan requirements carried from the last review | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:43 | m1 T14, m2 T13, m3 T12, m4 T12 (see V1-1), m5 T2, m6 T10, m7 T3 and T4, m8 T13, m9 T13 (see M2-1), m10 T13 |
| INF-018 | save the failing-before and passing-after pytest outputs under `.dev/issues/1626/` | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:47 | Task 5 (copy to `.dev/issues/1626/`) |
| INF-019 | run an independent review of the built diff | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:48 | Constraints (executor's final review) |
| INF-020 | The pull request must name issue 1626 with `Refs` | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:10 | Constraints |
| INF-021 | must not expect `already-started` for a second `adopt-create` of a freshly created round 2 | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:77 | Task 9 (covered) |
| INF-022 | must state the refusal for an explicit `round` that is not an int, is below 1, or is above the latest | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:78 | Tasks 3, 5 (covered) |
| INF-023 | do not ask for a red log where none can exist | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:82 | Constraints, Tasks 6 to 9, 11 (covered) |
| INF-024 | The CLI task copies its red and green logs there and an acceptance bullet checks both files exist. | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:83 | Task 5 (covered) |
| INF-025 | must call `adopt_mark` again with a later `now` and assert that inode, `st_mtime_ns` and bytes are unchanged | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:84 | Task 3 (covered) |
| INF-026 | also rewrites the H4 sentence that restates the settlement | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:85 | Task 12 (covered) |
| INF-027 | must either hold the `FileStore` lock in the test process while one creator runs | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:86 | Task 7 (covered) |
| INF-028 | tasks that test `.rN` files must say which entry point they call | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:87 | Tasks 1, 2 (covered) |
| INF-029 | goes into H6 and also into the level-`none` adopt duty (line 451) or the Reserve edit, with a pin | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:88 | Tasks 12, 13 (covered) |
| INF-030 | the discover task adds an acceptance bullet with `os.utime` | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:89 | Task 10 (covered) |
| INF-031 | Put the settle transition of `adopt_mark` before the task that opens a second round | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:90 | Tasks 3, 4 (covered) |
| INF-032 | the `adopt_mark` task names both guards that must change | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:91 | Task 3 (covered) |
| INF-033 | needs a different `claim.started_at` | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:92 | Task 9 (covered) |
| INF-034 | names where the coordinator reads the row's exact Dispatch id after a restart at level `none` | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:93 | Task 13 (covered, see P2-1) |
| INF-035 | states what the coordinator does when H4 diverts the retry | .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md:94 | Task 12 (covered in form, wrong in content, see V1-1) |

## Findings

Each finding is graded by what changes if the plan text is corrected: `Blocking (...)` = a named decision, acceptance check or required deliverable would change; `Medium:` = a real weakness nothing named rests on; `Note:` = form only.

### Blocking (Decision): V1-1 (Task 12)

Blocking (Decision): Blocking (Decision). Task 12 (plan line 181) tells the contract to say what happens when step H4 of the coordinator's handoff duty (the foreign-agent check) stops the step H6 retry. The plan's sentence is "an old worker terminal still open in the worktree is a foreign agent under H4, so the retry is reported as blocked", and the acceptance bullets (plan lines 184-185) pin it with a test. That sentence is wrong for the case the retry exists for. The retry runs when `adopt-create` returns `already-started`, which means the earlier round's adoption row (the file that records a worker start for an issue and stage) is still `started`. WORKER-CONTRACT.md:460 says an agent that `worker-list` shows as the Dispatch the adoption row names (the Dispatch is the id of one worker run) is not foreign, so H4 skips H5 to H8 and goes to the H9 reconciliation. Task 12's own H4 edit (plan line 181) keeps that exemption for every row that is not yet `settled`. In that case the new handoff has no start intent, and H9 needs exactly one Dispatch newer than a start intent (WORKER-CONTRACT.md:465, "Zero or several matches: a person decides"). The handoff also cannot skip from `handed-off` to `coordinator-agent-started` (handoff.py:449-454, :488), so H9 cannot attach the old worker to the new handoff. H6 is never reached, nothing starts, and a person decides. Only when the row is already `settled` and the old terminal is still open does H4 count the terminal as foreign and end `blocked:foreign-agent`; in that case `adopt-create` is never reached, so the retry does not apply. The plan's sentence also calls the row's own Dispatch a foreign agent, which contradicts the H4 sentence the plan itself pins ("`blocked:foreign-agent` applies only to other agents", tests/skills/test_issue_handoff_agreement.py:115). Source item m4 (self-review-4.md:19, binding through source.md:43) asks the plan to describe the first case. The wrong mechanism was copied from the earlier review's M-8 finding, which contradicts itself.

- Evidence: plan lines 181 and 184-185; src/superclaude/core/WORKER-CONTRACT.md:460 (the recovery exception: "an adoption row for it exists ... (or the Dispatch the adoption row names) is not foreign ... skip H5 to H8 ... go to the H9 reconciliation"); WORKER-CONTRACT.md:465 (H9 needs "exactly one Dispatch in this worktree newer than the start intent"; "Zero or several matches: a person decides"); WORKER-CONTRACT.md:484 (the coordinator reads `worker-list` again after a release and handles a row already `released`, so released rows stay listed); handoff.py:449-454 and :488 (no skip from `handed-off` to `coordinator-agent-started`); tests/skills/test_issue_handoff_agreement.py:115 (H4 pin) and :108 (`full-submit` must stay out of H6); self-review-4.md:19; source.md:31 and :43 (m4).
- Consequence: Replace the sentence in Task 12's body (plan line 181) with two cases. Case 1: the earlier round's row is still `started` and its old worker terminal is still open with `worker-list` showing the row's Dispatch. H4 sends the new handoff to H9 (H9 has no start intent to compare with and binds nothing, and the handoff cannot skip from `handed-off` to `coordinator-agent-started`); a person decides and is told once; nothing is started and no terminal is closed; the settle-and-retry-once runs only at a later wake, after Terminal settlement has released that terminal. This stall exists today, for example after a crash between the handoff settle and the row settle. Case 2: the earlier round's row is already `settled` (for example settled early by the Completion step) and the old terminal is still open. H4 counts the terminal as foreign and the handoff ends `blocked:foreign-agent`; it is reported to a person, nothing is started or force-closed, and `adopt-create` is not reached. Do not word the fix as "the retry runs only when the old Dispatch is no longer listed": finished rows stay listed after release (WORKER-CONTRACT.md:484). Keep the H4 restatement as `adopt-mark --state settled`, then `handoff-mark --to settled`, under the conditions of H10 (this also closes the plan line 181 versus line 184 conflict, see D2-1). The acceptance bullets (plan lines 184-185) must pin both case phrases ("sends the new handoff to H9" and "ends `blocked:foreign-agent`"), pin that the old words ("is a foreign agent under H4, so the retry is reported as blocked") are absent from H6, and keep `full-submit` out of H6 (test_issue_handoff_agreement.py:108). As written, the plan would ship contract text that contradicts H4, plus a test that locks the wrong path in.
- Source: reviewer 1 V1-1 (base), corrected by the debate

### Medium: V1-2 (Constraints (plan line 22), Tasks 2-11 and Task 14)

Medium: The source's acceptance line requires `uv run pytest tests/issue_pipeline tests/skills -q` to pass after the change (source.md:36). The plan runs the whole `tests/issue_pipeline` folder only at Task 1 (plan line 38, the t1-green.log run). Tasks 2 to 5 and 10 change approval_record.py, cli.py and discover.py (Tasks 6 to 9 and 11 edit tests only) but check only named "stay green" tests and logs that may be filtered with `-k` (plan line 22). The whole `tests/skills` folder is run at Tasks 13 and 14 (plan lines 200 and 212), but no task runs `tests/issue_pipeline` as a whole after the last product change (Task 10), and no task runs the combined command. A break in an unlisted `tests/issue_pipeline` test would reach the executor's final review instead of the task that caused it.

- Evidence: source.md:36; plan lines 22, 38, 200 and 212 (the whole-folder run is named only for tests/skills after Task 1).
- Consequence: In Task 14, replace the existing acceptance bullet "`uv run pytest tests/skills -q` passes" (plan line 212) with `uv run pytest tests/issue_pipeline tests/skills -q` (whole folders, no filter) passes, and save its output as `./artifacts/t14-full-green.log`. Do not add a second near-duplicate bullet.
- Source: reviewer 1 V1-2 (base)

### Medium: V2-1 (Task 4)

Medium: Task 4's body (plan line 74) says that an explicit `round=N` whose row already exists is refused by that row's state: `settled` and `started` give `already-started`, `reserved` and `uncertain` give `uncertain-launch`. The acceptance bullets do not test the `settled` case. Plan line 77 tests "the same round twice" only for a `started` row (`already-started`) and a `reserved` row (`uncertain-launch`), and plan line 79 pins only that a default call on a `settled` pair opens the next round. The existing `already-started` assertions (test_approval_record.py:164 and test_start_fault.py:170) are for `started` rows. A build that sends an explicit `round=1`, on a pair whose round 1 is `settled`, into the default next-round path passes every stated bullet and creates a round 2 that was not asked for. The reach is small: no contract text passes `--round` to `adopt-create` (H6 passes none, plan line 181), so only a person typing it by hand gets there, and the result fails closed (the stray `reserved` round makes the next legitimate `adopt-create` return `uncertain-launch`).

- Evidence: plan lines 74-79; source.md:26; tests/issue_pipeline/test_approval_record.py:148-164 only checks the existing started-row refusal.
- Consequence: Add one acceptance bullet to Task 4 after plan line 77: a test shows an explicit `round=1` on a pair whose round 1 is `settled` and round 2 does not exist is refused `already-started` and the folder listing (`sorted(os.listdir(d))`) is unchanged (no round-2 file), while the default call on the same pair creates round 2; with round 2 present and `settled`, an explicit `round=2` is also refused `already-started` and no round-3 file appears; an explicit `round=2` on a pair whose round 1 is `settled` and round 2 is absent creates round 2. Add the optional Task 5 line (`adopt-create --round 1` on a settled round 1 exits `refused:already-started`) only if it costs nothing.
- Source: reviewer 2 V2-1 (re-graded to medium)

### Medium: V2-2 (Task 3 and Task 5)

Medium: Task 3's body (plan line 60) says the result of `adopt_mark` carries a top-level `round`, but none of Task 3's acceptance bullets (plan lines 63-67) checks it; they cover transitions, refusals, targeting and unchanged files. Task 5 checks round numbers in the `adopt-create` output but requires the `adopt-mark` commands only to succeed (plan lines 94-95). `cli.py` prints the helper's result as it is (cli.py:44-54), so a build that returns no `round`, or always returns 1 while marking round 2, passes every stated check. This is a reporting field, not a double-start risk: the coordinator reads the round from the `adopt_create` result, which Task 4 asserts (plan line 77).

- Evidence: plan lines 60-68 and 94-95; source.md:15, 26; src/superclaude/cli/issue_pipeline/cli.py:44-54 prints the helper result directly.
- Consequence: Task 3: add an acceptance bullet after plan line 65 showing that the `marked` result of `adopt_mark` carries a top-level `round` equal to the round it changed (1 when round 1 is settled with no other file, 2 when round 2 is started and then settled by default, and 1 for an explicit `round=1` while round 2 exists), and that the `already` result of the settle repeat carries the same `round`. Task 5: add to the first CLI bullet (plan line 94) that the test parses the JSON printed by `adopt-mark --state started` and `adopt-mark --state settled` and asserts `round` is 1 for round 1 and 2 for round 2 (and for the repeat settle's `already` output), not only the exit status.
- Source: reviewer 2 V2-2 merged with reviewer 1 V1-6 (re-graded to medium)

### Medium: M2-1 (Task 13)

Medium: Task 13's H10 text (plan line 194) makes the settle wait for a `worker-list` read that shows the Dispatch finished, and says a handoff whose Dispatch Orca no longer lists "stays unsettled until a person decides". That includes the case where the worktree is gone. WORKER-CONTRACT.md:458 says settling a `cleaned-up` handoff "must not wait for" the worktree. An unsettled handoff also blocks `handoff-create` (handoff.py:434-435), so one unlisted Dispatch could block every new claim of that issue. Source item m9 asks the plan to name the worktree-gone exception (self-review-4.md:24), and Task 13's acceptance bullets (plan lines 197-198) do not pin it. How often this happens depends on whether Orca keeps listing finished rows, which was not checked (WORKER-CONTRACT.md:484 suggests it does).

- Evidence: plan lines 194 and 197-198; src/superclaude/core/WORKER-CONTRACT.md:458; src/superclaude/cli/issue_pipeline/handoff.py:434-435; self-review-4.md:24 (m9).
- Consequence: Add this sentence to Task 13's H10 text (plan line 194): "when the worktree is gone and `worker-list` no longer lists the Dispatch, settle the handoff as today, because settling must not wait (contract line 458) and an unsettled handoff blocks `handoff-create`; report the adoption row as left `started`; a later attempt then stops at H6 with `already-started` and a person decides". Add a pin for that sentence to Task 13's acceptance bullets (plan lines 197-198).
- Source: debate round 2, point N6 (graded medium)

### Medium: P2-1 (Task 13 and Task 12)

Medium: Nothing in the plan lets the coordinator read the adoption row's Dispatch id after a restart. The settle step in H10 needs that id (plan line 194 passes `--dispatch-id <the row's Dispatch id>`), and H6 says "settle the row (H10 command)" before Task 13 says where the id comes from (plan lines 181 and 194). Task 13 names the run note, else, at level none, the `worker-list` rows of the issue's worktree with "exactly one row, or a person decides". Neither source is dependable. `adopt_show` is not a command-line verb (approval_record.py:301-307), `_row_facts` returns only the state (cli.py:714-716), the `adopted` row has no id field (discover.py:191-198), and the run note's storage "is not defined in code" (WORKER-CONTRACT.md:479). At level none one worktree can hold Dispatches of several stages, because rows are keyed by stage, so "exactly one `worker-list` row" often fails. A row that is never settled stays `started`, rule D1 (the discovery rule of Task 10) never fires, and the original bug returns silently. For the handoff levels the real source is the earlier record's `execution.dispatch_id` (handoff.py:459-461 and :633-634, read with `handoff-show`), which Task 13 never names.

- Evidence: plan lines 181 and 194; src/superclaude/cli/issue_pipeline/approval_record.py:301-307; src/superclaude/cli/issue_pipeline/cli.py:714-716; src/superclaude/cli/issue_pipeline/discover.py:191-198; src/superclaude/core/WORKER-CONTRACT.md:479; src/superclaude/cli/issue_pipeline/handoff.py:459-461 and :633-634.
- Consequence: Task 13 (plan line 194) names the id source per level. For levels worktree, full and full-submit, the source is the earlier record's `execution.dispatch_id`, read with `handoff-show`. For level none, it names a source that does not rest only on "exactly one `worker-list` row", or says plainly that none exists in code. It also says what a person is told when the id cannot be recovered: that the adoption row is still `started`, that rule D1 will not fire for it, and that a later claim will stop at H6 with `already-started`. Task 12's H6 sentence points to that source instead of leaving "settle the row (H10 command)" without one.
- Source: invariant probe INV-001 and INV-002

### Medium: P2-2 (Task 2)

Medium: Task 2 (plan line 45) specifies the round-file name pattern `\.r(?:[2-9]|[1-9][0-9]+)\.json` with "no cap on N", and says the matched set is checked "by count and minimum, not a range". None of Task 2's acceptance bullets (plan lines 47-54) uses 10 or more rounds. A build that finds the latest round by sorting names as strings, where `r10` sorts before `r2`, passes every stated check and picks the wrong latest row once round 10 exists.

- Evidence: plan line 45 and Task 2 acceptance bullets (plan lines 47-54); invariant-probe.md INV-005.
- Consequence: Add two Task 2 acceptance bullets: a test with rounds 2 to 10 present shows the latest round is 10 (by number, not by string order), and a test with `.r10` present but no `.r9` shows `row-invalid` through `adopt_show`, with the folder listing unchanged.
- Source: invariant probe INV-005

### Note: V1-3 (Task 1)

Note: The acceptance bullet says the row-writing test helper "is named in the task's body", but the body describes it without giving it a name. The same bullet says Task 10 uses the helper, while Task 10's body says its tests build settled rows through the public adopt_mark of Task 3. Reviewer 2 raised the same defect (V2-3).

- Evidence: plan lines 31, 37 and 154.
- Consequence: Name the helper in the Task 1 body and drop Task 10 from line 37, or have Task 10 say it uses the helper.
- Source: reviewer 1 V1-3 and reviewer 2 V2-3

### Note: V1-4 (Task 8)

Note: "After the retry the folder holds the round-1 file and the .r2 file only" leaves out the `lock` file, which init_dir always creates. Task 9 lists `lock` correctly. Read literally with listdir, the check fails on correct code. The intended reading is the adoption files only, which is what the existing glob at test_approval_crash.py:86 checks.

- Evidence: plan lines 133 and 140; approval_record.py:91-95; tests/issue_pipeline/test_approval_crash.py:86.
- Consequence: Reword it to "the adoption files are the round-1 file and the .r2 file only (plus `lock`)".
- Source: reviewer 1 V1-4

### Note: V1-5 (Task 4)

Note: "bad-round for 0, -1, True, \"2\", a gap, and 2 with no row" uses "a gap" to mean an explicit round above latest+1. But Task 2 uses "a gap" for a gap in the round files, which gives row-invalid. The same word names two different cases with two different results.

- Evidence: plan lines 48 and 77; source.md:38.
- Consequence: Say "an explicit round above latest+1 (for example 3 when only round 1 exists)".
- Source: reviewer 1 V1-5

### Note: V1-7 (Task 12, Task 13 and Task 14)

Note: M-11's rewording ("settle" an uncertain row becomes "resolve") is applied only at WORKER-CONTRACT.md:453. H9, which Task 12 edits, still says "A start is never retried for an `uncertain` adoption row; settle it by reading `worker-list`". The Restart close clause (line 471) also says "settles the uncertain start". The paragraph copied into three files still says "with no worker the row stays for a person to settle" (claim.md:150, with the same paragraph at SKILL.md:161 and issue.md:100). After this change, `settled` is a real state of the row, so the word "settle" has two meanings: moving a row to `settled`, and a person resolving an `uncertain` row. Task 13 rewords only line 453, and Task 14 only appends a sentence to the three copies.

- Evidence: src/superclaude/core/WORKER-CONTRACT.md:465 and :471; src/superclaude/skills/sc-issue-protocol/refs/claim.md:150; src/superclaude/skills/sc-issue-protocol/SKILL.md:161; src/superclaude/commands/issue.md:100.
- Consequence: Reword "settle" to "resolve" for an `uncertain` row in H9 while Task 12 edits that step, in the Restart close clause (line 471) while Task 13 edits that area, and in the three copies of the coordinator-handoff paragraph while Task 14 appends to them (all three stay identical). Where a pin holds the old word (Task 13 keeps the pinned claim sentence at tests/skills/test_issue_protocol.py line 1478 unchanged), leave that sentence and reword the others.
- Source: reviewer 1 V1-7, extended by invariant probe INV-017

### Note: D2-1 (Task 12)

Note: Task 12's body (plan line 181) lets the H4 restatement of the settlement be "dropped in favour of the pointer to H10". Its acceptance bullet (plan line 184) requires that "the H4 restatement names `adopt-mark` first". Both cannot hold: a restatement that was dropped cannot name anything.

- Evidence: plan lines 181 and 184.
- Consequence: Make plan line 184 read "the H4 restatement names `adopt-mark` first and points to H10 for the conditions", and delete the clause "(or is dropped in favour of the pointer to H10)" from plan line 181.
- Source: debate round 2, point N5

### Note: D2-2 (Task 12)

Note: The H6 rewrite (plan line 181) says what happens after `already-started` and a settle, but not what follows the retry, and it names no other refusal word. WORKER-CONTRACT.md:462 handles only `uncertain-launch` and `already-started`; the plan adds `round-unsettled` and `bad-round`. The damaged-history word `row-invalid` (Tasks 2 and 4) is far more reachable than those two, and `lock-held` is not addressed either. The plan also does not say what happens when the settle itself is refused.

- Evidence: plan line 181; src/superclaude/core/WORKER-CONTRACT.md:462; plan Tasks 2 and 4.
- Consequence: Add to H6: a `created` retry goes on to H7; any other word goes to H9 as H6 says; a settle that returns `bad-move`, `bad-dispatch-id` or `no-row` is reported to a person and nothing starts; any other refusal word (`row-invalid`, `lock-held`, `round-unsettled`, `bad-round`) starts nothing and is reported to a person.
- Source: debate round 2, points N7 and N-A

### Note: D2-3 (Task 12)

Note: Task 12 is set to "Depends on: Task 4" (plan line 179), but its text documents `adopt-mark --state settled` and `--round`, which Task 5 adds (plan lines 87-91). The pins are text pins, so nothing breaks at build time; the dependency is only wrong on paper.

- Evidence: plan lines 87-91 and 179.
- Consequence: Set Task 12 to "Depends on: Task 5".
- Source: debate round 2, point N8

### Note: D2-4 (Task 12)

Note: The optional H9 sentence in Task 12's body (plan line 181) would have the coordinator pass the round from the run note as `--round` to `adopt-mark --state started`. That mark defaults to the latest round, which is the round just created, so an explicit `--round` adds only a `bad-round` failure branch. An optional sentence also cannot be pinned by a test.

- Evidence: plan line 181 (the H9 sentence that begins "and optionally the sentence that the coordinator passes the round from the run note").
- Consequence: Drop the optional H9 sentence from plan line 181. Keep the part of the H9 edit that adds "or `settled`" beside `started` where a repeated mark gives `bad-move`.
- Source: debate round 2, point N-B

### Note: P2-3 (Task 3 and Task 9)

Note: Task 3 tests `bad-move` only for a `settle` call on `reserved` or `uncertain` rows (plan line 63). The legal-move table (approval_record.py:287-292) has no `settled` source, so a `started` or `uncertain` mark against a `settled` latest row is refused today, but no bullet tests it: a build that adds `("settled", "started")` passes every bullet. Separately, `create` refuses `handoff-open` while any record of the issue is unsettled (handoff.py:434-435), so a second handoff exists only after the first is `settled`, and under the plan's settle order the row was settled first (plan line 194). Task 9 settles the row before it builds handoff 2 (plan lines 140-145), so no test replays "row `started`, settle, retry". The retry is therefore reachable mainly for rows left `started` by the old flow or by a crash, and the composed sequence is not tested.

- Evidence: src/superclaude/cli/issue_pipeline/approval_record.py:287-292; src/superclaude/cli/issue_pipeline/handoff.py:434-435; plan lines 63, 140-145 and 194.
- Consequence: Add to Task 3 two tests: a `started` mark and an `uncertain` mark against a `settled` latest row are each refused `bad-move`. Add to Task 9 the composed sequence (row `started`, settle, retry `adopt-create`), or state in the contract text that the retry is mainly for rows left by the old flow or a crash.
- Source: invariant probe INV-004 and INV-010

### Note: P2-4 (Task 2 and Task 4)

Note: Task 2 wires `_rounds` into `adopt_show` (plan line 45) and Task 4 later makes `adopt_show` return the latest round's row (plan lines 74 and 80). The plan never says what `adopt_show` returns in between. If Task 2 already returns the latest row, Task 4's "returns the latest round's row" bullet has no red case. If Task 2 still returns round 1, Task 3's default-latest tests have no public reader.

- Evidence: plan lines 45, 60, 74 and 80; invariant-probe.md INV-015.
- Consequence: Name the task that owns `adopt_show`'s latest-row behaviour, and state in both Task 2 and Task 4 what `adopt_show` returns after Task 2.
- Source: invariant probe INV-015

### Note: P2-5 (Task 2 and Task 5)

Note: Two small risks come with the new scan. First, `adopt_show` now makes one `os.scandir` of the approvals folder, and it runs once per level-none claim at every wake (discover.py:169). The folder grows without cleanup. The same module caps its other scan (`MAX_NAMES = 500`, discover.py:242-243), but this plan says "no cap" and states no bound for this scan. Second, `_row_facts` turns every `ApprovalError`, including `row-invalid`, into `adoption_state: None`, the same as "no row" (cli.py:714-718), while `pending-list` reports `adoption-row-invalid` (discover.py:186-188). Damage becomes likelier with round files, and the plan says `_row_facts` is unchanged. This is existing behaviour with a new source.

- Evidence: src/superclaude/cli/issue_pipeline/discover.py:169, :186-188 and :242-243; src/superclaude/cli/issue_pipeline/cli.py:714-718; plan line 45.
- Consequence: State in Task 2 either a bound for the scan or that none is set and why that is acceptable (one scan per level-none claim per wake). State in Task 5 that `stage-status` shows a damaged round history as `adoption_state: None`, the same as no row, while `pending-list` reports `adoption-row-invalid`.
- Source: invariant probe INV-007 and INV-013

### Note: P2-6 (Constraints (plan line 22) and Task 14)

Note: Two checks rest on assumptions nobody verified. First, the launch guard refuses a command line where `issue_pipeline` is followed by `release`, `advance`, `approval_record` or `complete.run` (launch-level-guard.sh:583). The plan's own `-k` examples avoid those words, but a filter such as `-k "release or settled"` on the executor's pytest line would be refused. Second, other test files read `issue.md`, `claim.md` or the contract (tests/commands/test_issue_command.py, tests/core/test_approved_plan_rule_copies.py, tests/cli/test_issue_body_templates.py). Their pins on the edited text were not read (UNVERIFIED), and Task 14's checks are only `make verify-sync` and `make lint` (plan line 213). The wording clash on "settle" is carried in V1-7.

- Evidence: launch-level-guard.sh:583; plan lines 22 and 213; tests/commands/test_issue_command.py; tests/core/test_approved_plan_rule_copies.py; tests/cli/test_issue_body_templates.py.
- Consequence: Add to plan line 22 that the launch guard also refuses `issue_pipeline` followed by `release`, `advance`, `approval_record` or `complete.run`, so `-k` filters must avoid those words. Before Task 12 starts, Read the pins on the edited text in the three named test files, or add their whole folders (tests/commands, tests/core, tests/cli) to Task 14's checks.
- Source: invariant probe INV-012 and INV-016

## Findings block

```findings-v1
{"id": "V1-1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "an old worker terminal still open in the worktree is a foreign agent under H4", "claim": "Task 12's H4/H6 sentence calls the row's own open Dispatch a foreign agent; WORKER-CONTRACT.md:460 and the pinned H4 sentence say the opposite, so H4 sends the handoff to H9 and a person decides. The plan would pin the wrong text."}
{"id": "V1-2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`uv run pytest tests/skills -q` passes, including the exact-copy test", "claim": "The source's final check (the combined tests/issue_pipeline and tests/skills run) is never run whole after Task 1; Task 14 runs only tests/skills."}
{"id": "V2-1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "an explicit `round=2` while round 1 is `reserved`, `uncertain` or `started` gives `round-unsettled`", "claim": "No Task 4 bullet shows an explicit round naming an already-settled round is refused already-started with the folder unchanged; a build that opens a new round for it passes."}
{"id": "V2-2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "The result carries a top-level `round`. Add the new tests first", "claim": "No Task 3 or Task 5 check asserts the top-level round returned by adopt_mark; a build that returns none, or always 1, passes."}
{"id": "M2-1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "a handoff whose Dispatch Orca no longer lists stays unsettled until a person decides", "claim": "Task 13's H10 text makes the settle wait for a worker-list read; the contract (line 458) says settling a cleaned-up handoff must not wait, and an unsettled handoff blocks handoff-create. Source m9 is unpinned."}
{"id": "P2-1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "say where the coordinator reads the Dispatch id after a restart: the run note, else (at level `none`", "claim": "No verb prints the row's Dispatch id and 'exactly one worker-list row' often fails at level none; Task 13 names no source for the handoff levels. A row never settled leaves the original bug in place."}
{"id": "P2-2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "The matched set must be exactly the rounds 2 to max, checked by count and minimum (not by building a range)", "claim": "No Task 2 bullet uses 10 or more rounds; a build that sorts round names as strings (r10 before r2) passes every stated check."}
{"id": "V1-3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Add a small test helper that writes an adoption row of any state and round directly with `_write_row` (line 225)", "claim": "The Task 1 helper is described but not named; its acceptance bullet also says Task 10 uses it while Task 10 builds rows through adopt_mark."}
{"id": "V1-4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "After the retry the folder holds the round-1 file and the `.r2` file only.", "claim": "Read with listdir this check fails on correct code, because the folder also holds the lock file; the intended reading is the adoption files only."}
{"id": "V1-5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a gap, an orphan (for example r3 with no r2)", "claim": "'A gap' means a missing middle round file in Task 2 (row-invalid) and an explicit round above latest+1 in Task 4 (bad-round)."}
{"id": "V1-7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "reword \"settle it by reading `worker-list`\" for an `uncertain` row (line 453)", "claim": "'Settle' is reworded only at contract line 453; H9, the restart clause (line 471) and the three pointer copies keep the old meaning while `settled` is now a row state."}
{"id": "D2-1", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "or is dropped in favour of the pointer to H10", "claim": "Task 12 lets the H4 restatement be dropped while its acceptance bullet requires that it names adopt-mark first."}
{"id": "D2-2", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "settle the row (H10 command) and retry `adopt-create` once", "claim": "H6 does not say what follows the retry, what happens when the settle is refused, or what to do for the other refusal words (row-invalid, lock-held)."}
{"id": "D2-3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "## Task 12: Rewrite H4, H6 and H9 in `WORKER-CONTRACT.md` with tests", "claim": "Task 12 documents --state settled and --round, which Task 5 adds, but depends only on Task 4."}
{"id": "D2-4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "optionally the sentence that the coordinator passes the round from the run note as `--round` to `adopt-mark --state started`", "claim": "The optional H9 sentence adds only a bad-round failure branch and, being optional, cannot be pinned."}
{"id": "P2-3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`reserved` and `uncertain` give `bad-move`; no row gives `no-row`", "claim": "No Task 3 bullet tests started or uncertain marks against a settled latest row, and no Task 9 test replays the composed row-started, settle, retry sequence."}
{"id": "P2-4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and is wired into `adopt_show` in this task so the public reader exercises it", "claim": "The plan never says what adopt_show returns between Task 2 (wires _rounds in) and Task 4 (returns the latest row)."}
{"id": "P2-5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "It makes one `os.scandir` of the folder", "claim": "One unbounded scan per level-none claim per wake, and stage-status shows a damaged round history as no row."}
{"id": "P2-6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Run pytest on whole folders only, with `-k` filters", "claim": "The launch guard also refuses some word pairs in a pytest line, and three other test files read the edited primitives with their pins unread."}
```

## Recommendations

Repair order for the plan (the workflow's Wave 4R applies these on a copy):

- Blocking first: Task 12's H4 and H6 sentence (V1-1), with its pins, the single H4 restatement (D2-1) and the Task 12 dependency (D2-3).
- Then the Medium findings in one pass: the combined test run in Task 14 (V1-2), the explicit settled-round bullet in Task 4 (V2-1), the returned `round` checks in Tasks 3 and 5 (V2-2), the worktree-gone settle sentence in Task 13 (M2-1), the Dispatch id source per level (P2-1) and the 10-round tests in Task 2 (P2-2).
- Notes are reported, not repaired.

## Run notes (grounding gaps)

- Engine: `--t2-engine` requested `panel` (the default), effective `legacy`: the aliases resolve to gateway models (rule D4); `panel_fallback_reason: gateway aliases`.
- Reviewer identity: reviewer 2 (requested haiku alias) self-reported model class "GPT"; identity is `requested-pinned`, not observed; no claim of verified independence is made.
- Executor class: the plan was written by this session (sonnet alias, `executor_class_source: env-heuristic`); sonnet was removed from the reviewer pool (reviewers opus and haiku, N=2), the calibrator was sonnet (disjoint from the reviewers, not from the executor).
- `t2_vendor_diversity: single` (all gateway aliases); warn only.
- The advocates were sonnet-alias agents defending opus and haiku cards; the Variant 2 advocate conceded most disputed points in round 2, so the 100% convergence is partly concession; the invariant probe is the check on that. One grade, M2-1 (note against medium), was decided in the merge as medium.
- Both judge passes wrote their own files; three criteria differed and were reconciled by the orchestrator with one standard for both cards. The judge of pass 2 flagged one sentence inside the base card's V1-1 as wrong; the merge corrected it.
- Evidence validation: the evidence-validator re-read every citation (97 distinct file:line, line-range and plan-line citations, a full re-read although the count is above 20) and dropped none; all 35 inferred-requirement quotes matched their source.md lines. It reported three imprecisions that are corrected in this report: Tasks 2 to 11 do not all change source files (only Tasks 2 to 5 and 10 do), the existing already-started assertions are two (test_approval_record.py:164 and test_start_fault.py:170), and WORKER-CONTRACT.md:484 supports 'released rows stay listed' by implication (the wording now says so). Status is success: no citation was dropped and every wave ran.
- Not checked by the reviewers: the pins in `tests/commands/test_issue_command.py`, `tests/core/test_approved_plan_rule_copies.py` and `tests/cli/test_issue_body_templates.py` on the edited text (P2-6); how real Orca `worker-list` and `terminal list` behave after a Dispatch is released (decides how often the V1-1 and M2-1 stalls occur). No reviewer, advocate or fault-finder ran a test.

## Audit trail

- Output folder: `.dev/reflect/pre-adoptroundfix-20261222221155/` (audit.log, coverage-matrix.md, reflection-card.yaml, calibration-tier1.md, reviewer-briefs/, reviewer-cards/, adversarial/).
- Adversarial artifacts: `adversarial/adversarial/` (diff-analysis.md, debate-transcript.md, invariant-probe.md, base-selection.md, validated-scoring.json, refactor-plan.md, merge-log.md, return-contract.yaml); merged card `adversarial/merged-review-card.md`; `adversarial/merged-verdict.yaml`.
- Tasklist reviewed: `.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/TASK-WF-adoptRoundFix-20261222-220946.md`; spec: `.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-220946/source.md`.

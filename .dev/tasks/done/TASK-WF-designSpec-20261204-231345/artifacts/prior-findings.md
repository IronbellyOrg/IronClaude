# Reflect report: pre-execution review of the regenerated relay-harness plan

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.8
citations_total: 118
citations_revalidated: 118
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

`citations_total` counts 82 cited locations or claims in the merged findings (re-read by the evidence validator) plus the 36 inferred-requirement rows (quote-checked by the orchestrator). `citations_dropped: 2` are two sub-claims the validator found unsupported (M-4, M-13); they were removed, not downgraded. No inferred row failed the quote check. The status is `partial` because items were dropped. This is the second review of the plan: the plan under review is the regenerated package `TASK-WF-designSpec-20261204-180528`, which replaced `TASK-WF-designSpec-20261204-170538` (first review: `.dev/reflect/pre-designSpec-20261204171135/REPORT.md`, 5 blocking, 19 medium, 6 note).

## Verdict

**FAIL: do not run the plan as written.** The merged review has 4 blocking findings, 13 medium and 7 notes. All five blocking defects of the first review are fixed in the text. Four new blocking defects remain: C4's duplicate-window check is replaced by no task (M-1), an old test stays red after Task 2 (M-2), the skip path of the U3 tasks cannot close in the executor's ledger (M-3), and Task 16's `make test` cannot pass after editing a mirrored skill file without updating `plugins/superclaude/` (M-5). The repair route rule gives `regenerate` for four or more blocking findings; a regeneration already ran in this run, so the rule's answer is `escalate`.

- Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-180528/TASK-WF-designSpec-20261204-180528.md` (21 tasks, 6 phases). Spec snapshot: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-180528/source.md` (the design plus a `## Revision 1` section listing the first plan's defects).
- Tier 2 ran: three reviewers on three model aliases, blind calibration of each card, three advocates debating, a fault-finder probe, two scoring judges, a merge agent. Merged card: `.dev/reflect/pre-designSpec-20261204180815/adversarial/adversarial/merged-output.md`.

## Coverage

- Requirement labels in the spec (`U1-R1` to `U3-R5`) do not match the reflect id pattern, so 0 rows were parsed and 36 were inferred: the traceability table, 8 imperative sentences of the design and 10 sentences of Revision 1. Union coverage by the deterministic matcher: 0.6389 (23 of 36); `S_dev_density` 0.3611; `coverage_degraded: parsed-sparse`.
- By hand and by all three reviewers, the 13 rows the matcher left unmapped are covered by a task (INF-023, INF-031 and INF-036 included: the two `covered: false` marks of reviewer 1 and the one of reviewer 3 were wrong or unexplained). The matcher figure is a floor, not the plan's real coverage.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | keepalive 22/10/3 fixtures; string and text-block forms; top-level id only; `is_error`; `ok: false`; quoted body in a non-check call | source.md:436 | mapped to Task 1 |
| INF-002 | stub-suite: 600 s passes, 600.x and negative fail; message without echo passes; echo without message fails; ledger-only and message-only fail (replaces `test_harness.py:675-721`) | source.md:437 | mapped to Task 8 |
| INF-003 | two ids fail; replay counts once; stand-in later pass unchanged; C5 "not exercised"; late second-check fixture reported as outside the window | source.md:438 | mapped to Task 8 |
| INF-004 | brief pin (replaces `test_harness.py:622-642`); push, ack, relay fixture; `unacked_deliveries` pair | source.md:439 | unmapped by matcher; best Task 2 |
| INF-005 | two-message option order; free positive control; `suggestion_relayed` gone | source.md:440 | unmapped by matcher; best Task 10 |
| INF-006 | raising `relay_pass` stub; ticker-disabled observer | source.md:441 | unmapped by matcher; best Task 3 |
| INF-007 | `env_prefix` ledger; `store_path` under default, custom and wrong-override environments; scan of `asks relay` sites; owner-file bytes; C0 fixtures | source.md:442 | mapped to Task 3 |
| INF-008 | the grep in 7.1; collect-only | source.md:443 | mapped to Task 14 |
| INF-009 | docstring phrase pin | source.md:444 | mapped to Task 8 |
| INF-010 | `paid_test_title` and `Suite._terminal` stub: both forms | source.md:445 | mapped to Task 4 |
| INF-011 | command-runner fixture for both captures and the title files | source.md:446 | mapped to Task 7 |
| INF-012 | the six mutation fixtures | source.md:447 | mapped to Task 15 |
| INF-013 | scan green; `make verify-sync`; contract and launch-prompt tests | source.md:448 | unmapped by matcher; best Task 16 |
| INF-014 | a recorded decision, not a test | source.md:449 | mapped to Task 17 |
| INF-015 | `captured-worker-show-1.json` yields its title; pattern accepts and rejects the listed titles; allow-list and read-only tests unchanged; no diff in `relay.py`, `store.py` | source.md:450 | mapped to Task 18 |
| INF-016 | flagged `agent_wait` not `waiting (a)`; fenced stays fenced; frozen stays `waiting (b)`; working stays working; neighbour keeps its label | source.md:451 | mapped to Task 19 |
| INF-017 | flagged ask absent from `_asks`, `_waiting_a` and Shift Brief, present in JSON with `test_session: true`; the one line | source.md:452 | mapped to Task 20 |
| INF-018 | the three shapes; fail-open titles; pending row stays pending; composed classify, JSON, relay with a stub sender | source.md:453 | mapped to Task 21 |
| INF-019 | tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` pass unchanged | source.md:108 | mapped to Task 18 |
| INF-020 | `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py` | source.md:302 | mapped to Task 16 |
| INF-021 | Paid reruns do not start until (a) to (e) pass. | source.md:226 | unmapped by matcher; best Task 17 |
| INF-022 | No rerun to chase a green result; a failure is a finding. | source.md:464 | unmapped by matcher; best Task 15 |
| INF-023 | U3 does not start until the gate in 5.6 passes. | source.md:306 | unmapped by matcher; best Task 17 |
| INF-024 | Printing happens only after both witnesses passed, so a failed case never prints a line that the suite did not accept. | source.md:175 | unmapped by matcher; best Task 5 |
| INF-025 | A failed or incomplete capture means deferred, not "not reproduced" | source.md:367 | mapped to Task 17 |
| INF-026 | `relay.py` and `store.py` have no diff. | source.md:306 | mapped to Task 18 |
| INF-027 | The regenerated check must match only definitions and calls of the removed helpers | source.md:514 | mapped to Task 14 |
| INF-028 | The regenerated paid-rerun task lists both before the run, and the last task of U2 lists both. | source.md:515 | unmapped by matcher; best Task 14 |
| INF-029 | C0 must set `suite.stand_in = False` before its marker worker and its ask exist | source.md:516 | mapped to Task 9 |
| INF-030 | The captures must catch `HarnessError`, write `failed` plus the message into the capture file | source.md:517 | mapped to Task 7 |
| INF-031 | U2 is independent (section 8.1), so its tasks come before the paid rerun | source.md:518 | unmapped by matcher; best Task 17 |
| INF-032 | The plan must port them to the check-envelope shape. | source.md:522 | mapped to Task 2 |
| INF-033 | Each needs a named free fixture. | source.md:523 | unmapped by matcher; best Task 18 |
| INF-034 | the module must set `test_session_reason.__test__ = False`, and tests call it as a module attribute. | source.md:529 | mapped to Task 18 |
| INF-035 | Tests to replace are named, never given by line number, because earlier tasks move the lines. | source.md:531 | unmapped by matcher; best Task 5 |
| INF-036 | each unit is its own branch and pull request from `origin/integration`, and U2's text must not land on the U1 branch. | source.md:528 | unmapped by matcher; best Task 14 |

## Findings

Key: `plan:N` = the plan file line N; `source:N` = the spec snapshot line N. Each finding lists the reviewer ids it came from.

### Blocking (4)

**M-1** `Blocking (Missing)` (from V3:R3-F1, V1:F3, DEBATE:C-003)

- Problem: C4's duplicate-window check `timing.relay_count(...) == 1` after the 90 s wait (`tests/paid/test_terminal_asks_real.py:360-362`) is replaced by no task. Task 12 replaces only `push_seen` and keeps the wait (`plan:161`), and Task 14 deletes `relay_count` and greps for it (`plan:183-186`).
- Consequence: Task 14's grep cannot pass as written. Making it pass means dropping C4's "once" claim or rewriting it without guidance.
- Fix: Task 12 replaces that call with the distinct-id count of the ask's relay messages.
- Citations: `tests/paid/test_terminal_asks_real.py:356-362`, `plan:161`, `plan:183-186`, `source:181`

**M-2** `Blocking (Missing)` (from V2:R2-001, DEBATE:C-007)

- Problem: Task 2 turns `mailbox_arrival` into a wrapper over the new reader and requires `uv run pytest tests/paid -q` to pass (`plan:43-49`), but the old test `test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail` builds a bare `tool_result` with no `orchestration check` call and still asserts `mailbox_seconds == 300.0` (`tests/paid/test_harness.py:681-706`). It is not in Task 2's port list and is replaced only by Task 8 (`plan:112`); Task 6 also changes the stub of this test (`plan:87`), but only its return value.
- Consequence: Task 2's own acceptance check fails until Task 8.
- Fix: Add that test to the Task 2 port list, keeping its assertions, so Task 8 replaces an already green test.
- Citations: `tests/paid/test_harness.py:681-706`, `plan:43-49`, `plan:112`

**M-3** `Blocking (Decision)` (from V1:F1, V3:R3-F2, DEBATE:C-001)

- Problem: The stop rules of Tasks 18 to 21 say "end as complete by decision" (`plan:232`) while their acceptance bullets still demand code and tests (`plan:234-238`, `plan:244-248`, `plan:254-259`, `plan:265-270`; `make lint` and `make test` only in Task 21, `plan:270`). The ledger writes `complete` only with `verdict=compliant` (`ledger.md:60`) and every retry attempt is judged against the original acceptance criteria and ends in `blocked` and a halt (`retry.md:9-14`).
- Consequence: On the skip path, which the gate makes likely, the four tasks cannot be marked compliant and the package cannot archive; the ladder may push the executor to write U3 code the gate did not release. `source:518` and `source:532` ask for a status the ledger can show.
- Fix: Make the first acceptance bullet of each of Tasks 18 to 21 say that when `./artifacts/u3-skipped.md` exists, the only checks are that the file exists and that no U3 file changed, and the remaining bullets do not apply.
- Citations: `plan:232-238`, `plan:244-248`, `plan:254-259`, `plan:265-270`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:60`, `src/superclaude/skills/sc-implement-protocol/refs/retry.md:9-14`, `source:518`, `source:532`

**M-5** `Blocking (Missing)` (from PROBE:INV-001)

- Problem: Task 16 says to edit `src/superclaude/` only and requires `make test` to pass (`plan:205`, `plan:208-209`), but byte-parity tests compare the `sc-git-protocol` skill folder and the `sc-implement-protocol` files against `plugins/superclaude/skills/` (`tests/skills/test_git_protocol.py:305-315`, `tests/commands/test_workflow_command.py:204-220`), and a test pins the `commit-step.md:98` sentence (`tests/skills/test_implement_commit_rules.py:562`). Two of Task 16's seed files, `sc-git-protocol/refs/submodule.md` and `sc-implement-protocol/refs/commit-step.md`, are mirrored there.
- Consequence: A case-(c) fix on either seed turns `make test` red unless the mirror is updated in the same change; `make verify-sync` compares `src/` against `.claude/` only, so it cannot settle V6 as the task says.
- Fix: Add to Task 16 that every edit to a file under `src/superclaude/skills/sc-git-protocol/` or `src/superclaude/skills/sc-implement-protocol/` is copied byte for byte to the same path under `plugins/superclaude/skills/` in the same change, name the two parity tests in the acceptance bullets, and make the V6 check "run the two tests" instead of `make verify-sync`.
- Citations: `tests/skills/test_git_protocol.py:305-315`, `tests/commands/test_workflow_command.py:204-220`, `tests/skills/test_implement_commit_rules.py:562`, `plan:205`, `plan:208-209`

### Medium (13)

**M-4** `Medium` (from V3:R3-F3, V1:F2, DEBATE:C-002)

- Problem: The units run U1 (Tasks 1 to 14), U2 (Tasks 15 and 16), U1 again (Task 17) inside one executor run, and the Constraints say U2's edits are never committed onto the U1 branch (`plan:20`, `source:528`). Only Task 16's acceptance ("on the U2 branch", `plan:209`) and Task 17 ("work on the U1 branch", `plan:219`) mention a branch; Task 15 has no step that sets the U1 work aside, switches to the coordinator-named U2 branch, or stops when none is named. Regraded from Blocking to Medium after the evidence validator: the debate's Blocking rested partly on the claim that the executor only records the starting branch and never switches it (`SKILL.md:132`), which the validator found unsupported; no file shows how the executor behaves between units. The calibrators had suggested Medium (the Constraints state the rule).
- Consequence: If the executor continues from Task 14 without the coordinator acting, U2's skill-text edits land on the U1 branch against the plan's own scope rule and Task 16's `make test` check runs on the wrong branch. Whether it does is unverified.
- Fix: Open Tasks 15, 17 and 18 with a branch check that stops the task as blocked and reports to the coordinator when the current branch is not the one the coordinator named for that unit.
- Citations: `plan:20`, `plan:190-209`, `plan:219`, `source:528`

**M-6** `Medium` (from V2:R2-002, DEBATE:C-008)

- Problem: For the isolated shape of Task 21 the spec says nothing is flagged (`source:384`), but the titled `orca:` row with a matching Run (assuming the fixture's `orca.run` equals the Run in the title, which the spec does not state) meets all three flag conditions of `test_session_reason` (`source:324-328`); the plan states no expected flags for that shape (`plan:265-268`). A spec contradiction inherited by the plan, on the conditional U3 path; V2 and V3 (Round 2) graded it Blocking (Decision), V1 and V3 (Round 1) Medium.
- Consequence: Task 21 cannot satisfy the spec assertion alongside the flag rule until the expected flags of the isolated shape are stated; this sits on the conditional U3 path only.
- Fix: State the expected flags of the isolated shape in Task 21 (transcript row unflagged, titled `orca:` row flagged, no ask hidden, one send).
- Citations: `source:384`, `source:324-328`, `plan:265-268`

**M-7** `Medium` (from V1:F4, V3:R3-F4, PROBE:INV-005, DEBATE:C-004)

- Problem: Task 18 says "confirm that U1 is merged" and then branch itself (`plan:232`), which contradicts the Constraints (the coordinator names every branch, `plan:20`) and has no outcome for "not merged", the normal state right after Task 17 since the executor opens no pull request.
- Consequence: If it runs on a go decision, the test importing `paid_test_title` fails and the retry ladder starts.
- Fix: Say "stop as blocked and report to the coordinator".
- Citations: `plan:232`, `plan:20`

**M-8** `Medium` (from V1:F6, PROBE:INV-004, DEBATE:C-005)

- Problem: The one-run sentence of Task 17 (`plan:219`) is plan text; the executor's retry ladder restarts attempts A3 to A5 from the pre-task snapshot against the original acceptance criteria (`retry.md:11-14`), and its revert moves the `./artifacts/` files the task wrote into a retries folder (`retry.md:221`, `retry.md:231`). If a Task 17 bullet is unmet (for example "the body each case printed" for a halted case) the ladder can re-run the task and spend again. The debate left it open and unverified (V2: Note).
- Consequence: A second paid run of C0 to C6 (about 10 USD or more) if the ladder fires on Task 17.
- Fix: Make the acceptance of Task 17 satisfiable whatever the cases' outcomes (a halted case reports "no body printed"), or run Task 17 as a coordinator step outside the ladder.
- Citations: `plan:219`, `src/superclaude/skills/sc-implement-protocol/refs/retry.md:11-14`

**M-9** `Medium` (from V1:F5, DEBATE:C-006)

- Problem: Task 17 sends an empty `SUPPRESSED` set and a failed capture to "deferred" yet allows "not reproduced in this capture" with no rule between the two words (`plan:219`, `plan:223`); `source:367` and `source:376` conflict.
- Consequence: Every non-go word leads to the same skip, so no action changes.
- Fix: Say which condition gives each word.
- Citations: `plan:219`, `plan:223`, `source:367`, `source:376`

**M-10** `Medium` (from V3:R3-F5, DEBATE:C-009)

- Problem: `tests/paid/test_terminal_asks_real.py` is marked `paid_real` for the whole module (`tests/paid/test_terminal_asks_real.py:38`) and `tests/conftest.py:48-49` skips such tests; Tasks 8, 10, 11 and 13 add free tests that read or drive this module without naming the file (`plan:119`, `plan:142`, `plan:152-153`, `plan:174`).
- Consequence: A free test placed there never runs and also raises the "seven paid cases" count.
- Fix: Name `tests/paid/test_harness.py` for these tests.
- Citations: `tests/paid/test_terminal_asks_real.py:38`, `tests/conftest.py:48-49`, `plan:119`, `plan:142`, `plan:152-153`, `plan:174`

**M-11** `Medium` (from PROBE:INV-002)

- Problem: "About 10 USD, under the caps in `budget.py`" (`plan:22`, `plan:219`) is the sum of `EXPECTED_USD` (`tests/paid/harness.py:60-68`), but a recorded run of C0 alone cost 10.5359 and earlier C0 to C6 runs about 36.9 by the budget's own estimate; admission refuses a case above 22 USD and the hard cap is 25 USD (`tests/paid/budget.py:33-36`).
- Consequence: C5 and C6 may be refused at admission, so Task 17 may not run all seven cases.
- Fix: State the real expected range and the override variables (`IRONCLAUDE_PAID_CAP_USD`, `IRONCLAUDE_PAID_ADMIT_USD`) the coordinator sets, or say a refused case is a finding.
- Citations: `plan:22`, `plan:219`, `tests/paid/harness.py:60-68`, `tests/paid/budget.py:33-36`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/C0.json`

**M-12** `Medium` (from PROBE:INV-003)

- Problem: The exact Task 17 command is one pytest process whose cases wait far beyond the 600000 ms foreground Bash limit [INFERRED: the limit is tool behaviour, no file states it] (C3 sleeps 90 s plus 3 x 300 s, `tests/paid/test_terminal_asks_real.py:275-281`); a foreground kill skips `Suite.teardown` (`tests/paid/harness.py:584-593`) [INFERRED: the skip on kill is not shown in a file].
- Consequence: A killed run leaves the throwaway automation and worktree behind.
- Fix: Say to run the command in the background and wait for it, never to kill it.
- Citations: `tests/paid/test_terminal_asks_real.py:275-281`, `tests/paid/harness.py:584-593`

**M-13** `Medium` (from PROBE:INV-006)

- Problem: Only "switches or credentials not available" stops Task 17; the pre-spend results are recorded "before any spend" but a red `make test` or red free test is not said to stop the spend (`plan:219`). (The spend variables `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` are named in the same task, so that part of the probe's finding was unfounded and is dropped.)
- Consequence: The paid run can start with an unmet pre-spend check.
- Fix: Stop as blocked on any unmet pre-spend check.
- Citations: `plan:219`, `tests/paid/harness.py:539-540`

**M-14** `Medium` (from PROBE:INV-007)

- Problem: "Tests patch `SUPPRESSED`" (`plan:247`, `plan:257`, `plan:265`) depends on how `classify.py` and `report.py` bind it; with `from .testsession import SUPPRESSED` patching the module attribute changes nothing.
- Consequence: The guard tests pass vacuously.
- Fix: Say the modules read `testsession.SUPPRESSED` as an attribute at call time.
- Citations: `plan:247`, `plan:257`, `plan:265`

**M-15** `Medium` (from PROBE:INV-008)

- Problem: In C3 `Suite.relay_pass_summary()` takes the last summary on the shared relay screen (`plan:87`, `plan:149`), but the ticker also fires every 300 s while `stand_in` is true, so a ticker pass can land between the three C3 passes and be read as the last summary.
- Consequence: One pass can be counted as more than one, which falsifies the C3 pass check.
- Fix: Use the screen that `relay_pass()` returns for each pass.
- Citations: `plan:87`, `plan:149`

**M-16** `Medium` (from PROBE:INV-009)

- Problem: The Task 3 (c) scan of `tests/paid/*.py` includes `test_harness.py`, which has no `asks relay` literal today; later free fixtures that spell it (the Task 3 (d) stub, Task 6 screen text, Task 9 transcript) turn the scan red.
- Consequence: Every later `uv run pytest tests/paid -q` fails on the scan once such a fixture lands.
- Fix: Have the scan build the literal in code and exempt fixture files by name.
- Citations: `tests/paid/test_harness.py`

**M-17** `Medium` (from PROBE:INV-010)

- Problem: Task 16's seed list does not match the real scan: `commands/auggie-review.md:134` ("likely exempt") is not a hit, so an `EXEMPT` entry for it would be stale and fail, and `commit-step.md:98` is a hit, so "drop it" leaves Task 15's test red.
- Consequence: Task 15's test fails on a stale entry or on the undropped hit, whichever seed the executor follows.
- Fix: Seed the list from the scan's output, not from the spec's guess.
- Citations: `commands/auggie-review.md:134`, `commit-step.md:98`

### Note (7)

**M-18** `Note` (from V1:F7, V3:R3-F8, DEBATE:C-012)

- Problem: `uv run pytest ... -q` does not list collected names (use `--collect-only`); the relay shell export also carries the ledger assignment (`tests/paid/harness.py:307`); `grep -E` with `\b` and `\(` cannot see names inside a multi-line `import (` list.
- Consequence: Wording and observability only.
- Fix: Use `--collect-only` where a check needs collected names; drop the ledger assignment from the relay shell export as well; grep multi-line import lists with a pattern that spans lines.
- Citations: `tests/paid/harness.py:307`, `pyproject.toml:112-116`, `plan:186`, `plan:237`

**M-19** `Note` (from V3:R3-F6, DEBATE:C-010)

- Problem: Task 7's acceptance bullet "written by the helper that owns it" names no helper (`plan:97`, `plan:102`); the behaviour (one note line per first-time gate) is stated.
- Consequence: Wording only.
- Fix: Name the helper in the bullet.
- Citations: `plan:97`, `plan:102`

**M-20** `Note` (from V2:R2-003, DEBATE:C-013)

- Problem: No inferred row represents rejecting non-string subject, type or body or excluding timestamp-less messages (`source:137`); Task 1 covers them through its seven reader steps (`plan:31`).
- Consequence: Inventory granularity only.
- Fix: Add these obligations to the inventory and link them to Task 1.
- Citations: `source:137`, `plan:31`

**M-21** `Note` (from PROBE:INV-011)

- Problem: The attempt-3 transcript Task 1 builds its fixtures from has no path in the plan; it exists under `.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/attempt-3/transcripts/` and its shape matches the spec.
- Consequence: Low risk: the executor must find the file itself.
- Fix: Name that path in Task 1.
- Citations: `.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/attempt-3/transcripts/`, `plan:31`

**M-22** `Note` (from PROBE:INV-012)

- Problem: `Suite.notes` and `Suite.halted` are not dataclass fields (`tests/paid/harness.py:221-244`); `print_relay` writes `notes["relay_message"]` and Task 7 asserts `suite.halted` stays empty, so free tests that build a bare `Suite` must set both.
- Consequence: A free test that builds a bare `Suite` raises `AttributeError`.
- Fix: Say in Tasks 7 and later that bare-`Suite` tests set `notes` and `halted`.
- Citations: `tests/paid/harness.py:221-244`

**M-23** `Note` (from PROBE:INV-013)

- Problem: Task 4's "the harness does not import product sweep code" is false today (`tests/paid/harness.py:39`, `tests/paid/timing.py:16`); the DD-10 reason (U1 cannot import U3 code that does not exist yet) still holds.
- Consequence: A stated rule that is wrong; the decision it supports is unaffected.
- Fix: Restate the rule as the DD-10 reason.
- Citations: `tests/paid/harness.py:39`, `tests/paid/timing.py:16`, `plan:67`

**M-24** `Note` (from V1:unmapped_rows_reviewed, V2:unmapped_rows_reviewed, V3:unmapped_rows_reviewed, DEBATE:S-004, DEBATE:A-003)

- Problem: INF-023 and INF-031 are covered (`plan:232`, phase order); INF-036 is covered in substance (`plan:20`) with its defect graded as M-4; reviewer 2's model identity is unknown; the three cards were primed by one first card carrying candidate findings (stop rule, branch crossing, grep portability), so their agreement on those weighs less.
- Consequence: Corrects two `covered: false` rows (V1 INF-023, INF-031) and one unexplained `covered: false` (V3 INF-036); no task change.
- Fix: None needed beyond reading the findings above with this weight.
- Citations: `plan:232`, `plan:20`

## Recommendations

### Recommendation R-1: Replace C4's duplicate-window check in Task 12 (M-1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261204-180528/TASK-WF-designSpec-20261204-180528.md` (Task 12, line 161; Task 14 grep, line 186)
- **Change:** Replace `timing.relay_count(...) == 1` after the 90 s wait with the distinct-id count of the ask's relay messages.
- **Verifier:** Task 14's grep returns no hit and `uv run pytest tests/paid -q` passes.
- **Linked findings:** M-1
- **Priority:** P0

### Recommendation R-2: Port the old mailbox fixture in Task 2 (M-2)

- **File:** same plan file (Task 2, lines 43-49)
- **Change:** Add `test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail` to Task 2's port list, keeping its assertions.
- **Verifier:** `uv run pytest tests/paid -q` passes right after Task 2.
- **Linked findings:** M-2
- **Priority:** P0

### Recommendation R-3: Give the skip path of Tasks 18 to 21 a checkable acceptance (M-3)

- **File:** same plan file (Tasks 18 to 21, lines 232-270)
- **Change:** Make the first bullet of each task say that when `./artifacts/u3-skipped.md` exists only that file and an unchanged U3 tree are checked.
- **Verifier:** Re-read the four tasks; each opens with the skip-path bullet, ahead of the branch and merge checks of M-4 and M-7.
- **Linked findings:** M-3
- **Priority:** P0

### Recommendation R-4: Cover the plugin mirror in Task 16 (M-5)

- **File:** same plan file (Task 16, lines 205-209)
- **Change:** Copy every edit under `src/superclaude/skills/sc-git-protocol/` or `src/superclaude/skills/sc-implement-protocol/` byte for byte to `plugins/superclaude/skills/`, name the two parity tests, and replace the `make verify-sync` V6 check by running them.
- **Verifier:** `uv run pytest tests/skills/test_git_protocol.py tests/commands/test_workflow_command.py tests/skills/test_implement_commit_rules.py -q` and `make test` pass.
- **Linked findings:** M-5
- **Priority:** P0

### Recommendation R-5: Close the execution gaps around Task 17 and the unit hand-offs

- **File:** same plan file (Tasks 15, 17, 18)
- **Change:** Add branch checks that stop as blocked (M-4, M-7); make Task 17 satisfiable whatever the cases' outcomes or a coordinator step (M-8); state the verdict-word rule (M-9), the real cost range and cap overrides (M-11), a background run (M-12) and the stop on an unmet pre-spend check (M-13).
- **Verifier:** Re-read Tasks 15, 17 and 18 after the edit.
- **Linked findings:** M-4, M-7 to M-9, M-11 to M-13
- **Priority:** P1

### Recommendation R-6: Fix fixture and test placement gaps

- **File:** same plan file (Tasks 3, 6, 8, 10, 11, 13, 16, 21)
- **Change:** Name `tests/paid/test_harness.py` for the free tests (M-10), state the expected flags of the isolated U3 fixture (M-6), bind `SUPPRESSED` as a module attribute (M-14), use the screen `relay_pass()` returns (M-15), make the scan build its literal and exempt fixtures (M-16), seed the EXEMPT list from the scan (M-17).
- **Verifier:** Each named fixture is in a task's acceptance bullet and `uv run pytest tests/paid tests/skills -q` passes.
- **Linked findings:** M-6, M-10, M-14 to M-17
- **Priority:** P1

### Recommendation R-7: Fix wording notes

- **File:** same plan file
- **Change:** Apply M-18 to M-23 (collect-only for names, helper name, inventory rows, the transcript path, bare `Suite` attributes, the import rule).
- **Verifier:** Re-read after edits; no new test required.
- **Linked findings:** M-18 to M-24
- **Priority:** P2

## How the review was run, and what it did not check

- Tier 2 was forced by the parsed-sparse rule, three domains (tests, code, docs) and a calibrated confidence of 0.48 on the first card. Reviewers 1 to 3 ran on the sonnet, haiku and opus aliases (`claude-gw-tier1b`, unknown for reviewer 2, `claude-gw-tier1a`); all are gateway-routed Anthropic models, so vendor diversity is single (warn only). The three blind calibrators all ran as the opus class, which reviewer 3 also used, so `calibrator_diversity` is `degraded`.
- The same session wrote the plan, the first card and this run's briefs. All three briefs carried the same first card with candidate findings (stop rule, branch crossing, grep portability), so the reviewers' agreement on those findings weighs less (debate point A-003). The findings that stand on their own evidence are M-1, M-2 and M-5 (not in the brief), checked against the repo by the orchestrator or the evidence validator.
- Adversarial result: base variant V3 (combined score 0.8243 against 0.7679 and 0.7285). 13 of 16 winner-bearing debate points had a 2-of-3 majority, but five HIGH invariants were unaddressed, so the adversarial status is `partial`. The Round 2 rebuttals ran in parallel, not one after another. The judge identity was not verified as a different model from the debaters.
- Grades follow the rule that Blocking needs a named decision, required step or safety boundary. M-4 (branch hand-off) was Blocking in the debate and was regraded to Medium after the evidence validator found that its key premise (`SKILL.md:132`) is not in the file; the calibrators had said Medium. M-8 (retry ladder against the one-run sentence) is graded Medium and stays open: the executor's behaviour was read from its reference text, not run.
- Not run: any test, the plan itself, or the paid command. M-11 and M-12 rest on recorded runs and file content; the foreground Bash limit and the effect of a kill are marked `[INFERRED]`.
- The evidence validator could not write its report (read-only tools); the orchestrator wrote `.dev/reflect/pre-designSpec-20261204180815/artifacts/evidence-validation.md` from its return. Two unsupported sub-claims and six line numbers it flagged were corrected in the merged card.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 118` = 0.00


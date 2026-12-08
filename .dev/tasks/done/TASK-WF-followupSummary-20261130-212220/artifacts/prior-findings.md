# Reflect report (UC-1, pre-execution): plan TASK-WF-followupSummary-20261130-211104

Status: partial. Tier 2 ran with 2 reviewers. Blind calibration, the adversarial merge and the evidence-validator agent were NOT run (advisory pass; see "What did not run"). The orchestrator read the cited files itself and graded the findings below. merge_method: none (no merge was claimed).

Plan: ./TASK-WF-followupSummary-20261130-211104.md (package .dev/tasks/to-do/TASK-WF-followupSummary-20261130-211104/)
Spec: ./source.md
Reviewers: reviewer-1 (analyzer, opus slot, self-reported claude-gw-tier1a[1m]); reviewer-2 (qa, haiku slot, self-reported GPT-5.2 while pinned to the haiku slot)
Raw reviewer replies were returned as text by read-only agents and are summarised in this report; they were not saved as separate files.

finding_counts: {blocking: 3, label_high: 0, medium: 7, note: 3}

Grading notes: reviewer 2 graded five findings blocking (labels MEDIUM). The orchestrator regraded QA-3, QA-4 and QA-5 to Medium: reviewer 1 checked QA-3 and found the per-veto negative controls present in Task 3 and Task 5; QA-4 (staging `.dev/tasks`) and QA-5 (pull request body wording) are steps the later commit and pull request commands own, so correcting them changes no number, check or behaviour the plan rests on.

## Blocking findings

### F1 (Blocking (Missing)): nothing reduces a raw terminal capture to the current screen

Reviewers 1 (F1) and 2 (QA-2) found this independently.
Task 2's `classify` vetoes a send when the screen shows `esc to interrupt`, a thinking line, or a permission or person prompt. Task 3 feeds the raw `halt-before.pty` capture, and Task 5 the live pty buffer, as "the screen". The capture still holds frames the CLI later erased with escape sequences (the API-key prompt, the trust-folder prompt, `Flowing…`, `esc to interrupt`); only the final frame shows `API Error` and an empty prompt. No task says how to turn a byte stream into the current screen, and Task 2 allows only the standard library. Searching the stripped text as written blocks the halt case as busy, so Task 3's `detected at +10 min` check and every Task 5 detection fail; the busy capture has the same old frames, so the implementer would tune a rule to one fixture.
Evidence: plan lines 40, 43, 51, 54; `.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/halt-before.pty:18-23, 31-41, 50, 53, 58-59`; `failover-inflight.pty:50, 53`.
Needed: Task 2 states one method for the current screen (replay the byte stream through a small standard-library handler that applies the clear-screen, erase-line and cursor-movement sequences, or take only the text after the last clear or redraw marker) and an acceptance line that the method on `halt-before.pty` yields a screen with the `API Error` block, an empty prompt and no `esc to interrupt`, and on `failover-inflight.pty` yields a screen that still shows `esc to interrupt`.

### F2 (Blocking (Decision)): the real-CLI acceptance line bans input the same task requires

Reviewers 1 (F2) and 2 (QA-1) found this independently.
Task 5 tells the test to answer the first-run prompts "as in screen_probe.py", which types `1\r`, `y\r`, `\r` and `y\r` into the pty. Its acceptance line says the real CLI "never receives input before `classify` returns `S12`". The launch recipe has no initial prompt argument, so the first request could only be made by typing it, which is more input before S12. The acceptance check cannot be met as written; with the first-run answers it fails, and without them no request happens.
Evidence: plan lines 75, 81; `.dev/issues/901/evidence/screen_probe.py:100, 112-123`.
Needed: limit the ban to coordinator input (the retry message and anything the coordinator sends), name the test-setup answers as setup input that is allowed, and pass the first prompt as a launch argument as the probe does.

### F3 (Blocking (Decision)): the sent message is compared with a template that still holds a placeholder

Reviewer 1 (F3).
Task 5 asserts "the message equals the contract's fenced text". The fenced text is `[coordinator API-error recovery <incident>] Your last turn ended on an API error. ...` (a template). Task 2 derives an incident id from the error record's uuid and the contract says the incident is identified by its terminal error event. If the coordinator fills the id the check fails; if it sends the template unchanged the check passes while the worker receives a literal `<incident>` with no incident id.
Evidence: plan lines 40, 75; `src/superclaude/core/WORKER-CONTRACT.md:177, 182`.
Needed: the check compares the sent text with the fenced template after replacing `<incident>` with the incident id (the uuid of the error record), and fails if the sent text still contains `<incident>`.

## Medium findings (follow-up candidates; no fix pass; the implementer applies them while building)

- F4 (reviewer 1): Task 2/3 send "stale or unknown" evidence to `S11-unknown`, but a young transcript or "W not yet reached" is fresh evidence that the worker is not yet due. Use a distinct not-due state; keep S11 for unreadable or missing evidence and report it through L5 (WORKER-CONTRACT.md:122-123, 132, 174); add one test for truly unknown evidence.
- F5 (reviewer 1): the "evidence age under 5 minutes" case needs a later transcript entry that does not move last semantic progress; the plan does not say which entry or whether it counts, so the expected detection minute (+15 or +20) is undefined (WORKER-CONTRACT.md:116, 176).
- F6 (reviewer 1): the real-CLI recipe differs from the fixture probe: no `--ax-screen-reader`; the fake gateway counts every request where the probe answered `count_tokens` separately; no deadline, so a changed screen hangs the suite (`screen_probe.py:34-38, 100, 109`).
- F7 (reviewer 1): the simulated clock and the stand-in worker's transcript timestamps are not tied together; wall-clock entries against a simulated `now` give negative or two-day-off ages.
- QA-3 (reviewer 2, regraded): no explicit mutation-style negative control for the S12 eligibility veto in Task 5 (Task 3 per-case negatives exist).
- QA-4 (reviewer 2, regraded): no acceptance line for staging `.dev/tasks` (project rule), only for not staging `.claude/`.
- QA-5 (reviewer 2, regraded): the pull request body wording requirement (disclose simulated coordinator, simulated clock, scripted gateway, scripted OK) is not carried to the later pull request step.

## Notes

- F8: `halt-after.pty` is copied in Task 1 but no task reads it.
- F9: Task 6's drift test lists three edits but checks two; "sweep spacing of at most 5 minutes" should read "no more often than once every 5 minutes" (WORKER-CONTRACT.md:104, 113).
- QA-6: coverage matrix rows INF-001 and INF-006 omit the 10/5/5-minute timing span and the dummy-credentials/no-network span; matrix source line numbers are stale (the spec has 38 lines, not the 57 the brief said).

## Checked, no defect (both reviewers)

Timing C3: 10 and 15 minutes both follow from the contract; both start points (error at 21:51:43.450Z or prompt at 21:51:43.311Z) give detection at +10 (WORKER-CONTRACT.md:104, 115-117, 176). Run-notes-before-send refusal (C4) is in Task 2 and Task 5. Drift test (C5) can be met with a module-level path and `monkeypatch.setattr`, as `tests/skills/test_worker_contract.py:19, 852-853, 1172-1189` do. Retained transcript line 11 is the error record. `make lint` exists and is not `--fix`. No numbered or checkbox lines in the plan. The scope limits are carried (tests only, no proxy or observer change, honest labels).

## What did not run

Blind calibration (the confidence-calibrator agent), the sc-adversarial merge and the evidence-validator agent were not run. The orchestrator re-read the cited plan, contract and fixture lines directly instead. The reflect pass is advisory; the blocking findings above drive Wave 4R.

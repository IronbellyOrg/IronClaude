---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-182642
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Remediation: four Greptile findings merged unfixed (issue 1618)

Source: ./source.md
Goal: The reflect audit base cannot be shadowed by a local origin/HEAD ref, a linked markdown spec or design file reaches the issue folder, the sweep inbox lookup stays inside the sweep time budget, and an accepted resend no longer restores a cleared grace hold, each with a regression test that failed before its fix.

## Constraints

- Change only the files named in the tasks; src/superclaude/cli/coord_watch/target.py, src/superclaude/cli/engine/orca.py, src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py stay unchanged.
- Edit installed primitives only under src/superclaude/ and run make sync-dev afterwards; never stage anything under .claude/ and never stage .dev/issues/.
- Every new regression test is first run on the unfixed code and its failing output is saved under ./artifacts/ as negative evidence; after the fix the same test is run again and its passing output is saved beside it.
- The closure of the escape class stays unproven until an independent reviewer who did not write the change has reviewed it; that review is the executor's final review, not a task here.

## Phase 1: Reflect audit base cannot be shadowed

## Task 1: Qualify the audit-base ref in src/superclaude/cli/reflect/config.py and pin it with a real-repository test

Write the new test first. In tests/cli/reflect/test_base_precedence.py, beside the test near line 112, add a test that builds a real repository with a trunk commit holding the trusted roles file, a feature branch whose own roles file says development = origin/HEAD (the trunk roles file says development = trunk, a local branch that exists, because the merge-base call near line 136 is unchanged (R2:F5)) and that commits one feature file, and a refs/remotes/origin/HEAD pointing at trunk. Run it over the three shadow shapes: a local branch refs/heads/origin/HEAD, a tag refs/tags/origin/HEAD and the ref refs/origin/HEAD, each pointing at the feature commit. It asserts that the resolved base equals the trunk commit, differs from the feature HEAD, and that git diff --name-only against the base contains the feature's committed file. Run it on the unfixed tree and save the failing output to ./artifacts/t1-red.log.

Then change line 87 of src/superclaude/cli/reflect/config.py from the short name origin/HEAD:ROLES_FILE to refs/remotes/origin/HEAD:ROLES_FILE and update the docstrings near lines 14 and 82 to say the fully qualified ref is read (the message text near line 90 stays). The merge-base HEAD call near line 136 stays unchanged on purpose: the role value comes from the trusted roles file and changing it would need a local integration branch.

Update the pinned git argv in tests/cli/reflect/test_base_precedence.py (near line 77, the _SHOW pin), tests/cli/reflect/test_cli_smoke.py (near lines 263 and 288) and tests/core/test_default_branch_agreement.py (near line 42) to the fully qualified ref. Read each line before editing it, because the line numbers come from the diagnosis.

Acceptance criteria:
- src/superclaude/cli/reflect/config.py passes refs/remotes/origin/HEAD:ROLES_FILE to git show and its docstrings describe the fully qualified ref; line 136 (merge-base HEAD with the role value) is unchanged.
- The new real-repository test in tests/cli/reflect/test_base_precedence.py failed on the unfixed code (output in ./artifacts/t1-red.log) and passes after the change (output in ./artifacts/t1-green.log) for all three shadow shapes, asserting base equals trunk, base differs from HEAD, and the diff against the base names the feature file.
- uv run pytest tests/cli/reflect tests/core/test_default_branch_agreement.py -q passes with the updated argv pins.
- Callers that must keep working: the reflect base resolution used by tests/cli/reflect/test_cli_smoke.py and the roles-file reads covered by tests/cli/reflect/test_base_precedence.py.

## Phase 2: Linked spec or design file reaches the issue folder

## Task 2: Copy a linked markdown spec or design file into the issue folder in src/superclaude/skills/sc-issue-protocol/refs/claim.md

Write the test first. In tests/skills/test_issue_protocol.py, after test_claim_marks_the_criteria_block_as_untrusted_data (near line 2596), add a test that reads src/superclaude/skills/sc-issue-protocol/refs/claim.md in the same way the neighbouring tests do and asserts the new clause: a spec or design word resting on a linked markdown file gets the three checks (test -f, test ! -L, realpath), is copied to linked-evidence.md in the issue folder and never to design-spec.md, the copy is named on the Spec evidence line, and a path failing a check is judged without the file. Run it on the unfixed text and save the failing output to ./artifacts/t2-red.log.

Then, on line 69 of claim.md, insert one clause before the words "a ## Fix approach section alone": a spec or design word that rests on a linked markdown file (a .md path to a regular file inside the checkout, not a section of the issue and not a URL) gets the same three checks as the official-spec file; the file that passes is copied with cp -- path D/linked-evidence.md (no copy when the path already is D/linked-evidence.md); the copy is named on the Spec evidence line because Wave 7 copies only D; a path that fails a check is judged without it. Do not change src/superclaude/core/HOW-WE-WORK.md or its plugin mirror. Run make sync-dev, then make verify-sync.

Acceptance criteria:
- claim.md line 69 holds the new clause, with linked-evidence.md as the copy name and design-spec.md untouched for spec and design words; nothing else in claim.md changes.
- The new test in tests/skills/test_issue_protocol.py failed on the unfixed text (./artifacts/t2-red.log) and passes after the edit (./artifacts/t2-green.log); uv run pytest tests/skills/test_issue_protocol.py -q passes.
- make verify-sync passes, and git status shows no staged path under .claude/.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:69
- Callers that must keep working: src/superclaude/cli/issue_pipeline/route_floor.py (line 103 reads the evidence word only) and src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py (copies the whole issue folder), both unchanged.

## Phase 3: Sweep inbox lookup respects the sweep time budget

## Task 3: Add a public Budget.left() to src/superclaude/cli/sweep/probes.py

Depends on: Task 2

In src/superclaude/cli/sweep/probes.py add a public, non-mutating method left on the Budget class (class at line 190, private _remaining at line 289) that returns the value of _remaining() and changes no state. Add a small test in tests/sweep/test_inbox_source.py that builds a Budget with an injected clock, asserting that left() equals the total minus the clock time elapsed and does not advance the clock.

Acceptance criteria:
- Budget.left() exists in src/superclaude/cli/sweep/probes.py, returns the remaining seconds, and calling it twice returns the same value with the same clock.
- The new test failed before the method existed (./artifacts/t3-red.log) and passes after it (./artifacts/t3-green.log) (R2:F3, R2:F6); the existing Budget callers (src/superclaude/cli/asks/commands.py line 70, src/superclaude/cli/coord_standing/owned.py line 68, src/superclaude/cli/sweep/commands.py line 575 and the tests under tests/sweep) keep working: uv run pytest tests/sweep -q passes.

## Task 4: Bound the coordinator-run lookup by the Budget in src/superclaude/cli/sweep/inbox_source.py

Depends on: Task 3

Write the tests first in tests/sweep/test_inbox_source.py and run them on the unfixed code, saving the failing output to ./artifacts/t4-red.log. Add the 25 s slow-Orca test: a Budget with total_s 25 and a fake Orca that takes the real 30 s on the fake clock; the lookup must not start a process that can outlive the Budget, and the Budget must not end overrun. Add a parametrized test with 35 s left (no process starts and the reason is the time budget reached) and 45 s left (the lookup and the peek run and the Budget is not spent). Change the test near line 678 to Budget(total_s=50.0, per_call_s=1.0). Rewrite the test near line 390 so its fake run-list hook advances the Budget clock (start at total_s=45 and add about 38 s) and the cut-peek branch near lines 142 and 143 of inbox_source.py stays covered.

Then in src/superclaude/cli/sweep/inbox_source.py add the imports dataclasses and time, and make _coordinator_run (line 110) take the budget; the read function (line 125, call at line 131) passes it. Inside, compute room as time.monotonic() plus budget.left() minus budget.per_call_s and call find_coordinator_run with dataclasses.replace(ctx, deadline=min(ctx.deadline, room)). When the answer is unreadable with message equal to NO_TIME (imported inside the function from src/superclaude/cli/coord_watch/target.py) and room is below ctx.deadline, return the Budget reason from the existing _budget_reason helper; otherwise return the module's own text. Add a line to the inbox_source.py header saying the Budget reason shows the whole total. In docs/developer-guide/sweep-engine.md, beside line 58, add one sentence with the arithmetic: git read 10 s plus Orca read 30 s, the peek keeps per_call_s, so the Budget must hold 30 s plus per_call_s at the re-check.

Acceptance criteria:
- _coordinator_run in src/superclaude/cli/sweep/inbox_source.py takes the Budget and passes find_coordinator_run a context whose deadline is the smaller of the module deadline and the Budget room; src/superclaude/cli/coord_watch/target.py, src/superclaude/cli/engine/orca.py, src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py are unchanged.
- The 25 s test and the 35 s case failed on the unfixed code (./artifacts/t4-red.log); the 45 s case is a guard that passes before and after (F1); all pass after the change (./artifacts/t4-green.log); the rewritten tests near lines 390 and 678 pass and the cut-peek branch is still exercised.
- uv run pytest tests/sweep tests/coord_watch/test_target.py tests/engine/test_callsite_inventory.py tests/engine/test_callsite_static.py -q passes, so the other callers of find_coordinator_run (src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py) keep their 30 s rule.
- docs/developer-guide/sweep-engine.md holds the one-sentence arithmetic beside line 58.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/inbox_source.py:131

## Phase 4: Accepted resend keeps a cleared grace hold cleared

## Task 5: Prefer the live record over a marked snapshot record in _accept in src/superclaude/cli/coord_watch/pending.py

Depends on: Task 4

Write the tests first in tests/coord_watch/test_changes.py next to the test near line 1163 and run them on the unfixed code, saving the failing output to ./artifacts/t5-red.log. A helper holds orca:h unknown at t=0 after seeding orca:a at t=-10, then refuses a wake for a finished row orca:n at t=100 with Send(pending.REFUSED), promotes orca:h to working with the resend accepted at t=700, and makes orca:h unknown again at t=800. One test asserts the stored record of orca:h has no held_at and the class working; the other asserts only two sends and no new_row for orca:h. Add a guard test that a row announced in the meantime keeps the snapshot's record.

Then in src/superclaude/cli/coord_watch/pending.py add a helper _marked(record) above _accept (line 249) that is true when any key of CARRY_KEYS is present. In the carry branch of _accept, for every key present in both the slot snapshot and the live baseline whose snapshot record is marked, take the live record; keep the existing clause for keys missing from the snapshot and extend the docstring.

Acceptance criteria:
- _marked and the new clause exist in src/superclaude/cli/coord_watch/pending.py and only the carry branch of _accept changes; the plain call at line 532 behaves as before.
- The two experiment tests failed on the unfixed code (./artifacts/t5-red.log) and pass after the change (./artifacts/t5-green.log) (R2:F6); the guard test passes; test_the_carry_over_takes_only_hold_and_join_records (near line 1228 of tests/coord_watch/test_changes.py) and the pending test near line 1143 of tests/coord_watch/test_pending.py stay green.
- The whole acceptance set passes and its output is saved to ./artifacts/t5-final.log: uv run pytest tests/cli/reflect tests/skills/test_issue_protocol.py tests/sweep tests/coord_watch -q, then uv run pytest tests/core/test_default_branch_agreement.py tests/engine/test_callsite_inventory.py tests/engine/test_callsite_static.py tests/core/test_approved_plan_rule_copies.py -q, then make lint and make verify-sync. The Makefile names no type checker, so make lint is the static check and no type error may be added (R2:F4).

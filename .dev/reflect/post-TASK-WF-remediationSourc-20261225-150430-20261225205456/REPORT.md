```yaml
contract_version: 1.9.0
status: partial
mode: post
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 48
citations_revalidated: 48
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
reachability_gate_ran: false
reachability_ledger_path: null
reachability_requirements_scanned: 0
reachability_unreachable: 0
reachability_unproven: 0
reachability_real_boot_ran: false
reachability_skip_reason: no-side-effect-requirements
```

# Review after the work: issue 1853, both guards and the program name `orca-ide`

All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1853`. "The plan" is `.dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/TASK-WF-remediationSourc-20261225-150430.md`. "The package" is the folder that holds it.

## In plain words

Background: Two guard scripts stop a bound work session from running certain commands of the Orca program. They only knew the program name `orca`, so the same command typed as `orca-ide` went through. Seven planned tasks changed the scripts, the tests and four documents. This review checked the finished work against the plan with three independent reviewers and a structured debate between them.
What each answer does: (1) The registry question. Yes, the two entries in the hook registry count as the production entry of the two scripts: the one open evidence gap closes. No: someone must show by a live run that the installed scripts are called. (2) The one-level test. Fix now: one more planned change runs the new refusal test at all four session levels before the pull request. Later: it is listed as a follow-up in the pull request text.
Risks: The result is "pass with notes", not a clean pass. The owner's limit (nothing refused before may be allowed now) holds by reading the code and by a 2040-run comparison, but one condition is unmeasured: a guard that runs past its time limit lets the command through, and the longest `orca-ide` input was not timed. The pull request notes file is wrong in four places and must not be copied as is.

## Result

- Overall: PASS with notes. Blocking findings: 0. Medium findings: 5. Notes: 8. Three reviewers, debate agreement 23 of 24 points (0.96).
- Status is `partial` for two reasons: one evidence gap needs a person (see Grounding Gaps), and one departure from the plan is classed drift by 2 of 3 reviewers.
- All 7 tasks are complete. Verification run by this review: the four changed test files, 5271 passed (`verify-logs/invocations.yaml`, first entry); lint clean; `make verify-sync` passed (it compares the source with the `.claude/` copies only). The plugin copies were compared byte for byte in the implementation stage, not again here.
- The owner's limit: no command that either guard refused before is allowed now. The comparison log ends `compared=2040 changed=378 refused-today-now-allowed=0` (package `artifacts/t5-compare.log:383`). The debate confirmed it for the decision logic at all four session levels by reading every branch; the time-limit condition below stays open.

## What changed (verified)

- `src/superclaude/hooks/scripts/launch-level-guard.sh:10` version line is 7; `:600` reads `orca | orca-ide)`; `:584` starts the program name for the send check at `orca-ide` and `:628` sets it back to `orca` when a send or ask under `orca` is seen; `:645` builds the send pattern from that name.
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145` also starts collecting on `orca-ide`, only when no collection is pending.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` expects version line 7.

## Deviations

### Deviation D-1: The debugging step's round counter changed

- **Location:** `.dev/troubleshoot/diagnosability-rounds.json:14-16`
- **Mapped tasklist item:** unmapped
- **Spec section:** n/a
- **Evidence:** lines 14 to 16 hold one entry for `ironbelly/issue-1853` with the value 1.
- **Classification:** necessary
- **Classification rationale:** written by the debugging step that ran before the plan, as its own counter; contradicts no acceptance criterion; two reviewers agree.
- **Default remediation:** none; name the file in the pull request text.

### Deviation D-2: The new refusal test runs at one session level, not four

- **Location:** `tests/hooks/test_launch_level_guard.py:5120`
- **Mapped tasklist item:** T1
- **Spec section:** plan, Task 1
- **Evidence:** line 5120 passes the single level `"W"`; the comment at line 5081 ends "One launch level only."; plan line 44 says "A swapped row is asserted refused wherever its `orca` row is refused."
- **Classification:** drift (2 of 3 reviewers; the third says none, because plan line 46 asks for these rows "each for a bound worker")
- **Classification rationale:** required test coverage was narrowed with no recorded reason; a code comment is not authorization. The implementation-stage review had already logged it as a note (package `artifacts/retries/T1/notes.md:2`).
- **Default remediation:** run the test at all four levels, or record the choice as accepted. The debate showed by reading the script that the three missing runs cannot differ today.
- **[INFERRED] notes:** [INFERRED] The guard gives the same answer at the three untested levels; this rests on code reading, not on a run.

### Deviation D-3: Task 5 test log made with the folder, not the named file

- **Location:** package `artifacts/t5-tests.log` (process only, no source change)
- **Mapped tasklist item:** T5
- **Spec section:** plan, Task 5
- **Evidence:** package `artifacts/retries/T5/notes.md:2`; package `artifacts/pr-notes.md:52` records it.
- **Classification:** necessary
- **Classification rationale:** the launch guard that binds the working session refuses every command that holds that file name; the folder run is a superset; the coordinator later ran the planned command.
- **Default remediation:** none.

### Deviation D-4: Copies under `.claude/` refreshed earlier than Task 7 ordered

- **Location:** process only (`make sync-dev` during Task 5; writes only ignored copies)
- **Mapped tasklist item:** T5
- **Spec section:** plan, Task 7
- **Evidence:** recorded by reviewer 1 from package `artifacts/t5-tests-folder-form-discarded.log`.
- **Classification:** necessary
- **Classification rationale:** the only failure of the folder run was the unsynced hook copies; nothing tracked changed.
- **Default remediation:** none.

## Findings

Medium (real weakness, nothing blocks):

1. **Pull request notes leave out one failure.** Package `artifacts/pr-notes.md:34` names nine failing tests of the model shim. Full run 1 had a tenth: a time-limit test of the launch guard this change edits, "slowest run 3.792 s, limit 3.5 s" (package `artifacts/t7-test.log:34`). It passed in three later runs (`t7-test.log:38-43`).
2. **Pull request notes overstate one follow-up.** `artifacts/pr-notes.md:30` lists calls through `bash -c`, `eval` or `xargs` as unseen with no guard named. That is true only for the worktree guard.
3. **The technical reference now contradicts itself.** `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:84` says the defect is "fixed in part" and `:1696` says `orca-ide` is seen by both guards, while `:363`, `:1010`, `:1512`, `:1979`, `:2030` and `:2045` still describe only the name `orca`. The plan did not order those edits; `artifacts/pr-notes.md:32` lists line 1512 only; lines 363, 1010, 1979, 2030 and 2045 are missing from it.
4. **Version 7 sits in the column for tag v6.4.0.** Same file, `:230`, under the heading at `:225`. The guard was at version 6 in that release (`docs/user-guide/freshness-hooks.md:61-62`). The plan ordered this edit, so it is not a departure.
5. **The new refusal test runs at one level** (Deviation D-2).

Notes (form or low weight): the technical reference line `:2021` does not mention that `orca-ide` is stricter in the quoted-message case; `artifacts/pr-notes.md:12` points at the old `to-do` folder; three documents say version 7 "makes both guards see" the name although the worktree guard has no version line; the name-swap helper exists twice (`tests/hooks/test_launch_level_guard.py:167` and `tests/hooks/test_require_orca_worktree_agent.py:214`); the header comment of the worktree guard (`src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:29-31`) still says only `orca`; no comment in the launch guard says why the send name stays `orca`; the empty-parentheses gap stays as the plan's constraints say; the Task 5 log holds no command line.

Withdrawn in the debate: the claim that `tests/hooks/test_launch_level_guard_worker.py:787` is a duplicate test. Plan line 73 requires it.

Reuse check: the duplicate helper is a confident duplicate by the reuse audit (`artifacts/reuse-audit.yaml`). It is recorded as advisory, not blocking: plan line 44 ordered a helper for Task 1, and all three reviewers graded the duplication a note. [INFERRED] The second helper in the worktree-guard test file was the simplest way to keep Task 2 to its one file.

## The owner's limit: what is proven and what is not

- Proven by reading: an `orca-ide` word now enters the same branch as `orca` (`launch-level-guard.sh:600`), which only adds refusals. The send check keeps the old pattern whenever an `orca` send is present (`:628`, `:645`).
- Proven by run: 0 of 2040 compared runs went from refused to allowed. Only 1360 of them can test the limit; the 680 runs with no session record exit early.
- Not measured: time. The registry gives the launch guard 5 seconds and the worktree guard 3 (`src/superclaude/hooks/hooks.json:151`, `:111`). A hook killed at its time limit lets the call go ahead (`docs/designs/sc-issue-launch-level-hook.md:219`). About 7,200 `orca-ide` words fit under the size cutoff (`launch-level-guard.sh:537`); only 3,000 were timed. The comparison allowed 10 seconds (worktree guard runs: package `artifacts/t5-compare.py:140`; launch guard runs: `tests/hooks/test_launch_level_guard.py:146`) and logged no durations.
- [INFERRED] The single missed speed test was machine load, not this change: its input holds no Orca word and it passed three times afterwards.

## Grounding Gaps

### Gap G-1

- **Hunk ref:** `src/superclaude/hooks/scripts/launch-level-guard.sh:584-645`; `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145`
- **Evidence missing:** static proof that the two changed scripts are reached in production. They are shell scripts started through the hook registry (`src/superclaude/hooks/hooks.json:67`, `:110`), which a code search cannot follow.
- **Why not classifiable:** the reachability check must answer "cannot decide" for a registry entry; it may not answer reached or unreached.
- **Next evidence needed:** none from code. The tests run the real scripts. A person accepts the registry entries as the production entry, or asks for a live run.

### Gap G-2

- **Hunk ref:** `tests/hooks/test_launch_level_guard.py:181`
- **Evidence missing:** nothing shows that the row-expanding helper and the dictionary at `tests/hooks/test_require_orca_worktree_agent.py:221` could share more than the word swap underneath.
- **Why not classifiable:** a weak "maybe related" signal from the reuse audit (0.74), below the bar for a duplicate.
- **Next evidence needed:** none; no person needs to decide.

### Gap G-3

- **Hunk ref:** `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145`
- **Evidence missing:** a shared place for the list of Orca program names that a standalone installed shell hook could read.
- **Why not classifiable:** a weak "maybe related" signal from the reuse audit (0.62); installed hooks are standalone files.
- **Next evidence needed:** none; no person needs to decide.

## Per-Task Verdicts

### Task T1

- **Status:** success
- **Deviation class:** drift (class agreement 2 of 3)
- **Citations dropped:** 0
- **Per-task validation strength:** 0.76
- **Evidence anchor:** tests/hooks/test_launch_level_guard.py:5120

### Task T2

- **Status:** success
- **Deviation class:** none
- **Citations dropped:** 0
- **Per-task validation strength:** 0.76
- **Evidence anchor:** tests/hooks/test_require_orca_worktree_agent.py:214

### Task T3

- **Status:** success
- **Deviation class:** none
- **Citations dropped:** 0
- **Per-task validation strength:** 0.76
- **Evidence anchor:** tests/hooks/test_launch_level_guard.py:291

### Task T4

- **Status:** success
- **Deviation class:** none
- **Citations dropped:** 0
- **Per-task validation strength:** 0.80
- **Evidence anchor:** src/superclaude/hooks/scripts/launch-level-guard.sh:600

### Task T5

- **Status:** success
- **Deviation class:** necessary
- **Citations dropped:** 0
- **Per-task validation strength:** 0.80
- **Evidence anchor:** src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145

### Task T6

- **Status:** success
- **Deviation class:** none
- **Citations dropped:** 0
- **Per-task validation strength:** 0.80
- **Evidence anchor:** src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022

### Task T7

- **Status:** success
- **Deviation class:** none
- **Citations dropped:** 0
- **Per-task validation strength:** 0.83
- **Evidence anchor:** docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:84

## How the review was done

- Tier 2: three reviewers (model classes sonnet, haiku slot served by gpt-6.1-sol, opus), each card graded blind (0.80, 0.76, 0.83). The grader's model class was not separate from every reviewer class, so that safeguard is recorded as degraded.
- Merge: structured debate, two rounds plus a fault-finding round; base card reviewer 3; merged output `adversarial/merged-reviewer-verdict.md`; record `adversarial/merged-verdict.yaml`.
- Each reviewer audited a slice: reviewer 2 Tasks 1 to 3, reviewer 1 Tasks 4 to 6, reviewer 3 Task 7. No task was audited in depth by two reviewers.
- Input files unchanged during the review: tree hash `6616814852...187b1`, 74 files, same at start and end.
- Not done: the package was not moved (`--no-promote`); no memory file was written; no dependency lookup.

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 48` = 0.06
- Independent citation check: 48 cited places re-read, 0 unfounded, 4 corrected before this report was finalized (one wrong line for Task 3, one missing second line, one unclear short reference, one over-broad sentence about the notes file), plus 3 wording corrections.

## Recommendations

### Recommendation R-1: Correct the pull request text where the notes file is wrong

- **File:** the pull request body (not `artifacts/pr-notes.md`, which is review input)
- **Change:** name the tenth failure (the speed test, missed once), limit the `bash -c`, `eval`, `xargs` follow-up to the worktree guard, use the `done` folder path, and list technical reference lines 363, 1010, 1512, 1979, 2030 and 2045 as stale.
- **Verifier:** read the pull request body against findings 1 to 3 of this report.
- **Linked deviation(s):** none
- **Priority:** P1

### Recommendation R-2: Run the second-name refusal test at all four session levels

- **File:** tests/hooks/test_launch_level_guard.py
- **Change:** parametrise the test at lines 5118 to 5120 over the four levels the first-name rows use, and add a row-count check.
- **Verifier:** `uv run pytest tests/hooks/test_launch_level_guard.py -q` passes with the added cases.
- **Linked deviation(s):** D-2
- **Priority:** P1

### Recommendation R-3: Time the guard at the largest `orca-ide` input

- **File:** tests/hooks/test_launch_level_guard_worker.py
- **Change:** add a timed case with about 7,200 `orca-ide` words (just under 65,536 bytes) against the 5 second limit.
- **Verifier:** the new case passes; its duration is printed in the log.
- **Linked deviation(s):** none
- **Priority:** P2

### Recommendation R-4: Bring the stale technical reference lines in line

- **File:** docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
- **Change:** update lines 363, 1010, 1512, 1979, 2030, 2045 and the cell at line 230 (6 at the tag, 7 since issue 1853).
- **Verifier:** read each of the seven lines again; each one names `orca-ide` as seen by both guards since issue 1853, and line 230 shows 6 at the tag.
- **Linked deviation(s):** none
- **Priority:** P2

### Recommendation R-5: Share one name-swap helper between the two test files

- **File:** tests/hooks/test_require_orca_worktree_agent.py
- **Change:** import the helper from tests/hooks/test_launch_level_guard.py instead of defining a second one at line 214.
- **Verifier:** `uv run pytest tests/hooks/test_require_orca_worktree_agent.py -q` passes with the same test count.
- **Linked deviation(s):** none
- **Priority:** P2

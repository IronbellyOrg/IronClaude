```yaml
contract_version: 1.9.0
status: partial   # forced by the 3 dropped citations (see "Dropped citations"); the verdict below is unaffected
mode: pre
tier_reached: 2
confidence_calibrated: 0.82   # calibrated score of the base card (reviewer-1); the merged card itself was not re-calibrated. Tier 1 card: 0.64; reviewer-2 card: 0.65
citations_total: 23
citations_revalidated: 23
citations_dropped: 3
citations_inferred: 1
citation_budget_policy: full_reread   # all citations re-read although more than 20, as a stricter choice than the sampled policy
coverage_degraded: parsed-sparse
```

# Reflect pre-check report: plan for issue 789 (coordinator stop on a closed, reassigned or edited issue)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md` against its source `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md`.
Run folder: `.dev/reflect/pre-issueSummary-20261203222024/`. Mode UC-1 (pre-execution), Tier 2, forced by the table-wide pre-filter `coverage_degraded: parsed-sparse` (0 parsed ids, 8 inferred requirements) and by rule 5 (`S_dev_density` 0.375 above 0.20).

## Verdict

PASS (with notes). Neither reviewer's final position finds a Blocking defect. Two Medium findings and four Notes are open. The plan can go to `/sc:implement` as it stands; the fixes below are cheap and worth making first.

## Coverage matrix and inferred requirements (Pass 2)

The spec has no `R-`, `REQ-`, `SPEC-` or `T-` ids, so every requirement is inferred. `coverage_pct` is null; `coverage_pct_union` is 0.625 (5 of 8 matched by the containment rule); the 3 unmatched rows are negative or no-change requirements that the plan states in its Constraints and Task 1 text, which the containment rule does not read.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "when the coordinator's `claim-status` read at a wake shows that an issue with a live worker is closed" | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:11` | Task 1 (0.73) |
| INF-002 | "Add that sentence to the Wake order in `WORKER-CONTRACT.md`" | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:11` | Task 1 (1.00) |
| INF-003 | "make sure a test with a fake `gh` shows `claim-status` ok is false" | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:11` | Task 2 (0.79) |
| INF-004 | "Do not add a body hash or a per-issue state file: both were dropped." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:11` | none by containment; stated in plan Constraints line 19 |
| INF-005 | "Existing closed, reassigned and edited cases; check they assert `ok` is false, add what is missing" | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:19` | Task 2 (0.75) |
| INF-006 | "Pins contract sentences; a pin for the new sentence belongs here" | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:20` | Task 2 (0.62) |
| INF-007 | "Coordinator skill text that may need to agree with the new Wake order sentence" | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:21` | none by containment; stated in Task 1 body (the skill's `wake.md` is a placeholder) |
| INF-008 | "The read that reports state, assignee and `edited_since_approval`; no change expected" | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:18` | none by containment; stated in plan Constraints line 19 |

## Findings (merged card of the adversarial step)

Merged card: `.dev/reflect/pre-issueSummary-20261203222024/adversarial/adversarial/merged-reviewer-card.md`. Reviewer 1 gave PASS; reviewer 2 gave FAIL on one Blocking finding. In round 2 reviewer 2's advocate withdrew the Blocking grade, so both ended at PASS with notes.

### Finding QA-1 (Medium): the plan's edit-scope line leaves out the test file it tells you to edit
- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md:20`
- **Evidence:** "Edit only the source of truth under `src/superclaude/` and `docs/designs/`" (plan line 20), while Task 2 edits `tests/skills/test_worker_contract.py` (plan line 43) and plan line 50 lists that file as a changed file.
- **Why Medium, not Blocking:** plan lines 21, 43, 48 and 50 already name the test file as a file the plan changes, so correcting line 20 changes no decision, no acceptance check and not the stop sentence. A literal executor could still stop at the contradiction.

### Finding F1 (Medium): the new stop is silent on the post-merge and hand-back duties
- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md:29`; `src/superclaude/core/WORKER-CONTRACT.md:449`; `src/superclaude/core/WORKER-CONTRACT.md:451`; `src/superclaude/cli/issue_pipeline/claim_status.py:195`
- **Evidence:** the plan sentence says "run no step 3 or 4 for that issue until a later read shows none of the three." The hand-back send goes "through the same send and the same idle-prompt probe as the continuation of a person's move out of In review" (contract line 449) and is conditioned on a closeout result that carries `issue.handback: remaining`. A closed issue with a live worker is the normal state after a merge: `claim_status.py:195` sets `state` to closed for any closed issue, and the Cleanup duty starts after a closeout whose issue item is `closed_now` or `already_closed` (contract line 451).
- **Consequence:** the person is told "closed" once on each merge that closes the issue, next to the existing merge question, and it is open whether a hand-back for a reassigned or edited issue is held. No acceptance check depends on it.

### Finding F2 (Note): Task 2 does not say how to run its scratch-copy check
- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md:48`; `tests/skills/test_worker_contract.py:4391`
- **Evidence:** "check by deleting the sentence in a scratch copy of the text, not in the repo file"; the existing helper is `_patched_copy(tmp_path, monkeypatch, text)`.

### Finding F3 (Note): "once" has no named run-note mark
- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md:29`; `src/superclaude/core/WORKER-CONTRACT.md:452`
- **Evidence:** the sentence says "tell the person once, noting it in the run note"; the Run note duty lists the last Status written, its time and the Status step 2 cleaned for. Other duties name marks (notice-sent, merge-asked, cleanup-pending). [INFERRED] Whether the run note counts as the "per-issue state file" the source says was dropped is not decided by the contract text.

### Finding F4 (Note): exit code 1 means both a refused read and "not ok"
- **Location:** `src/superclaude/cli/issue_pipeline/cli.py:912-913`; `src/superclaude/cli/issue_pipeline/cli.py:908-909`
- **Evidence:** `if not result.ok:` then `raise SystemExit(_EXIT_REFUSED)` (lines 912 to 913), and a refused read also exits through `_EXIT_REFUSED` (lines 908 to 909). A coordinator keying on the exit code would take closed, reassigned and edited for a failed read; the sentence avoids this only through the printed `state`, `assignee` and `edited_since_approval` words.

### Finding F5 (Note): "someone other than the own login" is narrower than `assignee: other`
- **Location:** `src/superclaude/cli/issue_pipeline/claim_status.py:188`; `src/superclaude/cli/issue_watch/predicates.py:285-297`
- **Evidence:** `assignee="own" if owned else "other",` (claim_status.py line 188). The word `other` also covers an unassigned issue and one with several assignees. The stop is conservative, so this is a definition gap only.

## Recommendations

### Recommendation R-001: let line 20 name the test file
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md`
- **Change:** in the Constraints bullet at line 20 add `tests/skills/test_worker_contract.py` to the files that may be edited.
- **Verifier:** re-Read line 20 and check it lists the test file; `git status --short` after `/sc:implement` shows only the three files of plan line 50.
- **Linked finding(s):** QA-1
- **Priority:** P1

### Recommendation R-002: say whether post-merge finish and the hand-back are exempt from the stop
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md`
- **Change:** in the sentence at Task 1 (line 29) state whether a closed issue with a live worker in the Post-merge finish (contract lines 447 to 451) is exempt, and whether the hand-back send counts as a "step 3 or 4" send. Mirror the choice in the pin test of Task 2.
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -q` passes with the changed sentence, and the contract bullet and design note still match (`tests/skills/test_worker_contract.py:4943`).
- **Linked finding(s):** F1
- **Priority:** P1

### Recommendation R-003: tighten the wording of the stop sentence
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md`
- **Change:** name the run-note mark for "once" (F3), say the sentence reads the printed `state`, `assignee` and `edited_since_approval` words and not the exit code (F4), and say an unassigned or multi-assignee issue counts as "other" (F5).
- **Verifier:** the sentence in Task 1 names a mark and the printed words; `uv run pytest tests/skills/test_worker_contract.py -q` passes.
- **Linked finding(s):** F3, F4, F5
- **Priority:** P2

### Recommendation R-004: name the scratch-copy helper in Task 2
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md`
- **Change:** in the first acceptance criterion of Task 2 (line 48) say the check uses `_patched_copy` (`tests/skills/test_worker_contract.py:4391`).
- **Verifier:** re-Read line 48 and find the helper named.
- **Linked finding(s):** F2
- **Priority:** P2

## Dropped citations

The evidence validator (sonnet class, fresh instance) re-read all 23 distinct (path, line) citations: 20 verified, 3 dropped. Each dropped claim was removed or reworded in this report; the findings themselves stand on the verified lines.

| # | Dropped citation | Reason | What this report does now |
|---|---|---|---|
| 1 | plan line 15 (QA-1 "Why Medium") | Line 15 is the Goal ("a test pins that sentence") and does not name the test file | Support moved to plan lines 21, 43, 48 and 50, which name the file |
| 2 | plan line 19 (same sentence) | Line 19 is "Add one sentence and one pin test." and names no file | Same |
| 3 | `src/superclaude/core/WORKER-CONTRACT.md:449` for "runs only when the issue was left open" | Line 449 quotes the hand-back send correctly but never says "left open"; it is conditioned on `issue.handback: remaining`. `left_open` appears only at line 451 | Reworded to the condition line 449 does state |

The merged card (`adversarial/adversarial/merged-reviewer-card.md`) still carries the dropped wording in its QA-1 and F1 rows, because the merge ran before the validator; this report is the corrected text. QA-1 and F1 keep their Medium grades.

## Run limits (read these)

- Nothing was executed: no test, linter or command from the plan ran. The checks are by reading the code (pre-execution mode).
- Codegraph was `stale` for this worktree (an index build was still running), so every lookup used Grep, Glob and Read (`graph:stale`).
- The adversarial step ran in reduced form: single-pass scoring, no reverse-order second pass; reviewer-2's round 2 rebuttal and two reviewer replies reached the orchestrator truncated or as text and were saved to disk by the orchestrator. Unresolved debate points: S-001 (wording of a card header) and A-001 (whether other copies of the Wake order text exist; only historical task artifacts under `.dev/` do).
- The executor class (this session, tier1b) shares a class with the calibrators (sonnet class); the reviewers were opus and haiku class, so the reviewer set is disjoint from both.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: 1 / 23 = 0.04

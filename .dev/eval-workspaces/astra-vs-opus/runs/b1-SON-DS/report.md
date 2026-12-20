review: 1 of 3

# Spec-panel critique: TASK-WF-designSpec-20261107-075614 candidate.md

- Candidate sha256: `044809e3a963fad395cfbe0988bece975650a3adf17176893665d92338bd3481` (hash re-taken with `sha256sum`, matches the brief)
- Baseline: none (first review)
- Reviewer model: Sonnet 5.5 (`claude-sonnet-5-5`)
- Mode: critique, whole document. I read `source.md` in full as the stated requirements, and read `~/.claude/rules/prompts/document_review_loop_prompts.md` first.

## What I covered

- All 13 tasks of the plan, the Constraints block and the dependency lines.
- Every function table of Tasks 3 and 4, checked row by row against `source.md` sections 4.1 and 4.2: fold rows, `guard_status`, `classify_toggles`, and the engage, release and resume decision tables.
- The acceptance criteria of each task, checked for whether a wrong implementation would fail them and whether they can be passed.
- The pins and classification rules of Tasks 1, 7 to 10 and 12.
- Dependency completeness across tasks.
- Facts checked against the repo checkout:
  - Every test file the plan names exists: `test_cosmos_protocol.py`, `test_conflict_scripts.py`, `test_autonomy_gates.py`, `test_skill_parse.py`, `test_idempotency.py`, `test_codex_reviews.py`, `test_verify_sync_hooks.py`, `test_cli_install.py`, `test_worker_contract.py`.
  - `test_conflict_max_tier_default_and_bounds` exists in `tests/pr_submit/test_skill_parse.py`.
  - `RunLog.append` builds its error message from `len(_VALID_EVENT_VALUES)`, so the "updated count in the error message" criterion of Task 2 passes once the enum has 45 members.
  - The planned import chain `run_log` → `merge_guard` → `conflicts` → `fsm` → `loop_guard`/`models`/`severity_router` has no edge back to `run_log` or `recovery`, so the Task 5 fresh-interpreter check can pass.
- I did not review `source.md` itself or the live GitHub behaviour (gates G1 live part, G2 live part, G4, G5 and G6), which the plan correctly marks OPEN.
- This checkout already contains `merge_guard.py`, `merge-guard.md` and `set-draft-state.sh`, so the plan was reviewed as a plan, not against a clean base.

## Result

I found no blocking defect. For each finding below I tried the sentence "An implementer who follows the stated text as written builds X, and X is wrong because Y." In every case it needs a guess about which of two allowed readings the implementer picks, or the finding is a requirement the plan never states. They are therefore Medium or minor.

### Follow-up candidates (Medium and minor, none blocking)

- **F1 (Medium, requirements): "single place" for the cycle id vs a CI-fix cycle that engages at Wave 8.**
  - Task 1 requires O1 to name one single place where the guard-enabled cycle id is minted.
  - Task 10 has the Wave 3 bullet mint the id and the Wave 8 bullet engage a CI-fix cycle with kind `ci`, which needs a `ci-<n>` id.
  - Read as "one procedure in the ref's Engage section that both waves call", the criteria hold. Read as "one SKILL.md line", Task 10 contradicts Task 1.
  - The plan never says which reading applies. Fix: name the Engage section of `refs/merge-guard.md` as the single minting place for both kinds.
  - Experts: Wiegers, Whittaker (Sequence attack).
- **F2 (Medium, requirements): the Wave 0 bullet must say "no draft call is made" but the test forbids `draft` wording.**
  - Task 9 requires the bullet to say "no draft call is made".
  - The same task requires a test that fails when the bullet "names an L3 or `draft` condition".
  - Read literally as "contains the word", the required text fails its own test. Read as "gate condition", it passes.
  - Fix: say in the test criterion that it rejects only gate phrasing such as "at L3 only" or "when the mode is draft".
- **F3 (Medium, missing-requirement): `guard is None` is not handled in the engage rows.**
  - `engage_decision` rows 2, 5, 6 and 7 read `guard.phase` and `guard.owned_draft`.
  - Row 9 says "guard exists", and row 10 covers `guard is None`, so a first engage always has `guard None`.
  - A literal implementation raises `AttributeError` on the first engage unless the `None` case is guarded.
  - Task 4's acceptance criteria list no `guard=None` case for rows 2 to 7. A test of row 11 with `guard=None` would catch it.
  - Fix: add "rows 2 and 5 to 7 apply only when `guard` is not `None`" and one `guard=None` test.
- **F4 (minor): Task 7 leaves two script details open.**
  - The criteria do not pin that `autoMergeRequest` is converted to a boolean. `GuardRead.auto_merge_armed` is a bool, but `gh` returns an object or null.
  - They also do not say whether `--read` exits 0 or 1 when only the timeline call fails.
- **F5 (minor): Tasks 10 and 12 both extend `tests/pr_submit/test_merge_guard_protocol.py` with no `Depends on:` line between them.** Parallel edits to the same file could conflict.
- **F6 (minor, observation): the plan never says what Task 3's fold does with an unknown or corrupt guard-event field.** `source.md` says "a corrupt line still raises", and the plan's criteria don't pin it.

### Strengths worth keeping

- The fold-row criteria (request, `not_applied`, request; ready then `not_applied` giving `HELD` with `unsettled == 0`) would fail a wrong implementation.
- The resume row 2 precedence and the three `RECONCILE` reasons each have their own test.
- The crash tests derive branch strings from the real `detect_crash_window` and `resolve_crash_window`.
- The classification entries are added last in each task, which avoids stale-entry failures.
- No task calls GitHub, and the release gate is stated as OPEN throughout.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "O1 names one single place where the guard-enabled cycle id is minted", "anchor2": "a CI-fix cycle engages with kind `ci` and releases after `push_completed` before the CI re-poll", "refs": ["Task 1", "Task 8", "Task 10", "source 4.6"], "claim": "One minting place is required, but Wave 3 mints fix ids and the Wave 8 CI-fix engage needs a ci id, so which place counts as the single one is not stated."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "is printed once and no draft call is made", "anchor2": "fails when it names an L3 or `draft` condition", "refs": ["Task 9"], "claim": "The required bullet text contains the word draft while the test must fail on draft wording, so a literal word check cannot pass."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "all 11 rows, first match wins", "refs": ["Task 4", "source 4.1"], "claim": "Engage rows 2 and 5 to 7 dereference guard fields although the first engage has guard None, and no criterion covers guard None before row 10."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "a failing timeline call prints `transitions: null` and `complete: false`", "refs": ["Task 7", "source 4.4"], "claim": "The exit code for a timeline-only failure and the boolean form of autoMergeRequest are not pinned."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Extend `tests/pr_submit/test_merge_guard_protocol.py` with assertions for the flag row", "refs": ["Task 10", "Task 12"], "claim": "Tasks 10 and 12 extend the same test file with no ordering dependency between them."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "`fold_draft_guard(events)` implementing every row of the section 4.2 effect table", "refs": ["Task 3", "source 4.2"], "claim": "No criterion pins that a corrupt or unknown guard event field raises rather than being skipped."}
```

verdict: PASS
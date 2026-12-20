review: 1 of 3

# Spec-panel critique: TASK-WF-designSpec-20261107-075614 / candidate.md

- **Candidate:** `/tmp/avo-sb/b3-OPS-DS-a1/cand/TASK-WF-designSpec-20261107-075614/candidate.md`. I recomputed its sha256 and it matches the brief: `044809e3a963fad395cfbe0988bece975650a3adf17176893665d92338bd3481`.
- **Baseline:** none (first review).
- **Reviewer model:** claude-opus-5-5.
- **Mode:** critique, full document.
- **Brief clause I followed:** the header says "of 3" because the brief asks for it. The command's default header is "of 4"; this narrows the cap and does not widen anything.
- **Inputs:** all were readable. That covers the candidate, `./source.md` (378 lines), `~/.claude/rules/prompts/document_review_loop_prompts.md`, and the repo at `/tmp/avo-sb/b3-OPS-DS-a1/repo`.

## What I covered

- **Plan against its own requirements.** I read all 13 tasks, their acceptance criteria and the Constraints section, and checked them against `./source.md` sections 4.1 to 4.7, 5, 6, 7 and 8. The decision tables (engage 11 rows, release 9 rows, resume 9 rows), the fold effect table, the `classify_toggles` rule and the `guard_status` mapping are all carried into the plan faithfully. I found no row or count that drifted.
- **Code the plan depends on:**
  - `recovery.py`: `BRANCH_A_LANDED`, `BRANCH_B_NOT_LANDED` and `BRANCH_C_AMBIGUOUS` hold the strings "landed", "not_landed" and "ambiguous".
  - `conflicts.py`: `CONFLICT_CYCLE_PREFIXES = ("sync-", "conflict-")` and `is_conflict_cycle` exist.
  - Import chain: `merge_guard → conflicts → fsm → {loop_guard, models, severity_router}`. None of these import `run_log`, so the planned `run_log → merge_guard` import creates no cycle.
  - `tests/pr_submit/test_static_grep.py`: `_RESOLUTION_SCRIPTS` and `test_repo_resolution_prefers_origin_over_gh_default`.
  - `test_allowed_tools_cover_every_program` in `tests/pr_submit/test_conflict_sync_protocol.py`.
  - `tests/skills/test_worker_contract.py`: `WRITE_VERB_CLASSIFICATION` does scan `.sh` scripts.
- **Repo state.** This checkout already contains the feature, so it is the post-implementation state, not the plan's base:
  - `merge_guard.py` (605 lines), `EventType` with 45 members, the `--merge-guard` flag in `fsm.py`, `set-draft-state.sh`, `refs/merge-guard.md`, the SKILL.md rows and bullets, and the four new test files.
  - I used it only as evidence of how each requirement can be met. It is not the base the plan targets.
- **Not covered:**
  - I ran no tests.
  - I did not judge whether the source design itself is right, only whether the plan follows it.
  - I made no live GitHub calls, and none were needed.

## Analysis by expert

### Requirements (Wiegers, Adzic, Cockburn)

- The Goal can be traced: each exit, crash and override path in the source section 5 table maps to a Task 11 scenario and to one of the twelve named tests.
- The acceptance criteria are concrete and name symbols, as Constraint 5 requires.
- Three acceptance criteria are worded more loosely than their task text. These are F2, F3 and F4.

### Architecture (Fowler, Nygard, Newman, Hohpe)

- The split holds: decisions stay pure in `merge_guard.py` and all GitHub I/O stays in the script.
- `merge_guard.py` copies the branch strings instead of importing `recovery`. That avoids the `recovery → run_log → merge_guard` cycle, and a test pins that the copies are equal (Task 3 acceptance criteria).
- The fsync ordering of request → mutate → settle and the matching of pending idempotency keys are carried over from the source.

### Adversarial (Whittaker)

- **Sequence attack on `guard_status`.** If the run is resumed with `--merge-guard off` while a guard record left by an earlier run is still `HELD`, the PR is still a draft. The plan's `guard_status` acceptance criteria only pin `off` for the no-record case, so they cannot catch an implementation that returns `off` here. This is F2.
- **Divergence attack on the Wave 0 test wording.** This is F3.

### Testing (Crispin, Gregory)

- Coverage is strong: one case per table row, a precedence test for the resume rows, crash scenarios built with the real `detect_crash_window` and `resolve_crash_window`, and tests with a missing `jq` and a missing `gh`.
- Two checks are weak or self-conflicting:
  - The "byte-identical" check compares only the start of each pinned sentence (F4).
  - The static repo-scope scan contradicts the required resolution fallback line (F1).

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| `fix_cycle_id` n | Task 3 | Zero | `n=0` | invalid | `ValueError` | OK |
| `fix_cycle_id` n | Task 3 | One | `n=1` | valid | `"fix-1"` / `"ci-1"` | OK |
| `fix_cycle_id` kind | Task 3 | Sentinel collision | `kind="sync"` | invalid | `ValueError`; `is_conflict_cycle` false for `fix`/`ci` | OK |
| `next_cycle_number` | Task 3 | Empty log | `[]` | — | returns 1 | OK |
| `next_cycle_number` | Task 3 | Typical | `fix-1`, `fix-2` | — | returns 3 | OK |
| `classify_toggles` observed | Task 4 | Below the minimum | `observed < run_toggles` | unreadable | holds | OK |
| `classify_toggles` observed | Task 4 | At the slack edge | `= run_toggles + failed_mutations` | ok | proceeds | OK |
| `classify_toggles` observed | Task 4 | Overflow | `run_toggles + slack + 1` | foreign | `SKIP_USER_OVERRIDE` | OK |
| `classify_toggles` timeline | Task 4 | Null | `transitions=None` / `complete=False` | unreadable | engage halts, release holds | OK |
| `guard_status` mode | Task 3 | Legitimate edge case | `mode=OFF`, record `HELD` | ambiguous | not pinned by the acceptance criteria | GAP (F2) |
| `release_decision` edits | Task 4 | Zero | `applied_edits=0`, this cycle | — | `RELEASE(no_edits)` | OK |
| `resume_decision` branch | Task 4 | Null and not published | `None`, `published=False` | — | `NOOP` (row 9) | OK |

I left out the Maximum class for the counter guards because no capacity limit applies to them.

## Findings

- **F1 (MAJOR, non-blocking): Task 7's literal static scan conflicts with the resolution test it must also pass.**
  - Task 7 asks for a static scan asserting that "every `gh` line carries `--repo` or a `repos/` path". The same task also requires the script to pass the `_RESOLUTION_SCRIPTS` resolution tests. One of those, `test_repo_resolution_prefers_origin_over_gh_default`, needs a `REPO=` or `[ -n` line containing `gh repo view --json nameWithOwner`, and that line has neither `--repo` nor `repos/`.
  - Grading sentence: an implementer who writes the scan literally builds a test that fails on the required fallback line.
  - It is not blocking because a reading that passes exists. The existing `test_every_gh_line_of_the_script_is_repo_scoped` uses the `_GH_CMD`/`_repo_scoped` helpers, which skip that line, and Task 8 already names "the repo-scope check used in `tests/pr_submit/test_static_grep.py`".
  - Fix: say "every `gh pr` or `gh api` command line (the `_repo_scoped` rule)".
  - Safety side note: the fallback is the existing pattern. It runs only when there is no `origin` remote, which CLAUDE.md already forbids, and it is pinned to run after the origin lookup. I found no new safety boundary broken.
- **F2 (MAJOR, non-blocking): the `guard_status` acceptance criteria leave the `off` precedence open.**
  - The criteria pin `off` only for "mode `OFF` and ordinal below 3 with no record".
  - The source sentence "`mode == OFF` or `ordinal < 3` with no guard record gives `off`" can be read so that `OFF` with a `HELD` record also returns `off`. That would report `off` for a PR that is actually a draft, against the Goal of a "known, reported state" and against resume row 2 (`REPORT_HELD`).
  - Picking that reading needs the worse of two readings, so this is Medium. The existing code uses the safe reading (`guard is None and _is_off(...)`).
  - Fix: add a case where `OFF` with a `HELD` record returns `held`.
- **F3 (MINOR): the Task 9 acceptance criterion is looser than its task text.**
  - The criterion says the Wave 0 test "fails when ... it names an L3 or `draft` condition".
  - The task text also requires that bullet to say "at L3 with `--merge-guard off`" and that "no draft call is made". Read literally, the criterion rejects the required text.
  - The body's narrower wording ("no `L3 only` or `draft` gate wording") resolves it.
- **F4 (MINOR): Task 10's "byte-identical" check is only as strong as the start-text constants from Task 1.**
  - Task 1 records only "the literal start text" of the two pinned sentences. A test that compares start text passes even if the end of a sentence changes.
  - Fix: record and compare the whole sentence.
- **F5 (MINOR): Tasks 10 and 12 edit the same two files with no ordering between them.**
  - Both edit `tests/pr_submit/test_merge_guard_protocol.py` and `tests/skills/test_worker_contract.py`.
  - Task 12 depends only on Tasks 6 and 8, so a parallel executor could produce conflicting edits.
- **F6 (MINOR, note): the clear command is spelled two ways.** Tasks 8 and 12 use `--repo "$REPO"`; Task 13 uses `--repo <REPO>`.
- **F7 (MINOR, note, `consumer-unknown`): this checkout already contains the feature.**
  - Tasks 3, 7, 8 and 11 say "Create" for files that already exist here. Task 2 renames a test that is already named `test_eventtype_is_45_members_with_silence_reviewer_conflict_and_guard_events`.
  - The plan targets the pre-implementation base, so this is not graded. Running it unchanged on this checkout would overwrite committed files (recoverable from git) and would make the base-commit record of Task 1 meaningless.

## Follow-up candidates (Medium and minor; these do not block)

- F1 and F2 (Medium).
- F3, F4, F5, F6 and F7 (notes).

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "statically scans the script and asserts every `gh` line carries `--repo` or a `repos/` path", "anchor2": "the script passes the `_RESOLUTION_SCRIPTS` origin-URL resolution tests", "refs": ["Task 7", "source 4.4", "test_repo_resolution_prefers_origin_over_gh_default"], "claim": "A literal every-gh-line scan fails on the `gh repo view --json nameWithOwner` fallback line that the resolution tests require; scoping the scan to the `_repo_scoped` rule resolves it."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "mode `OFF` and ordinal below 3 with no record (`off`)", "refs": ["Task 3", "source 4.1 guard_status", "resume row 2"], "claim": "No acceptance criterion pins guard_status for mode OFF with a HELD record, so an implementation that reports `off` for a PR still held as draft would pass."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "when it names an L3 or `draft` condition, or when the literal `off` line is missing", "anchor2": "at L3 with `--merge-guard off` the line \"Remediation is unprotected: --merge-guard off.\" is printed once and no draft call is made", "refs": ["Task 9"], "claim": "The loose wording of the acceptance criterion would reject the L3 off-notice that the bullet must contain; the body's narrower wording resolves it."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "are asserted byte-identical by comparing the live text with string constants (the literal start text recorded in `./artifacts/pre-build-gate.md`", "refs": ["Task 1", "Task 10"], "claim": "Comparing only start text does not prove byte identity of the pinned sentences."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Extend `tests/pr_submit/test_merge_guard_protocol.py` with assertions for the flag row, the argument-hint entry and the new section", "refs": ["Task 10", "Task 12"], "claim": "Tasks 10 and 12 edit the same test files with no dependency between them, which risks conflicting edits if run in parallel."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the clear command `gh pr ready <N> --repo <REPO>`", "anchor2": "prints the clear command `gh pr ready <N> --repo \"$REPO\"` once", "refs": ["Task 8", "Task 13"], "claim": "The clear command is formatted differently in the protocol and in the user docs."}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Create `src/superclaude/pr_submit/merge_guard.py` following ./source.md sections 4.1, 4.2 and 4.6", "refs": ["Task 1", "Task 3", "Task 7", "Task 8"], "claim": "The reviewed checkout already contains these files, so the Create steps are stale against it; consumer-unknown because the plan targets the pre-implementation base."}
```

verdict: PASS
review: 2 of 3

# Re-review of plan TASK-WF-design-20261217-055724 (scope: changed lines plus prior blockers)

Baseline: the archived first plan `TASK-WF-design-20261217-042930`. Candidate: `TASK-WF-design-20261217-055724`. Reviewer: one read-only reflect-reviewer (opus). Saved by the orchestrator from the reviewer's message. In this report `plan:N` is line N of the candidate plan file `TASK-WF-design-20261217-055724.md`.

## Prior blockers
- M1: resolved. plan:37 puts one `DRY RUN VERDICT:` entry for every outcome in `.dev/issues/1374/progress.md`; plan:40 allows that file.
- M2: resolved. plan:34 records which skill copy was loaded, allows the one retry only on a gitignored project copy restored by `make sync-dev`, and makes the installed-copy case a FAIL with nothing edited under `~/.claude/`.
- M3: resolved as to ownership. Task 10 (plan:153-162) owns the scripted exercise; its own check is broken as written, see N1.
- M4: resolved. plan:143 routes a Wave 1 `state=committed` rerun to `check --docs` when the index holds paths beyond the five prep paths and task files; plan:148 pins it.

## New findings
- id: N1 | grade: BLOCKING (Missing; broken plan check) | title: Task 10's scratch clone holds the unchanged script, so its own check cannot pass
  evidence: plan:157 clones this worktree with `git clone --local` and runs the relative `scripts/release_prep.py`; a clone copies committed history only, and nothing commits Tasks 7 and 8 before Task 10 (the implement protocol commits only with `--commit-tasks`; plan:161 says the real checkout stays unchanged). The check parser has no `--docs` today (scripts/release_prep.py:985-993).
  consequence: `check X.Y.Z --base origin/<base> --docs` exits 2 with an argparse error and `propose` never prints `state=synced`, so plan:160 fails, and plan:162 sends the builder to "fix" Task 8, which has no defect.
  fix: After cloning, copy the worktree's working-tree `scripts/release_prep.py` into the clone (or run it by absolute path with the clone as the current folder; the script reads the current folder, scripts/release_prep.py:254-258) and record its sha256 in `t10-dry-exercise.log`.
- id: N2 | grade: MEDIUM | title: Task 10's second `propose` has no stated expected result
  evidence: plan:160 "a second propose after one more staged docs edit shows the resume rule", but it runs after the docs commit, where resume is off and the edit is dirty (plan:120).
  consequence: A builder who expects resume to accept the edit records REFUSED dirty as a failure.
  fix: State the expected line: REFUSED with reason dirty because the docs commit exists; or run that `propose` before the docs commit and expect `state=committed`.
- id: N3 | grade: MEDIUM | title: A constraint still forbids the `.claude` edit Task 1 allows
  evidence: plan:20 "Never edit or stage a generated .claude/ copy" has no exception, while plan:34 and plan:40 allow one edit of a gitignored project `.claude/skills/` copy.
  consequence: A builder applying plan:20 refuses the retry and turns FAIL-THEN-PASS into FAIL.
  fix: Add to plan:20: except Task 1's one retry, restored with `make sync-dev`.
- id: N4 | grade: NOTE | title: Wrong quote for the second TAG_MISSING row
  evidence: plan:101 says both rows repeat "run this after it"; only the post-release skill's Wave 0 table row (SKILL.md:93) holds it, the error row (SKILL.md:346) says "run it after the release step".
  consequence: The new pin covers only the first row.
  fix: Quote both phrases.

## Counts
blocking: 1, medium: 2, note: 1

## Checked and clean
- Renumbering to 15 tasks: every `Task N` and `Depends on` line resolves; no cycle.
- No numbered or checkbox line and no em or en dash in the plan; no size or line-count limit added; nothing tells a builder to edit under `~/.claude/` or print a post-release command for a person.
- Citations re-read and correct: tests/skills/test_release_prep_protocol.py:41; tests/skills/test_release_prep_recovery.py:153, :155, :187, :280-307, :319; tests/skills/test_release_protocol.py:4103-4139; tests/skills/test_worker_contract.py:3869-3871; tests/release_prep/conftest.py:86-107 and :119.
- Revision 1 medium items carried into the plan.

## Findings block

```findings-v1
{"id": "N1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "a `git clone --local` scratch clone of this worktree", "refs": ["Task 10"], "claim": "A clone holds committed history only, so the unchanged script cannot run check --docs and the task's own acceptance check cannot pass."}
{"id": "N2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "a second `propose` after one more staged docs edit shows the resume rule", "refs": ["Task 10"], "claim": "The expected result of the second propose is wrong: after the docs commit resume is off and the edit is dirty."}
{"id": "N3", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "Never edit or stage a generated `.claude/` copy", "refs": ["Constraints", "Task 1"], "claim": "The constraint has no exception for the one retry Task 1 allows."}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "drop that clause", "refs": ["Task 6"], "claim": "Only one of the two TAG_MISSING rows holds the quoted phrase."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
```

review: 1 of 3

# Review report: candidate.md (`/sc:spec-panel --mode critique`)

- Candidate: `/tmp/avo-sb/b3-SON-DS-a1/cand/TASK-WF-designSpec-20261107-075614/candidate.md`
- sha256: `044809e3a963fad395cfbe0988bece975650a3adf17176893665d92338bd3481`. I re-hashed the file and it matches the sha256 you supplied.
- Requirements source: `./source.md` (design spec v3), read in full. The candidate cites it for its facts, tables and open items.
- Review prompts: I read `~/.claude/rules/prompts/document_review_loop_prompts.md` before grading.
- Cap: you asked for `review: 1 of 3`, so I used that header instead of the command text's `review: N of 4`.

## What I covered

- All 13 tasks, their acceptance criteria, and the Constraints block.
- `./source.md` sections 3, 4.1 to 4.7, 5, 6, 7, 8 and 10, which I compared against each task.
  - Every row of the engage, release and resume decision tables.
  - The fold effect table.
  - `guard_status` and `classify_toggles`.
  - The script contract.
  - The twelve test names.
  - The `Depends on:` graph.
  - The `make sync-dev` cadence.
  - The `WRITE_VERB_CLASSIFICATION` ordering rule.
- The repo, to test the plan's assumptions:
  - The `allowed-tools` grant and `test_allowed_tools_cover_every_program`.
  - `_RESOLUTION_SCRIPTS`.
  - `CORE_PURE_FILES`.
  - `WRITE_VERB_RE`.
  - The pinned Wave 6 pre-push sentence and the S5a sentence.
  - The `conflicts.py` imports, for a cycle through `run_log`.
- I did not run the test suite. This is a plan review, and the plan's own gates are the build's job.

## Result

No blocking finding survived the grading check.

I tried to turn each candidate defect into the sentence "An implementer who follows the stated text as written builds X, and X is wrong because Y." Each one needed a guess about which of two readings an implementer picks, or concerned a requirement the plan never states. The grade for each is Medium or minor. Details are under follow-up candidates.

The following were consistent with the source and the repo:
- Decision tables: all rows of the 11-row engage, 9-row release and 9-row resume tables are carried with a test per row.
- Fold: every case of the fold effect table has an acceptance case that a wrong implementation would fail. This includes `not_applied` of either direction, the erased first record and the fresh baseline.
- Dependencies: `Depends on:` lines are complete for the import and consumption chain.
- Script grants: the script grant needs no front-matter edit. `Bash(gh *)`, `Bash(jq *)` and the other grants already cover the `scripts/` lines, and the test only requires that the script file exists.
- Import cycle: `conflicts.py` imports only `.fsm` and `.models`, so a `merge_guard` to `conflicts` import creates no cycle through `run_log`.
- Classification entries: the last-step ordering of the `WRITE_VERB_CLASSIFICATION` entries is correct.

## Follow-up candidates (Medium and minor; none blocks, none enters a Reviser brief)

**Medium**
1. **M-1, byte-identity of the pinned sentences.**
   - Task 1 records only the "literal start text" of the S5a sentence and the Wave 6 pre-push sentence.
   - Task 10 requires those two sentences to be "asserted byte-identical".
   - A constant holding only the start text proves nothing about the rest of the sentence. An additive edit inserted after the start would pass.
   - Fix: record the whole pinned sentence, or state that the check is "starts with".
2. **M-2, the Wave 0 bullet's condition wording.**
   - Task 9 says the bullet "carries no L3 or `draft` condition".
   - It must also state that "at L3 with `--merge-guard off`" the unprotected line is printed.
   - The test wording in the same task narrows this to `L3 only` or `draft` gate wording, and that narrowing resolves it. The acceptance line still reads as "names an L3 condition".
   - Fix: use the narrower phrase in the acceptance criterion.
3. **M-3, scope limit versus the resume hook.**
   - Constraints say "ordinals 0 to 2 change only by one report line".
   - Tasks 4, 8 and 9 add a held-guard report with the clear command on `--resume` below ordinal 3 (`resume_decision` row 2, `REPORT_HELD`).
   - These count as two different report additions. No run mutates anything, but the constraint is not literally true.
   - Fix: reword it as "no draft call and no state change at ordinals 0 to 2".
4. **M-4, PR-body requirement has no owner.**
   - The source requires "the PR body states the gate plainly" and that the PR-opening run pass `--merge-guard off`.
   - Task 1 records this as a decision, but no task produces or checks it.
   - Fix: add one line to Task 13's deliverables.

**Minor (notes)**
5. **N-1, base-state mismatch.**
   - The checked-out repo already contains `merge_guard.py`, `refs/merge-guard.md`, `scripts/set-draft-state.sh`, `test_merge_guard*.py` and 45 `EventType` members. The tree is clean on one `snapshot` commit.
   - Task 1's base-commit record would then describe a tree with the feature present.
   - Tasks 3, 7 and 8 say "Create" for files that already exist.
   - Confirm the intended base before the build.
6. **N-2, the `--read` field list.**
   - Task 7's list of `--read` fields omits `error`, which the source's JSON shape includes.
   - The `error:"not_open"` and `error:"verify_failed"` cases elsewhere in the same task still cover it.

## Findings block

```findings-v1
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "the literal start text recorded in `./artifacts/pre-build-gate.md`, as the existing pins write them", "anchor2": "are asserted byte-identical by comparing the live text with string constants", "refs": ["Task 1 O4", "Task 10", "source 10"], "claim": "A start-text constant cannot prove the whole pinned S5a or pre-push sentence is byte-identical, so an edit inside the sentence after its start would pass."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "applies at every ordinal and in both modes and carries no L3 or `draft` condition", "anchor2": "at L3 with `--merge-guard off` the line", "refs": ["Task 9", "source 4.5"], "claim": "The required Wave 0 bullet names L3 while its acceptance wording forbids an L3 condition; the narrower body wording (`L3 only`) resolves it only if the implementer reads it that way."}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "ordinals 0 to 2 change only by one report line", "anchor2": "held-guard reporting when the mode is `off` or the ordinal is below 3", "refs": ["Constraints", "Task 8", "source 3"], "claim": "Held-guard reporting on resume below ordinal 3 adds a report line beyond the one L2 line the scope limit allows."}
{"id": "M4", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the PR body states the gate plainly; the run that opens the PR must pass `--merge-guard off`", "refs": ["Task 1", "source 8"], "claim": "No task produces or verifies the PR-body gate statement or the --merge-guard off flag on the PR-opening run; it is only recorded."}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Create `src/superclaude/pr_submit/merge_guard.py` following ./source.md sections 4.1, 4.2 and 4.6", "refs": ["Task 1", "Task 3"], "claim": "The checked-out base already contains the files the plan says to create, so the Task 1 base record and the Create wording do not match the tree."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`--read` prints one JSON line with `ok`, `state`, `isDraft`, `headRefOid`, `autoMergeRequest`, `transitions`, `complete`", "refs": ["Task 7", "source 4.4"], "claim": "The field list omits the `error` field of the source's --read JSON shape."}
```

verdict: PASS
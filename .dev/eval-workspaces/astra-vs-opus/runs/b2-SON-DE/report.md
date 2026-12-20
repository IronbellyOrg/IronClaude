review: 1 of 4

## Review header

- Candidate: `/tmp/avo-sb/b2-SON-DE-a1/cand/TASK-WF-design-20261108-041415/candidate.md`
- sha256: `71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24`. I computed it with `sha256sum`, and it matches the hash in the brief.
- Baseline: none (first review).
- Reviewer model: Sonnet 5.5 (`claude-sonnet-5-5`).
- Brief clause overridden: the brief asks for the header `review: 1 of 3`. The command's Review Loop fixes the header as `review: N of 4`, and a brief may not change that. I wrote `review: 1 of 4`.

## What I covered

- I read all 12 tasks, the constraints and the acceptance criteria of the candidate in full.
- I checked these cross-task dependencies against each other:
  - the `gh api` path rule across Tasks 2, 5, 8 and 10;
  - the return-contract changes across Tasks 3 and 7;
  - the Will / Will Not lists across Tasks 3 and 6;
  - the `Depends on` ordering;
  - whether the Task 8 tests can fail on a revert of each of Tasks 1 to 5.
- I spot-checked the live repo to see whether the acceptance criteria can pass:
  - `docs/designs/sc-issue-command.md`;
  - `src/superclaude/skills/sc-issue-protocol/SKILL.md`;
  - `tests/skills/test_issue_protocol.py`.
- I did not read `source.md`. The sections of it that the candidate cites (decisions Q1 to Q8, specification 2.1 to 2.5, 3.1, 3.2, 3.4) are unchecked, so I did not test whether the tasks match them.
- The live repo already contains post-implementation text for this feature. I used it only as evidence of what the files contain, not as the thing under review.

## Findings

### F1 — Task 10's `gh api` acceptance criterion contradicts Task 2's rule and the file it checks (blocking)

An implementer who follows the stated text as written builds a design document in which every `gh api` path is `repos/<R>/...` or the one `orgs/` read, and that is wrong. Task 2 says every `gh api` path "stays `user` or `repos/<R>/...`". The design document `docs/designs/sc-issue-command.md` contains `gh api user -q .login` (line 157, claim mode). That path is neither `repos/<R>/...` nor the `orgs/` read.

Task 10's acceptance line requires every `gh api` path in the file to be `repos/<R>/...` except the one `orgs/` read. As written it fails on the file's own unchanged text. The only way to make it pass is to remove `gh api user` from the claim text, which breaks the constraint that `--claim` behaviour and text stay unchanged.

- Affected action: Task 10 acceptance, and Task 12 (which depends on it).
- Evidence: Task 2 line 47, Task 10 line 151, and `docs/designs/sc-issue-command.md:157`.
- Correcting the text (adding `user` to the Task 10 criterion) changes a named acceptance check, so this blocks.

### F2 — Task 8's revert criterion cannot hold for Task 3 (Medium)

Task 8 says "reverting any one of Tasks 1 to 5 … would turn at least one new test red". Task 3 edits only `SKILL.md`, and none of the new Task 8 tests depend on `SKILL.md` alone.

- The `orgs/` scan only sets an upper bound on where `orgs/` paths may appear. It still passes if `SKILL.md` is reverted.
- The `-X POST` plus `issue-field-values` test spans the whole skill folder, and `labels.md` from Task 1 satisfies it.
- Only the Task 7 return-contract test, which is updated rather than new, goes red when Task 3 is reverted.

The acceptance line is false as stated. An implementer would need to guess whether the updated test counts as a "new" test, so this is Medium, not blocking.

### F3 — "Exactly two writes" contradicts the Wave 5 steps (Medium)

Constraint line 23 says the skill "writes exactly two things to a created issue besides the issue itself". Task 2's Wave 5 sequence also applies the mode label, renames the issue and posts a pushback comment. The comment is a third write.

An implementer who reads the constraint strictly could drop the pushback comment, or write a test that rejects it. That is a guess between two readings, so Medium.

### F4 — Task 12 writes outside the allowed edit paths (minor note)

The constraint says "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/…/refs/`". Task 12 writes `./artifacts/owner-manual-check.md` and `./artifacts/t12-checks.log` in the plan package. The package is plainly meant to be exempt, but the text does not say so.

### F5 — The default-decisions list is inconsistent (minor note)

The constraints list three defaults the owner may reverse: the `orgs/` read, keeping `--type`, and keeping the mode labels. Task 12 records four, adding "area `tests` giving Test". The Task 12 acceptance criterion needs four, so the constraints list is incomplete.

## Follow-up candidates (Medium and minor, never trigger a revision)

- F2: name the Task 3 coverage. For example, add a new `SKILL.md` assertion, or reword the criterion to count the Task 7 test.
- F3: reword the constraint to "the only classification writes are…", or list the mode label, rename and pushback comment as allowed.
- F4: state that the package `artifacts/` directory is exempt from the edit-path constraint.
- F5: add the fourth default to the constraints list.

## Reviser brief

Blocking finding ids: **F1**.

- Revise only text a blocking finding names.
- Add no rule, mechanism or section that no blocking finding calls for, and cite the finding id on each added paragraph or table.
- Prefer deleting or narrowing to adding.
- Report the byte size before and after, with the bytes added and deleted per finding id.
- End with a `fixmap-v1` block that names, for each applied id, the changed hunk you edited. Write `declined <id>` with a reason, using the `rejected` action, for each id you did not apply.
- Leave Medium and minor findings alone.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read.", "anchor2": "every `gh api` path stays `user` or `repos/<R>/...`, with one stated exception", "refs": ["Task 10", "Task 2", "Constraints --claim unchanged"], "claim": "Task 10's acceptance line fails on the design doc's unchanged `gh api user -q .login` (line 157), which Task 2 itself allows, so it can only pass by editing --claim text that the constraints freeze."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Reverting any one of Tasks 1 to 5 in a scratch copy would turn at least one new test red: each new test asserts on the text that task adds.", "refs": ["Task 8", "Task 3"], "claim": "No new Task 8 test fails when only Task 3's SKILL.md edit is reverted, so the stated criterion is false for Task 3."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "It writes exactly two things to a created issue besides the issue itself", "anchor2": "type read-back; field POST and read-back; pushback comment", "refs": ["Constraints", "Task 2"], "claim": "The 'exactly two writes' constraint conflicts with the mode label, rename and pushback comment in Wave 5."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Then write `./artifacts/owner-manual-check.md` in this package.", "anchor2": "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`.", "refs": ["Task 12", "Constraints"], "claim": "Task 12 writes files outside the allowed edit paths without stating an exemption."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the four defaults the owner may reverse (the `orgs/` read exception, keeping the `--type` flag, keeping the mode labels, area `tests` giving Test)", "anchor2": "Decisions taken as defaults (the owner may reverse them later)", "refs": ["Task 12", "Constraints"], "claim": "The constraints list three reversible defaults while Task 12 requires recording four."}
```

verdict: FAIL
review: 1 of 3

**Covered.** I read `candidate.md` (sha256 `044809e3…3481`, matches the one given) against its `source.md`, which is the design spec it states as its requirements. I checked it against the repo as it stands: `tests/pr_submit/test_static_grep.py` (`CORE_PURE_FILES`, `_RESOLUTION_SCRIPTS`), `test_allowed_tools_cover_every_program`, the SKILL front matter, and the import graph of `conflicts.py`, `run_log.py` and `merge_guard.py`. I covered the Task 1–13 ordering and `Depends on:` lines, the acceptance criteria against the `source.md` section 4.1/4.2 tables, and the constraints. I did not run any test or any GitHub call. The repo snapshot already holds an implementation of this feature. I used it only as evidence of how the stated text reads when built, not as the thing under review.

**Result.** No blocking finding. Every constraint of `source.md` section 10 (symbol citations, complete dependency lines, Wave 0 hook, classification entries last, base-commit record, `loop-guard.md` 43→45) is carried into a task with an acceptance check. The three Medium items below are warnings, not failures.

## Findings

### Medium (follow-up candidates, not blocking)

**M1. The `resume_decision` signature cannot evaluate the row 4 re-entry it must perform (Task 4).**
- An implementer who follows the stated text builds `resume_decision(*, mode, ordinal, guard, read, pending, dangling_branch, published)` whose row 4 "re-enters `release_decision` with `push_completed=True`". `release_decision` needs `cycle_id`, `applied_edits` and `target_sha`, and the signature supplies none of them.
- Row 7 (`applied_edits == 0`) and row 8 (`read.head_sha == target_sha`) cannot be evaluated. The implementer must pick one of two readings:
  - Release without the head proof, which breaks the goal "ready only when the push is confirmed on the PR head".
  - Never reach `RELEASE`, which fails the `landed` and `published` acceptance cases.
- This is not blocking, because it needs that guess to produce a wrong outcome.
- The same gap is in `source.md` section 4.1. The repo implementation added extra parameters `applied_edits` and `target_sha` to `resume_decision`, which confirms the gap.
- Fix: add `cycle_id`, `applied_edits` and `target_sha` to the signature and to the row 4 acceptance case.

**M2. The Wave 0 bullet criteria contradict each other on "L3" (Task 9).**
- The text requires the bullet to carry "no L3 or `draft` condition". It also requires the same bullet to say that "at L3 with `--merge-guard off` the line … is printed", and to apply "in both modes".
- A test written to the first sentence ("fails when it names an L3 or `draft` condition") rejects the required `off` sentence.
- A test written to the second passes, but the first sentence says nothing about which wording is a "condition".
- Fix: say the bullet may mention L3 only inside the `off` sentence, and name the exact forbidden gating phrases.

**M3. The engage-failure message is not required to name `--merge-guard off` and print the clear command (Task 8).**
- `source.md` section 5 ("Engage fails") requires the message to do both.
- Task 8's criterion only requires the halt reason `draft_guard_unavailable`, so a ref without that text passes.
- That leaves the user with a draft-or-unknown PR and no pointer to the recovery command, against the goal of leaving every failure path in a reported state.
- The same shape applies to the "validation fails after engage" report, which Task 8 covers only through the generic held-exit list.

### Minor (notes)

- **N1.** Task 13's `git status --short` criterion lists "gitignored `.claude/` mirrors". Git status never shows ignored files, so that clause can never be observed.
- **N2.** Task 10 requires the pinned S5a and Wave 6 pre-push sentences to be "byte-identical" but compares only "the literal start text". A comparison against a start-text constant checks the prefix, not the full sentence.
- **N3.** Task 7 does not say the `autoMergeRequest` JSON field is a boolean. `gh pr view` returns an object or null, and `GuardRead.auto_merge_armed` is a bool, so the type conversion is left to the implementer.
- **N4.** Task 1 O1 and Task 8 speak of "one single place" where the cycle id is minted. `source.md` section 4.6 mints it at the end of Wave 3, yet CI-fix cycles engage from Wave 8. Task 10 covers the Wave 8 case with a separate bullet but does not say how the single mint place applies to it.
- **N5.** The plan has no CHANGELOG entry task, although the global changelog rule says to update `CHANGELOG.md` for significant changes. `source.md` does not require one.

## Reviser brief

None. No blocking finding is open.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "resume_decision(*, mode, ordinal, guard, read, pending, dangling_branch, published)", "anchor2": "each re-enter `release_decision` with `push_completed=True`", "refs": ["Task 4", "source 4.1 resume row 4"], "claim": "Row 4 must re-enter release_decision but the stated signature supplies no cycle_id, applied_edits or target_sha, so the head proof cannot be evaluated."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "carries no L3 or `draft` condition", "anchor2": "at L3 with `--merge-guard off` the line", "refs": ["Task 9"], "claim": "The Wave 0 bullet must have no L3 condition yet must say what happens at L3 with off, so a literal test of the first rule rejects the required sentence."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "halt with `terminal_halted` reason `draft_guard_unavailable` before any edit", "refs": ["Task 8", "source section 5 Engage fails"], "claim": "The required message naming --merge-guard off and the clear command on engage failure is not in any acceptance criterion."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and gitignored `.claude/` mirrors", "refs": ["Task 13"], "claim": "git status --short never lists gitignored paths, so that part of the criterion cannot be observed."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the literal start text recorded in `./artifacts/pre-build-gate.md`, as the existing pins write them", "refs": ["Task 10"], "claim": "Byte-identical sentence checks compare only a recorded start text, which checks a prefix, not the full sentence."}
```

verdict: PASS
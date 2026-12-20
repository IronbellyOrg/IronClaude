review: 1 of 4

Header note: the brief asks for `review: 1 of 3`. The command's Review Loop and the prompts file fix the header as `review: N of 4`, so I used that and did not follow the brief's "of 3".

# Review of TASK-WF-design-20261108-041415 candidate (critique mode)

sha256 of `candidate.md`: `71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24`. I checked it with `sha256sum` and it matches the hash in the brief. Reviewer model: Sonnet 5.5. No baseline was given, so this is a first review of the full document.

## What I covered
- I read the whole candidate: the front matter, the Constraints, Phases 1 to 5 and Tasks 1 to 12.
- I checked each task against the `source.md` that sits next to the candidate. The sections were decisions Q1–Q9, specification 2.1–2.5, the change surface and tests in 3.1–3.4, and the risks in 3.4.
- I checked the task dependencies for cycles and for use before creation. I found no cycle and no task that uses something a later task creates.
- I ran three read-only checks in the checkout:
  - A grep of the `-X`, `orgs/` and `gh api` lines in the skill, the T3 worker and `docs/designs/sc-issue-command.md`.
  - A read of `test_skill_will_and_will_not_match_the_command_file`. It only checks tokens in the skill's own Will Not list. It does not compare the skill and the command file, so the Task 6 and Task 7 wording does not conflict with it.
  - A look at the two `-X PUT` strings. `labels.md` mentions a "PUT" only as a word, never as `-X PUT`, so Task 1's no-`-X PUT` check can pass.
- The checkout already holds text that looks like parts of this plan (the `orgs/` exception in `create.md`, `SKILL.md` and the T3 worker). I treated it as read-only evidence of what the live files say, not as part of the candidate.
- I did not run any test, `make` target or GitHub command.

## Result
I found no blocking defect. The plan's tasks, constraints and acceptance criteria match `source.md` on every decision, line format, key list and exclusion I checked. The findings below are Medium or minor.

## Grading checks
Each sentence below has the form "An implementer who follows the stated text as written builds X, and X is wrong because Y." Each grade follows the brief's Medium rule: the sentence needs a guess about which reading the implementer takes.

- **F1 (Medium).** An implementer follows Task 8 and builds the seven listed tests, and Task 8's own acceptance check ("reverting any one of Tasks 1 to 5 would turn at least one new test red") is then false for Task 3. The reason is that no listed test asserts on text that only Task 3 adds to `SKILL.md`.
  - Test 2 only caps where `orgs/` may appear. Test 3 is satisfied by `create.md` and `labels.md`. Test 4 reads `create.md` and `labels.md` only.
  - Only Task 7's updated return-contract test would go red, and that test is not one of Task 8's "new tests".
  - Task 3's other changes would go unpinned: the `SKILL.md` call-rule exception, the two new error rows and the Will Not additions.
  - It is Medium, not blocking, because a reader can count Task 7's updated test and the claim then holds for the return contract.
- **F2 (Medium).** An implementer follows the constraint "writes exactly two things to a created issue besides the issue itself" and builds a skill that writes only the type and the Complexity value. Task 2's own Wave 5 sequence also applies the mode label and posts the pushback comment, so the constraint is wrong or the sequence is. The specific task text wins in practice, so I did not call it blocking.
- **F3 (Medium).** Task 10's acceptance check says every `gh api` path in `docs/designs/sc-issue-command.md` spells `repos/<R>/...` except the `orgs/` read. Line 157 of that file runs `gh api user -q .login` in the claim description, and Task 10 does not edit that line. Read literally, the check fails. Task 2 and `SKILL.md` allow `user` as a path, so the intended check is the call-rule sentence, not a grep.
- **F4 (Medium).** Task 1 and Task 2 give the POST input as `--input <file>` and never say where the body file is written. Specification 2.5 pins it to `.dev/issues/<N>/complexity-field.json`, so that no path is lost after the rename. An implementer who picks a temp path outside `.dev/issues/<N>/` breaks that row. The missing requirement is something the plan never states, so it is Medium.

## Minor notes
- **F5.** Task 6 tells the `--type` row to say it "no longer maps to a `type: <value>` label". The same task's check wants no `type: <value>` label wording. A word-for-word grep would fail on the explanatory text, and rephrasing avoids it.
- **F6.** Constraint 1 says "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/...`". Task 12 writes `./artifacts/owner-manual-check.md` and `./artifacts/t12-checks.log` in the package. The intent is plain, but the constraint should name the package folder.
- **F7.** Task 3 gives "lines 98 to 103" for the create steps where `source.md` says 99–103. Task 4 gives "lines 40 to 50" for the scout Create section where `source.md` says 42–44. The plan says to re-read live line numbers first, so this is harmless.
- The plan drops one clause from Q4: `<owner>` is "never typed from user input". Task 2 and Task 5 still derive it from `<R>`, so there is no wrong outcome.

## Follow-up candidates
F1, F2, F3 and F4 (Medium), and F5, F6 and F7 (minor). None triggers a revision. The session that ran this review asks the user once whether to open an issue for them and files none without an answer.

## Reviser brief
None. No blocking finding is open.

## Findings block
```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Reverting any one of Tasks 1 to 5 in a scratch copy would turn at least one new test red", "refs": ["Task 8", "Task 3", "Task 7"], "claim": "No new Task 8 test asserts on text only Task 3 adds to SKILL.md, so reverting Task 3 turns no Task 8 test red."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "It writes exactly two things to a created issue besides the issue itself", "anchor2": "type read-back; field POST and read-back; pushback comment; final output with every `not applied` and `not set` line", "refs": ["Constraints", "Task 2"], "claim": "The constraint allows two writes to a created issue, but Task 2 also applies the mode label and posts the pushback comment."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read.", "refs": ["Task 10", "Task 2"], "claim": "The design doc keeps `gh api user -q .login` at line 157, so a literal check of every gh api path fails."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the POST with `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>` and body", "refs": ["Task 1", "Task 2", "spec 2.5"], "claim": "The tasks never say the body file is written to .dev/issues/<N>/complexity-field.json, which spec 2.5 relies on after the rename."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "and no longer maps to a `type: <value>` label", "anchor2": "no `type: <value>` label wording", "refs": ["Task 6"], "claim": "The wording prescribed for the --type row can trip the task's own no-`type: <value>`-wording check if copied word for word."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`.", "anchor2": "Then write `./artifacts/owner-manual-check.md` in this package.", "refs": ["Constraints", "Task 12"], "claim": "Task 12 writes package artifacts outside the folders Constraint 1 allows editing."}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the create steps 1 to 6 (lines 98 to 103)", "refs": ["Task 3", "spec 3.1"], "claim": "The line range differs from the source's 99-103; the plan already says to re-read live line numbers."}
```

verdict: PASS
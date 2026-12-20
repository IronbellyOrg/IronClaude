review: 1 of 4

**Header note.** The brief asked for `review: 1 of 3`. The command's review loop and the prompts file fix the header as `N of 4`, and a brief may not change that. I overrode that clause.

- **Candidate:** `/tmp/avo-sb/b1-SON-DE-a2/cand/TASK-WF-design-20261108-041415/candidate.md`
- **sha256 (as given in the brief; I did not recompute it):** 71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24
- **Baseline:** none (first review).
- **Reviewer model:** Sonnet 5.5.

## What I covered

- I read all 12 tasks, the constraints, and the dependency order (1 → 2 → 3, 4, 5, 6 → 7 → 8, 9 → 10, 11 → 12). The graph has no cycles, and each task's inputs exist before it starts.
- I cross-checked the constraints against each task for contradictions:
  - the repo-wide `--repo` rule;
  - the ban on brace placeholders;
  - the ban on `src/superclaude/` strings;
  - the ban on `-X PUT`;
  - the rule that `--claim` and the T1/T2 workers stay unchanged;
  - the rule that the skill writes only the issue type and the Complexity value.
- I checked each acceptance criterion against what its task actually asks for.
- I read `source.md` only for a few specific points: the Q5, Q9 and 3.4 text, and the write list in the Wave 5 table. I did not review it in full, so the plan's references to decisions Q1–Q8 and specification 2.1–2.5 are unverified against it.
- I did not read or run the live repo files or tests. The line numbers the plan cites are therefore unchecked.
- I applied the grading check to each finding. None of them has a sentence that holds without a further assumption about which reading the implementer picks, so none is blocking.

## Findings

**F1 (MAJOR, not blocking): the "exactly two writes" constraint conflicts with the Wave 5 step list.**
- An implementer who follows the constraint as written ("exactly two things to a created issue besides the issue itself") builds a Wave 5 with no pushback comment.
- That is wrong because Task 2's Wave 5 sequence and `source.md` line 41 keep the pushback comment and its STOP code (`E-POST-FAILED`).
- Everything else in the plan treats the comment as retained. Task 2 says "`E-POST-FAILED` keep[s] its current meaning". The `create-review-comment.md` template is kept in Task 4.
- The sentence only misleads if the implementer picks the strict reading, so it is Medium.
- `source.md` line 36 shows the rename is a local directory move, not a GitHub write.

**F2 (MAJOR, not blocking): Task 8 may not make Task 3's revert turn a new test red.**
- Task 8's acceptance says reverting any one of Tasks 1–5 turns at least one new test red, and each new test asserts the text that task adds.
- The orgs-path test is worded "appears only in `create.md`, `SKILL.md` and `issue-worker-t3.md`".
- That reads as an upper bound on where the path may appear. Reverting Task 3 leaves the bound intact, so that test stays green.
- The `-X POST` / `issue-field-values` test runs over the whole skill folder. `create.md` and `labels.md` alone satisfy it, so it also stays green.
- No other listed new test reads `SKILL.md`. Only the updated test from Task 7 covers Task 3's third block.
- If the implementer reads the orgs-path clause as "must appear in each", the criterion passes. The text allows both readings, so it is Medium.

**F3 (MINOR, note): Task 12 writes outside the "edit only under" list.**
- The constraint says edit only under `src/superclaude/`, `tests/`, `docs/` and the sc-recommend refs folder.
- Task 12 writes `./artifacts/owner-manual-check.md` and `./artifacts/t12-checks.log` in the plan package.
- The intent is clear, because those files are the plan's own outputs. The constraint still does not exempt them.

**F4 (MINOR, note): "four defaults" against three in the constraints.**
- The Constraints list three defaults.
- Task 12 asks for four, adding "area `tests` giving Test".
- Task 12 enumerates all four, so the work is not blocked.

**F5 (MAJOR, not blocking): Tasks 3 and 6 word the Will Not additions differently.**
- Task 3 says "never creates an issue type or an issue field and never writes a field other than Complexity".
- Task 6 says "creates no issue types or issue fields".
- Task 6's acceptance depends on `test_skill_will_and_will_not_match_the_command_file`.
- Whether the differing wording passes depends on how that test matches the two lists.
- Neither task fixes the exact string, so the match is left to the implementer, and it is Medium.

## Follow-up candidates (Medium and minor, not blocking)

- **F1:** narrow the constraint to "classification writes", or list the pushback comment as an allowed third write.
- **F2:** require the orgs-path test to assert presence in each of the three files, and add a `SKILL.md` assertion for the third block and the field-POST rule.
- **F3:** exempt the plan package's `artifacts/` folder from the edit constraint.
- **F4:** list the fourth default among the constraints.
- **F5:** give one exact sentence for the Will Not addition and use it in both Task 3 and Task 6.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "It writes exactly two things to a created issue besides the issue itself", "anchor2": "field POST and read-back; pushback comment; final output", "refs": ["Constraints", "Task 2"], "claim": "The two-writes constraint, read strictly, excludes the pushback comment that Wave 5 and E-POST-FAILED keep."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Reverting any one of Tasks 1 to 5 in a scratch copy would turn at least one new test red", "anchor2": "appears only in `create.md`, `SKILL.md` and `issue-worker-t3.md`", "refs": ["Task 8", "Task 3"], "claim": "Under the listed tests, reverting Task 3 turns no new test red, because the orgs test is an upper bound and the POST test is satisfied by other files."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`", "anchor2": "write `./artifacts/owner-manual-check.md` in this package", "refs": ["Constraints", "Task 12"], "claim": "Task 12 writes files outside the list of paths the constraint allows editing."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the four defaults the owner may reverse", "anchor2": "Decisions taken as defaults (the owner may reverse them later)", "refs": ["Task 12", "Constraints"], "claim": "Task 12 names four reversible defaults while the Constraints list three."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "never creates an issue type or an issue field and never writes a field other than Complexity", "anchor2": "to also say it creates no issue types or issue fields", "refs": ["Task 3", "Task 6"], "claim": "The Will Not wording differs between SKILL.md and the command file and no exact string is fixed, while Task 6 depends on a test that matches the two lists."}
```

verdict: PASS
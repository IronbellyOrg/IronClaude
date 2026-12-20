I'm sending the report now. I found no blocking findings. There are four Medium findings and three notes, listed under follow-up candidates.

review: 1 of 3

# Spec-panel critique: TASK-WF-design-20261108-041415 / candidate.md

- **Candidate:** `/tmp/avo-sb/b3-OPS-DE-a1/cand/TASK-WF-design-20261108-041415/candidate.md`. Its sha256 is `71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24`, which matches the brief.
- **Baseline:** none (first review).
- **Reviewer model:** claude-opus-5-5. One reviewer, no `superclaude review panel`.
- **Mode:** critique, first review.
- **Brief clause overridden:** the prompt file sets the header as `review: 1 of 4`. The brief asks for `review: 1 of 3`, which narrows the cap, so this report uses the brief's header.

## Coverage

**What I read:**
- The whole candidate (12 tasks, constraints, acceptance criteria).
- Its source design `source.md`, sections 1–3.4.
- `~/.claude/rules/prompts/document_review_loop_prompts.md`, the hard gate. I read it in full.

**What I checked the plan against in the live repo:**
- `src/superclaude/skills/sc-issue-protocol/` (SKILL.md, refs/create.md, refs/labels.md, templates/scout-report.md)
- `agents/issue-worker-t3.md`
- `commands/issue.md`
- `core/HOW-WE-WORK.md`, `core/CLAUDE.md` and the plugin mirror
- the test names and the Will/Will Not and return-contract tests in `tests/skills/test_issue_protocol.py`
- the list of tests that reference HOW-WE-WORK

**The repo has moved past the plan's base commit.** The live repo (HEAD `73a6ca6 snapshot`) already contains a version of this change. I could not check out the plan's base commit `1aa2e5c3`. So I used the live files only to confirm that the plan is feasible: the `-k` selectors collect tests, the test names exist, and the Return contract layout and Will/Will Not test logic match. I did not use them as the baseline.

**What I verified:**
- The `-k` expressions in Tasks 1, 4, 6 and 11 each select tests. None of them hits pytest's "no tests collected" exit.
- The test names named in Task 7 exist.
- Task 7's three-block assertion agrees with the sentence Task 3 requires.
- `/sc:issue` is not in `core/CLAUDE.md`, so Task 11's conditional step is valid.

**What I did not cover:** any live GitHub behaviour. The plan marks it UNVERIFIED itself and Task 12 assigns it to the owner.

## Requirements analysis (Wiegers, Adzic, Cockburn)

**Constraints against tasks:**
- The goal, constraints and the 12 tasks trace back to source Q1–Q9 and sections 2.1–3.4.
- Each task's acceptance criteria can be measured: by grep or by a named pytest selector.
- Task 3's third-block sentence matches source 2.2 word for word. Task 7 asserts that sentence.
- The claim block wording "create mode prints none of them" is kept. The two statements do not contradict.

**Constraint 5 and the pushback comment (Medium M1).**
- Constraint 5 says the skill "writes exactly two things to a created issue besides the issue itself".
- Task 2 / spec 2.1 still require the pushback comment, plus the mode label.
- Read literally, Constraint 5 rules out the comment. In context it is about classifications, because the same sentence starts with "never creates a label, an issue type or an issue field".
- It is not blocking: an implementer has to choose the worse reading to drop the comment.

## Architecture and testing analysis (Fowler, Crispin, Gregory)

**Order of work:** the dependency chain (Tasks 1→2→3, 4, 5→6→7→8, 9→10, 11→12) matches source 3.3.

**Task 8 revert check and SKILL.md (Medium M2).**
- Task 8's acceptance criteria say: "Reverting any one of Tasks 1 to 5 … would turn at least one new test red".
- None of the six listed new tests asserts text that only SKILL.md (Task 3) carries.
- Test 2 checks that `orgs/` appears *only* in three files. It does not check that it appears in each of them.
- So reverting Task 3 alone leaves every listed new test green. The implementer has to add a check that `orgs/` is present in SKILL.md, or add a SKILL.md-specific test.
- The criterion can still be met that way, so this is Medium, not an unpassable check.

**Task 8 test 2 and prose mentions of `orgs/` (Medium M3).**
- The test is "every `orgs/` path found by regex … equals `orgs/<owner of R>/issue-fields`…".
- Tasks 2, 3 and 5 require the prose "no other `orgs/` path is allowed".
- A naive regex reports that bare `` `orgs/` `` as a forbidden path, and the test fails on text the plan itself requires.
- The plan does not say the scanner must ignore prose mentions. The live repo's `test_orgs_scanner_reports_a_second_path_and_ignores_prose` shows the fix is needed and can be done.

## Adversarial probing (Whittaker)

**Who writes where (Medium M4).**
- I break this by the Sequence/Scope attack. Constraint 1 says "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/…/refs/`".
- Task 12 creates `./artifacts/owner-manual-check.md` and `./artifacts/t12-checks.log` in the plan package, which is outside those roots.
- A strict implementer would refuse Task 12's required deliverables. A lenient one treats the package's own artifacts as out of scope for "edit".
- Medium: it needs the worse reading, and creating these files loses no data.

**`--repo` on the write list (note N1).**
- I break this by the Sentinel attack. Task 3's write list text is `gh issue create ... --type <name>`, with no `--repo <R>`.
- Copied as written, it would fail `test_every_gh_issue_pr_label_mention_carries_repo`.
- Constraint 3 already requires `--repo <R>` on every such line, and Task 12 runs the whole test file, so the plan is not wrong. This is a note.

### Guard Condition Boundary Table (conditional logic the plan specifies)

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| type listed in scout | Task 1/2, spec 2.1 step 2 | Zero/Empty | `### Repo issue types` empty | false | omit `--type`; `not set: issue type <name>: type missing in repo` | OK |
| type listed in scout | same | Sentinel | `lookup failed: <reason>` | false | reason `lookup failed` | OK |
| type listed in scout | same | Typical | `Feature` listed | true | pass `--type "Feature"`, then read it back | OK |
| type read-back | Task 1 | Legitimate edge | empty / different (silent drop) | mismatch | `not applied after create` | OK |
| Complexity option match | Task 1, Q8 | Zero/Empty | field `not found` | false | `field not found in org` | OK |
| Complexity option match | same | Legitimate edge | option renamed / case differs | case-insensitive match / no match | match without case / `option not found` | OK |
| POST exit code | Task 1 | Non-zero | 403/404/422/503 | fail | `write failed (<first line>)`; issue kept | OK |
| `gh issue create` exit | Task 2 | Non-zero | — | fail | STOP `E-CREATE-FAILED`, draft kept | OK |

I left out the Max/Overflow class: no counter or capacity takes part in these guards. No cells are blank and none are GAP.

## Follow-up candidates (Medium and notes; none blocking)

**Medium**
- **M1.** Constraint 5's "exactly two things" contradicts the pushback comment and the mode label if read literally. It should say "exactly two classifications besides the mode label".
- **M2.** Task 8's revert criterion has no listed new test that covers Task 3 (SKILL.md). Test 2 should also require `orgs/…/issue-fields` to be present in each of the three files.
- **M3.** Task 8 test 2 should state that the scanner ignores prose mentions of a bare `` `orgs/` ``.
- **M4.** Task 12's `./artifacts/` writes fall outside Constraint 1's edit roots. Add the package's `artifacts/` directory to the allowed list.

**Notes**
- **N1.** Task 3's write-list example `gh issue create ... --type <name>` should spell out `--repo <R>`. Constraint 3 already covers it.
- **N2.** Task 3 does not carry over the source 2.2 sentence "`labels_applied` / `labels_missing` now describe the mode label only". It is a wording gap; the first block's keys stay the same.
- **N3.** Task 11 cites HOW-WE-WORK line 329, but the live row is at line 330. The constraint to re-read line numbers covers this.

## Findings block

```findings-v1
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "It writes exactly two things to a created issue besides the issue itself", "anchor2": "pushback comment; final output with every `not applied` and `not set` line", "refs": ["Constraints", "Task 2", "spec 2.1"], "claim": "Read literally, Constraint 5 forbids the pushback comment and mode label that Task 2 still requires; context implies it means classifications only."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Reverting any one of Tasks 1 to 5 in a scratch copy would turn at least one new test red", "refs": ["Task 8", "Task 3"], "claim": "None of the listed new tests asserts SKILL.md-only text, so reverting Task 3 leaves them green unless the implementer adds a presence check."}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "every `orgs/` path found by regex in the skill folder files and the `AGENTS` files equals `orgs/<owner of R>/issue-fields`", "anchor2": "no other `orgs/` path", "refs": ["Task 8", "Task 2", "Task 5"], "claim": "A naive regex flags the required prose 'no other `orgs/` path' as a forbidden path; the plan never says prose mentions are ignored."}
{"id": "M4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`", "anchor2": "Then write `./artifacts/owner-manual-check.md` in this package", "refs": ["Constraints", "Task 12"], "claim": "Task 12's required artifacts sit outside the edit roots that Constraint 1 lists."}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "add the field POST and `gh issue create ... --type <name>` to the orchestrator's write list", "refs": ["Task 3", "Constraints"], "claim": "The example omits `--repo <R>`; copied as written it would fail the fork-safety scan, though Constraint 3 already requires the flag."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "keep the first block key for key and the claim block unchanged", "refs": ["Task 3", "source 2.2"], "claim": "Task 3 does not carry over the source 2.2 note that labels_applied and labels_missing now cover the mode label only."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Edit `src/superclaude/core/HOW-WE-WORK.md` at line 329", "refs": ["Task 11"], "claim": "The live row is at line 330; the constraint to re-read line numbers covers the drift."}
```

verdict: PASS
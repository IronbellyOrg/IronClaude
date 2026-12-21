### Variant 1 Advocate (sonnet:analyzer) — Round 2 rebuttal

**1. Answers to the Variant 2 advocate**
- **F3 graded Major.** Conceded. Task 6 and Task 7 deliver both criteria in substance (plan lines 96-97). The gap is a missing REQ-1153001/REQ-1153002 trace, so Medium at most, close to a Note.
- **F5 is close to a Note.** Conceded. An executor reading the fake gh output has to parse JSON, and the existing driver already does this.
- **F2 graded non-blocking is light.** Not conceded. Task 4's acceptance (plan line 73) runs `test_conflict_sync_protocol.py`. A literal copy of the fence therefore fails at Task 4 and is fixed there, so it does not block the plan.
- **I missed the coverage-matrix gap (their F3).** Conceded. I did not open `coverage-matrix.yaml`, and a Note is plausible.
- **Trust, two points.** Their reading of "OpenAI ChatGPT" on a haiku-pinned card stands. Their "I ran nothing" stands too. Both are about weight of evidence, not about the findings.

**2. What changed my view**
Their own concession that Variant 2's F1 contradicts its Deviations table (MEDIUM) moves me. So does their point that F3 is only traceability. Together these narrow the real disagreement to one thing: whether the scope contradiction is the only blocker. I still say yes.

**3. Final positions**

**(a) Lint/type gap (`source.md:33`): Medium, not blocking.**
- A grep of the plan folder for lint, ruff and mypy hits only `source.md:33`. No plan task covers it, and Task 5 runs only `make verify-sync`.
- There is a backstop, but only in some runs. `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:37` makes the regression gate run "the test and lint commands that the repository's Makefile, CLAUDE.md or README names" before any commit or push.
- That line is added "at level full-submit only" (`worker-brief.txt:13`), so a run at any other level gets no lint check.
- Q6 in `sc-implement-protocol/SKILL.md:155` runs lint, but `SKILL.md:13` says "Lint/tests are extras, never the verdict".
- So the gap is real and nothing guarantees a lint check. No named decision or deliverable depends on it, though. The fix is one line: add `make lint` to Task 7's acceptance.

**(b) Scope contradiction C-001: move the tests into listed files. Do not widen Files.**
- Widening changes an owner-approved line (`source.md:32`). Moving needs no decision, because `source.md:20` and `:22` already list homes for the step 10(d) pins: `test_pr_open_check.py` and `test_static_grep.py`.
- For Task 2's HALT_REASONS test, the file to use is `tests/pr_submit/test_pre_pr_checks.py`. It is listed at `source.md:19` and exists.
- It already imports from `superclaude.pr_submit.conflicts` (line 18, `merge_parent_ok`), and Task 1 edits it first.
- `test_pr_open_check.py` is the wrong home. Task 7 creates it, and Task 7 runs after Task 4, which depends on Task 2. Task 2's own acceptance could not be checked in time.
- The existing overlap test stays in `test_conflicts_core.py`. It only reads `c.HALT_REASONS` (`test_conflicts_core.py:1304-1305`), so it needs no edit.

**(c) Fence first-word hazard C-004: Medium.**
- `test_allowed_tools_cover_every_program` (`test_conflict_sync_protocol.py:724-746`) takes the first word of each fenced line and requires it to be in `{git, gh, uv, make, jq}`.
- A fence line starting `ls-remote` fails that test.
- The plan prescribes that form at line 68. The source of it is `live-merged-pr-observation.txt:9`, which says "git" was left out only so a text search stays clean.
- Task 4's acceptance runs this test file, so the failure shows at Task 4 and an executor can add `git`. That is why it is not blocking.
- It stays a Medium defect in the plan text, not a Note. The prescribed form is wrong, and the correction is cheap and compatible: `git ls-remote origin "refs/heads/..."` still contains the substring that Task 3's acceptance requires.

**Confidence changes**
- C-001: 85 to 85. Unchanged. The repair now names the file, `test_pre_pr_checks.py`.
- C-002 / X-001: 65 to 80, for Medium and non-blocking.
- C-003: 75 to 65, because the grade drops to Medium or Note.
- C-004: 80 to 80, Medium.
- C-005: 80 to 75, Note.
- C-006: 55 to 65, Variant 2's Note accepted, though I did not read the matrix myself.
- A-002: Medium (see (a)).
- A-003: now confirmed (see (b)).

I did not verify the line anchors in Variant 2's matrix claim.

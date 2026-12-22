---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261221-010438
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Bind comment recommendations to their own reply and record repeated ones (issue 1051)

Source: ./source.md
Goal: A judge reply that recommends a comment on an issue it does not rule Overlap is refused by the validator, and the merge records how many distinct replies named each comment target on one line, so two replies naming the same issue lead to one comment and the second agreement is kept.

## Constraints

- Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `tests/skills/test_issue_build_shortlist.py` and `tests/skills/test_issue_post_guards.py`. Do not touch `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md`, `src/superclaude/agents/issue-judge-t2.md`, `tests/skills/test_worker_contract.py` or any quote-retention behaviour (that is issue 1080).
- Owner ruling (issue 1051, 2026-12-20): two comment recommendations that name one existing issue count once, lead to one comment there, and the second agreement is recorded. The merge keeps its refusal of two identical complete replies and never rejects a comment target that another reply ruled; only the validator binds a comment line to its own reply.
- In `src/superclaude/skills/sc-issue-protocol/refs/create.md` edit only line 34 (Wave 1b paragraph) and line 109 (Contradiction prompt rule paragraph). Leave byte-identical every paragraph that contains the text `gh api` (lines 9, 20, 22, 115, 121 and 122): `tests/skills/test_worker_contract.py` pins such paragraphs by exact text.
- The annotation text is plain ASCII with no dash character: `(recommended by <N> replies)`, written only when N is above 1 on a `comment on #<M> instead` line. A single reply keeps the bare phrase, and `post with the overlap stated` stays bare and deduplicated, so the single-reply assertions of the existing tests keep passing.
- Never stage or commit anything under `.claude/`; run `make sync-dev` before `make verify-sync` and edit only the `src/` side.

## Phase 1: Bind comment recommendations to their own reply

## Task 1: Refuse a comment recommendation whose target the same reply does not rule Overlap

Covers: REQ-1051001, REQ-1051003

In `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, function `problems_of` (defined at line 81; its line loop runs from line 126 and its dependency check sits at lines 192 to 203), read the `## Recommendation` section and bind each comment line to a ruling of the same reply.

Add a module constant beside `DEPENDENCY_RE` (line 46): `COMMENT_RE = re.compile(r"comment on #(\d+) instead")`. In the line loop, where the `SECTIONS` branch (lines 128 to 131) sets `in_rulings` and `in_dependencies`, also set an `in_recommendation` flag that is true only after the heading `## Recommendation`, and reset it to false on any other line that starts with `#`, so a comment under an unknown heading such as `### x` is ignored exactly as the merge ignores it (`merge_related_issues.py` lines 81 to 83) (R2:M3). For a nonblank line inside that section that does not start with `<!--`, and before the `continue` at lines 144 and 145 (as the dependency block at lines 132 to 143 does, because a check placed after that `continue` never runs on a recommendation line) (R2:M3), normalise it exactly as `_line_text` of `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py` does (line 108: remove a leading `- `, then strip backticks, asterisks and spaces) and `COMMENT_RE.match` it at the start of the normalised line (first target only, as the merge reads it with `_REC.match` at lines 61 and 151). Record the line number and the integer target of each match. After the loop, next to the dependency check, add one problem for each recorded line whose target has no completed Overlap ruling in this reply (`kind_of.get(target) != "Overlap"`): the reason text is exactly `the comment recommendation has no completed Overlap ruling for that issue`. The check runs with and without the `members` argument. Lines that do not match (`post with the overlap stated`, `None`, a capitalised `Comment on ...` line, the placeholder `comment on #<M> instead`, a line that only mentions the phrase mid-sentence) are ignored, as the merge ignores them. Update the module docstring (lines 15 to 23) with one sentence that says a comment recommendation must name an issue that the same reply rules Overlap.

Acceptance criteria:
- A reply that rules #702 as Overlap and recommends `comment on #702 instead, because x` returns no problem from `problems_of(text, {702})` and none from `problems_of(text)`.
- A reply that rules #702 as Related, Blocks, Blocked by, Duplicate or None and recommends `comment on #702 instead` returns exactly one problem with the reason `the comment recommendation has no completed Overlap ruling for that issue`, reported at the recommendation line.
- A reply that rules only #703 and recommends `comment on #702 instead` returns that same single problem, with and without `members`.
- `comment on #7020 instead` is checked against #7020, never against #702.
- The bullet, backtick and bold shapes (`- comment on #702 instead`, `` `comment on #702 instead` ``, `**comment on #702 instead**`) bind exactly like the bare line; `post with the overlap stated`, `None`, `Comment on #702 instead` and `comment on #<M> instead` produce no problem.
- The existing check of an unfilled template (`tests/skills/test_issue_post_guards.py` lines 214 to 223, exactly one problem `the file holds no completed ruling row`) still holds, and `uv run pytest tests/skills/test_issue_post_guards.py` passes.

## Phase 2: Prove the binding

## Task 2: Add the validator binding tests to the post-guard test file

Covers: REQ-1051003

Depends on: Task 1

In `tests/skills/test_issue_post_guards.py` change the helper `_reply` (line 377, signature `_reply(rows, dependencies="None")`) to take an optional `recommendation="None"` argument and write it under `## Recommendation` in place of the fixed `None` line; every existing caller keeps its behaviour. Add the tests below after the dependency tests that end at line 441, using `_row` (line 395) and `_reasons` (line 399).

Acceptance criteria:
- A test shows a comment on a ruled Overlap of the same reply is accepted, with and without `members`, for the shapes bare, trailing reason, bullet, backtick and bold.
- A parametrised test shows a comment on an issue ruled Related, Blocks, Blocked by, Duplicate or None, and on an issue the reply does not rule, is refused with `["the comment recommendation has no completed Overlap ruling for that issue"]`, with and without `members`.
- A test shows two unbound comment lines in one reply give two reasons, and one bound plus one unbound line give one reason.
- A test shows the ignored lines (`None`, `post with the overlap stated`, `Comment on #702 instead`, `comment on #<M> instead`, `do not comment on #702 instead` and an empty Recommendation section) give no reason, and that `comment on #7020 instead` binds to #7020.
- A test shows a `comment on #702 instead` line under a `### x` heading, with #702 not ruled Overlap, gives no reason (R2:M3).
- A command-line test writes a reply file, a group file and a description file into `tmp_path`, calls `check.main([...])` with `--file`, `--group` and `--description` (as the existing test at line 282 does), and asserts exit code 1 and the printed line `line <n>: the comment recommendation has no completed Overlap ruling for that issue` for an unbound reply, and exit code 0 for a bound one; the printed output holds no file text.
- A test of one whole reply, built with `_reply` and `_row`, rules #2 Overlap, #3 Related and #5 Blocks, has the recommendation `comment on #2 instead`, the dependency line `Blocks #5` and a trailing `None`-style comment, and gives no problem (exit 0); the same reply with the recommendation `comment on #3 instead` gives exit 1 with exactly one reason, `the comment recommendation has no completed Overlap ruling for that issue` (M2).
- Each new refusal test fails when the check of Task 1 is removed, and `uv run pytest tests/skills/test_issue_post_guards.py` passes.

## Phase 3: Record repeated comment recommendations in the merge

## Task 3: Count the distinct replies that named each comment target and annotate a repeat

Covers: REQ-1051001

In `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, function `merge` (defined at line 112), keep each reply's recommendation lines as their own list instead of one flat list: replace `recs += part_recs` (line 127) so that `recs` becomes a list of per-reply lists. In the recommendation loop (lines 149 to 161) keep the existing rules that decide which phrase a line becomes (`_REC.match` of `_line_text(line)`; `post with the overlap stated`; `comment on #<M> instead` only when #<M> is in the combined `overlaps`; every other line dropped), but for each reply count a phrase at most once, and keep an insertion-ordered count of replies per phrase. Write the section at line 171 from that count: a `comment on #<M> instead` phrase named by N replies with N above 1 is written as `comment on #<M> instead (recommended by <N> replies)`; a count of 1 stays the bare phrase; `post with the overlap stated` stays one bare deduplicated line. Do not add a rejection for a target that another reply ruled, and keep the refusal at lines 124 and 125 (`merge: issue #<N> has two rulings`) and the checks at lines 129 to 137 unchanged. Update the module docstring (lines 22 to 27) so it says a recommendation keeps only the phrase, and that a comment phrase named by more than one reply also keeps that number of replies; the number is built from an integer, so a judge's free text still never reaches the merged file.

Acceptance criteria:
- Two replies, reply 1 ruling #2 Overlap and reply 2 ruling #3 Related, that both recommend `comment on #2 instead` merge with no problem into a `## Recommendation` section whose only line is `comment on #2 instead (recommended by 2 replies)`; three such replies give `(recommended by 3 replies)`. This Related fixture asserts only the merge's own problem list, exactly one recommendation line and the annotated text, not `check.problems_of` (M1).
- One reply that repeats `comment on #2 instead` twice gives the bare line `comment on #2 instead`.
- Two Overlaps (#2 and #3) that each recommend their own comment give two bare lines, one per target, in the order first seen.
- `post with the overlap stated` named by two replies gives one bare line, and the single-reply assertions at `tests/skills/test_issue_build_shortlist.py` lines 235 and 260 still hold.
- Two identical complete replies still give `merge: issue #2 has two rulings` and empty text.
- A recommendation naming #5 (ruled Blocks) or #99 (not ruled) is still dropped silently, as the cases at lines 284 to 299 of that test file require.
- No `.md` text a judge wrote, such as the words after `because`, appears in the merged file. The annotated-line fixture is two replies that both recommend `comment on #2 instead`: reply 1 rules #2 Overlap and reply 2 rules #3 Duplicate or Blocks with both quotes, or `| #3 | None |` (never `| None | None |`). The merged text of the annotated-line fixture passes `check.problems_of(text) == []` on that named fixture only, because the helper `_row` defaults to kind Related and a merged Related row holds no quote (M1).
- Lint passes for the file: `make lint`.

## Phase 4: Prove the merge counting

## Task 4: Add the two-reply regression and the merge cases to the shortlist test file

Covers: REQ-1051002

Depends on: Task 1, Task 3

In `tests/skills/test_issue_build_shortlist.py` add, after the dropped-recommendation test that ends at line 299, tests using the helpers `_part` (line 211) and `_row` (line 218); the file already loads both `merge` and `check`.

Acceptance criteria:
- The two-reply regression (REQ-1051002) merges reply 1 (rules #2 Overlap) and reply 2 (rules #3 Related), both recommending `comment on #2 instead`, and asserts that the merge's own problem list is empty, exactly one recommendation line, and that the line is `comment on #2 instead (recommended by 2 replies)`, without calling `check.problems_of` (M1); it fails against the code before Task 3.
- A test with three replies asserts `(recommended by 3 replies)`; a test with one reply repeating its line asserts the bare line; a test with two Overlaps that each recommend their own comment asserts two bare lines; a test with `post with the overlap stated` from two replies asserts one bare line.
- A parametrised test over the shapes bare, `- `, backtick, bold and trailing reason asserts the merge counts them as one phrase across two replies, and that the validator refuses the same line exactly when the reply rules the target as Related (the parity of the two scripts).
- A test asserts two identical complete replies that carry a recommendation still give `merge: issue #2 has two rulings` and empty text.
- A test asserts a comment target ruled Overlap in another reply is counted and not rejected by the merge, and that `check.problems_of` refuses the unbound reply for its own group.
- A command-line test writes a shortlist file and the two reply files of the annotated-line fixture (M1) into `tmp_path`, calls `merge.main([...])` with `--shortlist`, `--out` and the two parts, asserts exit code 0, that the written file holds the annotated line, and that `check.problems_of` of the written text returns no problem.
- `uv run pytest tests/skills/test_issue_build_shortlist.py` passes and `make lint` passes.

## Phase 5: State the counting unit in the rules

## Task 5: Document the counting unit and the validator refusal in the create rules

Covers: REQ-1051001

Depends on: Task 1, Task 3

In `src/superclaude/skills/sc-issue-protocol/refs/create.md` edit line 109 (the Contradiction prompt rule paragraph): after the sentence that ends `when more than one does, the issue is posted with every overlap stated`, add that the unit that counts is the distinct existing issue, that several replies naming the same #<M> are one recommendation, that a trailing `(recommended by <N> replies)` on a `comment on #<M> instead` line only records that <N> replies named that issue and is never a count of Overlaps, and that recommendations for two different issues are two. Edit line 34 (the Wave 1b paragraph): add that the validator refuses a `comment on #<M> instead` line whose #<M> the same reply does not rule Overlap, and that the merge writes the number of replies on a repeated comment line. Keep unchanged every substring pinned by tests: the sentences at `tests/skills/test_issue_create_kinds.py` lines 333 to 338, the command strings at `tests/skills/test_issue_protocol.py` lines 2093 to 2118, and the phrases at `tests/skills/test_issue_create_question_scenarios.py` lines 500 to 504 and 555 to 562. Leave every other line of the file byte-identical.

Acceptance criteria:
- `git diff` of `src/superclaude/skills/sc-issue-protocol/refs/create.md` shows changes only on the lines numbered 34 and 109 of the original file; no paragraph that contains `gh api` changes.
- Line 109 states that the unit is the distinct existing issue, that the suffix `(recommended by <N> replies)` records agreement and is never a count of Overlaps, and keeps the sentence `A comment goes to exactly one existing issue per run.`
- Line 34 states the validator refusal and the merge annotation, and keeps the strings `STOP \`E-RELATED-INVALID\`` and the two command strings pinned by `tests/skills/test_issue_protocol.py`.
- `uv run pytest tests/skills/test_issue_create_kinds.py tests/skills/test_issue_create_question_scenarios.py tests/skills/test_issue_protocol.py tests/skills/test_issue_judge_agents.py tests/skills/test_worker_contract.py` passes.
- Running `uv run python .dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/cli_replay.py` from the repository root after the change prints `validate reply 2: exit=1` with the new reason and a merged recommendation line that is exactly `comment on #2 instead (recommended by 2 replies)`; the final `validate merged file` step still exits 1 with the Related quote reason (issue 1080, out of scope), which is expected, and no fix of it is attempted (R2:M4). Its output is saved to `./artifacts/t5-cli-replay.log`, which ends `exit=1` for that step (R2:M4).
- The full suite `make test`, `make lint` and `make verify-sync` (after `make sync-dev`) pass, and no path under `.claude/` is staged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/create.md:3

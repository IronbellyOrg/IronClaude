---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue10-20261202-081159
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Align the review-loop prompts and add the spec-panel loop test (issue 1003, RP-6)

Source: ./source.md
Goal: The shared review-loop prompt file carries the changed-surface review scope, the held-count line and the changed-hunk fix map that pull request 1048 already put in both spec-panel command files, in its source and plugin copies, and one deterministic test drives review 1, revision, review 2, a second revision and escalation at review 3 while counting that no fourth review starts.

## Constraints

- Do exactly what the accuracy check in `.dev/issues/1003/accuracy-check.md` says remains: the shared prompt file and the one loop test. Do not redo the command-file fold of pull request 1048: leave `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` unchanged.
- Allowed files: `src/superclaude/rules/prompts/document_review_loop_prompts.md`, its tracked byte copy `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`, the new `tests/review/test_review_loop_end_to_end.py`, the existing `tests/skills/test_spec_panel_review_loop.py`, and this package. The plugin prompt copy is not on the issue's allowed list; it is included because `tests/skills/test_review_brief_placement.py` (`test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`) requires it to be byte-equal to the source copy, so editing only the source copy breaks that test. Record this addition in the evidence file of Task 6.
- Prose only for the prompt file: keep the cap (2 fix cycles, 3 reviews), the grading rules, the findings-v1 and fixmap-v1 formats and the review-panel paragraph as they are. Port nothing from stoprule or the archived diffgate program.
- Do not change the review engine (`src/superclaude/cli/review/`), the reflect contract 1.9.0 stable fields, the tier file or the panel templates. If the no-fourth-review proof needs a production edit outside the allowed files, stop that task, write the need into the evidence file of Task 6 for the pull request body, and do not widen the scope.
- A brief inside the prompt file is a single quoted line that may hold no double quote character (`tests/skills/test_review_prompt_overrides.py` matches it with the pattern `- <label>: "([^"]+)"`), and it may not use quota, any-severity-FAIL, assume-defects or apply-all wording.
- The prompt file may not contain the text `src/superclaude` (`tests/review/test_review_rules_text.py`).
- Never stage anything under `.claude/`; `make sync-dev` output there is not a deliverable.
- Run Python through `uv run`. Changed-line budget for the whole change: under 400 lines (an estimate to check in Task 6, not a verified size).

## Phase 1: Carry the changed-surface and held-count contracts into the re-review brief

## Task 1: Add the review surface and the held-count line to the RE-REVIEW prompt

Edit `src/superclaude/rules/prompts/document_review_loop_prompts.md` only. Read pull request 1048's wording in Review Loop bullet 5 of `src/superclaude/commands/spec-panel.md` ("Re-review output") and carry the same contract into the RE-REVIEW prompt. Do not touch the command file.

- In the re-review core (the bullet list between the ROLE table and the quoted Re-review brief), add one bullet named "Review surface and held count", placed before the "Self-check before the verdict" bullet. It states: the review surface is the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings; the rest of the document is read-only context that cannot widen the surface; each finding carries `origin=changed` or `origin=unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it; a finding outside the surface is never blocking; an empty diff leaves every prior blocking finding open and still counts as a review; a re-review with no open blocking finding ends with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn`, where N counts the critical or major findings deferred, demoted or withdrawn in this review and zero is written as 0.
- In the quoted Re-review brief (one line, no double quote inside), add one short sentence that restates the surface and the coverage line, and keep every existing phrase of that brief.
- Leave the line that follows the Re-review brief (the Findings-block line for re-reviews) exactly where it is, immediately after the brief line.

Acceptance criteria:
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` contains the exact strings `the hunks changed against`, `plus the prior blocking findings`, `scoped PASS: changed lines + prior blockers`, `; <N> critical or major finding(s) deferred, demoted or withdrawn` and `zero is written as 0`, and the new text sits inside the RE-REVIEW prompt section only.
- `uv run pytest tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py -q` exits 0: the three insertion lines still follow their brief lines, the Re-review brief still matches the quoted-line pattern and still holds "never fail the review", "not a minimum number of findings", "return incomplete" and "do not start another review".
- `tests/skills/test_review_brief_placement.py::test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it` is expected to fail until Task 3 mirrors the file; no other test in that file fails because of this edit.
- `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` show no change in `git diff`.

## Phase 2: Carry the changed-hunk fix map into the REVISE prompt

## Task 2: Make the REVISE prompt and the Fix map name the changed hunk and the declined reason

Depends on: Task 1

Edit `src/superclaude/rules/prompts/document_review_loop_prompts.md` only, after Task 1. Read Review Loop bullet 6 ("Reviser contract") of `src/superclaude/commands/spec-panel.md` and carry its fix-map clause into the REVISE prompt.

- In the quoted Revise brief (one line, no double quote inside), add one sentence: end the output with the fix map; for each blocking finding id applied, name inside the reason of that id's line the changed hunk edited; for each id not applied, write a line with the action `rejected` (the fix-map actions are `applied` and `rejected` only, never `declined`; `superclaude.cli.review.findings.parse_fixmap` refuses any other action, `ACTIONS` at `src/superclaude/cli/review/findings.py:24`) whose reason starts with `declined <id>` and says why it was declined.
- In the Fix map paragraph (the one that begins "The reviser ends its output with `## Fix map`"), extend it so an applied line's one-sentence reason names the changed hunk, and a rejected line's reason says why it was declined, so a re-review can see which changed hunk answers which finding. Keep the paragraph's first words, the `fixmap-v1` info string and the example line `{"id": "L3", "action": "applied", "reason": "<one sentence>"}` unchanged, and keep one blank line after the paragraph.
- Keep every existing Revise brief phrase: "Prefer deleting or narrowing", "cite the finding id", "bytes added and deleted" and "do not award yourself a PASS".

Acceptance criteria:
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` contains `the changed hunk` and `declined <id>` inside the REVISE prompt and the Fix map section, and the Fix map still parses with `superclaude.cli.review.findings.parse_fixmap` on an output whose reason names a hunk (the parser takes any string reason).
- `uv run pytest tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py tests/review/test_review_findings.py -q` exits 0.
- The dependents that reuse this text as written stay valid: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (section 3, "Brief") still describes the same `fixmap-v1` block, and that file is not edited.

## Phase 3: Mirror the prompt file and pin the new wording

## Task 3: Copy the prompt file byte for byte to the plugin and add one static pin test

Depends on: Task 2

Make `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` a byte copy of `src/superclaude/rules/prompts/document_review_loop_prompts.md` (use `cp`, then `cmp`). Then add one parametrized test to the existing `tests/skills/test_spec_panel_review_loop.py`, following that file's own conventions (read it first: it already parametrizes over `SPEC_PANELS`, uses `_REPO` and plain string assertions). The new test is parametrized over the source and plugin prompt files and asserts that each copy holds the review-surface phrases, the coverage line `scoped PASS: changed lines + prior blockers` before its `; <N> critical or major finding(s) deferred, demoted or withdrawn` extension, `zero is written as 0`, `the changed hunk` and `declined <id>`.

Acceptance criteria:
- `cmp src/superclaude/rules/prompts/document_review_loop_prompts.md plugins/superclaude/rules/prompts/document_review_loop_prompts.md` prints nothing and exits 0.
- `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_brief_placement.py tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py tests/skills/test_spec_panel_diffgate_fold.py -q` exits 0, including the plugin byte-equality test that Task 1 left failing.
- Removing the held-count line from either copy of the prompt file makes the new test fail for that copy (check once by hand and restore the file; the check is not part of the committed change).
- `tests/skills/test_spec_panel_diffgate_fold.py` is unchanged and its 16 cases still pass.

## Phase 4: Add the end-to-end review-loop test

## Task 4: Write the three-round loop test that drives the real review commands and counts reviews

Create `tests/review/test_review_loop_end_to_end.py`. Reuse, by copying the few lines needed and not importing across test modules: `run`, `report` and `finding` and the anchors `A_S1` and `A_S3` from `tests/review/test_review_cli.py`, the anchor `A_S2` from `tests/review/test_review_ledger.py` (line 18; `test_review_cli.py` does not define it), and the fixture `tests/review/fixtures/seeded.md`. No live model, no network. The test runs in `tmp_path`.

The test holds a small coordinator function that does what the Review Loop says a coordinator does, and nothing else:
- Resolve the reviewers of each round with `review panel resolve --template @classic --env anthropic-only --run-id e2e` (add `--kind re-review` for rounds 2 and 3), and count one started review per resolved reviewer in a list named for that purpose. A scripted stub supplies each reviewer's report text.
- Merge the round with `review merge --ledger <ledger> --doc <doc> --round <n> --report <id>=<path> --out <merged>`, then run `review ledger verdict --ledger <ledger>` and obey its exit code: 0 stop, 10 run the stub reviser and `review ledger revise --ledger --old --new --fixmap`, then start the next round, 11 stop and never start another review or revision.
- The stub reviser edits the document with `str.replace` and writes a `fixmap-v1` block whose applied line names the changed hunk.

Script: round 1 reports one blocking finding on `A_S1`; revision 1 rewrites that text; round 2 reports one new blocking finding on `A_S3`; revision 2 rewrites that text; round 3 reports one new blocking finding on `A_S2` (text neither revision touched), so the loop ends at the cap. The stub reports are fixtures, not realistic reviewer output: the round 2 and round 3 blockers deliberately sit outside the changed-hunk surface that a real reviewer is limited to (Review Loop bullet 5 of `src/superclaude/commands/spec-panel.md`: a finding outside the surface is never blocking). `review merge` and `review ledger` do not read that surface rule (a Grep of `src/superclaude/cli/review` for it finds no match), so the exit codes depend only on the ledger decision: REVISE below the cap, ESCALATE at it (`_decision` in `src/superclaude/cli/review/ledger.py`). The test therefore proves the script contract, not that a model coordinator obeys escalation; say so in a one-line comment at the top of the test file.

Acceptance criteria:
- The sequence of `review ledger verdict` exit codes is exactly 10, 10, 11, and the merged report written for round 3 starts with `review: 3 of 3`.
- The list of started reviews holds the 4 reviewers of round 1, 1 of round 2 and 1 of round 3, and no entry for a round 4; the ledger file holds exactly 3 rounds; the stub reviser ran exactly twice, and not after round 3.
- After the loop the ledger decision is `ESCALATE`, the `brief_ids` of round 3 name the open blocking row, and the status of the row for the first finding is `resolved` (cleared by the round that no longer reports it).
- `uv run pytest tests/review/test_review_loop_end_to_end.py -q` exits 0 in under 10 seconds, the file contains no call to a model or to `subprocess`, and it does not import `superclaude` internals other than `superclaude.cli.main`.
- If a count above cannot be proved without editing `src/superclaude/cli/review/` or another file outside the allowed list, the task stops, no production file is edited, and the need is passed to Task 6.

## Task 5: Pin the workflow documented path in the same test file

Depends on: Task 4

Add one test to `tests/review/test_review_loop_end_to_end.py` that asserts workflow's documented path, as the RP-4 plan (section 5.1; read it with `git show origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md`, open pull request 1067, or from `origin/integration` if merged) requires, and adds no direct panel route: in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` the Wave 4 call is `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` with defaults for every other flag and without `--remediate`, the call text contains no `--t2-engine`, the same sentence keeps its Depth clause (when the run's depth is `quick` the call also passes `--depth quick`, so the review stays in Tier 1; `standard` and `deep` pass no `--depth`), and `src/superclaude/skills/sc-reflect-protocol/SKILL.md` states `default \`legacy\`` for `--t2-engine`. The check is made on the backticked call string and on the Depth clause, not on the bare word `--remediate`, which the sentence itself contains in "no `--remediate`".

Acceptance criteria:
- The new test passes with `uv run pytest tests/review/test_review_loop_end_to_end.py -q` and fails if `--t2-engine` is added to the Wave 4 call text of the workflow protocol, if the `--depth quick` forwarding of its Depth clause is removed, or if the reflect default text no longer says `legacy` (check each once by hand on a scratch copy of the text inside the test, not by editing the skill files).
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md` and `src/superclaude/skills/sc-reflect-protocol/SKILL.md` are not changed.

## Phase 5: Record the gate run, the scope and the contract locations for the pull request

## Task 6: Write the pull request evidence file

Depends on: Task 3, Task 5

Write `./artifacts/pr-evidence.md` in this package. It is the source of the pull request description and of the coordinator's final comment; it holds only facts from commands run in this task.

- Contract locations: for each of the three contracts (changed-surface review, held-count line, changed-hunk fix map), the file, section and exact quoted line in the source prompt copy, the plugin prompt copy, and the two spec-panel command copies (bullet 5 for surface and held count, bullet 6 for the fix map), each found with Grep and Read now.
- Gate run, in this order, with `git rev-parse origin/integration` printed first: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, and `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` (minimum 38). Each line carries its exit code and the pass, skip and fail counts. Note that pull requests 953 and 951 were open when checked (`gh pr view <n> --repo IronbellyOrg/IronClaude --json state`), and re-run the gate if either has merged.
- Scope evidence: `git status --short` and `git diff --stat origin/integration` showing only the allowed files and this package, the changed-line total against the 400-line estimate, and a statement that nothing under `.claude/` is staged.
- The plugin prompt copy addition and the reason for it (byte-equality test), and either "no production edit needed" or the exact production edit the no-fourth-review proof would need.

Acceptance criteria:
- `./artifacts/pr-evidence.md` exists, names the integration commit SHA, and shows exit code 0 for every gate command, or states each failing command with its output and marks the evidence as failed.
- Every quoted contract line in the file was copied from a file read in this task, in all four files named above.
- The changed-line total of the allowed files is stated as a number, with the diff command that produced it.

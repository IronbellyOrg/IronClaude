---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-123312
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Make the shared review sentence say 3 fix cycles in all 11 instruction files (issue 1413)

Source: ./source.md
Goal: Every surviving copy of the shared review sentence reads "outside the cap of 3 fix cycles" (wording option D1-a of issue 1413), the test literal that pins the old sentence and the three review agent body hashes are updated with it, and nothing else changes.

## Constraints

- The build waits for two answers from the owner, in the owner's own words, relayed by the coordinator: (A) the wording choice D1 of issue 1413, which this plan assumes is D1-a, "outside the cap of 3 fix cycles"; (B) the owner's yes to changing the three review agent files `src/superclaude/agents/rf-qa.md`, `src/superclaude/agents/rf-qa-qualitative.md` and `src/superclaude/agents/reflect-reviewer.md` and refreshing their body hashes in `tests/agents/test_agent_frontmatter_policy.py`. No source file is changed before Task 1 has recorded both.
- The only text change in the 11 instruction files is the digit: the clause "outside the cap of 2 fix cycles" becomes "outside the cap of 3 fix cycles". Every other word of the bullet stays, including "never starts a fix pass", "Only blocking findings produce FAIL." and "Medium and Note findings are not rechecked in later rounds.", which `tests/skills/test_implement_severity_static.py` pins.
- Not edited: `docs/user-guide/commands.md` (its plan-repair paragraph, now at line 1099, already says 3; its release-testing line 863 says 2 fix cycles and 3 passes on purpose); the release-testing loop (`src/superclaude/skills/sc-release-testing-protocol/`, `docs/designs/sc-release-testing.md`); the gate tables of `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` (lines 649-657) and `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` (lines 662-670); `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` and `refs/remediation.md`; `src/superclaude/pr_submit/`; `docs/developer-guide/review-severity-rule.md` (line 30 says "outside the cap of S3" and line 85 says 3, both already true).
- `src/superclaude/templates/documents/skill_template.md` was deleted by pull request 1625 and is not recreated.
- Exception to the allowed-files guide of the source: `tests/agents/test_agent_frontmatter_policy.py` is changed, because it pins the sha256 of the whole body of each of the three edited agent files (lines 326-336, enforced at lines 361-367).
- No test is disabled, skipped or loosened, and no hash is typed by hand: each new hash is computed from the edited file.
- All changes stay uncommitted in the working tree; the 11 instruction files, the test literal and the three pins go into one commit, which the worker's submit step makes after this plan is complete. No task commits, pushes or opens a pull request.
- `.claude/` holds generated copies: refresh them with `make sync-dev`, never edit them by hand and never stage them.
- Between Task 2 and Task 5 the copy test `tests/skills/test_review_severity_rule.py::test_c_s1_s3_copied_verbatim` and the agent body-pin test are expected to fail, because the copies change task by task; they must pass at the end of Task 5.
- `make test` (the full suite) is not run inside any task: only one full run is allowed on this machine at a time and the worker asks the coordinator first. Tasks run the focused commands they name.

## Phase 1: Record the owner's two answers

## Task 1: Record the owner's wording choice and agent-file yes

Write `./artifacts/t1-owner-answers.md` from the coordinator's reply. If the two answers are not yet on record, send the coordinator one `DECISION NEEDED:` question naming both and wait; the build starts only after the reply is recorded in that file (R1:F1). For each of the two answers named in the Constraints it holds: the owner's words quoted exactly as relayed, the date, the channel (chat, relayed by the coordinator) and the coordinator's name. Quote only; never paraphrase and never write an answer the reply does not contain.

Stop the plan here, changing no source file, when either answer is missing from the reply, when the wording answer is not D1-a, or when the answer on the three agent files is not a yes: report which one, because Tasks 2 to 5 are written for D1-a with all three agent files.

Acceptance criteria:
- `./artifacts/t1-owner-answers.md` exists and quotes the owner's own words for the wording choice and for the three agent files, each with its date and the relaying coordinator's name.
- The wording answer selects "outside the cap of 3 fix cycles" and the agent-file answer covers `rf-qa.md`, `rf-qa-qualitative.md` and `reflect-reviewer.md` with the refresh of their pins.
- `git status --short -- src tests docs` prints nothing at the end of this task.

## Phase 2: Correct the canonical sentence and its test pin

## Task 2: Change the sentence in the Pragmatic output style and the split test literal

Depends on: Task 1

Covers: REQ-1413003

In `src/superclaude/output-styles/pragmatic.md` line 356 (the bullet that opens "Minor findings never fail a review"), change "one final review outside the cap of 2 fix cycles." to "one final review outside the cap of 3 fix cycles.". This file is the source of truth that the other ten copies follow.

Then, in `tests/skills/test_workflow_remediation.py`, function `test_workflow_wording_states_the_medium_pass` (lines 3107-3124), the old sentence is split across two adjacent string literals: line 3115 ends `outside the cap of 2 fix "` and line 3116 holds `"cycles."`. Change the `2` on line 3115 to `3`. A search for the whole sentence does not find this literal, so search for `cap of 2 fix` in that file. The assertion at line 2878 of the same file already says 3 for `refs/remediation.md` and stays.

Order matters for the evidence: edit the style file first, run the one test and capture its failure, then edit the literal and capture the pass.

Acceptance criteria:
- `src/superclaude/output-styles/pragmatic.md` line 356 holds "outside the cap of 3 fix cycles" and differs from before in that one digit only (`git diff --word-diff` shows one changed word in the file).
- With the style file edited and the test literal not yet edited, `uv run pytest tests/skills/test_workflow_remediation.py::test_workflow_wording_states_the_medium_pass -q` fails; summary in `./artifacts/t2-red.md`.
- After the literal edit the same command passes; summary in `./artifacts/t2-green.md`. The test fails before the edit to its pin and passes after it.
- `grep -n "cap of 2 fix" tests/skills/test_workflow_remediation.py` prints nothing, and line 2878 is unchanged.
- `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_review_severity_mapping.py tests/cli/test_pragmatic_helper.py tests/commands/test_pragmatic_plain_english.py tests/hooks/test_pragmatic_subagent.py -q` passes (the dependents that read the style file's bullets); summary in `./artifacts/t2-dependents.md`.
- Start state: none, launch path unchanged: src/superclaude/output-styles/pragmatic.md:356

## Phase 3: Bring the prompt and template copies in line

## Task 3: Change the sentence in the four QA prompt files

Depends on: Task 2

In each of these four files, change "outside the cap of 2 fix cycles" to "outside the cap of 3 fix cycles" on the named line and nothing else:

- `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md` line 12
- `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md` line 28
- `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md` line 29
- `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md` line 28

Acceptance criteria:
- `git grep -n "outside the cap of 2 fix cycles" -- src/superclaude/rules` prints nothing, and each of the four files holds "outside the cap of 3 fix cycles" exactly once.
- `git diff --stat -- src/superclaude/rules` lists exactly these four files, one changed line each.
- `uv run pytest tests/skills/test_review_severity_rule.py -q -k "test_c_s1_s3_copied_verbatim and prompts"` passes for the four prompt files; summary in `./artifacts/t3-test.md`.
- Start state: none, launch path unchanged: src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md:12

## Task 4: Change the sentence in the three template files

Depends on: Task 2

In each of these three files, change "outside the cap of 2 fix cycles" to "outside the cap of 3 fix cycles" on the named line and nothing else:

- `src/superclaude/templates/documents/agent_template_qa.md` line 162
- `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` line 645
- `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` line 656

The gate tables a few lines below the sentence in the two workflow templates (lines 649-657 and 662-670) already say 3 and are not touched. `src/superclaude/templates/documents/skill_template.md` does not exist and is not created.

Acceptance criteria:
- `git grep -n "outside the cap of 2 fix cycles" -- src/superclaude/templates` prints nothing, and each of the three files holds "outside the cap of 3 fix cycles" exactly once.
- `git diff --stat -- src/superclaude/templates` lists exactly these three files, one changed line each, and `test -e src/superclaude/templates/documents/skill_template.md` is false.
- `uv run pytest tests/skills/test_review_severity_rule.py -q -k "test_c_s1_s3_copied_verbatim and templates"` passes for the three template files; summary in `./artifacts/t4-test.md`.
- Start state: none, launch path unchanged: src/superclaude/templates/documents/agent_template_qa.md:162

## Phase 4: Change the three review agents, refresh their pins and check the whole change

## Task 5: Change the sentence in the three review agent files and refresh their body hashes

Depends on: Task 1, Task 2, Task 3, Task 4

Covers: REQ-1413001, REQ-1413002, REQ-1413003, REQ-1413004, REQ-1413005

In each of these three files, change "outside the cap of 2 fix cycles" to "outside the cap of 3 fix cycles" on the named line and nothing else:

- `src/superclaude/agents/rf-qa.md` line 109
- `src/superclaude/agents/rf-qa-qualitative.md` line 109
- `src/superclaude/agents/reflect-reviewer.md` line 120 (re-read first; keep the proportional-review grading bullets as they are)

Then, in `tests/agents/test_agent_frontmatter_policy.py`, dict `_BODY_SHA256`, replace the three values at lines 331 (`reflect-reviewer`), 335 (`rf-qa-qualitative`) and 336 (`rf-qa`) with the sha256 of each edited file's body, computed the way the test's own `_body_sha256` helper does (the text after the closing `---` line of the frontmatter, lines 55-58 and 348-349). Extend the comment above the `reflect-reviewer` entry (lines 326-330) with one sentence that names issue 1413, the one-digit change, and the owner's yes quoted word for word with its date and "relayed by the coordinator in chat", copied from `./artifacts/t1-owner-answers.md`; the comment covers all three entries, as the existing issue 733 sentence does.

Then run `make sync-dev` to refresh the generated `.claude/` copies (never staged) and run the checks below. This task changes no file under `docs/`: it only confirms that the plan-repair paragraph of `docs/user-guide/commands.md` (found by its text "at most 3 fix cycles since 6.4.1", now at line 1099; the issue filed it at an older line number) says 3 and that line 863 still says 2 fix cycles (3 passes) for release testing.

The pull request itself is opened by the worker's submit step through `/sc:pr-submit --monitor 3` after this plan is complete; this task delivers the change set that step publishes and opens nothing.

Acceptance criteria:
- No tracked file under `src`, `tests` or `docs` holds the old clause: `git grep -n "outside the cap of 2 fix cycles" -- src tests docs` prints nothing, and `git grep -c "outside the cap of 3 fix cycles" -- src/superclaude/agents src/superclaude/output-styles src/superclaude/rules src/superclaude/templates` lists exactly the 11 instruction files with one hit each; summary in `./artifacts/t5-grep.md`.
- The three new values in `_BODY_SHA256` equal the computed body hashes of the edited agent files, no other entry of the dict changed, and the comment quotes the owner's words from `./artifacts/t1-owner-answers.md`.
- `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/skills/test_workflow_remediation.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py tests/skills/test_implement_severity_static.py tests/audit/test_severity_floor_unweakened.py tests/cli/reflect/test_reviewer_readonly_tools.py tests/cli/reflect/test_reviewer_brief_constraints.py -q` passes, including `test_workflow_wording_states_the_medium_pass`, all ten `test_c_s1_s3_copied_verbatim` cases and `test_agent_body_is_unchanged` for the three agents; summary in `./artifacts/t5-focused.md`.
- Tests, lint and sync pass: `make lint` and `make verify-sync` exit 0 and `uv run pytest tests/skills -q` passes; summaries in `./artifacts/t5-lint.md`, `./artifacts/t5-sync.md` and `./artifacts/t5-skills.md`.
- The user guide says 3 fix cycles for plan repair and is unchanged: `git diff --stat -- docs` prints nothing, `grep -n "at most 3 fix cycles since 6.4.1" docs/user-guide/commands.md` prints one line, and `grep -n "at most 2 fix cycles (3 passes)" docs/user-guide/commands.md` still prints the release-testing line.
- Only the planned files changed: `git status --short -- src tests docs plugins` lists exactly 13 paths, the 11 instruction files named in Tasks 2 to 5 plus `tests/skills/test_workflow_remediation.py` and `tests/agents/test_agent_frontmatter_policy.py`; every changed instruction file shows one changed line in `git diff --stat`; no path under `.claude/` is staged. Summary in `./artifacts/t5-scope.md`.
- The change set is ready for the pull request that the submit step opens through `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`: nothing is committed or pushed by this task, and `git log origin/integration..HEAD --oneline` is empty at the end of it.
- Start state: none, launch path unchanged: src/superclaude/agents/reflect-reviewer.md:120

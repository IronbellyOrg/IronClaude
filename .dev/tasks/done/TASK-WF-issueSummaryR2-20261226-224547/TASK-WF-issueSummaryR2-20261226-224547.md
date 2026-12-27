---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryR2-20261226-224547
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Take the number out of the shared review sentence in all 11 instruction files and list every statement of a two fix cycle cap (issue 1413)

Source: ./source.md
Goal: Every surviving copy of the shared review sentence reads "outside the fix-cycle cap" (wording option D1-b of issue 1413, the owner's choice), the test literal that pins the old sentence and the three review agent body hashes are updated with it, one artifact lists and classes every statement of a cap of two fix cycles in the repository, and nothing else changes.

## Constraints

- The owner's answers are on record in `./source.md`, section "Owner answers and coordinator order of 2026-12-26": wording D1-b, yes to the three review agent files, and the order to confirm that no other place still lists the cap as two. The quoted owner words there are the only owner words this plan may copy; no task paraphrases them or adds to them.
- The only text change in the 11 instruction files is one clause: "outside the cap of 2 fix cycles" becomes "outside the fix-cycle cap". Every other word of the bullet stays, including "never starts a fix pass", "Only blocking findings produce FAIL." and "Medium and Note findings are not rechecked in later rounds.", which `tests/skills/test_implement_severity_static.py` pins.
- Not edited: `docs/user-guide/commands.md` (its plan-repair paragraph, now at line 1099, already says 3; its release-testing line 863 says 2 fix cycles and 3 passes on purpose); the release-testing loop (`src/superclaude/commands/release-testing.md`, `src/superclaude/skills/sc-release-testing-protocol/`, `docs/designs/sc-release-testing.md`) and its tests; the gate tables of `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` (lines 649-657) and `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` (lines 662-670); `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` and `refs/remediation.md`; `src/superclaude/pr_submit/`; `docs/developer-guide/review-severity-rule.md`; release notes, the changelog and every file under `.dev/` other than this package.
- `src/superclaude/templates/documents/skill_template.md` was deleted by pull request 1625 and is not recreated.
- Exception to the allowed-files guide of the source: `tests/agents/test_agent_frontmatter_policy.py` is changed, because it pins the sha256 of the whole body of each of the three edited agent files (lines 326-336, enforced at lines 361-367).
- No test is disabled, skipped or loosened, and no hash is typed by hand: each new hash is computed from the edited file.
- All changes stay uncommitted in the working tree; the 11 instruction files, the test literal and the three pins go into one commit, which the worker's submit step makes after this plan is complete and after the coordinator's word. No task commits, pushes or opens a pull request.
- `.claude/` holds generated copies: refresh them with `make sync-dev`, never edit them by hand and never stage them.
- Between Task 3 and Task 6 the copy test `tests/skills/test_review_severity_rule.py::test_c_s1_s3_copied_verbatim` and the agent body-pin test are expected to fail, because the copies change task by task; they must pass at the end of Task 6.
- `make test` (the full suite) is not run inside any task: only one full run is allowed on this machine at a time and the worker asks the coordinator first. Tasks run the focused commands they name.

## Phase 1: Record the owner's answers

## Task 1: Record the owner's wording choice, agent-file yes and order to confirm

Before anything else, write `./artifacts/t1-approval.md`: the coordinator's approval line for this plan revision (the line text, its message id and the plan hash it names), which the worker checked with `superclaude issue-pipeline check-approval` before the build started. Without that line, stop and change no file under `src`, `tests` or `docs`. A plan revised after a stop needs a new approval line naming its own hash, recorded the same way.

Write `./artifacts/t1-owner-answers.md` from `./source.md`, section "Owner answers and coordinator order of 2026-12-26". The file holds: the owner's words quoted exactly as that section quotes them, their date and time (2026-12-26 22:03 UTC), the channel (chat, relayed by the coordinator), the relaying message id (`msg_009c5f23e064`), and, under the quote, the three things the coordinator's relay reads from it: wording D1-b ("outside the fix-cycle cap", no number); yes to changing `rf-qa.md`, `rf-qa-qualitative.md` and `reflect-reviewer.md` with their pins refreshed; the order to confirm that these are the only places where the cap was still listed as two. Quote only; never paraphrase the owner and never write an answer the section does not contain.

Stop the plan here, changing no source file, when that section of `./source.md` does not hold the quoted owner words: report it, because Tasks 3 to 6 are written for D1-b with all three agent files.

Acceptance criteria:
- `./artifacts/t1-approval.md` holds the approval line text, its message id and the plan hash it names.
- `./artifacts/t1-owner-answers.md` exists and holds the owner's quoted words byte for byte as in `./source.md`, with the date, the channel and the relaying message id.
- The file states the three readings (D1-b, yes to the three agent files with their pins, the order to confirm) as the coordinator's relay, each on its own line, separate from the quote.
- `git status --short -- src tests docs` prints nothing at the end of this task.

## Phase 2: List every statement of a two fix cycle cap

## Task 2: Search the repository and class every hit in one artifact

Depends on: Task 1

Write `./artifacts/t2-two-cycle-census.md`. Run these three searches from the repository root on the unchanged tree and record each command with its number of hit lines and hit files:

- `git grep -n -i -E "(2|two) fix[- ]cycles?|fix[- ]cycles? (cap|limit) of (2|two)|cap of (2|two) fix"`
- `git grep -n -i -E "(max(imum)?|at most|cap of|capped at|limit of|after) (2|two) (fix |review |repair )?(cycles|rounds|iterations)|(2|two)[- ]cycle (cap|limit)|N of 3|3-review cap|2nd fix cycle"`
- `git grep -n -i -E "correction (loops?|attempts?)|CORRECTION_ATTEMPTS|refactor cycles?|max[-_]fix[-_]iterations|cap(ped)? at (2|two)|after (2|two) ((failed|fix) )*(attempts|repairs|rounds)"`

Whether or not a search matches it, each of these places also gets a row, found by its text: `src/superclaude/rules/core/ib_agent_core.md` lines 552, 611, 886 and 906; `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:100`; the default of 2 for `--max-fix-iterations` (`src/superclaude/cli/reflect/commands.py:302-305`, `src/superclaude/cli/reflect/config.py:297`); `src/superclaude/commands/release-prep.md:48`; `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:90`; `docs/user-guide/commands.md` lines 486 and 868; the two hard-coded repair attempts at `src/superclaude/cli/pipeline/trailing_gate.py:457`. So does every row of `tests/skills/fixtures/review_severity_cap_edits.yaml` whose `new:` value states a limit of two, found by its text in the file the row names, not by line number. The `ib_agent_core.md` rows wait for the coordinator's ruling: `tests/skills/test_review_severity_rule.py` (lines 289-293) pins them, so an edit of the rule file alone should fail it.

For every hit outside `.dev/`, `CHANGELOG.md` and `docs/testing/`, the artifact holds one table row: `path:line`, the matched words, exactly one class (or the waiting mark described below) and a reason of one sentence. A hit that is not a statement of a cap (for example "PASS after 2 fix cycles" in a log table, or a test comment that describes a state after two cycles) is listed with the class "not a cap statement". Hits under `.dev/` (task records, reviews and transcripts), in `CHANGELOG.md` and under `docs/testing/` are class (c) by folder: the artifact gives their file count per top-level folder, not one row per line, and says so.

The classes, from the source: (a) the sentence in scope; (b) a cap that is two on purpose; (c) history that stays (release notes, changelog, test transcripts, dated design records, before-and-after tables, `old:` fixture values, frozen test bases, guards that assert the old words are absent); (d) a stale statement of the general review cap that should say 3 or carry no number.

The first reading in `./source.md` is the starting point and is checked row by row, not copied: class (a) is the 11 instruction files and `tests/skills/test_workflow_remediation.py:3115`; class (b) is the release-testing command, skill, script, tests and guide lines; class (c) includes `docs/releases/v5.0.0.md`, `docs/getting-started/upgrading.md:575`, `docs/developer-guide/review-severity-rule.md` and `docs/designs/orchestrator-mode.md:9`. The coordinator, not the worker, classes the following. List each with the mark "waiting for the coordinator's ruling" and no class: `docs/designs/surgical-remediation.md` lines 14, 67, 83, 140 and 159 (a proposed design dated 2026-11-17); `docs/designs/sc-release-testing.md` lines 445, 538, 549 and 552 (the design record's reason for decision D6.6); the comment at `tests/audit/test_severity_floor_unweakened.py:50` (a dated note of a re-pin on 2026-11-02); `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:87`; and every other hit whose class is unclear, including doubt whether it is a cap statement at all.

The artifact ends with a section "Answer to the owner's question" of at most five lines: whether the 11 instruction files and the one test literal are the only class (a) and class (d) places, the count per class, and the rows that wait or waited for a ruling. It also says that the answer covers only what the recorded searches and checks found, and names what they cannot see.

Finish the whole list first. Then stop before Task 3, changing no source file, when a row waits for a ruling, a row is class (d), or a class (a) hit is not named by Tasks 3 to 6: report each path and line to the coordinator and wait. Record each ruling, with its message id, in the artifact and give the row its class before Task 3 starts. A place that is class (a) or (d) and that Tasks 3 to 6 do not name is not edited by this plan: the plan stays stopped and is revised through the planning command (`/sc:workflow`), which is how such work and its changed-path check are added.

Acceptance criteria:
- `./artifacts/t2-two-cycle-census.md` exists, records all three commands with their counts, and has one row with exactly one class (or the waiting mark) for every hit line outside `.dev/`, `CHANGELOG.md` and `docs/testing/`; the number of rows equals the number of those hit lines plus the required rows no command matched (a line matched by more than one command counts once).
- The file count of the first search outside those three areas is stated and compared with the coordinator's count of 31 files; a difference is explained in one sentence.
- The class (a) rows are exactly the 11 instruction files of Tasks 3 to 6 and `tests/skills/test_workflow_remediation.py:3115`; before Task 3 starts no row waits for a ruling and no row is class (d); otherwise the plan is stopped and reported.
- Each row the coordinator classes is marked, with its ruling once given, and the closing section answers the owner's question in plain words.
- `git status --short -- src tests docs plugins` prints nothing at the end of this task.

## Phase 3: Correct the canonical sentence and its test pin

## Task 3: Change the sentence in the Pragmatic output style and the split test literal

Depends on: Task 2

Covers: REQ-1413003

Do not start this task unless `./artifacts/t1-approval.md` holds the approval line whose plan hash is this plan revision's; until then no file under `src`, `tests` or `docs` changes.

In `src/superclaude/output-styles/pragmatic.md` line 356 (the bullet that opens "Minor findings never fail a review"), change "one final review outside the cap of 2 fix cycles." to "one final review outside the fix-cycle cap.". This file is the source of truth that the other ten copies follow.

Then, in `tests/skills/test_workflow_remediation.py`, function `test_workflow_wording_states_the_medium_pass` (lines 3107-3124), the old sentence is split across two adjacent string literals: line 3115 ends `outside the cap of 2 fix "` and line 3116 holds `"cycles."`. Rewrite those two literals so that the asserted text ends "and then runs one final review outside the fix-cycle cap." and the rest of the asserted text is unchanged; keep the line width the neighbouring literals use. A search for the whole old sentence does not find this literal, so search for `cap of 2 fix` in that file. The assertion at line 2878 of the same file says "outside the cap of 3 fix cycles" for `refs/remediation.md`, which is not changed, and stays.

Order matters for the evidence: edit the style file first, run the one test and capture its failure, then edit the literal and capture the pass.

Acceptance criteria:
- `src/superclaude/output-styles/pragmatic.md` line 356 holds "outside the fix-cycle cap." and `git diff --stat -- src/superclaude/output-styles` shows one changed line in that one file.
- With the style file edited and the test literal not yet edited, `uv run pytest tests/skills/test_workflow_remediation.py::test_workflow_wording_states_the_medium_pass -q` fails; summary in `./artifacts/t3-red.md`.
- After the literal edit the same command passes; summary in `./artifacts/t3-green.md`. The test fails before the edit to its pin and passes after it.
- `grep -n "cap of 2 fix" tests/skills/test_workflow_remediation.py` prints nothing, and line 2878 is unchanged.
- `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_review_severity_mapping.py tests/cli/test_pragmatic_helper.py tests/commands/test_pragmatic_plain_english.py tests/hooks/test_pragmatic_subagent.py -q` passes (the dependents that read the style file's bullets); summary in `./artifacts/t3-dependents.md`.
- Start state: none, launch path unchanged: src/superclaude/output-styles/pragmatic.md:356

## Phase 4: Bring the prompt and template copies in line

## Task 4: Change the sentence in the four QA prompt files

Depends on: Task 3

In each of these four files, change "outside the cap of 2 fix cycles" to "outside the fix-cycle cap" on the named line and nothing else:

- `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md` line 12
- `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md` line 28
- `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md` line 29
- `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md` line 28

Acceptance criteria:
- `git grep -n "outside the cap of 2 fix cycles" -- src/superclaude/rules` prints nothing, and each of the four files holds "outside the fix-cycle cap" exactly once.
- `git diff --stat -- src/superclaude/rules` lists exactly these four files, one changed line each.
- `uv run pytest tests/skills/test_review_severity_rule.py -q -k "test_c_s1_s3_copied_verbatim and prompts"` passes for the four prompt files; summary in `./artifacts/t4-test.md`.
- Start state: none, launch path unchanged: src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md:12

## Task 5: Change the sentence in the three template files

Depends on: Task 3

In each of these three files, change "outside the cap of 2 fix cycles" to "outside the fix-cycle cap" on the named line and nothing else:

- `src/superclaude/templates/documents/agent_template_qa.md` line 162
- `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` line 645
- `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` line 656

The gate tables a few lines below the sentence in the two workflow templates (lines 649-657 and 662-670) already say 3 and are not touched. `src/superclaude/templates/documents/skill_template.md` does not exist and is not created.

Acceptance criteria:
- `git grep -n "outside the cap of 2 fix cycles" -- src/superclaude/templates` prints nothing, and each of the three files holds "outside the fix-cycle cap" exactly once.
- `git diff --stat -- src/superclaude/templates` lists exactly these three files, one changed line each, and `test -e src/superclaude/templates/documents/skill_template.md` is false.
- `uv run pytest tests/skills/test_review_severity_rule.py -q -k "test_c_s1_s3_copied_verbatim and templates"` passes for the three template files; summary in `./artifacts/t5-test.md`.
- Start state: none, launch path unchanged: src/superclaude/templates/documents/agent_template_qa.md:162

## Phase 5: Change the three review agents, refresh their pins and check the whole change

## Task 6: Change the sentence in the three review agent files and refresh their body hashes

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5

Covers: REQ-1413001, REQ-1413002, REQ-1413003, REQ-1413004, REQ-1413005

In each of these three files, change "outside the cap of 2 fix cycles" to "outside the fix-cycle cap" on the named line and nothing else:

- `src/superclaude/agents/rf-qa.md` line 109
- `src/superclaude/agents/rf-qa-qualitative.md` line 109
- `src/superclaude/agents/reflect-reviewer.md` line 120 (re-read first; keep the proportional-review grading bullets as they are)

Then, in `tests/agents/test_agent_frontmatter_policy.py`, dict `_BODY_SHA256`, replace the three values at lines 331 (`reflect-reviewer`), 335 (`rf-qa-qualitative`) and 336 (`rf-qa`) with the sha256 of each edited file's body, computed the way the test's own `_body_sha256` helper does (the text after the closing `---` line of the frontmatter, lines 55-58 and 348-349). Extend the comment above the `reflect-reviewer` entry (lines 326-330) with one sentence that names issue 1413, the change of one clause to "outside the fix-cycle cap", and the owner's words quoted word for word with their date and "relayed by the coordinator in chat", copied from `./artifacts/t1-owner-answers.md`; the comment covers all three entries, as the existing issue 733 sentence does.

Then run `make sync-dev` to refresh the generated `.claude/` copies (never staged) and run the checks below. This task changes no file under `docs/`: it only confirms that the plan-repair paragraph of `docs/user-guide/commands.md` (found by its text "at most 3 fix cycles since 6.4.1", now at line 1099; the issue filed it at an older line number) says 3 and that line 863 still says 2 fix cycles (3 passes) for release testing.

The pull request itself is opened by the worker's submit step through `/sc:pr-submit --monitor 3` after this plan is complete and after the coordinator's word; this task delivers the change set that step publishes and opens nothing.

Acceptance criteria:
- No tracked file under `src`, `tests` or `docs` holds the old clause: `git grep -n "outside the cap of 2 fix cycles" -- src tests docs` prints nothing, and `git grep -c "outside the fix-cycle cap" -- src/superclaude/agents src/superclaude/output-styles src/superclaude/rules src/superclaude/templates` lists exactly the 11 instruction files with one hit each; summary in `./artifacts/t6-grep.md`.
- The three new values in `_BODY_SHA256` equal the computed body hashes of the edited agent files, no other entry of the dict changed, and the comment quotes the owner's words from `./artifacts/t1-owner-answers.md`.
- `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/skills/test_workflow_remediation.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py tests/skills/test_implement_severity_static.py tests/audit/test_severity_floor_unweakened.py tests/cli/reflect/test_reviewer_readonly_tools.py tests/cli/reflect/test_reviewer_brief_constraints.py -q` passes, including `test_workflow_wording_states_the_medium_pass`, all ten `test_c_s1_s3_copied_verbatim` cases and `test_agent_body_is_unchanged` for the three agents; summary in `./artifacts/t6-focused.md`.
- Tests, lint and sync pass: `make lint` and `make verify-sync` exit 0 and `uv run pytest tests/skills -q` passes; summaries in `./artifacts/t6-lint.md`, `./artifacts/t6-sync.md` and `./artifacts/t6-skills.md`.
- The user guide says 3 fix cycles for plan repair and is unchanged: `git diff --stat -- docs` prints nothing, `grep -n "at most 3 fix cycles since 6.4.1" docs/user-guide/commands.md` prints one line, and `grep -n "at most 2 fix cycles (3 passes)" docs/user-guide/commands.md` still prints the release-testing line.
- Only the planned files changed: `git status --short -- src tests docs plugins` lists exactly 13 paths, the 11 instruction files named in Tasks 3 to 6 plus `tests/skills/test_workflow_remediation.py` and `tests/agents/test_agent_frontmatter_policy.py`; every changed instruction file shows one changed line in `git diff --stat`; no path under `.claude/` is staged. Summary in `./artifacts/t6-scope.md`.
- The change set is ready for the pull request that the submit step opens through `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`: nothing is committed or pushed by this task, and `git log origin/integration..HEAD --oneline` is empty at the end of it.
- Start state: none, launch path unchanged: src/superclaude/agents/reflect-reviewer.md:120

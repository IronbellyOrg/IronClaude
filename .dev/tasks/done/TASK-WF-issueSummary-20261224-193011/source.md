# Summary: #1701 Evidence commands: header check and --attempt are not used yet, one gap in secret removal

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1701
- Type: feature
- Complexity: complex
- Effort estimate: 6.74 hours
- spec-route: brainstorm - Complex: the work touches secret removal (a security change) and more than one part of the system

## In plain words

Background: pull request 1696 (https://github.com/IronbellyOrg/IronClaude/pull/1696) added commands that save bulky test output outside git and commit a short summary instead. Two parts of it are not wired up and one gap in removing secrets remains; all of this is still true today.
What each answer does: two questions need a person's decision.
Question 1, which committed files must start with a summary header. Checking only files that already point to a saved full copy refuses a wrong header but cannot notice a missing one. Requiring a header on every evidence file in a named folder notices missing ones, but would also refuse hand-written notes such as "not run" records, unless they are exempted.
Question 2, whether the suggestion in the issue's comment belongs here (keep a worktree when a committed record lists a file that the clean-up save would leave out). Adding it protects those files from deletion and adds about 3 hours. Leaving it out keeps this issue to its three checklist items, and the suggestion would need its own issue.
Risks: a header rule that is too wide blocks legitimate commits. Passing `--attempt` (the option that names a repeat run) makes a repeat fail when the output differs at all, for example in test timings. Removing it also removes the only way to reach the handling of an interrupted run from the command line. A change to the commit rules takes effect in local checks only after `superclaude install`, because the installed copy is read first.

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

- p1 | code | 1.25 hours | src/superclaude/cli/evidence/cli.py, src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py | Connect the existing summary header checker to the staged-file commit check; assume generated summaries can be identified without rejecting ordinary documents.
- p2 | tests | 0.75 hours | tests/evidence/test_check.py, tests/evidence/test_precommit_hook.py | Check that missing and incorrect summary headers block commits and valid summaries remain accepted.
- p3 | docs | 0.75 hours | src/superclaude/skills/sc-implement-protocol/refs/evidence.md, src/superclaude/skills/sc-implement-protocol/refs/retry.md | Assume the option is retained: pass a stable capture attempt value when resuming the same capture and a different value for a genuinely new attempt.
- p4 | tests | 0.5 hours | tests/skills/test_implement_evidence.py, tests/evidence/test_capture.py | Check the skill instructions pass the attempt option and repeated captures reuse the earlier output.
- p5 | code | 1 hours | src/superclaude/cli/evidence/secrets.py | Assume the token removal fix is chosen rather than only documenting the limit; remove very large signed login tokens across long-line processing boundaries.
- p6 | tests | 0.75 hours | tests/evidence/test_redaction.py | Cover very large tokens on long lines, including processing boundaries, and confirm saved output contains no token fragments.
- p7 | code | 1.5 hours | scripts/worktree_cleanup.py | Assume the comment's proposed safeguard is included: keep the worktree and explain why when the save would omit a file named by checksum in a committed task record.
- p8 | tests | 1 hours | tests/worktree_cleanup/test_save_limit.py, tests/worktree_cleanup/test_safety.py | Cover an omitted checksum-referenced file, a complete save, and the requirement not to remove the worktree when evidence would be omitted.
- Total: 7.5 hours

- Estimate basis: reference class Feature, complex (n=3, p50 6.74, range 4.05-6.74 h, snapshot 2026-11-30 bc5a7a4); allowance total_share 0; agent copy: project, identical to a vetted copy
- Estimate check: Total 7.5 hours is outside the class range 4.05-6.74 h (p25 to p75 of active hours at 900 s)
<!-- estimate:end -->

## What the issue asks for

First, the commit check should use the existing summary header checker and refuse a summary with a missing or wrong header, with a test. Second, either a skill that repeats a capture should pass `--attempt` so the earlier saved copy is reused, or the option should be removed. Third, either a very large signed login token on a very long line should also be removed from saved output, or the command's help should state that limit. The type is given as feature because the issue carries the `enhancement` label and asks to finish known limits; the first lookup guessed bug.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (and its copy under `plugins/superclaude/`) | Holds the commit rules (`decide`, line 138) and the unused header checker (`parse_summary_header`, line 201) |
| `src/superclaude/cli/evidence/cli.py` | The `capture` and `check` commands, `--attempt` (line 305) and the help text (lines 298-316) |
| `src/superclaude/cli/evidence/spool.py` | Reuse, conflict and interrupted-run handling that depend on `--attempt` |
| `src/superclaude/cli/evidence/secrets.py` | Secret removal; the long-line limit is at lines 62-72 and 107-124 |
| `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`, `scripts/precommit_dev_evidence_guard.sh`, the `evidence-guard` job in `.github/workflows/test.yml` | The three places the commit rules run, so a new rule in `decide` reaches all of them |
| `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` (line 20) | Defines hand-written evidence files that have no summary header |
| `tests/vcs/test_evidence_policy.py`, `tests/evidence/` | Existing tests for the header checker, capture, reuse and secret removal |
| `scripts/worktree_cleanup.py` | Only for question 2: the 200-file save limit (line 82) |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

<!-- sc:issue:criteria v1 issue=1701 body_sha256=6c6de8b7062f4fcf0f75dfd4ea4d2e4b69772753617dde200f47493dad574bc4 items=0 items_sha256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 -->
<!-- /sc:issue:criteria -->

## Coordinator direction (2026-12-24, Decide's recommendation, not an owner decision)

1) A header is required only in files that point to a saved full copy, plus two additions. Put the rule in decide in vcs_evidence.py and in its plugins/superclaude copy. Treat any one header line (raw: .dev/evidence/..., summary: kind=..., or @@ raw ...) as the sign of a summary, so a damaged header is refused even when its raw line is gone. Always require a header in the retry folders' extras-<k>.md, extras-<k>-<j>.md and attempt-<k>.md, which only the capture command writes. Apply the rule only in package artifacts folders and .dev/implement/; skip planning documents and code fences, because 17 committed files quote a header without being summaries. Keep the exemption for files moved unchanged, so archiving a package is never blocked. Give the refusal its own rule name and message. Tests: refused = a wrong header, a missing raw line, an extras file with no header; allowed = a not-run note, a planning document that quotes a header, an unchanged move. Say the limit in the help text: a summary under any other name with no header line at all is not noticed.
2) The worktree suggestion is a separate issue: leave scripts/worktree_cleanup.py alone and keep to the three items.

## Findings to fix (review of the first plan, TASK-WF-issueSummary-20261224-063227)

Blocking:

- F1: the planner test sample in tests/vcs/test_stage_plan_bulky_evidence.py holds a column-0 "@@ raw " line and no header, so the new rule refuses it and the plan's own acceptance check fails.
- F2: a login token's payload also starts with eyJ, so cutting before "an eyJ start" can split header from payload and save payload and signature.
- F3: with the summary's raw: line intact, a repeated named capture is reused and never rewrites the file, so "run the capture again" does not repair it.
- Q1: the unchanged repair instructions of the implement skill send any refused file to "capture --from" or a copy, which writes a valid header around a damaged summary, so the check passes and the real result is lost.

Also address (not blocking):

- F5: say where the new options go and run the test that pins the command (tests/skills/test_task_workspace_lifecycle.py).
- F6: after the retry without the two options, reuse is lost; the next named run writes an "interrupted" summary and fails.
- Q2: test each header sign and each always-checked file name on its own.
- F7: only sanitize calls _pieces; redact reaches it through sanitize.
- F8: the stated limit must include files with planning-document names.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261224-190841 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261224-190841/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1701/.dev/reflect/pre-TASK-WF-issueSummary-20261224-190841-20261224191013/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261224-192642 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261224-192642/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1701/.dev/reflect/re-TASK-WF-issueSummary-20261224-192642-20261224193000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
